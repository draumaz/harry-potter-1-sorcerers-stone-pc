//! HP1 Editor.BrushBuilder natives. A synchronous Build event emits local
//! editor polygons without depending on a window, level or installed editor.

use crate::{core_owner::EngineState, fpoly};
use hp2_abi::{
    FVector,
    engine::generated::{FPoly, UObject},
};
use hp2_core::{
    canonical_vm_native::FrameFreeNativeSpec,
    core_access::{CoreAccess, RuntimeError, RuntimeResult},
    script_call::{
        CallValue::{Argument, Return},
        NativeCall,
    },
};

/// Geometry in builder-local coordinates. Name indices belong to the caller's Core owner.
#[derive(Default)]
pub struct Brush {
    pub vertices: Vec<FVector>,
    pub polygons: Vec<FPoly>,
    pub group: [u8; 4],
}

#[derive(Default)]
pub(crate) struct Build {
    object: usize,
    brush: Brush,
    merge: bool,
    begun: bool,
    finished: bool,
    rejected: bool,
    pending: Option<Face>,
}

struct Face {
    direction: i32,
    item: [u8; 4],
    flags: u32,
    indices: Vec<i32>,
}

fn error(message: &str) -> RuntimeError {
    RuntimeError::new(message)
}

fn edit<T>(
    access: CoreAccess<'_>,
    object: *mut UObject,
    action: impl FnOnce(&mut Build) -> RuntimeResult<T>,
) -> RuntimeResult<T> {
    let owner = access
        .owner_context::<EngineState>()
        .ok_or_else(|| error("Missing brush engine owner"))?;
    let mut slot = owner
        .brush_build
        .try_borrow_mut()
        .map_err(|_| error("Recursive brush mutation"))?;
    let build = slot
        .as_mut()
        .filter(|b| b.object == object as usize && !b.finished && !b.rejected)
        .ok_or_else(|| error("Brush native outside active builder"))?;
    action(build)
}

impl Build {
    fn vertex(&self, index: i32) -> RuntimeResult<FVector> {
        self.brush
            .vertices
            .get(index as usize)
            .copied()
            .ok_or_else(|| error("Invalid brush vertex index"))
    }

    fn add(&mut self, v: FVector) -> RuntimeResult<i32> {
        if !self.begun || !v.x.is_finite() || !v.y.is_finite() || !v.z.is_finite() {
            return Err(error("Invalid brush vertex"));
        }
        let index = i32::try_from(self.brush.vertices.len())
            .map_err(|_| error("Brush vertex count overflow"))?;
        self.brush.vertices.push(v);
        Ok(index)
    }

    fn finish_face(&mut self, mut face: Face) -> RuntimeResult<()> {
        if !self.begun
            || self.pending.is_some()
            || !(3..=fpoly::MAX_VERTICES).contains(&face.indices.len())
        {
            return Err(error("Invalid brush polygon"));
        }
        if face.direction < 0 {
            face.indices.reverse();
        }
        // FPoly is a POD record, with null actor and texture in a new brush.
        let mut poly: FPoly = unsafe { std::mem::zeroed() };
        poly.i_link = -1;
        poly.i_brush_poly = -1;
        poly.item_name = face.item;
        poly.poly_flags = face.flags;
        poly.num_vertices = face.indices.len() as i32;
        for (slot, index) in poly.vertex.iter_mut().zip(face.indices) {
            *slot = self.vertex(index)?;
        }
        poly.base = poly.vertex[0];
        fpoly::finalize(&mut poly, false, &mut fpoly::NoLog).map_err(|e| error(&e))?;
        self.brush.polygons.push(poly);
        Ok(())
    }
}

// Combine convex neighbours sharing an oppositely oriented edge. An
// incompatible material, concavity or a vertex limit preserves both faces.
fn joined(a: &FPoly, b: &FPoly) -> Option<FPoly> {
    if a.item_name != b.item_name
        || a.poly_flags != b.poly_flags
        || fpoly::dot(a.normal, b.normal) < 0.99999
    {
        return None;
    }
    let left = &a.vertex[..a.num_vertices as usize];
    let right = &b.vertex[..b.num_vertices as usize];
    let n = left.len() + right.len() - 2;
    if n > fpoly::MAX_VERTICES
        || right
            .iter()
            .any(|v| fpoly::point_plane_dist(*v, a.base, a.normal).abs() > 0.001)
    {
        return None;
    }
    for i in 0..left.len() {
        for j in 0..right.len() {
            if left[i] != right[(j + 1) % right.len()] || right[j] != left[(i + 1) % left.len()] {
                continue;
            }
            let mut merged = *a;
            merged.num_vertices = n as i32;
            let ring = left
                .iter()
                .cycle()
                .skip(i + 1)
                .take(left.len() - 1)
                .chain(right.iter().cycle().skip(j + 1).take(right.len() - 1));
            for (dst, src) in merged.vertex.iter_mut().zip(ring) {
                *dst = *src;
            }
            if fpoly::remove_colinears(&mut merged) != 0 && merged.num_vertices >= 3 {
                return Some(merged);
            }
        }
    }
    None
}

