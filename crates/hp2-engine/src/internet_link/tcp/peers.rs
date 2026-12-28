//! Single-peer listeners change into the accepted stream. A listener with
//! an AcceptClass stays open and gives each stream to a new actor instead.
use super::*;
use hp2_abi::engine::generated::{FName, FRotator, UClass, UProperty, UStructProperty};
use hp2_core::{name_owner::FindName, object_model};

pub(super) fn accept_class(
    a: CoreAccess<'_>,
    o: *mut UObject,
) -> RuntimeResult<Option<*mut UClass>> {
    let field = link_slot::<*mut UClass>(a, o, "AcceptClass", "ClassProperty")?;
    // SAFETY: ClassProperty contains a canonical class reference or null.
    unsafe {
        let child = field.read_unaligned();
        if child.is_null() {
            return Ok(None);
        }
        if !a.contains_object(child)
            || !object_model::is_a(child.cast(), a.native_class("Core.Class")?.cast())
        {
            return Err(RuntimeError::new("Invalid TCP accept class"));
        }
        let mut parent = (*o).class.cast::<UClass>();
        while !parent.is_null() {
            let path = a.object_path_text(parent.cast())?;
            if path
                .iter()
                .copied()
                .eq("IpDrv.TcpLink".chars().map(u32::from))
                && object_model::is_child_of(child.cast(), parent.cast())
            {
                return Ok(Some(child));
            }
            parent = (*parent).super_field.cast();
        }
    }
    Err(RuntimeError::new(
        "AcceptClass must derive from IpDrv.TcpLink",
    ))
}

pub(super) fn remote(a: CoreAccess<'_>, o: *mut UObject, peer: SocketAddrV4) -> RuntimeResult<()> {
    let dst = link_slot::<[i32; 2]>(a, o, "RemoteAddr", "StructProperty")?;
    // SAFETY: on a checked receiver validate the structure before writing
    // the two script integers. Only this engine thread can change the actor.
    unsafe {
        let field = a
            .find_field(
                (*o).class.cast(),
                a.intern_str("RemoteAddr", FindName::Find)?,
                a.native_class("Core.StructProperty")?,
            )
            .cast::<UProperty>();
        if field.is_null() || (*field).element_size != 8 || (*field).array_dim != 1 {
            return Err(RuntimeError::new("Invalid TCP address layout"));
        }
        let s = (*field.cast::<UStructProperty>())
            .r#struct
            .cast::<UObject>();
        if s.is_null()
            || !a
                .object_path_text(s)?
                .iter()
                .copied()
                .eq("IpDrv.InternetLink.IpAddr".chars().map(u32::from))
        {
            return Err(RuntimeError::new("Invalid TCP address type"));
        }
        dst.write_unaligned([u32::from(*peer.ip()) as i32, i32::from(peer.port())]);
    }
    Ok(())
}

pub(super) unsafe fn attach(
    a: CoreAccess<'_>,
    listener: *mut AActor,
    class: *mut UClass,
    stream: TcpStream,
) -> RuntimeResult<()> {
    use hp2_abi::FVector;
    let port = stream.local_addr().map_err(error)?.port();
    // SAFETY: normal actor creation may run script. No borrow of the
    // listener's socket table crosses the spawn or event callback.
    let child = unsafe {
        let level = (*listener).x_level.cast();
        crate::level_spawn_actor_owner::spawn_actor(
            a,
            level,
            class,
            FName { index: 0 },
            listener,
            ptr::null_mut(),
            FVector {
                x: 0.,
                y: 0.,
                z: 0.,
            },
            FRotator {
                pitch: 0,
                yaw: 0,
                roll: 0,
            },
            ptr::null_mut(),
            false,
            false,
        )?
    };
    if child.is_null()
        || !a.contains_object(child)
        || unsafe { crate::actor::is_pending_kill(child) }
    {
        return Err(RuntimeError::new("TCP accept actor creation failed"));
    }
    with_links(a, child.cast(), |links, key| {
        if links.contains_key(&key) {
            return Err(RuntimeError::new("Accept actor already owns a socket"));
        }
        let field = int_slot(a, child.cast(), "Port")?;
        // SAFETY: new live actor and a checked scalar field.
        unsafe {
            field.write_unaligned(i32::from(port));
        }
        let mut link = Link {
            state: State::Connected(stream),
            event: Some(Event::Accepted),
            out: VecDeque::new(),
            line: Vec::new(),
        };
        state(a, child.cast(), &mut link)?;
        links.insert(key, link);
        Ok(())
    })?;
    Ok(())
}
