# Harry Potter and the Sorcerer's Stone — Native Linux Rust Port

A native Linux x86-64 port of *Harry Potter and the Sorcerer's Stone* (2001, US PC retail) built on [cefege's shared Rust Unreal Engine 1 reimplementation](https://github.com/cefege/harry-potter-2-chamber-of-secrets-pc/tree/1f8aa95d0a8dde62eb58de628815d3a07df80428).

**Play from New Game through the credits on Linux.** This unofficial port reads the original retail packages directly, renders with Vulkan and supports widescreen displays. It runs without Wine or Proton.

The [v1.0.0 candidate](#release-checklist) supports offline single-player on Linux x86-64. The native player runs the scripts from your own disc. Start a new game or use saves created by this port. Back up your saves before upgrading.

> **Bring your own game data.** No copyrighted game assets, disc images, executables, or saved games are included in this repository. You need your own copy of the US English PC release.

---

## How It Improves on the 2001 PC Release

| Area | Original 2001 Windows PC Release | Native Linux Rust Port |
| --- | --- | --- |
| **Platform** | 32-bit Windows executable | Native 64-bit Linux executable with Vulkan (`wgpu`). The tested portable build uses glibc 2.35. |
| **Widescreen** | 4:3 layout | Hor+ widens the view while preserving vertical framing. Checks cover 4:3, 16:10, 16:9, 21:9 and 32:9, including HUD and mouse alignment. |
| **Frame pacing** | Legacy UE1 timing | Fixed 60 Hz simulation with separate presentation. Tests cover 30–240 FPS, uncapped rendering and VSync. The player defaults to borderless fullscreen at desktop resolution. |
| **Rendering** | Legacy Direct3D 7 or software rendering | Cached texture uploads and mipmaps. [Live measurements](#performance) cover 1080p through 4K. |
| **Audio** | DirectSound / Galaxy | Native Linux audio, spatial mixing and decoding of the game's MPEG Layer II streams. |
| **Input** | Windows keyboard and mouse | Linux relative mouse input and corrected pointer and spell coordinates in wide viewports. The shared engine also includes gamepad support. |
| **Saves** | Local installation | Per-user save slots, separate from installed data. Tests cover slot switching, moving doors, death and reload. |
| **Installation** | InstallShield | The local installer verifies and copies 269 US English retail files. The Windows executable stays on the disc. |

---

## Quick Start

This repository distributes source. [Build the player](#building-from-source) to get the archive and its checksum. For the v1.0.0 package, place both files in a new directory and open a terminal there. Stop if either checksum check fails.

```sh
sha256sum -c hp1-linux-x86_64-v1.0.0.tar.gz.sha256
tar -xpf hp1-linux-x86_64-v1.0.0.tar.gz
cd hp1-linux-x86_64-v1.0.0
sha256sum -c SHA256SUMS
./play --version
```

Mount your US English PC disc. Replace `/path/to/disc` with the folder containing `System`, `Maps` and `Music`.

```sh
./play --install-data "/path/to/disc"
./play --check-data
./play
```

Once the data check reports **269 files verified**, you can unmount the disc. For later launches run `./play` or `./play -window`. You can also use `./play "/path/to/Unreal"` with a separately prepared data directory.

### Saves and upgrades

The default location is `~/.local/share/harry-potter-1/`, or `$XDG_DATA_HOME/harry-potter-1/` when an absolute data home is set. The disc files go in `Unreal/`, saves in `User/Save/`, and preferences in `User/HP.ini` and `User/User.ini`.

**Upgrading** — Back up the entire `User/` directory with the game closed. Extract the new player separately and run `./play --check-data`. The installer refuses to replace an existing data directory. If you need a fresh profile, point `XDG_DATA_HOME` to a new absolute directory for both installation and play.

If the installer reports that the destination already exists, run `./play --check-data`. A valid installation is ready to play. If the check fails, keep the old data and saves, then reinstall from the disc into a fresh data home.

**Original Windows saves are unverified.** For a private experiment with a trusted pair, the [source-only import tool](Build/import_hp1_save.py) can inspect both files and copy them into a new profile. See [save import and upgrades](Docs/HP1_PORT_STATUS.md#save-import-and-upgrades) for limits and instructions.

### Display settings

The player uses the monitor refresh rate when available. To choose a cap, close the game, back up `User/HP.ini` and set `FrameRateLimit` in its existing `[Engine.GameEngine]` section. Use a value such as `60`, `120` or `144`, or `0` for no software cap. Set `UseVSync=True` or `UseVSync=False` under `[WgpuDrv.WgpuRenderDevice]`. Add that section if absent. Restart the player to apply the settings.

### System requirements

- **Linux x86-64** with a Vulkan driver, X11 or Xwayland, GTK 3, libX11, libudev, PulseAudio and ALSA libraries.
- **glibc 2.35** for the tested portable build. A build linked against a newer system can require a newer glibc.
- **Python 3.10 or newer** for installation and data checks. Running the extracted player with prepared data does not require Python.

### Troubleshooting

- If fullscreen startup fails, try `./play -window`. Check that the Vulkan driver can present to your X11 or Xwayland session. Intel presentation requires DRI3 on X11.
- For a bug report, include `./play --version`, your Linux distribution, GPU, driver, display mode and steps to reproduce. The engine version shown in a diagnostic log is separate from the package version. Keep game files, saves and private logs out of public issues.

---

## Building from Source

The repository contains a patch against a pinned upstream commit and the additional HP1 source files.

### 1. Assemble the Engine Tree

```sh
./prepare-engine.sh ../hp1-engine
cd ../hp1-engine
```

`prepare-engine.sh` creates a fresh directory, fetches the pinned engine commit (`1f8aa95`), verifies and applies [engine.patch](engine.patch), and installs the files listed in [new-files.txt](new-files.txt). To work offline, pass an existing local checkout as a second argument.

### 2. Build a Linux package

Use the Linux prerequisites in the assembled tree's `Docs/BUILDING.md`, Rust 1.99 or later, Python 3.10 or later and GNU `readelf`. Prepare the Cargo cache once while online. The package build runs Cargo offline. No game data is needed to build the player.

```sh
cargo fetch --locked --target x86_64-unknown-linux-gnu
cmake --preset linux-x64 -B out/hp1-build -DHP1_BUILD_REFERENCE_PLAYER=ON \
  -DHP1_PREVIEW_SYSROOT="${HP1_SDK:-}"
cmake --build out/hp1-build --target hp1_linux_release
cd out/hp1-build/hp1-release
```

Continue with [Quick Start](#quick-start). The versioned package enforces a glibc 2.35 ceiling. On a newer build host, set `HP1_SDK` to a compatible multiarch sysroot before configuring. See **Build and verify the standalone HP1 Linux package** in the assembled tree's `Docs/OPERATIONS.md` for setup and verification.

For a local build using your system libraries, you can instead run the following from the assembled tree. Extract the printed archive, enter `hp1-linux-x86_64-preview/` and follow the disc installation steps above.

```sh
cmake --preset linux-x64 -B out/hp1-local -DHP1_BUILD_REFERENCE_PLAYER=ON
cmake --build out/hp1-local --target hp1_linux_preview
```

---

## Status & Verification

![Seven of ten engine milestones verified. All 30 campaign maps reached from New Game. All 73 saves matched between NVIDIA and Intel.](Docs/progress.svg)

Three independent [New Game campaigns](Docs/HP1_PORT_STATUS.md#new-game-through-the-credits) passed all 73 saves, the office reload, the full credits scroll and the return to title. The player used the normal menu, gameplay inputs and occupied save slot. Each checkpoint links back to the previous one. The test starts fresh player processes to verify that the game can resume.

The NVIDIA and Intel runs using the same data matched **all 146 files byte for byte**. The third run used the 269-file US English disc installation. The 30 campaign maps are a subset of the 41 maps covered by a separate rendering sweep.

### Performance

These uncapped averages and 1% lows come from the [renderer build](Docs/HP1_PORT_STATUS.md#renderer-upload-qualification-and-live-performance-d8a9258c) before the desktop close and menu fixes. The Quadro T1000 Max-Q laptop GPU rendered to virtual displays. Actual rates depend on the hardware and scene.

| Resolution | Quidditch average / 1% low | Dungeon average / 1% low |
| --- | ---: | ---: |
| 1920 × 1080 | 200.57 / 114.75 FPS | 504.49 / 273.91 FPS |
| 2560 × 1440 | 183.92 / 109.78 FPS | 483.26 / 268.43 FPS |
| 3840 × 2160 | 155.35 / 97.19 FPS | 299.59 / 214.01 FPS |

With a 240 FPS cap at 1080p the dungeon reached 240.00 FPS and Quidditch averaged 200.66 FPS. The optimized renderer matched the previous version in all 30 frame and state comparisons on each GPU. That test compares two builds on the same GPU.

### Release checklist

**The [standalone candidate](Docs/HP1_PORT_STATUS.md#corrected-standalone-build) is ready for independent playtesting.** Two builds produced identical archives. Checks covered a fresh disc installation, all 41 maps, desktop close, menu scaling, audio and save upgrades. No v1.0.0 release has been published.

The three complete campaigns used earlier builds. On the candidate, the first seven saves matched the disc campaign byte for byte before the repeat run was stopped. A separate check loaded the earlier Mirror save, played the final fight and story, reproduced both office files exactly and verified the credits with and without reloading.

The graphic tracks the broader engine project. Seven of its ten milestones have passed. The last three remain open for that project and fall outside the standalone Linux release.

- [x] US retail data preparation and agreement between the Rust loader and independent reader on all 242 packages.
- [x] Title menu and all 41 maps.
- [x] Rendering and audio, including a live PulseAudio stream to a virtual output.
- [x] Widescreen projection, UI alignment, mouse input and spell targeting.
- [x] Gameplay timing, including the first campaign match at seven render rates and five aspect ratios.
- [x] Saving, restoring and switching slots.
- [x] Complete campaign from New Game through credits.
- [ ] **Native bindings.** Loading `IpDrv`, `IpServer`, `UBrowser` and `UWeb` still stops at `IpDrv.InternetLink.Validate`.
- [ ] **Original saves.** Test saves produced by the 2001 Windows game.
- [ ] **Shared engine release.** Produce and verify compiled HP1 scripts, test physical high-refresh output and finish HP2 regression checks with the required game data. The offline .NET exporter and its source files are absent.

Launching `Lev3_Quid2` directly starts below the pitch. The normal campaign entry works. See the [port report](Docs/HP1_PORT_STATUS.md) for hardware limits, failed checks and reproduction steps.

---

<details>
<summary>Detailed verification report, CTest suite, and campaign breakdown</summary>

Full technical history, failure investigations, hardware measurements, and reproduction commands are maintained in [Docs/HP1_PORT_STATUS.md](Docs/HP1_PORT_STATUS.md).

### Key CTest Targets

Configure the test build as described in the assembled tree's `Docs/OPERATIONS.md`. Run one test at a time. On a headless host, wrap the outer CTest command once with the host display helper. To check a desktop installation, run

```sh
ctest --test-dir out/hp1-release-check --no-tests=error --output-on-failure -R '^hp1_smoke$'
```

| Test Group | Coverage |
| --- | --- |
| `hp1_release_package`, `hp1_release_install`, `hp1_release_launch`, `hp1_window_close`, `hp1_data_admission` | Archive and checksum checks, 269-file disc installation, clean launch and desktop close |
| `hp1_smoke`, `hp1_extended_smoke`, `hp1_desktop_sweep`, `hp1_timeline_sweep`, `hp1_render_compare`, `hp1_surface_lighting` | Boot, 41-map presentation, frame and state comparison on the same GPU, surface lighting |
| `hp1_menu_input`, `hp1_audio`, `hp1_save_roundtrip`, `hp1_slot_switch` | Stock menus, audio mixer, save/reload, multi-slot switching |
| `hp1_save_import`, `hp1_save_import_external`, `hp1_save_upgrade_ending` | Isolated import, source preservation, load in a fresh process and upgrade from an earlier completed campaign |
| `hp1_script_inputs`, `hp1_internet_link`, `hp1_binding_reconciliation` | Script inventory, native call signatures and unresolved package loads |
| `hp1_widescreen_projection`, `hp1_ui_alignment`, `hp1_mouse_accuracy`, `hp1_options_scale`, `hp1_spell_projection`, `hp1_wide_lesson`, `hp1_wide_cutscene`, `hp1_wide_effects`, `hp1_match_aspect` | Hor+ framing, HUD/menu layout, mouse/spell aiming, cutscenes, and Quidditch across 4:3–32:9 |
| `hp1_high_refresh`, `hp1_frame_independence`, `hp1_gameplay_timing`, `hp1_jump_timing`, `hp1_save_timing`, `hp1_audio_timing`, `hp1_realtime_quidditch`, `hp1_realtime_gameplay` | Fixed 60 Hz determinism (30–240 Hz) and live 1080p/1440p/4K/21:9 frame pacing |
| `hp1_campaign_chain`, `hp1_campaign_resume`, `hp1_campaign_ending`, `hp1_chain_compare`, `hp1_chain_match_timing` | Linked New Game progression, save comparisons, first-match timing, final fight, credits and title return |

For fast checks, use the nearest verified checkpoint from the same player and installation. The data-only `hp1_chain_compare` verifies two existing histories and compares both files at every stage. For a new player, `hp1_save_upgrade_ending` can test compatibility with a previous completed campaign by replaying only the ending. Reserve a fresh `hp1_campaign_chain` for changes that need full-route coverage. The assembled tree's `Docs/OPERATIONS.md` lists the checkpoint settings.

### Campaign Coverage

- **Opening & First Lessons (`Lev_Tut1` – `Lev_Tut3b`):** Opening tutorial, card trade, Flipendo challenge & fall recovery, all 82 broom-school hoops, Alohomora, Wingardium Leviosa, lower hall Peeves & firecracker duels.
- **Grounds, Greenhouses & Forest (`Lev2_HogFront` – `Lev2_Quid1`):** Snail gates, hedge garden, Incendio lesson & greenhouse stars, fountain, broom chase, Forbidden Forest, Fire Seeds caves, first campaign Quidditch win.
- **Lumos, Potions & Troll (`Lev3_Intro` – `Lev3_Quid2`):** Spiral stairs, Lumos lesson & challenge, Peeves boss duel, Potions dungeon (Moly, Wiggentree Bark, Flobberworm Mucus, Dittany), rotating wall & gallery recovery, Troll chase & bathroom fight, second Quidditch win.
- **Stealth, Library & Final Chambers (`Lev4_Sneak` – `Snapes_Office`):** Invisibility Cloak patrols, moving bookcases, library & tower, Mirror of Erised stealth visit, Fluffy, Devil's Snare, Flying Keys, Wizard's Chess, final potion puzzle, Quirrell block chamber, Mirror boss fight, storybook ending, office save, and credits.

</details>

---

## License & Attribution

The shared Rust engine and HP1 porting code use the [MIT license](LICENSE). All original *Harry Potter* game assets, scripts, and trademarks belong to their respective owners.
