//! Direct handler tests while other IpDrv functions still block class loading.
//! Check the call shapes against the actual retail property chains first.
use hp2_core::{
    core_access::CoreAccess,
    package_archive::OwnedPackage,
    script_binding::{ScriptFieldDescriptor as Field, ScriptSignature},
    script_call::{
        CallStorage,
        CallValue::{Argument, Return},
        NativeCall,
    },
};
use hp2_engine::internet_link::NATIVES;
use std::{fs::File, io::Write, ptr};

const STRING: Field = Field {
    identity: "",
    kind: "Core.StrProperty",
    offset: 0,
    element_size: 16,
    array_dim: 1,
    property_flags: 0x400080,
    bit_mask: 0,
    type_identity: None,
    inner: None,
    fixed_count: None,
};
const ADDR: Field = Field {
    kind: "Core.StructProperty",
    element_size: 8,
    property_flags: 0x80,
    type_identity: Some("IpDrv.InternetLink.IpAddr"),
    ..STRING
};
const INT: Field = Field {
    kind: "Core.IntProperty",
    element_size: 4,
    property_flags: 0x80,
    ..STRING
};
const BOOL: Field = Field {
    identity: "ReturnValue",
    kind: "Core.BoolProperty",
    property_flags: 0x580,
    bit_mask: 1,
    ..INT
};

const SRC: Field = Field {
    identity: "Addr",
    property_flags: 0x180,
    ..ADDR
};
const DST: Field = Field {
    identity: "Addr",
    ..ADDR
};
const SIZE: Field = Field {
    identity: "Count",
    offset: 8,
    ..INT
};
const BUFFER: Field = Field {
    identity: "B",
    kind: "Core.ByteProperty",
    offset: 12,
    element_size: 1,
    array_dim: 255,
    ..INT
};
const LENGTH: Field = Field {
    identity: "ReturnValue",
    property_flags: 0x580,
    ..INT
};

fn fields(name: &str) -> &'static [Field] {
    match name {
        "IsDataPending" => &[BOOL],
        "BindPort" => &[
            Field {
                identity: "Port",
                property_flags: 0x90,
                ..INT
            },
            Field {
                identity: "bUseNextAvailable",
                offset: 4,
                property_flags: 0x90,
                ..BOOL
            },
            Field {
                offset: 8,
                ..LENGTH
            },
        ],
        "SendText" => &[
            DST,
            Field {
                identity: "Str",
                offset: 8,
                property_flags: 0x400880,
                ..STRING
            },
            Field { offset: 24, ..BOOL },
        ],
        "ReadText" => &[
            SRC,
            Field {
                identity: "Str",
                offset: 8,
                property_flags: 0x400180,
                ..STRING
            },
            Field {
                offset: 24,
                ..LENGTH
            },
        ],
        "SendBinary" => &[
            DST,
            SIZE,
            BUFFER,
            Field {
                offset: 268,
                ..BOOL
            },
        ],
        "ReadBinary" => &[
            SRC,
            SIZE,
            Field {
                property_flags: 0x180,
                ..BUFFER
            },
            Field {
                offset: 268,
                ..LENGTH
            },
        ],
        "StringToIpAddr" => &[
            Field {
                identity: "Str",
                ..STRING
            },
            Field {
                identity: "Addr",
                offset: 16,
                property_flags: 0x180,
                ..ADDR
            },
            Field { offset: 24, ..BOOL },
        ],
        "IpAddrToString" => &[
            Field {
                identity: "Arg",
                ..ADDR
            },
            Field {
                identity: "ReturnValue",
                offset: 8,
                property_flags: 0x400580,
                ..STRING
            },
        ],
        "GetLocalIP" => &[Field {
            identity: "Arg",
            property_flags: 0x180,
            ..ADDR
        }],
        "GetLastError" => &[Field {
            identity: "ReturnValue",
            property_flags: 0x580,
            ..INT
        }],
        "ParseURL" => &[
            Field {
                identity: "URL",
                property_flags: 0x400880,
                ..STRING
            },
            Field {
                identity: "Addr",
                offset: 16,
                property_flags: 0x400180,
                ..STRING
            },
            Field {
                identity: "Port",
                offset: 32,
                property_flags: 0x180,
                ..INT
            },
            Field {
                identity: "LevelName",
                offset: 40,
                property_flags: 0x400180,
                ..STRING
            },
            Field {
                identity: "EntryName",
                offset: 56,
                property_flags: 0x400180,
                ..STRING
            },
            Field { offset: 72, ..BOOL },
        ],
        _ => panic!("unverified handler {name}"),
    }
}

