//! US v76 reflected class storage to the shared native record ABI.
//! Apply after *all* declared fields are laid out, before defaults or inherited
//! links are published. Applying a delta during packing would move later fields twice.
use super::{UBoolProperty, UClass, UProperty};
use crate::core_access::{CoreAccess, RuntimeError, RuntimeResult};
use crate::core_class_specs::NativeRecordKind;
use hp2_abi::engine::generated::{AActor, ALevelInfo, APlayerPawn};
use std::mem::{offset_of, size_of};

// Only the six registered Engine classes with measured layout differences.
// Object-valued Song cannot occupy the native string slot. Put it and the
// additional player music fields after the complete native record instead.
fn position(class: &str, offset: i32, mask: u32) -> (i32, u32) {
    match (class, offset) {
        ("Actor", 72) if mask >= 1 << 30 => (76, mask >> 30),
        ("Actor", 72) if mask >= 1 << 15 => (72, mask << 2),
        ("Actor", 72) if mask >= 1 << 9 => (72, mask << 1),
        ("Actor", 76) => (76, mask << 2),
        ("Actor", 96..104) => (offset + 16, mask), // TickParent slots
        ("Actor", 104..256) => (offset + 32, mask), // ExcludeGameStates
        ("Actor", 256..272) => (offset + 36, mask),
        ("Actor", 432) if mask == 1 << 16 => (476, mask << 1),
        ("Actor", 272..504) => (offset + 44, mask),
        ("Actor", 504..636) => (offset + 48, mask), // SavedPrePivotZ
        ("Actor", 708) if mask == 16 => (708, 32),
        ("Pawn", 1028..1652) => (offset + 8, mask),
        ("Pawn", 1652..=1660) => (offset + 132, mask),
        ("ZoneInfo", 1080..) => (offset + 8, mask),
        ("LevelInfo", 1492) => (size_of::<ALevelInfo>() as i32, mask),
        ("LevelInfo", 1500..) => (offset + 8, mask),
        ("PlayerPawn", 2102) => (2108, mask),
        ("PlayerPawn", 2092..2116) => (size_of::<APlayerPawn>() as i32 + offset - 2092, mask),
        ("PlayerPawn", 2116..2172) => (offset - 4, mask),
        ("Engine", 136..180) => (offset + 16, mask),
        _ => (offset, mask),
    }
}

const _: () = assert!(offset_of!(AActor, brush) == 524 && offset_of!(AActor, level) == 200);

/// # Safety
/// The owner is a live class. The inclusive declared property chain belongs
/// to it and is exclusively linked on the engine thread.
pub(super) unsafe fn adapt(
    access: CoreAccess<'_>,
    owner: *mut UClass,
    mut field: *mut UProperty,
    last: *mut UProperty,
    size: &mut i32,
) -> RuntimeResult<()> {
    // SAFETY: caller checked the live class kind before entering this pass.
    let Some(spec) = (unsafe { access.class_metadata(owner)? }).native_spec else {
        return Ok(());
    };
    if spec.package != "Engine"
        || !matches!(
            spec.short_name,
            "Actor" | "Pawn" | "LevelInfo" | "PlayerPawn" | "ZoneInfo" | "Engine"
        )
    {
        return Ok(());
    }
    while !field.is_null() {
        // SAFETY: field is on the declared property chain. A bool record is
        // accessed only after checking its actual allocation kind.
        unsafe {
            let boolean = access.record_kind(field.cast())? == NativeRecordKind::BoolProperty;
            let mask = if boolean {
                (*field.cast::<UBoolProperty>()).bit_mask
            } else {
                0
            };
            let (offset, mask) = position(spec.short_name, (*field).offset, mask);
            let end = (*field)
                .array_dim
                .checked_mul((*field).element_size)
                .and_then(|span| offset.checked_add(span))
                .ok_or_else(|| RuntimeError::new("HP1 native field extent overflow"))?;
            (*field).offset = offset;
            if boolean {
                (*field.cast::<UBoolProperty>()).bit_mask = mask;
            }
            *size = (*size).max(end);
            if field == last {
                break;
            }
            field = (*field).property_link_next.cast();
        }
    }
    Ok(())
}
