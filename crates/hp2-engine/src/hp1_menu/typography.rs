//! HP1 presentation only. The game owns the wording, focus, caption lifetime,
//! bitmap measurement and cursor state. The atlas never changes a UFont.
use super::{Assets, CanvasTextHost, Hp2Plane};
use crate::canvas_text::{self, DrawStringArgs, Hp2CanvasView};
use ab_glyph::{Font, FontArc, FontVec, ScaleFont, VariableFont};
use hp2_wgpu::{CreatedDevice, RenderLoop, TileDrawRequest, texture::TextureOptions};
use std::{
    cell::{OnceCell, RefCell},
    collections::HashMap,
    path::Path,
};

const BODY: u64 = 0x4850_3146_4F4E_5401;
const HEAD: u64 = BODY + 1;
const CAPTION: u64 = BODY + 2;
const EM: f32 = 54.;
const WIDTH: usize = 1024;

#[derive(Clone, Copy, PartialEq, Eq)]
pub(crate) enum Face {
    Body,
    Heading,
}

pub(crate) struct Label<'a> {
    pub value: &'a str,
    pub face: Face,
    /// Horizontal anchor and optical vertical centre, in physical pixels.
    pub anchor: [f32; 2],
    pub align: f32,
    pub size: f32,
    pub max_width: f32,
    pub color: Hp2Plane,
}

pub(crate) enum Text<'a> {
    Label(Label<'a>),
    Subtitle {
        value: &'a str,
        area: [f32; 2],
        top: f32,
    },
}

