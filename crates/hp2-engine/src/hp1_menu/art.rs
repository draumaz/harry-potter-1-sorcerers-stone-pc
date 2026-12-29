//! Original night-sky margins and menu ornaments. All geometry is in page
//! units. Build each premultiplied texture once per device, including after
//! a cache flush. No image is read back from the player's retail packages.
use super::{
    CAP_HEIGHT, CAP_LEFT, CAP_TOP, CAP_WIDTH, Frame, METER_LEFT, METER_WIDTH, Page, ROW_HEIGHT,
    ROW_LEFT, ROW_TOP, ROW_WIDTH,
};
use hp2_wgpu::{CreatedDevice, RenderLoop, TileDrawRequest, texture::TextureOptions};
use image::{ColorType, DynamicImage, ImageDecoder, ImageFormat, ImageReader};
use std::{
    cell::Cell,
    fs::File,
    io::BufReader,
    path::{Path, PathBuf},
};

// Separate from cache_id::object's texture and palette namespaces.
const SKY: u64 = 0x4850_3153_4B59_0001;
const EMBELLISHMENTS: u64 = 0x4850_3147_4F4C_4401;
const BACKGROUND: u64 = 0x4850_3142_4744_0000;
const WING: f32 = 576.0;
const OVERLAP: f32 = 28.0;
const GOLD: [u8; 3] = [226, 182, 102];
const LIGHT: [u8; 3] = [255, 237, 170];

type Rgb = [u8; 3];

// Keep user artwork separate from both the immutable game packages and the
// process-wide environment. A second owner may have a different profile.
pub(crate) struct Assets {
    pub(super) directory: PathBuf,
    pub(super) fonts: super::typography::Fonts,
    images: [Cell<Status>; 4],
}

#[derive(Clone, Copy, Default)]
enum Status {
    #[default]
    Unchecked,
    Unavailable,
    Loaded([u32; 2]),
}

impl Assets {
    pub(crate) fn new(user: &Path) -> Self {
        Self {
            directory: user.join("MenuArt"),
            fonts: Default::default(),
            images: Default::default(),
        }
    }

    fn load(
        &self,
        page: Page,
        renderer: &mut RenderLoop,
        gpu: &CreatedDevice,
    ) -> Option<(u64, [u32; 2])> {
        let (index, name) = match page {
            Page::Title => (0, "title.bmp"),
            Page::Options => (1, "options.bmp"),
            Page::Publisher => (2, "ea.png"),
            Page::Legal => (3, "wb.png"),
            Page::Parchment => return None,
        };
        let status = &self.images[index];
        let id = BACKGROUND + index as u64;
        match status.get() {
            Status::Unavailable => return None,
            Status::Loaded(size) if renderer.is_texture_cached(id) => return Some((id, size)),
            _ => {}
        }
        // A missing override is normal. Never hit disk on every menu frame.
        status.set(Status::Unavailable);
        let path = self.directory.join(name);
        let meta = path.symlink_metadata().ok()?;
        if !meta.is_file() || meta.len() > 32 * 1024 * 1024 {
            return None;
        }
        let pixels = read_background(BufReader::new(File::open(path).ok()?))?;
        let size = [pixels.width(), pixels.height()];
        Sheet {
            width: size[0] as usize,
            pixels: pixels.into_raw(),
        }
        .upload(renderer, gpu, id);
        status.set(Status::Loaded(size));
        Some((id, size))
    }
}

fn read_background(input: impl std::io::BufRead + std::io::Seek) -> Option<image::RgbaImage> {
    // Verify before allocating a full image. Opaque RGB also guarantees that
    // no part of the underlying low-resolution tile mosaic bleeds through.
    let reader = ImageReader::new(input).with_guessed_format().ok()?;
    if !matches!(reader.format()?, ImageFormat::Bmp | ImageFormat::Png) {
        return None;
    }
    let decoder = reader.into_decoder().ok()?;
    let (w, h) = decoder.dimensions();
    if !(640..=4096).contains(&w)
        || h > 2304
        || w * 9 != h * 16
        || !matches!(decoder.color_type(), ColorType::Rgb8 | ColorType::Rgba8)
    {
        return None;
    }
    let image = DynamicImage::from_decoder(decoder).ok()?.into_rgba8();
    image.pixels().all(|p| p[3] == 255).then_some(image)
}

