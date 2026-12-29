//! HP1's title and settings still belong to FEBook. Extend its artwork into
//! the physical viewport and lay out buttons in the same units as UWindow.
//! Never retain a script, device, or canvas pointer between calls.
use std::cell::Cell;

use hp2_abi::engine::generated::{UCanvas, UClient, UObject};
use hp2_core::core_access::{CoreAccess, RuntimeError, RuntimeResult};

use crate::{
    canvas_text::{self, CanvasTextHost, Hp2CanvasView, Hp2Plane},
    settings_config,
    settings_policy::SettingsPatch,
    stock_graphics_menu::{children, live, object, objects, prop, read_boolean},
    stock_graphics_settings::{self, Change},
    ui_host::class_name_of,
};

mod art;
mod typography;
pub(super) use art::{Assets, paint};
use typography::{Face, Label};
pub(super) use typography::{Text, TextHost, ink_line};

pub(super) enum Paint<'a> {
    Backdrop(Frame),
    Type(Text<'a>),
}

const ROW_TOP: f32 = 360.0;
const ROW_HEIGHT: f32 = 22.0;
const ROW_LEFT: f32 = 226.0;
const ROW_WIDTH: f32 = 188.0;
const CAP_LEFT: f32 = 148.0;
const CAP_TOP: f32 = 52.0;
const CAP_WIDTH: f32 = 148.0;
const CAP_HEIGHT: f32 = 25.0;
const METER_LEFT: f32 = 468.0;
const METER_WIDTH: f32 = 108.0;
const RATES: [i32; 5] = [30, 60, 120, 144, 0];

#[derive(Clone, Copy, PartialEq, Eq)]
enum Page {
    Publisher,
    Legal,
    Title,
    Options,
    Parchment,
}

impl Page {
    fn is_splash(self) -> bool {
        matches!(self, Self::Publisher | Self::Legal)
    }
}

#[derive(Clone, Copy)]
pub(super) struct Frame {
    page: Page,
    origin: [f32; 2],
    scale: f32,
    mouse: [f32; 2],
    rate: i32,
    pinned: bool,
    show_fps: bool,
    bitmap: bool,
    modal: bool,
    painted: bool,
}

impl Frame {
    fn row(self) -> Option<usize> {
        let [x, y] = self.mouse;
        if !(ROW_LEFT..ROW_LEFT + ROW_WIDTH).contains(&x)
            || !(ROW_TOP..ROW_TOP + 4.0 * ROW_HEIGHT).contains(&y)
        {
            return None;
        }
        Some(((y - ROW_TOP) / ROW_HEIGHT) as usize)
    }

    fn over_meter([x, y]: [f32; 2]) -> bool {
        (METER_LEFT..METER_LEFT + METER_WIDTH).contains(&x)
            && (CAP_TOP..CAP_TOP + CAP_HEIGHT).contains(&y)
    }

    fn rate_step([x, y]: [f32; 2]) -> Option<bool> {
        if !(CAP_LEFT..CAP_LEFT + CAP_WIDTH).contains(&x)
            || !(CAP_TOP..CAP_TOP + CAP_HEIGHT).contains(&y)
        {
            return None;
        }
        // The left arrow steps back. The value, label and right arrow advance.
        Some(!(CAP_LEFT + 55.0..CAP_LEFT + 78.0).contains(&x))
    }
}

fn pinned(a: CoreAccess<'_>) -> bool {
    a.owner_context::<crate::core_owner::EngineState>()
        .is_some_and(|state| state.hp1_frame_limit_pinned.get())
}

fn next_rate(current: i32, forward: bool) -> i32 {
    if forward {
        if current == 0 {
            return RATES[0];
        }
        RATES.into_iter().find(|&v| v > current).unwrap_or(0)
    } else {
        RATES
            .into_iter()
            .rev()
            .find(|&v| v > 0 && (current == 0 || v < current))
            .unwrap_or(0)
    }
}

thread_local! {
    static ACTIVE: Cell<Option<Frame>> = const { Cell::new(None) };
}

pub(super) struct Scope(Option<Frame>);
impl Drop for Scope {
    fn drop(&mut self) {
        ACTIVE.set(self.0);
    }
}

struct PageView {
    page: *mut UObject,
    kind: Page,
    mouse: [f32; 2],
    modal: bool,
}