pub(crate) trait TextHost: CanvasTextHost {
    fn typeset(&mut self, content: Text<'_>) -> bool;
}

/// Other FEBook pages, the storybook and in-game notices use the same
/// named ink faces. Keep their bitmap widths for surrounding script layout.
/// Leave unknown faces, clipped glyph fragments and hotkeys to UCanvas.
pub(crate) fn ink_line(
    host: &mut impl TextHost,
    name: &str,
    view: &Hp2CanvasView,
    args: &DrawStringArgs,
    text: &[u16],
    scale: f32,
    space: i32,
) -> Option<i32> {
    if view.has_frame == 0
        || args.flags & canvas_text::PF_INVISIBLE != 0
        || (args.amp && text.contains(&u16::from(b'&')))
        || std::env::var_os("HP1_BITMAP_TEXT").is_some()
        || std::env::var_os("HP1_STOCK_MENUS").is_some()
    {
        return None;
    }
    let text = &text[..text.iter().position(|&ch| ch == 0).unwrap_or(text.len())];
    let face = match name {
        "HugeInkFont" | "BigInkFont" | "FontHPMenuLarge" if text.len() <= 30 => Face::Heading,
        "TinyInkFont" | "SmallInkFont" | "MedInkFont" | "BigInkFont" | "HugeInkFont"
        | "FontHPMenuLarge" | "Tahoma10" | "TahomaB10" | "Tahoma20" | "TahomaB20" | "Tahoma30"
        | "TahomaB30" => Face::Body,
        _ => return None,
    };
    let (mut width, mut height) = (0_i32, 0_i32);
    for &ch in text {
        let (w, h) = canvas_text::get_char_size(host, args.font, ch, scale);
        if w <= 0 {
            return None;
        }
        width = width.checked_add(w)?.checked_add(space)?;
        height = height.max(h);
    }
    if height == 0 || width <= 0 {
        return None;
    }
    let x = args.x as f32;
    let y = args.y as f32;
    if args.clip
        && (x < 0.
            || y < 0.
            || x + width as f32 > view.clip_x + 1.
            || y + height as f32 > view.clip_y + 1.)
    {
        return None;
    }
    let value = String::from_utf16(text).ok()?;
    let help = name == "FontHPMenuLarge" && view.org_y >= view.frame_fy * 0.9;
    let face = if help { Face::Body } else { face };
    let size = height as f32 * if face == Face::Heading { 0.89 } else { 0.94 };
    let line = Label {
        value: &value,
        face,
        anchor: [
            view.org_x + x + width as f32 * 0.5,
            view.org_y + y + height as f32 * 0.5,
        ],
        align: 0.5,
        size,
        max_width: width as f32,
        color: args.color,
    };
    host.typeset(Text::Label(line)).then_some(width)
}

#[derive(Default)]
pub(super) struct Fonts {
    body: OnceCell<Option<Atlas>>,
    heading: OnceCell<Option<Atlas>>,
    caption: RefCell<Option<Caption>>,
}

#[derive(Clone, Copy)]
struct Letter {
    advance: f32,
    relative: [f32; 2],
    source: [f32; 4],
}

struct Atlas {
    face: FontArc,
    letters: HashMap<char, Letter>,
    coverage: Vec<u8>,
    id: u64,
    tracking: f32,
}

// An optional profile font can be removed independently of the artwork.
// The fallback faces and their licenses are already part of the engine.
fn face(directory: &Path, role: Face) -> Option<FontArc> {
    let (filename, weight, fallback): (_, _, &[u8]) = match role {
        Face::Body => (
            "SourceSans3.ttf",
            550.,
            include_bytes!("../../../../ThirdParty/fonts/LiberationSans-Regular.ttf"),
        ),
        Face::Heading => (
            "Cinzel.ttf",
            650.,
            include_bytes!("../../../../ThirdParty/fonts/LiberationSans-Bold.ttf"),
        ),
    };
    let path = directory.join(filename);
    if path
        .symlink_metadata()
        .is_ok_and(|m| m.is_file() && m.len() <= 4 * 1024 * 1024)
        && let Ok(bytes) = std::fs::read(path)
        && let Ok(mut custom) = FontVec::try_from_vec(bytes)
        && custom.glyph_id('A').0 != 0
    {
        custom.set_variation(b"wght", weight);
        return Some(FontArc::new(custom));
    }
    FontArc::try_from_slice(fallback).ok()
}

impl Atlas {
    fn build(font: FontArc, role: Face) -> Option<Self> {
        let em = font.units_per_em()?;
        let scale = EM * font.height_unscaled() / em;
        if !(1.0..=180.).contains(&scale) {
            return None;
        }
        let face = font;
        let font = face.as_scaled(scale);
        let mut letters = HashMap::new();
        let mut coverage = Vec::new();
        let (mut x, mut y, mut next_row) = (2, 2, 2);
        // Latin-1 covers the US data, plus the curly punctuation used by
        // localized dialogue. Unknown characters fall back for the whole run.
        for ch in (' '..='~')
            .chain('\u{a0}'..='\u{ff}')
            .chain("‘’“”–—…•™".chars())
        {
            let id = font.glyph_id(ch);
            if id.0 == 0 {
                continue;
            }
            let mut letter = Letter {
                advance: font.h_advance(id),
                relative: [0.; 2],
                source: [0.; 4],
            };
            if let Some(glyph) = font.outline_glyph(font.scaled_glyph(ch)) {
                let bounds = glyph.px_bounds();
                let w = bounds.width() as usize;
                let h = bounds.height() as usize;
                if w > 160 || h > 160 {
                    return None;
                }
                if x + w + 2 > WIDTH {
                    x = 2;
                    y = next_row;
                }
                next_row = next_row.max(y + h + 4);
                if next_row > 2048 {
                    return None;
                }
                coverage.resize(WIDTH * next_row, 0);
                glyph.draw(|dx, dy, alpha| {
                    coverage[(y + dy as usize) * WIDTH + x + dx as usize] =
                        (255. * alpha.clamp(0., 1.)).round() as u8;
                });
                letter.relative = [bounds.min.x, bounds.min.y];
                letter.source = [x as f32, y as f32, w as f32, h as f32];
                x += w + 4;
            }
            letters.insert(ch, letter);
        }
        if coverage.is_empty() {
            return None;
        }
        let (id, tracking) = match role {
            Face::Body => (BODY, 0.),
            Face::Heading => (HEAD, 0.055 * EM),
        };
        Some(Self {
            face,
            letters,
            coverage,
            id,
            tracking,
        })
    }

    fn upload(&self, renderer: &mut RenderLoop, gpu: &CreatedDevice) {
        if renderer.is_texture_cached(self.id) {
            return;
        }
        // UCanvas tiles use premultiplied alpha. Keep a single-channel copy
        // for device resets, expanding to RGBA only on a cache miss.
        let pixels: Vec<_> = self.coverage.iter().flat_map(|&a| [a; 4]).collect();
        let mut options = TextureOptions::default();
        options.sampler_key.clamp_u = true;
        options.sampler_key.clamp_v = true;
        renderer.upload_texture(
            gpu,
            self.id,
            WIDTH as u32,
            (self.coverage.len() / WIDTH) as u32,
            &pixels,
            options,
        );
    }