fn mix(a: Rgb, b: Rgb, t: f32) -> Rgb {
    let t = t.clamp(0.0, 1.0);
    std::array::from_fn(|i| (f32::from(a[i]) * (1.0 - t) + f32::from(b[i]) * t).round() as u8)
}

// A small private drawing surface. Its two samples per logical unit keep
// fine edges smooth at non-integer resolutions.
struct Sheet {
    width: usize,
    pixels: Vec<u8>,
}

impl Sheet {
    fn new(w: usize, h: usize) -> Self {
        Self {
            width: w * 2,
            pixels: vec![0; w * h * 16],
        }
    }

    fn dab(&mut self, x: i32, y: i32, color: Rgb, opacity: f32) {
        if x < 0 || y < 0 || x as usize >= self.width || opacity <= 0.0 {
            return;
        }
        let i = (y as usize * self.width + x as usize) * 4;
        let Some(p) = self.pixels.get_mut(i..i + 4) else {
            return;
        };
        let a = opacity.min(1.0);
        for k in 0..3 {
            p[k] = (f32::from(color[k]) * a + f32::from(p[k]) * (1.0 - a)).round() as u8;
        }
        p[3] = (255.0 * a + f32::from(p[3]) * (1.0 - a)).round() as u8;
    }

    fn line(&mut self, a: [f32; 2], b: [f32; 2], color: Rgb, opacity: f32) {
        let dx = b[0] - a[0];
        let dy = b[1] - a[1];
        let steps = (dx.abs().max(dy.abs()) * 2.0).ceil().max(1.0) as i32;
        for i in 0..=steps {
            let t = i as f32 / steps as f32;
            let x = 2.0 * (a[0] + dx * t);
            let y = 2.0 * (a[1] + dy * t);
            for j in [0, 1] {
                for k in [0, 1] {
                    let px = x.floor() as i32 + j;
                    let py = y.floor() as i32 + k;
                    self.dab(
                        px,
                        py,
                        color,
                        opacity * (1.0 - (x - px as f32).abs()) * (1.0 - (y - py as f32).abs()),
                    );
                }
            }
        }
    }

    fn sparkle(&mut self, x: f32, y: f32, radius: f32, color: Rgb) {
        let reach = (radius * 2.0).ceil() as i32;
        for dy in -reach..=reach {
            for dx in -reach..=reach {
                let u = dx.abs() as f32 / reach as f32;
                let v = dy.abs() as f32 / reach as f32;
                let core = (1.0 - u - v - u * v * 35.0).max(0.0);
                let halo = 0.28 * (1.0 - u * u - v * v).max(0.0).powi(5);
                self.dab(
                    (x * 2.0) as i32 + dx,
                    (y * 2.0) as i32 + dy,
                    color,
                    core + halo,
                );
            }
        }
    }

    fn upload(self, renderer: &mut RenderLoop, gpu: &CreatedDevice, id: u64) {
        let mut options = TextureOptions::default();
        options.sampler_key.clamp_u = true;
        options.sampler_key.clamp_v = true;
        let height = self.pixels.len() / 4 / self.width;
        renderer.upload_texture(
            gpu,
            id,
            self.width as u32,
            height as u32,
            &self.pixels,
            options,
        );
    }
}

// Keep decorative randomness local. Opening a menu must never advance the
// simulation's RNG stream.
fn sample(x: u32, y: u32) -> f32 {
    let n = x
        .wrapping_mul(1_597_334_677)
        .wrapping_add(y.wrapping_mul(3_812_015_801));
    let n = (n ^ (n >> 16)).wrapping_mul(2_246_822_519);
    (n >> 8) as f32 / 16_777_216.0
}

fn smooth(t: f32) -> f32 {
    let t = t.clamp(0.0, 1.0);
    t * t * (3.0 - 2.0 * t)
}

