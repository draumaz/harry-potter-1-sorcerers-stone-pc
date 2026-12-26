//! UE1 UMusic playback. The encoded export identifies the song across updates
//! without retaining a pointer to a collectible Unreal object.
use crate::mixer::{PcmFormat, QueueId, VoiceParams};
use crate::subsystem::Subsystem;
use std::sync::Arc;

pub(crate) struct Track {
    source: Arc<[u8]>,
    pub(crate) id: QueueId,
    pub(crate) finished: bool,
    paused: bool,
    gain: f32,
    looping: bool,
}

impl Subsystem {
    /// Update the embedded clip. Returns true once when a non-looping song ends.
    /// Rejects malformed streams or unavailable mixer operations.
    pub fn embedded_music(
        &mut self,
        source: Option<Arc<[u8]>>,
        gain: f32,
        looping: bool,
        paused: bool,
        restart: bool,
    ) -> Result<bool, String> {
        self.route_completions();
        let mixer = self.mixer.as_mut().ok_or("missing music mixer")?;
        let voice = mixer
            .voice(self.sources.len())
            .ok_or("missing music voice")?;
        let err = |e| format!("UMusic mixer: {e:?}");
        let Some(source) = source else {
            if self.embedded.is_some() {
                mixer.stop(voice).map_err(err)?;
                self.embedded = None;
            }
            return Ok(false);
        };
        let params = VoiceParams {
            gain,
            relative: true,
            rolloff: 0.0,
            looping,
            ..VoiceParams::default()
        };
        if let Some(track) = self.embedded.as_mut() {
            if Arc::ptr_eq(&track.source, &source) && !restart {
                if track.gain != gain || track.looping != looping {
                    mixer.set_voice(voice, params).map_err(err)?;
                    track.gain = gain;
                    track.looping = looping;
                }
                if track.paused != paused {
                    if paused {
                        mixer.pause(voice)
                    } else {
                        mixer.play(voice)
                    }
                    .map_err(err)?;
                    track.paused = paused;
                }
                return Ok(std::mem::take(&mut track.finished));
            }
        }
        let (format, bytes) = hp2_codecs::layer2::decode_export(&source)?;
        let layout = if format.channels == 1 {
            PcmFormat::Mono16
        } else {
            PcmFormat::Stereo16
        };
        let clip = mixer.clip(layout, format.rate, &bytes).map_err(err)?;
        mixer.stop(voice).map_err(err)?;
        mixer.set_voice(voice, params).map_err(err)?;
        let id = mixer.queue(voice, &clip).map_err(err)?;
        if !paused {
            mixer.play(voice).map_err(err)?;
        }
        if std::env::var_os("HP2_VERIFY_AUDIO_STATS").is_some() {
            eprintln!(
                "<HP1_MUSIC> rate={} channels={} frames={} looping={looping} gain={gain} paused={paused}",
                format.rate,
                format.channels,
                clip.len()
            );
        }
        self.embedded = Some(Track {
            source,
            id,
            finished: false,
            paused,
            gain,
            looping,
        });
        Ok(false)
    }
}

// Encoded track contents must not appear in subsystem diagnostics.
impl std::fmt::Debug for Track {
    fn fmt(&self, f: &mut std::fmt::Formatter<'_>) -> std::fmt::Result {
        f.debug_struct("Track")
            .field("id", &self.id)
            .field("encoded_len", &self.source.len())
            .finish_non_exhaustive()
    }
}

#[test]
#[ignore = "requires authenticated HP1 UMusic exports"]
fn hp1_music() {
    use std::{env, fs, path::PathBuf};
    let path = |name| PathBuf::from(env::var_os(name).unwrap());
    let rows = fs::read_to_string(path("HP1_PACKAGE_ROWS").with_file_name("layer2.tsv")).unwrap();
    let (size, start, package) = rows
        .lines()
        .filter_map(|line| {
            let mut fields = line.split('\t');
            let name = fields.next()?;
            if fields.next()? != "Engine.Music" {
                return None;
            }
            let start = fields.next()?.parse::<usize>().unwrap();
            let size = fields.next()?.parse::<usize>().unwrap();
            Some((size, start, name))
        })
        .min()
        .unwrap();
    let data = fs::read(path("HP1_TEST_DATA_ROOT").join(package)).unwrap();
    let source: Arc<[u8]> = data[start..start + size].into();
    let (control, mut signal) = crate::mixer::mixer(44100, 1, 8, 64).unwrap();
    let mut audio = Subsystem::new(0);
    audio.mixer = Some(control);
    let mut update = |looping, paused, restart| {
        audio
            .embedded_music(Some(source.clone()), 1.0, looping, paused, restart)
            .unwrap()
    };
    let mut samples = vec![0.0; 88200];
    assert!(!update(false, true, false));
    signal.render_interleaved(&mut samples);
    assert!(samples.iter().all(|&v| v == 0.0));
    assert!(!update(false, false, false));
    let mut active = 0;
    let mut seconds = 0;
    while !update(false, false, false) {
        signal.render_interleaved(&mut samples);
        active += samples.iter().filter(|&&v| v != 0.0).count();
        seconds += 1;
        assert!(seconds < 120);
    }
    assert!(active > 0);
    assert!(!update(false, false, false));
    assert!(!update(true, false, true));
    for _ in 0..seconds * 2 {
        signal.render_interleaved(&mut samples);
        assert!(!update(true, false, false));
    }
    assert!(
        !audio
            .embedded_music(None, 1.0, false, false, false)
            .unwrap()
    );
    signal.render_interleaved(&mut samples);
    assert!(samples.iter().all(|&v| v == 0.0));
    fs::write(
        path("HP2_ARTIFACT_DIR").join("music.txt"),
        format!("{package} active_samples={active} seconds_rounded_up={seconds}\n"),
    )
    .unwrap();
}