fn check_chain(pkg: &OwnedPackage, name: &str, fields: &[Field]) {
    let text = |index| {
        pkg.name_text(index)
            .unwrap()
            .iter()
            .map(|&c| char::from_u32(c).unwrap())
            .collect::<String>()
    };
    let find = |class: &str, name: &str| {
        pkg.exports()
            .iter()
            .position(|e| {
                text(e.object_name) == name
                    && e.package_index > 0
                    && text(pkg.exports()[e.package_index as usize - 1].object_name) == class
            })
            .unwrap()
    };
    let spec = NATIVES.iter().find(|s| s.function_name == name).unwrap();
    let function = find(spec.class_name.strip_prefix("IpDrv.").unwrap(), name);
    let mut header = pkg.export_archive(function).unwrap();
    // End of tagged properties, super field, next field and script text.
    for _ in 0..4 {
        header.read_compact_index().unwrap();
    }
    let mut next = header.read_compact_index().unwrap();
    for field in fields {
        let i = usize::try_from(next - 1).unwrap();
        let e = pkg.exports()[i];
        assert_eq!(e.package_index, function as i32 + 1);
        assert_eq!(text(e.object_name), field.identity);
        assert_eq!(
            text(pkg.imports()[(-e.class_index - 1) as usize].object_name),
            field.kind.strip_prefix("Core.").unwrap()
        );
        let mut data = pkg.export_archive(i).unwrap();
        for _ in 0..2 {
            data.read_compact_index().unwrap();
        }
        next = data.read_compact_index().unwrap();
        assert_eq!(data.read_i32().unwrap(), field.array_dim as i32);
        assert_eq!(
            u64::from(data.read_u32().unwrap()),
            field.property_flags,
            "{name}.{}",
            field.identity
        );
        if field.type_identity.is_some() {
            data.read_compact_index().unwrap();
            assert_eq!(
                data.read_compact_index().unwrap(),
                find("InternetLink", "IpAddr") as i32 + 1
            );
        }
    }
    assert_eq!(next, 0);
}