fn spire(sky: &mut Sheet, x: i32, y: i32, r: i32, high: i32, seed: u32) {
    for dx in -r..=r {
        let t = dx as f32 / r as f32;
        let roof = y - (high as f32 * (1.0 - t.abs())) as i32;
        for dy in roof..748 {
            if dy > y + 6 && dx.abs() > r - 3 {
                continue;
            }
            let ink = if dy <= y {
                mix([13, 14, 37], [56, 51, 88], (1.0 - t) * 0.4)
            } else if (dy - y) % 44 <= 2 {
                [15, 13, 34]
            } else {
                mix([11, 11, 29], [47, 41, 74], (1.0 - t) * 0.42)
            };
            sky.dab(x + dx, dy, ink, 1.0);
        }
    }
    sky.line(
        [x as f32 / 2.0, (y - high - 15) as f32 / 2.0],
        [x as f32 / 2.0, (y - high + 1) as f32 / 2.0],
        GOLD,
        0.65,
    );
    for row in 0..7 {
        for col in -1..=1 {
            let base = y + 18 + row * 44;
            if base + 12 >= 742 || sample(row as u32 + seed, (col + 2) as u32) < 0.43 {
                continue;
            }
            let middle = x + col * r / 2;
            for dy in -3..12 {
                for dx in -2i32..=2 {
                    if dx.abs() <= dy + 3 {
                        sky.dab(middle + dx, base + dy, LIGHT, 0.74 - dy as f32 * 0.027);
                    }
                }
            }
        }
    }
}

fn night_sky(right: bool) -> Sheet {
    let mut sky = Sheet::new(WING as usize, 480);
    let seed = if right { 173 } else { 23 };
    // A horizon under thin bands of reflected moonlight, fading into the
    // lake near the lower edge. The two silhouettes have different skylines.
    for x in 0..sky.width as i32 {
        let d = x as f32 * 0.5;
        let phase = seed as f32 + d * 0.018;
        let ridge =
            325.0 + phase.sin() * 23.0 + (phase * 3.7).cos() * 6.0 + (phase * 12.0).sin() * 2.0;
        let haze = (phase * 0.7).sin() * 11.0;
        let dark = smooth((d - 40.0) / 125.0);
        for y in 0..960 {
            let v = y as f32 * 0.5;
            let cloud = smooth(1.0 - ((v - 153.0 - haze) / 55.0).abs());
            let mut ink = mix([18, 17, 46], [85, 76, 125], smooth((v + haze) / 310.0));
            ink = mix(
                ink,
                [152, 142, 180],
                cloud * (0.17 + 0.07 * (0.11 * v + phase).sin()),
            );
            if v > ridge {
                ink = [47, 44, 84];
            }
            if v > ridge + 32.0 + haze {
                ink = [27, 24, 53];
            }
            if v > 370.0 {
                let ripple = sample((d * 0.023 + v * 0.1) as u32 + seed, y as u32);
                ink = mix(
                    [17, 15, 37],
                    [68, 57, 100],
                    ripple * smooth((469.0 - v) / 104.0),
                );
            }
            ink = mix(ink, [10, 10, 33], 0.26 * dark);
            sky.dab(x, y, ink, 1.0);
        }
    }
    for i in 0..480 {
        let x = sample(i, seed) * WING;
        let y = sample(i, seed + 1) * 302.0;
        sky.sparkle(
            x,
            y,
            0.3 + sample(i, seed + 2).powi(10) * 2.4,
            [197, 207, 255],
        );
    }
    let constellation = if right {
        [
            [44., 128.],
            [72., 110.],
            [88., 74.],
            [112., 82.],
            [123., 50.],
            [163., 60.],
        ]
    } else {
        [
            [44., 91.],
            [66., 78.],
            [73., 42.],
            [99., 62.],
            [122., 53.],
            [157., 78.],
        ]
    };
    for pair in constellation.windows(2) {
        sky.line(pair[0], pair[1], GOLD, 0.53);
    }
    for (i, [x, y]) in constellation.into_iter().enumerate() {
        sky.sparkle(x, y, if i % 2 == 0 { 5.4 } else { 3.0 }, LIGHT);
    }
    let towers = if right {
        [
            (102, 628, 22, 73),
            (187, 589, 35, 98),
            (231, 622, 24, 77),
            (136, 668, 29, 59),
        ]
    } else {
        [
            (95, 641, 23, 58),
            (159, 551, 30, 94),
            (211, 639, 27, 52),
            (133, 665, 27, 68),
        ]
    };
    for (x, y, r, h) in towers {
        spire(&mut sky, x, y, r, h, seed + x as u32);
    }
    for row in sky.pixels.chunks_exact_mut(sky.width * 4) {
        for (i, pixel) in row
            .chunks_exact_mut(4)
            .take(OVERLAP as usize * 2)
            .enumerate()
        {
            let a = smooth(i as f32 / (OVERLAP * 2.0 - 1.0));
            for c in pixel {
                *c = (f32::from(*c) * a).round() as u8;
            }
        }
    }
    sky
}