    fn measure(&self, text: &str) -> Option<f32> {
        let mut width = 0.;
        for ch in text.chars() {
            width += self.letters.get(&ch)?.advance + self.tracking;
        }
        Some((width - self.tracking).max(0.))
    }

    /// Wrap at words, preserving an explicit line break. A single long word
    /// is fitted to its line when painted.
    fn wrap<'a>(&self, text: &'a str, limit: f32) -> Option<Vec<&'a str>> {
        let mut lines = Vec::new();
        for paragraph in text.lines() {
            let mut rest = paragraph.trim();
            // Short subtitles frequently have room for two lines. Prefer
            // the end of a sentence or clause near the middle, so the last
            // few words don't sit alone on a second line.
            let total = self.measure(rest)?;
            if total > limit && total <= limit * 2. {
                let mut best = (f32::INFINITY, 0);
                let mut width = 0.;
                for (i, ch) in rest.char_indices() {
                    let advance = self.letters[&ch].advance;
                    if ch.is_whitespace() && width <= limit && total - width - advance <= limit {
                        let pause = match rest[..i].chars().next_back() {
                            Some('.' | '!' | '?' | '…') => total * 0.32,
                            Some(',' | ';' | ':') => total * 0.12,
                            _ => 0.,
                        };
                        let score = (total - 2. * width - advance).abs() - pause;
                        if score < best.0 {
                            best = (score, i);
                        }
                    }
                    width += advance;
                }
                if best.1 != 0 {
                    lines.push(rest[..best.1].trim_end());
                    lines.push(rest[best.1..].trim_start());
                    continue;
                }
            }
            while !rest.is_empty() {
                let mut width = 0.;
                let mut split = rest.len();
                let mut space = None;
                for (index, ch) in rest.char_indices() {
                    if ch.is_whitespace() {
                        space = Some(index);
                    }
                    width += self.letters.get(&ch)?.advance;
                    if width > limit
                        && let Some(i) = space
                    {
                        split = i;
                        break;
                    }
                }
                lines.push(rest[..split].trim_end());
                rest = rest[split..].trim_start();
            }
        }
        Some(lines)
    }

    fn draw_line(
        &self,
        renderer: &mut RenderLoop,
        center: [f32; 2],
        line: &Label<'_>,
        offset: [f32; 2],
        rgb: [f32; 3],
    ) {
        let Some(width) = self.measure(line.value) else {
            return;
        };
        let scale = (line.size / EM).min(line.max_width / width.max(1.));
        // Accumulate advances in line-local coordinates. Changing only the
        // width of the display must not change the spacing of a caption.
        let mut x = -line.align * width;
        let baseline = (line.anchor[1]
            + scale
                * EM
                * if line.face == Face::Heading {
                    0.35
                } else {
                    0.29
                })
        .round()
            + offset[1];
        for ch in line.value.chars() {
            let letter = self.letters[&ch];
            let [u, v, w, h] = letter.source;
            if w > 0. && h > 0. {
                renderer.queue_tile(TileDrawRequest {
                    cache_id: self.id,
                    x: line.anchor[0] + ((x + letter.relative[0]) * scale).round() + offset[0],
                    y: baseline + letter.relative[1] * scale,
                    xl: w * scale,
                    yl: h * scale,
                    u,
                    v,
                    ul: w,
                    vl: h,
                    z: 1.,
                    color: [rgb[0], rgb[1], rgb[2], 1.],
                    poly_flags: 0x1000_0000,
                    u_scale: 1.,
                    v_scale: 1.,
                    texture_alpha: None,
                    fx2: center[0],
                    fy2: center[1],
                });
            }
            x += letter.advance + self.tracking;
        }
    }
}

/// A single cached, physical-resolution coverage mask. Drawing one quad per
/// layer avoids filtering tiny portions of a large atlas at fractional UVs.
/// Both the wrapping and glyph positions use coordinates local to the mask.
struct Caption {
    text: String,
    area: [f32; 3],
    width: u32,
    height: u32,
    origin: [f32; 2],
    edge: f32,
}

