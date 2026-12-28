//! One bounded DNS work queue per HP1 engine. Only owned strings and
//! addresses cross threads. All script calls stay on the owner thread.
use super::*;
use std::{
    collections::HashMap,
    net::ToSocketAddrs,
    sync::mpsc::{self, Receiver, SyncSender, TryRecvError},
};

type Reply = Option<Ipv4Addr>;
struct Request {
    host: String,
    reply: SyncSender<Reply>,
}

#[derive(Default)]
pub(crate) struct Resolver {
    jobs: Option<SyncSender<Request>>,
    waiting: HashMap<usize, Receiver<Reply>>,
}

fn lookup(host: &str) -> Reply {
    (host, 0)
        .to_socket_addrs()
        .ok()?
        .find_map(|addr| match addr {
            SocketAddr::V4(v4) => Some(*v4.ip()),
            SocketAddr::V6(_) => None,
        })
}

fn worker() -> io::Result<SyncSender<Request>> {
    let (jobs, queue) = mpsc::sync_channel::<Request>(32);
    std::thread::Builder::new()
        .name("hp1-resolver".into())
        .spawn(move || {
            for request in queue {
                // The actor may have been destroyed during getaddrinfo.
                let _ = request.reply.send(lookup(&request.host));
            }
        })?;
    Ok(jobs)
}

impl Resolver {
    fn request(&mut self, actor: usize, host: String) {
        if self.waiting.contains_key(&actor) {
            return;
        }
        let (reply, receiver) = mpsc::sync_channel(1);
        self.waiting.insert(actor, receiver);
        if let Ok(ip) = host.parse::<Ipv4Addr>() {
            // Defer even a literal address until the actor can handle events.
            reply.send(Some(ip)).expect("new address receiver");
        } else if !host.is_empty() && host.len() <= 254 && !host.contains(['\0', ':']) {
            if self.jobs.is_none() {
                self.jobs = worker().ok();
            }
            if let Some(jobs) = &self.jobs {
                // A full queue drops the sender and schedules ResolveFailed.
                let _ = jobs.try_send(Request { host, reply });
            }
        }
    }

    pub(super) fn cancel(&mut self, actor: usize) {
        self.waiting.remove(&actor);
    }

    fn poll(&mut self, actor: usize) -> Option<Reply> {
        let result = match self.waiting.get(&actor)?.try_recv() {
            Ok(address) => address,
            Err(TryRecvError::Empty) => return None,
            Err(TryRecvError::Disconnected) => None,
        };
        self.cancel(actor);
        Some(result)
    }
}

pub(super) unsafe fn resolve(
    a: CoreAccess<'_>,
    o: *mut UObject,
    call: &mut NativeCall<'_>,
) -> RuntimeResult<()> {
    if o.is_null() || !a.contains_object(o) {
        return Err(RuntimeError::new("Invalid resolver receiver"));
    }
    let owner = a
        .owner_context::<EngineState>()
        .ok_or_else(|| RuntimeError::new("Missing resolver engine owner"))?;
    let host: String = call
        .string(Argument(0), 0)?
        .into_iter()
        .map(|unit| char::from_u32(unit).unwrap_or(char::REPLACEMENT_CHARACTER))
        .collect();
    owner.hp1_resolver.borrow_mut().request(o as usize, host);
    Ok(())
}

/// Called at the end of the normal actor tick. The only reference to the
/// receiver is the current actor. A deleted actor never receives a callback.
pub(crate) unsafe fn tick(
    a: CoreAccess<'_>,
    actor: *mut hp2_abi::engine::generated::AActor,
) -> RuntimeResult<()> {
    use hp2_abi::engine::generated::UProperty;
    use hp2_core::name_owner::FindName;
    let Some(owner) = a.owner_context::<EngineState>() else {
        return Ok(());
    };
    let response = owner.hp1_resolver.borrow_mut().poll(actor as usize);
    let Some(response) = response else {
        return Ok(());
    };
    let o = actor.cast::<UObject>();
    if !a.contains_object(o) || unsafe { crate::actor::is_pending_kill(actor) } {
        return Ok(());
    }
    // SAFETY: the actor remains live. The queue borrow ended before script
    // dispatch, so the event may resolve another name or destroy the link.
    unsafe {
        let Some(ip) = response else {
            if !a.execute_named_event(o, "ResolveFailed")? {
                return Err(RuntimeError::new("Missing ResolveFailed event"));
            }
            return Ok(());
        };
        let function =
            a.find_object_function_by_name(o, a.intern_str("Resolved", FindName::Find)?, false)?;
        if function.is_null() || (*function).num_parms != 1 || (*function).parms_size != 8 {
            return Err(RuntimeError::new("Invalid Resolved event layout"));
        }
        let arg = a
            .find_field(
                function.cast::<UStruct>(),
                a.intern_str("Addr", FindName::Find)?,
                a.native_class("Core.StructProperty")?,
            )
            .cast::<UProperty>();
        if arg.is_null()
            || (*arg).offset != 0
            || (*arg).element_size != 8
            || (*arg).array_dim != 1
            || (*arg).property_flags & 0x580 != 0x80
        {
            return Err(RuntimeError::new("Invalid Resolved address layout"));
        }
        let mut addr = [u32::from(ip) as i32, 0];
        crate::actor_owner::process_event(
            a,
            actor,
            function,
            addr.as_mut_ptr().cast(),
            ptr::null_mut(),
        )
    }
}

#[cfg(test)]
mod tests {
    use super::*;
    use std::time::Duration;

    #[test]
    fn completion_is_once_per_receiver() {
        let mut r = Resolver::default();
        r.request(11, "192.0.2.8".into());
        r.request(11, "192.0.2.9".into());
        r.request(12, String::new());
        assert!(r.jobs.is_none());
        assert_eq!(r.poll(12), Some(None));
        assert_eq!(r.poll(11), Some(Some(Ipv4Addr::new(192, 0, 2, 8))));
        assert_eq!(r.poll(11), None);
        r.request(11, "::1".into());
        assert_eq!(r.poll(11), Some(None));
    }

    #[test]
    fn background_ipv4_lookup() {
        let mut r = Resolver::default();
        r.request(12, "localhost".into());
        let outcome = r.waiting[&12].recv_timeout(Duration::from_secs(3)).unwrap();
        assert!(outcome.unwrap().is_loopback());
    }

    #[test]
    fn cancelled_actor_cannot_receive_previous_reply() {
        let (jobs, queue) = mpsc::sync_channel(1);
        let mut r = Resolver {
            jobs: Some(jobs),
            ..Default::default()
        };
        r.request(12, "localhost".into());
        assert_eq!(r.poll(12), None);
        r.request(13, "localhost".into());
        assert_eq!(r.poll(13), Some(None));
        r.cancel(12);
        r.request(12, "192.0.2.45".into());
        let old = queue.try_recv().unwrap();
        assert!(old.reply.send(Some(Ipv4Addr::LOCALHOST)).is_err());
        assert_eq!(r.poll(12), Some(Some(Ipv4Addr::new(192, 0, 2, 45))));
    }
}