fn ornament(sheet: &mut Sheet, x: f32, y: f32, r: f32) {
    for side in [-1.0, 1.0] {
        for rise in [-1.0, 1.0] {
            sheet.line([x + side * r, y], [x, y + rise * r * 0.7], GOLD, 0.94);
        }
    }
    sheet.sparkle(x, y, r * 0.7, LIGHT);
}

fn badge_background(sheet: &mut Sheet, left: f32, top: f32, w: f32, hover: bool) {
    let h = CAP_HEIGHT;
    for j in 0..(h * 2.) as i32 {
        let v = j as f32 * 0.5;
        let cut = ((v - h * 0.5).abs() - 6.).max(0.);
        let tint = if hover { [78, 82, 124] } else { [63, 48, 91] };
        for i in 0..(w * 2.) as i32 {
            let x = i as f32 * 0.5;
            let edge = v.min(h - v).min(x - cut).min(w - x - cut);
            if edge < 0. {
                continue;
            }
            let base = mix(tint, [19, 15, 47], v / h);
            let ink = if edge < 0.8 {
                [78, 46, 24]
            } else if edge < 1.7 {
                mix(LIGHT, GOLD, v / h)
            } else if edge < 2.4 {
                [36, 26, 51]
            } else {
                base
            };
            sheet.dab((left * 2.) as i32 + i, (top * 2.) as i32 + j, ink, 1.);
        }
    }
    let divider = left + if w == CAP_WIDTH { 55. } else { 66. };
    sheet.line([divider, top + 5.], [divider, top + h - 5.], GOLD, 0.68);
}

fn badge(sheet: &mut Sheet, left: f32, top: f32, hover: bool, pinned: bool) {
    badge_background(sheet, left, top, CAP_WIDTH, hover);
    let middle = top + CAP_HEIGHT * 0.5;
    if pinned {
        let x = left + 66.;
        for dy in 0..10 {
            let y = middle + dy as f32 * 0.5;
            sheet.line([x - 3.5, y], [x + 3.5, y], GOLD, 1.);
        }
        for j in 0..=20 {
            let t = j as f32 * std::f32::consts::PI / 20.;
            sheet.line(
                [x + 2.35 * t.cos(), middle - 4. * t.sin()],
                [x + 2.2 * t.cos(), middle - 4. * t.sin() + 1.],
                LIGHT,
                1.,
            );
        }
        sheet.line([x, middle + 1.5], [x, middle + 3.], [39, 27, 62], 1.);
        ornament(sheet, left + 137., middle, 4.);
    } else {
        for sign in [-1., 1.] {
            let x = left + 102. + sign * 35.;
            for dy in -8i32..=8 {
                let y = middle + dy as f32 / 2.;
                sheet.line(
                    [x - sign * 2., y],
                    [x + sign * (2. - dy.abs() as f32 / 2.), y],
                    if hover { LIGHT } else { GOLD },
                    1.,
                );
            }
        }
    }
}

