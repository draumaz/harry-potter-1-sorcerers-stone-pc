//! Check all nine retail call shapes and operate both ends of a local connection.
use super::*;
use crate::calls;
use hp2_abi::engine::generated::{AActor, UObject};
use hp2_core::name_owner::FindName;
use std::{
    mem::offset_of,
    net::{Ipv4Addr, TcpListener},
    time::{Duration, Instant},
};

fn tcp_fields(name: &str) -> &'static [Field] {
    match name {
        "BindPort" | "IsDataPending" => fields(name),
        "Open" => &[DST, Field { offset: 8, ..BOOL }],
        "Listen" | "Close" | "IsConnected" => &[BOOL],
        "SendText" => &[
            Field {
                identity: "Str",
                property_flags: 0x400880,
                ..STRING
            },
            Field {
                offset: 16,
                ..LENGTH
            },
        ],
        "ReadText" => &[
            Field {
                identity: "Str",
                property_flags: 0x400180,
                ..STRING
            },
            Field {
                offset: 16,
                ..LENGTH
            },
        ],
        "SendBinary" => &[
            Field { offset: 0, ..SIZE },
            Field {
                offset: 4,
                ..BUFFER
            },
            Field {
                offset: 260,
                ..LENGTH
            },
        ],
        "ReadBinary" => &[
            Field { offset: 0, ..SIZE },
            Field {
                offset: 4,
                property_flags: 0x180,
                ..BUFFER
            },
            Field {
                offset: 260,
                ..LENGTH
            },
        ],
        _ => panic!("untested TCP method {name}"),
    }
}

fn invoke(
    a: CoreAccess<'_>,
    o: *mut UObject,
    name: &str,
    c: &mut NativeCall<'_>,
) -> hp2_core::core_access::RuntimeResult<()> {
    let class = if name == "IsDataPending" {
        "IpDrv.InternetLink"
    } else {
        "IpDrv.TcpLink"
    };
    let spec = NATIVES
        .iter()
        .find(|s| s.class_name == class && s.function_name == name)
        .unwrap();
    // SAFETY: rooted receiver and call matching the checked retail property chain.
    unsafe { (spec.handler)(a, o, c) }
}

fn flag(a: CoreAccess<'_>, o: *mut UObject, name: &str) -> bool {
    let mut result = false;
    calls::frame(a, tcp_fields(name), |c| {
        invoke(a, o, name, c).unwrap();
        result = c.boolean(Return, 0).unwrap();
    });
    result
}

fn wait_for(mut condition: impl FnMut() -> bool) {
    let start = Instant::now();
    while !condition() {
        assert!(
            start.elapsed() < Duration::from_secs(2),
            "timeout on TCP loopback"
        );
        std::thread::yield_now();
    }
}

pub(crate) fn verify() {
    let (owner, artifacts) = crate::reference_owner_with_args("-MULTIHOME=127.0.0.1");
    let a = owner.access();
    let pkg = OwnedPackage::open(a.data_root().join("System/IpDrv.u")).unwrap();
    let mut methods = 0;
    for spec in NATIVES.iter().filter(|s| s.class_name == "IpDrv.TcpLink") {
        calls::check_chain(
            &pkg,
            "TcpLink",
            spec.function_name,
            tcp_fields(spec.function_name),
        );
        methods += 1;
    }
    assert_eq!(methods, 9);
    check_events(&pkg, "TcpLink");
    calls::check_chain(&pkg, "InternetLink", "IsDataPending", &[BOOL]);
    for event in ["Opened", "Accepted", "Closed"] {
        calls::check_chain(&pkg, "TcpLink", event, &[]);
    }
    let class = a.native_class("Engine.Actor").unwrap();
    // SAFETY: this owner has no actor instances. Give the scalar fields
    // distinct slots in the isolated class before linking and construction.
    unsafe {
        for (name, kind, offset) in [
            ("Port", "IntProperty", offset_of!(AActor, net_tag)),
            ("DataPending", "IntProperty", offset_of!(AActor, extra_tag)),
            (
                "LinkState",
                "ByteProperty",
                offset_of!(AActor, ambient_glow),
            ),
            (
                "LinkMode",
                "ByteProperty",
                offset_of!(AActor, specular_width),
            ),
            ("ReceiveMode", "ByteProperty", offset_of!(AActor, wideness)),
            (
                "AcceptClass",
                "ClassProperty",
                offset_of!(AActor, tick_parent2),
            ),
        ] {
            a.add_cpp_property(
                class.cast(),
                kind,
                a.intern_str(name, FindName::Add).unwrap(),
                0,
                offset,
                1,
                2,
                0,
                ptr::null_mut(),
            )
            .unwrap();
        }
        a.link_cpp_struct(class.cast()).unwrap();
    }
    let actor = || unsafe {
        let o = a
            .construct_object(class, a.transient_package(), 0, 0, ptr::null_mut())
            .unwrap();
        assert!(!o.is_null());
        a.add_root(o);
        o
    };
    let server = actor();
    let client = actor();
    let state = |o: *mut UObject| unsafe { (*o.cast::<AActor>()).ambient_glow };
    let bind = |o: *mut UObject, port: i32| {
        let mut result = 0;
        calls::frame(a, tcp_fields("BindPort"), |c| {
            c.set_int(Argument(0), 0, port).unwrap();
            invoke(a, o, "BindPort", c).unwrap();
            result = c.int(Return, 0).unwrap();
        });
        result
    };
    assert!(!flag(a, server, "Listen"));
    assert_eq!(bind(server, 65536), 0);
    let port = bind(server, 0);
    assert!(port > 0);
    assert_eq!(state(server), 1);
    assert_eq!(unsafe { (*server.cast::<AActor>()).net_tag }, port);
    assert_eq!(bind(server, 0), 0);
    assert_eq!(bind(client, port), 0);
    let client_port = bind(client, 0);
    assert!(client_port > 0 && client_port != port);
    assert!(flag(a, server, "Listen"));
    assert_eq!(state(server), 2);
    assert!(!flag(a, server, "IsConnected"));
    calls::frame(a, tcp_fields("Open"), |c| {
        let addr = c
            .value_address(Argument(0), 0)
            .unwrap()
            .address
            .cast::<[i32; 2]>();
        for (dest, ok) in [(-1, false), (port, true), (port, false)] {
            unsafe {
                addr.write_unaligned([0x7f000001, dest]);
            }
            invoke(a, client, "Open", c).unwrap();
            assert_eq!(c.boolean(Return, 0).unwrap(), ok);
        }
    });
    assert_eq!(state(client), 3);
    wait_for(|| flag(a, client, "IsConnected") && flag(a, server, "IsConnected"));
    assert_eq!((state(client), state(server)), (4, 4));
    assert!(!flag(a, server, "IsDataPending"));
    transfer(a, client, server);
    assert!(flag(a, server, "Close"));
    assert!(!flag(a, server, "Close"));
    wait_for(|| !flag(a, client, "IsConnected"));
    assert_eq!((state(client), state(server)), (0, 0));
    let bound = u16::try_from(bind(client, 0)).unwrap();
    assert_ne!(bound, 0);
    assert!(flag(a, client, "Listen"));
    for o in [client, server] {
        a.remove_root(o);
        // SAFETY: no future calls use these actors.
        unsafe {
            a.conditional_destroy(o).unwrap();
        }
    }
    let released =
        TcpListener::bind((Ipv4Addr::LOCALHOST, bound)).expect("actor must release listener");
    drop(released);
    std::fs::write(
        artifacts.join("tcp.txt"),
        "IPv4 loopback bind, listen, connect, binary and text, close, release passed\n",
    )
    .unwrap();
    owner.shutdown().unwrap();
}