// SAFETY: caller provides a live UWindow object. prop checks the reflected
// class, width and offset within its allocation before returning the slot.
unsafe fn number(a: CoreAccess<'_>, o: *mut UObject, name: &str) -> RuntimeResult<*mut f32> {
    unsafe { prop(a, o, name, "Core.FloatProperty", size_of::<f32>()).map(|p| p.cast()) }
}

/// # Safety
/// The console and its reflected children belong to this active Core call.
unsafe fn page_view(a: CoreAccess<'_>, console: *mut UObject) -> RuntimeResult<Option<PageView>> {
    // HP2_STOCK_MENUS is always set by HP1 to retain FEBook's scripts.
    if !a.is_hp1() || !live(a, console) || std::env::var_os("HP1_STOCK_MENUS").is_some() {
        return Ok(None);
    }
    // SAFETY: follow only validated object slots and check liveness at every hop.
    unsafe {
        let book = object(a, console, "menuBook")?;
        if !live(a, book) || !read_boolean(a, book, "bIsOpen")? {
            return Ok(None);
        }
        // The opening cards have no current UWindow page. FEBook still owns
        // timing, input, skipping, and the transition to the title.
        if read_boolean(a, book, "bShowSplash")? {
            let index = prop(
                a,
                book,
                "curSplashScreen",
                "Core.IntProperty",
                size_of::<i32>(),
            )?
            .cast::<i32>()
            .read_unaligned();
            let kind = match index {
                0 => Page::Publisher,
                1 => Page::Legal,
                _ => return Ok(None),
            };
            return Ok(Some(PageView {
                page: book,
                kind,
                mouse: [-1.; 2],
                modal: false,
            }));
        }
        let page = object(a, book, "curPage")?;
        if !live(a, page) || !read_boolean(a, page, "bWindowVisible")? {
            return Ok(None);
        }
        let kind = match class_name_of(a, page).as_str() {
            "FEMainPage" => Page::Title,
            "FEOptionsPage" => Page::Options,
            "FESlotPage" | "FEQuidMatchPage" | "FEReportPage" | "FEFolioPage" => Page::Parchment,
            _ => return Ok(None),
        };
        let root = object(a, page, "Root")?;
        if !live(a, root) {
            return Ok(None);
        }
        let modal = object(a, root, "ModalWindow")?;
        let modal = live(a, modal) && read_boolean(a, modal, "bWindowVisible")?;
        let mouse = if modal {
            [-1.0; 2]
        } else {
            [
                number(a, root, "MouseX")?.read_unaligned(),
                number(a, root, "MouseY")?.read_unaligned(),
            ]
        };
        Ok(Some(PageView {
            page,
            kind,
            mouse,
            modal,
        }))
    }
}

/// # Safety
/// FEBook owns the page and children for this synchronous paint.
unsafe fn align_title(a: CoreAccess<'_>, page: *mut UObject) -> RuntimeResult<()> {
    // The four native buttons overlap by three units. Give each the full
    // visible row and leave navigation, hotkeys and notifications to the game.
    let controls = unsafe { children(a, page) };
    if controls.len() != 4 || controls.iter().any(|(_, class)| class != "UWindowButton") {
        return Ok(());
    }
    // Clicking raises a button to the end of the sibling list before mouse
    // release. Keep the authored WinTop so a press cannot reorder the rows.
    for (control, _) in controls {
        // SAFETY: children checked liveness. The region contains only verified
        // floats, and there is no VM callback between resolution and write.
        unsafe {
            let left = number(a, control, "WinLeft")?;
            let width = number(a, control, "WinWidth")?;
            let height = number(a, control, "WinHeight")?;
            left.write_unaligned(ROW_LEFT);
            width.write_unaligned(ROW_WIDTH);
            height.write_unaligned(ROW_HEIGHT);
        }
    }
    Ok(())
}