// The retail parchment includes the control wells. For blank replacement
// paper, put them back under FEOptionsPage's own labels, arrows and thumbs.
fn setting_well(s: &mut Sheet, left: i32, track: bool) {
    let height = if track { 13 } else { 25 };
    for y in 0..height * 2 {
        let v = (y as f32 + 0.5) / 2.;
        let edge_y = v.min(height as f32 - v);
        for x in 0..308 {
            let u = (x as f32 + 0.5) / 2.;
            let bevel = (5. - edge_y).max(0.);
            let edge = edge_y.min(u.min(154. - u) - bevel);
            if edge <= 0. {
                continue;
            }
            let t = v / height as f32;
            let ink = if edge < 0.9 {
                [76, 40, 26]
            } else if edge < 2.0 {
                mix(LIGHT, [174, 106, 48], t)
            } else if edge < 2.8 {
                [55, 34, 63]
            } else if track {
                mix([62, 21, 46], [182, 58, 54], t)
            } else {
                mix([238, 233, 247], [163, 156, 200], t)
            };
            s.dab(left * 2 + x, 400 + y, ink, 1.);
        }
    }
    if !track {
        for x in [left as f32 + 6., left as f32 + 148.] {
            for dy in -6i32..=6 {
                let y = 212.5 + dy as f32 * 0.5;
                let d = (6 - dy.abs()) as f32 * 0.3;
                s.line([x - d, y], [x + d, y], [81, 56, 100], 0.9);
            }
        }
    }
}

fn ornaments() -> Sheet {
    let mut s = Sheet::new(640, 230);
    // Make room for the original title lettering and the help line.
    for y in 0..270 {
        let v = y as f32 * 0.5;
        let opacity = smooth(v / 32.) * (0.58 + smooth((v - 89.) / 45.) * 0.23);
        for x in 0..1280 {
            let a = smooth(1.0 - ((x as f32 - 640.0) / 630.0).abs());
            let fade = smooth(x.min(1279 - x) as f32 / (OVERLAP * 2.));
            s.dab(x, y, [10, 8, 31], fade * opacity * (0.58 + a * 0.42));
        }
    }
    for y in [9., 109.] {
        for sign in [-1., 1.] {
            s.line([320. + sign * 8., y], [320. + sign * 89., y], GOLD, 0.7);
            ornament(&mut s, 320. + sign * 93., y, 3.);
        }
        ornament(&mut s, 320., y, 6.);
    }
    for py in 0..(ROW_HEIGHT * 2.) as i32 {
        let v = py as f32 * 0.5;
        for px in 0..(ROW_WIDTH * 2.) as i32 {
            let d = (px as f32 * 0.5 - ROW_WIDTH / 2.).abs();
            let a = smooth((ROW_WIDTH / 2. - d) / 30.);
            let ink = if !(1.0..ROW_HEIGHT - 1.).contains(&v) {
                GOLD
            } else {
                mix([69, 69, 132], [28, 26, 67], v / ROW_HEIGHT)
            };
            s.dab(px, py + 280, ink, a * 0.84);
        }
    }
    for sign in [-1., 1.] {
        let x = ROW_WIDTH * 0.5 + sign * 76.;
        ornament(&mut s, x, 151., 6.);
        s.sparkle(x + sign * 10., 151., 3., LIGHT);
    }
    badge(&mut s, 0., 170., false, false);
    badge(&mut s, 160., 170., true, false);
    badge(&mut s, 320., 170., false, true);
    badge_background(&mut s, 0., 200., METER_WIDTH, false);
    badge_background(&mut s, 120., 200., METER_WIDTH, true);
    setting_well(&mut s, 240, false);
    setting_well(&mut s, 400, true);
    // Let the title sit on clear vellum above a replacement page's border.
    for j in 0..50 {
        let y = (j as f32 + 0.5) / 2.;
        for i in 0..280 {
            let x = (i as f32 + 0.5) / 2.;
            let edge = y.min(25. - y).min(x.min(140. - x) - (12.5 - y).abs());
            if edge < 0. {
                continue;
            }
            let ink = if edge < 0.8 {
                [104, 59, 34]
            } else if edge < 1.7 {
                LIGHT
            } else if edge < 2.3 {
                [171, 113, 50]
            } else {
                mix([247, 218, 158], [222, 170, 92], y / 25.)
            };
            s.dab(980 + i, 340 + j, ink, 0.96);
        }
    }
    for x in [504., 616.] {
        ornament(&mut s, x, 182.5, 4.5);
    }
    s
}