fn transfer(a: CoreAccess<'_>, client: *mut UObject, server: *mut UObject) {
    calls::frame(a, tcp_fields("SendBinary"), |c| {
        for bad in [-1, 256] {
            c.set_int(Argument(0), 0, bad).unwrap();
            assert!(invoke(a, client, "SendBinary", c).is_err());
        }
        c.set_int(Argument(0), 0, 255).unwrap();
        for i in 0..255 {
            c.set_byte(Argument(1), i, i as u8).unwrap();
        }
        invoke(a, client, "SendBinary", c).unwrap();
        assert_eq!(c.int(Return, 0).unwrap(), 255);
    });
    wait_for(|| flag(a, server, "IsDataPending"));
    assert!(flag(a, server, "IsDataPending"));
    calls::frame(a, tcp_fields("ReadBinary"), |c| {
        c.set_int(Argument(0), 0, 256).unwrap();
        assert!(invoke(a, server, "ReadBinary", c).is_err());
        c.set_int(Argument(0), 0, 0).unwrap();
        invoke(a, server, "ReadBinary", c).unwrap();
        assert_eq!(c.int(Return, 0).unwrap(), 0);
        let mut read = 0;
        while read < 255 {
            wait_for(|| flag(a, server, "IsDataPending"));
            c.set_int(Argument(0), 0, 63).unwrap();
            c.set_byte(Argument(1), 63, 231).unwrap();
            invoke(a, server, "ReadBinary", c).unwrap();
            let n = c.int(Return, 0).unwrap() as usize;
            assert!((1..=63).contains(&n));
            for i in 0..n {
                assert_eq!(c.byte(Argument(1), i).unwrap(), (read + i) as u8);
            }
            assert_eq!(c.byte(Argument(1), 63).unwrap(), 231);
            read += n;
        }
        assert_eq!(read, 255);
        assert!(!flag(a, server, "IsDataPending"));
    });
    for (mode, expected) in [(0, &[65, 255, 63][..]), (1, &[65, 255, 63, 13, 10][..])] {
        // SAFETY: the live server's LinkMode slot in this fixture.
        unsafe {
            (*server.cast::<AActor>()).specular_width = mode;
        }
        calls::frame(a, tcp_fields("SendText"), |c| {
            c.set_string(Argument(0), 0, &[65, 255, 300]).unwrap();
            invoke(a, server, "SendText", c).unwrap();
            assert_eq!(c.int(Return, 0).unwrap() as usize, expected.len());
        });
        calls::frame(a, tcp_fields("ReadText"), |c| {
            let mut actual = Vec::new();
            while actual.len() < expected.len() {
                wait_for(|| flag(a, client, "IsDataPending"));
                invoke(a, client, "ReadText", c).unwrap();
                let chunk = c.string(Argument(0), 0).unwrap();
                assert!(!chunk.is_empty());
                assert_eq!(chunk.len(), c.int(Return, 0).unwrap() as usize);
                actual.extend(chunk);
            }
            assert_eq!(actual, expected);
            invoke(a, client, "ReadText", c).unwrap();
            assert_eq!(c.int(Return, 0).unwrap(), 0);
        });
    }
}