fn merge(polys: &mut Vec<FPoly>) {
    let mut i = 0;
    while i < polys.len() {
        if let Some((j, poly)) =
            (i + 1..polys.len()).find_map(|j| joined(&polys[i], &polys[j]).map(|p| (j, p)))
        {
            polys[i] = poly;
            polys.remove(j);
            i = 0;
        } else {
            i += 1;
        }
    }
}

fn face(call: &NativeCall<'_>, count: usize) -> RuntimeResult<Face> {
    Ok(Face {
        direction: call.int(Argument(0), 0)?,
        indices: (1..=count)
            .map(|n| call.int(Argument(n), 0))
            .collect::<RuntimeResult<_>>()?,
        item: call.name(Argument(count + 1), 0)?,
        flags: call.int(Argument(count + 2), 0)? as u32,
    })
}

macro_rules! natives {
    ($($name:literal => $handler:ident),+ $(,)?) => {
        pub static NATIVES: &[FrameFreeNativeSpec] = &[$(FrameFreeNativeSpec {
            class_name:"Editor.BrushBuilder",function_name:$name,native_index:None,
            handler:$handler,default_for:None,
        }),+];
    }
}
natives! {
    "BeginBrush"=>begin, "EndBrush"=>end, "BadParameters"=>bad,
    "Vertex3f"=>vertex3f, "Vertexv"=>vertexv, "GetVertex"=>get_vertex,
    "GetVertexCount"=>vertex_count, "GetPolyCount"=>poly_count,
    "PolyBegin"=>poly_begin, "Polyi"=>poly_i, "PolyEnd"=>poly_end,
    "Poly3i"=>triangle, "Poly4i"=>quad,
}

unsafe fn begin(a: CoreAccess<'_>, o: *mut UObject, c: &mut NativeCall<'_>) -> RuntimeResult<()> {
    edit(a, o, |b| {
        b.brush = Brush::default();
        b.merge = c.boolean(Argument(0), 0)?;
        b.brush.group = c.name(Argument(1), 0)?;
        b.begun = true;
        b.pending = None;
        Ok(())
    })
}
unsafe fn end(a: CoreAccess<'_>, o: *mut UObject, c: &mut NativeCall<'_>) -> RuntimeResult<()> {
    edit(a, o, |b| {
        if !b.begun || b.pending.is_some() || b.brush.polygons.is_empty() {
            return Err(error("Incomplete brush"));
        }
        if b.merge {
            merge(&mut b.brush.polygons);
        }
        b.finished = true;
        c.set_boolean(Return, 0, true)
    })
}
unsafe fn bad(a: CoreAccess<'_>, o: *mut UObject, c: &mut NativeCall<'_>) -> RuntimeResult<()> {
    let msg = c.string(Argument(0), 0)?;
    a.log_native_call(c, "Warning", &msg)?;
    edit(a, o, |b| {
        b.rejected = true;
        c.set_boolean(Return, 0, false)
    })
}
unsafe fn vertex3f(
    a: CoreAccess<'_>,
    o: *mut UObject,
    c: &mut NativeCall<'_>,
) -> RuntimeResult<()> {
    let v = FVector {
        x: c.float(Argument(0), 0)?,
        y: c.float(Argument(1), 0)?,
        z: c.float(Argument(2), 0)?,
    };
    c.set_int(Return, 0, edit(a, o, |b| b.add(v))?)
}
unsafe fn vertexv(a: CoreAccess<'_>, o: *mut UObject, c: &mut NativeCall<'_>) -> RuntimeResult<()> {
    let v = c.vector(Argument(0), 0)?;
    c.set_int(Return, 0, edit(a, o, |b| b.add(v))?)
}
unsafe fn get_vertex(
    a: CoreAccess<'_>,
    o: *mut UObject,
    c: &mut NativeCall<'_>,
) -> RuntimeResult<()> {
    let index = c.int(Argument(0), 0)?;
    c.set_vector(Return, 0, edit(a, o, |b| b.vertex(index))?)
}
unsafe fn vertex_count(
    a: CoreAccess<'_>,
    o: *mut UObject,
    c: &mut NativeCall<'_>,
) -> RuntimeResult<()> {
    edit(a, o, |b| {
        c.set_int(Return, 0, b.brush.vertices.len() as i32)
    })
}
unsafe fn poly_count(
    a: CoreAccess<'_>,
    o: *mut UObject,
    c: &mut NativeCall<'_>,
) -> RuntimeResult<()> {
    edit(a, o, |b| {
        c.set_int(Return, 0, b.brush.polygons.len() as i32)
    })
}
unsafe fn triangle(
    a: CoreAccess<'_>,
    o: *mut UObject,
    c: &mut NativeCall<'_>,
) -> RuntimeResult<()> {
    edit(a, o, |b| b.finish_face(face(c, 3)?))
}
unsafe fn quad(a: CoreAccess<'_>, o: *mut UObject, c: &mut NativeCall<'_>) -> RuntimeResult<()> {
    edit(a, o, |b| b.finish_face(face(c, 4)?))
}
unsafe fn poly_begin(
    a: CoreAccess<'_>,
    o: *mut UObject,
    c: &mut NativeCall<'_>,
) -> RuntimeResult<()> {
    edit(a, o, |b| {
        if !b.begun || b.pending.is_some() {
            return Err(error("Unexpected PolyBegin"));
        }
        b.pending = Some(face(c, 0)?);
        Ok(())
    })
}
unsafe fn poly_i(a: CoreAccess<'_>, o: *mut UObject, c: &mut NativeCall<'_>) -> RuntimeResult<()> {
    edit(a, o, |b| {
        let f = b
            .pending
            .as_mut()
            .ok_or_else(|| error("Polyi without PolyBegin"))?;
        if f.indices.len() == fpoly::MAX_VERTICES {
            return Err(error("Brush polygon exceeds vertex limit"));
        }
        f.indices.push(c.int(Argument(0), 0)?);
        Ok(())
    })
}
unsafe fn poly_end(
    a: CoreAccess<'_>,
    o: *mut UObject,
    _: &mut NativeCall<'_>,
) -> RuntimeResult<()> {
    edit(a, o, |b| {
        let face = b
            .pending
            .take()
            .ok_or_else(|| error("PolyEnd without PolyBegin"))?;
        b.finish_face(face)
    })
}