pub(crate) fn paint(
    renderer: &mut RenderLoop,
    gpu: &CreatedDevice,
    center: [f32; 2],
    menu: Frame,
    backgrounds: Option<&Assets>,
) {
    let background = backgrounds.and_then(|art| art.load(menu.page, renderer, gpu));
    if menu.page.is_splash() {
        if let Some((id, [w, h])) = background {
            // Fit the entire notice without stretching the mark. The sampler
            // extends the solid outer pixels to fill any unused margins.
            let width = center[0] * 2.;
            let height = center[1] * 2.;
            let scale = (width / w as f32).min(height / h as f32);
            let (ul, vl) = (width / scale, height / scale);
            renderer.queue_tile(TileDrawRequest {
                cache_id: id,
                x: 0.,
                y: 0.,
                xl: width,
                yl: height,
                u: (w as f32 - ul) * 0.5,
                v: (h as f32 - vl) * 0.5,
                ul,
                vl,
                z: 1.,
                color: [1.; 4],
                poly_flags: 0x1000_0000,
                u_scale: 1.,
                v_scale: 1.,
                texture_alpha: None,
                fx2: center[0],
                fy2: center[1],
            });
        }
        return;
    }
    if !renderer.is_texture_cached(EMBELLISHMENTS) {
        ornaments().upload(renderer, gpu, EMBELLISHMENTS);
    }
    let side = menu.origin[0] / menu.scale;
    let top = menu.origin[1] / menu.scale;
    // Fade the outer edges of the central page identically at every aspect.
    if background.is_none() {
        for id in [SKY, SKY + 1] {
            if !renderer.is_texture_cached(id) {
                night_sky(id != SKY).upload(renderer, gpu, id);
            }
        }
    }
    let mut tile = |id, [x, y, w, h]: [f32; 4], [u, v, uw, vh]: [f32; 4]| {
        renderer.queue_tile(TileDrawRequest {
            cache_id: id,
            x: menu.origin[0] + x * menu.scale,
            y: menu.origin[1] + y * menu.scale,
            xl: w * menu.scale,
            yl: h * menu.scale,
            u: 2. * u,
            v: 2. * v,
            ul: 2. * uw,
            vl: 2. * vh,
            z: 1.,
            color: [1.; 4],
            poly_flags: 0x1000_0000,
            u_scale: 1.,
            v_scale: 1.,
            texture_alpha: None,
            fx2: center[0],
            fy2: center[1],
        });
    };
    if let Some((id, [w, h])) = background {
        // The atlas helper takes source coordinates in half pixels. Keep the
        // logo and controls centred on the same 640x480 safe area. Only the
        // outer sky can stretch on ultrawide displays.
        let (u, v) = (w as f32 / 2., h as f32 / 2.);
        let margin = (480. * 16. / 9. - 640.) * 0.5;
        if menu.page == Page::Options {
            tile(
                id,
                [-side, -top, 640. + 2. * side, 480. + 2. * top],
                [0., 0., u, v],
            );
        } else if side > margin {
            tile(id, [-side, 0., side, 480.], [0., 0., u * 0.125, v]);
            tile(id, [0., 0., 640., 480.], [u * 0.125, 0., u * 0.75, v]);
            tile(id, [640., 0., side, 480.], [u * 0.875, 0., u * 0.125, v]);
        } else {
            if top > 0. {
                tile(id, [0., -top, 640., top], [u * 0.125, 0., u * 0.75, 1.]);
                tile(id, [0., 480., 640., top], [u * 0.125, v - 1., u * 0.75, 1.]);
            }
            tile(id, [-margin, 0., 640. + 2. * margin, 480.], [0., 0., u, v]);
        }
    } else if top > 0. {
        let width = 640. + side * 2.;
        tile(
            SKY,
            [-side, -top, width, top],
            [OVERLAP, 0., WING - OVERLAP, 42.],
        );
        tile(
            SKY + 1,
            [-side, 480., width, top],
            [OVERLAP, 438., WING - OVERLAP, 42.],
        );
    }
    if background.is_none() && (side > 0. || menu.page == Page::Title) {
        let overlap = if menu.page == Page::Title {
            OVERLAP
        } else {
            0.
        };
        let w = side + overlap;
        let src = (w + OVERLAP - overlap).min(WING);
        let uw = src - (OVERLAP - overlap);
        tile(SKY, [-side, 0., w, 480.], [src, 0., -uw, 480.]);
        tile(
            SKY + 1,
            [640. - overlap, 0., w, 480.],
            [src - uw, 0., uw, 480.],
        );
    }
    match menu.page {
        Page::Title => {
            tile(EMBELLISHMENTS, [0., 345., 640., 135.], [0., 0., 640., 135.]);
            if let Some(i) = menu.row() {
                tile(
                    EMBELLISHMENTS,
                    [
                        ROW_LEFT,
                        ROW_TOP + i as f32 * ROW_HEIGHT,
                        ROW_WIDTH,
                        ROW_HEIGHT,
                    ],
                    [0., 140., ROW_WIDTH, ROW_HEIGHT],
                );
            }
        }
        Page::Options => {
            if background.is_some() {
                tile(
                    EMBELLISHMENTS,
                    [250., 25.5, 140., 25.],
                    [490., 170., 140., 25.],
                );
                for y in [94., 132., 172., 208.] {
                    tile(
                        EMBELLISHMENTS,
                        [149., y - 12.5, 154., 25.],
                        [240., 200., 154., 25.],
                    );
                }
                for y in [96., 134., 174., 210., 248., 288., 326., 366.] {
                    tile(
                        EMBELLISHMENTS,
                        [319., y - 12.5, 154., 25.],
                        [240., 200., 154., 25.],
                    );
                }
                for y in [249.5, 282.5, 363.5, 400.5] {
                    tile(
                        EMBELLISHMENTS,
                        [149., y - 6.5, 154., 13.],
                        [400., 200., 154., 13.],
                    );
                }
            }
            let u = if menu.pinned {
                320.
            } else if Frame::rate_step(menu.mouse).is_some() {
                160.
            } else {
                0.
            };
            tile(
                EMBELLISHMENTS,
                [CAP_LEFT, CAP_TOP, CAP_WIDTH, CAP_HEIGHT],
                [u, 170., CAP_WIDTH, CAP_HEIGHT],
            );
            let x = if Frame::over_meter(menu.mouse) {
                120.
            } else {
                0.
            };
            tile(
                EMBELLISHMENTS,
                [METER_LEFT, CAP_TOP, METER_WIDTH, CAP_HEIGHT],
                [x, 200., METER_WIDTH, CAP_HEIGHT],
            );
        }
        Page::Parchment | Page::Publisher | Page::Legal => {}
    }
}