impl Caption {
    fn rasterize(atlas: &Atlas, value: &str, [w, h, top]: [f32; 3]) -> Option<(Self, Vec<u8>)> {
        if !top.is_finite() || !(0.0..h).contains(&top) || w < 1. || h < 1. {
            return None;
        }
        let mut size = (h / 30.).min(w / 40.);
        let max_width = (w * 0.91).min(1.20 * h);
        // Fit a short overrun on one line before wrapping a longer sentence.
        if let Some(width) = atlas.measure(value) {
            size = size.min((max_width * EM / (width + 0.01)).max(size * 0.87));
        }
        let mut lines;
        let available = (h - top).min(h * 0.17) * 0.88;
        loop {
            lines = atlas.wrap(value, max_width * EM / size)?;
            if lines.len() as f32 * size * 1.18 <= available || size <= h / 44. {
                break;
            }
            size *= 0.94;
        }
        if lines.is_empty() {
            return None;
        }
        let count = lines.len() as f32;
        size = size.min(available / (count * 1.18));
        let step = size * 1.18;
        let fraction = if lines.len() == 1 { 0.32 } else { 0.46 };
        let mid = (top + (h - top) * fraction).min(h - h * 0.018 - step * count / 2.);
        let longest = lines
            .iter()
            .map(|s| atlas.measure(s).unwrap_or_default())
            .fold(0., f32::max);
        let width = 2 * ((longest * size / EM).min(max_width) * 0.5 + size * 0.4).ceil() as u32;
        let height = (count * step + size * 0.5).ceil() as u32;
        if width == 0 || width > 8192 || height == 0 || height > 2048 {
            return None;
        }
        let mut pixels = vec![0_u8; (width * height * 4) as usize];
        for (i, line) in lines.iter().enumerate() {
            let advance = atlas.measure(line)?;
            let em = size.min(max_width * EM / advance.max(1.));
            let font = atlas
                .face
                .as_scaled(em * atlas.face.height_unscaled() / atlas.face.units_per_em()?);
            let mut x = (width as f32 - advance * em / EM) * 0.5;
            let baseline =
                (height as f32 * 0.5 + (i as f32 - (count - 1.) * 0.5) * step + em * 0.29).round();
            for ch in line.chars() {
                let mut glyph = font.scaled_glyph(ch);
                glyph.position = ab_glyph::point(x, baseline);
                x += font.h_advance(glyph.id);
                if let Some(outline) = font.outline_glyph(glyph) {
                    let p = outline.px_bounds();
                    if p.min.x < 0.
                        || p.min.y < 0.
                        || p.max.x > width as f32
                        || p.max.y > height as f32
                    {
                        return None;
                    }
                    outline.draw(|dx, dy, alpha| {
                        let index =
                            ((p.min.y as u32 + dy) * width + p.min.x as u32 + dx) as usize * 4;
                        let a = pixels[index].max((255. * alpha).round() as u8);
                        pixels[index..index + 4].fill(a);
                    });
                }
            }
        }
        Some((
            Self {
                text: value.to_owned(),
                area: [w, h, top],
                width,
                height,
                origin: [
                    ((w - width as f32) * 0.5).round(),
                    (mid - height as f32 * 0.5).round(),
                ],
                edge: (size * 0.044).round().max(1.),
            },
            pixels,
        ))
    }

    fn paint(&self, renderer: &mut RenderLoop, center: [f32; 2]) {
        let edge = self.edge;
        let shade = [0.025, 0.017, 0.035, 1.];
        for (dx, dy, color) in [
            (0., -edge, shade),
            (-edge, 0., shade),
            (edge, 0., shade),
            (0., edge, shade),
            (0., edge * 2., shade),
            (0., 0., [1., 0.966, 0.87, 1.]),
        ] {
            renderer.queue_tile(TileDrawRequest {
                cache_id: CAPTION,
                x: self.origin[0] + dx,
                y: self.origin[1] + dy,
                xl: self.width as f32,
                yl: self.height as f32,
                u: 0.,
                v: 0.,
                ul: self.width as f32,
                vl: self.height as f32,
                z: 1.,
                color,
                poly_flags: 0x1000_0000 | canvas_text::PF_NO_SMOOTH,
                u_scale: 1.,
                v_scale: 1.,
                texture_alpha: None,
                fx2: center[0],
                fy2: center[1],
            });
        }
    }
}

