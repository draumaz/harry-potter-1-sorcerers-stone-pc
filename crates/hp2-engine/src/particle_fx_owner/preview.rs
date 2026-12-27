//! Display particles outside the 4:3 gameplay view. A visible emitter can
//! remain outside that view for many steps. Carry its visual age and emission
//! residue forward without touching the actor, its live list or the game RNG.

use super::{AParticleFX, CoreAccess, CoreFxOps, FBox, FVector, RuntimeResult, lists, particle_fx};
use crate::particle::ParticleList;
use hp2_abi::engine::generated::FRotator;
use hp2_core::rng_private::PresentationRng;
use std::{cell::RefCell, rc::Rc};

pub(crate) type DisplayList = Rc<RefCell<Preview>>;

pub(crate) struct Preview {
    pub(crate) particles: ParticleList,
    pub(super) bounds: FBox,
    pub(super) rng: PresentationRng,
    pub(super) wind: crate::wind::IntRandom,
    emission: Emission,
}

/// Only the source update's integration state survives between draws. Read
/// position, script settings and object references from the live actor.
struct Emission {
    elapsed: f32,
    delay: f32,
    residue: f32,
    count: i32,
    priority: i32,
    last_update: FVector,
    last_emit: FVector,
    rotation: FRotator,
}

impl Emission {
    fn from_effect(fx: &AParticleFX) -> Self {
        Self {
            elapsed: fx.elapsed_time,
            delay: fx.emit_delay,
            residue: fx.emission_residue,
            count: fx.particles_emitted,
            priority: fx.current_priority_tag,
            last_update: fx.last_update_location,
            last_emit: fx.last_emit_location,
            rotation: fx.last_update_rotation,
        }
    }

    fn apply(&self, fx: &mut AParticleFX) {
        fx.elapsed_time = self.elapsed;
        fx.emit_delay = self.delay;
        fx.emission_residue = self.residue;
        fx.particles_emitted = self.count;
        fx.current_priority_tag = self.priority;
        fx.last_update_location = self.last_update;
        fx.last_emit_location = self.last_emit;
        fx.last_update_rotation = self.rotation;
    }
}

impl Preview {
    fn new(fx: &AParticleFX, particles: &ParticleList, bounds: FBox, wind: crate::wind::IntRandom) -> Self {
        Self {
            particles: particles.clone(),
            bounds,
            rng: PresentationRng::snapshot(),
            wind,
            emission: Emission::from_effect(fx),
        }
    }
}

/// # Safety
/// The emitter and its source list remain live for this synchronous draw.
/// The local actor copy is never registered, destroyed or given to scripts.
pub(crate) unsafe fn for_draw(
    access: CoreAccess<'_>,
    actor: *mut AParticleFX,
) -> RuntimeResult<Option<DisplayList>> {
    // SAFETY: the particle provider verified the class and lifetime.
    let mut fx = unsafe { *actor };
    let list = fx.particle_list;
    if list.is_null() || fx.age <= fx.elapsed_time {
        return Ok(None);
    }
    // Repeated presentations between simulation steps may only observe
    // the latest copy, including when no visual copy has been created.
    let existing = lists::state_mut(access, list)?.preview.clone();
    if crate::core_owner::presentation_only(access) {
        return Ok(existing);
    }
    let visual = match existing {
        Some(current) => current,
        None => {
            let bounds = lists::world_box(access, list)?;
            // SAFETY: the Engine owns the wind registry throughout the frame.
            // Copy it before any update can make a nested wind query.
            let wind = unsafe { (*crate::wind_owner::random_storage(access)?).clone() };
            let mut live = lists::state_mut(access, list)?;
            let display = Rc::new(RefCell::new(Preview::new(&fx, &live.particles, bounds, wind)));
            live.preview = Some(display.clone());
            display
        }
    };
    visual.borrow().emission.apply(&mut fx);
    if fx.age > fx.elapsed_time {
        let mut ops = CoreFxOps::new(access);
        ops.preview = Some(visual.clone());
        // SAFETY: all list writes, lifecycle calls and random draws in this
        // scope are routed to the display copy. No arena borrow spans a leaf.
        let previous = fx.elapsed_time;
        let result = unsafe { particle_fx::update(&mut fx, 0.0, &ops) };
        let alive = ops.finish(result)?;
        let mut state = visual.borrow_mut();
        state.emission = Emission::from_effect(&fx);
        if !alive {
            state.particles.remove_all();
        }
        if std::env::var_os("HP1_EFFECT_TRACE").is_some() {
            let index = fx.base.index;
            let elapsed = fx.elapsed_time;
            let count = state.particles.size();
            eprintln!("<HP1_EFFECT> actor={index} start={previous} end={elapsed} particles={count}");
        }
    }
    Ok(Some(visual))
}

#[cfg(test)]
mod tests {
    use super::*;
    use hp2_abi::engine::generated::UParticle;

    #[test]
    fn hp1_visual_particles_have_separate_storage_and_cursors() {
        // SAFETY: inert, zero-initialized ABI values. No object or service
        // pointers are followed by the list copy or its cursor operations.
        let (fx, particle, bounds): (AParticleFX, UParticle, FBox) = unsafe { std::mem::zeroed() };
        let mut list = ParticleList::new();
        list.add(&particle);
        list.add(&particle);
        let first = list.start();
        let mut view = Preview::new(&fx, &list, bounds, crate::wind::IntRandom::new());
        let copy = view.particles.start();
        assert_ne!(first, copy);
        // SAFETY: both pointers name live, distinct list nodes.
        unsafe {
            (*copy).age = 0.25;
            assert_eq!((*first).age, 0.0);
        }
        view.particles.remove_all();
        assert_eq!(view.particles.size(), 0);
        assert_eq!(list.size(), 2);
        assert!(!list.next_particle().is_null());
        assert!(list.next_particle().is_null());
    }

    #[test]
    fn hp1_visual_emission_keeps_current_actor_position_and_age() {
        // SAFETY: the inert ABI fixture is used only for scalar field access.
        let mut source: AParticleFX = unsafe { std::mem::zeroed() };
        source.elapsed_time = 0.25;
        source.emission_residue = 0.5;
        source.particles_emitted = 3;
        let stored = Emission::from_effect(&source);
        source.elapsed_time = 1.0;
        source.age = 1.5;
        source.base.location.x = 25.0;
        source.emission_residue = 0.0;
        source.particles_emitted = 12;
        let mut visual = source;
        stored.apply(&mut visual);
        let values = (visual.age, visual.base.location.x, visual.elapsed_time,
                      visual.emission_residue, visual.particles_emitted);
        assert_eq!(values, (1.5, 25.0, 0.25, 0.5, 3));
        let live = (source.elapsed_time, source.emission_residue, source.particles_emitted);
        assert_eq!(live, (1.0, 0.0, 12));
    }
}
