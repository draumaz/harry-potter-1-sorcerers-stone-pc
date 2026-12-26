//! MPEG audio Layer II frame decoding for mono and stereo UE1 sound banks.
//! ISO/IEC 11172-3 sections 2.4.3 and Annex B, and ISO/IEC 13818-3 table B.1.
//! No seeking, CRC, free format, joint stereo or multichannel extensions.

use std::sync::LazyLock;

// ISO/IEC 11172-3 table B.3. First half of the synthesis window in Q16.
// Reflect across index 256 with opposite sign except at multiples of 64.
const HALF: [i32; 257] = [
    0, -1, -1, -1, -1, -1, -1, -2, -2, -2, -2, -3, -3, -4, -4, -5, -5, -6, -7, -7, -8, -9, -10,
    -11, -13, -14, -16, -17, -19, -21, -24, -26, -29, -31, -35, -38, -41, -45, -49, -53, -58, -63,
    -68, -73, -79, -85, -91, -97, -104, -111, -117, -125, -132, -139, -147, -154, -161, -169, -176,
    -183, -190, -196, -202, -208, 213, 218, 222, 225, 227, 228, 228, 227, 224, 221, 215, 208, 200,
    189, 177, 163, 146, 127, 106, 83, 57, 29, -2, -36, -72, -111, -153, -197, -244, -294, -347,
    -401, -459, -519, -581, -645, -711, -779, -848, -919, -991, -1064, -1137, -1210, -1283, -1356,
    -1428, -1498, -1567, -1634, -1698, -1759, -1817, -1870, -1919, -1962, -2001, -2032, -2057,
    -2075, -2085, -2087, -2080, -2063, 2037, 2000, 1952, 1893, 1822, 1739, 1644, 1535, 1414, 1280,
    1131, 970, 794, 605, 402, 185, -45, -288, -545, -814, -1095, -1388, -1692, -2006, -2330, -2663,
    -3004, -3351, -3705, -4063, -4425, -4788, -5153, -5517, -5879, -6237, -6589, -6935, -7271,
    -7597, -7910, -8209, -8491, -8755, -8998, -9219, -9416, -9585, -9727, -9838, -9916, -9959,
    -9966, -9935, -9863, -9750, -9592, -9389, -9139, -8840, -8492, -8092, -7640, -7134, 6574, 5959,
    5288, 4561, 3776, 2935, 2037, 1082, 70, -998, -2122, -3300, -4533, -5818, -7154, -8540, -9975,
    -11455, -12980, -14548, -16155, -17799, -19478, -21189, -22929, -24694, -26482, -28289, -30112,
    -31947, -33791, -35640, -37489, -39336, -41176, -43006, -44821, -46617, -48390, -50137, -51853,
    -53534, -55178, -56778, -58333, -59838, -61289, -62684, -64019, -65290, -66494, -67629, -68692,
    -69679, -70590, -71420, -72169, -72835, -73415, -73908, -74313, -74630, -74856, -74992, 75038,
];

struct Bits<'a> {
    data: &'a [u8],
    pos: usize,
}

impl Bits<'_> {
    fn get(&mut self, count: u32) -> Result<u32, &'static str> {
        let mut left = count as usize;
        let mut value = 0;
        while left != 0 {
            let byte = *self
                .data
                .get(self.pos / 8)
                .ok_or("truncated Layer II payload")?;
            let available = 8 - self.pos % 8;
            let take = available.min(left);
            value = (value << take) | ((u32::from(byte) >> (available - take)) & ((1 << take) - 1));
            self.pos += take;
            left -= take;
        }
        Ok(value)
    }

    fn triplet(&mut self, levels: u32) -> Result<[f32; 3], &'static str> {
        let packed = match levels {
            3 => 5,
            5 => 7,
            9 => 10,
            _ => 0,
        };
        let mut group = self.get(packed)?;
        let mut samples = [0.0; 3];
        for s in &mut samples {
            let n = if packed == 0 {
                self.get(levels.ilog2() + 1)?
            } else {
                let n = group % levels;
                group /= levels;
                n
            };
            if n >= levels {
                return Err("invalid Layer II sample");
            }
            *s = ((2 * n + 1) as f32 - levels as f32) / levels as f32;
        }
        if group != 0 {
            return Err("invalid Layer II grouped samples");
        }
        Ok(samples)
    }
}

#[derive(Clone, Copy, PartialEq, Eq, Debug)]
pub struct Format {
    pub rate: u32,
    pub channels: usize,
    kbps: u32,
}