fn verify_call(
    a: CoreAccess<'_>,
    pkg: &OwnedPackage,
    name: &str,
    run: impl FnOnce(&mut NativeCall<'_>),
) {
    let fields = fields(name);
    check_chain(pkg, name, fields);
    let last = fields.last().unwrap();
    let ret = last.identity == "ReturnValue";
    let size = last.offset + last.element_size;
    let sig = ScriptSignature {
        properties_size: size,
        properties_align: 8,
        parms_size: size as u16,
        num_parms: fields.len() as u8,
        return_value_offset: if ret { last.offset as u16 } else { u16::MAX },
        function_flags: 0x400,
        fields,
    };
    let mut frame = [0u64; 34];
    let storage = CallStorage {
        address: frame.as_mut_ptr().cast(),
        len: size_of_val(&frame),
    };
    let presence = vec![true; fields.len() - usize::from(ret)];
    // SAFETY: aligned zeroed POD and empty strings live until after the call.
    let mut call = unsafe { NativeCall::new(&sig, storage, None, &presence, &[]).unwrap() };
    run(&mut call);
    for f in fields.iter().filter(|f| f.kind == STRING.kind) {
        // SAFETY: unique strings in this frame, no external result.
        unsafe {
            a.destroy_owned_fstring(storage.address.add(f.offset).cast())
                .unwrap();
        }
    }
}

pub(super) fn verify() {
    let (owner, artifacts) = super::reference_owner();
    let a = owner.access();
    let pkg = OwnedPackage::open(a.data_root().join("System/IpDrv.u")).unwrap();
    let mut report = File::create(artifacts.join("address-tests.txt")).unwrap();
    let wide = |s: &str| s.chars().map(u32::from).collect::<Vec<_>>();
    for spec in NATIVES
        .iter()
        .filter(|s| s.class_name == "IpDrv.InternetLink" && s.function_name != "IsDataPending")
    {
        // SAFETY: these five functions do not dereference the receiver.
        let invoke =
            |c: &mut NativeCall<'_>| unsafe { (spec.handler)(a, ptr::null_mut(), c).unwrap() };
        verify_call(a, &pkg, spec.function_name, |c| match spec.function_name {
            "StringToIpAddr" => {
                let dst = c
                    .value_address(Argument(1), 0)
                    .unwrap()
                    .address
                    .cast::<[i32; 2]>();
                for (text, expected) in [
                    ("127.0.0.1", Some([0x7f000001, 0])),
                    ("192.0.2.1:65535", Some([0xc0000201u32 as i32, 65535])),
                    ("invalid", None),
                    ("192.0.2.1:65536", None),
                    ("256.0.0.1:1", None),
                ] {
                    c.set_string(Argument(0), 0, &wide(text)).unwrap();
                    unsafe {
                        dst.write_unaligned([7, 9]);
                    }
                    invoke(c);
                    assert_eq!(c.boolean(Return, 0).unwrap(), expected.is_some());
                    assert_eq!(unsafe { dst.read_unaligned() }, expected.unwrap_or([7, 9]));
                }
            }
            "IpAddrToString" => {
                unsafe {
                    c.value_address(Argument(0), 0)
                        .unwrap()
                        .address
                        .cast::<[i32; 2]>()
                        .write_unaligned([0xc0000201u32 as i32, 65535]);
                }
                invoke(c);
                assert_eq!(c.string(Return, 0).unwrap(), wide("192.0.2.1:65535"));
            }
            "ParseURL" => {
                c.set_string(
                    Argument(0),
                    0,
                    &wide("unreal://192.0.2.1:7778/TestMap#Start"),
                )
                .unwrap();
                invoke(c);
                assert!(c.boolean(Return, 0).unwrap());
                assert_eq!(c.int(Argument(2), 0).unwrap(), 7778);
                for (i, text) in [(1, "192.0.2.1"), (3, "TestMap"), (4, "Start")] {
                    assert_eq!(c.string(Argument(i), 0).unwrap(), wide(text));
                }
            }
            "GetLocalIP" => {
                invoke(c);
                let addr = unsafe {
                    c.value_address(Argument(0), 0)
                        .unwrap()
                        .address
                        .cast::<[i32; 2]>()
                        .read_unaligned()
                };
                assert_eq!(
                    addr,
                    [
                        u32::from_be(unsafe { hp2_core::unix_identity::get_local_ip() }) as i32,
                        0
                    ]
                );
            }
            "GetLastError" => {
                let expected = std::io::Error::last_os_error().raw_os_error().unwrap();
                invoke(c);
                assert_eq!(c.int(Return, 0).unwrap(), expected);
            }
            _ => unreachable!(),
        });
        writeln!(report, "{} passed", spec.function_name).unwrap();
    }
    owner.shutdown().unwrap();
}

// Bind the tested scalar slots on an isolated, canonical actor while missing
// IpDrv siblings prevent constructing the retail UdpLink through its class.
pub(super) fn verify_udp() {
    use hp2_abi::engine::generated::AActor;
    use hp2_core::name_owner::FindName;
    use std::{
        mem::offset_of,
        net::{Ipv4Addr, UdpSocket},
        time::Duration,
    };
    let (owner, artifacts) = super::reference_owner_with_args("-MULTIHOME=127.0.0.1");
    let a = owner.access();
    let pkg = OwnedPackage::open(a.data_root().join("System/IpDrv.u")).unwrap();
    let class = a.native_class("Engine.Actor").unwrap();
    // SAFETY: this test's private owner has no linked actor instances yet.
    // The two slots reuse distinct, otherwise unused, i32 fields.
    let actor = unsafe {
        for (name, offset) in [
            ("Port", offset_of!(AActor, net_tag)),
            ("DataPending", offset_of!(AActor, extra_tag)),
        ] {
            a.add_cpp_property(
                class.cast(),
                "IntProperty",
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
        let obj = a
            .construct_object(class, a.transient_package(), 0, 0, ptr::null_mut())
            .unwrap();
        assert!(!obj.is_null());
        a.add_root(obj);
        obj
    };
    let invoke = |name: &str, c: &mut NativeCall<'_>| {
        let spec = NATIVES.iter().find(|s| s.function_name == name).unwrap();
        // SAFETY: rooted actor and a call checked against the retail field chain.
        unsafe { (spec.handler)(a, actor, c) }
    };
    let peer = UdpSocket::bind((Ipv4Addr::LOCALHOST, 0)).unwrap();
    peer.set_read_timeout(Some(Duration::from_secs(2))).unwrap();
    let peer_port = i32::from(peer.local_addr().unwrap().port());
    let addr = [0x7f000001, peer_port];
    let mut bound = 0;
    verify_call(a, &pkg, "BindPort", |c| {
        c.set_int(Argument(0), 0, peer_port).unwrap();
        invoke("BindPort", c).unwrap();
        assert_eq!(c.int(Return, 0).unwrap(), 0, "occupied port");
        c.set_int(Argument(0), 0, 0).unwrap();
        invoke("BindPort", c).unwrap();
        bound = u16::try_from(c.int(Return, 0).unwrap()).unwrap();
        assert_ne!(bound, 0);
        assert_eq!(
            unsafe { (*actor.cast::<AActor>()).net_tag },
            i32::from(bound)
        );
        invoke("BindPort", c).unwrap();
        assert_eq!(c.int(Return, 0).unwrap(), 0, "duplicate bind");
    });
    let pending = |expected| {
        verify_call(a, &pkg, "IsDataPending", |c| {
            invoke("IsDataPending", c).unwrap();
            assert_eq!(c.boolean(Return, 0).unwrap(), expected);
            assert_eq!(
                unsafe { (*actor.cast::<AActor>()).extra_tag },
                i32::from(expected)
            );
        })
    };
    let local = (Ipv4Addr::LOCALHOST, bound);
    let address = |c: &NativeCall<'_>| {
        c.value_address(Argument(0), 0)
            .unwrap()
            .address
            .cast::<[i32; 2]>()
    };
    let mut data = [0u8; 256];
    pending(false);
    verify_call(a, &pkg, "SendBinary", |c| {
        unsafe {
            address(c).write_unaligned(addr);
        }
        for n in [-1, 256] {
            c.set_int(Argument(1), 0, n).unwrap();
            assert!(invoke("SendBinary", c).is_err());
        }
        for i in 0..255 {
            c.set_byte(Argument(2), i, 255 - i as u8).unwrap();
        }
        c.set_int(Argument(1), 0, 255).unwrap();
        invoke("SendBinary", c).unwrap();
        assert!(c.boolean(Return, 0).unwrap());
    });
    let (n, source) = peer.recv_from(&mut data).unwrap();
    assert_eq!(source, std::net::SocketAddr::from(local));
    assert_eq!(n, 255);
    for (i, b) in data[..n].iter().enumerate() {
        assert_eq!(*b, 255 - i as u8);
    }
    verify_call(a, &pkg, "SendText", |c| {
        unsafe {
            address(c).write_unaligned(addr);
        }
        c.set_string(Argument(1), 0, &[65, 255, 300]).unwrap();
        invoke("SendText", c).unwrap();
        assert!(c.boolean(Return, 0).unwrap());
    });
    let (n, source) = peer.recv_from(&mut data).unwrap();
    assert_eq!(source, std::net::SocketAddr::from(local));
    assert_eq!(&data[..n], &[65, 255, b'?']);
    peer.send_to(&[0, 1, 254, 255], local).unwrap();
    peer.send_to(&[65, 255], local).unwrap();
    pending(true);
    pending(true);
    verify_call(a, &pkg, "ReadBinary", |c| {
        c.set_byte(Argument(2), 3, 99).unwrap();
        c.set_int(Argument(1), 0, 256).unwrap();
        assert!(invoke("ReadBinary", c).is_err());
        c.set_int(Argument(1), 0, 3).unwrap();
        invoke("ReadBinary", c).unwrap();
        assert_eq!(c.int(Return, 0).unwrap(), 3);
        assert_eq!(unsafe { address(c).read_unaligned() }, addr);
        for (i, b) in [0, 1, 254, 99].into_iter().enumerate() {
            assert_eq!(c.byte(Argument(2), i).unwrap(), b);
        }
    });
    pending(true);
    verify_call(a, &pkg, "ReadText", |c| {
        invoke("ReadText", c).unwrap();
        assert_eq!(c.int(Return, 0).unwrap(), 2);
        assert_eq!(unsafe { address(c).read_unaligned() }, addr);
        assert_eq!(c.string(Argument(1), 0).unwrap(), [65, 255]);
        invoke("ReadText", c).unwrap();
        assert_eq!(c.int(Return, 0).unwrap(), 0);
    });
    pending(false);
    a.remove_root(actor);
    // SAFETY: the owner is still live and the test actor is no longer in use.
    unsafe {
        a.conditional_destroy(actor).unwrap();
    }
    let released = UdpSocket::bind(local).expect("actor destruction must release port");
    drop(released);
    std::fs::write(
        artifacts.join("udp.txt"),
        "loopback bind, binary, text, pending, release passed\n",
    )
    .unwrap();
    owner.shutdown().unwrap();
}
