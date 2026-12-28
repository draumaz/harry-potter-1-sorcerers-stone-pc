# Harry Potter and the Sorcerer's Stone — Native Linux Rust Port

A native Linux x86-64 port of *Harry Potter and the Sorcerer's Stone* (2001, US PC retail) built on [cefege's shared Rust Unreal Engine 1 reimplementation](https://github.com/cefege/harry-potter-2-chamber-of-secrets-pc/tree/1f8aa95d0a8dde62eb58de628815d3a07df80428).

It runs the original retail game packages directly on modern Linux with Vulkan rendering, native audio, true Hor+ widescreen/ultrawide support, and high-refresh presentation—without Wine, Proton, Direct3D 7 wrappers, or legacy Windows DRM.

> **Bring your own game data.** No copyrighted game assets, disc images, executables, or saved games are included in this repository. You need your own copy of the US English PC release.

---

## How It Improves on the 2001 PC Release

| Area | Original 2001 Windows PC Release | Native Linux Rust Port |
| --- | --- | --- |
| **Platform & DRM** | 32-bit Windows 98/XP binary, Direct3D 7 / software renderer, SafeDisc disc check | Native 64-bit Linux x86-64 Rust executable with Vulkan (`wgpu`), compatible back to glibc 2.35 (Ubuntu 22.04+ / Arch) |
| **Widescreen & 4K** | 4:3 only (stretched or cropped on modern monitors) | True **Hor+ projection** verified across 4:3, 16:9, 21:9, and 32:9 up to **3840×2160 (4K)**; aspect-preserved HUD, menus, subtitles, and cutscenes; accurate mouse and spell targeting at every aspect ratio |
| **High Refresh Rate** | Frame-rate-coupled UE1 loop; physics, doors, broom flight, and cutscenes break at high FPS | **Fixed 60 Hz simulation** decoupled from rendering, verified across 30–240 Hz; defaults to **borderless fullscreen** at native desktop resolution and monitor refresh rate |
| **Performance** | Legacy single-threaded D3D7 path | Modern Vulkan renderer with hardware-friendly mipmaps and texture upload caching; measured **200+ FPS in Quidditch** and **500+ FPS in dungeons** at 1080p (**155–300 FPS at 4K**) on a laptop NVIDIA Quadro T1000 Max-Q |
| **Audio** | Legacy DirectSound / Galaxy 3D audio | Native Rust audio engine over **PulseAudio / ALSA** with HRTF spatial audio (SADIE H14) and built-in MPEG Layer II music + UE1 sound decoding |
| **Input** | Legacy DirectInput mouse/keyboard | Native **X11 (`xinput2`) and Wayland (`zwp_relative_pointer_v1`)** relative mouse support, plus modern gamepad support (`gilrs` + SDL GameControllerDB) |
| **Saves & Reliability** | Writes into install directory; prone to actor bloat and crashes on modern OSes | Clean XDG per-user data and save layout (`~/.local/share/harry-potter-1/User/Save`); fixes save-file actor bloat (such as expired forest snail trails causing stack overflows), mid-motion door save drift, and numerous UE1 stability bugs |
| **Installation** | 2001 InstallShield wizard | Single-command SHA-256-verified disc importer (`./play --install-data`) that copies only the 269 required US retail data files and leaves the Windows binary behind |

---

## Quick Start (Packaged Linux Preview)

If you have built or extracted the local Linux archive (`hp1-linux-x86_64-preview`), mount your US English PC disc (the folder containing `System`, `Maps`, and `Music`) and run:

```sh
./play --install-data "/path/to/disc"
./play --check-data
./play
```

- `--install-data` copies and SHA-256-verifies all 269 required retail files (including the English configuration template from `System/0`) into `$XDG_DATA_HOME/harry-potter-1/Unreal` (default `~/.local/share/harry-potter-1/Unreal`). It never overwrites an existing directory.
- Run `./play -window` to launch in windowed mode, or `./play "/path/to/Unreal"` to point at an already-prepared data directory.
- Saves and user configuration are stored cleanly under `$XDG_DATA_HOME/harry-potter-1/User` (`~/.local/share/harry-potter-1/User`). Use a separate `XDG_DATA_HOME` for an isolated test profile.
- Verify the package files anytime with `sha256sum -c SHA256SUMS`.

### System Requirements

- **OS:** Linux x86-64 (glibc 2.35 or newer; verified on Arch Linux and Ubuntu 22.04 Jammy runtime)
- **GPU:** Vulkan-capable GPU (verified on NVIDIA and Intel UHD Graphics)
- **Display & System Libraries:** X11 or Xwayland (with native Wayland pointer support), GTK 3, `libX11`, `libudev`, PulseAudio / ALSA
- **Data:** User-supplied US English retail PC copy of *Harry Potter and the Sorcerer's Stone* (Python 3.10+ is only needed for `--install-data` / `--check-data`)

---

## Building from Source

This repository distributes the HP1 porting patch and original port files cleanly separated from upstream engine history.

### 1. Assemble the Engine Tree

```sh
./prepare-engine.sh ../hp1-engine
cd ../hp1-engine
```

`prepare-engine.sh` creates a fresh directory, fetches the pinned engine commit (`1f8aa95`), verifies and applies [engine.patch](engine.patch), and installs the files listed in [new-files.txt](new-files.txt). To work offline, pass an existing local checkout as a second argument.

### 2. Prepare Retail Data & Build

Follow `Docs/BUILDING.md` in the assembled tree for Rust/CMake toolchain setup, then run:

```sh
disc=/path/to/mounted/disc
python3 Build/prepare_hp1_data.py --from-disc "$disc" --root HarryPotter1/Unreal
python3 Build/prepare_hp1_data.py --root HarryPotter1/Unreal --check

cmake --preset linux-x64 -B out/hp1-managed -DHP1_BUILD_REFERENCE_PLAYER=ON
cmake --build out/hp1-managed --target hp1_reference_player
cmake -S . -B out/hp1-managed

ctest --test-dir out/hp1-managed --no-tests=error -R '^hp1_data_admission$'
out/hp1-managed/hp1-reference/release/hp2_game_rust -datadir="$PWD/HarryPotter1/Unreal"
```

To create the standalone distributable Linux tarball (with `./play`, `tools/prepare_hp1_data.py`, licenses, and `SHA256SUMS`):

```sh
cmake --build out/hp1-managed --target hp1_linux_preview
```

See **Build a local HP1 preview** in `Docs/OPERATIONS.md` inside the assembled tree for glibc sysroot linking and archive verification.

---

## Status & Verification

![60% of port milestones verified. All 30 campaign maps reached (29 from New Game). 70 of 73 saves matched across NVIDIA and Intel.](Docs/progress.svg)

All **30 campaign maps** (every `Lev*.unr` through `Snapes_Office.unr`), **all 41 maps** in the retail data set, the **Mirror of Erised boss fight**, **storybook ending**, **credits**, and **return to title** run natively on Linux. Independent NVIDIA, Intel, and 269-file disc-installation chains have now verified **70 of 73 saves from New Game** (29 of 30 campaign maps, through `potion_book` in `Lev5_Final.unr`) with **70/73 byte-identical saves (140 files)** across NVIDIA and Intel—leaving only the final 3 saves (`quirrell_book`, `mirror_book`, `office`) and credits to close the end-to-end New Game chain.

### Verified Capabilities

- **Retail data & loader:** Rust package loader and independent verifier agree across all 242 US retail packages and all 269 installed disc files.
- **Full campaign & saves:** Opening menu through lessons, challenges, Quidditch matches, dungeons, stealth, library, Fluffy, Devil's Snare, Flying Keys, Wizard's Chess, final chambers, Mirror fight, office autosave, and credits. Death/reload recovery and slot switching preserve inventory, stars, and house points.
- **Rendering & performance:** Bit-exact rendering verified across NVIDIA and Intel (`hp1_render_compare`), 41/41 map sweep, dual-format P8/DXT1 texture and mipmap pipeline, surface lighting, and 155–504 FPS live frame pacing from 1080p to 4K on a Quadro T1000 Max-Q.
- **Widescreen & high-refresh determinism:** Hor+ projection, menu/HUD alignment, mouse clicks, spell targeting, cutscene framing, audio timing, and 60 Hz physics match across 4:3–32:9 and 30–240 Hz.
- **Audio & Linux compatibility:** Title music, dialogue, and ambient effects verified offline and over PulseAudio; glibc 2.35 preview package verified on both Arch Linux and Ubuntu 22.04 Jammy runtime.

### Current Limitations & Remaining Work

- **Interpreter build only (for now):** The player currently runs HP1 UnrealScript via the reference VM interpreter rather than ahead-of-time compiled scripts (which requires an offline `.NET` script-export pass).
- **Original Windows saves:** Cross-compatibility with save files created by the 2001 Windows executable has not yet been tested.
- **Physical high-refresh display:** High-FPS pacing (up to 240 FPS) has been measured on virtual displays; physical >60 Hz monitor scanout remains to be tested.
- **Stock network packages:** HP1 is single-player, and full loading of Epic's unused stock multiplayer/web packages (`IpDrv`, `IpServer`, `UBrowser`, `UWeb`) still stops at `IpDrv.InternetLink.Validate`.
- **Direct launch of `Lev3_Quid2`:** Launching the second Quidditch map directly from the command line (bypassing campaign play) starts below the pitch due to original league-mode map script behavior; playing it normally in the campaign works properly.
- **HP2 regression testing:** HP2 retains its own default player and data root; full HP2 retail/prototype qualification is outside this HP1-only workspace.

---

<details>
<summary>Detailed verification report, CTest suite, and campaign breakdown</summary>

Full technical history, failure investigations, hardware measurements, and reproduction commands are maintained in [Docs/HP1_PORT_STATUS.md](Docs/HP1_PORT_STATUS.md).

### Key CTest Targets

Run individual integration tests from a configured build directory (use `env -u WAYLAND_DISPLAY` or your headless display wrapper if running offscreen):

```sh
ctest --test-dir out/hp1-managed --no-tests=error --output-on-failure -R '^hp1_smoke$'
```

| Test Group | Coverage |
| --- | --- |
| `hp1_data_admission`, `hp1_preview_install`, `hp1_preview_launch` | 269-file disc installation, SHA-256 verification, clean user profile launch |
| `hp1_smoke`, `hp1_extended_smoke`, `hp1_desktop_sweep`, `hp1_render_compare` | Boot, 41-map sweep, bit-exact GPU rendering comparison, surface lighting |
| `hp1_menu_input`, `hp1_audio`, `hp1_save_roundtrip`, `hp1_slot_switch` | Stock menus, audio mixer, save/reload, multi-slot switching |
| `hp1_widescreen_projection`, `hp1_ui_alignment`, `hp1_mouse_accuracy`, `hp1_spell_projection`, `hp1_wide_lesson`, `hp1_wide_cutscene`, `hp1_wide_effects`, `hp1_match_aspect` | Hor+ framing, HUD/menu layout, mouse/spell aiming, cutscenes, and Quidditch across 4:3–32:9 |
| `hp1_high_refresh`, `hp1_frame_independence`, `hp1_gameplay_timing`, `hp1_jump_timing`, `hp1_save_timing`, `hp1_audio_timing`, `hp1_realtime_quidditch`, `hp1_realtime_gameplay` | Fixed 60 Hz determinism (30–240 Hz) and live 1080p/1440p/4K/21:9 frame pacing |
| `hp1_campaign_chain`, `hp1_campaign_resume`, `hp1_campaign_ending`, `hp1_chain_compare` | Cryptographically chained New Game progression through all 73 saves, cross-GPU byte-identical save verification, and credits |

### Campaign Coverage

- **Opening & First Lessons (`Lev_Tut1` – `Lev_Tut3b`):** Opening tutorial, card trade, Flipendo challenge & fall recovery, all 82 broom-school hoops, Alohomora, Wingardium Leviosa, lower hall Peeves & firecracker duels.
- **Grounds, Greenhouses & Forest (`Lev2_HogFront` – `Lev2_Quid1`):** Snail gates, hedge garden, Incendio lesson & greenhouse stars, fountain, broom chase, Forbidden Forest, Fire Seeds caves, first campaign Quidditch win.
- **Lumos, Potions & Troll (`Lev3_Intro` – `Lev3_Quid2`):** Spiral stairs, Lumos lesson & challenge, Peeves boss duel, Potions dungeon (Moly, Wiggentree Bark, Flobberworm Mucus, Dittany), rotating wall & gallery recovery, Troll chase & bathroom fight, second Quidditch win.
- **Stealth, Library & Final Chambers (`Lev4_Sneak` – `Snapes_Office`):** Invisibility Cloak patrols, moving bookcases, library & tower, Mirror of Erised stealth visit, Fluffy, Devil's Snare, Flying Keys, Wizard's Chess, final potion puzzle, Quirrell block chamber, Mirror boss fight, storybook ending, office save, and credits.

</details>

---

## License & Attribution

The shared Rust engine and HP1 porting code are MIT licensed; see [LICENSE](LICENSE). All original *Harry Potter* game assets, scripts, and trademarks belong to their respective owners.