impl Format {
    fn header(frame: &[u8]) -> Result<Self, &'static str> {
        let &[0xff, version @ (0xf5 | 0xfd), flags, mode, ..] = frame else {
            return Err("expected unprotected Layer II frame");
        };
        let channels = match mode >> 6 {
            0 => 2,
            3 => 1,
            _ => return Err("unsupported Layer II channel mode"),
        };
        let index = usize::from(flags >> 4);
        let sample_index = usize::from((flags >> 2) & 3);
        let (rate, kbps) = if version == 0xf5 {
            (
                [22050, 24000, 16000, 0][sample_index],
                [
                    0, 8, 16, 24, 32, 40, 48, 56, 64, 80, 96, 112, 128, 144, 160, 0,
                ][index],
            )
        } else {
            (
                44100,
                [
                    0, 32, 48, 56, 64, 80, 96, 112, 128, 160, 192, 224, 256, 320, 384, 0,
                ][index],
            )
        };
        if rate == 0
            || kbps == 0
            || (version == 0xfd
                && (sample_index != 0 || !(32..=80).contains(&(kbps / channels as u32))))
        {
            return Err("unsupported Layer II rate");
        }
        Ok(Self {
            rate,
            channels,
            kbps,
        })
    }

    // Select the applicable row of tables B.2a, B.2c or MPEG-2 B.1.
    fn allocation(self, band: usize) -> &'static [u32] {
        if self.rate < 32000 {
            match band {
                0..=3 => &[
                    0, 3, 5, 7, 9, 15, 31, 63, 127, 255, 511, 1023, 2047, 4095, 8191, 16383,
                ],
                4..=10 => &[0, 3, 5, 9, 15, 31, 63, 127],
                11..=29 => &[0, 3, 5, 9],
                _ => &[],
            }
        } else if self.kbps / self.channels as u32 <= 48 {
            match band {
                0..=1 => &[
                    0, 3, 5, 9, 15, 31, 63, 127, 255, 511, 1023, 2047, 4095, 8191, 16383, 32767,
                ],
                2..=7 => &[0, 3, 5, 9, 15, 31, 63, 127],
                _ => &[],
            }
        } else {
            match band {
                0..=2 => &[
                    0, 3, 7, 15, 31, 63, 127, 255, 511, 1023, 2047, 4095, 8191, 16383, 32767, 65535,
                ],
                3..=10 => &[
                    0, 3, 5, 7, 9, 15, 31, 63, 127, 255, 511, 1023, 2047, 4095, 8191, 65535,
                ],
                11..=22 => &[0, 3, 5, 7, 9, 15, 31, 65535],
                23..=26 => &[0, 3, 5, 65535],
                _ => &[],
            }
        }
    }
}

static BASIS: LazyLock<[[f32; 32]; 64]> = LazyLock::new(|| {
    std::array::from_fn(|i| {
        std::array::from_fn(|k| {
            (((16 + i) * (2 * k + 1)) as f64 * std::f64::consts::PI / 64.0).cos() as f32
        })
    })
});

struct Filter {
    ring: [[f32; 64]; 16],
    current: usize,
}

impl Filter {
    fn synthesize(&mut self, bands: &[f32; 32], pcm: &mut [i16], stride: usize) {
        self.current = (self.current + 15) % 16;
        for (dest, basis) in self.ring[self.current].iter_mut().zip(BASIS.iter()) {
            *dest = bands.iter().zip(basis).map(|(x, y)| x * y).sum();
        }
        let mut row = [0.0f32; 32];
        for i in 0..16 {
            let source = &self.ring[(self.current + i) % 16][(i % 2) * 32..];
            for (j, y) in row.iter_mut().enumerate() {
                let k = i * 32 + j;
                let weight = if k <= 256 {
                    HALF[k]
                } else if k % 64 == 0 {
                    HALF[512 - k]
                } else {
                    -HALF[512 - k]
                };
                *y += source[j] * weight as f32;
            }
        }
        for (sample, value) in pcm.iter_mut().step_by(stride).zip(row) {
            *sample = (value * 0.5).round() as i16;
        }
    }
}

#[derive(Default, Clone, Copy)]
struct Band {
    levels: u32,
    scfsi: u32,
    gains: [f32; 3],
}

/// One decoder per stream, retaining the polyphase filter across frames.
pub struct Decoder<'a> {
    data: &'a [u8],
    format: Format,
    filters: Box<[Filter]>,
}

