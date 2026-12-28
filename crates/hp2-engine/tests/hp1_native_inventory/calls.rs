//! Check native call fixtures against retail parameter metadata before invocation.
use hp2_core::{
    core_access::CoreAccess,
    package_archive::OwnedPackage,
    script_binding::{ScriptFieldDescriptor as Field, ScriptSignature},
    script_call::{CallStorage, NativeCall},
};

pub(super) fn check_chain(pkg: &OwnedPackage, class: &str, name: &str, fields: &[Field]) {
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
    let function = find(class, name);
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

pub(super) fn frame(
    a: CoreAccess<'_>,
    fields: &'static [Field],
    run: impl FnOnce(&mut NativeCall<'_>),
) {
    let ret = fields.last().filter(|f| f.identity == "ReturnValue");
    let size = fields
        .last()
        .map_or(0, |f| f.offset + f.element_size * f.array_dim);
    let sig = ScriptSignature {
        properties_size: size,
        properties_align: 8,
        parms_size: size as u16,
        num_parms: fields.len() as u8,
        return_value_offset: ret.map_or(u16::MAX, |f| f.offset as u16),
        function_flags: 0x400,
        fields,
    };
    let mut frame = [0u64; 34];
    assert!(size <= size_of_val(&frame));
    let storage = CallStorage {
        address: frame.as_mut_ptr().cast(),
        len: size_of_val(&frame),
    };
    let presence = vec![true; fields.len() - usize::from(ret.is_some())];
    // SAFETY: aligned zeroed POD and empty strings live until after the call.
    let mut call = unsafe { NativeCall::new(&sig, storage, None, &presence, &[]).unwrap() };
    run(&mut call);
    for f in fields.iter().filter(|f| f.kind == "Core.StrProperty") {
        // SAFETY: unique strings in this frame, no external result.
        unsafe {
            a.destroy_owned_fstring(storage.address.add(f.offset).cast())
                .unwrap();
        }
    }
}