impl Text<'_> {
    pub(crate) fn draw(
        self,
        renderer: &mut RenderLoop,
        gpu: &CreatedDevice,
        center: [f32; 2],
        assets: &Assets,
    ) -> bool {
        let role = match &self {
            Self::Label(line) => line.face,
            Self::Subtitle { .. } => Face::Body,
        };
        let cell = match role {
            Face::Body => &assets.fonts.body,
            Face::Heading => &assets.fonts.heading,
        };
        let Some(atlas) = cell.get_or_init(|| Atlas::build(face(&assets.directory, role)?, role))
        else {
            return false;
        };
        match self {
            Self::Label(line) => {
                atlas.upload(renderer, gpu);
                if atlas.measure(line.value).is_none() {
                    return false;
                }
                atlas.draw_line(
                    renderer,
                    center,
                    &line,
                    [0.; 2],
                    [line.color.x, line.color.y, line.color.z],
                );
            }
            Self::Subtitle {
                value,
                area: [w, h],
                top,
            } => {
                let area = [w, h, top];
                let mut current = assets.fonts.caption.borrow_mut();
                if !renderer.is_texture_cached(CAPTION)
                    || !current
                        .as_ref()
                        .is_some_and(|c| c.area == area && c.text == value)
                {
                    let Some((mask, pixels)) = Caption::rasterize(atlas, value, area) else {
                        return false;
                    };
                    let mut options = TextureOptions::default();
                    options.sampler_key.no_smooth = true;
                    options.sampler_key.clamp_u = true;
                    options.sampler_key.clamp_v = true;
                    renderer.upload_texture(
                        gpu,
                        CAPTION,
                        mask.width,
                        mask.height,
                        &pixels,
                        options,
                    );
                    *current = Some(mask);
                }
                if let Some(mask) = current.as_ref() {
                    mask.paint(renderer, center);
                }
            }
        }
        true
    }
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn caption_pixels_ignore_wide_margins_and_keep_their_baseline() {
        let atlas = Atlas::build(face(Path::new(""), Face::Body).unwrap(), Face::Body).unwrap();
        let text = "Wait here, please.\nI will be right back.";
        for h in [480., 720., 1080., 1440., 2160.] {
            let top = h * 0.875;
            let mut original = None;
            for w in [h * 4. / 3., h * 16. / 9., h * 32. / 9.] {
                let (mask, pixels) = Caption::rasterize(&atlas, text, [w, h, top]).unwrap();
                assert!((2. * mask.origin[0] + mask.width as f32 - w).abs() <= 1.);
                assert!(mask.origin[1] >= top);
                assert!(mask.origin[1] + mask.height as f32 + mask.edge * 2. <= h);
                let (first, second) = pixels.split_at(pixels.len() / 2);
                assert!(first.contains(&255) && second.contains(&255));
                let sample = (mask.origin[1], mask.width, mask.height, pixels);
                assert!(original.get_or_insert_with(|| sample.clone()) == &sample);
            }
        }
        for text in ["", "A missing glyph \u{2603}"] {
            assert!(Caption::rasterize(&atlas, text, [1280., 720., 630.]).is_none());
        }
    }

    #[test]
    fn captions_wrap_at_natural_pauses_without_losing_words() {
        let atlas = Atlas::build(face(Path::new(""), Face::Body).unwrap(), Face::Body).unwrap();
        let text = "The sun has set behind the hills. The road is quiet now.";
        let width = atlas.measure(text).unwrap();
        assert_eq!(atlas.wrap(text, width).unwrap(), [text]);
        let lines = atlas.wrap(text, width * 0.74).unwrap();
        assert_eq!(
            lines,
            [
                "The sun has set behind the hills.",
                "The road is quiet now."
            ]
        );
        assert_eq!(atlas.wrap("One.\r\nTwo.", width).unwrap(), ["One.", "Two."]);
        for limit in [width * 0.1, width * 0.3, width * 0.55] {
            let wrapped = atlas.wrap(text, limit).unwrap();
            assert_eq!(wrapped.join(" "), text);
            assert!(
                wrapped
                    .iter()
                    .all(|line| atlas.measure(line).unwrap() <= limit || !line.contains(' '))
            );
        }
        assert!(atlas.wrap("Missing \u{2603}", width).is_none());
    }

    #[test]
    fn bundled_faces_cover_settings_and_dialogue() {
        for role in [Face::Body, Face::Heading] {
            let face = face(Path::new(""), role).unwrap();
            let atlas = Atlas::build(face, role).unwrap();
            assert!(atlas.measure("A–Z 0.5 144 FPS ‘Quotes’ …").is_some());
            assert!(atlas.coverage.iter().any(|a| *a > 0 && *a < 255));
            assert!(atlas.letters.values().all(|letter| {
                let [x, y, w, h] = letter.source;
                x + w <= WIDTH as f32 && y + h <= (atlas.coverage.len() / WIDTH) as f32
            }));
        }
    }
}