impl<'a> Decoder<'a> {
    /// Reads the format without consuming a frame. Rejects unsupported headers.
    pub fn new(data: &'a [u8]) -> Result<Self, &'static str> {
        let format = Format::header(data)?;
        Ok(Self {
            data,
            format,
            filters: (0..format.channels)
                .map(|_| Filter {
                    ring: [[0.; 64]; 16],
                    current: 0,
                })
                .collect(),
        })
    }

    pub fn format(&self) -> Format {
        self.format
    }

    /// Decode 1152 interleaved samples per channel. Stop using the decoder
    /// after any error. Container terminators must be removed by the caller.
    pub fn frame(&mut self, pcm: &mut [i16]) -> Result<bool, &'static str> {
        if self.data.is_empty() {
            return Ok(false);
        }
        let f = self.format;
        let (frame, remaining) = split_frame(self.data, f)?;
        let channels = f.channels;
        if pcm.len() != channels * 1152 {
            return Err("incorrect Layer II output length");
        }
        let mut bits = Bits {
            data: frame,
            pos: 0,
        };
        let mut bands = [Band::default(); 64];
        let bands = &mut bands[..32 * channels];
        for (band, pair) in bands.chunks_exact_mut(channels).enumerate() {
            let table = f.allocation(band);
            if table.is_empty() {
                break;
            }
            for b in pair {
                b.levels = table[bits.get(table.len().ilog2())? as usize];
            }
        }
        for b in bands.iter_mut().filter(|b| b.levels != 0) {
            b.scfsi = bits.get(2)?;
        }
        for b in bands.iter_mut().filter(|b| b.levels != 0) {
            let mut gain = || {
                bits.get(6).map(|v| {
                    if v == 63 {
                        0.
                    } else {
                        2.0f32.powf(1. - v as f32 / 3.)
                    }
                })
            };
            let a = gain()?;
            b.gains = match b.scfsi {
                0 => [a, gain()?, gain()?],
                1 => [a, a, gain()?],
                2 => [a; 3],
                _ => {
                    let c = gain()?;
                    [a, c, c]
                }
            };
        }
        for group in 0..12 {
            let mut samples = [[[0.; 32]; 2]; 3];
            for (i, b) in bands.iter().enumerate() {
                if b.levels != 0 {
                    for (row, v) in samples.iter_mut().zip(bits.triplet(b.levels)?) {
                        row[i % channels][i / channels] = v * b.gains[group / 4];
                    }
                }
            }
            for (index, row) in samples.iter().enumerate() {
                let start = (group * 3 + index) * 32 * channels;
                for (channel, filter) in self.filters.iter_mut().enumerate() {
                    filter.synthesize(&row[channel], &mut pcm[start + channel..], channels);
                }
            }
        }
        self.data = remaining;
        Ok(true)
    }
}

fn split_frame(data: &[u8], format: Format) -> Result<(&[u8], &[u8]), &'static str> {
    if Format::header(data)? != format {
        return Err("Layer II stream format changed");
    }
    let size = (144000 * format.kbps / format.rate) as usize + usize::from((data[2] >> 1) & 1);
    let frame = data.get(4..size).ok_or("truncated Layer II frame")?;
    Ok((frame, &data[size..]))
}

fn export_stream(data: &[u8]) -> Result<&[u8], &'static str> {
    data.strip_suffix(&[0])
        .ok_or("missing Layer II export terminator")
}

/// Duration in seconds for script queries made before mixer registration.
/// Walk complete frames including padding without allocating or synthesizing PCM.
/// This checks framing only. Decode the stream to validate sample groups.
pub fn export_duration(data: &[u8]) -> Result<f32, &'static str> {
    let mut stream = export_stream(data)?;
    let format = Format::header(stream)?;
    let mut frames = 0u64;
    while !stream.is_empty() {
        (_, stream) = split_frame(stream, format)?;
        frames += 1;
    }
    Ok((frames * 1152) as f32 / format.rate as f32)
}

/// Decode a zero-terminated Layer II export to little-endian signed PCM.
/// Rejects damaged framing, including a missing package terminator.
pub fn decode_export(data: &[u8]) -> Result<(Format, Vec<u8>), &'static str> {
    let stream = export_stream(data)?;
    let mut decoder = Decoder::new(stream)?;
    let format = decoder.format();
    let mut frame = vec![0i16; format.channels * 1152];
    let mut pcm = Vec::new();
    while decoder.frame(&mut frame)? {
        if pcm.len() > i32::MAX as usize - frame.len() * 2 {
            return Err("Layer II clip exceeds mixer limits");
        }
        pcm.try_reserve(frame.len() * 2)
            .map_err(|_| "cannot allocate Layer II samples")?;
        pcm.extend(frame.iter().flat_map(|sample| sample.to_le_bytes()));
    }
    Ok((format, pcm))
}