/// # Safety
/// All three objects must be live for the console's PostRender dispatch.
pub(super) unsafe fn begin(
    a: CoreAccess<'_>,
    console: *mut UObject,
    canvas: *mut UCanvas,
    scale: f32,
) -> RuntimeResult<Scope> {
    let scope = Scope(ACTIVE.replace(None));
    let Some(view) = (unsafe { page_view(a, console)? }) else {
        return Ok(scope);
    };
    let (rate, pinned, show_fps) = match view.kind {
        Page::Title => {
            unsafe {
                align_title(a, view.page)?;
            }
            (0, false, false)
        }
        Page::Options => {
            // SAFETY: objects checks the engine, viewport and owning client.
            let (engine, client) = unsafe { objects(a, view.page)? };
            let rate = unsafe { (*engine).frame_rate_limit.round() as i32 };
            (rate, pinned(a), unsafe {
                (*client.cast::<UClient>()).show_fps()
            })
        }
        Page::Parchment | Page::Publisher | Page::Legal => (0, false, false),
    };
    // SAFETY: the caller verified the canonical canvas and set its origin
    // before this synchronous console call. UWindow mouse coordinates already
    // include the inverse transform, including letterboxing on taller panels.
    let origin = unsafe { [(*canvas).org_x, (*canvas).org_y] };
    ACTIVE.set(Some(Frame {
        page: view.kind,
        origin,
        scale,
        mouse: view.mouse,
        rate,
        pinned,
        show_fps,
        bitmap: std::env::var_os("HP1_BITMAP_TEXT").is_some(),
        modal: view.modal,
        painted: false,
    }));
    Ok(scope)
}

/// # Safety
/// Called for a live console in the engine's synchronous input route.
pub(super) unsafe fn key_event(
    a: CoreAccess<'_>,
    console: *mut UObject,
    code: i32,
    action: i32,
) -> RuntimeResult<bool> {
    if action != crate::input::IST_PRESS || !matches!(code, 1 | 2 | 37 | 39 | 236 | 237) {
        return Ok(false);
    }
    let Some(view) = (unsafe { page_view(a, console)? }) else {
        return Ok(false);
    };
    if view.kind != Page::Options {
        return Ok(false);
    }
    if Frame::over_meter(view.mouse) {
        // The counter is drawn into the same frame as the game by fps_block.
        // SAFETY: objects verifies the live viewport's owning SDL client.
        let (_, client) = unsafe { objects(a, view.page)? };
        let client = client.cast::<UClient>();
        let show = !unsafe { (*client).show_fps() };
        let change = SettingsPatch {
            show_fps: Some(show),
            ..Default::default()
        };
        match settings_config::apply(a, &change) {
            Ok(_) => {
                // SAFETY: the staged INI update does not dispatch script.
                unsafe {
                    (*client).set_show_fps(show);
                }
                eprintln!("HP1: saved FPS counter {show}");
            }
            Err(error) => eprintln!("HP1: could not change FPS counter: {error:?}"),
        }
        return Ok(true);
    }
    let Some(step) = Frame::rate_step(view.mouse) else {
        return Ok(false);
    };
    if pinned(a) {
        return Ok(true);
    }
    let forward = match code {
        2 | 37 | 237 => false,
        39 | 236 => true,
        _ => step,
    };
    // SAFETY: resolve from this page each time. The shared setting commits
    // the INI before changing the live limiter, with no intervening script.
    let (engine, client) = unsafe { objects(a, view.page)? };
    let current = unsafe { (*engine).frame_rate_limit.round() as i32 };
    let rate = next_rate(current, forward);
    match unsafe { stock_graphics_settings::apply(a, engine, client, Change::FrameLimit(rate)) } {
        Ok(()) => eprintln!("HP1: saved frame limit {rate} FPS"),
        Err(error) => eprintln!("HP1: could not change frame limit: {error:?}"),
    }
    Ok(true)
}

/// # Safety
/// Invoked only with the same live canvas and render graph as its text draw.
pub(super) unsafe fn paint_backdrop(
    a: CoreAccess<'_>,
    canvas: *mut UCanvas,
    view: &Hp2CanvasView,
) -> RuntimeResult<()> {
    let Some(mut menu) = ACTIVE.get() else {
        return Ok(());
    };
    if menu.painted || view.has_frame == 0 || menu.page.is_splash() {
        return Ok(());
    }
    menu.painted = true;
    ACTIVE.set(Some(menu));
    unsafe { draw_backdrop(a, canvas, menu) }
}

/// Opening cards are texture-only. Paint after the last original tile so a
/// missing image leaves exactly the retail card, including its legal text.
///
/// # Safety
/// The console's draw interval and canvas are still active.
pub(super) unsafe fn finish(a: CoreAccess<'_>, canvas: *mut UCanvas) -> RuntimeResult<()> {
    if let Some(menu) = ACTIVE.get().filter(|m| m.page.is_splash()) {
        unsafe { draw_backdrop(a, canvas, menu)? };
    }
    Ok(())
}

