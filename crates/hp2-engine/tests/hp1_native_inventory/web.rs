//! Check the US UWeb parameter chains even while IpDrv blocks a complete load.
use super::calls::{check_chain, frame};
use hp2_core::{
    package_archive::OwnedPackage,
    script_binding::ScriptFieldDescriptor as Field,
    script_call::CallValue::{Argument, Return},
};
use hp2_engine::hp1_web::NATIVES;
use std::{fs, ptr};

const TEXT: Field = Field {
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
const NAME: Field = Field {
    identity: "VariableName",
    ..TEXT
};
const VALUE: Field = Field {
    identity: "Value",
    offset: 16,
    ..TEXT
};
const DEFAULT: Field = Field {
    identity: "DefaultValue",
    offset: 16,
    property_flags: 0x400090,
    ..TEXT
};
const RESULT: Field = Field {
    identity: "ReturnValue",
    offset: 16,
    property_flags: 0x400580,
    ..TEXT
};
const NUMBER: Field = Field {
    identity: "Number",
    kind: "Core.IntProperty",
    offset: 16,
    element_size: 4,
    property_flags: 0x80,
    ..TEXT
};

fn fields(name: &str) -> &'static [Field] {
    match name {
        "AddVariable" => &[NAME, VALUE],
        "GetVariable" => &[
            NAME,
            DEFAULT,
            Field {
                offset: 32,
                ..RESULT
            },
        ],
        "GetVariableNumber" => &[
            NAME,
            NUMBER,
            Field {
                offset: 24,
                ..DEFAULT
            },
            Field {
                offset: 40,
                ..RESULT
            },
        ],
        "GetVariableCount" => &[
            NAME,
            Field {
                identity: "ReturnValue",
                property_flags: 0x580,
                ..NUMBER
            },
        ],
        "DecodeBase64" => &[
            Field {
                identity: "Encoded",
                ..TEXT
            },
            RESULT,
        ],
        "Subst" => &[
            Field {
                identity: "Variable",
                ..TEXT
            },
            VALUE,
            Field {
                identity: "bClear",
                offset: 32,
                kind: "Core.BoolProperty",
                bit_mask: 1,
                property_flags: 0x90,
                ..NUMBER
            },
        ],
        "ClearSubst" => &[],
        "IncludeUHTM" | "IncludeBinaryFile" => &[Field {
            identity: "FileName",
            ..TEXT
        }],
        _ => panic!("Unhandled UWeb method {name}"),
    }
}

fn wide(s: &str) -> Vec<u32> {
    s.chars().map(u32::from).collect()
}

pub(super) fn verify() {
    let (owner, artifacts) = super::reference_owner();
    let a = owner.access();
    let package = OwnedPackage::open(a.data_root().join("System/UWeb.u")).unwrap();
    assert_eq!(NATIVES.len(), 9);
    for spec in NATIVES {
        let class = spec.class_name.strip_prefix("UWeb.").unwrap();
        check_chain(
            &package,
            class,
            spec.function_name,
            fields(spec.function_name),
        );
    }
    let new = |class| {
        let class = a.native_class(class).unwrap();
        // SAFETY: these are canonical Object-derived classes with the
        // ordinary initializer. Keep all instances rooted across calls.
        unsafe {
            let object = a
                .construct_object(class, a.transient_package(), 0, 0, ptr::null_mut())
                .unwrap();
            assert!(!object.is_null());
            a.add_root(object);
            object
        }
    };
    let req = new("UWeb.WebRequest");
    let other = new("UWeb.WebRequest");
    let response = new("UWeb.WebResponse");
    let call = |receiver, name, args: &[&str], number: i32| {
        let spec = NATIVES.iter().find(|s| s.function_name == name).unwrap();
        let mut text = Vec::new();
        let mut count = 0;
        frame(a, fields(name), |c| {
            for (index, value) in args.iter().enumerate() {
                let n = if index == 1 && name == "GetVariableNumber" {
                    2
                } else {
                    index
                };
                c.set_string(Argument(n), 0, &wide(value)).unwrap();
            }
            if name == "GetVariableNumber" {
                c.set_int(Argument(1), 0, number).unwrap();
            } else if name == "Subst" {
                c.set_boolean(Argument(2), 0, number != 0).unwrap();
            }
            // SAFETY: rooted instances, property chains checked against the package above.
            unsafe { (spec.handler)(a, receiver, c) }.unwrap();
            match name {
                "GetVariable" | "GetVariableNumber" | "DecodeBase64" => {
                    text = c.string(Return, 0).unwrap()
                }
                "GetVariableCount" => count = c.int(Return, 0).unwrap(),
                _ => {}
            }
        });
        (text, count)
    };
    call(req, "AddVariable", &["Item", "first"], 0);
    call(req, "AddVariable", &["item", "θ"], 0);
    call(req, "AddVariable", &["other", ""], 0);
    assert_eq!(call(req, "GetVariableCount", &["ITEM"], 0).1, 2);
    assert_eq!(call(other, "GetVariableCount", &["item"], 0).1, 0);
    assert_eq!(
        call(other, "GetVariable", &["item", "fallback"], 0).0,
        wide("fallback")
    );
    assert_eq!(
        call(req, "GetVariable", &["OTHER", "fallback"], 0).0,
        wide("")
    );
    assert_eq!(
        call(req, "GetVariable", &["item", "fallback"], 0).0,
        wide("θ")
    );
    for (index, expected) in [(0, "θ"), (1, "first"), (-1, "fallback"), (2, "fallback")] {
        assert_eq!(
            call(req, "GetVariableNumber", &["Item", "fallback"], index).0,
            wide(expected)
        );
    }
    for (encoded, expected) in [
        ("", ""),
        ("YQ==", "a"),
        ("YWI=", "ab"),
        ("YWJj", "abc"),
        ("YWI6ZA==", "ab:d"),
        ("YQ==dA==", ""),
        ("x", ""),
        ("YQ=?", ""),
        ("YQ=A", ""),
        ("AA==", ""),
        ("YWJjλ", ""),
    ] {
        assert_eq!(call(req, "DecodeBase64", &[encoded], 0).0, wide(expected));
    }
    call(response, "Subst", &["sample", "one"], 0);
    call(response, "Subst", &["sample", "two"], 1);
    call(response, "ClearSubst", &[], 0);
    for o in [req, other, response] {
        a.remove_root(o);
        // SAFETY: each live object is destroyed exactly once, with no active calls.
        unsafe { a.conditional_destroy(o) }.unwrap();
        assert!(a.has_completed_destroy(o));
    }
    owner.shutdown().unwrap();
    fs::write(artifacts.join("web.txt"), "9 parameter chains; two independent requests; repeated form keys; base64; substitutions; teardown\n").unwrap();
}