#[cfg(test)]
mod tests {
    use super::read_background;
    use image::{
        ExtendedColorType, ImageEncoder,
        codecs::{bmp::BmpEncoder, png::PngEncoder},
    };
    use std::io::Cursor;

    #[test]
    fn opening_images_must_be_opaque_and_intact() {
        for alpha in [0, 254, 255] {
            let mut bytes = Vec::new();
            let mut pixels = vec![255; 640 * 360 * 4];
            pixels[3] = alpha;
            PngEncoder::new(&mut bytes)
                .write_image(&pixels, 640, 360, ExtendedColorType::Rgba8)
                .unwrap();
            assert_eq!(read_background(Cursor::new(&bytes)).is_some(), alpha == 255);
            assert!(read_background(Cursor::new(&bytes[..bytes.len() / 2])).is_none());
        }
    }

    #[test]
    fn only_complete_widescreen_images_are_accepted() {
        let mut bytes = Vec::new();
        BmpEncoder::new(&mut bytes)
            .encode(&vec![127; 640 * 360 * 3], 640, 360, ExtendedColorType::Rgb8)
            .unwrap();
        let art = read_background(Cursor::new(&bytes)).unwrap();
        assert_eq!(art.dimensions(), (640, 360));
        assert_eq!(art.get_pixel(0, 0).0, [127, 127, 127, 255]);
        assert!(read_background(Cursor::new(&bytes[..54])).is_none());
        // An unexpected aspect, an excessive width or a bad signature must
        // all leave the page's underlying game artwork intact.
        for width in [636_u32, 644, 65_536] {
            bytes[18..22].copy_from_slice(&width.to_le_bytes());
            assert!(read_background(Cursor::new(&bytes)).is_none());
        }
        assert!(read_background(Cursor::new(b"invalid")).is_none());
    }
}