unsafe fn draw_backdrop(a: CoreAccess<'_>, canvas: *mut UCanvas, menu: Frame) -> RuntimeResult<()> {
    if !menu.scale.is_finite() || menu.scale <= 0.0 {
        return Err(RuntimeError::new("Invalid HP1 menu scale"));
    }
    // SAFETY: the renderer consumes the frame while the canvas is locked.
    unsafe {
        crate::render_device_owner::hp1_menu_art(
            a,
            (*canvas).viewport.cast(),
            (*canvas).frame.cast(),
            Paint::Backdrop(menu),
        )
        .map(|_| ())
    }
}

const fn color(r: f32, g: f32, b: f32) -> Hp2Plane {
    Hp2Plane {
        x: r,
        y: g,
        z: b,
        w: 1.0,
    }
}

fn text_is(text: &[u16], expected: &str) -> bool {
    text.strip_suffix(&[0])
        .unwrap_or(text)
        .iter()
        .copied()
        .eq(expected.encode_utf16())
}

fn label(
    host: &mut impl TextHost,
    mut view: Hp2CanvasView,
    menu: Frame,
    x: f32,
    value: &str,
    ink: Hp2Plane,
) {
    if !menu.bitmap
        && host.typeset(Text::Label(Label {
            value,
            face: Face::Body,
            anchor: [
                menu.origin[0] + x * menu.scale,
                menu.origin[1] + (CAP_TOP + CAP_HEIGHT * 0.5) * menu.scale,
            ],
            align: 0.5,
            size: 12.0 * menu.scale,
            max_width: 49.0 * menu.scale,
            color: ink,
        }))
    {
        return;
    }
    let text: Vec<_> = value.encode_utf16().chain([0]).collect();
    view.clip_x = view.frame_fx;
    view.clip_y = view.frame_fy;
    view.center = 0;
    view.color = ink;
    let (width, height) = canvas_text::native_str_len(host, &mut view, &text);
    view.org_x = (menu.origin[0] + x * menu.scale - width as f32 * 0.5).round();
    view.org_y =
        (menu.origin[1] + (CAP_TOP + CAP_HEIGHT * 0.5) * menu.scale - height as f32 * 0.5).round();
    view.cur_x = 0.0;
    view.cur_y = 0.0;
    canvas_text::native_draw_text_clipped(host, &mut view, &text, false);
}

// UWindow supplies the visible strings and the live clipping rectangles.
// Align the two columns by their inside edges, independently of the old
// bitmap's pixel width. Keep unknown controls and popup lists on their own
// paint path, including their clipping and hotkeys.
fn option_text(host: &mut impl TextHost, menu: Frame, view: Hp2CanvasView, text: &[u16]) -> bool {
    if menu.bitmap || menu.modal || view.font.is_null() || view.has_frame == 0 {
        return false;
    }
    let s = menu.scale;
    let x = (view.org_x - menu.origin[0]) / s;
    let y = (view.org_y - menu.origin[1] + view.clip_y * 0.5) / s;
    let width = view.clip_x / s;
    let value = String::from_utf16_lossy(text.strip_suffix(&[0]).unwrap_or(text));
    let near = |a: f32, b: f32| (a - b).abs() < 1.0;
    let mut face = Face::Body;
    let (cx, cy, align, size, limit) = match value.as_str() {
        "Options" if y < 50. => {
            face = Face::Heading;
            (320., 38., 0.5, 17., 128.)
        }
        "Video" | "Controls" | "Audio" => {
            face = Face::Heading;
            let (center, baseline) = match value.as_str() {
                "Video" => (98., 64.5),
                "Controls" => (396., 64.5),
                _ => (226., 331.),
            };
            (center, baseline, 0.5, 12.2, 102.)
        }
        "Low" | "High" if y > 296. && y < 314. => (x, y, 0., 11., 40.),
        _ if near(x, 45.) && (near(width, 248.) || near(width, 252.)) => (139., y, 1., 12., 90.),
        _ if near(x, 161.) && near(width, 118.) => (167., y, 0., 12.2, 121.),
        _ if near(x, 329.) && near(width, 134.) => (337., y, 0., 12.2, 124.),
        _ if near(x, 484.) && near(width, 89.) => (482., y + 2., 0., 12., 93.),
        _ if near(x, 329.) && near(width, 160.) => (346., y, 0., 12., 154.),
        _ => return false,
    };
    host.typeset(Text::Label(Label {
        value: &value,
        face,
        anchor: [menu.origin[0] + cx * s, menu.origin[1] + cy * s],
        align,
        size: size * s,
        max_width: limit * s,
        color: view.color,
    }))
}