/// Run an HP1 editor builder with its package defaults on the reference VM.
#[cfg(feature = "hp1-reference")]
pub fn build(access: CoreAccess<'_>, name: &str) -> RuntimeResult<Brush> {
    use hp2_abi::engine::generated::UFunction;
    use hp2_core::name_owner::FindName;
    use std::ptr;
    if !access.is_hp1() || name.is_empty() || !name.bytes().all(|b| b.is_ascii_alphanumeric()) {
        return Err(error("Invalid HP1 builder"));
    }
    let owner = access
        .owner_context::<EngineState>()
        .ok_or_else(|| error("Missing brush engine owner"))?;
    if owner.brush_build.borrow().is_some() {
        return Err(error("Recursive brush build"));
    }
    let path = access.data_root().join("System/Editor.u");
    // SAFETY: use the current owner's package and only load subclasses of BrushBuilder.
    let linker = unsafe { access.get_package_linker(&path, 1, ptr::null_mut(), None)? };
    let actual = access.linker_package_path(linker)?;
    let resolve = |path| std::fs::canonicalize(path).map_err(|_| error("Missing editor package"));
    if resolve(path)? != resolve(actual)? {
        return Err(error("Editor package path mismatch"));
    }
    let mut class = access.native_class("Core.Object")?;
    for short in ["BrushBuilder", name] {
        let id: Vec<_> = format!("Editor.{short}").chars().map(u32::from).collect();
        class = unsafe { access.static_load_class(class, ptr::null_mut(), &id, 1)? };
        if class.is_null() {
            return Err(error("Unknown brush class"));
        }
    }
    // SAFETY: validate the receiver's reflected event and its sole bool result
    // before providing the VM with four-byte parameter and result buffers.
    let function = unsafe {
        access.find_field(
            class.cast(),
            access.intern_str("Build", FindName::Find)?,
            access.native_class("Core.Function")?,
        )
    }
    .cast::<UFunction>();
    if function.is_null()
        || unsafe {
            (*function).parms_size != 4
                || (*function).num_parms != 1
                || (*function).return_value_offset != 0
                || access
                    .find_field(
                        function.cast(),
                        access.intern_str("ReturnValue", FindName::Find)?,
                        access.native_class("Core.BoolProperty")?,
                    )
                    .is_null()
        }
    {
        return Err(error("Invalid brush Build signature"));
    }
    let object = unsafe {
        access.construct_object(class, access.transient_package(), 0, 0, ptr::null_mut())?
    };
    if object.is_null() {
        return Err(error("Missing brush instance"));
    }
    // SAFETY: root the fresh object for the entire synchronous script call.
    unsafe {
        access.add_root(object);
    }
    owner.brush_build.replace(Some(Build {
        object: object as usize,
        ..Build::default()
    }));
    let mut params = 0i32;
    let mut result = 0i32;
    let outcome = unsafe {
        access.execute_event(
            object,
            function,
            (&raw mut params).cast(),
            (&raw mut result).cast(),
        )
    };
    access.remove_root(object);
    let state = owner
        .brush_build
        .take()
        .ok_or_else(|| error("Missing brush state"))?;
    outcome?;
    if result == 0 || !state.finished || state.rejected {
        return Err(error("Brush Build rejected"));
    }
    Ok(state.brush)
}
