//! HP1 stores a Music object on PlayerPawn where HP2 uses a filename.
//! Read the authenticated layout through reflection to avoid aliasing the two.
use super::{CoreAccess, RuntimeError, RuntimeResult, Subsystem, UObject, UViewport};
use hp2_abi::engine::generated::{UBoolProperty, UProperty};
use hp2_core::name_owner::FindName;

pub(super) fn update(
    access: CoreAccess<'_>,
    subsystem: &mut Subsystem,
    gain: f32,
    paused: bool,
) -> RuntimeResult<()> {
    // SAFETY: audio update holds a live viewport and its current player.
    let pawn = unsafe {
        (*(subsystem.viewport as *const UViewport))
            .actor
            .cast::<UObject>()
    };
    if pawn.is_null() || !access.contains_object(pawn) {
        return Err(RuntimeError::new("Missing HP1 music listener"));
    }
    let field = |name: &str, kind: &str, width: usize| -> RuntimeResult<_> {
        let id = access.intern_str(name, FindName::Find)?;
        let ty = access.native_class(kind)?;
        // SAFETY: the current owner retains the object and its reflected class.
        unsafe {
            let p = access
                .find_field((*pawn).class.cast(), id, ty)
                .cast::<UProperty>();
            if p.is_null() || (*p).array_dim != 1 || (*p).element_size != width as i32 {
                return Err(RuntimeError::new("Invalid HP1 music property").with_context(name));
            }
            Ok((p, access.property_address(pawn, p)?))
        }
    };
    let boolean = |name: &str| -> RuntimeResult<_> {
        let (p, address) = field(name, "Core.BoolProperty", 4)?;
        // SAFETY: the lookup required a packed bool with four-byte storage.
        Ok((address.cast::<u32>(), unsafe {
            (*p.cast::<UBoolProperty>()).bit_mask
        }))
    };
    let (_, slot) = field(
        "Song",
        "Core.ObjectProperty",
        std::mem::size_of::<*mut UObject>(),
    )?;
    let (_, transition) = field("Transition", "Core.ByteProperty", 1)?;
    let (_, section) = field("SongSection", "Core.ByteProperty", 1)?;
    let (flags, no_loop) = boolean("bDontLoopSong")?;
    let (status, finished) = boolean("bSongFinished")?;
    // SAFETY: widths and types were checked above. No VM callbacks occur
    // during the mixer update. Packed UE1 fields may be unaligned.
    unsafe {
        let song = slot.cast::<*mut UObject>().read_unaligned();
        let request = transition.read();
        let source = if song.is_null() || section.read() == 255 {
            None
        } else {
            let state = access
                .owner_context::<crate::core_owner::EngineState>()
                .ok_or_else(|| RuntimeError::new("Missing HP1 music owner"))?;
            Some(
                state
                    .hp1_music
                    .borrow()
                    .get(&(song as usize))
                    .cloned()
                    .ok_or_else(|| RuntimeError::new("Missing loaded HP1 music export"))?,
            )
        };
        let ended = subsystem
            .embedded_music(
                source,
                gain,
                flags.read_unaligned() & no_loop == 0,
                paused,
                request != 0,
            )
            .map_err(|error| RuntimeError::new(&error))?;
        if request != 0 {
            transition.write(0);
            status.write_unaligned(status.read_unaligned() & !finished);
        }
        if ended {
            status.write_unaligned(status.read_unaligned() | finished);
        }
    }
    Ok(())
}