pub(super) fn draw_clipped(
    host: &mut impl TextHost,
    canvas: &mut Hp2CanvasView,
    text: &[u16],
    check_hotkey: bool,
) {
    let Some(menu) = ACTIVE.get() else {
        return canvas_text::native_draw_text_clipped(host, canvas, text, check_hotkey);
    };
    let mut view = *canvas;
    let s = menu.scale;
    let y = (view.org_y - menu.origin[1]) / s;
    match menu.page {
        Page::Title => {
            let index = ((y - ROW_TOP) / ROW_HEIGHT).round();
            if (0.0..4.0).contains(&index) && (view.clip_x / s - ROW_WIDTH).abs() < 1.0 {
                let active = menu.row() == Some(index as usize);
                view.color = if active {
                    color(1.0, 0.85, 0.38)
                } else {
                    color(1.0, 0.97, 0.88)
                };
                if !menu.bitmap
                    && host.typeset(Text::Label(Label {
                        value: &String::from_utf16_lossy(text.strip_suffix(&[0]).unwrap_or(text)),
                        face: Face::Heading,
                        anchor: [
                            menu.origin[0] + 320. * s,
                            menu.origin[1] + (ROW_TOP + (index + 0.5) * ROW_HEIGHT) * s,
                        ],
                        align: 0.5,
                        size: 16.6 * s,
                        max_width: 130. * s,
                        color: view.color,
                    }))
                {
                    return;
                }
            } else if menu.modal && (y - 216.0).abs() < 1.0 && (view.clip_x / s - 194.0).abs() < 1.0
            {
                view.color = color(1.0, 0.94, 0.74);
                view.org_x += 28.0 * s;
                view.org_y += 18.0 * s;
            }
        }
        Page::Options => {
            if text_is(text, "Video") {
                view.org_x = menu.origin[0] + 84.0 * s;
                view.color = color(0.26, 0.10, 0.27);
                let ink = color(1.0, 0.88, 0.56);
                let value = if menu.rate == 0 {
                    "Uncapped".to_owned()
                } else {
                    menu.rate.to_string()
                };
                label(host, view, menu, CAP_LEFT + 28.0, "FPS cap", ink);
                label(host, view, menu, METER_LEFT + 34.0, "Show FPS", ink);
                label(
                    host,
                    view,
                    menu,
                    METER_LEFT + 84.0,
                    if menu.show_fps { "On" } else { "Off" },
                    color(1.0, 0.98, 0.87),
                );
                label(
                    host,
                    view,
                    menu,
                    CAP_LEFT + 102.0,
                    &value,
                    color(1.0, 0.98, 0.87),
                );
            } else if text_is(text, "Controls") || text_is(text, "Audio") {
                view.color = color(0.26, 0.10, 0.27);
            } else if text_is(text, "Options") && y < 45.0 {
                view.org_x += s * 11.0;
            }
            if option_text(host, menu, view, text) {
                return;
            }
        }
        Page::Parchment | Page::Publisher | Page::Legal => {}
    }
    canvas_text::native_draw_text_clipped(host, &mut view, text, check_hotkey);
    // The clipped text primitive writes back only its large-font remap.
    canvas.font = view.font;
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn cap_cycles_in_both_directions_and_accepts_monitor_defaults() {
        for (i, rate) in RATES.iter().copied().enumerate() {
            let next = RATES[(i + 1) % RATES.len()];
            assert_eq!(next_rate(rate, true), next);
            assert_eq!(next_rate(next, false), rate);
        }
        assert_eq!(next_rate(75, true), 120);
        assert_eq!(next_rate(75, false), 60);
        assert_eq!(next_rate(240, true), 0);
    }

    #[test]
    fn cap_hit_area_has_no_shared_edges() {
        assert_eq!(Frame::rate_step([CAP_LEFT, CAP_TOP]), Some(true));
        assert_eq!(
            Frame::rate_step([CAP_LEFT + 66.0, CAP_TOP + 8.0]),
            Some(false)
        );
        assert_eq!(Frame::rate_step([CAP_LEFT + CAP_WIDTH, CAP_TOP]), None);
        assert_eq!(Frame::rate_step([CAP_LEFT, CAP_TOP + CAP_HEIGHT]), None);
        assert_eq!(Frame::rate_step([f32::NAN, CAP_TOP]), None);
    }
}
