# HP1 port status

Linux x86_64, Rust 1.99.1 and 1.101.0, baseline `1f8aa95`. Experimental `data-hp1`.
The historical migration plan predates the Rust owners. No HP2 or prototype
data qualifies HP1. No golden was refreshed. The sections below record
successive runs, including the first failures and later fixes.

## Current result

The [linked campaign](#new-game-through-the-credits) now completes
all **30 campaign maps and 73 saves** from New Game through the Mirror,
storybook, office reload, credits and return to title. The NVIDIA and
Intel histories matched byte for byte on both files at every save.
An independent installation using only the 269 English disc files
completed the same route. The game used the original menu, spells,
combat, pickups and level transitions.

The [standalone Linux candidate](#corrected-standalone-build) is ready for
independent testing with US English retail data and Linux-created saves.
It runs the disc scripts with the reference interpreter. The candidate
matched the earlier campaign through seven saves and completed a separate
[upgrade from the Mirror](#save-import-and-upgrades). See [release readiness](#linux-release-readiness)
for the package checks and remaining shared engine work.
The [menu and subtitle update](#menus-and-subtitles) has a separate
[preview check](#linux-menu-and-audio-checks). The linked campaign results
below belong to the earlier builds. No release has been published.
The earlier sections preserve the development history, including failed
checks and the first results from individual checkpoints.

The reference build boots the US data profile with the shared interpreter.
The latest X11 timeline sweep presented 240 frames per map across all
41 maps (9840 frames) with a 60 Hz simulation and two presents per step.
The [Alohomora replay](#first-lock-and-timing-results) matched 16
checkpoints over 114 simulated seconds at 30, 60 and 240 Hz. Player
visibility after stair movement is covered at three aspect ratios.
[Walking and aiming](#walking-and-aiming-after-key-release) matched on two
maps across 30, 60 and 240 Hz.
The [standalone save](#standalone-save-book) restored in a fresh process
and entered the next lesson. The [pickup](#pickup-collision-cost) matched
at 14 checkpoints at 30, 60 and 240 Hz. The [Wingardium lesson](#wingardium-lesson-and-puzzle)
and first levitation puzzle matched at 23 checkpoints at those rates.
The [second book](#second-challenge-checkpoint) preserved the open gate
and star collection in a third process. The [third book](#third-challenge-book-and-moving-platform)
led to the courtyard platform and the next star. [Saving mid-motion](#door-motion-across-a-manual-save)
preserved the opening and closing of both door panels.
See [final timing results](#presentation-pose-isolation-and-final-clock-checks)
and [test index](#named-hp1-tests).
The [combat timing checks](#hp1-presentation-clock-and-random-draws) on
the earlier combat reference build matched actor, animation, audio and camera
records at 14 checkpoints across 30, 60 and 240 Hz. All seven rates
matched RNG counts over two seconds. The spell hit a live target.
The [Quidditch test](#quidditch-verification) matched pursuit progress on
all 1440 simulation steps at seven presentation rates. It covers scoreless
play through a collision. A [longer replay](#quidditch-catch-and-width-divergence)
reaches a 240–70 win. After [isolating widescreen effects](#widescreen-effects-and-the-second-catch),
all five aspect ratios matched all 3060 pursuit and score samples.
The 4:3 replay also won at all seven rates.
The [first campaign win](#campaign-match-at-seven-rates) matched the
saved slot at seven rates and five widths.
[Live movement](#live-clock-results) tracked wall time within 16.32 ms
across eleven configurations on a virtual 240 Hz Xwayland display.
This includes 1080p, 1440p and 4K. Some caps were missed.
The opening replay entered Lev_Tut1 through the stock menu, saved the
world and resumed it in a fresh process. The [climb replay](#opening-save-and-first-three-climbs)
continued through the first patrol. The [first transition](#first-campaign-transition)
reached Lev_Tut1b and saved to the selected slot. The [Flipendo replay](#flipendo-challenge-and-broom-school)
continued through three save books, a fall and a successful platform route.
The [full exit replay](#full-flipendo-replay-to-broom-school) reached
Lev_Tut2 through the original menu slot. Later checks cover
[all 82 hoops](#all-82-hoops-from-a-new-game) and
[two more lessons](#two-lessons-on-the-same-campaign-slot) in one campaign.
The [twelve-process replay](#three-books-from-new-game) reached
Lev_Tut3b with 95 points. The [fourteen-process replay](#from-new-game-to-the-grounds)
won both encounters in the lower hall and reached Lev2_HogFront on the
same slot. The [next replay](#fifteen-processes-through-the-garden-gates)
passed all three snail gates and saved beyond them. The [timed flight](#flight-at-seven-presentation-rates) reached
Lev_Tut3 with identical saves at all seven tested rates. A [sixteen-process run](#from-new-game-to-the-greenhouse)
entered Lev2_Inc_A. After the [120 Hz failure](#flight-image-regression-at-120-hz), the
[aligned captures](#seven-rates-with-aligned-captures) passed at all seven rates.
The [seventeenth process](#incendio-from-new-game) completed all four
rounds and reached the first book with 145 points. The [nineteen-process replay](#all-three-books-from-new-game) reached the third book with one star.
The [21-process run](#the-greenhouse-exit-from-new-game) reached Lev2_Inc_B
with three stars. Separate menu runs reached [two more books](#five-stars-in-the-second-greenhouse),
cleared [the fountain](#the-fountain-and-return-to-the-grounds) with 155 points,
won [the broom chase](#the-broom-chase) and traveled to Lev2_HogFront_3.
The [30-process run](#forest-exit-from-new-game) carried that slot through the forest.
The [37-process run](#first-campaign-win-from-new-game) cleared the
caves and won the first campaign match. The [39-process run](#lumos-from-new-game)
completed all four Lumos rounds and entered Lev3_Lumos with 205 points.
The [43-process run](#three-lumos-books-from-new-game) restored the
second book after a loss and saved five stars at the third.
The [46-process run](#lumos-exit-from-new-game) cleared the challenge
and reached Lev3_Dungeon with 225 points. The [48-process replay](#potions-from-new-game)
saved 220 points and the first ingredient at the second dungeon book. [Two more](#moving-stones-and-dungeon-recovery)
saved one star and restored the floor and second star after defeat.
Another [title load](#second-ingredient-and-dungeon-transfer) cleared the
gnomes and saved both ingredients in Lev3_DungeonB. Two more crossed
the [rotating platforms](#first-book-on-the-rotating-wall-platforms)
and saved a third star at the [upper book](#upper-wall-and-third-star).
The [next three title loads](#third-ingredient-and-gallery) took a
third ingredient, restored it after a fall and reached the fourth book.
[Two further loads](#dittany-and-the-troll-entrance) finished Potions
and reached the troll chase with all four ingredients and 217 points.
The [chase replay](#chase-save-book) cleared all nine jumps and saved
61 beans at the book before the bathroom.
[Two more title loads](#bathroom-and-second-campaign-match) defeated
the troll, won the second match and returned walking control in
Lev4_Sneak. A [direct match launch](#second-match-direct-launch)
still leaves the broom below the pitch. The [checkpoint test](#first-cloak-patrol)
now verifies capture, automatic recovery and the first stealth book.
These are offline checks.
The [greenhouse lighting test](#greenhouse-doors-and-floors) now
sees textured floors and doors at both 4:3 and 21:9.
The [desktop sweep](#shared-and-hp1-checks-after-the-lighting-change)
also presented 120 frames per map on the current reference build. Offline mixer tests verified title music,
ambient effects and dialogue. The editor builders now run. Full layout fails at IpDrv.InternetLink.Validate.
The HP2 binaries built, with four unresolved data-independent checks across
environments and no HP2 retail or prototype qualification. See the
[final preset evidence](#final-linux-preset-evidence) and
[changed files](#changed-files). This remains an experimental interpreter port.

## Menus and subtitles

The player keeps the original game scripts in charge of startup order,
clicks, travel, dialogue timing and saves. The title, Options, report and
card pages use the full viewport. Scalable text covers headings, controls,
dialogue and the common ink fonts. Text measurements passed back to the game
stay in its original units. Unsupported glyphs retain the game's own drawing
path. Art containing lettering and special symbol fonts remain intact.

Choose **Options → FPS cap** to step through 30, 60, 120, 144 and Uncapped.
**Show FPS** toggles the built-in counter. A positive integer from 10 through
1000 in `HP1_FPS_CAP` locks interactive playback to that limit for one session
and shows a padlock. This leaves the saved cap and replay clocks alone.

The player includes Liberation Sans. For the heading and dialogue faces
used during the playtest, run `python3 Build/install_hp1_fonts.py` from the
source checkout. This optional operation downloads [Cinzel](https://github.com/google/fonts/tree/main/ofl/cinzel)
and [Source Sans 3](https://github.com/google/fonts/tree/main/ofl/sourcesans3)
with their SIL Open Font License notices. It checks the pinned files before
installation and refuses to overwrite custom files. It runs independently
of the offline build and launcher.

Optional files live in `~/.local/share/harry-potter-1/User/MenuArt/`, or
`$XDG_DATA_HOME/harry-potter-1/User/MenuArt/` for an absolute data home.
Restart the player after making changes. Use artwork you have permission to use
and keep game assets private.

| File | Use |
| --- | --- |
| `Cinzel.ttf`, `SourceSans3.ttf` | Headings and body text, respectively |
| `ea.png`, `wb.png` | Publisher and legal notices, each shown in full |
| `title.bmp` | Title background with the logo in the middle three quarters |
| `options.bmp` | Blank Options background, with controls drawn by the game |

Use opaque 8-bit RGB or RGBA images at 16:9, 640×360 through 4096×2304,
up to 32 MiB per file. Each missing or invalid image falls back independently.
No art goes in the game packages. Set `HP1_BITMAP_TEXT=1` for legacy lettering
or `HP1_STOCK_MENUS=1` to disable the new menu presentation and controls.
Combine both for the original presentation.

## Linux menu and audio checks

The December 29 playtest used the 269-file US English installation with
manifest SHA-256 `d9580d052e05803c321a3aeb8892f9b016fbbc583c0bda4eff5cb6335999a60b`.
The development player is `53611e273920ed6104b77b16817f13416f41afc8c957291d64a36ad273cebdb1`.
The local stripped preview player is `7441ba150391a7f03909b3c13f28b9e06c1d10d26257e0d0c34b2b2c438ebe96`.
Its 16-file archive `c011a220629051712dc3890a0302af8243a9702b8f786a0ac2e9820e6c0adcca`
repacked byte for byte. The highest required glibc symbol was 2.35.
The extracted launcher installed and rechecked the disc, then rendered 180
offscreen startup frames on Intel. A separate 440-frame run using Ubuntu
22.04 libraries on NVIDIA changed the cap in both directions and saved the
counter preference. The public package contains no custom art or game data.

The first Lumos caption ran below the short-caption band. After the line
fit changed, the widest viewport differed by one color level at 40 pixels.
The current renderer rasterizes a caption at physical resolution and reuses
its coverage mask. The original five-width check now passes with byte-identical
caption pixels from 4:3 through 32:9. The five-width title comparison also
matched exactly. Separate private checks used 1920×1080 opening cards and
2688×1512 menu backgrounds, including narrow and ultrawide viewports. The
copied slot replay preserved both files while entering the report and folio.

The new Linux fallback prefers stereo on an unmapped ALSA plug that accepts
both stereo and surround. This fixed missing speech on the test laptop.
Explicit channel maps remain authoritative. With the visible external
overlay the 60 Hz panel switched buffers about 30 times per second. It
switched 300 times in five seconds with the overlay removed. This is one
hybrid GPU system. It does not qualify other compositors or high-refresh
scanout. The owner confirmed audible speech and smoother gameplay.

Run each retail check individually from the assembled engine using an
isolated display and the configured retail test tree. All 11 selected checks
passed on NVIDIA. These were `hp1_fps_menu`, `hp1_menu_input`,
`hp1_ui_alignment`, `hp1_mouse_accuracy`, `hp1_options_scale`, `hp1_slot_palette`,
`hp1_wide_cutscene`, `hp1_wide_lesson`, `hp1_audio`, `hp1_tutorial` and
`hp1_death_before_book`. The last check walks into a pit before the first
temporary save and verifies a clean restart. Existing or incomplete saves
retain their load checks. The separate HP2 prototype canvas test remains
unavailable without its required data.

The label checks passed at 1280×960, 1920×960, 1920×1080, 2560×1440 and
3840×2160. Both GPUs ran the extracted preview with the optional fonts and
disc art. Each opened Options, returned to the title, cancelled Exit and
closed cleanly. Intel needed Gamescope because bare Xvfb lacked DRI3.
On NVIDIA, the first pointer script assumed a 1920×1080 surface and missed
Options. Using the actual 1280×1024 window coordinates passed. One earlier
nested Gamescope session returned 139 after the game had exited normally.
The plain NVIDIA run and Intel Gamescope session both returned zero.

## Current launch path

For normal play use the [player guide](../README.md). For an isolated
development launch, build the separate US reference player from the checkout
root. These examples disable sound. A map name before the switches starts
that map directly.

```sh
CARGO_TARGET_DIR="$PWD/out/hp1-reference" cargo build --release --locked --offline -p hp2-game --no-default-features --features hp1-reference -j 6
bin="$PWD/out/hp1-reference/release/hp2_game_rust"
root="$PWD/HarryPotter1/Unreal"
~/.local/bin/game-headless -- "$bin" -datadir="$root" -window -nosound
~/.local/bin/game-headless -- "$bin" Lev_Tut1 -datadir="$root" -window -nosound
```

The separate output directory keeps the HP2 compiled player intact.
A populated US data root and initialized offline Cargo cache are required.
For verification set `HP1_REFERENCE_PLAYER` on the normal CMake preset.
The out/hp1-contracts and out/hp1-runtime harnesses mentioned below are
local diagnostics. They are unnecessary on a fresh configured preset.
Omit `-nosound` to enable audio. The offline mixer passed title music
and level sound tests. The opt-in Linux test also verified a live
PulseAudio stream. The headless helper above belongs to the test host.
The opening autosave and a Lev_Tut2 round trip passed offline.
The complete linked campaign now passes. Original Windows saves and
compiled HP1 scripts are still open. No promotion is requested.

## Baseline and Phase 0

`git status -sb` was clean. `cmake --preset linux-x64` failed at
HP2Dependencies.cmake:32 fetching pinned zlib (GitHub DNS). The build
target hp2_verification_binaries and full preset tests remain unqualified.
No out/retail-data was present. Direct Cargo with the package_summary_archive
filter compiled unrelated integrations and failed on fixture-only constructors.
Enabling script-reference globally conflicts with retail_script_no_vm and
also exposed a missing ui_sports_style.rs include in script_post_call_hook.
The independent library check passed 18 tests.

```sh
export CARGO_TARGET_DIR="$PWD/out/linux-x64/Testing/HP2/plan-baseline/Cargo"
cargo test --locked --offline -p hp2-core --lib package_summary_archive::tests
python3 Build/prepare_hp1_data.py --root HarryPotter1/Unreal
python3 Build/prepare_hp1_data.py --root HarryPotter1/Unreal --check
python3 Build/package79_reference.py --data-root HarryPotter1/Unreal --output out/linux-x64/goldens/hp1-package-audit.json
python3 Build/package79_reference.py --data-root HarryPotter1/Unreal --output out/linux-x64/goldens/hp1-package-audit.json --check
```

Copied top-level regular files from the six canonical US retail directories
under ../mounted_disc, excluding HP.exe and the scanner's locale and loose
audio exclusions. Used System/0/Default.ini as System/Default.ini. The local
manifest verified 297 files (403650166 bytes) and regenerated byte-identically.
The independent audit verified 242 packages (v61 through v76, licensee 0).

Build/CMake/HP2Targets.cmake, Build/hp2_state.py and Docs/OPERATIONS.md
introduce the independent test root, presence flag and profile labels.
An ignored local CMake harness loads the actual test wrapper and HP1
registrations from HP2Targets.cmake without configuring shipping products.
It uses a copy of the independently generated audit in its goldens directory.
Both named tests passed here. Full-preset registration remains unverified.

```sh
cmake -S out/hp1-contracts-src -B out/hp1-contracts
ctest --test-dir out/hp1-contracts --no-tests=error --output-on-failure -R '^hp1_package_manifest$'
ctest --test-dir out/hp1-contracts --no-tests=error --output-on-failure -R '^hp1_loader_manifest$'
```

Test logs live under out/hp1-contracts/Testing/Temporary and individual
artifacts under out/hp1-contracts/Testing/HP2/<test>/Artifacts.

## Phase 1 — archive evidence

Build/CMake/HP2Targets.cmake, crates/hp2-core/tests/hp1_package_audit.rs
and Tests/Hp1PackageAudit.py compare the existing Rust OwnedPackage reader
against the schema-v2 oracle. The first run reached the comparison before
the Python checker existed and failed. After adding the checker the test
passed. All 242 packages matched on versions, licensee, flags, table counts,
export identities, classes, payload bounds and 371 native declarations.
The Rust reader already branches at 64 for names and 68 for heritage.
No runtime wire changes were necessary for this coverage. This does not
prove property deserialization, native layout compatibility or execution.

```sh
cmake -S out/hp1-contracts-src -B out/hp1-contracts
ctest --test-dir out/hp1-contracts --no-tests=error -R '^hp1_rust_package_audit$'
```

The report is hp1_rust_package_audit/Artifacts/packages.tsv under the
test tree above. Package paths disambiguate System/Editor.u and
Textures/Editor.utx, which both contain Editor classes.

### Regression contracts

The offline harness also evaluated the unmodified test wrapper and selected
HP2 registrations from Build/CMake/HP2Targets.cmake. The first five passed.
package_summary_archive and linker_record_archive initially failed while Cargo
compiled unrelated integrations (missing ui_sports_style.rs and the production
no-VM test's incompatible reference feature). Both named filters refer only
to library modules. Explicit --lib kept their filters intact, and 18 and 7
tests respectively passed. Their initial-failure.log files remain under
the corresponding Artifacts directories. The unrelated integration build
failures are still open.

```sh
for t in package_file_contracts property_tag_contracts property_archive_contracts package_flow_contracts core_package_file_owner_contracts package_summary_archive linker_record_archive; do
  ctest --test-dir out/hp1-contracts --no-tests=error -R "^$t$"
done
python3 Build/hp2_state.py --build-dir out/hp1-contracts
python3 Build/hp2_state.py --build-dir out/hp1-contracts --check
cmake -S out/hp1-contracts-src -B out/hp1-no-data -DHP1_TEST_DATA_ROOT="$PWD/out/missing-hp1"
python3 Build/hp2_state.py --build-dir out/hp1-no-data
ctest --test-dir out/hp1-no-data -N -R '^hp1_'
```

State reported true and false respectively. No HP1 tests were registered for the
absent override. The incomplete linux-x64 preset lacks a CMake CXX compiler ID
so hp2_state.py cannot issue a fingerprint for it.

## Phase 2 — authenticated metadata

The hp1-metadata feature verifies the ordered US script identity from all 29
packages before owner creation and rechecks the executable bytes at load.
This uses a separate authority with original-node validation. No synthetic
fixtures or HP2 catalog are used. The profile fingerprint identifies this
local input set and does not establish authenticity of other editions.

```sh
ctest --test-dir out/hp1-contracts --no-tests=error -R '^hp1_native_inventory$'
ctest --test-dir out/hp1-contracts --no-tests=error -R '^hp1_class_bind$'
```

The inventory passed. Its inventory.tsv lists 1259 class exports including
85 RF_Native rows (35 unresolved by direct registration lookup), and 371
native declarations (69 without an exact name and ordinal pair). This is
a preflight census. Numeric dispatch, inheritance and named aliases can
resolve some of these differences. It is not an accepted gap waiver.

The first base class load failed at HPSounds.menu_sfx.timer_1 while resolving
HarryPotter.BossRailMove. The HP1 Sound reader now loads its data array before
the 28-byte v76 trailer, absent at v69. Next came a 1/2096512 byte mismatch
on Engine.JS_HP_Title_Screen_v2 while resolving HarryPotter.Harry. HP1 Music
now checks its lazy data offset, length and 16-byte trailer. The package
contract checks all 3487 sound exports and 94 music exports. Playback is
unverified.

The rooted metadata visitor then passed for 354 classes (Core 7, Engine 110,
HarryPotter 132, HPBase 105) including 314 native function declarations.
HP1 now resolves the name-only OrthoRotation and ResetConfig to existing Core
handlers and rejects absent bindings. The stricter test passed. Class layouts
and default information are local in hp1_class_bind/Artifacts/layout-*.json.
No handler execution or gameplay equivalence follows from this test.

Owners changed in crates/hp2-core (Cargo.toml, src/core_access.rs,
src/core_loader.rs, src/core_vm.rs, src/script_profile.rs, src/script_profile/hp1.rs)
and crates/hp2-engine (Cargo.toml, src/core_owner.rs, src/script_layout.rs,
src/sound_owner.rs, tests/hp1_native_inventory.rs), alongside the Phase 1
test and CMake registrations.

### Layout and signature follow-up

`hp1_class_bind` now runs Tests/Hp1ClassLayout.py against the live dump.
The test-only shared layout oracle is Build/ScriptInputs/retail-v1/layouts.json.gz.
The player never loads this file. The first debug smoke crashed in
post_load_actor because Actor.Brush occupied byte 480 instead of 524.
The adapter in crates/hp2-core/src/property_link{.rs,/hp1.rs} aligns 620
shared fields across six classes and puts seven extra fields outside
the corresponding native records. The layout check passed. The local
layout-*.signatures.json records seven shorter native call shapes.
The adapters use disabled HP2-only booleans, zero fade and the standard
unlimited DrawText count. Parameter counts include return slots.
The check covers field kinds and counts, without claiming semantic parity.

## Phase 3 — opt-in US reference build

The reference product uses the existing hp2_game_rust binary target and
a separate Cargo target directory. Default builds retain the compiled
catalog. Use the following from the checkout root.

```sh
CARGO_TARGET_DIR="$PWD/out/hp1-reference" cargo build --release --locked --offline -p hp2-game --no-default-features --features hp1-reference -j 6
cmake -S out/hp1-contracts-src -B out/hp1-runtime -DHP1_REFERENCE_PLAYER="$PWD/out/hp1-reference/release/hp2_game_rust"
for t in hp1_data_admission hp1_smoke hp1_capture hp1_map_sweep; do
  ctest --test-dir out/hp1-runtime --no-tests=error -R "^$t$"
done
```

The two offline CMake trees are local verification aids. With available
pinned dependencies, use the normal preset and set the same cache variable.
The binary requires `-datadir=<absolute HP1 root>`. The smoke harness places
the requested map before flags and checks the Browse destination. Audio is
disabled for these tests. Output is under out/hp1-runtime/Testing/HP2/
followed by the test name and Artifacts/wgpu-smoke-<map>/wgpu-smoke.log,
wgpu-smoke-report.json and optional capture/frame_*.png.

The initial debug build used the same features without --release and with
CARGO_PROFILE_DEV_DEBUG=0. Its deep VM stack required `ulimit -Ss 65536`.
The initial failures under out/hp1-contracts/Testing/HP2/hp1_smoke/Artifacts
include first-failure, after-layout, invalid-script-index and invalid-name.
HP1 loading normalizes expression positions 0x38 through 0x47 in the owned
script for the VM and GC. Shifting the whole archive dispatch range had
misinterpreted ObjectToString as NameToString. The independent
expression_archive_contracts gate passed with the original wire rules.
Release runs used the normal stack. The subsequent PlaySound and
CreateAnimChannel failures exposed two of the seven signature differences.

The mapped-window smoke fails at SDL_CreateWindow. This session cannot
connect to the desktop or bind the session bus for a virtual compositor.
The offscreen route selects llvmpipe. An initial script snapshot failed
because the frame was still open. HP1 now submits pending work before
readback while leaving the render pass sequence available to further UI.
The first 120-frame capture then failed at StructCmpEq on a UStruct operand.
After comparing linked fields instead of casting the UStruct to UProperty,
startup exited cleanly with 120 offscreen frames, zero presented frames,
UWindowRootWindow creation and a transition to FEMainPage. The final PNG
was predominantly black with three colors. Four StoryBookTest texture
lookups failed and script Accessed None warnings occurred. Title visuals,
interaction and presentation remain unverified. Entry loaded during
startup, but direct Entry login failed for lack of a starting spot.
Its 15 exports contain cameras and no PlayerStart. No spawn was fabricated.

### Longer capture and map sweep

```sh
ctest --test-dir out/hp1-runtime --no-tests=error -R '^hp1_title$'
ctest --test-dir out/hp1-runtime --no-tests=error -R '^hp1_map_sweep$'
ctest --test-dir out/hp1-runtime --no-tests=error -R '^hp1_capture$'
```

**hp1_title passed.** The 360-tick run checks the stock window root, main
page transition and a late PNG. Visual inspection of the longer probe
showed the US title art and four bitmap menu choices. Its PNG was
byte-identical to hp1_title/Artifacts/wgpu-smoke-startup/capture/frame_000359.png.
This resolves the early black-frame question. The 1024×768 capture is
machine-local. No window was presented and no selection was exercised.

**hp1_map_sweep failed.** The first pass at three ticks per map captured
34/41. Entry failed login. Lev_Tut3b, Lev3_Dungeon, Lev5_Final, Lev2_Inc_B,
Lev3_Quid2 and Lev2_HogFront aborted in string assignment. The first reports
remain under hp1_map_sweep/Artifacts/first. Symbolization and a temporary
copy trace on Lev3_Dungeon identified FEStoryBookPage.AddCreditsLine.S
writing into a newly grown dynamic string array. The HP1 interpreter now
zero-initializes newly exposed slots. The next sweep captured **40/41**.
All maps other than Entry exited cleanly with their requested Browse
destination and an offscreen PNG. No unsupported native markers matched.
The aggregate gate remains red. No assertion was relaxed for Entry.

**hp1_capture failed.** The 120-tick tier collected independent results
for all three maps. Startup and Lev_Tut1 produced frame_000119.png and
120 offscreen frames each. Lev_Tut1 reported 776 triangle calls and
15125 complex surface calls. Direct Entry login failed as above.
The sweep and capture player SHA-256 was
`c88f96d1526a4fba2d3a066a8da7adde47ea6779050db82269eac3f006b1e05d`.
The later save guards and offline layout entry were built into
`b0f9d26b6d34f746c791a1b41f1219283ad187b665885170e88e3f5b3f194244`.
Admission and the longer title test passed on that binary.

## Phase 4 — admission and system evidence

```sh
ctest --test-dir out/hp1-contracts --no-tests=error -R '^hp1_system_inventory$'
ctest --test-dir out/hp1-runtime --no-tests=error -R '^hp1_data_admission$'
```

Both passed. The dependencies and five input bindings in
Tests/Hp1Systems.py are metadata evidence. See the behavior matrix and
hp1_system_inventory/Artifacts/systems.json. No spell, broom, Quidditch,
dialog, input event or puzzle outcome has been verified. The explicit
legacy-root player checks US content identity before installation. Missing,
ambiguous and mixed roots fail with guidance. The desktop HP2 importer
still requires its verified retail installation.

A standalone check with no map or INI override loaded Entry then Startup,
wrote HP.ini and User.ini under the HP1 user directory, retained the broom
aliases and exited 0. A second run adding `-LOAD=1` failed explicitly on
unsupported HP1 saves. Both used isolated working directories with HOME,
XDG_DATA_HOME, TMPDIR and HP2_CRASH_LOG_DIR inside the respective
hp1_data_admission/Artifacts/{defaults,unsupported-load} directory.

```sh
HP2_BACKGROUND=1 "$bin" -datadir="$root" -window -nosound -testticks=3 -log
HP2_BACKGROUND=1 "$bin" -datadir="$root" -window -nosound -LOAD=1 -testticks=3 -log
```

Here bin is the absolute release binary above and root is the absolute
HarryPotter1/Unreal path. The disc save directory contains 30 BMPs and
no serialized slot. Save and load commands and startup slot repair fail
explicitly in the reference profile. No HP2 repair tool was used.

The Rust audit passed the additional header classification. 174 sounds
start with RIFF. The other 3313 sounds and all 94 embedded music exports
start with MPEG Layer II headers. In a local diagnostic, one representative
per distinct four-byte header and export kind was piped to
`ffmpeg -nostdin -v error -i pipe:0 -f null -`. The RIFF sample decoded.
MPEG samples produced invalid packet diagnostics even with exit code zero.
The shared EA-XA and Vorbis paths do not establish support for these streams.
The current Music serializer validates and advances through payload bounds.
Audio playback and an exhaustive texture-format check remain open.

## Phase 5 — offline inputs and remaining gates

```sh
a=out/hp1-contracts/Testing/HP2/hp1_class_bind/Artifacts
python3 -B Build/script_port.py census --data-root HarryPotter1/Unreal --layouts "$a/layout-5.json" --output "$a/hp1-census.json"
ctest --test-dir out/hp1-contracts --no-tests=error -R '^hp1_full_layout$'
find .. -iname RetailExport.dll -o -iname RetailExport.csproj
dotnet --list-runtimes
```

The base layout alone fails the census at DProps.DProps. The full layout
test fails at Editor.BrushBuilder.Poly4i with no Rust binding. The failure
is in hp1_full_layout/Artifacts/all-0.log. No editor native was stubbed.
The .NET runtime is installed, but the generalized RetailExport.dll and
producer project required by Build/script_port.py recover are absent from
the workspace. There is no accepted HP1 snapshot or registry reconciliation.
No HP1 inputs were fed to the HP2 generator. The browser, HP2 spell audit,
smoke_maps.py HP2 catalog and shipped AOT policy remain unchanged.
The independent HP1 sweep uses the authenticated root and stock scripts.
The gate remains experimental and disabled by default.

## Regression and configuration record

```sh
cmake --preset linux-x64
cmake --build out/linux-x64 --target hp2_verification_binaries
ctest --test-dir out/linux-x64 --no-tests=error -R '^hp1_package_manifest$'
for t in expression_archive_contracts property_value_contracts vm_variable_contracts array_storage_contracts actor_audio_contracts actor_audio_vm_native_owner_contracts core_config_safety; do
  ctest --test-dir out/hp1-contracts --no-tests=error -R "^$t$"
done
CARGO_TARGET_DIR="$PWD/out/hp1-contracts/Testing/HP2/hp1_native_inventory/Cargo" cargo check --locked --offline -p hp2-game
cargo tree --offline --locked -p hp2-game --no-default-features --features hp1-reference --prefix none
python3 Build/hp2_state.py --build-dir out/hp1-runtime
python3 Build/hp2_state.py --build-dir out/hp1-runtime --check
python3 Build/prepare_hp1_data.py --root HarryPotter1/Unreal --check
git diff --check
```

The second preset configure again failed resolving github.com for pinned
zlib. No Makefile was generated. The exact CTest selection returned no
tests. See out/linux-x64/Testing/HP2/plan-baseline/Artifacts/after-*.log.
The local harness passed the seven additional data-none contracts above
and the seven earlier archive contracts. Default hp2-game passed Cargo
check with warnings. The reference dependency tree excludes hp2-script-aot.
HP1 state and all 297 files rechecked successfully.

There is no HP2 retail overlay or prototype System/Default.ini here.
No data-retail or data-prototype behavioral result is claimed. Configuration
gaps include spell_interaction_manifest, spell_runtime_contracts,
localization_contract, canvas_compatibility_contracts, renderer smokes
and retail_script_no_vm with its data requirement. No package79-reference.json
file or standalone HP2 package reference test was available to compare.
No HP2 golden was generated or refreshed. The full HP2 suite is unverified.

## Final Linux localization check

HPConsole requested pickup2.int while the disc supplies Pickup2.int.
The original run logged 255 key lookup misses. Core now uses the
existing unambiguous case-insensitive localization lookup on HP1.
The final reference binary SHA-256 is
`288500d0b7e075d3d9093385cdb5fd44d083986d280653435ff087be46a17a94`.

```sh
ctest --test-dir out/hp1-runtime --no-tests=error -R '^hp1_title$'
ctest --test-dir out/hp1-contracts --no-tests=error -R '^hp1_capture$'
```

The strengthened title gate passed. All 229 defined labels resolved.
The 26 remaining probes have no matching key in the supplied table.
The frame 359 PNG was identical before and after localization. The
120-tick capture still passed on startup and Lev_Tut1 and failed on
Entry. The 41-map result above predates this localization correction.
The default HP2 Cargo check and core_config_safety passed after it.
Historical native text prose in OPERATIONS.md disagrees with
feature-gates.json. HP2 native text settings were left as found.

## Linux preset and desktop follow-up

This section supersedes the initial network, Entry and desktop results.
CMake fetched the existing dependency pins with network access. The C-only
preset exposed a missing CXX compiler metadata assumption in Build/hp2_state.py.
It now reads the generated C compiler metadata when CXX is absent. Both the
native state check and the CXX harness check passed.

```sh
cmake --preset linux-x64 -DHP1_REFERENCE_PLAYER="$PWD/out/hp1-reference/release/hp2_game_rust"
log=out/linux-x64/Testing/HP2/plan-baseline/Artifacts/verification-build.log; CARGO_BUILD_JOBS=6 cmake --build out/linux-x64 --target hp2_verification_binaries --parallel 4 >"$log" 2>&1
python3 Build/hp2_state.py --build-dir out/linux-x64
python3 Build/hp2_state.py --build-dir out/linux-x64 --check
python3 Build/hp2_state.py --build-dir out/hp1-runtime --check
for t in hp1_package_manifest hp1_loader_manifest hp1_rust_package_audit hp1_native_inventory hp1_class_bind hp1_system_inventory; do ctest --test-dir out/linux-x64 --no-tests=error -R "^$t$" | grep -E 'Passed|Failed|Error'; done
for t in hp1_data_admission hp1_capture hp1_title hp1_map_sweep; do ctest --test-dir out/linux-x64 --no-tests=error -R "^$t$" |grep -E 'Passed|Failed|Error'; done
env -u WAYLAND_DISPLAY HP2_COLD_RENDER_TRACE=1 ctest --test-dir out/linux-x64 --no-tests=error --output-on-failure -R '^hp1_smoke$'
```

All eleven named HP1 tests above passed under out/linux-x64. The three-tick
offscreen sweep passed 41/41 maps (133.21 s). The X11 smoke passed in 41.59 s
on Radeon RX 5600M RADV NAVI10, with 120 frames presented per map and zero
occluded, outdated or failed frames. See Testing/HP2/<test>/Artifacts/
wgpu-smoke-<map>/wgpu-smoke-report.json and wgpu-smoke.log. Reference player
SHA-256 before audio changes was
`3e133b337118c9b71f3065a03a6acc1919e74f90ea386e8e5d71adfe4c3eccc9`.

The first desktop run under Wayland timed out at 180 s without a frame tally.
On X11, Entry first lacked a PlayerStart, then failed BSP and sky-zone
checks. See out/hp1-runtime/Testing/HP2/hp1_smoke/Artifacts/wayland-timeout,
x11-empty-world and x11-empty-zones. In hp2-engine/src, game_init_owner.rs
and level_player_owner.rs attach Engine.Camera only to the actual HP1 entry
level. Build/run_wgpu_smoke.py verifies the marker on Entry alone.
render_scene_draw_owner.rs handles empty HP1 world geometry and the exterior
zone while retaining UI traversal. Entry has no scripted player login.
Wayland remains unverified.

```sh
ctest --test-dir out/hp1-runtime --no-tests=error -R '^hp1_menu_input$'
```

Tests/Hp1Menu.py and Build/CMake/HP2Targets.cmake exercise a stock menu click
after 320 ticks with the shared replay reader. This passed in 42.31 s.
Main changed to Options, the two captured frames differed and the Options
page reported HP1 mouse brake and boost bindings. Flight remains untested.

## HP1 audio and replay

A direct 16-tick sound launch failed with MaxChannels zero. Supplying
an ALAudio override initialized the mixer. The first clean replay still
failed because the native class defaults predated the Galaxy settings
migration. See out/hp1-runtime/Testing/HP2/hp1_audio/Artifacts/first,
galaxy and menu-xa_auw2r. In crates/hp2-game/src/boot_services.rs the HP1
path now fills missing ALAudio keys from Galaxy, converts byte volumes
and reloads the live default object. crates/hp2-audio/src/verification.rs
counts finite nonzero frames only when requested in offline verification.
Tests/Hp1Menu.py checks the sound request, mixer and page transition.

```sh
CARGO_TARGET_DIR="$PWD/out/hp1-reference" cargo build --release --locked --offline -p hp2-game --no-default-features --features hp1-reference -j 6
cmake -S out/hp1-contracts-src -B out/hp1-runtime -DHP1_REFERENCE_PLAYER="$PWD/out/hp1-reference/release/hp2_game_rust"
ctest --test-dir out/hp1-runtime --no-tests=error --output-on-failure -R '^hp1_audio$'
```

Passed in 42.03 s. The menu click replay produced 738 nonzero stereo frames
at 44100 Hz. SHA-256 of this reference player is
`1babe10c26b4e8cfd476d9a59c372a68e0f9adff1a3021515a1d0f333d5d440c`.
This covers the stock RIFF menu path. Hardware audio output, MPEG sound
and music remain unqualified.

## Map class coverage and extended presentation

The map gate in crates/hp2-engine/tests/hp1_native_inventory.rs follows
transitive class imports from all maps. It visits every class in a reached
package through src/script_layout.rs. First failure was duplicate Editor
identities in Editor.u and Editor.utx. The index now retains both sources
and fails on ambiguous imports. The map imports of Editor.Bad refer to a
texture. Next failure in maps-0.log was HProps.RememberAll. The diagnostic
in maps-1.log showed the loaded FName spelling Rememberall. HP1 recognizes
ASCII case variants while retaining exact origin, digest and index checks.
This leaves hp1_full_layout and the editor binding failure independent.

```sh
cmake -S out/hp1-contracts-src -B out/hp1-contracts -DHP1_REFERENCE_PLAYER="$PWD/out/hp1-reference/release/hp2_game_rust"
ctest --test-dir out/hp1-contracts --no-tests=error -R '^hp1_map_class_bind$'
cmake -S out/hp1-contracts-src -B out/hp1-runtime -DHP1_REFERENCE_PLAYER="$PWD/out/hp1-reference/release/hp2_game_rust"
env -u WAYLAND_DISPLAY HP2_COLD_RENDER_TRACE=1 ctest --test-dir out/hp1-runtime --no-tests=error --output-on-failure -R '^hp1_extended_smoke$'
```

The layout passed with 1157 classes in 21 packages and 314 native declarations
(out/hp1-contracts/Testing/HP2/hp1_map_class_bind/Artifacts/maps-2.json).
Dynamic string-based loads outside that set are unverified.

Build/run_wgpu_smoke.py now checks the possessed pawn on each map.
Build/CMake/HP2Targets.cmake registers both tests. X11 passed in 97.91 s,
120 presented frames and zero occluded, outdated or other failures per map.
Logs under out/hp1-runtime/Testing/HP2/hp1_extended_smoke/Artifacts show
Accessed None diagnostics on Lev_Tut2 (10), Quid_HuffleA, Quid_RavenB and
Quid_SlythC (66 each), Lev3_Lumos (4), Lev4_Sneak (28) and Lev5_fluffy (6).
These include BaseCam.CheckPosition, CamTarget.setTarget and HPConsole.Tick.
Possession and presentation do not establish scoring, movement or HUD parity.

## Textures and save isolation

```sh
ctest --test-dir out/hp1-contracts --no-tests=error -R '^hp1_texture_contract$'
ctest --test-dir out/hp1-runtime --no-tests=error -R '^hp1_map_sweep$'
ctest --test-dir out/hp1-runtime --no-tests=error -R '^hp1_save_isolation$'
```

Tests/Hp1PackageAudit.py locates mip chains with the existing property reader.
crates/hp2-engine/tests/hp1_native_inventory.rs validated dimensions,
offsets and lengths, decoding all 111476 BC1 blocks across 30 DXT1 chains
alongside 3516 P8 chains. The contract passed. See hp1_texture_contract/
Artifacts/texture-counts.txt. After adding successful upload markers in
render_device_owner.rs, the 41-map pawn and capture gate passed (112.02 s).
All 41 emitted P8. None emitted DXT1. GPU compression is unverified.

The HP1 guard now covers queued writes in game_engine_owner.rs and the
player load option in level_player_owner.rs. Tests/Hp1Admission.py and
Build/CMake/HP2Targets.cmake check explicit rejection of -LOAD=1 and
-REPAIRSAVE=1 in fresh user directories. Both passed (4.51 s) under
hp1_save_isolation/Artifacts/slot-*/slot.log. No save was produced. No
retail HP1 serialization or round trip is claimed.

## Input, Quidditch and scripted movement

```sh
ctest --test-dir out/hp1-runtime --no-tests=error -R '^hp1_flight$'
for t in hp1_quidditch hp1_cutscene hp1_audio hp1_menu_input; do ctest --test-dir out/hp1-runtime --no-tests=error -R "^$t$"; done
```

Build/CMake/HP2Targets.cmake and Tests/Hp1Menu.py use the existing replay
and fidelity reporters with 0.05 s steps and checkpoints 10, 30, 60, 100
and 119. The flight test passed (29.39 s). Lev_Tut2 retained hover without
input and changed to Boost during A, returning to hover on release. The
pawn was in CutIdleing, so flight physics are open. Quid_HuffleA passed
(14.83 s), moving along FlyingOnPath and reaching PlayerWalking. Lev3_Lumos
passed (15.39 s), moving, pausing and moving again under script. No spell
effect or match result was measured. See each test's Artifacts/*/flight.json.
The menu and audio tests also passed after sharing the replay setup.

The first Lev_Tut2 diagnostic used deterministic mixer verification with
-nosound, which has no mixer. With sound, it failed at AMB_outside1 with
Invalid USound wave data. All four matching exports begin with MPEG Layer II
header fff5a200. Logs under out/hp1-runtime/Testing/HP2/hp1_flight/Artifacts/
Lev_Tut2-A-{jw96e1bs,thivtltn}/run.log preserve both failures. The movement
contracts use replay timing with sound off. The menu audio contract retains
mixer verification. Neither substitutes for the failed level audio.

## X11 full sweep and volume controls

```sh
env -u WAYLAND_DISPLAY HP2_COLD_RENDER_TRACE=1 ctest --test-dir out/hp1-runtime --no-tests=error --output-on-failure -R '^hp1_smoke$'
env -u WAYLAND_DISPLAY HP2_COLD_RENDER_TRACE=1 ctest --test-dir out/hp1-runtime --no-tests=error --output-on-failure -R '^hp1_extended_smoke$'
env -u WAYLAND_DISPLAY HP2_COLD_RENDER_TRACE=1 ctest --test-dir out/hp1-runtime --no-tests=error --output-on-failure -R '^hp1_desktop_sweep$'
python3 -B out/hp1-contracts-src/flight-audio.py Lev_Tut2 A
```

On reference build fc7e1e82e58afc3c78000a9857941c7f3ca4088c0c81ab17dd6db60a90748b68,
both presentation tiers passed (14.36 s, 39.43 s). Build/run_wgpu_smoke.py
and Build/CMake/HP2Targets.cmake add an opt-in desktop sweep. All 41 maps
presented 120 frames each (209.75 s), zero occluded, outdated or failed.
Logs under out/hp1-runtime/Testing/HP2/hp1_desktop_sweep/Artifacts contain
no execUndefined, unrecognized core native or missing Rust binding markers.
454 Accessed None messages include 281 BaseCam.CheckPosition, 120
CamTarget.Seeking.setTarget and 41 HPConsole.Tick. These are unresolved.
Sound was off in the sweep. After correcting the render_scene array field
names in audio_core_host_sound.rs, the isolated sound replay explicitly
identified unsupported MPEG Layer II at HPSounds.Hub1_sfx.AMB_outside1.
See hp1_flight/Artifacts/Lev_Tut2-A-b_bf5__1/run.log.

The map layout census command below reached the missing Editor.BrushBuilder.
No classes were removed from the full report to pass this check.

```sh
a=out/hp1-contracts/Testing/HP2/hp1_map_class_bind/Artifacts
python3 -B Build/script_port.py census --data-root HarryPotter1/Unreal --layouts "$a/maps-2.json" --output "$a/hp1-census.json"
```

The captured Options page showed two low sliders because the script expects
byte values. crates/hp2-engine/src/script_console_owner.rs now translates
HP1 audio alias volume GET and SET between bytes and unit gain. The normal
setter still owns configuration. Build ff8d9cef2aa326624a02656b760a23a692addc20ea58dabfad57b84532edfdb3
passed hp1_audio. The before and after captures in hp1_audio/Artifacts/
startup-fucj671l and startup-nz3o54uz were identical at frame 315 and
changed only within the two sliders' rectangle (261,562)-(426,661) at
frame 399. Inspected the Options images and Lev_Tut1 frame 119. A separate
slider click in startup-kl2birhf persisted 160/255 effects gain, leaving
music at 128/255.

## HP1 replay follow-up and preset verification

```sh
cmake -S out/hp1-contracts-src -B out/hp1-runtime -DHP1_REFERENCE_PLAYER="$PWD/out/hp1-reference/release/hp2_game_rust"
ctest --test-dir out/hp1-runtime --no-tests=error --output-on-failure -R '^hp1_audio$'
for t in hp1_wand hp1_flight hp1_spell; do ctest --test-dir out/hp1-runtime --no-tests=error -R "^$t$"; done
cmake --preset linux-x64 -DHP1_REFERENCE_PLAYER="$PWD/out/hp1-reference/release/hp2_game_rust" -DHP2_SHARED_TEST_CARGO_CACHE=ON -DFETCHCONTENT_UPDATES_DISCONNECTED=ON
export CARGO_BUILD_JOBS=4; for t in hp1_package_manifest hp1_loader_manifest hp1_rust_package_audit hp1_native_inventory hp1_texture_contract hp1_class_bind hp1_map_class_bind hp1_system_inventory hp1_full_layout hp1_data_admission hp1_save_isolation hp1_menu_input hp1_audio hp1_flight hp1_quidditch hp1_cutscene hp1_title hp1_capture hp1_map_sweep; do ctest --test-dir out/linux-x64 --no-tests=error -R "^$t$"; done
```

Tests/Hp1Menu.py now checks the persisted effects value and unchanged music
after a second click. hp1_audio passed in 42.84 s. With idle comparisons
hp1_wand (32.70 s) and hp1_flight (35.62 s) verified both animation and pawn
state during and after held input. Lev3_DungeonB entered playeraiming on
LeftMouse. The script reported an absent target. hp1_spell (43.92 s) captured
a transient HPBase.spellnone actor on Lev2_Inc_A only in the cast replay at
tick 124. Both idle and cast reached SpellLearning with a SpellBlackboard
at 145 and 175. No targeted effect or lesson outcome is claimed. These
replays use -nosound except hp1_audio. Artifacts and checkpoints are
in each test's Artifacts/<level>-*/flight.json or menu.log.

The Linux preset sequence above passed 18 distinct tests. hp1_full_layout
failed at Editor.BrushBuilder.Poly4i. See out/linux-x64/Testing/HP2/
hp1_full_layout/Artifacts/all-0.log and plan-baseline/Artifacts/hp1-final.log.
This is an unaccepted gap. The full catalog and data-hp1 suite are not green.
The final three-tick offscreen sweep passed in 133.71 s. Input and audio
contracts were strengthened separately above while the preset sequence ran.

## Linux HP2 build and data-independent verification

The parallel build compiled the binaries but failed provenance capture when
libcfg_if-25f5c994d8dc1551.rlib disappeared between Cargo's report and
hashing. It reappeared in the shared output tree during the import build.
The serial invocation avoids overlapping producers. It received SIGTERM
(exit 143) after UCC and the importer. Resuming the interrupted serial
build completed the target with provenance checks enabled. Logs are
out/linux-x64/Testing/HP2/plan-baseline/Artifacts/verification-{build,serial,resumed}.log.
Producer reports are in Testing/HP2/*producer/Artifacts/cargo-provenance.json.

```sh
cmake --preset linux-x64 -DHP1_REFERENCE_PLAYER="$PWD/out/hp1-reference/release/hp2_game_rust" -DHP2_SHARED_TEST_CARGO_CACHE=ON -DFETCHCONTENT_UPDATES_DISCONNECTED=ON
CARGO_BUILD_JOBS=6 cmake --build out/linux-x64 --target hp2_verification_binaries --parallel 1
sha256sum out/linux-x64/hp2_{game_rust,ucc_rust,import}
export CARGO_BUILD_JOBS=4
for t in expression_archive_contracts package_file_contracts property_tag_contracts property_archive_contracts package_flow_contracts core_package_file_owner_contracts package_summary_archive linker_record_archive property_value_contracts vm_variable_contracts array_storage_contracts actor_audio_contracts actor_audio_vm_native_owner_contracts core_config_safety; do ctest --test-dir out/linux-x64 --no-tests=error -R "^$t$" || break; done
export CARGO_BUILD_JOBS=4; for t in paths_bootstrap_contracts engine_settings_config input_binding_config audio_contracts crash_log_contracts actor_script_vm_native_owner_contracts console_vm_native_owner_contracts property_link_contracts class_metadata_contracts metadata_script_tail_contracts object_config_reset_contracts audio_lifecycle wgpu_mipmap_contracts; do ctest --test-dir out/linux-x64 --no-tests=error -R "^$t$"; done
python3 -B out/linux-x64/Testing/HP2/plan-baseline/Artifacts/data-none.py
```

The Linux x64 target built all three binaries. SHA-256 values follow in
the order game, UCC and importer.

```text
46af13ac9ed32c9dbc8743c34de5c276247019d72908628b3263d313e4c7f124
ad72aafb86e732478b856acf076441cbe403887c2fd7212c80b63cd0b5962875
872843928c0dddd17084411c793959880bc878744f778c8499d8011ae35820b1
```

Both loops passed all 27 named data-none tests. The local data-none.py
runner reads ctest --test-dir out/linux-x64 --show-only=json-v1, excludes
the 27 already recorded, then runs each remaining data-none test by exact
escaped name with --no-tests=error. See plan-baseline/Artifacts/data-none.tsv,
<test>.log and any <test>-failure.log. No retail or prototype behavior
can be qualified with those tests.

## Baseline comparison and final desktop measurement

To distinguish the first five data-none failures from HP1 regressions,
a local archive of the original revision used the same sources from
FetchContent. All five tests failed there too. The two engine tests
used reduced debug information on that comparison build. Logs are
out/hp2-baseline-1f8aa95/<test>.log. No existing test was modified.

```sh
src="$PWD/out/hp2-baseline-1f8aa95"
mkdir -p "$src"; git archive 1f8aa95 | tar -x -C "$src"
deps="$PWD/out/linux-x64/_deps"
cd "$src"
flags=()
for f in zlib bzip2 xz libarchive corrosion; do flags+=("-DFETCHCONTENT_SOURCE_DIR_HP2_${f^^}=$deps/hp2_$f-src"); done
cmake --preset linux-x64 -DHP2_SHARED_TEST_CARGO_CACHE=ON "${flags[@]}" >configure.log 2>&1 || { tail -12 configure.log; exit 1; }
export CARGO_BUILD_JOBS=4
for t in core_snapshot_default_forwards_legacy_and_result_hosts core_locals_snapshot_default_forwards_existing_snapshot_override core_script_execution_disabled; do
 ctest --test-dir out/linux-x64 --no-tests=error -R "^$t$" |grep -E 'Passed|Failed'
 cp out/linux-x64/Testing/Temporary/LastTest.log "$t.log"
done
# From the checkout root
cd out/hp2-baseline-1f8aa95; export CARGO_BUILD_JOBS=4 CARGO_PROFILE_TEST_DEBUG=0; for t in engine_actor_anim actor_inline_contracts; do ctest --test-dir out/linux-x64 --no-tests=error -R "^$t$"; cp out/linux-x64/Testing/Temporary/LastTest.log "$t.log"; done
```

Both snapshot tests require the missing hp2-engine/src/ui_sports_style.rs.
core_script_execution_disabled fails with Missing frame-free native declaration.
engine_actor_anim and actor_inline_contracts compile console INI tests that
pass byte vectors where real_console expects &str. These remain failures.

The second hp1_desktop_sweep used the same X11 command above with the
volume adapter included (ff8d9cef2aa326624a02656b760a23a692addc20ea58dabfad57b84532edfdb3).
It passed in 643.30 s with 4920 presented frames and no failed, occluded
or outdated frames across 41 maps. This run logged 1800 Accessed None
messages, including 1624 BaseCam.CheckPosition, 120 CamTarget.seeking.setTarget
and 41 HPConsole.Tick. Timing and warning counts varied between runs.
No performance or gameplay parity claim follows from these runs.

## Layer II, level effects and embedded music

Linux x86_64, data-hp1. The layer2 codec and embedded-music mixer feature
are selected by the reference build. No new dependencies or HP2 audio defaults.
The Rust package audit writes package-relative offsets to layer2.tsv under
hp1_rust_package_audit/Artifacts. The decoder covers the observed mono and
stereo Layer II modes. It rejects unsupported headers and invalid sample groups.
The synthesis coefficients and allocation rules follow
[ISO/IEC 11172-3 Annex B](https://previewnorm.com/iec/ISO%20IEC%2011172-3-1993%20PDF.pdf#page=37)
and [ISO/IEC 13818-3 table B.1](https://burgerbecky.com/burgerlib/docs/mpeg-2_audio_is.pdf#page=26).

Local diagnostics and contract commands follow. The two out trees use the
repository test registration blocks while the preset runs HP2 tests.

```sh
python3 -B out/hp1-contracts-src/mp2.py
a=out/hp1-contracts-src
rustc --edition 2024 -O $a/decoder.rs -o $a/decoder && python3 -B $a/checkpcm.py
CARGO_TARGET_DIR="$PWD/out/hp1-contracts/Testing/HP2/hp1_layer2/Cargo" cargo clippy --offline --locked -p hp2-codecs --features layer2 --all-targets -- -D warnings
cmake -S out/hp1-contracts-src -B out/hp1-contracts -DHP1_REFERENCE_PLAYER="$PWD/out/hp1-reference/release/hp2_game_rust"
ctest --test-dir out/hp1-contracts --no-tests=error -R '^hp1_layer2$'
ctest --test-dir out/hp1-contracts --no-tests=error -R '^hp1_music$'
export CARGO_TARGET_DIR="$PWD/out/hp1-reference"; log=out/hp1-contracts/Testing/HP2/hp1_smoke/Artifacts/layer2-build.log; cargo build --release --locked --offline -p hp2-game --no-default-features --features hp1-reference -j 6 >"$log" 2>&1 || { grep -m3 -A5 '^error' "$log"; exit 1; }; tail -1 "$log"
HP2_VERIFY_AUDIO_STATS=1 python3 -B out/hp1-contracts-src/flight-audio.py Lev_Tut2 A
cmake -S out/hp1-contracts-src -B out/hp1-runtime -DHP1_REFERENCE_PLAYER="$PWD/out/hp1-reference/release/hp2_game_rust"
ctest --test-dir out/hp1-runtime --no-tests=error -R '^hp1_level_audio$'
ctest --test-dir out/hp1-runtime --no-tests=error -R '^hp1_audio$'
```

All 3407 compressed exports had a single zero terminator. Local ffmpeg comparison
for one example of each of ten header variants matched sample lengths and
differed by at most one signed 16-bit unit in the compared prefixes (up to
23040 samples). No PCM fixture retained. hp1_layer2 passed on 3313 sounds
(198699 frames) and 94 music exports (76113 frames). See
Testing/HP2/hp1_layer2/Artifacts/layer2-counts.txt. The first reference build
with the music voice required a Debug implementation that omits sample data.
hp1_music passed on an isolated mixer using a short authenticated export,
including initially paused silence, 264701 nonzero samples, single completion,
looping and stop. See hp1_music/Artifacts/music.txt.

The sound host keeps temporary PCM through mixer registration. The UMusic
owner retains encoded data while the object lives. A dedicated voice uses
the reflected PlayerPawn Song, SongSection, Transition and packed bools.
The reference handles whole clips and section 255 as off. Timed fades and
other section semantics remain unverified. hp1_level_audio passed with
ambient stereo, dialogue mono and 262040 mixed nonzero frames over 120 ticks.
The initial 120-tick title music probe failed with zero frames of audio.
hp1_audio at 400 ticks showed a song requested during world pause and
738 nonzero frames with a menu click. These results prompted separate
title and mixer checks. Replay logs live in Testing/HP2/<name>/Artifacts/*/menu.log.

## Additional HP2 baseline comparison

```sh
python3 -B out/linux-x64/Testing/HP2/plan-baseline/Artifacts/data-none-resume.py
cd out/hp2-baseline-1f8aa95
export CARGO_BUILD_JOBS=4 CARGO_PROFILE_TEST_DEBUG=0
for t in engine_world_collision_contracts actor_save_game_exists; do ctest --test-dir out/linux-x64 --no-tests=error -R "^$t$"; cp out/linux-x64/Testing/Temporary/LastTest.log "$t.log"; done
```

The resumed runner excludes every existing TSV row including failures.
actor_save_game_exists reproduced the console INI type error. The collision
test reproduced all 104 skeletal scene mismatches (7 apply_anim, 8 bounds,
86 frame, 3 root). Filtered case and mismatch lines hashed identically on
the baseline and worktree (548079cc4afde5e1b551e151a28f4d0477fbe141fe56f53159a862b1069618af).

## Music during world pause and bounded map audio

The HP1 reference player now treats the application suspension flag as a
music pause. This is an experimental policy inferred from HPMenu requesting
a song while the simulation is paused. It stops the voice on viewport
detach and validates export bounds before allocating encoded music.

```sh
export CARGO_TARGET_DIR="$PWD/out/hp1-reference"; log=out/hp1-contracts/Testing/HP2/hp1_smoke/Artifacts/layer2-build.log; cargo build --release --locked --offline -p hp2-game --no-default-features --features hp1-reference -j 6 >"$log" 2>&1 || { grep -m3 -A5 '^error' "$log"; exit 1; }; tail -1 "$log"
cmake -S out/hp1-contracts-src -B out/hp1-runtime -DHP1_REFERENCE_PLAYER="$PWD/out/hp1-reference/release/hp2_game_rust"
ctest --test-dir out/hp1-runtime --no-tests=error -R '^hp1_title_music$'
ctest --test-dir out/hp1-runtime --no-tests=error -R '^hp1_level_audio$'
cmake -S out/hp1-contracts-src -B out/hp1-contracts -DHP1_REFERENCE_PLAYER="$PWD/out/hp1-reference/release/hp2_game_rust"
ctest --test-dir out/hp1-contracts --no-tests=error -R '^hp1_audio_sweep$'
```

hp1_title_music passed at 320 ticks (170449 nonzero frames, no effects).
hp1_level_audio passed at 120 ticks (262040 nonzero frames). The title
check is separate from hp1_audio and uses no menu clicks. The strengthened
hp1_layer2 test passed with synthetic malformed groups, channel mode,
terminator, truncation and silence checks. The codec Clippy command above
passed. Test files are Tests/Hp1Menu.py, Build/CMake/HP2Targets.cmake,
Build/run_wgpu_smoke.py and crates/hp2-codecs/tests/hp1_layer2.rs.
The player and mixer changes are in the audio, engine and codecs files
listed below. All measurements used the offline Rust mixer.

## Profile-aware class and spell audit

The HP2 class catalog and spell audit keep their original defaults.
Build/smoke_maps.py admits the US v72 Entry and v76 game scripts and
maps only in the explicit HP1 branch of its package reader. The HP1
class catalog selects HPBase and HarryPotter alongside Core and Engine.
Build/spell_interaction_audit.py reads Engine.Actor.ESpellType and follows
the active actor array. Tests/Hp1Systems.py and Build/CMake/HP2Targets.cmake
check overrides separately from the HP2 enum and fixtures.

```sh
cmake -S out/hp1-contracts-src -B out/hp1-runtime -DHP1_REFERENCE_PLAYER="$PWD/out/hp1-reference/release/hp2_game_rust"
ctest --test-dir out/hp1-runtime --no-tests=error -R '^hp1_spell_inventory$'
mkdir -p out/hp1-runtime/goldens
python3 Build/package79_reference.py --data-root HarryPotter1/Unreal --output out/hp1-runtime/goldens/hp1-package-audit.json
cmp out/hp1-{contracts,runtime}/goldens/hp1-package-audit.json
ctest --test-dir out/hp1-runtime --no-tests=error -R '^hp1_spell_inventory$'
```

The first fixture failed because the runtime tree lacked the audit.
The generated 65700953 bytes matched the contracts tree. The first map
scan rejected Entry version 72 under the shared version policy. After
checking all headers and restricting the exception to that profile and
path, hp1_rust_package_audit and hp1_spell_inventory passed. A second
run with per-class and per-spell assertions passed in 60.46 s. The active
arrays contain 216 spell triggers (118 Flipendo, 80 Alohomora, 17 Lumos,
one Incendio) and five learning triggers across 18 maps. See
out/hp1-runtime/Testing/HP2/hp1_spell_inventory/Artifacts/systems.json.
An active trigger does not establish successful casting or puzzle completion.

## Audio sweep results

hp1_audio_sweep passed in 799.77 s. All 41 maps initialized the deterministic
Rust mixer and captured the third offscreen frame. Across 123 offscreen ticks,
36 maps had nonzero output. Entry, startup, Lev3_Troll, Lev5_FlyKeys and
Snapes_Office were silent. Nine maps started music and 35 reported
compressed sound registration. The longer X11 presentation check ran with
sound disabled. Logs recorded 212 Accessed None warnings and four missing
StoryBookTest.CommonRoom texture lookups per map. No matching exports
were found in the 242-package audit. The original mount was no longer
visible to the shell at this check. The authenticated local root remained
available. No replacement assets used.

```sh
python3 -B - <<'PY'
import json
from pathlib import Path
base=Path("out/hp1-contracts/Testing/HP2/hp1_audio_sweep/Artifacts")
reports=[json.loads(p.read_bytes()) for p in base.glob("*/wgpu-smoke-report.json")]
logs=[p.read_text(errors="replace") for p in base.glob("*/wgpu-smoke.log")]
print(len(reports),sum(r['data']['frame_tally']['occluded'] for r in reports),sum(r['data']['nonzero_audio_frames']>0 for r in reports))
print([r['command'][1] for r in reports if not r['data']['nonzero_audio_frames']])
for token in ['<HP1_LAYER2>','<HP1_MUSIC>','Accessed None','execUndefined','no Rust binding','unrecognized core native','History:','Failed to load','Unsupported']:
 print(token,sum(token in log for log in logs),sum(log.count(token) for log in logs))
PY
grep -ic 'CommonRoom00[1-4]' out/hp1-contracts/Testing/HP2/hp1_rust_package_audit/Artifacts/packages.tsv
```

No execUndefined, unrecognized core native, missing Rust binding or History
marker appeared in the sweep logs.

## Linux x64 data-independent results across the implementation

The first recorded result for each of 298 tests was 280 passes and 18
failures. The original 27 passes and the remaining 271 TSV rows were
collected over successive changes. This is not a single clean run of the
final tree. Logs and the runner are under
out/linux-x64/Testing/HP2/plan-baseline/Artifacts. For the additional
failures the baseline comparison used these commands. The three
native_free product inspections require an actual Ninja build.

```sh
cd out/hp2-baseline-1f8aa95
export CARGO_BUILD_JOBS=4 CARGO_PROFILE_TEST_DEBUG=0
for t in $(awk '$2=="FAIL"{print $1}' ../linux-x64/Testing/HP2/plan-baseline/Artifacts/data-none.tsv); do
 if [[ "$t" == native_free_import || "$t" == native_free_game || "$t" == native_free_ucc ]]; then continue; fi
 if test -s "$t.log"; then continue; fi
 ctest --test-dir out/linux-x64 --no-tests=error -R "^$t$" >"$t.summary" 2>&1
 echo "$t $?"
 cp out/linux-x64/Testing/Temporary/LastTest.log "$t.log"
done
```

The archive reproduced 15 failures, including the seven noted above.
actor_is_animating and engine_path_define_paths also hit the console INI
type mismatch. class_dependency_archive, linker_name_archive and
core_net_archive invoke broad Cargo test builds. The retail_script_no_vm
test rejects script-reference and the post-call hook tests require a
missing ui_sports_style.rs file. The first compiler diagnostic varies.
native_free_producer_contracts expected nm to emit an rcgu.o diagnostic
on an archive of declarations. Only metadata members emitted that message.
cargo_test_cache_contracts could not locate existing generated headers.
wgpu_world_scale_gpu failed on GLSL depth textureLoad in the sandbox
where /dev/dri was absent. The host GPU run passed both cases in 6.99 s
with the command below. See wgpu-world-host.log.

```sh
CARGO_BUILD_JOBS=4 ctest --test-dir out/linux-x64 --no-tests=error -R '^wgpu_world_scale_gpu$'
```

### Separate Linux preset verification

```sh
b=out/hp1-linux-x64
deps="$PWD/out/linux-x64/_deps"
flags=()
for f in zlib bzip2 xz libarchive corrosion; do flags+=("-DFETCHCONTENT_SOURCE_DIR_HP2_${f^^}=$deps/hp2_$f-src"); done
cmake --preset linux-x64 -DHP1_REFERENCE_PLAYER="$PWD/out/hp1-reference/release/hp2_game_rust" -DHP2_SHARED_TEST_CARGO_CACHE=ON -DFETCHCONTENT_UPDATES_DISCONNECTED=ON -B "$b" "${flags[@]}"
b=out/hp1-linux-x64
mkdir -p "$b"/goldens
cp out/hp1-contracts/goldens/hp1-package-audit.json "$b"/goldens/
export CARGO_BUILD_JOBS=4
for t in hp1_package_manifest hp1_loader_manifest hp1_spell_inventory hp1_layer2 hp1_music hp1_title_music hp1_level_audio hp1_audio hp1_audio_sweep; do
 ctest --test-dir "$b" --no-tests=error -R "^$t$" || exit 1
done
```

The preset registered 30 data-hp1 tests. The source overrides select
the pinned dependency sources already materialized in out/linux-x64.
See out/hp1-linux-x64/Testing/HP2/plan-baseline/Artifacts/{configure,verification}.log.

### Ninja product inspection

```sh
mkdir -p out/hp1-linux-ninja/Testing/HP2/plan-baseline/Artifacts
b=out/hp1-linux-ninja
deps="$PWD/out/linux-x64/_deps"
flags=()
for f in zlib bzip2 xz libarchive corrosion; do flags+=("-DFETCHCONTENT_SOURCE_DIR_HP2_${f^^}=$deps/hp2_$f-src"); done
cmake --preset linux-x64 -DHP1_REFERENCE_PLAYER="$PWD/out/hp1-reference/release/hp2_game_rust" -DHP2_SHARED_TEST_CARGO_CACHE=ON -DFETCHCONTENT_UPDATES_DISCONNECTED=ON -G Ninja -B "$b" "${flags[@]}" >"$b/Testing/HP2/plan-baseline/Artifacts/configure.log" 2>&1 || { tail -15 "$b/Testing/HP2/plan-baseline/Artifacts/configure.log"; exit 1; }
log="$b/Testing/HP2/plan-baseline/Artifacts/build.log"
CARGO_BUILD_JOBS=6 cmake --build "$b" --target hp2_verification_binaries --parallel 1 >"$log" 2>&1 || { tail -12 "$log" |cut -c1-190; exit 1; }
for t in native_free_import native_free_ucc native_free_game cargo_test_cache_contracts; do ctest --test-dir "$b" --no-tests=error -R "^$t$" >"$b/Testing/HP2/plan-baseline/Artifacts/$t.log" 2>&1; echo "$t $?"; cp "$b/Testing/Temporary/LastTest.log" "$b/Testing/HP2/plan-baseline/Artifacts/$t-details.log"; done
```

## Final Linux preset evidence

The first Ninja configure created the API query after CMake's query
discovery. Following Build/CMake/HP2NativeFree.cmake, a reconfigure with
the query in place created the codemodel. Both builds of the HP2 game,
UCC and importer succeeded. Their inspections produced separate results.

```sh
b=out/hp1-linux-ninja
d="$b/Testing/HP2/plan-baseline/Artifacts"
cmake -S . -B "$b" >"$d/reconfigure.log" 2>&1 || { tail -8 "$d/reconfigure.log"; exit 1; }
CARGO_BUILD_JOBS=6 cmake --build "$b" --target hp2_verification_binaries --parallel 1 >"$d/reconfigure-build.log" 2>&1 || { tail -8 "$d/reconfigure-build.log"|cut -c1-160; exit 1; }
for t in native_free_import native_free_ucc native_free_game; do ctest --test-dir "$b" --no-tests=error -R "^$t$" >"$d/$t-codemodel.log" 2>&1; echo "$t $?"; cp "$b/Testing/Temporary/LastTest.log" "$d/$t-codemodel-details.log"; done
```

native_free_ucc passed. native_free_game rejected the libudev-sys /usr/lib
link search path, libudev.so.1.7.15 provenance and the unresolved x11-dl
library dl. native_free_import reported a generic-array build script hash
mismatch, sources from the overridden dependency roots and unproven Linux
system headers. These failures remain open. cargo_test_cache_contracts
still failed on the Ninja tree. See out/hp1-linux-ninja/Testing/HP2/
plan-baseline/Artifacts/*-details.log. No policy or approval list changed.
Across environments two of the original 18 failures have independent passes.
Sixteen remain unresolved. The HP2 data roots are absent.

The following commands complete the HP1 preset checks on the same
hp1-reference executable (SHA-256
2178c93e9836b14e883346c8fd79b61d55261f61b75623726b1eb6048b70fc69).
Presentation tests used host X11 access. Test output lives under
out/hp1-linux-x64/Testing/HP2/<name>/Artifacts and the local
plan-baseline/Artifacts/{remaining.log,test-results.tsv}.

```sh
env -u WAYLAND_DISPLAY HP2_COLD_RENDER_TRACE=1 ctest --test-dir out/hp1-linux-x64 --no-tests=error --output-on-failure -R '^hp1_smoke$'
b=out/hp1-linux-x64
export CARGO_BUILD_JOBS=4
for t in hp1_native_inventory hp1_texture_contract hp1_class_bind hp1_map_class_bind hp1_system_inventory hp1_full_layout hp1_data_admission hp1_save_isolation hp1_menu_input hp1_wand hp1_spell hp1_flight hp1_quidditch hp1_cutscene hp1_title hp1_capture hp1_map_sweep; do
 ctest --test-dir "$b" --no-tests=error -R "^$t$"
 rc=$?
 if [ "$rc" != 0 ]; then cp "$b/Testing/Temporary/LastTest.log" "$b/Testing/HP2/plan-baseline/Artifacts/$t-failure.log"; fi
done
env -u WAYLAND_DISPLAY HP2_COLD_RENDER_TRACE=1 ctest --test-dir out/hp1-linux-x64 --no-tests=error --output-on-failure -R '^hp1_extended_smoke$' && env -u WAYLAND_DISPLAY HP2_COLD_RENDER_TRACE=1 ctest --test-dir out/hp1-linux-x64 --no-tests=error --output-on-failure -R '^hp1_desktop_sweep$'
python3 -B - <<'PY'
from pathlib import Path
import json,collections
base=Path("out/hp1-linux-x64/Testing/HP2/hp1_desktop_sweep/Artifacts")
tally=collections.Counter()
for f in base.glob("*/wgpu-smoke-report.json"):
 tally.update(json.loads(f.read_bytes())["data"]["frame_tally"])
print(tally)
for token in ['Accessed None','execUndefined','no Rust binding','unrecognized core native','History:','Failed to load']:
 print(token,sum(f.read_bytes().count(token.encode()) for f in base.glob('*/wgpu-smoke.log')))
PY
python3 -B out/hp1-linux-x64/Testing/HP2/plan-baseline/Artifacts/summary.py
git diff --check
```

Of 30 registered HP1 tests, 29 passed. hp1_full_layout stopped at
BrushBuilder.Poly4i in the editor, with no native binding. See
hp1_full_layout/Artifacts/all-0.log. Both base and map class checks passed.
hp1_smoke presented 360 frames and hp1_extended_smoke passed all seven
specialty maps. hp1_desktop_sweep passed in 584.60 s with 4920 frames
presented and zero occluded, outdated or failed frames. This presentation
run disabled sound and logged 1800 Accessed None warnings, 164 failed
StoryBookTest texture lookups and zero occurrences of the checked native
failure markers. The separate hp1_audio_sweep passed in 151.28 s with the
same 36 maps producing nonzero frames over the short interval and the
same 212 warnings as the earlier audio sweep. The first-pass TSV lists all
profile-labelled tests including 69 retail and 17 prototype registrations
without HP2 data evidence. No acceptance or release promotion follows.

## Storybook timing and slot metadata

Linux x86_64 US HP1 reference build. The camera diagnostics found that
BaseCam.CheckPosition reads PossibleVictim.Name for a debug field after
a trace that may yield no candidate. That warning is retained. The broader
Editor.BrushBuilder group contains 13 editor construction natives. No
synthetic editor bindings were installed.

A local replay of startup with a pointer press at (530,595) entered
FESlotPage. Selecting (227,244) in a fresh isolated home entered
FEStoryBookPage. At 1150 ticks of 0.05 s, the initial implementation
had already started 13 dialogue clips. Actor.GetSoundDuration returned
zero for compressed sounds before registration. The reference feature
now reads the full Layer II frame chain, including padding, without
allocating PCM for this query. The test compares all durations with
decoded sample counts, including malformed and format-switch framing tests.

```sh
d=out/hp1-linux-x64/Testing/HP2/hp1_new_game/Artifacts; export HP2_ARTIFACT_DIR="$PWD/$d"; PYTHONPATH=Tests python3 -B "$d/probe.py" 'idle 60' 400
d=out/hp1-linux-x64/Testing/HP2/hp1_new_game/Artifacts; export HP2_ARTIFACT_DIR="$PWD/$d"; PYTHONPATH=Tests python3 -B "$d/probe.py" 'idle 34|mouse 227 244|idle 2|press LeftMouse' 650
d=out/hp1-linux-x64/Testing/HP2/hp1_new_game/Artifacts; export HP2_ARTIFACT_DIR="$PWD/$d"; PYTHONPATH=Tests python3 -B "$d/probe.py" 'idle 34|mouse 227 244|idle 2|press LeftMouse|idle 65|press Escape' 600
d=out/hp1-linux-x64/Testing/HP2/hp1_new_game/Artifacts; export HP2_ARTIFACT_DIR="$PWD/$d"; PYTHONPATH=Tests python3 -B "$d/timed.py" 'idle 34|mouse 227 244|idle 2|press LeftMouse' 1150
CARGO_TARGET_DIR="$PWD/out/hp1-contracts/Testing/HP2/hp1_layer2/Cargo" cargo clippy --offline --locked -p hp2-codecs --features layer2 --all-targets -- -D warnings
ctest --test-dir out/hp1-linux-x64 --no-tests=error -R '^hp1_layer2$'
export CARGO_TARGET_DIR="$PWD/out/hp1-reference"; log=out/hp1-contracts/Testing/HP2/hp1_smoke/Artifacts/period-build.log; cargo build --release --locked --offline -p hp2-game --no-default-features --features hp1-reference -j 6 >"$log" 2>&1 || { grep -m3 -A5 '^error' "$log"; exit 1; }; tail -1 "$log"
d=out/hp1-linux-x64/Testing/HP2/hp1_new_game/Artifacts; export HP2_ARTIFACT_DIR="$PWD/$d"; PYTHONPATH=Tests python3 -B "$d/journey.py" 'idle 34|mouse 227 244|idle 2|press LeftMouse' 1950
d=out/hp1-linux-x64/Testing/HP2/hp1_new_game/Artifacts; export HP2_ARTIFACT_DIR="$PWD/$d"; PYTHONPATH=Tests python3 -B "$d/meta.py" 'idle 60' 400
export CARGO_TARGET_DIR="$PWD/out/hp1-reference"; log=out/hp1-contracts/Testing/HP2/hp1_smoke/Artifacts/slot-build.log; cargo build --release --locked --offline -p hp2-game --no-default-features --features hp1-reference -j 6 >"$log" 2>&1 || { grep -m3 -A5 '^error' "$log"; exit 1; }; tail -1 "$log"
cmake -S . -B out/hp1-linux-x64 >out/hp1-linux-x64/Testing/HP2/plan-baseline/Artifacts/menu-configure.log 2>&1
ctest --test-dir out/hp1-linux-x64 --no-tests=error -R '^hp1_slot_metadata$'
```

Codec Clippy and hp1_layer2 passed. At 0.1 s per tick all 14 opening
voice clips played and the game travelled to Lev_Tut1 and possessed
Harry. The run stopped at the explicit save prohibition at 1751 frames.
See out/hp1-linux-x64/Testing/HP2/hp1_new_game/Artifacts/startup-vujer3kz/menu.log.
The earlier synthetic metadata probe found that the Windows relative
thumbnail request was treated as a literal Linux filename in the data
tree. The HP1 texture owner now maps a single bitmap leaf under the
configured save slot. hp1_slot_metadata passed in 41.92 s with an isolated
synthetic four-INT plus FString record and matching 8x8 bitmap. The first
lookup requested the correct level and save point. No fallback occurred.
This alone does not establish retail world-save interoperability.
Files in this slice are Build/CMake/HP2Targets.cmake, Tests/Hp1Menu.py,
crates/hp2-codecs/{src/layer2.rs,tests/hp1_layer2.rs} and
crates/hp2-engine/src/{audio,sound_owner,texture_image_owner}.rs.

## HP1 world package save and load

HP1 writes v76 in the package summary and all three object passes.
HP2 keeps its existing version. HP1 Engine.Actor has no PreSaveGame
or PostSaveGame exports. Its HPConsole requests a synchronous world save
before writing its own GameSaveInfo sidecar. The reference uses the shared
package writer synchronously for slots 0 through 5, keeping the editor,
HP2 fork and repair paths separate. It checks the US package version,
licensee, HPBase and HarryPotter imports, absence of HGame and a MyLevel
export before loading or replacing an existing slot. A different slot
version stops even if a backup exists. This is an experimental engine
round trip. An original Windows retail save was unavailable for comparison.

The affected owners are crates/hp2-core/src/core_save.rs and
crates/hp2-engine/src/{game_save_owner,game_init_owner,game_travel_owner,
camera_owner,texture_image_owner}.rs. The earlier temporary HP1 guards
in game_exec_owner, game_engine_owner and level_player_owner were removed
in favor of the shared slot checks. Test changes live in Tests/Hp1Menu.py
and Build/CMake/HP2Targets.cmake. The local diagnostic scripts are in
out/hp1-linux-x64/Testing/HP2/hp1_save_roundtrip/Artifacts.

```sh
export CARGO_TARGET_DIR="$PWD/out/hp1-reference"; log=out/hp1-contracts/Testing/HP2/hp1_smoke/Artifacts/save-build.log; cargo build --release --locked --offline -p hp2-game --no-default-features --features hp1-reference -j 6 >"$log" 2>&1 || { grep -m3 -A5 '^error' "$log"; exit 1; }; tail -1 "$log"
d=out/hp1-linux-x64/Testing/HP2/hp1_save_roundtrip/Artifacts; export HP2_ARTIFACT_DIR="$PWD/$d"; PYTHONPATH=Tests python3 -B "$d/save.py"
export CARGO_TARGET_DIR="$PWD/out/hp1-reference"; log=out/hp1-contracts/Testing/HP2/hp1_smoke/Artifacts/reload-build.log; cargo build --release --locked --offline -p hp2-game --no-default-features --features hp1-reference -j 6 >"$log" 2>&1 || { grep -m3 -A5 '^error' "$log"; exit 1; }; tail -1 "$log"
d=out/hp1-linux-x64/Testing/HP2/hp1_save_roundtrip/Artifacts; export HP2_ARTIFACT_DIR="$PWD/$d"; PYTHONPATH=Tests python3 -B "$d/save.py" load
d=out/hp1-linux-x64/Testing/HP2/hp1_save_roundtrip/Artifacts; export HP2_ARTIFACT_DIR="$PWD/$d"; PYTHONPATH=Tests python3 -B "$d/broom.py"
export CARGO_TARGET_DIR="$PWD/out/hp1-reference"; log=out/hp1-contracts/Testing/HP2/hp1_smoke/Artifacts/snap-build.log; cargo build --release --locked --offline -p hp2-game --no-default-features --features hp1-reference -j 6 >"$log" 2>&1 || { grep -m3 -A5 '^error' "$log"; exit 1; }; tail -1 "$log"
cmake -S . -B out/hp1-linux-x64 >out/hp1-linux-x64/Testing/HP2/plan-baseline/Artifacts/menu-configure.log 2>&1
ctest --test-dir out/hp1-linux-x64 --no-tests=error -R '^hp1_slot_metadata$'
ctest --test-dir out/hp1-linux-x64 --no-tests=error -R '^hp1_save_roundtrip$'
binary="$PWD/out/hp1-reference/release/hp2_game_rust"; root="$PWD/HarryPotter1/Unreal"; d="$PWD/out/hp1-linux-x64/Testing/HP2/hp1_save_roundtrip/Artifacts"; dest=$(mktemp -d "$d"/cold-XXXXXX); mkdir -p "$dest/Home/.local/share/harry-potter-1/User/Save"; cp "$d"/Lev_Tut2-gvnql5wh/Home/.local/share/harry-potter-1/User/Save/Save0.usa "$dest/Home/.local/share/harry-potter-1/User/Save"; cd "$dest"; HOME="$dest/Home" XDG_DATA_HOME="$dest/Home/.local/share" TMPDIR="$dest" HP2_ARTIFACT_DIR="$dest" HP2_CRASH_LOG_DIR="$dest/Logs" HP2_BACKGROUND=1 "$binary" -datadir="$root" -LOAD=0 -window -nosound -testticks=12 -log >cold.log 2>&1; echo "$? $dest"; grep -E '^hp2_game:|^History:|^Possessed PlayerPawn|^WgpuDrv: frames|^Loading game|^LoadMap:' cold.log |cut -c1-135 |tail -9
```

The initial F5 probe wrote no file because first-run initialization
replaced User.ini. Staging both HP.ini and User.ini in the temporary home
preserved the binding. Saving Lev_Tut1 produced a 3890353-byte version 76
package, 1302 exports and 431 imports. The direct probe's generic tally
assertion failed because the save progress draw added a frame (86 draws
over 85 ticks). The combined tutorial probe restored Save0.harry0 with 89
draws. The Lev_Tut2 route performs 136 draws over 130 ticks. Its save and
load were observed at ticks 60 and 95. Between those checkpoints 109 actors
changed position. On restore all 516 actors had their saved names, classes,
positions, rotations and velocities. The pawn changed from CutIdleing
to PlayerWalking at possession. Engine.PlayerPawn.Possess calls StartWalk.
Other actor states matched. The pawn moved again after the load.

hp1_save_roundtrip passed in 15.86 s and the expanded gate passed in
19.86 s including a separate cold process given only Save0.usa and a
negative case with a v79 header and a valid backup. The cold process
possessed the serialized BroomHarry and drew 13 frames during 12 ticks.
See hp1_save_roundtrip/Artifacts/Lev_Tut2-*/{menu.log,flight.json} and
cold-v*/cold.log. The log also reports a missing persistent actor file
in the isolated test. Persistent level history is unverified.

## Opening and save regression checks

Linux x86_64 US data-hp1. Tests/Hp1Menu.py and Build/CMake/HP2Targets.cmake
exercise the real US startup flow. Each replay uses its own home.
The first post-save probe reached Lev_Tut1.Harry0 at tick 1949. It wrote
3843519 bytes to Save0.usa and 26 to GameSaveInfo0. The player mixed
8050905 nonzero frames. The initial probe's frame assertion omitted
one progress draw. The named hp1_new_game test with 1951 draws passed
in 200.83 s. See plan-baseline/Artifacts/opening.log. The occupied slot
showed Load Game and Replace Game. Both requested thumbnail files
(SGS Lev_Tut1.bmp and DefaultGameSnap.bmp) were unavailable in the staged
root. No disc Save files were copied. The manual Load Game replay
possessed save0.Harry0 and recorded 501 draws over 500 ticks, again
one more than the direct probe counted.

```sh
d=out/hp1-linux-x64/Testing/HP2/hp1_new_game/Artifacts; export HP2_ARTIFACT_DIR="$PWD/$d"; PYTHONPATH=Tests python3 -B "$d/journey.py" 'idle 34|mouse 227 244|idle 2|press LeftMouse' 1950
cmake -S . -B out/hp1-linux-x64 >out/hp1-linux-x64/Testing/HP2/plan-baseline/Artifacts/menu-configure.log 2>&1
ctest --test-dir out/hp1-linux-x64 --no-tests=error -R '^hp1_new_game$'
d=out/hp1-linux-x64/Testing/HP2/hp1_save_roundtrip/Artifacts; export HP2_ARTIFACT_DIR="$PWD/$d"; PYTHONPATH=Tests python3 -B "$d/reopen.py"
d=out/hp1-linux-x64/Testing/HP2/hp1_save_roundtrip/Artifacts; export HP2_ARTIFACT_DIR="$PWD/$d"; PYTHONPATH=Tests python3 -B "$d/continue.py"
export CARGO_BUILD_JOBS=4
for t in package_file_contracts package_flow_contracts package_summary_archive core_package_file_owner_contracts save_format_contract save_slot_recovery_contracts save_completion_contracts save_notification_contracts actor_file_transfer_owner_contracts content_save_profile_contracts content_saved_package_admission_contracts repair_save_contract audio_contracts actor_audio_contracts actor_audio_vm_native_owner_contracts verification_audio_contracts audio_lifecycle; do
 ctest --test-dir out/linux-x64 --no-tests=error -R "^$t$" || exit 1
done
```

All 17 data-none HP2 contracts above passed. See
out/linux-x64/Testing/HP2/plan-baseline/Artifacts/hp1-save-regression.log.

The follow-up run passed isolation and slot metadata. The first
failure was hp1_save_roundtrip with 135 draws instead of 136.
See plan-baseline/Artifacts/followup-failure.log. LoadMap scope 31 uses
wall time for fades outside deterministic verification. Enabling the
verification clock with -nosound failed before tick zero because the
clock requires a mixer. With the offline mixer, the fixed 30 Hz fade
and the normal 0.25 load scale, the probe drew exactly 136 frames.
The assertion retains its exact expected count. Slot admission now checks
the imported Engine.Level class and the unique top-level MyLevel. The
negative control renames the Level class while preserving the v76 header,
MyLevel object name and valid backup. Tests/Hp1Admission.py checks distinct
errors for missing slots, index 6 and repair. The diagnostic owners are
game_init_owner.rs and game_save_owner.rs in hp2-engine.

```sh
set -eo pipefail
cmake -S . -B out/hp1-linux-x64 >out/hp1-linux-x64/Testing/HP2/plan-baseline/Artifacts/menu-configure.log 2>&1
for name in hp1_save_isolation hp1_slot_metadata hp1_save_roundtrip hp1_new_game; do
ctest --test-dir out/hp1-linux-x64 --no-tests=error -R "^$name$"
done | tee out/hp1-linux-x64/Testing/HP2/plan-baseline/Artifacts/save-followup.log
export CARGO_TARGET_DIR="$PWD/out/hp1-reference"; log=out/hp1-contracts/Testing/HP2/hp1_smoke/Artifacts/slot-validation-build.log; cargo build --release --locked --offline -p hp2-game --no-default-features --features hp1-reference -j 6 >"$log" 2>&1 || { grep -m3 -A5 '^error' "$log"; exit 1; }; tail -1 "$log"
d=out/hp1-linux-x64/Testing/HP2/hp1_save_roundtrip/Artifacts; export HP2_ARTIFACT_DIR="$PWD/$d"; HP2_DETERMINISTIC_VERIFICATION=1 HP2_LOAD_FADE_SCALE=0.25 PYTHONPATH=Tests python3 -B - <<'PY'
from Hp1Menu import run
from pathlib import Path
s="tick 0.05\nidle 20\nhold A 35\nidle 4\npress F5\nidle 32\npress F9\nidle 65\n"
run(Path("out/hp1-reference/release/hp2_game_rust").resolve(),Path("HarryPotter1/Unreal").resolve(),"Lev_Tut2",s,130,checkpoints=[60,94,95,125],bindings=("F5=SAVEGAME 0","F9=LOADGAME 0"),progress_frames=6)
PY
d=out/hp1-linux-x64/Testing/HP2/hp1_save_roundtrip/Artifacts; export HP2_ARTIFACT_DIR="$PWD/$d"; HP2_DETERMINISTIC_VERIFICATION=1 HP2_LOAD_FADE_SCALE=0.25 PYTHONPATH=Tests python3 -B - <<'PY'
from Hp1Menu import run
from pathlib import Path
s="tick 0.05\nidle 20\nhold A 35\nidle 4\npress F5\nidle 32\npress F9\nidle 65\n"
run(Path("out/hp1-reference/release/hp2_game_rust").resolve(),Path("HarryPotter1/Unreal").resolve(),"Lev_Tut2",s,130,checkpoints=[60,94,95,125],bindings=("F5=SAVEGAME 0","F9=LOADGAME 0"),audio=True,progress_frames=6)
PY
```

## Direct slot travel

The intermediate release player (SHA-256
7d0b4782d38e8d4f529c1b691e560eef68d44062aa88372b2853c72ced7becd1)
passed hp1_save_isolation in 5.39 s and hp1_save_roundtrip in 23.93 s.
The menu's Browse URL names save0.usa directly. An independent
filename probe accepted the same synthetic v79 slot rejected via
-LOAD=0. See hp1_save_roundtrip/Artifacts/foreign-3jZeUS/cold.log.
The player possessed Save0.BroomHarry0 and exited 0.
Core now checks world identity in saved_package_admission.rs at
resolution, before the existing linker shortcuts. The same check is
used by game_save_owner.rs before a slot write. HP2 keeps its existing
root and recovery checks. Tests/Hp1Menu.py now includes filename travel
as a separate negative control.

```sh
set -eo pipefail
cmake -S . -B out/hp1-linux-x64 >out/hp1-linux-x64/Testing/HP2/plan-baseline/Artifacts/menu-configure.log 2>&1
for name in hp1_save_isolation hp1_save_roundtrip hp1_new_game hp1_slot_metadata; do
ctest --test-dir out/hp1-linux-x64 --no-tests=error -R "^$name$"
done | tee out/hp1-linux-x64/Testing/HP2/plan-baseline/Artifacts/save-final.log
d=out/hp1-linux-x64/Testing/HP2/hp1_save_roundtrip/Artifacts; w=$(mktemp -d "$PWD/$d/foreign-XXXXXX"); mkdir -p "$w/data/harry-potter-1/User/Save"
cp "$d"/cold-v79-ptz1r5j9/Home/.local/share/harry-potter-1/User/Save/Save0.usa "$w/data/harry-potter-1/User/Save/"
bin="$PWD/out/hp1-reference/release/hp2_game_rust"; r="$PWD/HarryPotter1/Unreal"
(cd "$w" && HOME="$w" XDG_DATA_HOME="$w/data" HP2_BACKGROUND=1 HP2_ARTIFACT_DIR="$w" HP2_CRASH_LOG_DIR="$w/Logs" "$bin" save0.usa -datadir="$r" -window -nosound -testticks=12 -log >cold.log 2>&1); echo "$? $w"; grep -Ei 'Possessed PlayerPawn|^hp2_game:|^History:|^LoadMap:|^WgpuDrv: frames' "$w/cold.log"|tail -8|cut -c1-130
```

## Profile checks with shared save admission

The intermediate hp1_new_game gate passed in 293.60 s including
the fresh menu process. See plan-baseline/Artifacts/opening-resume.log.
The next metadata run and the concurrent reference build both terminated
with signal 15. Neither interruption counts as a pass. Compilation resumed
with two jobs. The resulting release SHA-256 is
d1dc41fdf9651c5b707f1bb22583590a57c1518ffcb448f7572dc6bdc8e09f8d.
On this build hp1_save_roundtrip passed in 26.41 s and hp1_save_isolation
in 5.64 s. The direct URL probe now reports the expected v76 world
requirement before pawn possession. See hp1_save_roundtrip/Artifacts/
cold-v79-url-w_44vfqp/cold.log. The unsupported version, wrong class
and valid v76 cases have their own cold-v* logs.

```sh
export CARGO_TARGET_DIR="$PWD/out/hp1-reference"; log=out/hp1-contracts/Testing/HP2/hp1_smoke/Artifacts/url-admission-build.log; cargo build --release --locked --offline -p hp2-game --no-default-features --features hp1-reference -j 6 >"$log" 2>&1 || { grep -m3 -A5 '^error' "$log"; exit 1; }; tail -1 "$log"
export CARGO_TARGET_DIR="$PWD/out/hp1-reference"; log=out/hp1-contracts/Testing/HP2/hp1_smoke/Artifacts/url-admission-resume.log; cargo build --release --locked --offline -p hp2-game --no-default-features --features hp1-reference -j 2 >"$log" 2>&1 || { grep -m3 -A5 '^error' "$log"; exit 1; }; tail -1 "$log"
sha256sum out/hp1-reference/release/hp2_game_rust
set -eo pipefail
cmake -S . -B out/hp1-linux-x64 >out/hp1-linux-x64/Testing/HP2/plan-baseline/Artifacts/menu-configure.log 2>&1
for name in hp1_save_roundtrip hp1_save_isolation hp1_slot_metadata hp1_new_game; do
ctest --test-dir out/hp1-linux-x64 --no-tests=error -R "^$name$"
done | tee out/hp1-linux-x64/Testing/HP2/plan-baseline/Artifacts/url-gates.log
```

## Shared engine verification after save changes

Linux x86_64 linux-x64 preset. The verification target completed
successfully for UCC, importer and compiled player. UCC finished before
the final change to saved_package_admission.rs. The post-change
data-none contract run passed all 17 checks including
content_saved_package_admission_contracts. HP2 retail and prototype data
were unavailable. See the logs under
out/linux-x64/Testing/HP2/plan-baseline/Artifacts.

```sh
d=out/linux-x64/Testing/HP2/plan-baseline/Artifacts
cmake --preset linux-x64 -DHP1_REFERENCE_PLAYER="$PWD/out/hp1-reference/release/hp2_game_rust" -DHP2_SHARED_TEST_CARGO_CACHE=ON -DFETCHCONTENT_UPDATES_DISCONNECTED=ON >"$d/hp1-save-configure.log" 2>&1 && CARGO_BUILD_JOBS=6 cmake --build out/linux-x64 --target hp2_verification_binaries --parallel 1 >"$d/hp1-save-build.log" 2>&1
set -eo pipefail
(
export CARGO_BUILD_JOBS=4
for t in package_file_contracts package_flow_contracts package_summary_archive core_package_file_owner_contracts save_format_contract save_slot_recovery_contracts save_completion_contracts save_notification_contracts actor_file_transfer_owner_contracts content_save_profile_contracts content_saved_package_admission_contracts repair_save_contract audio_contracts actor_audio_contracts actor_audio_vm_native_owner_contracts verification_audio_contracts audio_lifecycle; do
 ctest --test-dir out/linux-x64 --no-tests=error -R "^$t$" || exit 1
done
) > out/linux-x64/Testing/HP2/plan-baseline/Artifacts/hp1-url-regression.log 2>&1
grep -c '100% tests passed' out/linux-x64/Testing/HP2/plan-baseline/Artifacts/hp1-url-regression.log
```

The updated data-hp1 player passed hp1_slot_metadata in 42.32 s.
This verifies a synthetic thumbnail. No missing retail bitmap was supplied.

## Final reference player checks

On the d1dc41fd build hp1_new_game passed in 284.28 s. The opening
recorded 1951 offscreen draws over 1950 ticks including 14 timed clips
and an automatic world save. A fresh home with only the snapshot and
sidecar resumed through FESlotPage, possessed save0.Harry0 and recorded
501 draws over 500 ticks. The slot and sidecar bytes stayed unchanged.
See hp1_new_game/Artifacts/{startup-eefddmj2,startup-h52ilvib}/menu.log
and plan-baseline/Artifacts/url-gates.log.

The host X11 hp1_smoke test passed in 41.58 s with 120 presented
frames on each of startup, Entry and Lev_Tut1 and zero occluded,
outdated or failed frames. The full 41-map sweep was on the earlier
binary. The local index combines named runs across revisions. It records
32 HP1 passes, one unbound editor failure and no unreported HP1 test.
The 74 changed paths below match git status. git diff --check was clean.
No game data, machine-local fixture or generated script crate is included.

```sh
env -u WAYLAND_DISPLAY HP2_COLD_RENDER_TRACE=1 ctest --test-dir out/hp1-linux-x64 --no-tests=error --output-on-failure -R '^hp1_smoke$'
python3 -B out/hp1-linux-x64/Testing/HP2/plan-baseline/Artifacts/summary.py
python3 - <<'PY'
from pathlib import Path
import json
for path in Path('out/hp1-linux-x64/Testing/HP2/hp1_smoke/Artifacts').glob('*/wgpu-smoke-report.json'):
    print(path.parent.name,json.loads(path.read_bytes())['data']['frame_tally'])
PY
git diff --check
```

## Tutorial movement and live Linux audio

In the Lev_Tut1 opening, Tut1McGonagall4 reports falling out of the
world and GameInfo.ScoreKill reports a missing PlayerReplicationInfo.
The original map places the actor in zone zero, Physics 2. No fall or
warning behavior was changed. The following probes use only HP1 bytes.
The 600-tick probe assumed one progress draw and received 600 rather
than 601 because direct entry did not autosave. Its tick zero invalidated
the checkpoint manifest. Tests/Hp1Menu.py now checks tick ranges first.
The 900-tick probe used positive checkpoints and no travel draw.

```sh
PYTHONPATH=Build python3 -B - <<'PY'
from pathlib import Path
from spell_interaction_audit import overrides,p79
f=Path("HarryPotter1/Unreal/Maps/Lev_Tut1.unr")
b=f.read_bytes(); p=p79.PackageReader(f.name,b).read()
for e in p['exports']:
 if "McGonagall" in e['object_path']:
  print(e['object_path'], {k:v for (k,i),v in overrides(b,p,f.name,e).items() if k in ('Location','Region','bHidden','Physics','InitialState','Tag','bCollideWorld','bCollideActors','DrawScale')})
PY
d=out/hp1-linux-x64/Testing/HP2/hp1_new_game/Artifacts; export HP2_ARTIFACT_DIR="$PWD/$d"; PYTHONPATH=Tests python3 -B - <<'PY'
from pathlib import Path
from Hp1Menu import run
run(Path("out/hp1-reference/release/hp2_game_rust").resolve(),Path("HarryPotter1/Unreal").resolve(),"Lev_Tut1","tick 0.10\nidle 670\n",600,True,[0,1,2,3,4,5,8,12,16,20,*range(30,600,20),599],timeout=260,progress_frames=1)
PY
d=out/hp1-linux-x64/Testing/HP2/hp1_new_game/Artifacts; export HP2_ARTIFACT_DIR="$PWD/$d"; PYTHONPATH=Tests python3 -B - <<'PY'
from pathlib import Path
from Hp1Menu import run
run(Path("out/hp1-reference/release/hp2_game_rust").resolve(),Path("HarryPotter1/Unreal").resolve(),"Lev_Tut1","tick 0.10\nidle 760\nhold Up 24\nidle 25\nhold Down 24\nidle 100\n",900,True,[1,2,3,4,5,8,12,16,20,*range(30,900,25),759,784,809,834,899],timeout=420)
PY
python3 - <<'PY'
import json
p=json.load(open('out/hp1-linux-x64/Testing/HP2/hp1_new_game/Artifacts/Lev_Tut1-08hqxw98/flight.json'))['checkpoints']
for c in p:
 t=c['tick']
 if t<750 and t not in (1,5,30,105,205,305,405,505,605,705): continue
 print(t,' '.join(a['id'].split('.')[1]+":"+a['state']+" "+str([round(n/1024) for n in a['location']]) for a in c['actors']['value'] if 'HarryPotter.Harry'==a['class'] or 'Dumbledore' in a['id'] or 'Gonagall' in a['id']))
PY
```

Linux x86_64 hp1-reference release
b6a78f8996251c5b8300d694f1914e675185b13c914c9626985e183960f83db8.
Build/CMake/HP2Targets.cmake and Tests/Hp1Menu.py register hp1_tutorial
and opt-in hp1_live_audio. crates/hp2-engine/Cargo.toml propagates
the HP1 reference feature to crates/hp2-audio/Cargo.toml. The Linux
Pulse backend in crates/hp2-audio/src/linux_output.rs uses profile-specific
stream names. With verification stats enabled it counts nonzero frames
only after accepted writes, without retaining output samples.

```sh
pactl list short sinks
export CARGO_TARGET_DIR="$PWD/out/hp1-reference"; log=out/hp1-contracts/Testing/HP2/hp1_smoke/Artifacts/pulse-build.log; cargo build --release --locked --offline -p hp2-game --no-default-features --features hp1-reference -j 6 >"$log" 2>&1 || { grep -m3 -A5 '^error' "$log"; exit 1; }; tail -1 "$log"
cmake -S . -B out/hp1-linux-x64 -DHP1_TEST_LIVE_AUDIO=ON >out/hp1-linux-x64/Testing/HP2/plan-baseline/Artifacts/live-audio-configure.log 2>&1
ctest --test-dir out/hp1-linux-x64 --no-tests=error --output-on-failure -R '^hp1_live_audio$'
set -eo pipefail
cmake -S . -B out/hp1-linux-x64 >out/hp1-linux-x64/Testing/HP2/plan-baseline/Artifacts/menu-configure.log 2>&1
ctest --test-dir out/hp1-linux-x64 --no-tests=error -R '^hp1_tutorial$' | tee out/hp1-linux-x64/Testing/HP2/plan-baseline/Artifacts/tutorial.log
set -eo pipefail
export CARGO_BUILD_JOBS=4
for t in audio_contracts actor_audio_contracts actor_audio_vm_native_owner_contracts verification_audio_contracts audio_lifecycle; do
 ctest --test-dir out/linux-x64 --no-tests=error -R "^$t$"
done | tee out/linux-x64/Testing/HP2/plan-baseline/Artifacts/hp1-live-regression.log
```

The sandbox denied PulseAudio access. Host pactl showed a 48 kHz
stereo PipeWire speaker sink. Host hp1_live_audio passed in 46.85 s,
959252 nonzero stereo frames at 48 kHz sent through the live callback
and 320 offscreen draws. A separate stream listing after playback
returned no matching stream. This verifies audio server submission.
No listening test or acoustic measurement was performed.
hp1_tutorial passed in 94.82 s. It checked five dialogue durations
against decoded sample counts, scripted movement, speech, handoff to
PlayerWalking, ascent and descent using the unmodified Up and Down
aliases, and stopping after each release. No input was injected during
the conversation. This does not establish campaign completion.
See out/hp1-linux-x64/Testing/HP2/{hp1_live_audio,hp1_tutorial}/Artifacts
and plan-baseline/Artifacts/{live-audio.log,tutorial.log}.
All five data-none audio regressions passed.

## HP1 save directory ownership

The earlier Lev_Tut2-hxj_sqw1 replay copied the full 1332920-byte
Save0.usa into Save/cache on LOADGAME. In a fresh home with one synthetic
slot-side Test_pa.usa and a cache sentinel, startup alone removed the
sentinel and copied Test_pa.usa. See hp1_save_roundtrip/Artifacts/
cache-probe-b5xafnrs. The HP1 Engine.Actor layout has no bPersistent.
The HP2 layout has Engine.Actor.bPersistent. Tests/Hp1ClassLayout.py
now checks both. HP1 worlds use flat slots and have no HP2 persistent
actor sidecar protocol. This finding supersedes the earlier hypothesis
that the missing *_pa.usa messages implied missing HP1 level history.

crates/hp2-core/src/{core_access,native_runtime_init}.rs expose and use
a profile capability for the persistent actor cache. The Engine owners
game_exec_owner.rs and game_load_map_owner.rs use it for slot commands
and map loads. Unsupported SAVEPACTORS reports its missing field.
Tests/Hp1Menu.py verifies the old files survive byte-for-byte and that
HP1 never copies a world into cache. hp1_class_bind passed in 97.72 s.
The probe after this change preserved the sentinel and original file
(cache-probe-8pkvrrsx). The first extended hp1_save_roundtrip then
failed after 23 s because bootstrap still created an empty directory.
See plan-baseline/Artifacts/cache-failure.log. Updated
crates/hp2-bootstrap-paths/src/bootstrap_paths.rs to keep Save and
Cache but leave Save/cache alone for HP1. Existing HP2 directory order
is unchanged. Five data-none cache and save contracts and
paths_bootstrap_contracts passed. No existing cache was cleared.

```sh
d=out/hp1-linux-x64/Testing/HP2/hp1_save_roundtrip/Artifacts; export HP2_ARTIFACT_DIR="$PWD/$d"; PYTHONPATH=Tests python3 -B - <<'PY'
import os,tempfile,subprocess
from pathlib import Path
w=Path(tempfile.mkdtemp(prefix="cache-probe-",dir=os.environ["HP2_ARTIFACT_DIR"]))
s=w/"data/harry-potter-1/User/Save"
(s/"cache").mkdir(parents=True)
(s/"cache/sentinel.txt").write_bytes(b"cache")
(s/"Test_pa.usa").write_bytes(b"slot")
env=dict(os.environ, HOME=str(w), XDG_DATA_HOME=str(w/"data"), HP2_BACKGROUND="1", HP2_ARTIFACT_DIR=str(w),HP2_CRASH_LOG_DIR=str(w/"Logs"))
with (w/"game.log").open("wb") as log:
 result=subprocess.run([Path("out/hp1-reference/release/hp2_game_rust").resolve(),"Lev_Tut1",f"-datadir={Path('HarryPotter1/Unreal').resolve()}","-nosound","-window","-testticks=3","-log"],cwd=w,env=env,stdout=log,stderr=subprocess.STDOUT,timeout=60)
print(w,result.returncode,[str(p.relative_to(s)) for p in s.rglob("*")])
PY
export CARGO_TARGET_DIR="$PWD/out/hp1-reference"; log=out/hp1-contracts/Testing/HP2/hp1_smoke/Artifacts/cache-isolation-build.log; cargo build --release --locked --offline -p hp2-game --no-default-features --features hp1-reference -j 6 >"$log" 2>&1 || { grep -m3 -A5 '^error' "$log"; exit 1; }; tail -1 "$log"
set -eo pipefail
export CARGO_BUILD_JOBS=4
for t in runtime_init_contracts file_persistence_contracts save_format_contract save_slot_recovery_contracts content_saved_package_admission_contracts; do
 ctest --test-dir out/linux-x64 --no-tests=error -R "^$t$"
done | tee out/linux-x64/Testing/HP2/plan-baseline/Artifacts/hp1-cache-regression.log
set -eo pipefail
CARGO_BUILD_JOBS=3 ctest --test-dir out/hp1-linux-x64 --no-tests=error -R '^hp1_class_bind$' | tee out/hp1-linux-x64/Testing/HP2/plan-baseline/Artifacts/class-cache.log
d=out/hp1-linux-x64/Testing/HP2/hp1_save_roundtrip/Artifacts; export HP2_ARTIFACT_DIR="$PWD/$d"; PYTHONPATH=Tests python3 -B - <<'PY'
import os,tempfile,subprocess
from pathlib import Path
w=Path(tempfile.mkdtemp(prefix="cache-probe-",dir=os.environ["HP2_ARTIFACT_DIR"]))
s=w/"data/harry-potter-1/User/Save"
(s/"cache").mkdir(parents=True)
(s/"cache/sentinel.txt").write_bytes(b"cache")
(s/"Test_pa.usa").write_bytes(b"slot")
env=dict(os.environ, HOME=str(w), XDG_DATA_HOME=str(w/"data"), HP2_BACKGROUND="1", HP2_ARTIFACT_DIR=str(w),HP2_CRASH_LOG_DIR=str(w/"Logs"))
with (w/"game.log").open("wb") as log:
 result=subprocess.run([Path("out/hp1-reference/release/hp2_game_rust").resolve(),"Lev_Tut1",f"-datadir={Path('HarryPotter1/Unreal').resolve()}","-nosound","-window","-testticks=3","-log"],cwd=w,env=env,stdout=log,stderr=subprocess.STDOUT,timeout=60)
print(w,result.returncode,[str(p.relative_to(s)) for p in s.rglob("*")])
PY
set -eo pipefail
for t in hp1_save_roundtrip hp1_save_isolation hp1_new_game; do
ctest --test-dir out/hp1-linux-x64 --no-tests=error -R "^$t$"
done | tee out/hp1-linux-x64/Testing/HP2/plan-baseline/Artifacts/cache-suite.log
export CARGO_TARGET_DIR="$PWD/out/hp1-reference"; log=out/hp1-contracts/Testing/HP2/hp1_smoke/Artifacts/bootstrap-cache-build.log; cargo build --release --locked --offline -p hp2-game --no-default-features --features hp1-reference -j 6 >"$log" 2>&1 || { grep -m3 -A5 '^error' "$log"; exit 1; }; tail -1 "$log"
ctest --test-dir out/linux-x64 --no-tests=error -R '^paths_bootstrap_contracts$'
sha256sum out/hp1-reference/release/hp2_game_rust
set -eo pipefail
for t in hp1_save_roundtrip hp1_save_isolation hp1_new_game; do
ctest --test-dir out/hp1-linux-x64 --no-tests=error -R "^$t$"
done | tee out/hp1-linux-x64/Testing/HP2/plan-baseline/Artifacts/bootstrap-suite.log
```

## Bootstrap and world verification

Final cache-isolation player SHA-256
197dbc25c0b26b4e5b20937f4c1f507b78fc4b6275508694c990148f523babdf.
hp1_save_roundtrip passed in 26.65 s including sentinel retention and
four cold processes. hp1_save_isolation passed in 6.02 s. The shared
dialogue checks, opening autosave and subsequent menu resume passed in
hp1_new_game in 256.83 s. See plan-baseline/Artifacts/bootstrap-suite.log.
This establishes that the HP1 opening and restore run without any
persistent actor cache. Compatibility with original Windows worlds and
inter-level progress is still open.

## Spell lesson probes

The US Lev2_Inc_A script reached SpellLearning and showed a template.
A stationary hold moved from Draw to Judge, emitted spell_trace_incorrect
and played teacher feedback. Absolute viewport pointer motion during the
hold also produced a rejection. Blue tip positions in the offscreen
captures stayed near (484,410). Relative MouseX and MouseY events from
the stock bindings moved the wand, with positive Y moving up. All
captures and local probes reside under hp1_spell/Artifacts. Negative
feedback and the script warnings for unavailable CutIdle and Idle
states are retained. No gameplay state was injected.

```sh
d=out/hp1-linux-x64/Testing/HP2/hp1_spell/Artifacts; export HP2_ARTIFACT_DIR="$PWD/$d"; PYTHONPATH=Tests python3 -B - <<'PY'
from pathlib import Path
from Hp1Menu import run
run(Path("out/hp1-reference/release/hp2_game_rust").resolve(),Path("HarryPotter1/Unreal").resolve(),"Lev2_Inc_A","tick 0.05\nidle 470\n",450,audio=True)
PY
d=out/hp1-linux-x64/Testing/HP2/hp1_spell/Artifacts; export HP2_ARTIFACT_DIR="$PWD/$d"; PYTHONPATH=Tests python3 -B - <<'PY'
from pathlib import Path
from Hp1Menu import run
run(Path("out/hp1-reference/release/hp2_game_rust").resolve(),Path("HarryPotter1/Unreal").resolve(),"Lev2_Inc_A","tick 0.05\nidle 480\nmouse 472 424\nhold LeftMouse 30\nidle 220\n",700,audio=True,checkpoints=[140,305,399,435,460,480,490,511,520,540,560,580,600,630,655,680,699])
PY
python3 - <<'PY'
import json
p=json.load(open('out/hp1-linux-x64/Testing/HP2/hp1_spell/Artifacts/Lev2_Inc_A-gj3nvrcv/flight.json'))['checkpoints']
for c in p:
 print(c['tick'],[(a['id'].split('.')[-1],a['state']) for a in c['actors']['value'] if a['class']=='HarryPotter.Harry' or 'SpellLearnTrigger' in a['id'] or 'SpellBlackboard' in a['id']])
PY
grep -E '^<HP1_LAYER2> AllDialog|^Playing sound spell|[Ss]core|[Jj]udge|[Gg]rade' out/hp1-linux-x64/Testing/HP2/hp1_spell/Artifacts/Lev2_Inc_A-gj3nvrcv/menu.log|grep -v Destroying|tail -18|cut -c1-85
d=out/hp1-linux-x64/Testing/HP2/hp1_spell/Artifacts; export HP2_ARTIFACT_DIR="$PWD/$d"; export HP2_CAPTURE_FRAMES=$(mktemp -d "$HP2_ARTIFACT_DIR/stroke-XXXXXX"); echo "$HP2_CAPTURE_FRAMES"
export HP2_CAPTURE_FRAME_INDICES=480,485,496,505,520,540,560
PYTHONPATH=Tests python3 -B - <<'PY'
from pathlib import Path
import Hp1Menu as ui
from InputScriptSmoke import parse_fixture
ui.run(Path("out/hp1-reference/release/hp2_game_rust").resolve(),Path("HarryPotter1/Unreal").resolve(),"Lev2_Inc_A","tick 0.05\nidle 480\naxis MouseX 30\nidle 9\naxis MouseY 30\nidle 12\naxis MouseX -80\nidle 12\naxis MouseY -80\nidle 130\n",570,audio=True,checkpoints=[399,480,500,520,540,550,560])
PY
python3 -B - <<'PY'
from PIL import Image
from pathlib import Path
for p in sorted(Path("out/hp1-linux-x64/Testing/HP2/hp1_spell/Artifacts/stroke-fRr1hn").glob("frame*.png")):
 im=Image.open(p)
 b=[(i%im.width,i//im.width) for i,(r,g,v,*_) in enumerate(im.get_flattened_data()) if v>135 and r<70 and g<85 and 100<i%im.width<890 and 50<i//im.width<700]
 if b: print(p.name,len(b),tuple(round(sum(t)/len(b),2) for t in zip(*b)),min(b),max(b))
PY
```

## First lesson and auxiliary packages

Tests/Hp1Menu.py initially unpacked a three-field axis event as a two-field button
after completing the stationary control. Reading the first two fields for dispatch
fixed the fixture. hp1_spell_lesson passed in 169.01 s. The trace scored 76 against
a threshold of 50 in the probe. This checks the first round only.

The package layout helper in crates/hp2-engine/src/script_layout.rs and the inventory
in crates/hp2-engine/tests/hp1_native_inventory.rs now also cover the five classes
from HPPuzzle, HPSounds and UnrealShare. Tests/Hp1ClassLayout.py checks their parents.
hp1_auxiliary_class_bind passed in 32.61 s, hp1_map_class_bind in 26.57 s and
hp1_rust_package_audit in 7.78 s. The editor gap remains.
Build/CMake/HP2Targets.cmake registers the new cases.

```sh
set -eo pipefail
cmake -S . -B out/hp1-linux-x64 >out/hp1-linux-x64/Testing/HP2/plan-baseline/Artifacts/menu-configure.log 2>&1
ctest --test-dir out/hp1-linux-x64 --no-tests=error -R '^hp1_spell_lesson$' | tee out/hp1-linux-x64/Testing/HP2/plan-baseline/Artifacts/lesson-fixed.log
set -eo pipefail
cmake -S . -B out/hp1-linux-x64 >out/hp1-linux-x64/Testing/HP2/plan-baseline/Artifacts/menu-configure.log 2>&1
export CARGO_BUILD_JOBS=3
for t in hp1_auxiliary_class_bind hp1_map_class_bind; do
 ctest --test-dir out/hp1-linux-x64 --no-tests=error -R "^$t$"
done | tee out/hp1-linux-x64/Testing/HP2/plan-baseline/Artifacts/extra-bind.log
```

## Gameplay profiling, Linux X11 data-hp1

Windowed Lev3_DungeonB at 1280×720, AMD Radeon RX 5600M via RADV, audio disabled.
Unfocused interactive execution yielded 9.86 FPS under the launcher's 10 FPS
background cap even with an unlimited INI. A fixed delta bypasses this focus cap
for throughput measurements. The 320-frame unprofiled probe gave 111.95 FPS and
38.88 FPS for the slowest one percent. These are callback intervals, not scanout.
Tests/Hp1Display.py discards 60 callbacks, takes the reciprocal of mean interval
and the reciprocal of the mean of the slowest one percent rounded up.
GPU spans cover timestamped GPU work only.

```sh
d=out/hp1-linux-x64/Testing/HP2/hp1_smoke/Artifacts
w=$(mktemp -d "$PWD/$d/perf-XXXXXX"); echo "$w"
u="$w/Home/.local/share/harry-potter-1/User"; mkdir -p "$u"
cp HarryPotter1/Unreal/System/DefUser.ini "$u/User.ini"
cp HarryPotter1/Unreal/System/Default.ini "$u/HP.ini"
printf '\r\n[SDLDrv.SDLClient]\r\nWindowedViewportX=1280\r\nWindowedViewportY=720\r\n[WgpuDrv.WgpuRenderDevice]\r\nUseVSync=False\r\n' >>"$u/HP.ini"
sed -i '/^\[Engine.GameEngine\]/a FrameRateLimit=0' "$u/HP.ini"
bin="$PWD/out/hp1-reference/release/hp2_game_rust"; root="$PWD/HarryPotter1/Unreal"
cd "$w"
env -u WAYLAND_DISPLAY -u HP2_BACKGROUND HOME="$w/Home" XDG_DATA_HOME="$w/Home/.local/share" HP2_ARTIFACT_DIR="$w" HP2_CRASH_LOG_DIR="$w/Logs" HP2_NATIVE_PACING=1 HP2_FRAME_TIMING=1 HP2_GPU_TIMING=1 perf record -F 199 -e cpu-clock:u -o "$w/player.perf" -- "$bin" Lev3_DungeonB -datadir="$root" -window -nosound -testticks=720 -fixed-dt=0.016666667 -log >player.log 2>&1
perf report --stdio -i out/hp1-linux-x64/Testing/HP2/hp1_smoke/Artifacts/perf-mD0hgI/player.perf --time 7991.161,7998.232 --sort dso,symbol --percent-limit 0.7 --no-children >out/hp1-linux-x64/Testing/HP2/hp1_smoke/Artifacts/perf-mD0hgI/steady.txt; grep -E '^ +[0-9]' out/hp1-linux-x64/Testing/HP2/hp1_smoke/Artifacts/perf-mD0hgI/steady.txt|head -16|cut -c1-125
```

The same perf command ran before and after caching successful state-first lookups
in crates/hp2-core/src/core_access.rs and core_reflection.rs under hp1-reference.
Keys include the start structure and function name. Reflection invalidation and
shutdown clear the cache. The sampled function accounted for 6.88% before and
fell below the report threshold after. The local directories under hp1_smoke/Artifacts
are perf-mD0hgI and perf-25rLqC. Player SHA-256 changed from
197dbc25c0b26b4e5b20937f4c1f507b78fc4b6275508694c990148f523babdf
to efdb0712d020468fc00b95f5dd8fa7dd7995ef3c69620a0c6c1afb3ed4f0a545.

| 720 frames | FPS | 1% low | Median ms | p99 ms | SD ms | Median GPU ms |
|---|---:|---:|---:|---:|---:|---:|
| Before | 93.42 | 32.81 | 9.35 | 27.94 | 5.36 | 0.38944 |
| After | 92.31 | 43.29 | 9.78 | 21.68 | 2.93 | 0.38872 |

Average throughput did not improve. Two samples cannot establish a general pacing gain.

## Display and temporal baseline

```sh
set -eo pipefail
for t in hp1_widescreen_projection hp1_ui_alignment hp1_mouse_accuracy; do
env -u WAYLAND_DISPLAY ctest --test-dir out/hp1-linux-x64 --no-tests=error --output-on-failure -R "^$t$"
done | tee out/hp1-linux-x64/Testing/HP2/plan-baseline/Artifacts/display.log
export HP2_ARTIFACT_DIR="$PWD/out/hp1-linux-x64/Testing/HP2/hp1_wand/Artifacts"
PYTHONPATH=Tests python3 -B - <<'PY'
from Hp1Display import *
binary=Path('out/hp1-reference/release/hp2_game_rust').resolve()
root=Path('HarryPotter1/Unreal').resolve()
for r in [30,60,240]:
 step=1/r
 replay=f"tick {step}\nidle {r}\nhold Up {r}\nidle {r+6}\n"
 w,_=play(binary,root,'Lev3_DungeonB',(960,720),r*3+1,dt=step,rate=0,replay=replay,checkpoints=[r,2*r,3*r])
 for point in json.loads((w/"flight.json").read_bytes())["checkpoints"]:
  print(point['tick'],[a for a in point['actors']['value'] if a['class']=='HarryPotter.Harry'],flush=True)
PY
```

Tests/Hp1Display.py checked Hor+ at eight sizes in 29.68 s. Initial gameplay
captures were still fading. Centered UWindow content matched the 4:3 reference
at five ratios in hp1_ui_alignment (183.23 s). The mouse session ended by signal
143. A separate fixed-delta run remained in Splash and failed to reach Options at
960×720. Wall-clock menu qualification therefore retains normal launch pacing.
The variable-step movement probe showed several units of position drift between
30 and 240 Hz and a different residual velocity after release. It is a failing
independence baseline, even though each player exited normally.

## Widescreen and desktop results

Build/CMake/HP2Targets.cmake registers the data-hp1 contracts. Tests/Hp1Display.py
uses isolated HP.ini settings and the existing vertical FOV and console transforms.
crates/hp2-engine/src/platform_owner.rs and crates/hp2-game/src/main_loop_services.rs
select HP1 defaults only when no preference applies.

```sh
set -eo pipefail
for t in hp1_mouse_accuracy hp1_widescreen_projection; do
env -u WAYLAND_DISPLAY ctest --test-dir out/hp1-linux-x64 --no-tests=error --output-on-failure -R "^$t$"
done | tee out/hp1-linux-x64/Testing/HP2/plan-baseline/Artifacts/display-paced.log
export CARGO_TARGET_DIR="$PWD/out/hp1-reference"; log=out/hp1-contracts/Testing/HP2/hp1_smoke/Artifacts/timeline-build.log; cargo build --release --locked --offline -p hp2-game --no-default-features --features hp1-reference -j 6 >"$log" 2>&1 || { grep -m3 -A5 '^error' "$log"; exit 1; }; tail -1 "$log"
d=out/hp1-linux-x64/Testing/HP2/hp1_smoke/Artifacts
w=$(mktemp -d "$PWD/$d/perf-XXXXXX"); echo "$w"
u="$w/Home/.local/share/harry-potter-1/User"; mkdir -p "$u"
cp HarryPotter1/Unreal/System/DefUser.ini "$u/User.ini"
cp HarryPotter1/Unreal/System/Default.ini "$u/HP.ini"
bin="$PWD/out/hp1-reference/release/hp2_game_rust"; root="$PWD/HarryPotter1/Unreal"
cd "$w"
env -u WAYLAND_DISPLAY -u HP2_BACKGROUND HOME="$w/Home" XDG_DATA_HOME="$w/Home/.local/share" HP2_ARTIFACT_DIR="$w" HP2_CRASH_LOG_DIR="$w/Logs" HP2_STOCK_DISPLAY_TRACE=1 HP2_NATIVE_PACING=1 HP2_FRAME_TIMING=1 HP2_GPU_TIMING=1 "$bin" Lev3_DungeonB -datadir="$root" -hp1-timeline -nosound -testticks=30 -fixed-dt=0.016666667 -log >player.log 2>&1
xrandr --current |grep -E ' connected|\*'|head -6; grep -E 'StockDisplayProbe startup|SetSceneNode first call|WgpuDrv: frames |^<HP2_NATIVE_PACING> ' player.log|head -4
```

hp1_mouse_accuracy passed in 234.03 s. Centered clicks reached the stock Options
page at all five widths (960, 1280, 1152, 1680 and 2560 at height 720). This
qualifies menu input only. hp1_widescreen_projection passed in 25.59 s at those
sizes plus 1920×1080, 2560×1440 and 3840×2160. Inspected frame_000089.png
under hp1_widescreen_projection/Artifacts for 4:3, 16:9 and 21:9. Doorway
dimensions and HUD icon proportions stayed constant as the visible horizontal
area expanded. The largest mean channel difference from the 960×720 center
500×720 region across the equal-height series was under 0.002 on a byte scale.
Screenshots remain local. XWayland reported eDP-1 1920×1080 at 59.88 Hz.
The default startup selected borderless 1920×1080 with 106.2602 degrees
horizontal FOV, cap 59.876 and 30 successful presents (perf-vrvYJj).

## HP1 simulation and native pacing

crates/hp2-engine/src/core_owner.rs owns per-session time credit.
crates/hp2-engine/src/game_tick_owner.rs consumes it at 60 Hz, drawing on
the last step or drawing current state for a fractional interval. The
launcher opts interactive HP1 in and keeps existing replay and bounded tests
on their original paths unless -hp1-timeline is present. A mismatched replay
delta errors. A 165 Hz float interval undershot four ticks after eleven
frames, so credit within one millionth of a step snaps to the boundary.
No global time multiplier or actor interpolation was added.
Release binary SHA-256 7b9125d76a20903aa83d473ed0675658163a3bfc8771a9c6dfe092e3655a5202.

```sh
export CARGO_TARGET_DIR="$PWD/out/hp1-reference"; log=out/hp1-contracts/Testing/HP2/hp1_smoke/Artifacts/step-rounding-build.log; cargo build --release --locked --offline -p hp2-game --no-default-features --features hp1-reference -j 6 >"$log" 2>&1 || { grep -m3 -A5 '^error' "$log"; exit 1; }; tail -1 "$log"
cmake -S . -B out/hp1-linux-x64 -DHP1_TEST_HIGH_REFRESH=ON >out/hp1-linux-x64/Testing/HP2/plan-baseline/Artifacts/menu-configure.log 2>&1
set -o pipefail
failed=0
{ for t in hp1_frame_independence hp1_high_refresh hp1_gameplay_timing hp1_widescreen_projection hp1_wide_lesson; do
env -u WAYLAND_DISPLAY ctest --test-dir out/hp1-linux-x64 --no-tests=error --output-on-failure -R "^$t$" || failed=1
done; exit "$failed"; } | tee out/hp1-linux-x64/Testing/HP2/plan-baseline/Artifacts/temporal.log
```

hp1_frame_independence passed in 22.67 s. With identical 60 Hz Up input,
position, rotation, velocity and player state matched at 1, 2 and 3 simulation
seconds at all seven render rates. hp1_high_refresh passed in 44.08 s. It
checked applied targets and presentation modes on the AMD adapter, with
240 presented frames per case on Lev3_DungeonB at 1280×720 without sound.
See out/hp1-linux-x64/Testing/HP2/hp1_high_refresh/Artifacts/cadence.json.
The table uses 179 callback intervals after 60 warmup frames per run.
The low uses the two slowest intervals. Callback work includes driver waits.
Zero cap requests unlimited. The test supplies a host delta of 1/limit or
1/240 for uncapped runs to isolate the workload from focus throttling. These
are short samples with other build work in progress. No high-refresh display
was available. The 165 FPS case showed substantial pacing variance.

| Limit | Present | FPS | 1% low | Median ms | p99 ms | SD ms | Tick ms | GPU span ms |
|---:|---|---:|---:|---:|---:|---:|---:|---:|
| 30 | Immediate | 29.65 | 21.80 | 33.57 | 34.01 | 1.80 | 10.70 | 0.95 |
| 60 | Immediate | 59.33 | 58.82 | 16.85 | 16.90 | 0.03 | 7.87 | 0.39 |
| 90 | Immediate | 88.66 | 88.02 | 11.28 | 11.35 | 0.02 | 4.80 | 0.39 |
| 120 | Immediate | 117.68 | 116.46 | 8.50 | 8.56 | 0.02 | 4.28 | 0.39 |
| 144 | Immediate | 140.81 | 130.97 | 7.10 | 7.17 | 0.08 | 3.80 | 0.39 |
| 165 | Immediate | 148.41 | 46.00 | 6.21 | 14.47 | 2.08 | 4.12 | 0.39 |
| 240 | Immediate | 233.51 | 225.91 | 4.28 | 4.42 | 0.02 | 2.79 | 0.39 |
| 0 | Immediate | 293.57 | 221.20 | 3.16 | 4.51 | 0.48 | 3.09 | 0.39 |
| 0 | Fifo | 57.83 | 50.25 | 17.29 | 19.88 | 0.88 | 17.21 | 0.39 |

## Actor timing, HUD and first additional checks

hp1_gameplay_timing passed (56.00 s) with the complete reported pawn and
animation records equal at each second for four seconds on Lev3_DungeonB,
Lev_Tut2, Quid_HuffleA and Lev3_Lumos at 30, 60 and 240 Hz. The projection
contract with its center-image comparison passed in 25.78 s.
Tests/Hp1Menu.py verified a passing trace at 1366×768 and 1792×768 in
hp1_wide_lesson (178.08 s). Visual inspection found the width-based
lower-left label grew from 241×27 at 1024×768 to 323×36 and then clipped
at the bottom at 1792×768. The scene already had black regions in the
4:3 capture. No claim of world rendering parity follows.

crates/hp2-engine/src/game_draw_owner.rs now keeps the HP1 bitmap HUD text
scale proportional to the shorter 4:3 dimension while leaving screen anchors
and console scaling alone. The extended lesson contract checks the colored
label bounds, script state and grade with deterministic audio and a paced
0.05 s host delta. It passed in 29.92 s at all three widths with 241×27
bounds. The jump test used the stock RightMouse binding, then held Down
through a drop and blocking contact. It passed at all seven rates in 35.10 s.
Binary 1f703542b23cc6bf3bbb54a158ddf1ca2029d481f2e46697cde767e08f2e4ea7.

```sh
export HP2_ARTIFACT_DIR="$PWD/out/hp1-linux-x64/Testing/HP2/hp1_frame_independence/Artifacts"
PYTHONPATH=Tests python3 -B - <<'PY'
from Hp1Display import *
binary=Path('out/hp1-reference/release/hp2_game_rust').resolve()
root=Path('HarryPotter1/Unreal').resolve()
for r in [60]:
 step=1/r
 replay="tick 0.016666667\nidle 60\npress RightMouse\nidle 110\nhold Down 240\nidle 60\n"
 w,_=play(binary,root,'Lev3_DungeonB',(960,720),421,dt=step,rate=0,replay=replay,timeline=True,checkpoints=[60,66,75,90,120,180,240,300,360,420])
 for point in json.loads((w/"flight.json").read_bytes())["checkpoints"]:
  print(point['tick'],[(a['location'],a['velocity']) for a in point['actors']['value'] if a['class']=='HarryPotter.Harry'],flush=True)
PY
export CARGO_TARGET_DIR="$PWD/out/hp1-reference"; log=out/hp1-contracts/Testing/HP2/hp1_smoke/Artifacts/hud-height-build.log; cargo build --release --locked --offline -p hp2-game --no-default-features --features hp1-reference -j 6 >"$log" 2>&1 || { grep -m3 -A5 '^error' "$log"; exit 1; }; tail -1 "$log"
cmake -S . -B out/hp1-linux-x64 -DHP1_TEST_HIGH_REFRESH=ON >out/hp1-linux-x64/Testing/HP2/plan-baseline/Artifacts/menu-configure.log 2>&1
set -o pipefail
failed=0
{ for t in hp1_save_timing hp1_audio_timing hp1_wide_lesson hp1_jump_timing; do
env -u WAYLAND_DISPLAY ctest --test-dir out/hp1-linux-x64 --no-tests=error --output-on-failure -R "^$t$" || failed=1
done; exit "$failed"; } | tee out/hp1-linux-x64/Testing/HP2/plan-baseline/Artifacts/timing-extra.log
set -eo pipefail
export CARGO_BUILD_JOBS=3
for t in display_fullscreen_mouse display_options_contracts engine_settings_config engine_settings_policy modern_camera_visual_options_contracts actor_script_vm_native_owner_contracts oracle_global_tick_harness_contracts; do
ctest --test-dir out/linux-x64 --no-tests=error -R "^$t$"
done | tee out/hp1-linux-x64/Testing/HP2/plan-baseline/Artifacts/display-regression.log
```

All seven HP2 data-none checks in display-regression.log passed. They do not
provide HP2 retail evidence. The new hp1_save_timing comparison failed at
BroomHarry0.rotation after load. hp1_audio_timing first measured 263510
nonzero frames at 60 Hz and 262775 at 30 Hz, one simulation tick apart.
The first catch-up audio implementation failed to compile with E0282 on
an unnecessary pointer cast. Removing the cast allowed the build. Using
the pawn as listener reduced the discrepancy to 192 samples (263318),
still a failure. The first invocation put env options after assignments
and did not start CTest. The corrected command stopped on the timing failure.

```sh
export CARGO_TARGET_DIR="$PWD/out/hp1-reference"; log=out/hp1-contracts/Testing/HP2/hp1_smoke/Artifacts/audio-sync-build.log; cargo build --release --locked --offline -p hp2-game --no-default-features --features hp1-reference -j 6 >"$log" 2>&1 || { grep -m3 -A5 '^error' "$log"; exit 1; }; tail -1 "$log"
set -eo pipefail
for t in hp1_audio_timing hp1_level_audio hp1_save_roundtrip; do
env -u WAYLAND_DISPLAY HP1_POSSESSION_TRACE=1 ctest --test-dir out/hp1-linux-x64 --no-tests=error --output-on-failure -R "^$t$"
done | tee out/hp1-linux-x64/Testing/HP2/plan-baseline/Artifacts/audio-step.log
export HP2_ARTIFACT_DIR="$PWD/out/hp1-linux-x64/Testing/HP2/hp1_save_timing/Artifacts"
env -u WAYLAND_DISPLAY HP1_POSSESSION_TRACE=1 PYTHONPATH=Tests python3 -B - <<'PY'
import Hp1Menu as ui
from pathlib import Path
script = "tick 0.016666667\nidle 60\nhold A 105\nidle 14\npress F5\nidle 101\npress F9\nidle 120\n"
work,text=ui.run(Path('out/hp1-reference/release/hp2_game_rust').resolve(),Path('HarryPotter1/Unreal').resolve(),"Lev_Tut2",script,390,audio=True,checkpoints=[180,181,282,283,284,285,374],render_rate=60,bindings=("F5=SAVEGAME 0","F9=LOADGAME 0"),progress_frames=6)
for l in text.splitlines():
 if l.startswith("<HP1_POSSESS>"):print(l)
import json
for point in json.loads((work/"flight.json").read_bytes())["checkpoints"]:
 print(point["tick"],[a["rotation"] for a in point["actors"]["value"] if a["id"].endswith("BroomHarry0")])
PY
PYTHONPATH=Build python3 -B - <<'PY'
from package79_reference import PackageReader
from pathlib import Path
import struct
p=next(Path('out/hp1-linux-x64/Testing/HP2/hp1_save_timing/Artifacts/Lev_Tut2-xml_3y1a').rglob("Save0.usa"))
d=p.read_bytes()
pkg=PackageReader(p.name,d).read()
a=next(e for e in pkg['exports'] if e["object_path"].endswith("BroomHarry0"))
print(a.keys())
for roll in [65534,0]:
 print(roll,d.find(struct.pack("<iii",0,70296,roll)))
PY
```

The BroomHarry0 export in the first failed save spans 49302..54936.
Rotation at byte 54310 had roll 65534, ViewRotation at 53467 had roll 0.
A temporary trace showed roll 0 on entry and exit of Possess. No save was repaired.

## Script clock and restored world

crates/hp2-engine/src/level_player_owner.rs records the returned actor's
roll around Game.Login only when the reference trace is enabled. The saved
65534 was present before login and 0 afterward. Tests/Hp1Menu.py now
checks both observations exactly as well as the resulting position, pitch,
yaw, velocity and state. The original save round trip is unchanged.

```sh
export CARGO_TARGET_DIR="$PWD/out/hp1-reference"; log=out/hp1-contracts/Testing/HP2/hp1_smoke/Artifacts/audio-listener-build.log; cargo build --release --locked --offline -p hp2-game --no-default-features --features hp1-reference -j 6 >"$log" 2>&1 || { grep -m3 -A5 '^error' "$log"; exit 1; }; tail -1 "$log"
export HP2_ARTIFACT_DIR="$PWD/out/hp1-linux-x64/Testing/HP2/hp1_save_timing/Artifacts"
env -u WAYLAND_DISPLAY HP1_POSSESSION_TRACE=1 PYTHONPATH=Tests python3 -B - <<'PY'
import Hp1Menu as ui
from pathlib import Path
script = "tick 0.016666667\nidle 60\nhold A 105\nidle 14\npress F5\nidle 101\npress F9\nidle 120\n"
work,text=ui.run(Path('out/hp1-reference/release/hp2_game_rust').resolve(),Path('HarryPotter1/Unreal').resolve(),"Lev_Tut2",script,390,audio=True,checkpoints=[180,181,282,283,284,285,374],render_rate=60,bindings=("F5=SAVEGAME 0","F9=LOADGAME 0"),progress_frames=6)
for l in text.splitlines():
 if l.startswith("<HP1_POSSESS>"):print(l)
import json
for point in json.loads((work/"flight.json").read_bytes())["checkpoints"]:
 print(point["tick"],[a["rotation"] for a in point["actors"]["value"] if a["id"].endswith("BroomHarry0")])
PY
set -eo pipefail
for t in hp1_audio_timing hp1_level_audio hp1_save_roundtrip; do
env -u WAYLAND_DISPLAY HP1_POSSESSION_TRACE=1 ctest --test-dir out/hp1-linux-x64 --no-tests=error --output-on-failure -R "^$t$"
done | tee out/hp1-linux-x64/Testing/HP2/plan-baseline/Artifacts/audio-listener.log
cmake -S . -B out/hp1-linux-x64 -DHP1_TEST_HIGH_REFRESH=ON >out/hp1-linux-x64/Testing/HP2/plan-baseline/Artifacts/menu-configure.log 2>&1
set -o pipefail
failed=0
{ for t in hp1_save_timing hp1_lesson_timing; do
env -u WAYLAND_DISPLAY ctest --test-dir out/hp1-linux-x64 --no-tests=error --output-on-failure -R "^$t$" || failed=1
done; exit "$failed"; } | tee out/hp1-linux-x64/Testing/HP2/plan-baseline/Artifacts/save-lesson.log
export HP2_ARTIFACT_DIR="$PWD/out/hp1-linux-x64/Testing/HP2/hp1_save_timing/Artifacts"
env -u WAYLAND_DISPLAY HP1_POSSESSION_TRACE=1 PYTHONPATH=Tests python3 -B - <<'PY'
import Hp1Menu as ui
from pathlib import Path
script = "tick 0.016666667\nidle 60\nhold A 105\nidle 14\npress F5\nidle 101\npress F9\nidle 120\n"
work,text=ui.run(Path('out/hp1-reference/release/hp2_game_rust').resolve(),Path('HarryPotter1/Unreal').resolve(),"Lev_Tut2",script,1560,audio=True,checkpoints=[720,1128,1136,1496],render_rate=240,bindings=("F5=SAVEGAME 0","F9=LOADGAME 0"),progress_frames=6)
for l in text.splitlines():
 if l.startswith("<HP1_POSSESS>"):print(l)
import json
for point in json.loads((work/"flight.json").read_bytes())["checkpoints"]:
 print(point["tick"],[a["rotation"] for a in point["actors"]["value"] if a["id"].endswith("BroomHarry0")])
PY
```

On 71ee956daf906df5d5fa0f2d66ba848ff8aa2f1d50f4fb6cf2af6d19981581b2,
using the script camera on catch-up audio ticks fixed hp1_audio_timing
(19.74 s). Identical dialogue and music selection and 263510 nonzero
frames at all three rates. hp1_level_audio and hp1_save_roundtrip passed
in 13.95 and 21.85 s. hp1_lesson_timing passed in 110.41 s at 60, 30 and
240 Hz with the same first-round drawing path, six checkpoints and correct
feedback. hp1_save_timing failed comparing 30 to 60 Hz despite each
individual restore succeeding. BroomHud0 and StoryBookDialog0 differed in
transform and ActorShadow4 in position. The independent 240 Hz probe differed
only by ActorShadow4 position after load.

## Intermediate world rendering

The shadow actor reads a skeletal root position during render traversal.
Skipping that traversal at low frame rates changed world state.
crates/hp2-engine/src/game_tick_owner.rs now draws intermediate simulation
steps into the existing capture-only target in render_device_owner.rs.
This supersedes the intermediate camera-only audio path. A 30 Hz frame now
has one additional non-presented draw and both script and audio updates.
Tests/Hp1Display.py and Tests/Hp1Menu.py require the exact additional
offscreen count. The live count remains 240 presents per configuration.
render_actor_dynamic_owner.rs leaves the simulation's projected shadow in
place on extra presentations. audio_owner.rs also keeps its listener update
on the simulation clock.

```sh
export CARGO_TARGET_DIR="$PWD/out/hp1-reference"; log=out/hp1-contracts/Testing/HP2/hp1_smoke/Artifacts/simulation-draw-build.log; cargo build --release --locked --offline -p hp2-game --no-default-features --features hp1-reference -j 6 >"$log" 2>&1 || { grep -m3 -A5 '^error' "$log"; exit 1; }; tail -1 "$log"
set -o pipefail
failed=0
{ for t in hp1_save_timing hp1_high_refresh hp1_audio_timing hp1_frame_independence hp1_jump_timing hp1_gameplay_timing hp1_lesson_timing; do
env -u WAYLAND_DISPLAY ctest --test-dir out/hp1-linux-x64 --no-tests=error --output-on-failure -R "^$t$" || failed=1
done; exit "$failed"; } | tee out/hp1-linux-x64/Testing/HP2/plan-baseline/Artifacts/simulation-draw.log
```

Build 450f39c4bb3d5fb322a2087138f0b53342866d46463e14a04c0e143afa3bc878.
The first two rates in hp1_save_timing agreed over 516 actors at four
checkpoints. At 240 Hz one shadow still differed at the last checkpoint by
(−53, −22, 12) in units of 1/1024. The contract failed without a tolerance.
hp1_high_refresh passed in 42.37 s. See hp1_high_refresh/Artifacts/cadence-450f39c4.json.
The 30 Hz case had no usable GPU timestamp span. The separate offscreen
pass raised the median work per 30 Hz callback to 15.18 ms. Pacing differed
between samples, particularly at 165. The previous table is historical.
hp1_audio_timing passed in 20.09 s, hp1_frame_independence in 19.42 s and
hp1_jump_timing in 31.09 s.

| Limit | Present | FPS | 1% low | Median ms | p99 ms | SD ms | Tick ms | GPU span ms |
|---:|---|---:|---:|---:|---:|---:|---:|---:|
| 30 | Immediate | 29.71 | 29.29 | 33.59 | 34.12 | 0.14 | 15.18 | n/a |
| 60 | Immediate | 59.12 | 57.76 | 16.87 | 17.30 | 0.12 | 7.64 | 0.39 |
| 90 | Immediate | 88.66 | 87.30 | 11.28 | 11.35 | 0.03 | 6.74 | 0.67 |
| 120 | Immediate | 117.67 | 117.00 | 8.50 | 8.53 | 0.01 | 3.88 | 0.39 |
| 144 | Immediate | 140.36 | 122.13 | 7.10 | 8.16 | 0.17 | 3.92 | 0.39 |
| 165 | Immediate | 160.95 | 143.91 | 6.22 | 6.27 | 0.11 | 3.13 | 0.39 |
| 240 | Immediate | 232.77 | 221.11 | 4.28 | 4.50 | 0.04 | 2.75 | 0.39 |
| 0 | Immediate | 363.97 | 231.75 | 2.46 | 4.31 | 0.54 | 2.40 | 0.39 |
| 0 | Fifo | 57.12 | 48.75 | 17.45 | 20.03 | 0.79 | 17.38 | 0.39 |

## Pinpointing the post-load divergence

hp1_gameplay_timing and hp1_lesson_timing on 450f39c4 passed in 52.19 and
120.78 s. Five HP2 data-none replay, audio and skeletal checks passed.
A temporary draw-local allocation for newly created poses on 8847cbf7 left
the same last-checkpoint shadow discrepancy. Sampling completed unchanged
poses without repeating aux blends on b659165c also failed hp1_save_timing
in 23.21 s. Both experiments were removed. Per-step checkpoints showed
the first mismatch at step 350 after CutHarry0 changed from run to breath
at 348. The animation records themselves agreed. No threshold was added.

```sh
set -eo pipefail
export CARGO_BUILD_JOBS=3
for t in skeletal_owner actor_audio_contracts actor_audio_vm_native_owner_contracts replay_roundtrip stock_fps_replay_contracts; do
ctest --test-dir out/linux-x64 --no-tests=error -R "^$t$"
done | tee out/hp1-linux-x64/Testing/HP2/plan-baseline/Artifacts/pose-regression.log
export CARGO_TARGET_DIR="$PWD/out/hp1-reference"; log=out/hp1-contracts/Testing/HP2/hp1_smoke/Artifacts/presentation-pose-build.log; cargo build --release --locked --offline -p hp2-game --no-default-features --features hp1-reference -j 6 >"$log" 2>&1 || { grep -m3 -A5 '^error' "$log"; exit 1; }; tail -1 "$log"
export HP2_ARTIFACT_DIR="$PWD/out/hp1-linux-x64/Testing/HP2/hp1_save_timing/Artifacts"
env -u WAYLAND_DISPLAY HP1_POSSESSION_TRACE=1 PYTHONPATH=Tests python3 -B - <<'PY'
import Hp1Menu as ui
from pathlib import Path
script = "tick 0.016666667\nidle 60\nhold A 105\nidle 14\npress F5\nidle 101\npress F9\nidle 120\n"
work,text=ui.run(Path('out/hp1-reference/release/hp2_game_rust').resolve(),Path('HarryPotter1/Unreal').resolve(),"Lev_Tut2",script,1560,audio=True,checkpoints=[720,1128,1136,1496],render_rate=240,bindings=("F5=SAVEGAME 0","F9=LOADGAME 0"),progress_frames=6)
for l in text.splitlines():
 if l.startswith("<HP1_POSSESS>"):print(l)
import json
for point in json.loads((work/"flight.json").read_bytes())["checkpoints"]:
 print(point["tick"],[a["rotation"] for a in point["actors"]["value"] if a["id"].endswith("BroomHarry0")])
PY
export CARGO_TARGET_DIR="$PWD/out/hp1-reference"; log=out/hp1-contracts/Testing/HP2/hp1_smoke/Artifacts/sample-pose-build.log; cargo build --release --locked --offline -p hp2-game --no-default-features --features hp1-reference -j 6 >"$log" 2>&1 || { grep -m3 -A5 '^error' "$log"; exit 1; }; tail -1 "$log"
set -eo pipefail
for t in hp1_save_timing hp1_gameplay_timing; do
env -u WAYLAND_DISPLAY ctest --test-dir out/hp1-linux-x64 --no-tests=error --output-on-failure -R "^$t$"
done | tee out/hp1-linux-x64/Testing/HP2/plan-baseline/Artifacts/sample-pose.log
export HP2_ARTIFACT_DIR="$PWD/out/hp1-linux-x64/Testing/HP2/hp1_save_timing/Artifacts"
env -u WAYLAND_DISPLAY HP1_POSSESSION_TRACE=1 PYTHONPATH=Tests python3 -B - <<'PY'
import Hp1Menu as ui
from pathlib import Path
script = "tick 0.016666667\nidle 60\nhold A 105\nidle 14\npress F5\nidle 101\npress F9\nidle 120\n"
for r in (60,240):
 work,text=ui.run(Path('out/hp1-reference/release/hp2_game_rust').resolve(),Path('HarryPotter1/Unreal').resolve(),"Lev_Tut2",script,390*r//60,audio=True,checkpoints=[n*r//60 for n in range(284,379)],render_rate=r,bindings=("F5=SAVEGAME 0","F9=LOADGAME 0"),progress_frames=6)
PY
python3 - <<'PY'
from pathlib import Path
import json,collections
files=sorted(Path("out/hp1-linux-x64/Testing/HP2/hp1_save_timing/Artifacts").glob("*/flight.json"),key=lambda f:f.stat().st_mtime)[-2:]
a,b=[[{x["id"]:x for x in p["actors"]["value"]} for p in json.load(f.open())["checkpoints"]] for f in files]
was=None
for n,(x,y) in enumerate(zip(a,b),284):
 i="Save0.ActorShadow4"
 pair=x[i]['location'],y[i]['location']
 if pair!=was:print(n,pair)
 was=pair
PY
```

## Presentation pose isolation and final clock checks

crates/hp2-engine/src/render_actor_lod_provider.rs now copies the locked
skeletal cache entry for each actor first accessed by an extra presentation.
It checks the bounds against the next cache item and rebases both interior
array pointers. Simulation ticks retain the original entries. New poses
created during extra draws have the same lifetime as the temporary copies.
core_owner.rs holds the blocks and game_tick_owner.rs releases them on
return from the client call, including error returns. This prevents render
sampling from mutating in-place skeletal tween history between steps.

```sh
export CARGO_TARGET_DIR="$PWD/out/hp1-reference"; log=out/hp1-contracts/Testing/HP2/hp1_smoke/Artifacts/isolated-pose-build.log; cargo build --release --locked --offline -p hp2-game --no-default-features --features hp1-reference -j 6 >"$log" 2>&1 || { grep -m3 -A5 '^error' "$log"; exit 1; }; tail -1 "$log"
set -eo pipefail
for t in hp1_save_timing hp1_gameplay_timing; do
env -u WAYLAND_DISPLAY ctest --test-dir out/hp1-linux-x64 --no-tests=error --output-on-failure -R "^$t$"
done | tee out/hp1-linux-x64/Testing/HP2/plan-baseline/Artifacts/isolated-pose.log
set -o pipefail
failed=0
{ for t in hp1_high_refresh hp1_frame_independence hp1_jump_timing hp1_audio_timing hp1_lesson_timing hp1_smoke; do
env -u WAYLAND_DISPLAY ctest --test-dir out/hp1-linux-x64 --no-tests=error --output-on-failure -R "^$t$" || failed=1
done; exit "$failed"; } | tee out/hp1-linux-x64/Testing/HP2/plan-baseline/Artifacts/final-display.log
```

On 79d0563d6295ec521069abf690ac0b1aff26c3b6e926a50763eda0c4f1df53f7
hp1_save_timing passed (22.83 s), including every reported field for 516
actors at all four checkpoints at 30, 60 and 240 Hz. hp1_gameplay_timing
passed (47.62 s), hp1_high_refresh (42.10 s), hp1_frame_independence
(19.93 s), hp1_jump_timing (31.56 s), hp1_audio_timing (20.15 s),
hp1_lesson_timing (115.94 s) and hp1_smoke (40.85 s). This confirms the
three-map 120-frame smoke on this build. The earlier 41-map sweep remains
separate. A new hp1_smoke invocation recreates the artifact directory,
so the original profiling and desktop probe subdirectories there are no
longer available. The historical measurements and commands remain above.

Latest out/hp1-linux-x64/Testing/HP2/hp1_high_refresh/Artifacts/cadence.json using the same
short 720p fixed-delta workload. The 30 Hz case includes 240 additional
offscreen simulation draws and returned no GPU timestamp samples.

| Limit | Present | FPS | 1% low | Median ms | p99 ms | SD ms | Tick ms | GPU span ms |
|---:|---|---:|---:|---:|---:|---:|---:|---:|
| 30 | Immediate | 29.72 | 29.32 | 33.58 | 34.10 | 0.14 | 15.15 | n/a |
| 60 | Immediate | 59.22 | 57.26 | 16.85 | 17.41 | 0.10 | 7.92 | 0.39 |
| 90 | Immediate | 88.65 | 88.30 | 11.28 | 11.32 | 0.02 | 4.94 | 0.39 |
| 120 | Immediate | 117.67 | 115.90 | 8.49 | 8.56 | 0.02 | 4.23 | 0.39 |
| 144 | Immediate | 140.62 | 130.12 | 7.10 | 7.64 | 0.07 | 3.20 | 0.39 |
| 165 | Immediate | 161.39 | 160.04 | 6.19 | 6.25 | 0.03 | 3.29 | 0.39 |
| 240 | Immediate | 232.35 | 197.37 | 4.28 | 4.92 | 0.12 | 2.75 | 0.39 |
| 0 | Immediate | 359.83 | 255.51 | 2.53 | 3.83 | 0.51 | 2.45 | 0.39 |
| 0 | Fifo | 57.18 | 47.86 | 17.57 | 20.52 | 1.43 | 17.48 | 0.39 |

## Spell aim and dialogue-backed timing

The previous hp1_spell timing failed at step 85 on the current player.
Lev2_Inc_A plays a 10.03102 s introductory voice line. Both a stationary
control and a mouse press during it left the pawn in the script's None
state. The first probes, including one at original dimensions and pacing,
therefore did not exercise a projectile. An idle scan observed the transition
to SpellLearning and the blackboard between steps 260 and 265.
Tests/Hp1Menu.py retains the two original inputs and their checkpoints,
requires the timed audio and no cast during the introduction and verifies
both sides of the actual transition. It separately verifies free casting
in Lev3_DungeonB with the same inputs. This keeps the aiming and transient
actor requirements independently observable.

```sh
set -eo pipefail
for t in hp1_spell; do
env -u WAYLAND_DISPLAY ctest --test-dir out/hp1-linux-x64 --no-tests=error --output-on-failure -R "^$t$"
done | tee out/hp1-linux-x64/Testing/HP2/plan-baseline/Artifacts/spell-duration.log
export HP2_ARTIFACT_DIR="$PWD/out/hp1-linux-x64/Testing/HP2/hp1_spell/Artifacts"
PYTHONPATH=Tests python3 -B - <<'PY'
from Hp1Display import *
from Hp1Menu import run
binary=Path('out/hp1-reference/release/hp2_game_rust').resolve()
root=Path('HarryPotter1/Unreal').resolve()
for dx in (0,):
 script=f"tick 0.05\nidle 450\n"
 w,_=run(binary,root,'Lev2_Inc_A',script,420,size=(1024,768),audio=True,checkpoints=list(range(10,420,5)),drag=([(dx,0)] if dx else ()))
 last=None
 for p in json.loads((w/"flight.json").read_bytes())["checkpoints"]:
  a=[a for a in p["actors"]["value"] if a['class']=='HPBase.spellnone']
  cur=[q['state'] for q in p['actors']['value'] if q['class']=='HarryPotter.Harry']
  if last!=cur:print(p['tick'],cur)
  last=cur
PY
export HP2_ARTIFACT_DIR="$PWD/out/hp1-linux-x64/Testing/HP2/hp1_spell/Artifacts"
PYTHONPATH=Tests python3 -B - <<'PY'
from Hp1Display import *
from Hp1Menu import run
binary=Path('out/hp1-reference/release/hp2_game_rust').resolve()
root=Path('HarryPotter1/Unreal').resolve()
for dx in (0,100):
 script=f"tick 0.05\nidle 90\nhold LeftMouse 30\nidle 60\n"
 w,_=run(binary,root,'Lev3_DungeonB',script,150,size=(1024,768),audio=True,checkpoints=[85,105,*range(121,132),145],drag=([(dx,0)] if dx else ()))
 for p in json.loads((w/"flight.json").read_bytes())["checkpoints"]:
  a=[a for a in p["actors"]["value"] if "spell" in a["class"].lower() and a["state"]=="Flying"]
  print(dx,p['tick'],[q['state'] for q in p['actors']['value'] if q['class']=='HarryPotter.Harry'],[(q['class'],q['velocity']) for q in a])
PY
cmake -S . -B out/hp1-linux-x64 -DHP1_TEST_HIGH_REFRESH=ON >out/hp1-linux-x64/Testing/HP2/plan-baseline/Artifacts/menu-configure.log 2>&1
set -o pipefail
failed=0
{ for t in hp1_spell hp1_spell_projection; do
env -u WAYLAND_DISPLAY ctest --test-dir out/hp1-linux-x64 --no-tests=error --output-on-failure -R "^$t$" || failed=1
done; exit "$failed"; } | tee out/hp1-linux-x64/Testing/HP2/plan-baseline/Artifacts/spell-projection.log
```

hp1_spell passed in 15.66 s. hp1_spell_projection passed in 34.04 s.
At all five aspect ratios the game changed projectile velocity in response
to the axis input. Each trajectory matched the respective 4:3 actor records
for steps 123 through 127, including location, velocity and orientation.
The flying actor was gone at 128. This does not prove a learned spell
affected a target.

## Extended presentation run and regression commands

Build/run_wgpu_smoke.py and Build/CMake/HP2Targets.cmake add an optional
HP1 timeline sweep. It requests a fixed 1/120 s callback delta, 240
presents per map and the 60 Hz simulation. This tests frame counts,
admission and process behavior. It does not require the physical display
to run at 120 Hz. All five data-none tests below passed on out/linux-x64.
The independent offline replay tree uses the same release binary.

```sh
cmake -S . -B out/hp1-linux-x64 -DHP1_TEST_HIGH_REFRESH=ON >out/hp1-linux-x64/Testing/HP2/plan-baseline/Artifacts/menu-configure.log 2>&1
set -eo pipefail
for t in hp1_timeline_sweep; do
env -u WAYLAND_DISPLAY ctest --test-dir out/hp1-linux-x64 --no-tests=error --output-on-failure -R "^$t$"
done | tee out/hp1-linux-x64/Testing/HP2/plan-baseline/Artifacts/timeline-sweep.log
python3 - <<'PY'
from pathlib import Path
import json
reports=[json.loads(f.read_bytes()) for f in Path("out/hp1-linux-x64/Testing/HP2/hp1_timeline_sweep/Artifacts").glob("*/wgpu-smoke-report.json")]
bad=[(r["command"][1],r["reason_code"],r["data"]["frame_tally"]) for r in reports if r['status']!='pass' or r['data']['frame_tally']['presented']!=240]
print(len(reports),sum((r['data']['frame_tally'] or {}).get('presented',0) for r in reports),bad[:5])
PY
set -eo pipefail
export CARGO_BUILD_JOBS=3
for t in renderer_smoke_tool_contracts skeletal_owner render_console_contracts actor_audio_contracts save_format_contract; do
ctest --test-dir out/linux-x64 --no-tests=error -R "^$t$"
done | tee out/hp1-linux-x64/Testing/HP2/plan-baseline/Artifacts/presentation-regression.log
set -o pipefail
failed=0
{ for t in hp1_cutscene hp1_quidditch hp1_wand hp1_flight hp1_menu_input hp1_title; do
env -u WAYLAND_DISPLAY ctest --test-dir out/hp1-runtime --no-tests=error --output-on-failure -R "^$t$" || failed=1
done; exit "$failed"; } | tee out/hp1-linux-x64/Testing/HP2/plan-baseline/Artifacts/original-replays.log
export HP2_ARTIFACT_DIR="$PWD/out/hp1-linux-x64/Testing/HP2/hp1_cutscene/Artifacts"
PYTHONPATH=Tests python3 -B - <<'PY'
from Hp1Display import *
from Hp1Menu import run
binary=Path('out/hp1-reference/release/hp2_game_rust').resolve()
root=Path('HarryPotter1/Unreal').resolve()
for dx in (0,):
 script=f"tick 0.05\nidle 20\nhold LeftMouse 80\nidle 360\n"
 w,log=run(binary,root,'Lev3_Lumos',script,420,size=(1024,768),audio=True,checkpoints=list(range(10,420,5)),drag=([(dx,0)] if dx else ()))
 print([x for x in log.splitlines() if x.startswith('<HP1_LAYER2_PERIOD>')][:8]);last=None
 for p in json.loads((w/"flight.json").read_bytes())["checkpoints"]:
  a=[a for a in p["actors"]["value"] if a['class']=='HPBase.spellnone']
  cur=[q['state'] for q in p['actors']['value'] if q['id']=='Lev3_Lumos.Harry3']
  if last!=cur:print(p['tick'],cur)
  last=cur
PY
export HP2_ARTIFACT_DIR="$PWD/out/hp1-linux-x64/Testing/HP2/hp1_quidditch/Artifacts"
PYTHONPATH=Tests python3 -B - <<'PY'
from Hp1Display import *
from Hp1Menu import run
binary=Path('out/hp1-reference/release/hp2_game_rust').resolve()
root=Path('HarryPotter1/Unreal').resolve()
for dx in (0,):
 script=f"tick 0.05\nidle 20\nhold A 80\nidle 360\n"
 w,log=run(binary,root,'Quid_HuffleA',script,420,size=(1024,768),audio=True,checkpoints=list(range(10,420,5)),drag=([(dx,0)] if dx else ()))
 print([x for x in log.splitlines() if x.startswith('<HP1_LAYER2_PERIOD>')][:8]);last=None
 for p in json.loads((w/"flight.json").read_bytes())["checkpoints"]:
  a=[a for a in p["actors"]["value"] if a['class']=='HPBase.spellnone']
  cur=[q['state'] for q in p['actors']['value'] if q['id']=='Quid_HuffleA.BroomHarry0']
  if last!=cur:print(p['tick'],cur)
  last=cur
PY
```

hp1_timeline_sweep passed in 244.44 s on 79d0563d. All 41 per-map JSON
reports recorded exactly 240 presents with zero other outcomes (9840 total).
See out/hp1-linux-x64/Testing/HP2/hp1_timeline_sweep/Artifacts/wgpu-smoke-*/wgpu-smoke-report.json.
The launch used fixed deltas, a window and no sound. This is a boot sweep,
not a campaign playthrough or a sustained frame-rate measurement.

In the offline tree the original hp1_cutscene first failed at tick 100
and hp1_quidditch at 119. The old probes predated decoded clip durations.
hp1_wand, hp1_flight, hp1_menu_input and hp1_title passed. Tests/Hp1Menu.py
retains all original movement sample times, checks that the pawn holds
position during the timed pause, adds distinct positions after it and
compares the first two requested voice durations with the decoded samples.
The Lumos run resumes movement by 215 and the Quidditch path releases
control by 255. At 270 ticks hp1_quidditch passed but hp1_cutscene had
only played the first clip. Extending both through the measured 420-tick
interval verified both dialogue periods. Both then passed on out/hp1-runtime.
The primary Linux preset also passed hp1_cutscene (5.26 s), hp1_quidditch
(5.67 s) and hp1_spell (15.94 s).

```sh
set -o pipefail
failed=0
{ for t in hp1_cutscene hp1_quidditch; do
env -u WAYLAND_DISPLAY ctest --test-dir out/hp1-runtime --no-tests=error --output-on-failure -R "^$t$" || failed=1
done; exit "$failed"; } | tee out/hp1-linux-x64/Testing/HP2/plan-baseline/Artifacts/timed-handoffs.log
set -o pipefail
failed=0
{ for t in hp1_cutscene hp1_quidditch; do
env -u WAYLAND_DISPLAY ctest --test-dir out/hp1-runtime --no-tests=error --output-on-failure -R "^$t$" || failed=1
done; exit "$failed"; } | tee out/hp1-linux-x64/Testing/HP2/plan-baseline/Artifacts/timed-voices.log
set -eo pipefail
for t in hp1_cutscene hp1_quidditch hp1_spell; do
env -u WAYLAND_DISPLAY ctest --test-dir out/hp1-linux-x64 --no-tests=error --output-on-failure -R "^$t$"
done | tee out/hp1-linux-x64/Testing/HP2/plan-baseline/Artifacts/preset-voices.log
python3 -B out/hp1-linux-x64/Testing/HP2/plan-baseline/Artifacts/summary.py
git diff --check
git status --short -uall
```

## Named HP1 tests

110 of 118 data-hp1 tests have passing evidence across the recorded Linux
builds. This cumulative index includes the optional live audio and refresh
groups. The earlier machine-local index for both games is
out/hp1-linux-x64/Testing/HP2/plan-baseline/Artifacts/test-results.tsv.
Later entries use the named logs below. Full layout still stops at an IpDrv
binding. The five-width lesson passed after the effect fix.
All gates retain their original acceptance levels.

| CTest name | Latest recorded outcome |
|---|---|
| `hp1_alohomora` | Passed |
| `hp1_alohomora_timing` | Passed |
| `hp1_audio` | Passed |
| `hp1_audio_sweep` | Passed |
| `hp1_audio_timing` | Passed |
| `hp1_auxiliary_class_bind` | Passed |
| `hp1_binding_reconciliation` | Passed |
| `hp1_capture` | Passed |
| `hp1_challenge_save` | Passed |
| `hp1_chest_collision` | Passed |
| `hp1_class_bind` | Passed |
| `hp1_climb` | Passed |
| `hp1_courtyard` | Passed |
| `hp1_cutscene` | Passed |
| `hp1_data_admission` | Passed |
| `hp1_desktop_sweep` | Passed |
| `hp1_editor_brush` | Passed |
| `hp1_extended_smoke` | Passed |
| `hp1_first_travel` | Passed |
| `hp1_flight` | Passed |
| `hp1_flipendo` | Passed from a new game into broom school, seven processes |
| `hp1_broom_school` | Passed all 82 hoops from a new game and entered Lev_Tut3 with 30 points |
| `hp1_school_books` | Passed from a new game to the second Lev_Tut3 book, ten processes and 85 points |
| `hp1_school_exit` | Passed from a new game through three books to Lev_Tut3b, twelve processes and 95 points |
| `hp1_lower_hall` | Passed from New Game to Lev2_HogFront, fourteen processes and 95 points |
| `hp1_grounds` | Passed from New Game through all three snail lanes and the next save, 95 points |
| `hp1_greenhouse` | Passed the pressure plate and transition into Lev2_Inc_A, sixteen processes and 95 points |
| `hp1_incendio` | Passed all four rounds and the first greenhouse book with 145 points in seventeen processes |
| `hp1_herbology` | Passed from New Game through three gnomes, a star and two Doxies to the third book in nineteen processes |
| `hp1_rain` | Passed from New Game through the tree and courtyard to Lev2_Inc_B with three stars and 145 points |
| `hp1_vines` | Passed from New Game through two more books, the double switches and a fifth star above the shaft |
| `hp1_fountain` | Passed from New Game through the sixth star, four paddles and return to the grounds with 155 points |
| `hp1_chase` | Passed from New Game through takeoff, chase win and transfer back to the grounds with 155 points |
| `hp1_forest` | Passed from New Game through the log, crab, stump climbs and first book in Lev2_Fire2 |
| `hp1_bridges` | Passed from New Game through the second forest book, rotating log and transfer to Lev2_fire1 |
| `hp1_fire_caves` | Passed from New Game through the first two books in Lev2_fire1 after the pillars, gate and river crossing |
| `hp1_fire_seeds` | Passed from New Game through the third and fourth books with three and twelve seeds in slot 0 |
| `hp1_cave_return` | Passed from New Game through the fifth book, final six pickups and travel to the first campaign match |
| `hp1_campaign_match` | Passed from New Game through the catch, win, travel to Lev3_Intro and return of control |
| `hp1_campaign_timing` | Passed from New Game, seven rates and five widths from the first campaign match slot |
| `hp1_lumos` | Passed from New Game through the staircase book, four Lumos rounds and transfer to Lev3_Lumos |
| `hp1_gargoyles` | Passed from New Game through three challenge books, death and recovery, then the Peeves win |
| `hp1_lumos_exit` | Passed from New Game through the fourth book, platform ride, award and travel to Lev3_Dungeon |
| `hp1_potions` | Passed from New Game through the classroom, trapdoor, both sides of the pit and the first ingredient |
| `hp1_stones` | Passed from New Game through two more dungeon books, collapsing floors and recovery after defeat |
| `hp1_bark` | Interrupted during New Game replay. Segment covered six gnomes, second ingredient, three levitations and transfer to Lev3_DungeonB |
| `hp1_wall` | Interrupted during New Game replay. Segment covered two more books, rotating platforms, two spells and the third star |
| `hp1_gallery` | Interrupted during New Game replay. Segment covered third ingredient, lift, death and recovery, then three light platforms |
| `hp1_dittany` | Interrupted during New Game replay. Segment covered fourth ingredient, return to the classroom and entry into Lev3_Troll |
| `hp1_troll` | Interrupted during New Game replay. Segment covered all nine running jumps and the save book before the bathroom |
| `hp1_second_match` | Interrupted during New Game replay. Segment covered bathroom victory, second campaign win and arrival in Lev4_Sneak |
| `hp1_sneak` | Interrupted in process 31 of 64. First 30 matched the hp1_stones run. No full verdict. |
| `hp1_campaign_resume` | Passed second_match to sneak, sneak to stacks, library to tower, tower to return_book and return_book to mirror. Requires an explicit checkpoint. |
| `hp1_library` | Passed 72 samples from the second cloak book to the third, with 14 spell targets and both save files checked. |
| `hp1_bookshelf` | Passed through the climb and lower gate from the second cloak book. Requires an explicit checkpoint. |
| `hp1_bookshelf_timing` | Passed at 30, 60 and 240 Hz with 43 equal-time samples. Requires the same checkpoint and HP1_TEST_HIGH_REFRESH. |
| `hp1_broom_aspect` | Passed the full flight at five widths through 32:9 after the first 21:9 audio divergence |
| `hp1_surface_lighting` | Passed both 4:3 and 21:9 after fixing black doors and floors on high detail surfaces |
| `hp1_broom_timing` | Passed at seven rates from 30 through 240 Hz with 21 state samples, 12 images, random trace and both save files |
| `hp1_frame_independence` | Passed |
| `hp1_full_layout` | Failed |
| `hp1_gameplay_timing` | Passed |
| `hp1_high_refresh` | Passed |
| `hp1_realtime_gameplay` | Passed on virtual 240 Hz Xwayland |
| `hp1_internet_link` | Passed |
| `hp1_jump_timing` | Passed |
| `hp1_layer2` | Passed |
| `hp1_lesson_target` | Passed |
| `hp1_lesson_timing` | Passed |
| `hp1_level_audio` | Passed |
| `hp1_live_audio` | Passed |
| `hp1_loader_manifest` | Passed |
| `hp1_map_class_bind` | Passed |
| `hp1_map_sweep` | Passed |
| `hp1_menu_input` | Passed |
| `hp1_mouse_accuracy` | Passed |
| `hp1_mover_resume` | Passed |
| `hp1_music` | Passed |
| `hp1_native_inventory` | Passed |
| `hp1_new_game` | Passed |
| `hp1_package_manifest` | Passed |
| `hp1_pawn_visibility` | Passed |
| `hp1_pickup` | Passed |
| `hp1_quidditch` | Passed |
| `hp1_match_aspect` | Passed |
| `hp1_match_outcome` | Passed |
| `hp1_match_timing` | Passed |
| `hp1_release_aim` | Passed |
| `hp1_render_rng` | Passed |
| `hp1_rust_package_audit` | Passed |
| `hp1_save_isolation` | Passed |
| `hp1_save_roundtrip` | Passed |
| `hp1_save_timing` | Passed |
| `hp1_savepoint` | Passed |
| `hp1_slot_metadata` | Passed |
| `hp1_slot_palette` | Passed |
| `hp1_smoke` | Passed |
| `hp1_spell` | Passed |
| `hp1_spell_inventory` | Passed |
| `hp1_spell_lesson` | Passed |
| `hp1_spell_projection` | Passed |
| `hp1_system_inventory` | Passed |
| `hp1_target_timing` | Passed |
| `hp1_texture_contract` | Passed |
| `hp1_dxt1_gpu` | Passed on Vulkan |
| `hp1_timeline_sweep` | Passed |
| `hp1_title` | Passed |
| `hp1_title_music` | Passed |
| `hp1_tutorial` | Passed |
| `hp1_udp_link` | Passed on host loopback |
| `hp1_ui_alignment` | Passed |
| `hp1_wand` | Passed |
| `hp1_wide_cutscene` | Passed |
| `hp1_wide_effects` | Passed |
| `hp1_wide_lesson` | Passed |
| `hp1_widescreen_projection` | Passed |
| `hp1_wingardium` | Passed at five widths |
| `hp1_wingardium_timing` | Passed |


## Remaining limits

The interpreter path requires a separately built reference executable.
The full native inventory, HP1 script export and accepted frozen AOT inputs
are unresolved. HP2 retail and prototype data are unavailable and the HP2
data-independent failures above remain open. The 59.88 Hz host cannot qualify
high-refresh scanout. No interpolated poses are implemented. The samples
cover specific gameplay transitions, Incendio and Alohomora lessons,
a live target, a locked door and untargeted wand trajectories. Other spells, extended Quidditch and
broom play, the full campaign, every UI and cinematic layout, original Windows
saves, live dialogue synchronization and sustained frame pacing on other
hardware remain unqualified. The reference profile remains experimental.

## Reconciliation of live bindings and package declarations

Linux x86_64, data-hp1 US, offline hp1-metadata. Changes in
Build/CMake/HP2Targets.cmake, crates/hp2-engine/tests/hp1_native_inventory.rs
and Tests/Hp1BindingReconciliation.py. Preserve the direct registration
census. Require the current fixture results and join by package and identity.
Compare class parents and function ordinals. Isolate each remaining System
script package in a fresh linker process and reject unexpected errors.

```sh
cmake -S . -B out/hp1-linux-x64 -DHP1_TEST_HIGH_REFRESH=ON >out/hp1-linux-x64/Testing/HP2/plan-baseline/Artifacts/menu-configure.log 2>&1
export CARGO_BUILD_JOBS=3
set -eo pipefail
for t in hp1_binding_reconciliation; do
env -u WAYLAND_DISPLAY ctest --test-dir out/hp1-linux-x64 --no-tests=error --output-on-failure -R "^$t$"
done | tee out/hp1-linux-x64/Testing/HP2/plan-baseline/Artifacts/reconciliation-final.log
```

All five tests passed including hp1_rust_package_audit, hp1_native_inventory,
hp1_map_class_bind, hp1_auxiliary_class_bind and hp1_binding_reconciliation
(116.76 s total). The initial probe used the same command with reconciliation.log.
See out/hp1-linux-x64/Testing/HP2/hp1_binding_reconciliation/Artifacts/bindings.tsv
and tmpmrg3k3n7/*.log. The linker bound 1162 classes and 314 native declarations.
This includes 26 classes without direct native registration and 12 native
declarations without an exact catalog name and ordinal match. Binding alone
does not establish call correctness.

| Package | First missing handler | Declarations in blocked package |
|---|---|---:|
| System/Editor.u | BrushBuilder.Poly4i | 25 |
| System/IpDrv.u | InternetLink.GetLastError | 27 |
| System/IpServer.u | UdpLink.ReadBinary | 2 |
| System/UBrowser.u | UdpLink.ReadBinary | 59 |
| System/UWeb.u | WebResponse.Subst | 16 |

The 129 rows identify their package blocker. Individual later declarations
may have additional problems. The remaining 25 exports from Textures/Editor.utx
retain their own identities outside the System script root. No exception
was added to hp1_full_layout. Its original failure remains open.

## Incendio lesson and live target

Linux x86_64, X11 host GPU, hp1-reference release interpreter, data-hp1
US, offline audio, fixed 0.05 s replay. Tests/Hp1Menu.py shares the
original gesture between the first-round controls and the extended test.
Build/CMake/HP2Targets.cmake registers the new contract and
Docs/BEHAVIOR_MATRIX.md records its scope. No production behavior changed
in this slice.

The exploratory runs under hp1_spell_lesson/Artifacts used the same
Lev2_Inc_A replay driver. A single gesture followed by idle timed out in
round two (cviopj0p). Two gestures reached round three (uknc16gj). A long
hold after the lesson exposed the pawn to an incoming spike (hba791s5).
The short cast (tpp4ve7j) reached the plant. These suffixes identify the
Lev2_Inc_A-* directories. The reproducible short cast is now in the test.

```sh
set -eo pipefail
for t in hp1_lesson_target; do
env -u WAYLAND_DISPLAY ctest --test-dir out/hp1-linux-x64 --no-tests=error --output-on-failure -R "^$t$"
done | tee out/hp1-linux-x64/Testing/HP2/plan-baseline/Artifacts/lesson-target.log
set -eo pipefail
for t in hp1_spell_lesson; do
env -u WAYLAND_DISPLAY ctest --test-dir out/hp1-linux-x64 --no-tests=error --output-on-failure -R "^$t$"
done | tee out/hp1-linux-x64/Testing/HP2/plan-baseline/Artifacts/lesson-regression.log
python3 -B out/hp1-linux-x64/Testing/HP2/plan-baseline/Artifacts/summary.py
git diff --check
```

hp1_lesson_target passed in 107.76 s. Each run used 2450 offscreen
draws at height 768 and widths 1024, 1366, 1229, 1792 and 2731.
The first two gestures passed and the third round timed out. The player
was walking by tick 2380. The cast spawned a flying HPBase.spellIncendio
with matching actor records at ticks 2394 and 2396. At 2398 and 2440
SpikyBush7 was absent and a Hub2.SpikyBushNoThorns occupied its location.
Control returned by 2440. See out/hp1-linux-x64/Testing/HP2/hp1_lesson_target/Artifacts/Lev2_Inc_A-*/flight.json
and menu.log. The original hp1_spell_lesson controls passed in 160.44 s.
This comparison fixes simulation time and varies viewport width. It gives
no evidence for a perfect grade or high-refresh timing of the final hit.

## Linux reference build and cinematic framing

The optional HP1_BUILD_REFERENCE_PLAYER switch in Build/CMake/HP2Targets.cmake
uses a separate Cargo target directory. Docs/OPERATIONS.md documents both
the external player and the CMake target. Neither changes HP2 builds or
installation. Native Linux x86_64, US data-hp1, X11, offline audio for
the cinematic. The new Tests/Hp1Menu.py case captures moving and stationary
cameras, letterbox animation and subtitle placement in Lev3_Lumos.

```sh
set -eo pipefail
b=out/hp1-managed
d="$b/Testing/HP2/plan-baseline/Artifacts"
mkdir -p "$d"
deps="$PWD/out/linux-x64/_deps"
flags=()
for f in zlib bzip2 xz libarchive corrosion; do flags+=("-DFETCHCONTENT_SOURCE_DIR_HP2_${f^^}=$deps/hp2_$f-src"); done
cmake --preset linux-x64 -B "$b" -DHP1_BUILD_REFERENCE_PLAYER=ON -DFETCHCONTENT_UPDATES_DISCONNECTED=ON "${flags[@]}" >"$d/configure.log" 2>&1 || { tail -15 "$d/configure.log"; exit 1; }
ctest --test-dir "$b" -N -R '^hp1_data_admission$' | tee "$d/prebuild.log"
CARGO_BUILD_JOBS=4 cmake --build "$b" --target hp1_reference_player >"$d/build.log" 2>&1 || { tail -20 "$d/build.log"; exit 1; }
tail -4 "$d/build.log"
cmake -S . -B "$b" >"$d/reconfigure.log" 2>&1
ctest --test-dir "$b" --no-tests=error -R '^hp1_data_admission$' --output-on-failure | tee "$d/admission.log"
set -eo pipefail
for t in hp1_wide_cutscene hp1_smoke; do
env -u WAYLAND_DISPLAY ctest --test-dir out/hp1-managed --no-tests=error --output-on-failure -R "^$t$"
done | tee out/hp1-managed/Testing/HP2/plan-baseline/Artifacts/managed-player.log
```

Before build there were zero matches for hp1_data_admission. The target
built in 108 s with warnings. Reconfiguration registered hp1_data_admission,
which passed in 0.46 s. At this point both independently built players had
SHA-256 79d0563d6295ec521069abf690ac0b1aff26c3b6e926a50763eda0c4f1df53f7.
hp1_wide_cutscene passed in 26.24 s with frame indices 10, 100, 230 and 265.
At height 720, widths 960, 1280, 1152, 1680 and 2560 kept the same central
view within the mean pixel tolerance. The centered subtitle band matched
exactly at 100 and cleared by 230. hp1_smoke passed in 41.06 s.
See out/hp1-managed/Testing/HP2/{hp1_wide_cutscene,hp1_smoke}/Artifacts.

## Combat timing first failure and recovery

Tests/Hp1Menu.py exercises two successful gestures, a timeout, the
cutscene, casting and retaliation at equal simulation times with 60 Hz
input. Build/CMake/HP2Targets.cmake registers hp1_target_timing.

```sh
cmake -S . -B out/hp1-linux-x64 -DHP1_TEST_HIGH_REFRESH=ON >out/hp1-linux-x64/Testing/HP2/plan-baseline/Artifacts/menu-configure.log 2>&1
set -eo pipefail
for t in hp1_target_timing; do
env -u WAYLAND_DISPLAY ctest --test-dir out/hp1-linux-x64 --no-tests=error --output-on-failure -R "^$t$"
done | tee out/hp1-linux-x64/Testing/HP2/plan-baseline/Artifacts/target-timing.log
b=out/hp1-managed
d="$b/Testing/HP2/plan-baseline/Artifacts"
CARGO_BUILD_JOBS=4 cmake --build "$b" --target hp1_reference_player >"$d/random-build.log" 2>&1 || { tail -20 "$d/random-build.log"; exit 1; }
tail -4 "$d/random-build.log"
export CARGO_BUILD_JOBS=3
set -eo pipefail
for t in rng_seed_contracts core_extended_rng_trace_contracts render_lumos_contracts render_console_contracts; do
env -u WAYLAND_DISPLAY ctest --test-dir out/linux-x64 --no-tests=error --output-on-failure -R "^$t$"
done | tee out/linux-x64/Testing/HP2/plan-baseline/Artifacts/render-rng-regression.log
b=out/hp1-managed
d="$b/Testing/HP2/plan-baseline/Artifacts"
CARGO_BUILD_JOBS=4 cmake --build "$b" --target hp1_reference_player >"$d/stats-build.log" 2>&1 || { tail -20 "$d/stats-build.log"; exit 1; }
tail -4 "$d/stats-build.log"
```

hp1_target_timing first failed in 357.63 s on the 240 Hz replay.
Under out/hp1-linux-x64/Testing/HP2/hp1_target_timing/Artifacts the
Lev2_Inc_A suffixes mdvn3hhc, 1ikurz8b and kb2znzmj identify the original
60, 30 and 240 runs. Actors matched at 30 and 60. At 240, eight spikes
and eight smoke actors appeared six simulation steps later. The first
actor mismatch was at 7182, with animation already differing at 1650.
The renderer random table consumed 256 gameplay draws per extra presentation.
After isolating this in render_owner.rs the two-second RNG counts at
60 and 240 were 52899 and 87923. Isolating counter averaging in
render_stats_owner.rs removed 34992 extra calls, leaving 52931 at 240.
The four HP2 data-none checks above all passed.

An external disk shutdown interrupted a diagnostic build. After remount
the source tree had all 87 paths previously indexed and both additional
renderer changes, with no residual instrumentation. The staged game data
passed the contract below. The original CD mount was unavailable on
resumption. No game data needed restaging.

```sh
ctest --test-dir out/hp1-managed -R '^hp1_package_manifest$' --no-tests=error --output-on-failure
```

## HP1 presentation clock and random draws

Work resumed on Linux x86_64 with the recovered US data-hp1 checkout.
The diagnostic was a temporary first-random-call backtrace during an extra
client draw. It was removed from rng_private.rs and game_tick_owner.rs
before verification. See out/hp1-linux-x64/Testing/HP2/hp1_target_timing/Artifacts/Lev2_Inc_A-9blnvt95/menu.log.
The first stack passed through Player PreRender and Spawn. The second
passed through particle bounding box evaluation and a zero-time emission.
The particle effect owner and particle_fx.rs now read the existing list
bounds on a presentation without a simulation step. game_draw_owner.rs
dispatches player PreRender on simulation steps. core_owner.rs exposes
the common presentation condition. Both changes retain ordinary HP2
calls and the normal HP1 draws at simulation boundaries.

The short probe is reproduced below from the repository root with X11
and offline audio. The managed Cargo target was rebuilt after each change. The shell
commands below printed a stale tail from random-build.log for the
later builds. Their exit status, executable hashes, and respective
stats-build.log, effect-build.log, interval-build.log and attachment-build.log
are the evidence for those builds.

```sh
b=out/hp1-managed
d="$b/Testing/HP2/plan-baseline/Artifacts"
CARGO_BUILD_JOBS=4 cmake --build "$b" --target hp1_reference_player >"$d/effect-build.log" 2>&1 || { tail -20 "$d/random-build.log"; exit 1; }
tail -4 "$d/random-build.log"
export HP2_ARTIFACT_DIR=$PWD/out/hp1-linux-x64/Testing/HP2/hp1_target_timing/Artifacts
env -u WAYLAND_DISPLAY PYTHONPATH=Tests python3 -B - <<'PY'
from Hp1Menu import *
script="tick 0.016666667\nidle 1443\nhold LeftMouse 228\nidle 1117\nhold LeftMouse 228\nidle 4144\nhold LeftMouse 15\nidle 450\n"
drag=[(x/3,y/3) for x,y in lesson_drag() for _ in range(3)]
for rate in [60,240]:
 os.environ["HP2_RNG_TRACE"]="rng.json"
 os.environ["HP2_RNG_TRACE_LIMIT"]="400"
 work,text=run(Path('out/hp1-managed/hp1-reference/release/hp2_game_rust').resolve(),Path('HarryPotter1/Unreal').resolve(),'Lev2_Inc_A',script,rate*2,audio=True,checkpoints=[rate//4,rate//2,rate,rate*3//2],drag=drag+[(0,0)]*(227-len(drag))+drag,size=(1024,768),render_rate=rate,timeout=420)
 print(json.loads((work/'rng.json').read_bytes())['call_count'])
 data=json.loads((work/'flight.json').read_bytes())['checkpoints']
 if rate==60:ref=data
 else:print([[k for k in x if x[k]!=y[k]] for x,y in zip(ref,data)])
PY
export HP2_ARTIFACT_DIR=$PWD/out/hp1-linux-x64/Testing/HP2/hp1_target_timing/Artifacts
env -u WAYLAND_DISPLAY PYTHONPATH=Tests python3 -B - <<'PY'
from Hp1Menu import *
script="tick 0.016666667\nidle 1443\nhold LeftMouse 228\nidle 1117\nhold LeftMouse 228\nidle 4144\nhold LeftMouse 15\nidle 450\n"
drag=[(x/3,y/3) for x,y in lesson_drag() for _ in range(3)]
for rate in [60,240]:
 os.environ["HP2_RNG_TRACE"]="rng.json"
 os.environ["HP2_RNG_TRACE_LIMIT"]="400"
 work,text=run(Path('out/hp1-managed/hp1-reference/release/hp2_game_rust').resolve(),Path('HarryPotter1/Unreal').resolve(),'Lev2_Inc_A',script,rate//6,audio=True,checkpoints=[i*rate//60 for i in range(1,10)],drag=drag+[(0,0)]*(227-len(drag))+drag,size=(1024,768),render_rate=rate,timeout=420)
 print(json.loads((work/'rng.json').read_bytes())['call_count'])
 data=json.loads((work/'flight.json').read_bytes())['checkpoints']
 if rate==60:ref=data
 else:print([[k for k in x if x[k]!=y[k]] for x,y in zip(ref,data)])
PY
b=out/hp1-managed
d="$b/Testing/HP2/plan-baseline/Artifacts"
CARGO_BUILD_JOBS=4 cmake --build "$b" --target hp1_reference_player >"$d/interval-build.log" 2>&1 || { tail -20 "$d/random-build.log"; exit 1; }
tail -4 "$d/random-build.log"
export HP2_ARTIFACT_DIR=$PWD/out/hp1-linux-x64/Testing/HP2/hp1_target_timing/Artifacts
# Repeat the two preceding Python probes on the interval build.
export CARGO_TARGET_DIR="$PWD/out/hp1-reference"; log=out/hp1-contracts/Testing/HP2/hp1_smoke/Artifacts/clock-build.log; cargo build --release --locked --offline -p hp2-game --no-default-features --features hp1-reference -j 6 >"$log" 2>&1 || { grep -m3 -A5 '^error' "$log"; exit 1; }; tail -1 "$log"
set -eo pipefail
for t in hp1_target_timing; do
env -u WAYLAND_DISPLAY ctest --test-dir out/hp1-managed --no-tests=error --output-on-failure -R "^$t$"
done | tee out/hp1-managed/Testing/HP2/plan-baseline/Artifacts/target-timing.log
set -eo pipefail
for t in hp1_frame_independence hp1_jump_timing hp1_gameplay_timing hp1_audio_timing hp1_save_timing; do
env -u WAYLAND_DISPLAY ctest --test-dir out/hp1-linux-x64 --no-tests=error --output-on-failure -R "^$t$"
done | tee out/hp1-linux-x64/Testing/HP2/plan-baseline/Artifacts/interval-regression.log
```

The first two-second run after isolating effects had 52899 vs 52886
calls (fv47jli_ and 5kgcrk3x). The ten-step run (41_1pq0s and 4rfkcvau)
located 30 shadow differences and one weapon difference at the first
step. In game_tick_owner.rs the 60 Hz accumulator now advances at the
start of an interval, carrying time already simulated as negative credit.
No callback simulates more than eight steps. The changed clock produced
12949 draws at both rates after ten steps (1ypj3sp3 and 0rpdowc4) and
52899 after 120 (7ixh026s and wl5wle27). One wand rotation differed on
the first step. The full 14-checkpoint hp1_target_timing passed in 355.54 s
on build 22dc8c7583c81ea98e6664b962314de4b562640558bad577af7dcd8eeb79a460,
including animation, audio and camera in addition to actor records.
The managed test retained the interval-player executable and three
replays in out/hp1-managed/Testing/HP2/hp1_target_timing/Artifacts.
The separate tree out/hp1-linux-x64 passed hp1_frame_independence,
hp1_jump_timing, hp1_gameplay_timing, hp1_audio_timing and hp1_save_timing.
See plan-baseline/Artifacts/interval-regression.log in that test tree.

The shared third-person draw uses a zero rotation to render the weapon
in attachment space. render_actor_sprite_owner.rs restores sprite
rotations in reverse order on extra HP1 draws. The ten-step probe then
matched actors, animation, camera and audio at all nine checkpoints
(tpwe8thz and 6nyua1f8). Some image hashes differed. The contract checks
world state and RNG independently of pixel parity.

```sh
b=out/hp1-managed
d="$b/Testing/HP2/plan-baseline/Artifacts"
CARGO_BUILD_JOBS=4 cmake --build "$b" --target hp1_reference_player >"$d/attachment-build.log" 2>&1 || { tail -20 "$d/random-build.log"; exit 1; }
tail -4 "$d/random-build.log"
export HP2_ARTIFACT_DIR=$PWD/out/hp1-linux-x64/Testing/HP2/hp1_target_timing/Artifacts
env -u WAYLAND_DISPLAY PYTHONPATH=Tests python3 -B - <<'PY'
from Hp1Menu import *
script="tick 0.016666667\nidle 1443\nhold LeftMouse 228\nidle 1117\nhold LeftMouse 228\nidle 4144\nhold LeftMouse 15\nidle 450\n"
drag=[(x/3,y/3) for x,y in lesson_drag() for _ in range(3)]
for rate in [60,240]:
 os.environ["HP2_RNG_TRACE"]="rng.json"
 os.environ["HP2_RNG_TRACE_LIMIT"]="400"
 work,text=run(Path('out/hp1-managed/hp1-reference/release/hp2_game_rust').resolve(),Path('HarryPotter1/Unreal').resolve(),'Lev2_Inc_A',script,rate//6,audio=True,checkpoints=[i*rate//60 for i in range(1,10)],drag=drag+[(0,0)]*(227-len(drag))+drag,size=(1024,768),render_rate=rate,timeout=420)
 print(json.loads((work/'rng.json').read_bytes())['call_count'])
 data=json.loads((work/'flight.json').read_bytes())['checkpoints']
 if rate==60:ref=data
 else:print([[k for k in x if x[k]!=y[k]] for x,y in zip(ref,data)])
PY
export CARGO_TARGET_DIR="$PWD/out/hp1-reference"; log=out/hp1-contracts/Testing/HP2/hp1_smoke/Artifacts/attachment-build.log; cargo build --release --locked --offline -p hp2-game --no-default-features --features hp1-reference -j 6 >"$log" 2>&1 || { grep -m3 -A5 '^error' "$log"; exit 1; }; tail -1 "$log"
cmake -S . -B out/hp1-linux-x64 -DHP1_TEST_HIGH_REFRESH=ON >out/hp1-linux-x64/Testing/HP2/plan-baseline/Artifacts/menu-configure.log 2>&1
set -eo pipefail
for t in hp1_render_rng hp1_target_timing; do
env -u WAYLAND_DISPLAY ctest --test-dir out/hp1-linux-x64 --no-tests=error --output-on-failure -R "^$t$"
done | tee out/hp1-linux-x64/Testing/HP2/plan-baseline/Artifacts/attachment-timing.log
```

The resulting managed and standalone player binaries both had SHA-256
4781447918dd7c402ba3d39ebdfb99d6d1646d8e0dcdeaa16efc41142ef93f12.
Tests/Hp1Menu.py and Build/CMake/HP2Targets.cmake add hp1_render_rng.
All seven rates passed in 33.66 s, matching the first 400 RNG values,
seed and 52899 total draws over 120 steps, plus actor, animation, audio
and camera records at shared sample times. The full RNG stream was not
recorded. See out/hp1-linux-x64/Testing/HP2/hp1_render_rng/Artifacts/*/rng.json.
Docs/ARCHITECTURE.md and Docs/BEHAVIOR_MATRIX.md record these boundaries.

## Final combat and presentation pass

The full hp1_target_timing test on 47814479 passed in 357.76 s after
restoring weapon rotations. CTest compared the 60, 30 and 240 Hz runs
at 14 shared times. Each run consumed the same 60 Hz replay over 7350
simulation steps. The 30 Hz case includes offscreen catch-up work.
The hit, replacement and subsequent player damage were observed.
The contract does not establish equal pixels or wall-clock delivery.
See out/hp1-linux-x64/Testing/HP2/plan-baseline/Artifacts/attachment-timing.log
and hp1_target_timing/Artifacts/Lev2_Inc_A-{z61ghz3i,6sepryl1,pkcwfu0i}.

```sh
cmake -S . -B out/hp1-managed -DHP1_TEST_HIGH_REFRESH=ON >out/hp1-managed/Testing/HP2/plan-baseline/Artifacts/presentation-configure.log 2>&1
set -eo pipefail
for t in hp1_timeline_sweep; do
env -u WAYLAND_DISPLAY ctest --test-dir out/hp1-managed --no-tests=error --output-on-failure -R "^$t$"
done | tee out/hp1-managed/Testing/HP2/plan-baseline/Artifacts/interval-maps.log
python3 - <<'PY'
from pathlib import Path
import json,collections
rows=[json.loads(f.read_bytes()) for f in Path("out/hp1-managed/Testing/HP2/hp1_timeline_sweep/Artifacts").glob("*/wgpu-smoke-report.json")]
print(len(rows),collections.Counter(r['status'] for r in rows),collections.Counter(r['data']['frame_tally']['presented'] for r in rows))
print(rows[0]['data']['frame_tally'])
PY
for b in out/hp1-linux-x64 out/hp1-managed out/linux-x64; do python3 -B Build/hp2_state.py --build-dir "$b" --check; done
```

The native X11 hp1_timeline_sweep passed in 261.58 s. The managed build
emitted 41 passing reports with 240 frames presented per map. All three
build state checks passed. Build/feature-gates.json records the new
evidence and retains experimental opt-in status. The remaining gate
objects compared equal to the baseline JSON.

## Linux regression checks after attachment isolation

```sh
set -eo pipefail
for t in hp1_frame_independence hp1_jump_timing hp1_gameplay_timing hp1_audio_timing hp1_save_timing hp1_lesson_timing hp1_spell_projection hp1_smoke; do
env -u WAYLAND_DISPLAY ctest --test-dir out/hp1-managed --no-tests=error --output-on-failure -R "^$t$"
done | tee out/hp1-managed/Testing/HP2/plan-baseline/Artifacts/attachment-regressions.log
b=out/linux-x64
d="$b/Testing/HP2/plan-baseline/Artifacts"
CARGO_BUILD_JOBS=3 cmake --build "$b" --target hp2_verification_binaries --parallel 1 >"$d/interval-hp2-build.log" 2>&1 || { tail -15 "$d/interval-hp2-build.log"|cut -c1-140; exit 1; }
tail -3 "$d/interval-hp2-build.log"
export CARGO_BUILD_JOBS=3
set -eo pipefail
for t in render_console_contracts render_lumos_contracts renderer_light_manager_contracts stock_render_scale_replay_contracts; do
env -u WAYLAND_DISPLAY ctest --test-dir out/linux-x64 --no-tests=error --output-on-failure -R "^$t$"
done | tee out/linux-x64/Testing/HP2/plan-baseline/Artifacts/interval-hp2-regression.log
```

On the final 47814479 managed player, hp1_frame_independence,
hp1_jump_timing, hp1_gameplay_timing, hp1_audio_timing, hp1_save_timing,
hp1_lesson_timing, hp1_spell_projection and hp1_smoke passed. See
out/hp1-managed/Testing/HP2/plan-baseline/Artifacts/attachment-regressions.log.
The HP2 Linux build of hp2_verification_binaries succeeded with warnings.
The named render_console_contracts, render_lumos_contracts,
renderer_light_manager_contracts and stock_render_scale_replay_contracts
passed under data-none. The HP2 build started during the interval work,
before the final HP1-only rotation restoration. See the interval-hp2-build.log
and interval-hp2-regression.log under out/linux-x64/Testing/HP2/plan-baseline/Artifacts.
This does not qualify the absent retail and prototype profiles.

## Pacing after the combat fixes

Linux X11, AMD Radeon RX 5600M (RADV NAVI10), data-hp1, 47814479,
Lev3_DungeonB, 1280×720. The 240-frame samples used a fixed host delta
and native pacing, discarding 60 warmup frames. Other builds and GPU tests
had finished. hp1_high_refresh passed in 42.29 s. Zero is uncapped.
The table reports callback throughput. The physical display was 59.88 Hz.
The 30 Hz case drew catch-up frames and had no GPU span samples.
See out/hp1-managed/Testing/HP2/hp1_high_refresh/Artifacts/cadence.json.

```sh
set -eo pipefail
for t in hp1_high_refresh; do
env -u WAYLAND_DISPLAY ctest --test-dir out/hp1-managed --no-tests=error --output-on-failure -R "^$t$"
done | tee out/hp1-managed/Testing/HP2/plan-baseline/Artifacts/attachment-refresh.log
python3 - <<'PY'
import json
rows=json.load(open('out/hp1-managed/Testing/HP2/hp1_high_refresh/Artifacts/cadence.json'))
print(rows[0]['adapter'])
for r in rows:
 print('|', r['limit'], '|',r['presentation'][0][1], '|', ' | '.join('n/a' if r[k] is None else f'{r[k]:.2f}' for k in ['fps','one_percent_low_fps','median_frame_ms','p99_frame_ms','frame_stdev_ms','median_tick_ms','median_gpu_span_ms']), '|')
PY
```

| Limit | Present | FPS | 1% low | Median ms | p99 ms | SD ms | Tick ms | GPU span ms |
|---:|---|---:|---:|---:|---:|---:|---:|---:|
| 30 | Immediate | 29.72 | 29.31 | 33.59 | 34.10 | 0.13 | 15.24 | n/a |
| 60 | Immediate | 59.21 | 57.91 | 16.85 | 17.24 | 0.09 | 8.11 | 0.39 |
| 90 | Immediate | 88.57 | 85.67 | 11.29 | 11.59 | 0.05 | 4.94 | 0.39 |
| 120 | Immediate | 117.70 | 117.15 | 8.50 | 8.53 | 0.02 | 4.04 | 0.39 |
| 144 | Immediate | 140.55 | 123.57 | 7.10 | 8.05 | 0.16 | 3.81 | 0.39 |
| 165 | Immediate | 161.40 | 155.48 | 6.18 | 6.26 | 0.04 | 3.34 | 0.39 |
| 240 | Immediate | 233.01 | 210.49 | 4.28 | 4.47 | 0.06 | 2.73 | 0.39 |
| 0 | Immediate | 355.43 | 247.00 | 2.53 | 4.04 | 0.56 | 2.47 | 0.39 |
| 0 | Fifo | 57.02 | 51.69 | 17.55 | 19.20 | 0.64 | 17.45 | 0.39 |

## Final Linux build, entry and viewport checks

```sh
b=out/linux-x64
d="$b/Testing/HP2/plan-baseline/Artifacts"
CARGO_BUILD_JOBS=3 cmake --build "$b" --target hp2_verification_binaries --parallel 1 >"$d/attachment-hp2-build.log" 2>&1 || { tail -15 "$d/attachment-hp2-build.log"|cut -c1-140; exit 1; }
tail -3 "$d/attachment-hp2-build.log"

set -eo pipefail
for t in hp1_extended_smoke hp1_widescreen_projection hp1_ui_alignment hp1_mouse_accuracy hp1_wide_cutscene hp1_lesson_target hp1_new_game hp1_tutorial; do
env -u WAYLAND_DISPLAY ctest --test-dir out/hp1-managed --no-tests=error --output-on-failure -R "^$t$"
done | tee out/hp1-managed/Testing/HP2/plan-baseline/Artifacts/presentation-final.log
python3 -B out/hp1-linux-x64/Testing/HP2/plan-baseline/Artifacts/summary.py
git diff --check
```

The final HP2 verification build passed, including UCC, importer and game.
See out/linux-x64/Testing/HP2/plan-baseline/Artifacts/attachment-hp2-build.log.
The managed 47814479 data-hp1 player passed all eight named tests above
including the seven-map smoke tier, the first menu selection through
hp1_new_game (258.59 s) and hp1_tutorial (92.82 s). See
out/hp1-managed/Testing/HP2/plan-baseline/Artifacts/presentation-final.log.
The 960, 1280 and 1680 pixel wide RGB captures at height 720 from
hp1_widescreen_projection/Artifacts/*/capture/frame_000089.png matched
the earlier screenshots in out/hp1-linux-x64 pixel for pixel. The largest
mean channel difference on the 500 by 720 center region across all five
widths was 0.00186 on a byte scale. The HP1 gate stays experimental.
The cumulative pass index combines earlier observations with these runs.

## Editor brush builders and full-layout blocker

Linux x86_64, US data-hp1, hp1-metadata and hp1-reference. The invariant is
that the HP2 registry stays unchanged. Only an HP1 owner registers the 13
Editor.BrushBuilder natives. The reference VM loads System/Editor.u by path,
checks its Build event signature and owns a synchronous geometry buffer per
builder. This covers headless polygon construction, without editor UI or CSG
insertion into a level.

Changes in crates/hp2-engine/src/{lib,core_owner,brush_builder}.rs,
crates/hp2-engine/tests/hp1_native_inventory.rs, Tests/Hp1BindingReconciliation.py,
Build/CMake/HP2Targets.cmake, Build/feature-gates.json and Docs/HP1_PORT_STATUS.md.

```sh
set -eo pipefail
export CARGO_BUILD_JOBS=4
ctest --test-dir out/hp1-linux-x64 -R '^hp1_full_layout$' --no-tests=error --output-on-failure | tee out/hp1-linux-x64/Testing/HP2/plan-baseline/Artifacts/brush-layout.log
cmake -S . -B out/hp1-linux-x64 -DHP1_TEST_HIGH_REFRESH=ON >out/hp1-linux-x64/Testing/HP2/plan-baseline/Artifacts/menu-configure.log 2>&1
export CARGO_BUILD_JOBS=4
set -eo pipefail
for t in hp1_binding_reconciliation; do
env -u WAYLAND_DISPLAY ctest --test-dir out/hp1-linux-x64 --no-tests=error --output-on-failure -R "^$t$"
done | tee out/hp1-linux-x64/Testing/HP2/plan-baseline/Artifacts/brush-reconciliation.log >/dev/null
export CARGO_BUILD_JOBS=4
ctest --test-dir out/hp1-linux-x64 -R '^hp1_editor_brush$' --no-tests=error --output-on-failure >out/hp1-linux-x64/Testing/HP2/plan-baseline/Artifacts/brush-event.log 2>&1
cmake -S . -B out/hp1-managed -DHP1_TEST_HIGH_REFRESH=ON >out/hp1-managed/Testing/HP2/plan-baseline/Artifacts/brush-configure.log 2>&1 &&
b=out/hp1-managed
d="$b/Testing/HP2/plan-baseline/Artifacts"
CARGO_BUILD_JOBS=4 cmake --build "$b" --target hp1_reference_player >"$d/brush-build.log" 2>&1 || { tail -20 "$d/brush-build.log"; exit 1; }
tail -4 "$d/brush-build.log"
set -eo pipefail
for t in hp1_smoke hp1_render_rng; do
env -u WAYLAND_DISPLAY ctest --test-dir out/hp1-managed --no-tests=error --output-on-failure -R "^$t$"
done | tee out/hp1-managed/Testing/HP2/plan-baseline/Artifacts/brush-regression.log
```

The full-layout run advanced from BrushBuilder.Poly4i to the unimplemented
InternetLink.GetLocalIP in hp1_full_layout/Artifacts/all-1.log. The isolated
IpDrv probe encounters GetLastError first. The other three isolated failures
are unchanged. The reconciliation run passed all five tests including its
four prerequisites. See hp1_binding_reconciliation/Artifacts/bindings.tsv
under out/hp1-linux-x64/Testing/HP2. It matches 1174 classes and 327 native
declarations against their package identities, parents or ordinals. Another
104 declarations are in blocked packages and 25 in Textures/Editor.utx are
outside the script root. These gaps remain unaccepted.

The first test build called the engine-private dot helper. The test now
computes normal lengths independently. All ten builders executed with their
retail defaults. All faces had positive area, unit normals and matching
vertices. The cube had eight vertices, six outward quads, three faces per
vertex and 393216 square units of surface. The area report halves the shared
FPoly cross-product sum. See hp1_editor_brush/Artifacts/geometry.tsv.

The managed reference player built with SHA-256
3e3d25cda15690d5550ed7ea0df80969a0872c14ea5b51db4224c36d08b78e4d.
Host X11 passed hp1_smoke and hp1_render_rng. See out/hp1-managed/Testing/HP2/
plan-baseline/Artifacts/brush-regression.log. The 41-map timing evidence
above belongs to the earlier build. HP2 and shipping AOT remain at the
qualification levels previously recorded.

## InternetLink address handlers

Linux x86_64, US data-hp1, hp1-metadata and hp1-reference. Only HP1 registers
the new natives. The engine reuses Core host identity and the existing FURL
parser. The invariant is that a missing declaration must still abort binding.
Files in crates/hp2-engine/src are internet_link.rs, core_owner.rs, lib.rs and
url_owner.rs. Tests are in crates/hp2-engine/tests/hp1_native_inventory.rs,
crates/hp2-engine/tests/hp1_native_inventory/internet_link.rs,
Tests/Hp1BindingReconciliation.py and Build/CMake/HP2Targets.cmake.

```sh
set -eo pipefail
export CARGO_BUILD_JOBS=4
ctest --test-dir out/hp1-linux-x64 -R '^hp1_full_layout$' --no-tests=error --output-on-failure | tee out/hp1-linux-x64/Testing/HP2/plan-baseline/Artifacts/ip-layout.log
export CARGO_BUILD_JOBS=4
set -eo pipefail
for t in hp1_binding_reconciliation; do
env -u WAYLAND_DISPLAY ctest --test-dir out/hp1-linux-x64 --no-tests=error --output-on-failure -R "^$t$"
done | tee out/hp1-linux-x64/Testing/HP2/plan-baseline/Artifacts/ip-reconciliation.log >/dev/null
cmake -S . -B out/hp1-linux-x64 -DHP1_TEST_HIGH_REFRESH=ON >out/hp1-linux-x64/Testing/HP2/plan-baseline/Artifacts/ip-configure.log 2>&1
export CARGO_BUILD_JOBS=4
ctest --test-dir out/hp1-linux-x64 -R '^hp1_internet_link$' --no-tests=error --output-on-failure >out/hp1-linux-x64/Testing/HP2/plan-baseline/Artifacts/ip-call.log 2>&1
export CARGO_BUILD_JOBS=4
set -eo pipefail
for t in hp1_editor_brush hp1_binding_reconciliation; do
env -u WAYLAND_DISPLAY ctest --test-dir out/hp1-linux-x64 --no-tests=error --output-on-failure -R "^$t$"
done | tee out/hp1-linux-x64/Testing/HP2/plan-baseline/Artifacts/ip-final.log >/dev/null
```

The full loader failed in InternetLink.IsDataPending. See
out/hp1-linux-x64/Testing/HP2/hp1_full_layout/Artifacts/all-2.log.
The first reconciliation correctly rejected a changed first failure in the
fresh IpDrv owner. The prior GetLastError gap advanced to Validate. The
updated test requires that exact failure and the same remaining package
failures and counts. It passed along with hp1_editor_brush, hp1_rust_package_audit,
hp1_native_inventory, hp1_map_class_bind and hp1_auxiliary_class_bind.

hp1_internet_link passed. It checked five retail function field chains,
including kinds, order, flags and struct references. Direct handler calls
covered GetLocalIP, GetLastError, ParseURL, StringToIpAddr and IpAddrToString.
See hp1_internet_link/Artifacts/address-tests.txt. Internal address assumptions
are host-order script ints, port zero for a bare IPv4 literal and unchanged
destination on malformed text. GetLastError uses the host OS error. Original
Windows equivalence, socket operations and end-to-end script invocation in
IpDrv remain unverified. No network connection was requested by this test.
The data-hp1 cumulative index now has 56 passes across 57 registered tests.

## Address-handler build and HP2 harness repairs

Linux x86_64, data-hp1 managed reference build and data-none HP2 Linux preset.
The new reference player SHA-256 is
6d6d51b57faa7ee7a104285db2345ec5f3805d2bb1293df84064e905886e322a.
It passed hp1_smoke and hp1_render_rng on X11. See
out/hp1-managed/Testing/HP2/plan-baseline/Artifacts/ip-regression.log.
The timing sweep and hardware measurements remain historical results.

```sh
cmake -S . -B out/hp1-managed -DHP1_TEST_HIGH_REFRESH=ON >out/hp1-managed/Testing/HP2/plan-baseline/Artifacts/ip-configure.log 2>&1 &&
b=out/hp1-managed
d="$b/Testing/HP2/plan-baseline/Artifacts"
CARGO_BUILD_JOBS=4 cmake --build "$b" --target hp1_reference_player >"$d/ip-build.log" 2>&1 || { tail -20 "$d/ip-build.log"; exit 1; }
tail -4 "$d/ip-build.log"
set -eo pipefail
for t in hp1_smoke hp1_render_rng; do
env -u WAYLAND_DISPLAY ctest --test-dir out/hp1-managed --no-tests=error --output-on-failure -R "^$t$"
done | tee out/hp1-managed/Testing/HP2/plan-baseline/Artifacts/ip-regression.log
```

HP2 runtime behavior, existing assertions and production provenance policy
must remain intact. The console tests in crates/hp2-engine/tests/
console_ini_retail_numeric_enum.rs, console_ini_retail_restart.rs and
console_ini_transactional_runtime.rs passed command bytes to a text helper.
They now pass the same commands as strings. This unblocked the broad Cargo
compilation in five CTest targets. Verbose coverage logs show 12, 1, 1,
31 and 1 passing tests respectively in the loop below. This establishes
data-none actor and path coverage. The retail console cases compiled but
require HP2 data for execution.

Tests/CargoCachePolicyTests.py now exercises the actual zlib and libarchive
header paths. The first attempt still asserted old SDL paths after configure
and failed. All path assertions now match the synthetic producers. The
prefix symlink case adds a test-only directory to the copied policy to retain
prefix coverage. The tracked production allowlist is untouched.
Tests/NativeFreeProducerTests.py now checks the unmodified declaration-only
rlib first. Rust 1.99.1 emitted a local file symbol for that object, so the
test also archives symbol-free bitcode produced from the same source. It
requires the exact member diagnostic and retains malformed member rejection.

The bootstrap execution test lacked a reflected GetStateName declaration.
A diagnostic experiment in crates/hp2-core/tests/script_execution_disabled.rs
constructed the expected function and FName return property. The ordinary
owner still rejected the synthetic declaration for lack of frozen export
provenance. The experiment was removed. No authority exception was added.

Separate shell invocations follow. The failed bootstrap and intermediate
cache output are retained. All logs below reside in the respective build's
Testing/HP2/plan-baseline/Artifacts directory.

```sh
export CARGO_BUILD_JOBS=4 CARGO_PROFILE_TEST_DEBUG=0
b=out/linux-x64
d="$b/Testing/HP2/plan-baseline/Artifacts"
ctest --test-dir "$b" --no-tests=error --output-on-failure -R '^actor_inline_contracts$' >"$d/console-calls.log" 2>&1; status=$?; tail -12 "$d/console-calls.log" |cut -c1-135
export CARGO_BUILD_JOBS=4 CARGO_PROFILE_TEST_DEBUG=0
set -eo pipefail
for t in actor_save_game_exists actor_is_animating engine_actor_anim engine_path_define_paths; do
env -u WAYLAND_DISPLAY ctest --test-dir out/linux-x64 --no-tests=error --output-on-failure -R "^$t$"
done | tee out/linux-x64/Testing/HP2/plan-baseline/Artifacts/console-regressions.log >/dev/null
set -eo pipefail
export CARGO_BUILD_JOBS=4 CARGO_PROFILE_TEST_DEBUG=0
b=out/linux-x64
d="$b/Testing/HP2/plan-baseline/Artifacts"
for t in actor_inline_contracts actor_save_game_exists actor_is_animating engine_actor_anim engine_path_define_paths; do
 ctest --test-dir "$b" --no-tests=error -R "^$t$" -V >"$d/$t-console-coverage.log" 2>&1
 grep -m3 -E 'test result: ok. [1-9]' "$d/$t-console-coverage.log"
done
```

```sh
export CARGO_BUILD_JOBS=4 CARGO_PROFILE_TEST_DEBUG=0
b=out/hp1-linux-x64
d="$b/Testing/HP2/plan-baseline/Artifacts"
ctest --test-dir "$b" --no-tests=error --output-on-failure -R '^core_script_execution_disabled$' >"$d/state-name.log" 2>&1; status=$?; tail -12 "$d/state-name.log" |cut -c1-135
```

```sh
export CARGO_BUILD_JOBS=4 CARGO_PROFILE_TEST_DEBUG=0
b=out/hp1-linux-x64
d="$b/Testing/HP2/plan-baseline/Artifacts"
ctest --test-dir "$b" --no-tests=error --output-on-failure -R '^cargo_test_cache_contracts$' >"$d/cache-headers.log" 2>&1; status=$?; tail -12 "$d/cache-headers.log" |cut -c1-135
```

```sh
export CARGO_BUILD_JOBS=4 CARGO_PROFILE_TEST_DEBUG=0
b=out/hp1-linux-x64
d="$b/Testing/HP2/plan-baseline/Artifacts"
ctest --test-dir "$b" --no-tests=error --output-on-failure -R '^cargo_test_cache_contracts$' >"$d/cache-headers-paths.log" 2>&1; status=$?; tail -12 "$d/cache-headers-paths.log" |cut -c1-135
export CARGO_BUILD_JOBS=4 CARGO_PROFILE_TEST_DEBUG=0
b=out/hp1-linux-x64
d="$b/Testing/HP2/plan-baseline/Artifacts"
ctest --test-dir "$b" --no-tests=error --output-on-failure -R '^native_free_producer_contracts$' >"$d/declaration-producer.log" 2>&1; status=$?; tail -12 "$d/declaration-producer.log" |cut -c1-135
```

The cumulative test-results.tsv retains the first failures with later evidence
in the final column. Seven additional checks now pass. Nine data-none checks
remain open across the recorded environments. The three archive builds,
two snapshot host builds, core_script_execution_disabled,
engine_world_collision_contracts, native_free_game and native_free_import
still need resolution. The HP2 retail and prototype data gaps persist.

## HP1 deadline pacing

Linux x86_64, data-hp1, hp1-reference, X11, RX 5600M (RADV NAVI10),
Lev3_DungeonB, 1280×720. On build 6d6d51b5, each new relative wait
included scheduler oversleep and event dispatch from the previous callback.
The 240 cap delivered 233.06 callbacks/s with 212.94 FPS for the slowest 1%.
The median GPU span was 0.39 ms. The wait was the measured target here.

In crates/hp2-game/src/main_loop_services.rs, only HP1 foreground caps above
10 Hz use a running FTime deadline. A rate change, an expired period or a
backwards clock rebases the deadline. Uncapped operation clears it. The
HP2 relative wait, 10 Hz background policy, simulation steps, replay deltas
and presentation configuration are unchanged. No busy wait was introduced.
The first build rejected a read of the scalar output union. Keeping the
rate in a local before writing the output resolved it.

```sh
set -eo pipefail
for t in hp1_high_refresh; do
env -u WAYLAND_DISPLAY ctest --test-dir out/hp1-managed --no-tests=error --output-on-failure -R "^$t$"
done | tee out/hp1-managed/Testing/HP2/plan-baseline/Artifacts/ip-refresh.log
d=out/hp1-managed/Testing/HP2
cp "$d/hp1_high_refresh/Artifacts/cadence.json" "$d/plan-baseline/Artifacts/ip-refresh-cadence.json"
b=out/hp1-managed
d="$b/Testing/HP2/plan-baseline/Artifacts"
CARGO_BUILD_JOBS=4 cmake --build "$b" --target hp1_reference_player >"$d/deadline-build.log" 2>&1 || { tail -20 "$d/deadline-build.log"; exit 1; }
tail -4 "$d/deadline-build.log"
```

```sh
b=out/hp1-managed
d="$b/Testing/HP2/plan-baseline/Artifacts"
CARGO_BUILD_JOBS=4 cmake --build "$b" --target hp1_reference_player >"$d/deadline-rate.log" 2>&1 || { tail -20 "$d/deadline-rate.log"; exit 1; }
tail -4 "$d/deadline-rate.log"
set -eo pipefail
for t in hp1_high_refresh hp1_frame_independence hp1_render_rng hp1_smoke; do
env -u WAYLAND_DISPLAY ctest --test-dir out/hp1-managed --no-tests=error --output-on-failure -R "^$t$"
done | tee out/hp1-managed/Testing/HP2/plan-baseline/Artifacts/deadline-tests.log
python3 - <<'PY'
import json
r=json.load(open("out/hp1-managed/Testing/HP2/hp1_high_refresh/Artifacts/cadence.json"))
assert len(r)==9 and all(x['intervals']==179 for x in r)
print(r[0]["adapter"])
for x in r:
 print("|",x['limit'] or "Off","|",x["presentation"][0][1],"|"," | ".join("n/a" if x[k] is None else f"{x[k]:.2f}" for k in ("fps","one_percent_low_fps","median_frame_ms","p99_frame_ms","frame_stdev_ms","median_tick_ms","median_gpu_span_ms")),"|")
PY
```

The new player SHA-256 is
d416ac7c0476c2cdb9a55c9e829cdaca9515e0c7743f4461108d6d215deeff1e.
Each run used 240 frames, 60 warmup frames and 179 callback intervals.
The slowest two intervals determine the 1% low. At 240 the mean reached
the cap and the 1% low increased. Frame-time standard deviation also rose
from 0.06 to 0.11 ms. The 165 sample still has dips. The 30 case lacked
GPU timestamp samples. Uncapped differences between runs do not establish
a gain. Fixed deltas and a 59.88 Hz monitor limit this evidence to callback
pacing. Sustained gameplay at these physical refresh rates is unverified.

| Cap | Present | FPS | 1% low | Median ms | p99 ms | SD ms | Tick ms | GPU span ms |
|---:|---|---:|---:|---:|---:|---:|---:|---:|
| 30 | Immediate | 30.00 | 29.45 | 33.33 | 33.86 | 0.18 | 14.28 | n/a |
| 60 | Immediate | 60.00 | 59.01 | 16.67 | 16.94 | 0.08 | 4.80 | 0.39 |
| 90 | Immediate | 90.00 | 87.41 | 11.11 | 11.27 | 0.06 | 4.19 | 0.39 |
| 120 | Immediate | 120.00 | 119.13 | 8.33 | 8.39 | 0.02 | 3.95 | 0.39 |
| 144 | Immediate | 144.00 | 135.22 | 6.94 | 7.13 | 0.09 | 3.58 | 0.39 |
| 165 | Immediate | 164.99 | 131.53 | 6.06 | 7.49 | 0.22 | 3.44 | 0.39 |
| 240 | Immediate | 240.00 | 218.00 | 4.17 | 4.58 | 0.11 | 2.68 | 0.39 |
| Off | Immediate | 367.03 | 257.77 | 2.44 | 3.84 | 0.53 | 2.38 | 0.39 |
| Off | Fifo | 56.93 | 50.14 | 17.65 | 19.80 | 0.87 | 17.57 | 0.39 |

All four tests passed on the deadline build. hp1_high_refresh checked
configured caps and presentation mode. hp1_frame_independence,
hp1_render_rng and hp1_smoke covered simulation checkpoints, random draws
and three maps. See out/hp1-managed/Testing/HP2/plan-baseline/Artifacts/
deadline-tests.log and hp1_high_refresh/Artifacts/cadence.json under
out/hp1-managed/Testing/HP2. The full map sweep was on an earlier build.

## Manual UDP and pending-data binding

Linux x86_64 data-hp1. Only HP1 owners register the additional frame-free
calls. Files in crates/hp2-engine/src are internet_link.rs, core_owner.rs and
actor_owner.rs. Other files are crates/hp2-engine/tests/hp1_native_inventory.rs,
its hp1_native_inventory/internet_link.rs helper, Build/CMake/HP2Targets.cmake,
Tests/Hp1BindingReconciliation.py and this report.

The reference engine keeps nonblocking UDP sockets per actor and closes
them during destruction. Script integers cannot supply host handles.
Explicit MULTIHOME selects a local interface. Without that argument, a
script BindPort requests the wildcard IPv4 address. No socket is opened at
registration. The US package declares 255-byte buffers and optional port
and next-available arguments. The test uses a real host loopback peer and
a private actor with the two required reflected integer slots. It checks
the actual retail parameter chains before calling handlers directly.
This does not qualify automatic receive events or a complete IpDrv class.

```sh
set -eo pipefail
export CARGO_BUILD_JOBS=4
ctest --test-dir out/hp1-linux-x64 -R '^hp1_full_layout$' --no-tests=error --output-on-failure | tee out/hp1-linux-x64/Testing/HP2/plan-baseline/Artifacts/udp-layout.log
```

```sh
export CARGO_BUILD_JOBS=4
set -eo pipefail
for t in hp1_binding_reconciliation; do
env -u WAYLAND_DISPLAY ctest --test-dir out/hp1-linux-x64 --no-tests=error --output-on-failure -R "^$t$"
done | tee out/hp1-linux-x64/Testing/HP2/plan-baseline/Artifacts/udp-reconciliation.log >/dev/null
```

```sh
cmake -S . -B out/hp1-linux-x64 -DHP1_TEST_HIGH_REFRESH=ON >out/hp1-linux-x64/Testing/HP2/plan-baseline/Artifacts/udp-configure.log 2>&1
export CARGO_BUILD_JOBS=4; ctest --test-dir out/hp1-linux-x64 -R '^hp1_udp_link$' --no-tests=error --output-on-failure >out/hp1-linux-x64/Testing/HP2/plan-baseline/Artifacts/udp-call.log 2>&1; tail -28 out/hp1-linux-x64/Testing/HP2/plan-baseline/Artifacts/udp-call.log|cut -c1-200
export CARGO_BUILD_JOBS=4; ctest --test-dir out/hp1-linux-x64 -R '^hp1_udp_link$' --no-tests=error --output-on-failure >out/hp1-linux-x64/Testing/HP2/plan-baseline/Artifacts/udp-loopback.log 2>&1; result=$?; tail -28 out/hp1-linux-x64/Testing/HP2/plan-baseline/Artifacts/udp-loopback.log|cut -c1-200; exit $result
```

```sh
export CARGO_BUILD_JOBS=4
set -eo pipefail
for t in hp1_internet_link hp1_binding_reconciliation; do
env -u WAYLAND_DISPLAY ctest --test-dir out/hp1-linux-x64 --no-tests=error --output-on-failure -R "^$t$"
done | tee out/hp1-linux-x64/Testing/HP2/plan-baseline/Artifacts/udp-final.log >/dev/null
cmake -S . -B out/hp1-managed -DHP1_TEST_HIGH_REFRESH=ON >out/hp1-managed/Testing/HP2/plan-baseline/Artifacts/udp-configure.log 2>&1 &&
b=out/hp1-managed
d="$b/Testing/HP2/plan-baseline/Artifacts"
CARGO_BUILD_JOBS=4 cmake --build "$b" --target hp1_reference_player >"$d/udp-build.log" 2>&1 || { tail -20 "$d/udp-build.log"; exit 1; }
tail -4 "$d/udp-build.log"
```

The strict loader failed at InternetLink.Validate in
hp1_full_layout/Artifacts/all-3.log. The reconciliation test initially
rejected changed IpServer and UBrowser blockers. Both now fail at the
same Validate declaration as IpDrv. UWeb still stops at WebResponse.Subst.
The updated exact blocker check passed, along with hp1_rust_package_audit,
hp1_native_inventory, hp1_map_class_bind, hp1_auxiliary_class_bind and
hp1_internet_link. No package gap has been accepted as a complete load.

The sandbox denied loopback bind (EPERM). Host hp1_udp_link passed in
5.90 seconds. It exercised occupied and ephemeral ports, duplicate binding,
255-byte delivery, invalid counts, ANSI conversion, non-consuming pending
checks, truncation, empty reads, addresses and rebinding after destruction.
Evidence is in out/hp1-linux-x64/Testing/HP2/hp1_udp_link/Artifacts/udp.txt
and plan-baseline/Artifacts/udp-{call,loopback,layout,reconciliation,final}.log.
The managed build produced SHA-256
614b1121ccd8801461b8566517dc330e60de2e8cb3ce7bc0cf879f0cb46f1edd.

## Full map sweep after the limiter and actor changes

Linux X11, US data-hp1, managed hp1-reference build 614b1121. The
invariant is exactly 240 presented frames per map, including Entry with
its camera. The renderer receives 120 Hz fixed callbacks while the world
advances at 60 Hz. This verifies the deadline and UDP build before adding
the optional match observer. No further runtime files changed for this run.

```sh
set -e
d=out/hp1-managed/Testing/HP2/hp1_timeline_sweep/Artifacts
backup=$(mktemp -d "$d/before-udp-XXXXXX")
for f in "$d"/wgpu-smoke-*/wgpu-smoke-report.json; do cp "$f" "$backup/$(basename "$(dirname "$f")").json"; done
echo "$backup"
touch "$d/udp-start"
set -eo pipefail
for t in hp1_timeline_sweep; do
env -u WAYLAND_DISPLAY ctest --test-dir out/hp1-managed --no-tests=error --output-on-failure -R "^$t$"
done | tee out/hp1-managed/Testing/HP2/plan-baseline/Artifacts/udp-sweep.log
python3 - <<'PY'
from pathlib import Path
import json
d=Path('out/hp1-managed/Testing/HP2/hp1_timeline_sweep/Artifacts')
files=list(d.glob('wgpu-smoke-*/wgpu-smoke-report.json'))
assert len(files)==41
maps={p.stem.lower() for p in Path("HarryPotter1/Unreal/Maps").glob("*.unr")}
assert maps=={p.parent.name.removeprefix('wgpu-smoke-').lower() for p in files}
for f in files:
 r=json.loads(f.read_bytes())
 assert f.stat().st_mtime_ns > (d/'udp-start').stat().st_mtime_ns
 assert r['status']=='pass' and r['name']=='hp1_timeline_sweep' and r['data']['profile']=='data-hp1'
 assert r['data']['frame_tally']==dict(presented=240,occluded=0,outdated=0,other_failure=0)
print(len(files),len(files)*240)
PY
```

hp1_timeline_sweep passed in 245.92 s. The independent report check
matched all 41 US map names and confirmed every report was fresh. All
9840 frames presented with zero occluded, outdated or other failures.
See out/hp1-managed/Testing/HP2/hp1_timeline_sweep/Artifacts/wgpu-smoke-*
and plan-baseline/Artifacts/udp-sweep.log under the same test tree. Prior
reports are in before-udp-xlXxdy. The two-second map samples do not
establish complete gameplay, visual parity or error-free script execution.

## Quidditch match probes and first divergence

Linux X11 data-hp1, offscreen hp1-reference. The short gameplay test ends
before the player leaves the camera path. The longer probe used a stock
60 Hz replay in Quid_HuffleA. The first 60-second run on 614b1121 entered
GamePlay by second 12. BroomHarry, the Snitch and the Quaffle moved. There
were 2943 BaseCam.CheckPosition null reads and four other Accessed None
messages, plus missing StoryBookTest textures. These remain visible.

The opt-in HP1_MATCH_TRACE observer in crates/hp2-engine/src/game_tick_owner.rs
reads typed Hub2.QuidditchReferee fields after each simulation step,
including catch-up. No scripted actions are injected. The first two score
fields on build 254bdf80 stayed zero through the minute. A third read on
6f22c814 showed no pursuit progress through the three-minute unsteered
run. The steered run changed the progress and player animation. The new
hp1_match_timing in Tests/Hp1Menu.py and Build/CMake/HP2Targets.cmake
checks a 24-second replay at equal elapsed times.

```sh
d="$PWD/out/hp1-managed/Testing/HP2/hp1_quidditch/Artifacts"
mkdir -p "$d"
env -u WAYLAND_DISPLAY HP2_ARTIFACT_DIR="$d" PYTHONPATH=Tests:Build python3 -B - <<'PY'
from Hp1Menu import run
from pathlib import Path
import json
level='Quid_HuffleA'
rate=60
script="tick 0.016666667\nidle 300\nhold A 1800\nidle 1506\n"
work,_=run(Path("out/hp1-managed/hp1-reference/release/hp2_game_rust").resolve(),Path("HarryPotter1/Unreal").resolve(),level,script,60*rate+1,checkpoints=[rate*i for i in range(1,61)],render_rate=rate,timeout=400)
prev=None
for p in json.loads((work/'flight.json').read_bytes())['checkpoints']:
 states=[(a['id'].split('.')[1],a['state']) for a in p['actors']['value'] if a['id'].endswith(('BroomHarry0','QuidditchReferee0','Snitch1','Quaffle0'))]
 if prev!=states:print(p['tick'],states)
 prev=states
PY
export CARGO_TARGET_DIR="$PWD/out/hp1-reference"; log=out/hp1-linux-x64/Testing/HP2/plan-baseline/Artifacts/score-build.log; cargo build --release --locked --offline -p hp2-game --no-default-features --features hp1-reference -j 6 >"$log" 2>&1 || { grep -m3 -A5 '^error' "$log"; exit 1; }; tail -1 "$log"
d="$PWD/out/hp1-linux-x64/Testing/HP2/hp1_quidditch/Artifacts"
mkdir -p "$d"
env -u WAYLAND_DISPLAY HP1_MATCH_TRACE=1 HP2_ARTIFACT_DIR="$d" PYTHONPATH=Tests:Build python3 -B - <<'PY'
from Hp1Menu import run
from pathlib import Path
import json,re
level='Quid_HuffleA'
rate=60
script="tick 0.016666667\nidle 300\nhold A 1800\nidle 1506\n"
work,text=run(Path("out/hp1-reference/release/hp2_game_rust").resolve(),Path("HarryPotter1/Unreal").resolve(),level,script,60*rate+1,checkpoints=[rate*i for i in range(1,61)],render_rate=rate,timeout=400)
scores=re.findall(r"^<HP1_MATCH> home=(-?\d+) away=(-?\d+)",text,re.M)
print(len(scores),[(t+1,x) for t,x in enumerate(scores) if t==0 or x!=scores[t-1]][:30])
prev=None
for p in json.loads((work/'flight.json').read_bytes())['checkpoints']:
 states=[(a['id'].split('.')[1],a['state']) for a in p['actors']['value'] if a['id'].endswith(('BroomHarry0','QuidditchReferee0','Snitch1','Quaffle0'))]
 if prev!=states:print(p['tick'],states)
 prev=states
PY
export CARGO_TARGET_DIR="$PWD/out/hp1-reference"; log=out/hp1-linux-x64/Testing/HP2/plan-baseline/Artifacts/progress-build.log; cargo build --release --locked --offline -p hp2-game --no-default-features --features hp1-reference -j 6 >"$log" 2>&1 || { grep -m3 -A5 '^error' "$log"; exit 1; }; tail -1 "$log"
d="$PWD/out/hp1-linux-x64/Testing/HP2/hp1_quidditch/Artifacts"
mkdir -p "$d"
env -u WAYLAND_DISPLAY HP1_MATCH_TRACE=1 HP2_ARTIFACT_DIR="$d" PYTHONPATH=Tests:Build python3 -B - <<'PY'
from Hp1Menu import run
from pathlib import Path
import json,re
level='Quid_HuffleA'
rate=60
script="tick 0.016666667\nidle 300\nhold A 1800\nidle 8760\n"
work,text=run(Path("out/hp1-reference/release/hp2_game_rust").resolve(),Path("HarryPotter1/Unreal").resolve(),level,script,180*rate+1,checkpoints=[rate*i for i in range(1,181,3)],render_rate=rate,timeout=400)
scores=re.findall(r"^<HP1_MATCH> home=(-?\d+) away=(-?\d+)",text,re.M)
print(len(scores),[(t+1,x) for t,x in enumerate(scores) if t==0 or x!=scores[t-1]][:30])
prev=None
for p in json.loads((work/'flight.json').read_bytes())['checkpoints']:
 states=[(a['id'].split('.')[1],a['state']) for a in p['actors']['value'] if a['id'].endswith(('BroomHarry0','QuidditchReferee0','Snitch1','Quaffle0'))]
 if prev!=states:print(p['tick'],states)
 prev=states
PY
d="$PWD/out/hp1-linux-x64/Testing/HP2/hp1_quidditch/Artifacts"
mkdir -p "$d"
env -u WAYLAND_DISPLAY HP1_MATCH_TRACE=1 HP2_ARTIFACT_DIR="$d" PYTHONPATH=Tests:Build python3 -B - <<'PY'
from Hp1Menu import run
from pathlib import Path
import json,re
level='Quid_HuffleA'
rate=60
script="tick 0.016666667\nidle 720\nhold Left 42\nhold Down 38\nhold A 345\nhold Right 40\nhold Up 35\nhold Z 80\nidle 240\n"
work,text=run(Path("out/hp1-reference/release/hp2_game_rust").resolve(),Path("HarryPotter1/Unreal").resolve(),level,script,24*rate,checkpoints=[rate*i for i in range(1,24)],render_rate=rate,timeout=400)
scores=re.findall(r"^<HP1_MATCH> home=(-?\d+) away=(-?\d+)",text,re.M)
print(len(scores),[(t+1,x) for t,x in enumerate(scores) if t==0 or x!=scores[t-1]][:30])
prev=None
for p in json.loads((work/'flight.json').read_bytes())['checkpoints']:
 states=[(a['id'].split('.')[1],a['state']) for a in p['actors']['value'] if a['id'].endswith(('BroomHarry0','QuidditchReferee0','Snitch1','Quaffle0'))]
 pawn=next(a for a in p['actors']['value'] if a['id'].endswith('BroomHarry0'))
 if p['tick']>=660: print(p['tick']//rate,pawn['rotation'],[int(x/1000) for x in pawn['location']],pawn["state"])
 prev=states
PY
cmake -S . -B out/hp1-linux-x64 -DHP1_TEST_HIGH_REFRESH=ON >out/hp1-linux-x64/Testing/HP2/plan-baseline/Artifacts/match-configure.log 2>&1
set -eo pipefail
for t in hp1_match_timing; do
env -u WAYLAND_DISPLAY ctest --test-dir out/hp1-linux-x64 --no-tests=error --output-on-failure -R "^$t$"
done | tee out/hp1-linux-x64/Testing/HP2/plan-baseline/Artifacts/match-timing.log
```

The first hp1_match_timing failed at the 240 Hz one-second animation
checkpoint. At 12 seconds there was also a different quidPlayer5 position
and BroomShadow4 location. See plan-baseline/Artifacts/match-timing.log
and hp1_match_timing/Artifacts/Quid_HuffleA-{wqwt6bkf,5f92i7hj,df1rxlj0}
under out/hp1-linux-x64/Testing/HP2. The first 20,000-call trace was
truncated. The full trace showed that draw 1257 in the high-rate sample
belonged to Snitch_FX0 on a presentation-only callback. In one simulated
second the totals were 91835 (60 Hz) and 90121 (240 Hz). Animation diverged
at simulation step 15. An earlier bounding-box fix did not cover the call
in render_actor_particle_provider.rs. ParticleFX updates with zero delta can
consume pending age and emit particles.

```sh
export HP2_ARTIFACT_DIR="$PWD/out/hp1-linux-x64/Testing/HP2/hp1_match_timing/Artifacts"
env -u WAYLAND_DISPLAY PYTHONPATH=Tests HP2_RNG_TRACE=rng.json HP2_RNG_TRACE_LIMIT=20000 HP1_MATCH_TRACE=1 python3 -B - <<'PY'
from Hp1Menu import *
for rate in (60,240):
 w,_=run(Path("out/hp1-reference/release/hp2_game_rust").resolve(),Path("HarryPotter1/Unreal").resolve(),"Quid_HuffleA","tick 0.016666667\nidle 130\n",rate,checkpoints=[i*rate//60 for i in range(1,60)],render_rate=rate)
 rng=json.loads((w/'rng.json').read_bytes())
 print(w.name,rng['call_count'],len(rng['outputs']),list(rng['outputs'][0])[:10] if isinstance(rng['outputs'][0],dict) else 'plain')
 pts=json.loads((w/'flight.json').read_bytes())['checkpoints']
 if rate==60: first,ref=pts,rng
 else:
  for i,(x,y) in enumerate(zip(ref['outputs'],rng['outputs'])):
   if x!=y: print("rng divergence",i,str(x)[:190],str(y)[:190]);break
  for i,(x,y) in enumerate(zip(first,pts)):
   if x['animation']!=y['animation']:
    print('first frame',i+1)
    print([(a,b) for a,b in zip(x['animation']['value'],y['animation']['value']) if a!=b][:2])
    break
PY
export HP2_ARTIFACT_DIR="$PWD/out/hp1-linux-x64/Testing/HP2/hp1_match_timing/Artifacts"
env -u WAYLAND_DISPLAY PYTHONPATH=Tests HP2_RNG_TRACE=rng.json HP2_RNG_TRACE_LIMIT=125000 HP1_MATCH_TRACE=1 python3 -B - <<'PY'
from Hp1Menu import *
for rate in (60,240):
 w,_=run(Path("out/hp1-reference/release/hp2_game_rust").resolve(),Path("HarryPotter1/Unreal").resolve(),"Quid_HuffleA","tick 0.016666667\nidle 130\n",rate,checkpoints=[i*rate//60 for i in range(1,60)],render_rate=rate)
 rng=json.loads((w/'rng.json').read_bytes())
 print(w.name,rng['call_count'],len(rng['outputs']),list(rng['outputs'][0])[:10] if isinstance(rng['outputs'][0],dict) else 'plain')
 pts=json.loads((w/'flight.json').read_bytes())['checkpoints']
 if rate==60: first,ref=pts,rng
 else:
  for i,(x,y) in enumerate(zip(ref['outputs'],rng['outputs'])):
   if x!=y: print("rng divergence",i,str(x)[:190],str(y)[:190]);break
  for i,(x,y) in enumerate(zip(first,pts)):
   if x['animation']!=y['animation']:
    print('first frame',i+1)
    print([(a,b) for a,b in zip(x['animation']['value'],y['animation']['value']) if a!=b][:2])
    break
PY
python3 - <<'PY'
import json,collections
s=[]
for idx,name in enumerate(('wicgyycq','d9v540la')):
 j=json.load(open('out/hp1-linux-x64/Testing/HP2/hp1_match_timing/Artifacts/Quid_HuffleA-'+name+'/rng.json'))
 s.append(j['samples'])
 c=collections.Counter(x["tick"]["index"]for x in s[-1] if x['tick']['phase']=='engine_tick')
 print(idx,len(s[-1]),[(i,c[i]) for i in range((18,72)[idx]) if c[i]])
 print(collections.Counter(str(x['consumer'])[:90]for x in s[-1]).most_common(4))
for i,(a,b) in enumerate(zip(*s)):
 if a['consumer']!=b['consumer'] or a['outer_consumer']!=b['outer_consumer'] or a['tick']['index']*4!=b['tick']['index'] or a['tick']['phase']!=b['tick']['phase']:
  print(i,str(a)[:320],str(b)[:320]);break
PY
```

Extra HP1 presentations now pass the existing list to the ordinary particle
draw path without updating it. Normal simulation updates, random sequence
and HP2 calls are unchanged. The test also requires the same total gameplay
RNG calls, seed and first 400 outputs in each 24-second replay.
On build 1bc1306d the independent complete one-second probe matched all
91835 raw values, consumers, outer consumers and normalized tick positions.
All 59 intermediate world, animation, camera and audio records matched.

```sh
export CARGO_TARGET_DIR="$PWD/out/hp1-reference"; log=out/hp1-linux-x64/Testing/HP2/plan-baseline/Artifacts/particle-draw-build.log; cargo build --release --locked --offline -p hp2-game --no-default-features --features hp1-reference -j 6 >"$log" 2>&1 || { grep -m3 -A5 '^error' "$log"; exit 1; }; tail -1 "$log"
export HP2_ARTIFACT_DIR="$PWD/out/hp1-linux-x64/Testing/HP2/hp1_match_timing/Artifacts"
env -u WAYLAND_DISPLAY PYTHONPATH=Tests HP2_RNG_TRACE=rng.json HP2_RNG_TRACE_LIMIT=125000 HP1_MATCH_TRACE=1 python3 -B - <<'PY'
from Hp1Menu import *
for rate in (60,240):
 w,_=run(Path("out/hp1-reference/release/hp2_game_rust").resolve(),Path("HarryPotter1/Unreal").resolve(),"Quid_HuffleA","tick 0.016666667\nidle 130\n",rate,checkpoints=[i*rate//60 for i in range(1,60)],render_rate=rate)
 rng=json.loads((w/'rng.json').read_bytes())
 print(w.name,rng['call_count'],len(rng['outputs']),list(rng['outputs'][0])[:10] if isinstance(rng['outputs'][0],dict) else 'plain')
 pts=json.loads((w/'flight.json').read_bytes())['checkpoints']
 if rate==60: first,ref=pts,rng
 else:
  for i,(x,y) in enumerate(zip(ref['outputs'],rng['outputs'])):
   if x!=y: print("rng divergence",i,str(x)[:190],str(y)[:190]);break
  for i,(x,y) in enumerate(zip(first,pts)):
   if x['animation']!=y['animation']:
    print('first frame',i+1)
    print([(a,b) for a,b in zip(x['animation']['value'],y['animation']['value']) if a!=b][:2])
    break
PY
python3 - <<'PY'
from pathlib import Path
import json
d=Path("out/hp1-linux-x64/Testing/HP2/hp1_match_timing/Artifacts")
a,b=[d/("Quid_HuffleA-"+s) for s in ("wfmnevpy","ftkbia48")]
x,y=[json.loads((w/"rng.json").read_bytes()) for w in (a,b)]
assert not x["truncated"] and not y["truncated"] and x["call_count"]==y["call_count"]==91835
assert x['outputs']==y['outputs']
for i,(p,q) in enumerate(zip(x["samples"], y["samples"], strict=True)):
 assert p['tick']['index']*4==q['tick']['index'] and p['tick']['phase']==q['tick']['phase'],i
 assert p['consumer']==q['consumer'] and p['outer_consumer']==q['outer_consumer'],i
px,py=[json.loads((w/"flight.json").read_bytes())["checkpoints"] for w in (a,b)]
assert len(px)==len(py)==59
for p,q in zip(px,py):
 assert p["tick"]*4==q["tick"]
 for k in ["actors","animation","camera","audio"]:
  assert p[k]==q[k],(p['tick'],k)
print("Verified",len(x["samples"]),"random draws and",len(px),"simulation boundaries")
PY
```

## Quidditch verification

Linux x86_64 data-hp1. The Cargo and managed reference players matched
SHA-256 1bc1306df5985afe50f17b000c8daf237ffddbc442dfca24a68e01a5468979de.
The new hp1_match_timing passed in 173.89 s. Each of 30, 60, 90, 120,
144, 165 and 240 presentations per simulated second matched the baseline
at 16 actor, animation, camera and audio checkpoints. These muted runs
also matched the seed, first 400 RNG outputs, 2232423 total calls, and
1440 referee samples. Pursuit rose from zero to 1.3221669 and fell to
zero, with eight distinct hoop targets and boost, brake and bump sequences.
Neither team scored. See match-timing.json in hp1_match_timing/Artifacts.
The replay checks simulated time. It cannot measure throughput.
hp1_render_rng passed in 29.39 s and hp1_gameplay_timing in 49.75 s.
Docs/ARCHITECTURE.md describes particle reuse. Docs/OPERATIONS.md,
Docs/BEHAVIOR_MATRIX.md and Build/feature-gates.json record the scope
of these checks. The gate remains experimental and disabled by default.

```sh
set -eo pipefail
for t in hp1_match_timing; do
env -u WAYLAND_DISPLAY ctest --test-dir out/hp1-linux-x64 --no-tests=error --output-on-failure -R "^$t$"
done | tee out/hp1-linux-x64/Testing/HP2/plan-baseline/Artifacts/match-particles.log
cmake -S . -B out/hp1-managed -DHP1_TEST_HIGH_REFRESH=ON >out/hp1-managed/Testing/HP2/plan-baseline/Artifacts/match-configure.log 2>&1 &&
b=out/hp1-managed
d="$b/Testing/HP2/plan-baseline/Artifacts"
CARGO_BUILD_JOBS=4 cmake --build "$b" --target hp1_reference_player >"$d/match-build.log" 2>&1 || { tail -20 "$d/match-build.log"; exit 1; }
tail -4 "$d/match-build.log"
set -eo pipefail
for t in hp1_render_rng hp1_gameplay_timing; do
env -u WAYLAND_DISPLAY ctest --test-dir out/hp1-linux-x64 --no-tests=error --output-on-failure -R "^$t$"
done | tee out/hp1-linux-x64/Testing/HP2/plan-baseline/Artifacts/particle-regression.log
export HP2_ARTIFACT_DIR="$PWD/out/hp1-linux-x64/Testing/HP2/hp1_match_timing/Artifacts"
env -u WAYLAND_DISPLAY PYTHONPATH=Tests python3 -B - <<'PY'
from Hp1Menu import run
from Hp1Display import image
from PIL import ImageChops,ImageStat
from pathlib import Path
for rate in (60,240):
 frames=[rate-1] if rate==60 else [236,237,238,239]
 w,_=run(Path("out/hp1-reference/release/hp2_game_rust").resolve(),Path("HarryPotter1/Unreal").resolve(),"Quid_HuffleA","tick 0.016666667\nidle 130\n",rate,checkpoints=[rate//2],render_rate=rate,capture=frames)
 if rate==60: ref=image(w,59)
 for frame in frames:
  current=image(w,frame)
  assert current.size==ref.size
  print(w.name,frame,current.size,ImageStat.Stat(current).stddev, ImageStat.Stat(ImageChops.difference(current,ref)).mean)
PY
python3 - <<'PY'
from pathlib import Path
from PIL import Image, ImageChops
d=Path('out/hp1-linux-x64/Testing/HP2/hp1_match_timing/Artifacts')
a=Image.open(d/"Quid_HuffleA-2fbygu3y/capture/frame_000059.png").convert("RGB")
for i in range(236,240):
 b=Image.open(d/f"Quid_HuffleA-l7h3zde0/capture/frame_{i:06}.png").convert("RGB")
 delta=ImageChops.difference(a,b)
 print(i,delta.getbbox(),delta.getextrema(),sum(n for n,(r,g,b) in delta.getcolors(1024*768) if max(r,g,b)>0))
PY
```

The last 240 Hz capture showed stadium textures, overlay and effects.
At step 60 the four high-rate frames differed from the 60 Hz sample by
771, 761, 914 and 1028 pixels out of 786432. The differences were confined
to x 0–462, y 205–275. Peak absolute channel difference was 141 and the
largest whole-frame mean channel difference was 0.010927 on a 255 scale.
The simulation checks do not establish pixel equivalence.

## Linux archive and snapshot verification

Build/CMake/HP2Targets.cmake now selects the same Core library target as
the adjacent package and linker contracts for the three failing archive
modules. Only src/lib.rs declares these modules. This keeps incompatible
integration feature requirements out of those invocations. The original
Rust filters ran all 2, 3 and 3 tests respectively, with zero ignored.
Package summary and linker record passed 18 and 7. The stock FPS adapter
passed 7 with its two existing retail-only ignores. The stock FPS replay
passed. No HP2 data profile was available.

The new crates/hp2-core/tests/snapshot_forwarding.rs includes the original
snapshot_host module directly. Both named data-none tests passed with
one exact test each. The prototype target retains its complete original
module list and still requires the missing ui_sports_style.rs. This
change establishes only pure trait forwarding. No assertions changed.

```sh
set -eo pipefail
b=out/linux-x64
d="$b/Testing/HP2/plan-baseline/Artifacts"
cmake --preset linux-x64 -DFETCHCONTENT_UPDATES_DISCONNECTED=ON >"$d/archive-configure.log" 2>&1 || { tail -20 "$d/archive-configure.log"; exit 1; }
export CARGO_BUILD_JOBS=4 CARGO_PROFILE_TEST_DEBUG=0
for t in class_dependency_archive core_net_archive linker_name_archive package_summary_archive linker_record_archive stock_fps_adapter_contracts stock_fps_replay_contracts; do
ctest --test-dir "$b" --no-tests=error -V -R "^$t$"
done >"$d/archive-owner.log" 2>&1 || { tail -15 "$d/archive-owner.log"; exit 1; }
grep -E 'test result:|Test +#[0-9]+:' "$d/archive-owner.log"
set -eo pipefail
b=out/linux-x64
d="$b/Testing/HP2/plan-baseline/Artifacts"
cmake --preset linux-x64 -DFETCHCONTENT_UPDATES_DISCONNECTED=ON >"$d/snapshot-configure.log" 2>&1 || { tail -20 "$d/snapshot-configure.log"; exit 1; }
export CARGO_BUILD_JOBS=4 CARGO_PROFILE_TEST_DEBUG=0
for t in core_snapshot_default_forwards_legacy_and_result_hosts core_locals_snapshot_default_forwards_existing_snapshot_override; do
ctest --test-dir "$b" --no-tests=error -V -R "^$t$"
done >"$d/snapshot-owner.log" 2>&1 || { tail -15 "$d/snapshot-owner.log"; exit 1; }
grep -E 'test result:|Test +#[0-9]+:' "$d/snapshot-owner.log"
p=out/hp1-linux-x64/Testing/HP2/plan-baseline/Artifacts
sed -i '/^hp1=dict/i logs += (p/"match-particles.log").read_text() + (p/"particle-regression.log").read_text()' "$p/summary.py"
sed -i '/^assert len(fixed)==7/a for file in ["archive-owner.log", "snapshot-owner.log"]:\n    fixed.update(re.findall(r"Test #\\d+: (\\w+) [.* ]+Passed", (cache/file).read_text()))' "$p/summary.py"
sed -i 's/if k in fixed: extra=/if k in fixed and v=="FAIL": extra=/' "$p/summary.py"
python3 -B "$p/summary.py"
awk -F '\t' '$1=="data-none" && $3=="FAIL" && $4 !~ /PASS/ {print $2}' "$p/test-results.tsv"
```

Four data-none failures remain across these builds. They are
core_script_execution_disabled, engine_world_collision_contracts,
native_free_game and native_free_import. The cumulative HP1 index has
59 registrations and one failure at hp1_full_layout.

## Map and admission checks after particle isolation

On the managed X11 reference player, the first hp1_timeline_sweep process
exited with signal status 143 after 26 fresh reports. There was no CTest
verdict. Its console log is particles-sweep.log. The next invocation saved
the partial set in before-post-interruption-jli5N6, then started from map one
with the same player and assertions. It passed in 246.09 s. Every map in the
local US Maps directory has a fresh data-hp1 report with 240 presentations.
The 9840 presentations include no occlusions, outdated frames or failures.
This checks map startup and short simulation only.

```sh
set -e
d=out/hp1-managed/Testing/HP2/hp1_timeline_sweep/Artifacts
backup=$(mktemp -d "$d/before-particles-XXXXXX")
for f in "$d"/wgpu-smoke-*/wgpu-smoke-report.json; do cp "$f" "$backup/$(basename "$(dirname "$f")").json"; done
echo "$backup"
touch "$d/particles-start"
set -eo pipefail
for t in hp1_timeline_sweep; do
env -u WAYLAND_DISPLAY ctest --test-dir out/hp1-managed --no-tests=error --output-on-failure -R "^$t$"
done | tee out/hp1-managed/Testing/HP2/plan-baseline/Artifacts/particles-sweep.log
set -e
d=out/hp1-managed/Testing/HP2/hp1_timeline_sweep/Artifacts
backup=$(mktemp -d "$d/before-post-interruption-XXXXXX")
for f in "$d"/wgpu-smoke-*/wgpu-smoke-report.json; do cp "$f" "$backup/$(basename "$(dirname "$f")").json"; done
echo "$backup"
touch "$d/post-interruption-start"
set -eo pipefail
for t in hp1_timeline_sweep; do
env -u WAYLAND_DISPLAY ctest --test-dir out/hp1-managed --no-tests=error --output-on-failure -R "^$t$"
done | tee out/hp1-managed/Testing/HP2/plan-baseline/Artifacts/post-interruption-sweep.log
python3 - <<'PY'
from pathlib import Path
import json
d=Path('out/hp1-managed/Testing/HP2/hp1_timeline_sweep/Artifacts')
files=list(d.glob('wgpu-smoke-*/wgpu-smoke-report.json'))
assert len(files)==41
maps={p.stem.lower() for p in Path("HarryPotter1/Unreal/Maps").glob("*.unr")}
assert maps=={p.parent.name.removeprefix('wgpu-smoke-').lower() for p in files}
for f in files:
 r=json.loads(f.read_bytes())
 assert f.stat().st_mtime_ns > (d/'post-interruption-start').stat().st_mtime_ns
 assert r['status']=='pass' and r['name']=='hp1_timeline_sweep' and r['data']['profile']=='data-hp1'
 assert r['data']['frame_tally']==dict(presented=240,occluded=0,outdated=0,other_failure=0)
print(len(files),len(files)*240)
PY
```

The local US tree passed hp1_package_manifest, hp1_loader_manifest,
hp1_rust_package_audit and hp1_class_bind in 0.47, 4.37, 2.57 and
65.74 seconds respectively. These checks use the local staged root.
The base class bind does not exercise all optional packages.

```sh
export CARGO_BUILD_JOBS=4 CARGO_PROFILE_TEST_DEBUG=0
set -eo pipefail
for t in hp1_package_manifest hp1_loader_manifest hp1_rust_package_audit hp1_class_bind; do
env -u WAYLAND_DISPLAY ctest --test-dir out/hp1-linux-x64 --no-tests=error --output-on-failure -R "^$t$"
done | tee out/hp1-linux-x64/Testing/HP2/plan-baseline/Artifacts/post-match-admission.log
```

## Pacing after particle isolation

hp1_high_refresh passed in 42.08 s on the managed Linux X11 data-hp1
player, AMD Radeon RX 5600M (RADV NAVI10). Lev3_DungeonB, 1280×720,
240 callbacks per setting, 60 warmup frames excluded. Each row represents
179 callback intervals. The 1% low uses the mean of the slowest two
intervals. Tick and GPU spans are medians. No GPU span was available at
30 FPS. The 59.88 Hz panel cannot verify physical high-refresh scanout.
The Fifo configuration requested VSync and measured 57.20 callbacks/s.
These short samples do not establish sustained performance at higher
resolutions or cover every scene.

| Cap | Present | FPS | 1% low | Median ms | p99 ms | SD ms | Tick ms | GPU span ms |
|---:|---|---:|---:|---:|---:|---:|---:|---:|
| 30 | Immediate | 30.00 | 29.49 | 33.33 | 33.79 | 0.18 | 10.53 | n/a |
| 60 | Immediate | 60.00 | 57.94 | 16.67 | 17.21 | 0.17 | 5.98 | 0.39 |
| 90 | Immediate | 90.00 | 89.25 | 11.11 | 11.20 | 0.03 | 4.56 | 0.39 |
| 120 | Immediate | 120.00 | 118.31 | 8.33 | 8.41 | 0.02 | 4.12 | 0.39 |
| 144 | Immediate | 143.99 | 123.44 | 6.94 | 7.96 | 0.19 | 3.61 | 0.39 |
| 165 | Immediate | 165.00 | 150.78 | 6.06 | 6.14 | 0.12 | 3.43 | 0.39 |
| 240 | Immediate | 240.00 | 184.89 | 4.17 | 5.29 | 0.22 | 2.71 | 0.39 |
| Off | Immediate | 348.40 | 240.89 | 2.59 | 4.09 | 0.53 | 2.53 | 0.39 |
| Off | Fifo | 57.20 | 49.03 | 17.52 | 20.34 | 1.12 | 17.43 | 0.70 |

```sh
d=out/hp1-managed/Testing/HP2
cp "$d/hp1_high_refresh/Artifacts/cadence.json" "$d/plan-baseline/Artifacts/deadline-cadence.json"
set -eo pipefail
for t in hp1_high_refresh; do
env -u WAYLAND_DISPLAY ctest --test-dir out/hp1-managed --no-tests=error --output-on-failure -R "^$t$"
done | tee out/hp1-managed/Testing/HP2/plan-baseline/Artifacts/particles-refresh.log
python3 - <<'PY'
import json
r=json.load(open("out/hp1-managed/Testing/HP2/hp1_high_refresh/Artifacts/cadence.json"))
assert len(r)==9 and all(x['intervals']==179 for x in r)
print(r[0]["adapter"])
for x in r:
 print("|",x['limit'] or "Off","|",x["presentation"][0][1],"|"," | ".join("n/a" if x[k] is None else f"{x[k]:.2f}" for k in ("fps","one_percent_low_fps","median_frame_ms","p99_frame_ms","frame_stdev_ms","median_tick_ms","median_gpu_span_ms")),"|")
PY
p=out/hp1-linux-x64/Testing/HP2/plan-baseline/Artifacts
sed -i '/^logs+=managed_final/i managed_final += (managed/"post-interruption-sweep.log").read_text() + (managed/"particles-refresh.log").read_text()' "$p/summary.py"
sed -i '/^hp1=dict/i logs += (p/"post-match-admission.log").read_text()' "$p/summary.py"
python3 -B "$p/summary.py"
git diff --check
```

## Bootstrap declaration investigation

In the data-none core_script_execution_disabled fixture, a temporary
reflected GetStateName function plus NameProperty return record allowed
the declaration lookup to finish. The next check rejected that synthetic
function with "Script node has no frozen executable-package provenance".
Removed the trial edit from crates/hp2-core/tests/script_execution_disabled.rs
and verified byte equality with the original file. Neither an invented
package origin nor a relaxed runtime check would establish this contract.
The original missing declaration failure remains open.

```sh
set -eo pipefail
b=out/linux-x64
d="$b/Testing/HP2/plan-baseline/Artifacts"
export CARGO_BUILD_JOBS=4 CARGO_PROFILE_TEST_DEBUG=0
ctest --test-dir "$b" --no-tests=error -V -R '^core_script_execution_disabled$' >"$d/bootstrap-signature.log" 2>&1 || { tail -34 "$d/bootstrap-signature.log"; exit 1; }
tail -17 "$d/bootstrap-signature.log"
```

## Live simulation clock investigation

Build/CMake/HP2Targets.cmake registers hp1_realtime_gameplay under the Linux
high refresh option. crates/hp2-game/src/main_loop_services.rs writes the
existing buffered ULevel clock only for an explicitly traced HP1 reference
run. Tests/Hp1Display.py drives Lev3_DungeonB using movement input on a
60 Hz replay timeline, with no fixed presentation delta. Docs/OPERATIONS.md
documents the two display paths. Managed release binary SHA-256
41d922576e07244ea39f8a422a1cad941089b8f2a903006c1288083a95b7cf2b.

```sh
cmake -S . -B out/hp1-managed -DHP1_TEST_HIGH_REFRESH=ON >out/hp1-managed/Testing/HP2/plan-baseline/Artifacts/clock-configure.log 2>&1 &&
b=out/hp1-managed
d="$b/Testing/HP2/plan-baseline/Artifacts"
CARGO_BUILD_JOBS=4 cmake --build "$b" --target hp1_reference_player >"$d/clock-build.log" 2>&1 || { tail -20 "$d/clock-build.log"; exit 1; }
tail -4 "$d/clock-build.log"
set -eo pipefail
for t in hp1_realtime_gameplay; do
env -u WAYLAND_DISPLAY ctest --test-dir out/hp1-managed --no-tests=error --output-on-failure -R "^$t$"
done | tee out/hp1-managed/Testing/HP2/plan-baseline/Artifacts/wall-clock.log
export HP1_TEST_GAMESCOPE=1
set -eo pipefail
for t in hp1_realtime_gameplay; do
env -u WAYLAND_DISPLAY ctest --test-dir out/hp1-managed --no-tests=error --output-on-failure -R "^$t$"
done | tee out/hp1-managed/Testing/HP2/plan-baseline/Artifacts/gamescope-clock.log
export HP1_TEST_GAMESCOPE=1
set -eo pipefail
for t in hp1_realtime_gameplay; do
env -u WAYLAND_DISPLAY ctest --test-dir out/hp1-managed --no-tests=error --output-on-failure -R "^$t$"
done | tee out/hp1-managed/Testing/HP2/plan-baseline/Artifacts/xwayland-clock.log
```

The first X11 run failed in 26.40 s. The window manager resized 1920×1080
to 1904×1036 and the unfocused client capped at 10 FPS. The next run used
an isolated Gamescope display. Dimensions were exact but the Gamescope WSI
surface lacked Immediate and selected Fifo, failing in 10.70 s.
Using the native Xwayland Vulkan surface inside Gamescope restored Immediate.
The first eight cases completed before the VSync sample failed in 69.58 s.
The virtual display ran at 240 Hz so 179 intervals spanned only 0.793 s,
below the one second minimum. Extended that case to 720 frames. The earlier
run also identified the last fidelity checkpoint as the longest interval
at 30, 60 and 90 FPS (54.07, 47.24 and 61.75 ms). Moved that observation
from the penultimate to the final callback, after the last measured start.
Both pose observations remain required. See pre-checkpoint-move.json under
out/hp1-managed/Testing/HP2/hp1_realtime_gameplay/Artifacts.

## Live clock results

Linux x86_64 data-hp1, AMD Radeon RX 5600M (RADV NAVI10), Gamescope
headless Xwayland, virtual 240 Hz, sound off. hp1_realtime_gameplay passed
in 73.25 s. The test verified actual client dimensions, Hor+ projection,
player movement, the requested cap and presentation mode, every presentation
and the number of offscreen catch-up draws. It checked the 60 Hz level
clock against elapsed callback time after 60 warmup frames. The observed
maximum deviation was 16.319 ms. The contract permits two steps for
quantization and sampling skew and requires at least one second of samples.
The input timeline was identical but the run durations differed. Final
positions varied. Equal-time replay checks are recorded separately.

| Height | Cap | Mode | Intervals | FPS | 1% low | Median ms | p99 ms | SD ms | Median tick ms | Median GPU span ms | Wall s | Level s | Max drift ms |
|---:|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1080 | 30 | Immediate | 179 | 27.055 | 11.716 | 33.356 | 83.396 | 10.696 | 18.034 | 0.689 | 6.616 | 6.617 | 16.319 |
| 1080 | 60 | Immediate | 179 | 57.885 | 17.563 | 16.669 | 54.562 | 4.643 | 8.241 | 0.690 | 3.092 | 3.100 | 8.463 |
| 1080 | 90 | Immediate | 209 | 88.469 | 44.595 | 11.112 | 19.434 | 1.740 | 5.586 | 0.690 | 2.362 | 2.367 | 13.861 |
| 1080 | 120 | Immediate | 299 | 84.485 | 26.430 | 10.273 | 36.069 | 5.722 | 10.039 | 0.689 | 3.539 | 3.533 | 10.266 |
| 1080 | 144 | Immediate | 371 | 144.001 | 116.054 | 6.944 | 8.313 | 0.386 | 4.735 | 0.688 | 2.576 | 2.567 | 15.279 |
| 1080 | 165 | Immediate | 434 | 165.003 | 156.131 | 6.062 | 6.309 | 0.067 | 3.454 | 0.688 | 2.630 | 2.633 | 10.604 |
| 1080 | 240 | Immediate | 659 | 240.001 | 187.619 | 4.165 | 5.129 | 0.276 | 2.959 | 0.670 | 2.746 | 2.750 | 8.348 |
| 1080 | Off | Immediate | 659 | 333.393 | 183.815 | 2.738 | 4.689 | 0.606 | 2.670 | 0.494 | 1.977 | 1.983 | 11.797 |
| 1080 | Off | Fifo | 659 | 240.015 | 178.092 | 4.136 | 5.353 | 0.383 | 4.074 | 0.669 | 2.746 | 2.750 | 9.116 |
| 1440 | Off | Immediate | 659 | 281.343 | 175.335 | 3.340 | 5.461 | 0.701 | 3.272 | 0.604 | 2.342 | 2.350 | 16.215 |
| 2160 | Off | Immediate | 659 | 183.451 | 114.472 | 5.213 | 7.744 | 1.179 | 5.118 | 1.244 | 3.592 | 3.583 | 12.720 |

At the 120 cap, callback work averaged 11.43 ms, including 0.108 ms for
acquire, 1.068 ms for queue submissions and 0.475 ms for present. The
remaining 9.779 ms includes host processing and scheduling. This run missed
the requested 8.33 ms interval. The three lower caps also fell short.
These are separate, short runs with different load and pacing. They do
not establish a stable upper bound. At uncapped 4K, mean acquire time
rose to 1.057 ms from 0.047 ms at 1080p. The CPU-side API durations and GPU
timestamp spans measure different work. The samples do not isolate an
individual slow function. No simulation, visual quality or scheduler
setting was changed to improve these numbers.

The full local table is in hp1_realtime_gameplay/Artifacts/realtime.json.
The profiler below reports height, cap, VSync, mean steps per callback,
then mean tick, acquire, submit, present and other tick durations in ms.
Build/feature-gates.json and Docs/BEHAVIOR_MATRIX.md record this evidence.
The cumulative index includes 59 passes out of 60 HP1 registrations. The
two reference executables matched. hp1_full_layout still fails.

```sh
cp out/hp1-managed/Testing/HP2/hp1_realtime_gameplay/Artifacts/realtime.json out/hp1-managed/Testing/HP2/hp1_realtime_gameplay/Artifacts/pre-checkpoint-move.json
export HP1_TEST_GAMESCOPE=1
set -eo pipefail
for t in hp1_realtime_gameplay; do
env -u WAYLAND_DISPLAY ctest --test-dir out/hp1-managed --no-tests=error --output-on-failure -R "^$t$"
done | tee out/hp1-managed/Testing/HP2/plan-baseline/Artifacts/level-clock.log
python3 - <<'PY'
from pathlib import Path
import json
d=Path("out/hp1-managed/Testing/HP2/hp1_realtime_gameplay/Artifacts")
rows=json.loads((d/'realtime.json').read_text())
for r in rows:
 print('|',r['size'][1], '|',r['limit'] or 'Off','|', r['presentation'][0][1],'|',r['intervals'],'|',' | '.join('n/a' if r[k] is None else f"{r[k]:.3f}" for k in ('fps','one_percent_low_fps','median_frame_ms','p99_frame_ms','frame_stdev_ms','median_tick_ms','median_gpu_span_ms','seconds','game_seconds','max_drift_ms')),'|')
PY
python3 - <<'PY'
from pathlib import Path
import re,json,statistics,bisect
d=Path("out/hp1-managed/Testing/HP2/hp1_realtime_gameplay/Artifacts")
for r in json.loads((d/'realtime.json').read_text()):
 text=(d/r['directory']/'player.log').read_text(errors='replace')
 ts=[(int(t),int(e)) for t,e in re.findall(r"^<HP2_NATIVE_PACING> .*?callback_start_ns=(\d+) tick_end_ns=(\d+)",text,re.M)]
 starts=[t for t,e in ts]
 spans=[dict(submit=0,present=0,acquire=0) for t in ts]
 clock=[float(s) for s in re.findall(r"^<HP1_CLOCK> .*?level=([\d.]+)",text,re.M)]
 for line in text.splitlines():
  if not line.startswith("<HP2_NATIVE_PACING_GPU> "):continue
  item=dict(re.findall(r"(\w+)=([^ ]+)",line))
  k=item["kind"]
  a,b=(("flush_start_ns","acquire_end_ns") if k=="acquire" else ("start_ns","end_ns"))
  t,e=int(item[a]),int(item[b])
  i=bisect.bisect_right(starts,t)-1
  assert i>=0 and t<=e<=ts[i][1]
  spans[i][k]+=(e-t)/1e6
 for i,entry in enumerate(spans):
  entry["tick"]=(ts[i][1]-ts[i][0])/1e6
  entry["other"]=entry["tick"]-sum(entry[k] for k in ("submit","present","acquire"))
  entry["steps"]=round((clock[i]-clock[i-1])*60) if i else 0
 print(r['size'][1],r['limit'],r['vsync'],*(f"{statistics.mean(x[k] for x in spans[60:]):.3f}" for k in ("steps","tick","acquire","submit","present","other")))
PY
set -e
export CARGO_TARGET_DIR="$PWD/out/hp1-reference"; log=out/hp1-linux-x64/Testing/HP2/plan-baseline/Artifacts/live-clock-build.log; cargo build --release --locked --offline -p hp2-game --no-default-features --features hp1-reference -j 6 >"$log" 2>&1 || { grep -m3 -A5 '^error' "$log"; exit 1; }; tail -1 "$log"
cmake -S . -B out/hp1-linux-x64 -DHP1_TEST_HIGH_REFRESH=ON >out/hp1-linux-x64/Testing/HP2/plan-baseline/Artifacts/live-clock-configure.log 2>&1
sha256sum out/{hp1-reference,hp1-managed/hp1-reference}/release/hp2_game_rust
p=out/hp1-linux-x64/Testing/HP2/plan-baseline/Artifacts
sed -i '/^logs+=managed_final/i managed_final += (managed/"level-clock.log").read_text()' "$p/summary.py"
python3 -B "$p/summary.py"
```

## Live clock cross-checks

Independent inspection confirmed the eleven requested case tuples, two
horizontal player position samples per run and 5637 successful surface
acquisitions with corresponding live presentations. The managed build
also passed hp1_frame_independence in 20.25 s and hp1_high_refresh in
42.27 s. The latter uses a prescribed delta at 720p on the host X11
desktop. It updates cadence.json independently of the virtual display
results in realtime.json.

| Cap | Present | FPS | 1% low | Median ms | p99 ms | SD ms | Tick ms | GPU span ms |
|---:|---|---:|---:|---:|---:|---:|---:|---:|
| 30 | Immediate | 30.00 | 29.50 | 33.34 | 33.89 | 0.17 | 14.83 | n/a |
| 60 | Immediate | 60.00 | 58.77 | 16.67 | 17.00 | 0.13 | 7.74 | 0.39 |
| 90 | Immediate | 90.00 | 89.37 | 11.11 | 11.19 | 0.03 | 4.83 | 0.39 |
| 120 | Immediate | 120.00 | 119.21 | 8.33 | 8.39 | 0.02 | 4.16 | 0.39 |
| 144 | Immediate | 144.00 | 135.05 | 6.94 | 7.03 | 0.10 | 3.51 | 0.39 |
| 165 | Immediate | 165.00 | 162.69 | 6.06 | 6.14 | 0.04 | 3.24 | 0.39 |
| 240 | Immediate | 240.00 | 182.22 | 4.17 | 5.18 | 0.22 | 2.82 | 0.39 |
| Off | Immediate | 351.53 | 237.76 | 2.59 | 4.02 | 0.54 | 2.52 | 0.39 |
| Off | Fifo | 57.37 | 48.83 | 17.41 | 20.44 | 1.00 | 17.32 | 0.39 |

```sh
python3 - <<'PY'
from pathlib import Path
import json,re
d=Path('out/hp1-managed/Testing/HP2/hp1_realtime_gameplay/Artifacts')
rows=json.loads((d/'realtime.json').read_text())
assert len(rows)==11
assert {(tuple(r['size']),r['limit'],r['vsync']) for r in rows} == {
    *(( (1920,1080), rate, False) for rate in (30,60,90,120,144,165,240,0)),
    ((1920,1080),0,True),((2560,1440),0,False),((3840,2160),0,False)}
total=0
for r in rows:
 w=d/r['directory']
 text=(w/'player.log').read_text(errors='replace')
 points=json.loads((w/'flight.json').read_text())['checkpoints']
 ticks=r['intervals']+61
 assert [p['tick'] for p in points]==[2,ticks]
 xy=[a['location'][:2] for p in points for a in p['actors']['value'] if a['class']=='HarryPotter.Harry']
 assert len(xy)==2 and xy[0]!=xy[1]
 presented,catchup=map(int,re.search('WgpuDrv: frames presented=(\\d+) occluded=(\\d+) outdated=0 other_failure=0',text).groups())
 assert presented==ticks
 assert len(re.findall(r'^<HP2_NATIVE_PACING_GPU> kind=acquire .*?outcome=success',text,re.M))==ticks
 total+=ticks
print('Verified',len(rows),'runs and',total,'live presentations')
PY
set -eo pipefail
for t in hp1_frame_independence hp1_high_refresh; do
env -u WAYLAND_DISPLAY ctest --test-dir out/hp1-managed --no-tests=error --output-on-failure -R "^$t$"
done | tee out/hp1-managed/Testing/HP2/plan-baseline/Artifacts/clock-regression.log
python3 - <<'PY'
import json
r=json.load(open("out/hp1-managed/Testing/HP2/hp1_high_refresh/Artifacts/cadence.json"))
assert len(r)==9 and all(x['intervals']==179 for x in r)
print(r[0]["adapter"])
for x in r:
 print("|",x['limit'] or "Off","|",x["presentation"][0][1],"|"," | ".join("n/a" if x[k] is None else f"{x[k]:.2f}" for k in ("fps","one_percent_low_fps","median_frame_ms","p99_frame_ms","frame_stdev_ms","median_tick_ms","median_gpu_span_ms")),"|")
PY
```

## HP1 texture capability and first GPU checks

Linux x86_64 data-hp1. The baseline package audit and hp1_texture_contract
passed in 1.94 and 0.43 s. Device creation requested BC compression, but
the live URenderDevice had no writer for supports_tc. TextureRuntime::Lock
requires this flag before selecting a compressed chain. Added the feature
query in crates/hp2-wgpu/src/lib.rs and publication for the active HP1
native device in crates/hp2-engine/src/render_device_owner.rs. No HP2
device settings or ABI declarations changed.

The managed reference release cfc95609daa6f3c03f7e3af6338287026271690a207904770b01a5ec140bb745
reported DXT1 support on the RX 5600M. hp1_smoke passed in 42.32 s and
hp1_mouse_accuracy passed in 217.40 s. The captured Options page had
zero changed RGB pixels compared with the prior player at all five sizes.
These runs showed P8 uploads only. Neither result proves a BC1 upload.

```sh
export CARGO_BUILD_JOBS=4 CARGO_PROFILE_TEST_DEBUG=0
set -eo pipefail
for t in hp1_texture_contract; do
env -u WAYLAND_DISPLAY ctest --test-dir out/hp1-linux-x64 --no-tests=error --output-on-failure -R "^$t$"
done | tee out/hp1-linux-x64/Testing/HP2/plan-baseline/Artifacts/dxt-baseline.log
cmake -S . -B out/hp1-managed -DHP1_TEST_HIGH_REFRESH=ON >out/hp1-managed/Testing/HP2/plan-baseline/Artifacts/bc1-configure.log 2>&1 &&
b=out/hp1-managed
d="$b/Testing/HP2/plan-baseline/Artifacts"
CARGO_BUILD_JOBS=4 cmake --build "$b" --target hp1_reference_player >"$d/bc1-build.log" 2>&1 || { tail -20 "$d/bc1-build.log"; exit 1; }
tail -4 "$d/bc1-build.log"
set -eo pipefail
for t in hp1_smoke hp1_mouse_accuracy; do
env -u WAYLAND_DISPLAY ctest --test-dir out/hp1-managed --no-tests=error --output-on-failure -R "^$t$"
done | tee out/hp1-managed/Testing/HP2/plan-baseline/Artifacts/bc1-ui.log
python3 - <<'PY'
from pathlib import Path
from PIL import Image, ImageChops
d=Path("out/hp1-managed/Testing/HP2/hp1_mouse_accuracy/Artifacts")
for w in (960,1280,1152,1680,2560):
 paths=sorted(d.glob(f"startup-{w}x720-*/capture/frame_000399.png"),key=lambda p:p.stat().st_mtime_ns)
 current=paths[-1]
 assert 'HP1 DXT1 supported=true' in (current.parents[1]/'player.log').read_text(errors='replace')
 previous=next(p for p in reversed(paths[:-1]) if 'HP1 DXT1 supported=' not in (p.parents[1]/'player.log').read_text(errors='replace'))
 a,b=(Image.open(p).convert('RGB') for p in (previous,current))
 print(w,previous.parents[1].name,current.parents[1].name,ImageChops.difference(a,b).getbbox())
PY
```

Build/CMake/HP2Targets.cmake and
crates/hp2-engine/src/render_device_owner/content_texture_tests.rs
add a dedicated offscreen check. The first build used no default features.
Engine library tests referenced the compiled catalog and production owner
and failed to compile. See dxt-first.log. The library harness needs the
default features to compile those tests. The HP1 case constructs only
new_hp1_reference and checks is_hp1(). The reference player still builds
separately without default features. The dedicated GPU check now has its
own option, HP1_TEST_DXT1_GPU.

```sh
set -eo pipefail
b=out/hp1-linux-x64
d="$b/Testing/HP2/plan-baseline/Artifacts"
cmake -S . -B "$b" -DHP1_TEST_HIGH_REFRESH=ON >"$d/dxt-configure.log" 2>&1
export CARGO_BUILD_JOBS=4 CARGO_PROFILE_TEST_DEBUG=0
ctest --test-dir "$b" --no-tests=error -R '^hp1_dxt1_gpu$' -V >"$d/dxt-first.log" 2>&1 || { grep -A7 -m2 -E 'error\[|panicked|^.*error: could' "$d/dxt-first.log"|cut -c1-220; exit 1; }
tail -16 "$d/dxt-first.log"
```

## DXT1 device verification

On the first compiled run, HPBase.Skins.WandTex0 passed the P8 draw.
The DXT1 lock returned format 3 but the cache was empty after UploadTexture.
The AllocMips adapter allocated the array and returned before executing
CompressedBody. The HP1 reference owner now dispatches that existing body
inside the allocation scope while the texture is locked. HP2 retains
its existing call path. See dxt-owner.log for the original failure.

The corrected hp1_rust_package_audit and hp1_dxt1_gpu passed in 5.87 and
52.07 seconds. On Vulkan, RX 5600M, uploads.tsv recorded 30 matched pairs
of P8 and DXT1 chains, 244 mip levels in each set. The test clears the
cache between draws and checks a changed tile region and untouched clear
color. This verifies real GPU sampling without claiming exact decoded
colors at every mip. The P8 case exercises selection with compression
disabled on the same adapter. No claim is made about a physical device
without BC support. The HP2 retail witness shares the extracted tile
helper. The HP2 retail root remains unavailable.

Docs/OPERATIONS.md, Docs/ARCHITECTURE.md, Docs/BEHAVIOR_MATRIX.md and
Build/feature-gates.json describe the experimental support. Across builds
60 of 61 registered HP1 tests now have passing evidence. hp1_full_layout
remains blocked. The distribution contains only the changes against
1f8aa95d0a8dde62eb58de628815d3a07df80428, new files and setup material.
Game inputs, test output and generated catalogs are excluded.

```sh
set -eo pipefail
b=out/hp1-linux-x64
d="$b/Testing/HP2/plan-baseline/Artifacts"
cmake -S . -B "$b" -DHP1_TEST_DXT1_GPU=ON >"$d/dxt-owner-configure.log" 2>&1
export CARGO_BUILD_JOBS=4 CARGO_PROFILE_TEST_DEBUG=0
ctest --test-dir "$b" --no-tests=error -R '^hp1_dxt1_gpu$' -V >"$d/dxt-owner.log" 2>&1 || { grep -A7 -m2 -E 'error\[|panicked|^.*error: could' "$d/dxt-owner.log"|cut -c1-220; exit 1; }
tail -16 "$d/dxt-owner.log"
set -eo pipefail
b=out/hp1-linux-x64
d="$b/Testing/HP2/plan-baseline/Artifacts"
cmake -S . -B "$b" -DHP1_TEST_DXT1_GPU=ON >"$d/dxt-upload-configure.log" 2>&1
export CARGO_BUILD_JOBS=4 CARGO_PROFILE_TEST_DEBUG=0
ctest --test-dir "$b" --no-tests=error -R '^hp1_dxt1_gpu$' -V >"$d/dxt-upload.log" 2>&1 || { grep -A7 -m2 -E 'error\[|panicked|^.*error: could' "$d/dxt-upload.log"|cut -c1-220; exit 1; }
tail -16 "$d/dxt-upload.log"
p=out/hp1-linux-x64/Testing/HP2/plan-baseline/Artifacts
sed -i '/^hp1=dict/i logs += (p/"dxt-upload.log").read_text() + (p/"dxt-baseline.log").read_text()' "$p/summary.py"
python3 -B "$p/summary.py"
python3 - <<'PY'
from pathlib import Path
lines=Path("out/hp1-linux-x64/Testing/HP2/hp1_dxt1_gpu/Artifacts/uploads.tsv").read_text().splitlines()[1:]
rows=[l.split('\t') for l in lines]
assert len(rows)==60 and len({r[0] for r in rows})==30
assert all(a[0]==b[0] and a[1]=='0' and b[1]=='3' and a[2:]==b[2:] for a,b in zip(rows[::2],rows[1::2]))
print(sum(int(b[4]) for b in rows[1::2]))
PY
cmake -S . -B out/hp1-managed -DHP1_TEST_HIGH_REFRESH=ON -DHP1_TEST_DXT1_GPU=ON >out/hp1-managed/Testing/HP2/plan-baseline/Artifacts/bc1-final-configure.log 2>&1 &&
b=out/hp1-managed
d="$b/Testing/HP2/plan-baseline/Artifacts"
CARGO_BUILD_JOBS=4 cmake --build "$b" --target hp1_reference_player >"$d/bc1-final-build.log" 2>&1 || { tail -20 "$d/bc1-final-build.log"; exit 1; }
tail -4 "$d/bc1-final-build.log"
```

## Resumed Linux reference qualification

The staged US data was still present. The mounted disc directory was empty.
No further copy was needed. The source baseline remained `1f8aa95`. All
106 changed paths matched the isolated port before new work. The x86_64
managed `hp1-reference` release executable had SHA-256
`45d82d9a0572c239db83dba9c3b30a2e141e8c595a5a4be26e4e3a03ff0573a1`.
The first command stopped at `hp1_loader_manifest` because the local
managed build lacked its comparison file. The preceding
`hp1_package_manifest` passed (1.75 s). The retained audit from the
other Linux build and the newly installed copy both hashed to
`d7ac5b6f91d4d2b89a2b69bd84043fc1a5f39e861883f9596f7a83de88c5c5d5`.
No golden was changed or regenerated. The reader then matched the audit
(5.06 s), admission passed (0.49 s), and the tutorial (92.49 s) and spell
projection (40.49 s) passed. Both renderer probes in `Lev_Tut3` and
`Lev3_Intro` logged P8 and DXT1 uploads. These are offline draws.
No HP2 claim follows from the profile checks.

```sh
set -eo pipefail
b=out/hp1-managed
d="$b/Testing/HP2/plan-baseline/Artifacts"
export CARGO_BUILD_JOBS=4 CARGO_PROFILE_TEST_DEBUG=0
for t in hp1_package_manifest hp1_loader_manifest hp1_data_admission hp1_tutorial hp1_spell_projection; do
env -u WAYLAND_DISPLAY ctest --test-dir "$b" --no-tests=error --output-on-failure -R "^$t$"
done | tee "$d/resume27.log"
```

```sh
set -e
src=out/hp1-linux-x64/goldens/hp1-package-audit.json
dst=out/hp1-managed/goldens/hp1-package-audit.json
test ! -e "$dst"
mkdir -p "$(dirname "$dst")"
cp -n "$src" "$dst"
sha256sum "$src" "$dst"
set -eo pipefail
b=out/hp1-managed
d="$b/Testing/HP2/plan-baseline/Artifacts"
export CARGO_BUILD_JOBS=4 CARGO_PROFILE_TEST_DEBUG=0
for t in hp1_loader_manifest hp1_data_admission hp1_tutorial hp1_spell_projection; do
env -u WAYLAND_DISPLAY ctest --test-dir "$b" --no-tests=error --output-on-failure -R "^$t$"
done | tee "$d/resume27-audit.log"
```

The exact test logs are in `out/hp1-managed/Testing/HP2/plan-baseline/Artifacts`.
The manually replayed inputs, captures and process logs for this investigation
are in `out/hp1-managed/Testing/HP2/hp1_campaign/Artifacts`. The initial
directories are `Lev_Tut3-vljd_877` and `Lev3_Intro-kj9quwol`. The movement
checkpoints passed while the player mesh was intermittently missing on
inspection. Further visual evidence is required.

## Third-person visibility first failure

The new `hp1_pawn_visibility` contract in `Tests/Hp1Campaign.py` and
`Build/CMake/HP2Targets.cmake` requires the visible player silhouette
during both idle and movement with the stock HP1 camera. The unmodified
managed release was preserved before instrumentation. The following
Linux x86_64 `data-hp1` test failed after 6.30 s at frame 285 on a
640×480 viewport with zero foreground pixels in the sampled region.
The test's `Artifacts/Lev_Tut3-nb_ea911` directory retains captures and
the fidelity report. The pixel iteration later switched to RGB bytes
to avoid the deprecated Pillow iterator. The threshold was unchanged.

```sh
set -e
d=out/hp1-managed/Testing/HP2/plan-baseline/Artifacts
b=out/hp1-campaign-baseline
test ! -e "$b"
cmake --preset linux-x64 -B "$b" -DHP1_REFERENCE_PLAYER="$PWD/out/hp1-managed/Testing/HP2/hp1_campaign/Artifacts/baseline_v1" >"$d/visibility-baseline-configure.log" 2>&1 || { tail -20 "$d/visibility-baseline-configure.log";exit 1; }
sha256sum out/hp1-managed/Testing/HP2/hp1_campaign/Artifacts/baseline_v1
env -u WAYLAND_DISPLAY ctest --test-dir "$b" --no-tests=error --output-on-failure -R '^hp1_pawn_visibility$'
```

For the same map the 0.1 s diagnostic replay with a 55-tick pause and
23-tick Up hold produced non-finite saved vertical offsets on 66 steps
out of 92. The player passed the visibility flags. Its animation boxes
had valid extents but the mesh transform contained NaNs.
`Engine.Pawn` has MaxStepHeight, with no StepHeight or StepWidth in
the US layout. Their reserved native slots were zero. The HP2
StepUpDownStairs routine had written a zero divided by zero into
SavedPrePivotZ. The player is missing from idle screenshots in
`Lev_Tut1` as well. This is a gameplay issue even though the cameras,
actor checkpoints and frame counts were correct.

Local transcript and input provenance are in
`out/hp1-managed/Testing/HP2/hp1_campaign/Artifacts/visibility-investigation.txt`.
Temporary diagnostics in the Engine owners for dynamic sprites, sprite
draws, lighting, skeletal bounds and physics dispatch were removed.
The last probe directory is `Lev_Tut3-hb5ti_cx`. The build records are
`vis-probe*-build.log` in the managed plan-baseline artifact directory.
`Docs/OPERATIONS.md` now explains first-time setup of the machine-local
audit. No test creates or updates its own comparison file.

## Retail save directory format evidence

The user-supplied US ISO in the workspace is still available read-only
for inspection. The first `bsdtar -tf` listing returned zero entries.
The root listing from xorriso identified `/save`. Its `-ipath` option was
unavailable, so the successful command selected the directory directly.
All 30 files are 17,462-byte BMP thumbnails. Each has a 40-byte header,
pixel offset 1078, one plane, 128×128 dimensions, 8 bits per pixel, no
compression and 16,384 bytes of pixels. There is no Windows world or
slot sidecar for a read compatibility test. No thumbnail was saved,
staged in the data root or used as a fixture. This is format evidence
only. The command read the selected BMP streams in memory.

```sh
set -eo pipefail
d=out/hp1-managed/Testing/HP2/plan-baseline/Artifacts
xorriso -indev ../HARRY_POTTER_US.iso -find /save -exec lsdl -- 2>"$d/iso-save-tree.log" | tee "$d/iso-save-tree.txt"
set -eo pipefail
d=out/hp1-managed/Testing/HP2/plan-baseline/Artifacts
python3 -B - "$d/iso-save-tree.txt" <<'PY' | tee "$d/iso-save-bmp.log"
from collections import Counter
from pathlib import Path
import struct,subprocess,sys
files=[s.split("'")[1][1:] for s in Path(sys.argv[1]).read_text().splitlines() if s.startswith('-')]
print('files',len(files),Counter(Path(n).suffix.lower() for n in files))
signatures=Counter()
for name in files:
 if not name.endswith('.bmp'): continue
 data=subprocess.check_output(['7z','x','-so','../HARRY_POTTER_US.iso',name])
 sig,size,reserved,offset,header,w,h,planes,depth,compression,size_image=struct.unpack_from('<2sIIIIiiHHII',data)
 assert len(data)==size and sig==b'BM'
 signatures[size,offset,header,w,h,planes,depth,compression,size_image]+=1
print(signatures)
PY
```

The header counts and file listing are local in `iso-save-bmp.log` and
`iso-save-tree.txt` under the managed plan-baseline artifact directory.
HP2 save repair remains excluded.

## HP1 pawn visibility and HP2 physics regression

The shared dispatch keeps HP2 stair smoothing and physical step collision.
HP1 passes the profile decision from
`crates/hp2-engine/src/actor_physics_owner.rs` to
`crates/hp2-engine/src/physic/dispatch.rs` so the HP2-only visual
offset is never computed for HP1. No ABI, walk, collision, RNG or
renderer rule was changed. The public HP2 fixture entry retains the
original path. `Docs/ARCHITECTURE.md` and `Docs/BEHAVIOR_MATRIX.md`
record this distinction.

`Build/CMake/HP2Targets.cmake` now registers the existing
`crates/hp2-engine/tests/physic_dispatch.rs` under
`engine_physic_dispatch_contracts` without modifying the 1,200-case
fixture. This Linux `data-none` check passed before (628.29 s including
a cold build) and after (14.84 s including an incremental build).
These are CTest durations, not runtime performance measurements.

```sh
set -e
b=out/hp1-managed
d="$b/Testing/HP2/plan-baseline/Artifacts"
cmake -S . -B "$b" >"$d/physic-before-configure.log" 2>&1 || { tail -24 "$d/physic-before-configure.log";exit 1; }
tail -3 "$d/physic-before-configure.log"
set -eo pipefail
b=out/hp1-managed
d="$b/Testing/HP2/plan-baseline/Artifacts"
export CARGO_BUILD_JOBS=4 CARGO_PROFILE_TEST_DEBUG=0
for t in engine_physic_dispatch_contracts; do
env -u WAYLAND_DISPLAY ctest --test-dir "$b" --no-tests=error --output-on-failure -R "^$t$"
done | tee "$d/physic-before.log"
```

The managed `hp1-reference` Linux release SHA-256 was
`ff065a8a577a6e906f1f3b6a4e97f32469d2597ccfd83190601c0010f79a2650`.
`hp1_pawn_visibility` passed in 32.99 s. The second part of this
command ran the campaign checks described separately below.

```sh
set -e
b=out/hp1-managed
d="$b/Testing/HP2/plan-baseline/Artifacts"
cmake -S . -B "$b" >"$d/pivot-fix-configure.log" 2>&1 || { tail -24 "$d/pivot-fix-configure.log";exit 1; }
tail -3 "$d/pivot-fix-configure.log"
set -e
b=out/hp1-managed
d="$b/Testing/HP2/plan-baseline/Artifacts"
CARGO_BUILD_JOBS=4 cmake --build "$b" --target hp1_reference_player >"$d/pivot-fix-build.log" 2>&1 || { tail -30 "$d/pivot-fix-build.log"; exit 1; }
tail -4 "$d/pivot-fix-build.log"
sha256sum "$b/hp1-reference/release/hp2_game_rust"|tee -a "$d/pivot-fix-build.log"
set -eo pipefail
b=out/hp1-managed
d="$b/Testing/HP2/plan-baseline/Artifacts"
export CARGO_BUILD_JOBS=4 CARGO_PROFILE_TEST_DEBUG=0
for t in hp1_pawn_visibility engine_physic_dispatch_contracts hp1_alohomora hp1_alohomora_timing; do
env -u WAYLAND_DISPLAY ctest --test-dir "$b" --no-tests=error --output-on-failure -R "^$t$"
done | tee "$d/pivot-fix.log"
```

All seven samples at each size passed. In the player region the 640×480
60 Hz replay had 6,010–6,739 matching pixels, the 854×480 120 Hz replay
5,870–6,504, and 1120×480 at 240 Hz had 5,871–6,497. The original
failure had zero. Visual inspection of the local captures at frames
285, 680 and 1460 confirmed a centered moving or idle player and nearby
students. These are simulated presentations with offscreen WGPU, with
no claim of actual monitor cadence. The captures remain local under
`out/hp1-managed/Testing/HP2/hp1_pawn_visibility/Artifacts`.

```sh
python3 -B - <<'PY'
from pathlib import Path
from PIL import Image
import struct
p=Path('out/hp1-managed/Testing/HP2/hp1_pawn_visibility/Artifacts')
for d in sorted(p.glob("Lev_Tut3-*/capture")):
 sizes=[]
 for f in sorted(d.glob("frame_*.png")):
  with Image.open(f) as im:
   w,h=im.size
   region=im.convert("RGB").crop((w//2-52,270,w//2+52,470))
   sizes.append(sum(1 for r,g,b in struct.iter_unpack("BBB",region.tobytes()) if r+5 < b < 100 and g < b))
 print(d.parent.name,w,h,len(sizes),min(sizes),max(sizes))
PY
```

The original `hp1_alohomora` baseline already passed (282.80 s).
The named visibility contract was necessary to detect the defect.

```sh
set -eo pipefail
env -u WAYLAND_DISPLAY ctest --test-dir out/hp1-campaign-baseline --no-tests=error --output-on-failure -R '^hp1_alohomora$' | tee out/hp1-managed/Testing/HP2/plan-baseline/Artifacts/aloho-before.log
```

## Indexed thumbnails and tutorial replay

The shared image factory already imports the disc's bitmap format.
`Tests/Hp1Menu.py` and `Build/CMake/HP2Targets.cmake` add an independent
`hp1_slot_palette` test with a four-color synthetic indexed BMP. It checks
checkpoint selection, the script's second lookup for a level thumbnail,
case-insensitive matching, all four quadrants, centered 4:3 page placement
and unchanged slot inputs. `Docs/OPERATIONS.md` and
`Docs/BEHAVIOR_MATRIX.md` describe the coverage.

The first exploratory 400-frame 0.05 s fast replay without audio remained
on the opening logo (`startup-duq53pnt`). The 0.10 s deterministic audio
run of the new-game path reached FESlotPage (`startup-pj5ee6xz`).
The fallback probe (`startup-ptsfhdtb`) logged NoFindImport for the
intentionally absent checkpoint file, then loaded the mixed-case level
file. The formal checks require the specific attempt sequence and final
load. This does not establish equal-time startup with audio disabled.

The separate `out/hp1-campaign` Linux build uses the same managed binary
as the post-fix tests, with the same machine-local audit hash. The
`data-hp1` palette contract passed across five widths in 29.32 s.
`hp1_slot_metadata` was interrupted with SIGTERM (143). It stopped during
the splash/main menu transition, well before its 260 s timeout. No
assertion or process failure report was produced. The session termination
source is unknown. The verbose standalone test completed in 42.21 s.
`hp1_tutorial` passed in 93.09 s and `hp1_jump_timing` in 39.79 s.
The opening replay still emits script Accessed None warnings. Both
slot runs are retained in the campaign build's test and plan-baseline
artifact directories.

```sh
set -e
b=out/hp1-campaign
d=out/hp1-managed/Testing/HP2/plan-baseline/Artifacts
cmake --preset linux-x64 -B "$b" -DHP1_REFERENCE_PLAYER="$PWD/out/hp1-managed/hp1-reference/release/hp2_game_rust" >"$d/campaign-configure.log" 2>&1 || { tail -15 "$d/campaign-configure.log";exit 1; }
mkdir -p "$b/Testing/HP2/plan-baseline/Artifacts" "$b/goldens"
cp -n out/hp1-managed/goldens/hp1-package-audit.json "$b/goldens/hp1-package-audit.json"
sha256sum "$b/goldens/hp1-package-audit.json"
tail -3 "$d/campaign-configure.log"
set -eo pipefail
b=out/hp1-campaign
d="$b/Testing/HP2/plan-baseline/Artifacts"
export CARGO_BUILD_JOBS=4 CARGO_PROFILE_TEST_DEBUG=0
for t in hp1_slot_palette hp1_slot_metadata hp1_tutorial hp1_jump_timing; do
env -u WAYLAND_DISPLAY ctest --test-dir "$b" --no-tests=error --output-on-failure -R "^$t$"
done | tee "$d/pivot-slots.log"
```

```sh
set -eo pipefail
b=out/hp1-campaign
d="$b/Testing/HP2/plan-baseline/Artifacts"
cp -n "$b/Testing/Temporary/LastTest.log.tmpe049a" "$d/slot-interrupted.txt"
cp -n "$b/Testing/HP2/hp1_slot_metadata/Artifacts/startup-y3x3n1w2/menu.log" "$d/slot-menu-interrupted.log"
env -u WAYLAND_DISPLAY ctest --test-dir "$b" --no-tests=error -V -R '^hp1_slot_metadata$' >"$d/slot-metadata-verbose.log" 2>&1 || { tail -16 "$d/slot-metadata-verbose.log";exit 1; }
tail -13 "$d/slot-metadata-verbose.log"
set -eo pipefail
b=out/hp1-campaign
d="$b/Testing/HP2/plan-baseline/Artifacts"
export CARGO_BUILD_JOBS=4 CARGO_PROFILE_TEST_DEBUG=0
for t in hp1_tutorial hp1_jump_timing; do
env -u WAYLAND_DISPLAY ctest --test-dir "$b" --no-tests=error --output-on-failure -R "^$t$"
done | tee "$d/pivot-tutorial.log"
```

## First lock and timing results

Linux x86_64, experimental US data-hp1. Use the managed reference
interpreter with the stair correction, offscreen WGPU, deterministic
audio and the commands and logs in the preceding pawn visibility entry.
The same `pivot-fix.log` run completed `hp1_alohomora` in 227.56 s and
`hp1_alohomora_timing` in 293.86 s. The hit replays at 640×480,
854×480 and 1120×480 opened the first lock. Moving the aim off the lock
left the door closed. The 4:3 presentation-rate comparison matched all 16
samples of actor, animation, audio and camera state at 30, 60 and 240 Hz
over 114 simulated seconds. These tests in `Tests/Hp1Campaign.py` and
`Build/CMake/HP2Targets.cmake` cover the first lesson round and timeout
of the next round. They do not cover the later chests, doors or a
perfect grade. Updated `Docs/BEHAVIOR_MATRIX.md` and
`Build/feature-gates.json`. The profile remains experimental.

A separate Linux campaign configuration exercised the current metadata
and loopback contracts before further work on optional native packages.
With the same staged root, the Rust package audit (14.98 s), native
inventory (74.85 s), map binding (33.10 s), auxiliary binding (18.68 s)
and reconciliation (64.89 s) all passed, including CTest dependencies.
Class bind (19.96 s), InternetLink (38.04 s) and UDP loopback (4.72 s)
passed. The reconciliation pass accounts for known absences. It does
not qualify full layout. No HP2 retail or prototype content was available.

```sh
set -eo pipefail
b=out/hp1-campaign
d="$b/Testing/HP2/plan-baseline/Artifacts"
export CARGO_BUILD_JOBS=4 CARGO_PROFILE_TEST_DEBUG=0
for t in hp1_binding_reconciliation hp1_class_bind hp1_internet_link hp1_udp_link; do
env -u WAYLAND_DISPLAY ctest --test-dir "$b" --no-tests=error --output-on-failure -R "^$t$"
done | tee "$d/binding-baseline27.log"
python3 -m json.tool Build/feature-gates.json >/dev/null
git diff --check
```

## Mirror room and mesh collision

Linux x86_64, US data-hp1, managed Linux reference build and WGPU
offscreen. Keep HP2 BoxPrim validation and trace ordering unchanged.
`crates/hp2-engine/src/actor_owner.rs` now uses the existing local
collision box for HP1 CT_Shape actors whose primitive is their mesh.
Spawned and PostLoad both run this validation. The mesh origin, model
scale and actor scale are applied before calculating dimensions. This
change uses no map, spell or object-name special cases.

In Lev_Tut3 the selected chest's authored radius and height were
31.4296875 and 48.574211. The unscaled box gave 15.714844 and 24.287106.
At step 8268 the spell was about 42 units above the base. Three casts
selected the chest and passed through the visible lid. A separate
restored-world trace showed the collision box reaching Z 752.92, while
the line test's box only reached 728.64. The first named replay on
ff065a8a failed at 8268 with the chest still in waitforspell (150.47 s).
The new test in `Tests/Hp1Campaign.py` and `Build/CMake/HP2Targets.cmake`
uses the original first-lock inputs and the two subsequent casts.

```sh
set -eo pipefail
b=out/hp1-campaign-baseline
d=out/hp1-managed/Testing/HP2/plan-baseline/Artifacts
cmake -S . -B "$b" -DHP1_REFERENCE_PLAYER="$PWD/out/hp1-managed/Testing/HP2/hp1_campaign/Artifacts/pivot_v2" >"$d/chest-baseline-configure.log" 2>&1 || { tail -20 "$d/chest-baseline-configure.log";exit 1; }
env -u WAYLAND_DISPLAY ctest --test-dir "$b" --no-tests=error --output-on-failure -R '^hp1_chest_collision$' |tee "$d/chest-baseline.log"
set -e
b=out/hp1-managed
d="$b/Testing/HP2/plan-baseline/Artifacts"
cmake -S . -B "$b" >"$d/chest-configure.log" 2>&1 || { tail -24 "$d/chest-configure.log";exit 1; }
tail -3 "$d/chest-configure.log"
set -e
b=out/hp1-managed
d="$b/Testing/HP2/plan-baseline/Artifacts"
CARGO_BUILD_JOBS=4 cmake --build "$b" --target hp1_reference_player >"$d/chest-build.log" 2>&1 || { tail -30 "$d/chest-build.log"; exit 1; }
tail -4 "$d/chest-build.log"
sha256sum "$b/hp1-reference/release/hp2_game_rust"|tee -a "$d/chest-build.log"
set -eo pipefail
b=out/hp1-managed
d="$b/Testing/HP2/plan-baseline/Artifacts"
export CARGO_BUILD_JOBS=4 CARGO_PROFILE_TEST_DEBUG=0
for t in hp1_chest_collision hp1_tutorial hp1_jump_timing hp1_spell_projection; do
env -u WAYLAND_DISPLAY ctest --test-dir "$b" --no-tests=error --output-on-failure -R "^$t$"
done | tee "$d/chest-resolved.log"
```

The first corrected build, da812322, reached turnover at 8268 and
completed the animation. The extended test failed at 8650 (90.49 s).
Its initial pickup filter required the JellyBean suffix and missed
GreenPurpleCheckerBean. Inspection of the frame and actor records in
`out/hp1-managed/Testing/HP2/hp1_chest_collision/Artifacts/Lev_Tut3-x14o6ed1`
confirmed four drops. Verified all five direct subclasses using this
metadata query, then required exactly four nearby actors of those classes
in state beano. The interrupted batch did not run its remaining tests.

```sh
PYTHONPATH=Build python3 -B - <<'PY'
from package79_reference import PackageReader
from pathlib import Path
p=Path('HarryPotter1/Unreal/System/HProps.u')
data=PackageReader(p.name,p.read_bytes()).read()
print([(i['object_path'],i.get('super_path')) for i in data['exports'] if i['class_path']=='Core.Class' and 'bean' in i['object_path'].lower()][:24])
PY
```

The later build fe77fe35 passed hp1_chest_collision in 114.58 s, including
8,700 draws, the bookcase opening and closing, the mirror handoff, the
descending spell, chest animation and four drops. hp1_tutorial passed
in 97.18 s, hp1_jump_timing in 85.79 s and hp1_spell_projection in 52.23 s.
The exact commands are in the diagnostic header section below.
See `Docs/ARCHITECTURE.md`, `Docs/OPERATIONS.md` and
`Docs/BEHAVIOR_MATRIX.md` for the scope. Taking a pickup is a separate
contract. Exploratory inputs and numeric traces are local under
`out/hp1-managed/Testing/HP2/hp1_campaign/Artifacts`, including
`mirror-diagnostics.txt`, `geometry-first.txt`, `chest-60.log` and
`quickchest.log`. Temporary geometry logging was removed.

The concurrent Linux HP2 data-none engine_world_collision_contracts run
started before the correction and compiled the engine after it. It failed
in 886.58 s in the same four skeletal_scene checks. Compared all four
counts and all 104 mismatch records directly with the untouched 1f8aa95
checkout. The 108 selected lines were byte-identical (SHA-256
52d820c8a50e84ef0069d823abd7b4473d76edc0489c27862b7d97171d62fa4d).
This is a failure. No fixture changed.

```sh
set -eo pipefail
b=out/linux-x64
d="$b/Testing/HP2/plan-baseline/Artifacts"
export CARGO_BUILD_JOBS=4 CARGO_PROFILE_TEST_DEBUG=0
for t in engine_world_collision_contracts; do
env -u WAYLAND_DISPLAY ctest --test-dir "$b" --no-tests=error --output-on-failure -R "^$t$"
done | tee "$d/shape-baseline.log"
set -eo pipefail
d=out/linux-x64/Testing/HP2/plan-baseline/Artifacts
for file in out/hp2-baseline-1f8aa95/engine_world_collision_contracts.log "$d/shape-baseline.log"; do
grep -E '^case [0-9]+:|^[a-z_]+: [0-9]+ mismatching fields' "$file" > "$d/$(basename "$file").skeletal"
done
sha256sum "$d"/*.skeletal
cmp "$d/engine_world_collision_contracts.log.skeletal" "$d/shape-baseline.log.skeletal"
grep 'mismatching fields' "$d/shape-baseline.log.skeletal"
```

## Diagnostic headers for the reference player

The direct-map autosave error showed a process named hp1_game in a log
headed HP2. `crates/hp2-platform/src/crash_reporter/log.rs` now uses
profile-specific title and version text for fatal errors, panic and
signal reports. The signal path retains static strings. The JSON schema
and diagnostic markers stay compatible. `crates/hp2-game/src/main.rs`
and `crates/hp2-game/src/boot_services.rs` reuse the process name on
stderr. Added a second platform contract in `Build/CMake/HP2Targets.cmake`
and verified the real launch failure in `Tests/Hp1Admission.py`.

Linux data-none crash_log_contracts passed in 38.58 s before editing.
The stronger data-hp1 hp1_save_isolation check failed on the old label
in 3.43 s. Both platform builds then passed (1.71 and 25.04 s), and the
reference player passed hp1_save_isolation in 7.13 s. The artifact
directories below retain both failure and success logs.

```sh
set -eo pipefail
b=out/hp1-campaign
d="$b/Testing/HP2/plan-baseline/Artifacts"
export CARGO_BUILD_JOBS=2 CARGO_PROFILE_TEST_DEBUG=0
for t in crash_log_contracts; do
env -u WAYLAND_DISPLAY ctest --test-dir "$b" --no-tests=error --output-on-failure -R "^$t$"
done | tee "$d/crash-before.log"
set -eo pipefail
b=out/hp1-campaign-baseline
d="out/hp1-managed/Testing/HP2/plan-baseline/Artifacts"
export CARGO_BUILD_JOBS=4 CARGO_PROFILE_TEST_DEBUG=0
for t in hp1_save_isolation; do
env -u WAYLAND_DISPLAY ctest --test-dir "$b" --no-tests=error --output-on-failure -R "^$t$"
done | tee "$d/crash-runtime-before.log"
set -e
b=out/hp1-campaign
d="$b/Testing/HP2/plan-baseline/Artifacts"
cmake -S . -B "$b" >"$d/crash-configure.log" 2>&1 || { tail -24 "$d/crash-configure.log";exit 1; }
tail -3 "$d/crash-configure.log"
set -eo pipefail
b=out/hp1-campaign
d="$b/Testing/HP2/plan-baseline/Artifacts"
export CARGO_BUILD_JOBS=2 CARGO_PROFILE_TEST_DEBUG=0
for t in crash_log_contracts platform_hp1_crash_log_contracts; do
env -u WAYLAND_DISPLAY ctest --test-dir "$b" --no-tests=error --output-on-failure -R "^$t$"
done | tee "$d/crash-after.log"
set -e
b=out/hp1-managed
d="$b/Testing/HP2/plan-baseline/Artifacts"
cmake -S . -B "$b" >"$d/crash-combined-configure.log" 2>&1 || { tail -24 "$d/crash-combined-configure.log";exit 1; }
tail -3 "$d/crash-combined-configure.log"
set -e
b=out/hp1-managed
d="$b/Testing/HP2/plan-baseline/Artifacts"
CARGO_BUILD_JOBS=4 cmake --build "$b" --target hp1_reference_player >"$d/crash-combined-build.log" 2>&1 || { tail -30 "$d/crash-combined-build.log"; exit 1; }
tail -4 "$d/crash-combined-build.log"
sha256sum "$b/hp1-reference/release/hp2_game_rust"|tee -a "$d/crash-combined-build.log"
set -eo pipefail
b=out/hp1-managed
d="$b/Testing/HP2/plan-baseline/Artifacts"
export CARGO_BUILD_JOBS=4 CARGO_PROFILE_TEST_DEBUG=0
for t in hp1_save_isolation hp1_chest_collision hp1_tutorial hp1_jump_timing hp1_spell_projection; do
env -u WAYLAND_DISPLAY ctest --test-dir "$b" --no-tests=error --output-on-failure -R "^$t$"
done | tee "$d/chest-and-crash.log"
```

## Standalone save book

US HP1 `data-hp1` on Linux x86_64, managed reference player. Keep the six
menu slots and the identity checks for every file. When no menu slot is
selected HPConsole directs the first Lev_Tut3 save book to slot 99.
Observed this in two independent 100 ms probes, both after restoring an
engine-written snapshot and from a clean map launch. The latter never
issued a manual save or load. At 60 Hz the first named test failed after
10,123 offscreen draws (150.51 s). The script requested Save99.usa and
the original range check stopped execution. The failed home and crash
report are under
`out/hp1-campaign-baseline/Testing/HP2/hp1_savepoint/Artifacts/Lev_Tut3-3n2lk8kf`.

`crates/hp2-engine/src/game_save_owner.rs` now permits precisely 0 through
5 and 99. The regular-file, v76, package and single Engine.Level checks
still run before reading or replacing a file. `Tests/Hp1Admission.py`
rejects out-of-range slots 6, 98 and 100, absent slots 1 and 99, and
repair requests. `Tests/Hp1Menu.py` verifies the requested slot's package
name. `Tests/Hp1Campaign.py` and `Build/CMake/HP2Targets.cmake` add
`hp1_savepoint`. The original direct-map probe artifacts and commands are
under `out/hp1-managed/Testing/HP2/hp1_campaign/Artifacts` in
`mirror-diagnostics.txt`, `autobook.log`, `Lev_Tut3-zi4z9srl` and
`Lev_Tut3-ijmynyyr`.

```sh
set -eo pipefail
b=out/hp1-campaign-baseline
d=out/hp1-managed/Testing/HP2/plan-baseline/Artifacts
cmake -S . -B "$b" -DHP1_REFERENCE_PLAYER="$PWD/out/hp1-managed/Testing/HP2/hp1_campaign/Artifacts/shape_v3" >"$d/savepoint-baseline-configure.log" 2>&1 || { tail -20 "$d/savepoint-baseline-configure.log";exit 1; }
env -u WAYLAND_DISPLAY ctest --test-dir "$b" --no-tests=error --output-on-failure -R '^hp1_savepoint$' |tee "$d/savepoint-baseline.log"
set -e
b=out/hp1-managed
d="$b/Testing/HP2/plan-baseline/Artifacts"
cmake -S . -B "$b" >"$d/save99-configure.log" 2>&1 || { tail -24 "$d/save99-configure.log";exit 1; }
tail -3 "$d/save99-configure.log"
set -e
b=out/hp1-managed
d="$b/Testing/HP2/plan-baseline/Artifacts"
CARGO_BUILD_JOBS=4 cmake --build "$b" --target hp1_reference_player >"$d/save99-build.log" 2>&1 || { tail -30 "$d/save99-build.log"; exit 1; }
tail -4 "$d/save99-build.log"
sha256sum "$b/hp1-reference/release/hp2_game_rust"|tee -a "$d/save99-build.log"
set -eo pipefail
b=out/hp1-managed
d="$b/Testing/HP2/plan-baseline/Artifacts"
export CARGO_BUILD_JOBS=4 CARGO_PROFILE_TEST_DEBUG=0
for t in hp1_savepoint hp1_save_isolation hp1_save_roundtrip hp1_new_game; do
env -u WAYLAND_DISPLAY ctest --test-dir "$b" --no-tests=error --output-on-failure -R "^$t$"
done | tee "$d/standalone-checkpoint.log"
```

On c78a9bb1 the first test passed in 78.24 s. Save99.usa was 3,289,266
bytes and GameSaveInfo99 was 26 bytes. No numbered menu slot was written.
hp1_save_isolation (12.21 s), hp1_save_roundtrip (28.83 s) and
hp1_new_game (259.34 s) passed. On caa99be8 the stronger test also
validated the two subsequent lock removals, both door rotations and the
book disappearing. A new process given only the world and sidecar
loaded the checkpoint via a stock key binding, walked into the
classroom and reached the next spell lesson. This passed in 91.05 s
on the indexed-play run below. These are engine-written snapshots.
Windows saves and later inter-level travel still lack qualification.

The exploratory LOADGAME command on frame 21 of a fresh 60 Hz scene
recorded two extra draws, not the five expected by the helper. The
world restored correctly. LoadMap draws while flash fog is positive,
so the starting scene affects this count. Issuing LOADGAME on frame
121 retained the exact five-draw assertion and captured both sides of
the transition. See `Lev_Tut3-mij3zz8v`, `Lev_Tut3-ccyiwzg2` and
`resume99.log` under the campaign probe directory.

## Pickup collision cost

Keep movement, hit tests, callback order, script values and random draws
intact. In a 60 Hz Lev_Tut3 replay restored from the mirror-room save, a
bean entered its collection animation. On the fifteenth Move request the
delta reached (3139174.8, 556327.9, 4546833.5). The collision hash
entered a dense traversal of 433,336,445,808 cells. The direct probe
timed out in 240 s. Host permissions denied perf cycles sampling. Two
separate debugger samples reached actor_line_check from the VM Move
native. A diagnostic build recorded the span and timed out in 240 s.
No process or kernel settings were changed. Temporary tracing was
removed. See `pickup-diagnostics.txt` and the logs in
`Lev_Tut3-46yt0lb9`, `Lev_Tut3-viob_ym5`, `Lev_Tut3-r6f2i_wx`
and `Lev_Tut3-o396t49i` in the campaign artifacts. The first named
hp1_pickup test reproduced the stall on da812322. Its second process
timed out in 120 s, total 215.60 s.

`crates/hp2-engine/src/actcol.rs`, `actcol/sparse.rs` and
`collision_owner.rs` keep the dense walk for normal moves, HP2 and
reentrant clients. Only the HP1 canonical owner opts in. Large queries
enumerate candidate cells from live hash links, check the bucket as
well as the stored location, sort in original coordinate order and
visit each occupied cell once. Coordinates can exceed 255 so three-byte
unpacking would miss valid cells. Primitive callbacks and hit insertion
remain shared. No input, movement delta or time step is clipped.

`Build/CMake/HP2Targets.cmake` registers the isolated collision test and
the replay in `Tests/Hp1Campaign.py`. The first data-none test configuration
attempted to build the entire engine's library tests with only the
reference feature. Unrelated tests require the compiled script module
and EngineOwner::new. That invocation failed to compile in 120.23 s.
The default feature configuration ran the original actcol fixture in
81.56 s before the edit. The two new dense comparison tests and the
bit-exact fixture passed in 56.28 s after it. The separate HP2
engine_world_collision_contracts still failed (3.76 s) with the same
104 baseline mismatches. No test or tolerance was removed.

```sh
set -e
b=out/hp1-campaign
d="$b/Testing/HP2/plan-baseline/Artifacts"
cmake -S . -B "$b" >"$d/actcol-before-configure.log" 2>&1 || { tail -24 "$d/actcol-before-configure.log";exit 1; }
tail -3 "$d/actcol-before-configure.log"
set -eo pipefail
b=out/hp1-campaign
d="$b/Testing/HP2/plan-baseline/Artifacts"
export CARGO_BUILD_JOBS=4 CARGO_PROFILE_TEST_DEBUG=0
for t in engine_actcol_contracts; do
env -u WAYLAND_DISPLAY ctest --test-dir "$b" --no-tests=error --output-on-failure -R "^$t$"
done | tee "$d/actcol-before.log"
set -e
b=out/linux-x64
d="$b/Testing/HP2/plan-baseline/Artifacts"
cmake -S . -B "$b" >"$d/actcol-default-configure.log" 2>&1 || { tail -24 "$d/actcol-default-configure.log";exit 1; }
tail -3 "$d/actcol-default-configure.log"
set -eo pipefail
b=out/linux-x64
d="$b/Testing/HP2/plan-baseline/Artifacts"
export CARGO_BUILD_JOBS=4 CARGO_PROFILE_TEST_DEBUG=0
for t in engine_actcol_contracts; do
env -u WAYLAND_DISPLAY ctest --test-dir "$b" --no-tests=error -V -R "^$t$"
done > "$d/actcol-default.log" 2>&1 || { tail -11 "$d/actcol-default.log";exit 1; }
grep -E "test result|actcol.*Passed" "$d/actcol-default.log" |tail -3
set -eo pipefail
b=out/hp1-campaign-baseline
d=out/hp1-managed/Testing/HP2/plan-baseline/Artifacts
cmake -S . -B "$b" -DHP1_REFERENCE_PLAYER="$PWD/out/hp1-managed/Testing/HP2/hp1_campaign/Artifacts/shape_v3" >"$d/pickup-baseline-configure.log" 2>&1 || { tail -20 "$d/pickup-baseline-configure.log";exit 1; }
env -u WAYLAND_DISPLAY ctest --test-dir "$b" --no-tests=error --output-on-failure -R '^hp1_pickup$' |tee "$d/pickup-baseline.log"
set -e
b=out/linux-x64
d="$b/Testing/HP2/plan-baseline/Artifacts"
cmake -S . -B "$b" >"$d/actcol-indexed-configure.log" 2>&1 || { tail -24 "$d/actcol-indexed-configure.log";exit 1; }
tail -3 "$d/actcol-indexed-configure.log"
set -eo pipefail
b=out/linux-x64
d="$b/Testing/HP2/plan-baseline/Artifacts"
export CARGO_BUILD_JOBS=4 CARGO_PROFILE_TEST_DEBUG=0
for t in engine_actcol_contracts; do
env -u WAYLAND_DISPLAY ctest --test-dir "$b" --no-tests=error -V -R "^$t$"
done > "$d/actcol-indexed.log" 2>&1 || { tail -11 "$d/actcol-indexed.log";exit 1; }
grep -E "test result|actcol.*Passed" "$d/actcol-indexed.log" |tail -3
set -eo pipefail
b=out/linux-x64
d="$b/Testing/HP2/plan-baseline/Artifacts"
export CARGO_BUILD_JOBS=4 CARGO_PROFILE_TEST_DEBUG=0
for t in engine_world_collision_contracts; do
env -u WAYLAND_DISPLAY ctest --test-dir "$b" --no-tests=error --output-on-failure -R "^$t$"
done > "$d/shape-indexed.log" 2>&1 || { grep -E "Test #|mismatching fields|^error:" "$d/shape-indexed.log"|tail -8;exit 1; }
tail -10 "$d/shape-indexed.log"
set -eo pipefail
d=out/linux-x64/Testing/HP2/plan-baseline/Artifacts
for file in out/hp2-baseline-1f8aa95/engine_world_collision_contracts.log "$d/shape-indexed.log"; do
grep -E '^case [0-9]+:|^[a-z_]+: [0-9]+ mismatching fields' "$file" > "$d/$(basename "$file").skeletal"
done
sha256sum "$d"/*.skeletal
cmp "$d/engine_world_collision_contracts.log.skeletal" "$d/shape-indexed.log.skeletal"
grep 'mismatching fields' "$d/shape-indexed.log.skeletal"
set -e
b=out/hp1-managed
d="$b/Testing/HP2/plan-baseline/Artifacts"
cmake -S . -B "$b" >"$d/indexed-configure.log" 2>&1 || { tail -24 "$d/indexed-configure.log";exit 1; }
tail -3 "$d/indexed-configure.log"
set -e
b=out/hp1-managed
d="$b/Testing/HP2/plan-baseline/Artifacts"
CARGO_BUILD_JOBS=4 cmake --build "$b" --target hp1_reference_player >"$d/indexed-build.log" 2>&1 || { tail -30 "$d/indexed-build.log"; exit 1; }
tail -4 "$d/indexed-build.log"
sha256sum "$b/hp1-reference/release/hp2_game_rust"|tee -a "$d/indexed-build.log"
set -eo pipefail
b=out/hp1-managed
d="$b/Testing/HP2/plan-baseline/Artifacts"
export CARGO_BUILD_JOBS=4 CARGO_PROFILE_TEST_DEBUG=0
for t in hp1_pickup hp1_savepoint; do
env -u WAYLAND_DISPLAY ctest --test-dir "$b" --no-tests=error --output-on-failure -R "^$t$"
done | tee "$d/indexed-play.log"
```

On caa99be8 hp1_pickup passed in 112.67 s including setup. Restored
runs completed at 30, 60 and 240 Hz. Each compared 14 checkpoints over
17.5 simulated seconds including four nearby beans, one in killbean,
three remaining, and the player moving beyond the chest. All actor,
animation, audio and camera records matched. These are deterministic
offline tests. The configured rates are not throughput measurements.
Updated `Docs/ARCHITECTURE.md`, `Docs/BEHAVIOR_MATRIX.md`,
`Docs/OPERATIONS.md` and `Build/feature-gates.json` for the observed scope.
The generated collision span is still unusually large. The new walk
handles it without inferring script intent or claiming that an original
Windows runtime emits the same value.

## Direct checkpoint selection

Linux x86_64, X11, experimental data-hp1, managed release reference
player caa99be8. Tests/Hp1Menu.py now checks the expected slot and
pawn on cold load. Tests/Hp1Campaign.py exercises the standalone
Lev_Tut3 book via `-LOAD=99` as well as F9. An invalid package version
or class must fail even with a valid backup. The lower-case travel URL
is checked independently. The original numbered broom slot assertions
remain in force.

The first named run was interrupted by SIGTERM during the 10600-step
replay. A concurrent classroom diagnostic was also interrupted at
06:14:32 UTC. The logs stopped 54 ms apart without a player crash
header or a test verdict. Retained the partial logs and timestamps in
out/hp1-campaign/Testing/HP2/plan-baseline/Artifacts/cold99-* and
out/hp1-managed/Testing/HP2/hp1_campaign/Artifacts/wing-complete-SIGTERM.log. The standalone
four-case check on the existing checkpoint passed. After that diagnostic
completed, the verbose named checks passed in 97.26, 21.98 and 23.04 s
respectively. Per-test outputs are under
out/hp1-campaign/Testing/HP2/<name>/Artifacts. The independent source
snapshot and full diagnostic commands are local under
out/hp1-managed/Testing/HP2/hp1_campaign/Artifacts/cold99-commands.txt and
out/hp1-managed/Testing/HP2/hp1_savepoint/Artifacts/Lev_Tut3-18nkbhbq.
This exercises saves written by the reference engine. Windows retail
save compatibility is still unknown.

```sh
set -eo pipefail
b=out/hp1-campaign
d="$b/Testing/HP2/plan-baseline/Artifacts"
export CARGO_BUILD_JOBS=4 CARGO_PROFILE_TEST_DEBUG=0
for t in hp1_savepoint hp1_save_roundtrip hp1_save_timing; do
env -u WAYLAND_DISPLAY ctest --test-dir "$b" --no-tests=error -V -R "^$t$"
done | tee "$d/cold99-verbose.log" >/dev/null
grep 'Passed\|Failed' "$d/cold99-verbose.log"
```

## Wingardium lesson and puzzle

Invariant for Tests/Hp1Campaign.py and Build/CMake/HP2Targets.cmake on
Linux x86_64, offscreen X11, data-hp1 release caa99be8. Use normal
movement, the original save book, an F9 restore, relative mouse input
and spell controls. No prebuilt save or script state is installed.
The four-round sequence has 23 observations over 194 simulation seconds
after the first process writes the checkpoint. Each round must enter
Template, Draw and Judge with a successful grade. The spell must target
WingardiumBlock3, lift it 100 units, carry it onto Mover12, lower the
platform by 24 units, swing Mover23 and return control to the player.
The shared rate comparison checks all recorded actor, animation, audio
and camera fields on matched steps.

The first exploratory trace scored 24 percent. Refining the steering
allowed the first lesson round. A 94 percent trace still failed the
last round. The initial block turn missed the platform. Reducing the
turn and adjusting the approach succeeded. A diagnostic command also
contained an invalid literal newline escape and stopped in the fixture
parser. The corrected probe was interrupted alongside the cold-load
test above. A subsequent instrumented shell recorded all four grades
and the completed puzzle in Lev_Tut3-kxly2yj9. Probe commands and
local logs are under out/hp1-managed/Testing/HP2/hp1_campaign/Artifacts/wing-probes.txt.

The initial three-width hp1_wingardium passed in 349.84 s. Inspected
the 640, 854 and 1120 by 480 lesson images, and the 640 by 480
raised block. A separate check of those four lesson frames per width
found a maximum mean channel difference of 0.0070 on the 0–255 scale
against the central 4:3 gesture area. See lesson-alignment.log in the
probe directory. The replay counter overlaps the caption at the lower
edge. The crop excludes that strip. The new five-width variant adds
768 and 1706 by 480 and checks the gesture region directly. Its result
and the rate tests are recorded separately when available.
Artifacts for this first run are in
out/hp1-campaign/Testing/HP2/hp1_wingardium/Artifacts/Lev_Tut3-{thlcp5e1,j_zwwe22,49e2e8ox}.

```sh
set -e
b=out/hp1-campaign
d="$b/Testing/HP2/plan-baseline/Artifacts"
cmake -S . -B "$b" >"$d/wing-configure.log" 2>&1 || { tail -24 "$d/wing-configure.log";exit 1; }
tail -3 "$d/wing-configure.log"
set -eo pipefail
b=out/hp1-campaign
d="$b/Testing/HP2/plan-baseline/Artifacts"
export CARGO_BUILD_JOBS=4 CARGO_PROFILE_TEST_DEBUG=0
for t in hp1_wingardium hp1_wingardium_timing hp1_alohomora_timing hp1_pickup; do
env -u WAYLAND_DISPLAY ctest --test-dir "$b" --no-tests=error --output-on-failure -R "^$t$"
done | tee "$d/wing.log"
```

## Full map qualification after collision changes

Experimental Linux X11 data-hp1 reference release caa99be8 on AMD
Radeon RX 5600M (RADV NAVI10). The four unchanged smoke contracts
below passed in 244.80, 40.82, 96.16 and 577.95 s. Both sweeps
covered the complete 41-map set. The 120-frame desktop sweep
presented 4920 frames, and the 240-frame timeline sweep presented
9840. The three-map smoke and seven-map extended smoke presented
360 and 840 frames. Each report verified the profile and no occluded,
outdated or failed frames. These launch checks do not verify end-to-end
level completion or measure uncapped performance. Transcript at
out/hp1-managed/Testing/HP2/plan-baseline/Artifacts/shape-sweeps.log. Per-map JSON is under each named
test's Artifacts/wgpu-smoke-*/ directory.

```sh
set -eo pipefail
b=out/hp1-managed
d="$b/Testing/HP2/plan-baseline/Artifacts"
export CARGO_BUILD_JOBS=4 CARGO_PROFILE_TEST_DEBUG=0
for t in hp1_timeline_sweep hp1_smoke hp1_extended_smoke hp1_desktop_sweep; do
env -u WAYLAND_DISPLAY ctest --test-dir "$b" --no-tests=error --output-on-failure -R "^$t$"
done | tee "$d/shape-sweeps.log"
python3 -B - <<'PY'
from pathlib import Path
import json
base = Path('out/hp1-managed/Testing/HP2')
for name,count,ticks in [('timeline_sweep',41,240),('smoke',3,120),('extended_smoke',7,120),('desktop_sweep',41,120)]:
 work = base / ('hp1_'+name) / 'Artifacts'
 reports = [json.loads(f.read_bytes()) for f in work.glob('wgpu-smoke-*/wgpu-smoke-report.json')]
 print(name,len(reports),sum(r['data']['frame_tally']['presented'] for r in reports))
 maps = {r['command'][1].casefold() for r in reports}
 assert len(maps)==len(reports)==count
 if count==41: assert maps=={p.stem.casefold() for p in Path('HarryPotter1/Unreal/Maps').iterdir() if p.suffix.casefold()=='.unr'}
 if count==3: assert maps=={'startup','entry','lev_tut1'}
 assert all(r['status']=='pass' and r['data']['profile']=='data-hp1' and
            r['data']['frame_tally']=={'presented':ticks,'occluded':0,'outdated':0,'other_failure':0} for r in reports)
PY
```

## Quidditch catch and width divergence

Linux X11 data-hp1 release caa99be8 with a fixed 60 Hz input timeline
and offline audio. The preceding hp1_wingardium_timing command passed
in 647.11 s. The 4:3 levitation route matched all 23 observations at
30, 60 and 240 presentations per simulated second. Updated
Docs/OPERATIONS.md, Docs/BEHAVIOR_MATRIX.md and Build/feature-gates.json
without promoting the profile.

Tests/Hp1Menu.py uses ordinary key presses, holds and releases for
concurrent steering and throttle. Tests/Hp1Flight.py and
Build/CMake/HP2Targets.cmake add hp1_match_aspect and hp1_match_outcome.
The initial probe followed the Snitch to 26 percent progress. Closer
flight reached 100. Early Ctrl attempts failed. A temporary instrumented
game_tick_owner.rs build logged positions and supplied key events to
find the two approaches. That code was removed. A separately encoded
replay matched the entire input stream. Stock controls on the unmodified
reference player reproduced the first failed grab, pursuit dropping to
75, a second complete pursuit, a 240–70 score at step 2352, GameWon,
the catch animation and the scripted victory path. Both muted and
offline sound 640 by 480 runs won over 3480 steps. Directly starting
the match still logs 1842 BaseCam.CheckPosition null reads of
PossibleVictim in the muted run, plus five other null reads and
unresolved StoryBookTest references. No original PC result is inferred.

The first hp1_match_aspect run failed. The 4:3 branch matched the
route with 4355437 random draws in 3060 steps. At 1120 by 480 the
second catch window opened on step 2228 instead of 2230. The first
pursuit difference was already visible at 1472. At 713 steps the
two widths reported 1229987 and 1231760 random draws. A shorter
diagnostic initially supplied an empty steering schedule and failed
its fixture precondition. Omitting steering entirely for these 60
steps revealed the first consumer change at ordinal 24831, engine
tick index 2. A Bludger_FX0 particle update precedes Bludger_FX1
only in the wide run. One second consumed 91835 versus 91683 draws.
Shadow location differed on step 2 and a player animation by step 15.

Diagnostic commands and machine-local observations are under
out/hp1-managed/Testing/HP2/hp1_campaign/Artifacts/match-route-commands.txt, including the scripts
pilot.py, verify_match.py and match_drift.py in that directory.
Reference outputs are in Quid_HuffleA-{hd3yylm1,5zjww08t,9cc8fjme}.
The first failing CTest transcript is
out/hp1-managed/Testing/HP2/plan-baseline/Artifacts/match-aspect-before.log. Each replay uses a private
test home. The time and aspect tests are independent and strict.

```sh
set -e
b=out/hp1-managed
d="$b/Testing/HP2/plan-baseline/Artifacts"
cmake -S . -B "$b" >"$d/matchnew-configure.log" 2>&1 || { tail -24 "$d/matchnew-configure.log";exit 1; }
tail -3 "$d/matchnew-configure.log"
set -eo pipefail
b=out/hp1-managed
d="$b/Testing/HP2/plan-baseline/Artifacts"
export CARGO_BUILD_JOBS=4 CARGO_PROFILE_TEST_DEBUG=0
for t in hp1_match_aspect; do
env -u WAYLAND_DISPLAY ctest --test-dir "$b" --no-tests=error --output-on-failure -R "^$t$"
done | tee "$d/match-aspect-before.log"
set -eo pipefail
b=out/hp1-managed
d="$b/Testing/HP2/plan-baseline/Artifacts"
export CARGO_BUILD_JOBS=4 CARGO_PROFILE_TEST_DEBUG=0
for t in hp1_match_outcome hp1_match_timing; do
env -u WAYLAND_DISPLAY ctest --test-dir "$b" --no-tests=error --output-on-failure -R "^$t$"
done | tee "$d/match-outcome-43.log"
```

## Widescreen effects and the second catch

Linux X11 x86_64, US data-hp1, interpreter, offline sound for the
full matches. The caa99be8 reference passed hp1_match_outcome in
337.16 s and hp1_match_timing in 170.85 s using the commands above.
The seven 4:3 rates matched 3060 referee samples, 23 world, camera,
audio and animation checkpoints, 4355437 random calls and the first
400 outputs. The replay catches the Snitch on its second attempt and
wins 240–70. These are deterministic input timelines. No actual
presentation throughput or full-season result is inferred.

The same build passed hp1_alohomora_timing after the comparison
refactor (288.85 s). The final hp1_pickup invocation in wing.log ended
with SIGTERM, status 143, before a CTest verdict. Its first replay
had recorded 8321 draws. The second had passed its chest interaction
before the interruption. No crash trace explained the signal.
The separate run with signal logging passed in 112.42 s. Extending
hp1_wingardium to five widths then failed in 512.57 s. Inspection of
the private 640 and 1706 by 480 captures showed the same gesture
and grade at step 5960 but the success particles were absent on the
wide view. Maximum channel mean error reached 63.6899 against the
unchanged threshold of 1.0. See Lev_Tut3-0vkrux98 and Lev_Tut3-q9f5td6s
under out/hp1-campaign/Testing/HP2/hp1_wingardium/Artifacts.

```sh
set -e
b=out/hp1-campaign
d="$b/Testing/HP2/plan-baseline/Artifacts"
p="$b/Testing/HP2/hp1_pickup/Artifacts"
cp -n "$b/Testing/Temporary/LastTest.log.tmp6449a" "$d/pickup-SIGTERM.txt"
for w in Lev_Tut3-siojwl3o Lev_Tut3-szzpq68e; do
cp -n "$p/$w/menu.log" "$d/pickup-$w-SIGTERM.log"
stat -c '%y %s %n' "$p/$w/menu.log"
done |tee "$d/pickup-times.log"
grep -hE '^History:|^WgpuDrv: frames|^hp1_game:|^The Target is |^<HP1_SCRIPT_BACKEND>' "$d"/pickup-*-SIGTERM.log|tail -8
ls "$p/Lev_Tut3-szzpq68e/capture"|tail -4
set -eo pipefail
b=out/hp1-campaign
d="$b/Testing/HP2/plan-baseline/Artifacts"
export CARGO_BUILD_JOBS=4 CARGO_PROFILE_TEST_DEBUG=0
trap 'date -u >> "$d/pickup-term-event.log"; exit 143' TERM
for t in hp1_pickup; do
env -u WAYLAND_DISPLAY ctest --test-dir "$b" --no-tests=error -V -R "^$t$"
done | tee "$d/pickup-control.log" >/dev/null
grep 'Passed\|Failed' "$d/pickup-control.log"
set -eo pipefail
b=out/hp1-campaign
d="$b/Testing/HP2/plan-baseline/Artifacts"
export CARGO_BUILD_JOBS=4 CARGO_PROFILE_TEST_DEBUG=0
for t in hp1_wingardium; do
env -u WAYLAND_DISPLAY ctest --test-dir "$b" --no-tests=error --output-on-failure -R "^$t$"
done | tee "$d/wing-five-baseline.log"
```

A screen-edge filter restored the first second's random count while
still changing the consumer at ordinal 58686. By 713 steps the totals
were 1227165 versus 1229987. That experiment was discarded. A second
probe retained full 4:3 occlusion and sprite order before submitting
the wider scene. The resulting 21:9 match reproduced all 3060 steps.
The integrated implementation also reproduced that result at 32:9.
A second revision carries separate display particles across steps for
emitters outside the gameplay view. It copies emission state, wind,
particles and a private random cursor, and only reads the display
list between steps. The 21:9 and 32:9 probe results still matched
the 4:3 match and all 91835 extended samples of the one-second 21:9
trace agreed. The 32:9 classroom control passed all 23 checkpoints.
Its step 5960 error fell to 0.0047 with a maximum of 0.0073 over
the four rounds. Intermediate diagnostic code is absent from the
release target. Local commands, including rejected probes, are in
out/hp1-managed/Testing/HP2/hp1_campaign/Artifacts/visibility-commands.txt.
See preview-stage*.log, preview-class.log and classify-side.log
there. Display-list changes affected the peripheral particles
between the two revisions, including at steps 2, 3, 4 and 59.

The changed owners are hp2-core/src/rng_private.rs,
hp2-render/src/scene_pipeline.rs and hp2-engine/src/{core_owner,
render_world_owner,render_scene_draw_owner,render_actor_owner,
render_actor_dynamic_owner,render_actor_particle_provider,
particle,particle_fx_owner,particle_fx_owner/preview,
particle_list_owner,wind,wind_owner}.rs under crates. The index below
includes all paths. Build/CMake/HP2Targets.cmake, Tests/Hp1Flight.py
and Tests/Hp1Menu.py register a one-second full consumer comparison.
The build also has an isolated data-none state and cursor test.
The first unit configuration disabled the catalog, which prevented
existing engine library tests from compiling (missing compiled_script
and EngineOwner::new). The library test now retains its normal feature
set and adds hp1-reference. The reference player itself still builds
without the catalog.

```sh
set -e
b=out/linux-x64
d="$b/Testing/HP2/plan-baseline/Artifacts"
cmake -S . -B "$b" >"$d/visual-configure.log" 2>&1 || { tail -24 "$d/visual-configure.log";exit 1; }
tail -3 "$d/visual-configure.log"
set -eo pipefail
b=out/linux-x64
d="$b/Testing/HP2/plan-baseline/Artifacts"
export CARGO_BUILD_JOBS=4 CARGO_PROFILE_TEST_DEBUG=0
for t in renderer_hp1_effect_state_contracts rng_seed_contracts core_extended_rng_trace_contracts; do
env -u WAYLAND_DISPLAY ctest --test-dir "$b" -V --no-tests=error --output-on-failure -R "^$t$"
done | tee "$d/visual.log"
set -e
b=out/linux-x64
d="$b/Testing/HP2/plan-baseline/Artifacts"
cmake -S . -B "$b" >"$d/visual-catalog-configure.log" 2>&1 || { tail -24 "$d/visual-catalog-configure.log";exit 1; }
tail -3 "$d/visual-catalog-configure.log"
set -eo pipefail
b=out/linux-x64
d="$b/Testing/HP2/plan-baseline/Artifacts"
export CARGO_BUILD_JOBS=4 CARGO_PROFILE_TEST_DEBUG=0
for t in renderer_hp1_effect_state_contracts rng_seed_contracts core_extended_rng_trace_contracts; do
env -u WAYLAND_DISPLAY ctest --test-dir "$b" -V --no-tests=error --output-on-failure -R "^$t$"
done | tee "$d/visual-catalog.log" >/dev/null
rg 'test result:|Test #.+Passed' "$d/visual-catalog.log"
set -e
cp -n out/hp1-managed/hp1-reference/release/hp2_game_rust out/hp1-managed/Testing/HP2/hp1_campaign/Artifacts/shape_v5
sha256sum out/hp1-managed/Testing/HP2/hp1_campaign/Artifacts/shape_v5
set -e
b=out/hp1-managed
d="$b/Testing/HP2/plan-baseline/Artifacts"
cmake -S . -B "$b" >"$d/effects-configure.log" 2>&1 || { tail -24 "$d/effects-configure.log";exit 1; }
tail -3 "$d/effects-configure.log"
set -e
b=out/hp1-campaign
d="$b/Testing/HP2/plan-baseline/Artifacts"
cmake -S . -B "$b" >"$d/effects-configure.log" 2>&1 || { tail -24 "$d/effects-configure.log";exit 1; }
tail -3 "$d/effects-configure.log"
set -e
b=out/hp1-managed
d="$b/Testing/HP2/plan-baseline/Artifacts"
CARGO_BUILD_JOBS=4 cmake --build "$b" --target hp1_reference_player >"$d/effects-build.log" 2>&1 || { tail -30 "$d/effects-build.log"; exit 1; }
tail -4 "$d/effects-build.log"
sha256sum "$b/hp1-reference/release/hp2_game_rust"|tee -a "$d/effects-build.log"
set -eo pipefail
b=out/hp1-managed
d="$b/Testing/HP2/plan-baseline/Artifacts"
export CARGO_BUILD_JOBS=4 CARGO_PROFILE_TEST_DEBUG=0
for t in hp1_wide_effects hp1_match_aspect; do
env -u WAYLAND_DISPLAY ctest --test-dir "$b" --no-tests=error --output-on-failure -R "^$t$"
done | tee "$d/effects-match.log"
set -eo pipefail
b=out/hp1-campaign
d="$b/Testing/HP2/plan-baseline/Artifacts"
export CARGO_BUILD_JOBS=4 CARGO_PROFILE_TEST_DEBUG=0
for t in hp1_wingardium; do
env -u WAYLAND_DISPLAY ctest --test-dir "$b" --no-tests=error --output-on-failure -R "^$t$"
done | tee "$d/wing-five-effects.log"
```

Reference build 6834e93c1061197fdb3c813e869a3b11424836d21ffe0b1a9e82f19b5ba6efb7.
hp1_wide_effects passed in 29.37 s. The 640, 1120 and 1706 by 480
views each consumed the same 91835 draws in order, including their
native callers. At 1120 the isolated emitters advanced 13 times at
both 60 and 240 Hz. At 1706 they advanced 29 times at 60 and 30 Hz.
No isolated update occurred at 640. See
out/hp1-managed/Testing/HP2/hp1_wide_effects/Artifacts/effects.json.
The reference at 60 Hz and the 240 Hz case compared 59 states and
the 30 Hz case compared 29 states on common time boundaries.
The added visibility traversal has yet to be profiled on hardware.

The hp1_match_aspect run passed in 176.56 s on 6834e93c.
Every one of the 3060 steps, 23 checkpoints, first 400 random outputs,
and total of 4355437 draws matched at widths 640, 768, 854, 1120 and
1706 by 480. Artifacts are in
out/hp1-managed/Testing/HP2/hp1_match_aspect/Artifacts/match-outcome.json.
This is one opponent via direct map entry. Match handoff, losses and
other opponents remain open.

On out/linux-x64, renderer_hp1_effect_state_contracts passed the one
Core and two Engine tests in 208.78 s including the build.
rng_seed_contracts passed 22 tests with eight preexisting ignores in
4.38 s and core_extended_rng_trace_contracts passed four in 28.32 s.
Logs are in out/linux-x64/Testing/HP2/plan-baseline/Artifacts/visual-catalog.log.
These data-none results do not qualify an HP2 retail installation.

## Five-width classroom confirmation

Reference 6834e93c, Linux X11, data-hp1. The complete five-width
hp1_wingardium run above passed in 530.21 s with the original grade,
target, mover and image assertions. Maximum channel mean error over
20 comparisons was 0.0073. At step 5960 the 32:9 frame measured
0.0047. See out/hp1-campaign/Testing/HP2/plan-baseline/Artifacts/wing-five-effects-CTest.log
and hp1_wingardium/Artifacts in the same test tree. The scope ends at
return of player control after the first pedestal puzzle.

The separate Linux data-none renderer checks passed. The shared
scene pipeline ran six Lumos tests (12.64 s). The console ran three
(0.15 s), the light manager one (79.26 s), and scene lighting one
(2.74 s). No HP2 retail data was used.

```sh
set -eo pipefail
b=out/linux-x64
d="$b/Testing/HP2/plan-baseline/Artifacts"
export CARGO_BUILD_JOBS=4 CARGO_PROFILE_TEST_DEBUG=0
for t in render_lumos_contracts render_console_contracts renderer_light_manager_contracts scene_lighting_contracts; do
env -u WAYLAND_DISPLAY ctest --test-dir "$b" -V --no-tests=error --output-on-failure -R "^$t$"
done | tee "$d/visual-render.log" >/dev/null
rg 'test result:|Test #.+Passed' "$d/visual-render.log"
```

## Second challenge checkpoint

Linux x86_64, US data-hp1, reference interpreter 6834e93c, offscreen
640×480, 60 Hz simulation and presentation with offline audio. Changes
in Tests/Hp1Campaign.py, Tests/Hp1Menu.py and Build/CMake/HP2Targets.cmake.
The same classroom route now continues into the switch room. Only a
deliberate replacement of an existing slot may change the two loaded
files. Both files must change in that case. All other loads keep the
byte comparison, including reads of the second book in a third process.

The first continuous input attempt ended at 13645 of 13646 expected
draws. A hit changed the approach and the player stopped short of the
book. A separate exploratory save to the loaded slot also correctly
failed the default unchanged-file check. The final route corrects the
heading after the hit. See book8long.log, book8longb.log, book8restore.log
and sw10.log under out/hp1-managed/Testing/HP2/hp1_campaign/Artifacts.
The local campaign-2-probes.txt contains the commands through block1.
The reproducible test requires no stored diagnostic saves or traces.

```sh
set -e
b=out/hp1-campaign
d="$b/Testing/HP2/plan-baseline/Artifacts"
cmake -S . -B "$b" >"$d/challenge-configure.log" 2>&1 || { tail -24 "$d/challenge-configure.log";exit 1; }
tail -3 "$d/challenge-configure.log"
set -eo pipefail
b=out/hp1-campaign
d="$b/Testing/HP2/plan-baseline/Artifacts"
export CARGO_BUILD_JOBS=4 CARGO_PROFILE_TEST_DEBUG=0
for t in hp1_challenge_save; do
env -u WAYLAND_DISPLAY ctest --test-dir "$b" --no-tests=error --output-on-failure -R "^$t$"
done | tee "$d/challenge.log"
```

hp1_challenge_save passed in 193.62 s. The first process reached
savepoint7. The second loaded it, completed the lesson and first puzzle,
cast Flipendo at spellTrigger12 and triggered the gate. The test checks
the 180-degree switch rotation, the intermediate and final gate heights,
consumption of Star1 and savepoint8, and updated slot 99 metadata.
The third process reloaded those two files, retained the gate and
consumed actors, and descended to the next room. Logs and captures
are under out/hp1-campaign/Testing/HP2/hp1_challenge_save/Artifacts
in Lev_Tut3-{9j9_dhka,ixzab8y_,0xivzpb6}. This route starts at a direct
map launch. Windows save compatibility and travel from earlier maps
remain open.

## Nested enum in the first patrol

Linux x86_64, US data-hp1 experimental interpreter. The first failure
after the climbs in Lev_Tut1 was an invalid property class during an
array and struct copy. The original route (Lev_Tut1-f39ltm4r) and a
shorter reproduction from a fresh save (Lev_Tut1-1xb93gfm) both stopped.
A temporary trace in Lev_Tut1-mhaqcsnh identified the copy from
HPBase.baseStation.aiData at offset 47 of Tut1.tut1Peeves.atStation.
An enum named EBehavior was accepted as a property of stationData.
See act8.log, act8resume.log and the diagnostic commands in
out/hp1-managed/Testing/HP2/hp1_campaign/Artifacts/campaign-2-probes.txt.

In crates/hp2-core/src/core_property.rs the HP1 value iterator now tests
field inheritance against the registered Property class. The prior
comparison against the field's own class also accepted non-properties.
The HP2 path is unchanged. No bind or copy failures were suppressed.
The scratch release build passed the formerly aborting segment and
continued to waitforTrigger2 in Lev_Tut1-0eg0oxha. From a real opening
save the same code passed 11724 steps and five progress frames in
Lev_Tut1-bp2n_fxd. The trace was removed before building the managed
reference player.

```sh
set -eo pipefail
b=out/linux-x64
d="$b/Testing/HP2/plan-baseline/Artifacts"
export CARGO_BUILD_JOBS=4 CARGO_PROFILE_TEST_DEBUG=0
for t in property_value_contracts property_archive_contracts property_link_contracts property_layout_contracts property_construction_contracts property_tag_contracts canonical_property_export_contracts vm_variable_contracts vm_state_contracts vm_dispatch_contracts vm_call_contracts; do
env -u WAYLAND_DISPLAY ctest --test-dir "$b" -V --no-tests=error --output-on-failure -R "^$t$"
done | tee "$d/property-hp1.log" >/dev/null
rg 'test result:|Test #.+Passed' "$d/property-hp1.log"
set -e
cp -n out/hp1-managed/hp1-reference/release/hp2_game_rust out/hp1-managed/Testing/HP2/hp1_campaign/Artifacts/effects_v1
set -e
b=out/hp1-managed
d="$b/Testing/HP2/plan-baseline/Artifacts"
cmake -S . -B "$b" >"$d/field-filter-configure.log" 2>&1 || { tail -24 "$d/field-filter-configure.log";exit 1; }
tail -3 "$d/field-filter-configure.log"
set -e
b=out/hp1-managed
d="$b/Testing/HP2/plan-baseline/Artifacts"
CARGO_BUILD_JOBS=4 cmake --build "$b" --target hp1_reference_player >"$d/field-filter-build.log" 2>&1 || { tail -30 "$d/field-filter-build.log"; exit 1; }
tail -4 "$d/field-filter-build.log"
sha256sum "$b/hp1-reference/release/hp2_game_rust"|tee -a "$d/field-filter-build.log"
```

All eleven HP2 data-none property and VM targets passed (155 Rust
tests). No HP2 retail data was available. The managed Linux release
build succeeded in 49.44 s. SHA-256
`80ea40c309f77ef902ee5ba2f4c7878bd2eb45ff54186aef79058cbe15743140`.
See property-hp1.log and field-filter-build.log in the corresponding
Testing/HP2/plan-baseline/Artifacts directories.

## Opening save and first three climbs

Linux x86_64, US data-hp1 reference player 80ea40c3. Changes in
Tests/Hp1Menu.py, Tests/Hp1Campaign.py and Build/CMake/HP2Targets.cmake.
Build/feature-gates.json, Docs/OPERATIONS.md, Docs/BEHAVIOR_MATRIX.md
and this report record the two new tests. The existing new game and
climb tests share the same opening checks. The world and metadata
must survive the second process unchanged. No fixture saves are used.

```sh
set -e
b=out/hp1-managed
d="$b/Testing/HP2/plan-baseline/Artifacts"
cmake -S . -B "$b" >"$d/climb-configure.log" 2>&1 || { tail -24 "$d/climb-configure.log";exit 1; }
tail -3 "$d/climb-configure.log"
set -eo pipefail
b=out/hp1-managed
d="$b/Testing/HP2/plan-baseline/Artifacts"
export CARGO_BUILD_JOBS=4 CARGO_PROFILE_TEST_DEBUG=0
for t in hp1_climb hp1_new_game hp1_tutorial; do
env -u WAYLAND_DISPLAY ctest --test-dir "$b" --no-tests=error --output-on-failure -R "^$t$"
done | tee "$d/climb.log"
```

The first CTest invocation stopped during the story in startup-g2d18twv.
There was no CTest verdict or player error. The remaining commands in
that loop did not run. The diagnostic invocation below isolates the
process group and records termination and verbose CTest output. The
cause of the original interruption remains unknown.

```sh
set -eo pipefail
b=out/hp1-managed
d="$b/Testing/HP2/plan-baseline/Artifacts"
export CARGO_BUILD_JOBS=4 CARGO_PROFILE_TEST_DEBUG=0
trap 'date -u >> "$d/climb-term-event.log"; exit 143' TERM
for t in hp1_climb; do
setsid --wait env -u WAYLAND_DISPLAY ctest --test-dir "$b" --no-tests=error -V -R "^$t$"
done | tee "$d/climb-control.log" >/dev/null
grep 'Passed\|Failed' "$d/climb-control.log"
```

hp1_climb passed in 297.89 s. The menu created slot 0 after the
opening sequence. The next process loaded that slot, climbed the
stairs and three ledges and returned control to the player after
the patrol. The 13 samples in the 11724-step run cover floor heights,
MountFinish, CutIdleing and patrol transitions. The second process
presented at 60 Hz with offline audio. See climb.log and climb-control.log
in out/hp1-managed/Testing/HP2/plan-baseline/Artifacts and the private
startup-vr48ob29 and Lev_Tut1-q_3vl2xj directories in hp1_climb/Artifacts.
The next series of jumps and the first inter-level transition are
outside this test.

## Regression checks after the field fix

Linux x86_64, data-hp1, 80ea40c3. The separate Linux campaign test
tree uses the managed reference binary and its own test homes. No
additional engine changes. Test ownership remains in Tests/Hp1Menu.py
and Tests/Hp1Campaign.py.

```sh
set -eo pipefail
b=out/hp1-campaign
d="$b/Testing/HP2/plan-baseline/Artifacts"
export CARGO_BUILD_JOBS=4 CARGO_PROFILE_TEST_DEBUG=0
trap 'date -u >> "$d/climb-regression-term-event.log"; exit 143' TERM
for t in hp1_new_game hp1_tutorial hp1_challenge_save; do
setsid --wait env -u WAYLAND_DISPLAY ctest --test-dir "$b" --no-tests=error -V -R "^$t$"
done | tee "$d/climb-regression-control.log" >/dev/null
grep 'Passed\|Failed' "$d/climb-regression-control.log"
```

hp1_new_game passed in 252.58 s, hp1_tutorial in 92.22 s and
hp1_challenge_save in 240.02 s. See out/hp1-campaign/Testing/HP2/
plan-baseline/Artifacts/climb-regression-control.log. These tests
use the menu, movement and two-book paths. No throughput measurements
are inferred from these verification times.

## Third challenge book and moving platform

Linux x86_64, data-hp1, US root and the opt-in reference interpreter
80ea40c309f77ef902ee5ba2f4c7878bd2eb45ff54186aef79058cbe15743140.
The standalone level must keep the previous unlocked doors and collected
stars across each replacement of slot 99. Tests/Hp1Campaign.py adds
third_book and courtyard, registered in Build/CMake/HP2Targets.cmake.
Docs/OPERATIONS.md, Docs/BEHAVIOR_MATRIX.md, Build/feature-gates.json
and this record describe that evidence. No gate was promoted.

```sh
set -e
b=out/hp1-managed
d="$b/Testing/HP2/plan-baseline/Artifacts"
cmake -S . -B "$b" >"$d/courtyard-configure.log" 2>&1 || { tail -24 "$d/courtyard-configure.log";exit 1; }
tail -3 "$d/courtyard-configure.log"
set -eo pipefail
b=out/hp1-managed
d="$b/Testing/HP2/plan-baseline/Artifacts"
export CARGO_BUILD_JOBS=4 CARGO_PROFILE_TEST_DEBUG=0
trap 'date -u >> "$d/courtyard-term-event.log"; exit 143' TERM
for t in hp1_courtyard; do
setsid --wait env -u WAYLAND_DISPLAY ctest --test-dir "$b" --no-tests=error -V -R "^$t$"
done | tee "$d/courtyard-control.log" >/dev/null
grep 'Passed\|Failed' "$d/courtyard-control.log"
cp -n out/hp1-managed/Testing/Temporary/LastTest.log out/hp1-managed/Testing/HP2/plan-baseline/Artifacts/courtyard-last-test.log
```

The outer shell received TERM and exited 143. The isolated CTest process
completed hp1_courtyard in 315.01 s with one pass and no failures.
The retained courtyard-last-test.log, courtyard-control.log and
courtyard-term-event.log are in out/hp1-managed/Testing/HP2/plan-baseline/Artifacts.
The four process directories in hp1_courtyard/Artifacts are
Lev_Tut3-njp3ph2i, Lev_Tut3-uo8c_6ns, Lev_Tut3-j4bwr6mx and Lev_Tut3-iyf78xd0.
The third process used 9,988 presentations, opened both grates, placed
blocks on two plates, survived two gnome hits and collected Star3. The book
updated the metadata to (0, 2, 55, -1) for Lev_Tut3. The fourth used 3,900
presentations, moved a further block and crossed the courtyard. The player
remained within four world units of the platform on its travel axis for
more than 330 units and jumped clear to collect Star4.

Input experiments and failed paths are retained under
out/hp1-managed/Testing/HP2/hp1_campaign/Artifacts in campaign-3-probes.txt
and its named logs. In both7 and both9 a collision changed the approach
to the book. In bridge4 an extra manual save violated the read-only
continuation check. The final path uses no such save. A draft comparison
rounded the authored wall coordinate to -6048 instead of -6047.98828125.
The contract checks the precise closed position. A distinct exploratory
manual save during platform motion restored a stationary platform in
yard9. The book precedes activation, so its successful reload leaves
mid-motion saves unqualified. Further level exits and a complete campaign
remain open.

## Door motion across a manual save

Linux x86_64, reference interpreter, data-hp1 US retail. Preserve save
bytes and distinguish different inherited properties with the same name.
The saved LoopMover0 in yard8 contained Engine.Mover PhysAlpha and PhysRate
values 0.768753170967102 and 0.125 followed by the Actor pair, both zero.
The first diagnostic with the stock map reader stopped on a property
name at offset 810. The machine-local inspection accounted for a Boolean
stored in the tag with no extra payload. See saveprobe, savebool, savedup
and freeze3 through freeze5 in campaign-3-probes.txt. No game files were
changed.

The original loader started every property lookup at the derived class.
An Actor tag overwrote live Mover state. In crates/hp2-core/src,
core_loader.rs identifies the registered HP1 save linker, core_property.rs
opts it in and property_archive.rs follows the writer's field order during
that record. Fixed arrays advance after the final element. Unknown and
out-of-order fields retain ordinary lookup and diagnostics. The writer,
map loading, HP2 and the service ABI are unchanged. Tests/Hp1Campaign.py
and Build/CMake/HP2Targets.cmake add hp1_mover_resume. This report,
Docs/BEHAVIOR_MATRIX.md, Docs/OPERATIONS.md and Build/feature-gates.json
record the results without promotion.

```sh
set -e
b=out/hp1-managed
d="$b/Testing/HP2/plan-baseline/Artifacts"
cmake -S . -B "$b" >"$d/mover-before-configure.log" 2>&1 || { tail -24 "$d/mover-before-configure.log";exit 1; }
tail -3 "$d/mover-before-configure.log"
set -e
b=out/hp1-managed
d="$b/Testing/HP2/plan-baseline/Artifacts"
export b d CARGO_BUILD_JOBS=4 CARGO_PROFILE_TEST_DEBUG=0
setsid --wait bash -c '
set -e
for t in hp1_mover_resume; do
env -u WAYLAND_DISPLAY ctest --test-dir "$b" --no-tests=error -V -R "^$t$" || { echo "$t failed"; exit 1; }
done
echo "Finished mover-before"' >"$d/mover-before-control.log" 2>&1 || { tail -36 "$d/mover-before-control.log"|cut -c1-340; exit 1; }
grep "Passed\|Failed" "$d/mover-before-control.log"
set -eo pipefail
b=out/linux-x64
d="$b/Testing/HP2/plan-baseline/Artifacts"
export CARGO_BUILD_JOBS=4 CARGO_PROFILE_TEST_DEBUG=0
for t in property_archive_contracts content_saved_package_admission_contracts property_tag_contracts property_link_contracts property_value_contracts save_slot_recovery_contracts; do
env -u WAYLAND_DISPLAY ctest --test-dir "$b" --no-tests=error -V -R "^$t$"
done | tee "$d/save-cursor-regress.log" >/dev/null
grep -E 'tests passed|test result:|Passed |Failed' "$d/save-cursor-regress.log" | tail -21
set -e
cp -n out/hp1-managed/hp1-reference/release/hp2_game_rust out/hp1-managed/Testing/HP2/hp1_campaign/Artifacts/field_v1
sha256sum out/hp1-managed/Testing/HP2/hp1_campaign/Artifacts/field_v1
set -e
b=out/hp1-managed
d="$b/Testing/HP2/plan-baseline/Artifacts"
CARGO_BUILD_JOBS=4 cmake --build "$b" --target hp1_reference_player >"$d/mover-resume-build.log" 2>&1 || { tail -30 "$d/mover-resume-build.log"; exit 1; }
tail -4 "$d/mover-resume-build.log"
sha256sum "$b/hp1-reference/release/hp2_game_rust"|tee -a "$d/mover-resume-build.log"
set -e
b=out/hp1-managed
d="$b/Testing/HP2/plan-baseline/Artifacts"
cmake -S . -B "$b" >"$d/mover-after-configure.log" 2>&1 || { tail -24 "$d/mover-after-configure.log";exit 1; }
tail -3 "$d/mover-after-configure.log"
set -e
b=out/hp1-managed
d="$b/Testing/HP2/plan-baseline/Artifacts"
export b d CARGO_BUILD_JOBS=4 CARGO_PROFILE_TEST_DEBUG=0
setsid --wait bash -c '
set -e
for t in hp1_mover_resume hp1_save_isolation hp1_save_roundtrip hp1_save_timing hp1_new_game; do
env -u WAYLAND_DISPLAY ctest --test-dir "$b" --no-tests=error -V -R "^$t$" || { echo "$t failed"; exit 1; }
done
echo "Finished mover-after"' >"$d/mover-after-control.log" 2>&1 || { tail -36 "$d/mover-after-control.log"|cut -c1-340; exit 1; }
grep "Passed\|Failed" "$d/mover-after-control.log"
```

Before the change hp1_mover_resume failed in 57.77 s on 80ea40c3.
One door leaf went from yaw 7170 straight to 0 instead of following
the uninterrupted motion. The opposite leaf moved symmetrically.
The six data-none regressions passed on out/linux-x64, with 12, 1,
12, 22, 18 and 5 Rust tests respectively. See
out/linux-x64/Testing/HP2/plan-baseline/Artifacts/save-cursor-regress.log.

The managed Release player rebuilt with warnings and SHA-256
fde2fdfd1557ef93c0bbbafbd7a2b2b1c8f25cca89ba5f0b5d6824c7c981f5f0.
hp1_mover_resume passed in 58.25 s. The saved door resumed in a second
process and matched every uninterrupted sample, 7170, 7374, 11391, 16384,
16384, 15768, 5377 and 0. hp1_save_isolation passed in 9.31 s,
hp1_save_roundtrip in 22.74 s, hp1_save_timing in 23.78 s and hp1_new_game
in 252.37 s. See mover-before-control.log, mover-resume-build.log and
mover-after-control.log in out/hp1-managed/Testing/HP2/plan-baseline/Artifacts
and Lev_Tut3-v5wi68oh, Lev_Tut3-c739bu81, Lev_Tut3-uetdkcvm and
Lev_Tut3-su076q0m under hp1_mover_resume/Artifacts. The scratch
ordered_fields player also restored lateral motion on the saved platform
in moverfix. These tests cover engine-written worlds. Compatibility with
original Windows saves remains open.

## First campaign transition

Linux x86_64, US retail data-hp1 and the opt-in offline reference
interpreter. Start a game from the title, open the occupied slot in
a new process and keep that choice through scripted travel. No console
travel or map selection. Tests/Hp1Campaign.py shares the climb controls
and adds a longer route with nine jump inputs, two mouse traces and the
original occupied-slot confirmation. Build/CMake/HP2Targets.cmake
registers hp1_first_travel. Docs/OPERATIONS.md, Docs/BEHAVIOR_MATRIX.md,
Build/feature-gates.json and this report record the scope.

The initial direct-map Flipendo probes reached Lev_Tut1b but the frame
count check failed. The first expected 9959 draws and saw 9964. The next
two overcounted by one. The travel and save sequence added five draws.
With an occupied menu slot there is one additional progress draw for
the initial load. Direct F9 restoration did not select the user's slot in
the front end and the script saved to 99. The test instead goes through
the original menu and requires both files for slot 0 to change, with one
save and no new story selection.

The first long standalone menu experiment (open1) ended on signal 15
during the lesson before a fidelity report was written. The isolated
process group in open2 completed on 80ea40c3 with 45013 simulation
steps, 45019 offscreen draws and metadata (1, 0, 5, -1) for LEV_TUT1B.
One extra exploratory process started during an offline comparison
(startup-opol4lci). It was stopped deliberately and reported missing
frames. Its result is excluded. The comparison of recorded samples and
the input sequence check were preparatory work only.

```sh
set -e
b=out/hp1-campaign
d="$b/Testing/HP2/plan-baseline/Artifacts"
cmake -S . -B "$b" >"$d/first-journey-configure.log" 2>&1 || { tail -24 "$d/first-journey-configure.log";exit 1; }
tail -3 "$d/first-journey-configure.log"
set -e
b=out/hp1-campaign
d="$b/Testing/HP2/plan-baseline/Artifacts"
export b d CARGO_BUILD_JOBS=4 CARGO_PROFILE_TEST_DEBUG=0
setsid --wait bash -c '
set -e
for t in hp1_first_travel; do
env -u WAYLAND_DISPLAY ctest --test-dir "$b" --no-tests=error -V -R "^$t$" || { echo "$t failed"; exit 1; }
done
echo "Finished first-journey"' >"$d/first-journey-control.log" 2>&1 || { tail -36 "$d/first-journey-control.log"|cut -c1-340; exit 1; }
grep "Passed\|Failed" "$d/first-journey-control.log"
```

hp1_first_travel passed in 557.37 s on fde2fdfd. The real title created
the opening save. On resuming through the menu, the player negotiated
ledges and collected 26 of 29 bean actors. The HUD item is excluded.
The card rose and disappeared as the pickup finished. This route passed
the first Flipendo round and received a lower grade on the next one.
The scripts selected Lev_Tut1b and returned walking control at the
barrel, with both save files replaced for slot 0. Full marks in this
lesson and later campaign transitions are separate work.

See out/hp1-campaign/Testing/HP2/plan-baseline/Artifacts/first-journey-control.log
and hp1_first_travel/Artifacts/startup-z2e2lkbc and startup-eglnb3af.
Exploratory commands are in campaign-3-probes.txt and campaign-4-probes.txt
under out/hp1-managed/Testing/HP2/hp1_campaign/Artifacts. The next
exploratory run, bridgecast2, selected the new slot in a third process,
moved the barrel twice, rotated the bridge, collected two stars and
saved at savepoint0. A fourth process (bridgecast3) loaded the updated
slot and hit both door switches. These two probes use the local opening
from open2 and are outside the hp1_first_travel verdict.

## Walking and aiming after key release

Linux x86_64, Rust 1.99.1, Release with hp1-reference, local US data-hp1.
The public HP2 walking service, accelerated movement, slopes, moving
zones, collision results and the 60 Hz simulation step must keep their
existing behavior. The HP1 player must come to rest before aiming.

In Lev_Tut1b the player kept moving at the secret switches. At Y near
-9482, friction reduced -0.17578124 to -0.15234374. Subtracting two rounded
world positions recovered -0.17578124 every frame. The moving camera
blocked the upward correction. A manual reload cleared the drift. The
fix in crates/hp2-engine/src/actor_physics_owner.rs and
crates/hp2-engine/src/physic/walk.rs keeps the intended axis speed only
when friction would otherwise be lost entirely and the endpoint exactly
matches the requested move. This applies to a coasting HP1 player on
level ground. Tests/Hp1Campaign.py and Build/CMake/HP2Targets.cmake
add a two-map replay and a data-free numerical contract. This file,
Docs/OPERATIONS.md, Docs/BEHAVIOR_MATRIX.md and Build/feature-gates.json
record evidence without promotion.

The following commands use existing trees. Logs are under each tree's
Testing/HP2/plan-baseline/Artifacts. Exact per-invocation redirections,
scratch builds, player probes and the ledger of private inputs through
bridgecast6 are in out/hp1-managed/Testing/HP2/hp1_campaign/Artifacts/campaign-5-probes.txt.
The entries describe successive revisions and are not one batch to run
on the final tree. Each test's flight records and captures are under
Testing/HP2/<name>/Artifacts in the corresponding tree.

```sh
set -e
export CARGO_BUILD_JOBS=4 CARGO_PROFILE_TEST_DEBUG=0
b=out/hp1-managed
cmake -S . -B "$b"
for t in hp1_courtyard hp1_climb; do
  env -u WAYLAND_DISPLAY ctest --test-dir "$b" --no-tests=error -V -R "^$t$"
done
b=out/linux-x64
cmake -S . -B "$b"
for t in engine_physic_dispatch_contracts engine_physic_walk_contracts; do
  env -u WAYLAND_DISPLAY ctest --test-dir "$b" --no-tests=error -V -R "^$t$"
done
b=out/hp1-managed
cmake -S . -B "$b"
env -u WAYLAND_DISPLAY ctest --test-dir "$b" --no-tests=error -V -R '^hp1_release_aim$'
```

On fde2fdfd, hp1_courtyard and hp1_climb passed in 323.61 and 294.29 s.
The shared dispatch and walking contracts passed three and two cases
respectively. The new hp1_release_aim failed first after 8.08 s at step
506 on Lev_Tut3. Velocity was [45, 180, 0] in units of 1/1024.

```sh
b=out/hp1-managed
CARGO_BUILD_JOBS=4 cmake --build "$b" --target hp1_reference_player
sha256sum "$b/hp1-reference/release/hp2_game_rust"
b=out/linux-x64
cmake -S . -B "$b"
for t in engine_physic_dispatch_contracts engine_physic_walk_contracts engine_hp1_coasting_contracts; do
  env -u WAYLAND_DISPLAY ctest --test-dir "$b" --no-tests=error -V -R "^$t$"
done
b=out/hp1-managed
cmake -S . -B "$b"
for t in hp1_release_aim hp1_tutorial hp1_pawn_visibility hp1_frame_independence; do
  env -u WAYLAND_DISPLAY ctest --test-dir "$b" --no-tests=error -V -R "^$t$"
done
```

On 2b5756d7 the Rust contracts passed seven cases. hp1_release_aim
passed the first map and failed at step 196 in Lev3_DungeonB in 13.71 s.
Velocity was [-90, 11, 0]. The floor normal had X near 6.08e-8. The
revised test for a level floor uses the existing vector tolerance and
still requires unchanged height. After rebuilding with the same commands,
e8518c71715811a8be8811483a0d6853308cd175651a8e4399f62d7b624cef7a
passed all seven Rust cases and the four HP1 tests in 61.48, 92.48,
27.76 and 23.35 s. Fourteen actor, animation, audio and camera samples
matched across 30, 60 and 240 Hz. See walk-before.log, walk-after.log,
walk-normal.log and release-{before,after,normal}-control.log. The
offscreen replays measure simulation agreement. Display rates require a live run.

```sh
b=out/hp1-campaign
cmake -S . -B "$b"
for t in hp1_first_travel hp1_courtyard; do
  env -u WAYLAND_DISPLAY ctest --test-dir "$b" --no-tests=error -V -R "^$t$"
done
```

hp1_first_travel failed in 530.24 s at 16412 on e8518c71. The loop
stopped before the courtyard test. The corrected walk changed yaw by
eight units before the jump. The player landed directly on the ledge
instead of entering FallingMount. The later checkpoints still reached
Lev_Tut1b. See coast-journey-control.log and hp1_first_travel/Artifacts/
startup-ju7a8j78. A shorter replay (ledge1) moved the third jump on
that stretch four steps earlier, confirmed FallingMount at 16412 and
kept the six physical bean counts through 16864. Tests/Hp1Campaign.py
uses that input with all original assertions and sample times intact.
The full route needs a fresh run after the menu load correction below.

## Menu reload and challenge inventory

The slot page, console OPEN and LOADGAME must keep the same inventory for
the same HP1 world. No HP2 repair, fallback or change to the save format
is allowed. Tests used the US data on Linux x86_64 with the experimental
interpreter and offline audio.

After bridgecast4 the first book had two stars. A fresh load through
FESlotPage and a manual save to a different slot (starmenu1) had zero.
OPEN by filename reproduced that result, while LOADGAME 0 kept both
(starf9b). The earlier starf9a probe requested the command during title
initialization and did not save. The staropen diagnostic expected two
extra frames and saw six. Its world was used only to compare the counter.
No failure was counted as a test pass.

The menu opens saveN.usa directly, without the load flag used by the
slot command. Player login could then apply stale travel data. The new
branch in crates/hp2-engine/src/game_travel_owner.rs recognizes the
bare HP1 save name, validates the slot, adds the existing load option,
omits travel inventory and restores the saved level URL after success.
Normal local maps and HP2 keep the old route. Core checks the actual
package against the profile's save root as before.

The diagnostic build slot_url kept both stars on the same menu input.
In the original challenge replay (bridgecast5), the next book recorded
two beans, **one** star and five points. On the revised managed build
(bridgecast6) both the saved player and sidecar recorded two beans,
**three** stars and five points. The nine spell targets and both double
pushes matched the route. All metadata comparisons stayed local.

```sh
set -e
export CARGO_BUILD_JOBS=4 CARGO_PROFILE_TEST_DEBUG=0
b=out/hp1-managed
cmake --build "$b" --target hp1_reference_player
sha256sum "$b/hp1-reference/release/hp2_game_rust"
b=out/linux-x64
cmake -S . -B "$b"
for t in save_slot_recovery_contracts load_map_clock_contracts content_saved_package_admission_contracts save_completion_contracts actor_save_game_exists; do
  env -u WAYLAND_DISPLAY ctest --test-dir "$b" --no-tests=error --output-on-failure -R "^$t$"
done
b=out/hp1-managed
cmake -S . -B "$b"
for t in hp1_save_isolation hp1_save_roundtrip hp1_new_game hp1_courtyard hp1_climb; do
  env -u WAYLAND_DISPLAY ctest --test-dir "$b" --no-tests=error -V -R "^$t$"
done
```

The managed reference executable was
b28c588165a8b403e147d0c4a2427a9c4db1f3ec5ed015d8d65f311f450c8734.
The five shared data-none tests passed in 25.87, 0.29, 0.20, 0.42
and 127.18 s. hp1_save_isolation, hp1_save_roundtrip and hp1_new_game
passed in 11.38, 27.60 and 253.65 s. hp1_courtyard failed in 177.49 s.
The loop stopped there. hp1_climb subsequently passed on its own in
304.64 s. See menu-load.log in the linux-x64 plan-baseline artifacts,
menu-load-build.log, menu-load-control.log and climb-movement-control.log
in the managed plan-baseline artifacts. Probe commands are in
campaign-5-probes.txt as described above. The HP2 retail profile and
Windows-origin snapshots remain unqualified.

## Campaign replay after the walking change

Tests/Hp1Campaign.py retains the grabs, both lesson verdicts, the first
transition and the slot 0 metadata checks. Build/CMake/HP2Targets.cmake
registers hp1_flipendo, which uses the new Tests/Hp1Flipendo.py. The
following command loop was used on the b28c5881 player for each of the
input and observation changes. Logs are in the campaign tree under
Testing/HP2/plan-baseline/Artifacts.

```sh
set -e
b=out/hp1-campaign
cmake -S . -B "$b"
for t in hp1_first_travel hp1_flipendo; do
  env -u WAYLAND_DISPLAY ctest --test-dir "$b" --no-tests=error -V -R "^$t$"
done
```

* menu-first-control.log, startup-t5ij3n_i. The earlier jump satisfied
  the original ledge assertions. hp1_first_travel failed in 545.92 s.
  At step 41383 the second verdict was still playing. The offline audio
  traces show the lengths of the voice clips can differ. The expected
  grade, next map and save were present later in the run.
* manual-grade-control.log, startup-71u4zvt9. The second attempt now
  stops halfway through the gesture. The two grades stayed correct and
  incorrect and the player returned to the cutscene at 41383. The test
  failed after 553.70 s looking up the previous pawn at 42123. The next
  level's pawn was already animating. The revised checks require the
  three remaining physical beans and removal of the lesson trigger
  in the original level at 41383. At 42123 they require the new map,
  its eleven beans, waiting barrel and arrival animation. Both later
  player control checks remain. Both runs stopped before hp1_flipendo.

* arrival-state-control.log, hp1_first_travel/Artifacts/startup-p_odrf9u
  and startup-4wpy13wh. The corrected observations passed in 555.46 s.
  The second process checked 45,013 steps from the occupied slot through
  both spell grades and the new level's autosave. The run checked eleven
  beans in the new world and the return to player control.

## Restoring the second book after the walking change

The Lev_Tut3 sequence must still open the gate, take the star, write
the next checkpoint and descend the stairs from that checkpoint. This
is a standalone route with slot 99. The first transition above uses the
stock menu and slot 0. Tests/Hp1Campaign.py changes the approach,
jump and turn inputs while retaining the switch, gate, inventory,
checkpoint lifetime, location and player state assertions.

The first hp1_courtyard failure in menu-load-control.log (177.49 s)
produced 13,730 of 13,731 expected draws in Lev_Tut3-kvhgd9z0. A
collision interrupted the approach and the second save did not fire.
On Linux x86_64 with US data-hp1, offline audio and b28c5881,
each input revision below used the same command.

```sh
b=out/hp1-managed
cmake -S . -B "$b"
env -u WAYLAND_DISPLAY ctest --test-dir "$b" --no-tests=error -V -R '^hp1_challenge_save$'
```

* gnome-jump-control.log, Lev_Tut3-ez6ig245. Failed at step 13200
  in 181.03 s. The star was still in the pickup state and the book
  was reached late.
* gnome-attack-control.log, Lev_Tut3-6z3nhu04. Moving ahead earlier
  restored both pickup deadlines. The run failed in 193.98 s when
  the reloaded player stopped by a pillar at Y near -8497.
* stairs-heading-control.log, Lev_Tut3-nyhuqq5z, Lev_Tut3-1cfqmthe
  and Lev_Tut3-mjlrilhi. Turning right for one more step on reload
  cleared the pillar. The three processes passed in 199.90 s.

The logs are under Testing/HP2/plan-baseline/Artifacts in the managed
tree. The process directories are under Testing/HP2/hp1_challenge_save/Artifacts,
except for the first failure under Testing/HP2/hp1_courtyard/Artifacts.
The third book and platform require their own checks.

## Shared checks for slot loading and movement

The HP1 walking and menu save fixes must retain shared physics, slot
validation, input release and the compiled HP2 script policy. This
Linux x86_64 check used the linux-x64 preset, Rust 1.99.1 and
data-none. The owners are crates/hp2-engine/src/actor_physics_owner.rs,
crates/hp2-engine/src/physic/walk.rs and
crates/hp2-engine/src/game_travel_owner.rs. Build/CMake/HP2Targets.cmake
registers the coasting test.

```sh
set -e
b=out/linux-x64
d="$b/Testing/HP2/plan-baseline/Artifacts"
cmake -S . -B "$b" >"$d/port-walking-configure.log" 2>&1 || { tail -24 "$d/port-walking-configure.log";exit 1; }
tail -3 "$d/port-walking-configure.log"
set -eo pipefail
b=out/linux-x64
d="$b/Testing/HP2/plan-baseline/Artifacts"
export CARGO_BUILD_JOBS=4 CARGO_PROFILE_TEST_DEBUG=0
for t in engine_physic_dispatch_contracts engine_physic_walk_contracts engine_hp1_coasting_contracts save_slot_recovery_contracts load_map_clock_contracts content_saved_package_admission_contracts save_completion_contracts content_save_profile_contracts paths_bootstrap_contracts input_release_all game_script_mode_contracts; do
env -u WAYLAND_DISPLAY ctest --test-dir "$b" --no-tests=error --output-on-failure -R "^$t$"
done | tee "$d/port-walking.log"
```

All eleven named selections passed. In command order the elapsed times
were 16.35, 1.08, 15.15, 0.51, 0.33, 0.21, 0.39, 0.19, 1.25, 0.33 and
608.94 seconds. See port-walking.log and port-walking-configure.log in
the linux-x64 plan-baseline artifacts. These targeted checks leave the
previous full-suite failures and missing HP2 retail data unresolved.

## Flipendo challenge and broom school

The original menu must keep a single slot through the lesson, challenge
and level changes. A fall must recover the last book without a second
menu selection. Tests/Hp1Flipendo.py uses the controls and opening from
Tests/Hp1Campaign.py and the existing Tests/Hp1Menu.py harness. No
prebuilt save, game content, debug travel or level select is needed.
Build/CMake/HP2Targets.cmake adds the experimental data-hp1 CTest.
Docs/OPERATIONS.md, Docs/BEHAVIOR_MATRIX.md and Build/feature-gates.json
record the extent of the checks.

On Linux x86_64, Release b28c5881, US retail data-hp1, reference
interpreter and offline mixer, hp1_flipendo passed through the third
book in 1136.46 s. This was the second command in the
[updated opening](#campaign-replay-after-the-walking-change) loop.
See out/hp1-campaign/Testing/HP2/plan-baseline/Artifacts/arrival-state-control.log
and the following directories under Testing/HP2/hp1_flipendo/Artifacts
in the same build tree. The first version of this test comprised six
processes and 102,070 replay frames, excluding progress draws.

| Process | Frames | Checked result |
| --- | ---: | --- |
| startup-v1z9qijk | 1,950 | Original new game and slot 0 |
| startup-9yz_ntmb | 45,013 | Tutorial, trade, spell grades and travel |
| startup-4ummh7vn | 16,405 | Two barrel pushes, two switches, bridge rotation and first book with one bean, two stars and five points |
| startup-3t6w9st6 | 13,838 | Gate, secret star, both blocks pushed twice, second book with two beans, three stars and five points |
| startup-onalhclh | 9,113 | Death at 8192, automatic restore by 8470, both slot files unchanged and the unbanked fourth star available again |
| startup-4o38uwek | 15,751 | Seven switch hits, nine jumps, six platform rides and third book with two beans, four stars and five points |

The private bridgecast8 diagnostic expected 9115 draws. Reloading after
death added four more. The named test checks exactly 9119 draws, one
slot selection, two map loads, two pawn possessions and no save.
The platform route starts from the same second book. It checks
contact with each mover, its direction and displacement, airborne
samples, the fourth star and the new slot contents.

The follow-up adds the three gnome targets, both opening doors, a fifth
star, story sequence and transfer to Lev_Tut2. The map has eight star
actors. This route leaves three behind. The first travel probe swing15
expected 9162 draws and recorded 9164. In swing16 the longer run
recorded exactly 14,044 draws for 14,041 frames. Loading the same third
book in startup-4ouqhpjr then passed the new segment's assertions over
10,600 frames and 10,603 draws. The saved metadata has one bean, zero
challenge stars, ten points and the new map. The referee entered
GameTrial and the first two hoops advanced in order. These segment
probes are separate from the six-process CTest above.

## Profile and aiming checks on the campaign build

The US manifest and the existing machine-local loader audit must still
match, and the b28c5881 player must reject unrelated roots and slots.
The separate out/hp1-courtyard tree uses the managed Release executable
and the same data-hp1 root. Copying the earlier local audit into a new
build tree kept its bytes unchanged. No source or golden refresh.

```sh
set -eo pipefail
b=out/hp1-courtyard
d="$b/Testing/HP2/plan-baseline/Artifacts"
mkdir -p "$d"
cmake --preset linux-x64 -B "$b" -DHP1_REFERENCE_PLAYER="$PWD/out/hp1-managed/hp1-reference/release/hp2_game_rust" > "$d/profile.log" 2>&1 || { tail -21 "$d/profile.log"; exit 1; }
grep -E '^HP1_(REFERENCE|TEST|BUILD)' "$b/CMakeCache.txt"
ctest --test-dir "$b" --no-tests=error -N -R '^hp1_courtyard$'
set -e
b=out/hp1-courtyard
mkdir -p "$b/goldens"
test ! -e "$b/goldens/hp1-package-audit.json"
cp out/hp1-managed/goldens/hp1-package-audit.json "$b/goldens/"
cmp out/hp1-managed/goldens/hp1-package-audit.json "$b/goldens/hp1-package-audit.json"
set -e
b=out/hp1-courtyard
d="$b/Testing/HP2/plan-baseline/Artifacts"
export b d CARGO_BUILD_JOBS=4 CARGO_PROFILE_TEST_DEBUG=0
setsid --wait bash -c '
set -e
for t in hp1_package_manifest hp1_loader_manifest hp1_data_admission hp1_save_isolation hp1_release_aim; do
env -u WAYLAND_DISPLAY ctest --test-dir "$b" --no-tests=error -V -R "^$t$" || { echo "$t failed"; exit 1; }
done
echo "Finished profile-walk"' >"$d/profile-walk-control.log" 2>&1 || { tail -36 "$d/profile-walk-control.log"|cut -c1-340; exit 1; }
grep "Passed\|Failed" "$d/profile-walk-control.log"
```

On Linux x86_64 these five selections passed in 0.65, 6.06, 0.61,
11.81 and 66.61 s respectively. See profile.log and
profile-walk-control.log under out/hp1-courtyard/Testing/HP2/plan-baseline/Artifacts.
The extra GPU, live audio and refresh options were off in this tree.

## Continuing from the campaign save

The seventh process of hp1_flipendo must reload the campaign's third
book and advance the same slot through the exit. A shorter diagnostic
starting at the challenge does not establish this. The two full runs
that reached the third book produced byte-identical save files
(SHA-256 prefix fe7b9341fb8d). The earlier bridgecast10 probe used a
different world from an earlier version of the first lesson.

On Linux x86_64 with US data-hp1, Release b28c5881, interpreter, 60 Hz,
640×480 offscreen and offline audio, the first seven-process CTest
failed after 1132.63 seconds. The second cast hit Target1. Only two
gnomes were stunned. The doors stayed shut and the run recorded
10,601 draws instead of 10,603. See broom-arrival-control.log in
out/hp1-managed/Testing/HP2/plan-baseline/Artifacts and
hp1_flipendo/Artifacts/startup-p9g1_cfc in the same test tree.

The fix in Tests/Hp1Flipendo.py changes the player's turn, pitch and
release timing during the second cast. It keeps all three target
identities, three stun checks, intermediate and final door angles,
fifth star pickup, cutscene states, map change and hoop checks.
Running the segment from the actual startup-q5s56lmp checkpoint
passed in hp1_campaign/Artifacts/startup-lbbe6q09. The game reported
10,603 draws and one save to slot 0. The remaining challenge stars
do not carry into the flight lesson. No extra engine changes were
needed for this route.

```sh
set -e
b=out/hp1-managed
cmake -S . -B "$b"
env -u WAYLAND_DISPLAY ctest --test-dir "$b" --no-tests=error -V -R '^hp1_flipendo$'
```

Private commands and input diagnostics through ring13, including the
per-revision log paths for this test, are in
out/hp1-managed/Testing/HP2/hp1_campaign/Artifacts/campaign-6-probes.txt.
The logs refer to successive revisions. The trial routes and local
saves are diagnostic inputs only. An existing diagnostic named
pilot.py ran a separate 1,800-step Quidditch probe during flight
investigation. It supplied no broom lesson evidence.

## Courtyard after the walking change

The standalone Lev_Tut3 route must still unlock both grates, put the two
blocks on their plates, survive two gnome attacks after collecting the
star and load the third book. The fourth process must open the courtyard,
jump onto a moving platform, ride it and jump off to collect the next
star. Tests/Hp1Campaign.py adjusts the controls for the stop after key
release. An extra click had released the first block early. The second
approach now avoids an encounter during the lift. The return path draws
out the gnome twice. Both attacks, hits, pickups by the gnome and the
player's recovery between them are checked. The plate, door, platform,
inventory and save checks keep the same tolerances.

```sh
set -e
b=out/hp1-courtyard
env -u WAYLAND_DISPLAY ctest --test-dir "$b" --no-tests=error -V -R '^hp1_courtyard$'
```

hp1_courtyard passed in 346.12 seconds on Linux x86_64 with the same
US retail data-hp1, Release b28c5881, offline mixer and 60 Hz replay.
See courtyard-route-control.log in the build's
Testing/HP2/plan-baseline/Artifacts and the Lev_Tut3 directories in
Testing/HP2/hp1_courtyard/Artifacts. The four suffixes are j8yljdj8,
tb5b68sh, 8btqw9om and jqzjys8w. Offscreen draw counts were 10,601,
13,731, 11,856 and 3,905. The third process observed separate hits at
8978 and 10182 and consumed the book by 11085. The saved world used
slot 99. It is independent of the slot 0 campaign test.

## Full Flipendo replay to broom school

The corrected exit passed in the full hp1_flipendo CTest on Linux x86_64
with US data-hp1 and the same Release b28c5881 reference player. The
[earlier failure](#continuing-from-the-campaign-save) remains in the log.
No imported checkpoint was used. The title created slot 0 and every
subsequent process received only the two files written by its predecessor,
except the deliberate death and recovery check which must leave both
files unchanged. Tests/Hp1Flipendo.py changed just the input sequence
for the middle cast in the exit room. No binding, door or collision rules
changed for this check.

```sh
set -e
b=out/hp1-managed
cmake -S . -B "$b"
env -u WAYLAND_DISPLAY ctest --test-dir "$b" --no-tests=error -V -R '^hp1_flipendo$'
```

Test 403 passed in 1138.49 seconds. See broom-training-control.log in
Testing/HP2/plan-baseline/Artifacts and the seven startup directories in
Testing/HP2/hp1_flipendo/Artifacts, in order. The suffixes are qwcm4avb,
1p40604h, 16khgdob, nsr21xc9, _4ct9kid, _i_h4nd6 and 20ho3am6.
The game reported 1,951, 45,019, 16,407, 13,840, 9,119, 15,753 and
10,603 offscreen draws. This is 112,670 replay frames plus the loading
draws. The third book matched the earlier run. The final autosave
matched the isolated corrected exit byte for byte. The player reached
the flight trial with one bean and ten points, after the fifth star
and the exit story sequence. This is evidence for the reference
interpreter and the offline mixer. It does not measure display FPS.

## Broom school and the next two lessons

The flight route starts from the save written on entry to Lev_Tut2.
Tests/Hp1BroomSchool.py uses turn, pitch and acceleration keys from the
US bindings. Tests/Hp1Flipendo.py exposes the opening as through_challenge
and checks the exact player class after selecting slot 0. Each lesson
receives the last pair of files, with its world and metadata replaced by
the game. Tests/Hp1SchoolBooks.py applies the lock, mirror and levitation
inputs in Tests/Hp1Campaign.py. The latter now shares the switch route
with separate waits for the encounter. The extracted route with a 323-frame wait matched the
previous standalone switch input byte for byte. The menu route waits 431 frames. Build/CMake/HP2Targets.cmake
registers hp1_broom_school and hp1_school_books.

On Linux x86_64 with US retail data-hp1, offline audio, Release b28c5881,
60 Hz and a 640×480 offscreen target, a first turn sequence in ring7
passed the lesson with 63 of 82 hoops. It expected one progress draw,
but the level change and save brought the total to six. The follow-up
ring8 passed 76. Early acceleration attempts missed turns and ring10
entered GameRedo. Ring13 reached 77. Adjusting the last descent and the
turn back into the courtyard resolved the remaining five. In ring14,
the HUD showed 82 of 82 at 12599. The referee entered GamePass while the
final hoop was disappearing, then GameExit before the next level.
The check requires a single active hoop at each of 82 checkpoints in
order, the final hoop transition and the new pawn in Lev_Tut3. The
campaign slot now contains one bean and 30 house points on arrival.
None of the control sequences need actor edits, a prebuilt world or
level selection.

The isolated lesson check in startup-et4s82wy passed all 14,600
replay frames and 14,606 draws. It used the world from startup-lbbe6q09
which is byte-identical to the autosave of the seven-process run.
A separate continuation used that lesson's result and passed in
startup-b7vl70vm and startup-s1dhfslc. The first checked the correct
and incorrect verdicts, four spell targets, lock consumption, door
angles and the new checkpoint with 35 points. The second checked
four successful gestures, the block on its plate, the switch, moving
gate, star pickup, second book and a return to walking with 85 points.
The earlier classnext3 probe on the shorter flight route lost control
during a turn and missed the book. Waiting for the encounter to finish
kept the turn and jump under player control. The complete inputs and
commands for the isolated checks are in the private campaign ledger.
See flight-all-hoops.log and lesson-continuation.log under
out/hp1-managed/Testing/HP2/hp1_campaign/Artifacts. These results cover
the individual segments. End-to-end CTest outcomes are recorded separately.

## All 82 hoops from a new game

On Linux x86_64, hp1_broom_school passed in 1353.52 seconds using
the same Release interpreter b28c5881, local US retail data-hp1,
640×480 offscreen at 60 Hz and offline audio. The eighth process loaded
the actual slot from the seventh and passed all the hoop, referee,
travel and save checks described above. The eight processes accounted
for 127,270 replay frames and 127,298 offscreen draws including progress
screens. The elapsed test time is wall time for the harness.

```sh
b=out/hp1-campaign
cmake -S . -B "$b"
env -u WAYLAND_DISPLAY ctest --test-dir "$b" --no-tests=error -V -R '^hp1_broom_school$'
```

See Testing/HP2/plan-baseline/Artifacts/first-broom-control.log in that
build. Under Testing/HP2/hp1_broom_school/Artifacts the runs were
startup-yphgst5x, startup-8v4_qh45, startup-y6swjfh5, startup-a7qf1hmu,
startup-jg0wpsy0, startup-_jqdxy7q, startup-sbzy6xno and startup-udpzch5f.
Build/feature-gates.json and Docs/BEHAVIOR_MATRIX.md record this evidence.
Docs/OPERATIONS.md describes the two new campaign tests. HP1 remains
experimental. This replay covers one flight path at a fixed simulation rate.

## Third book and the courtyard exit

The campaign now has a two-process check in Tests/Hp1SchoolExit.py.
It starts from the actual second book and clicks the occupied slot in
both processes. Tests/Hp1Campaign.py shares the grate and first platform
inputs and assertions between that check and the standalone route.
The standalone F9 scripts were compared byte for byte before extraction.
They still check both gnome encounters and the original book metadata.
Build/CMake/HP2Targets.cmake and Docs/OPERATIONS.md add hp1_school_exit
as a separate 12-process test starting at New Game.

The first slot probes classnext20 through classnext22 failed their
save checks. A positional argument in the private driver left the expected
slot change unset. The game had written real new worlds. Their copies
were used only for route finding. Classnext15 ended with status 143
without a verdict. Classnext25 missed the first platform, died and
reloaded, drawing 6,030 frames instead of 6,025. In standalone east9
a successful exit drew 12,150 instead of the predicted 12,147. The
campaign test requires exactly six progress draws for the two loads and
save at the exit. Both files for slot 0 must advance each time.

With the original 85-point files from startup-s1dhfslc, the strict
continuation passed on b28c5881, Linux x86_64, data-hp1, Release
interpreter, 640×480 offscreen, offline mixer and a 60 Hz step. It
used the two modules in the private exit-dev directory before copying
them to Tests. The first process, startup-6f0yygko, checked two grates,
two switches, the raised doors, block placement on both plates and
the third book. The second, startup-cs7o0760, checked the star, four
jumps, progress on both moving platforms, the ledge climb, the exit
and entry door angles, replacement of the old world, control of the
new player and the Lev_Tut3b save with 95 points. Script null reads
including BaseCam.CheckPosition remain visible in the game log.

The exact isolated commands, inputs and first failures are recorded in
campaign-7-probes.txt, courtyard-continuation.log and the corresponding
menu.log files in out/hp1-managed/Testing/HP2/hp1_campaign/Artifacts.
These checks started from a previous run. A complete run from scratch
is a separate qualification.

```sh
b=out/hp1-campaign
cmake -S . -B "$b"
env -u WAYLAND_DISPLAY ctest --test-dir "$b" --no-tests=error -V -R '^hp1_school_exit$'
```

The log is Testing/HP2/plan-baseline/Artifacts/school-exit-control.log in
that tree. The separate hp1_courtyard run after sharing gate_crossing
passed in 357.65 seconds. It used the following command with
shared-gate-control.log in the managed build.

```sh
b=out/hp1-managed
cmake -S . -B "$b"
env -u WAYLAND_DISPLAY ctest --test-dir "$b" --no-tests=error -V -R '^hp1_courtyard$'
```

## Broom timing and width probes

These private probes used the same Lev_Tut2 world from the seven-process
campaign replay and the same keys at equal simulation steps. The build,
data, interpreter and mixer matched hp1_broom_school. See hood1 through
hood5 and windtest1 and windtest2 in campaign-7-probes.txt. The logs and
worlds remain under out/hp1-managed/Testing/HP2/hp1_campaign/Artifacts.
No generated saves, captures or fixture bytes are distributed.

* At 640×480, 30 and 60 Hz matched actor, camera, animation and audio
  records at all 21 checkpoints, including entry into Lev_Tut3. Both
  files for slot 0 were byte-identical. This used 14,600 simulation steps.
* The original 240 Hz probe ended with status 143 before the report.
  It has no verdict.
* At 1120×480 and 60 Hz the same inputs passed the lesson and matched
  the slot metadata. An audio cue differed at step 12,560. An animation
  differed at 13,900 and a shadow location differed at 14,060. The
  saves differed. This is an open width discrepancy.
* At 165 Hz and 640×480 the 40,150-frame probe drew 40,160 frames
  including progress, four more than expected. Player and referee
  positions still matched and the slot held 30 points in Lev_Tut3.
  Audio cues, later animation records and world bytes differed.
  A reduced comparison stopped after 3,200 simulation steps. The
  60 Hz run drew 3,201 frames and used 1,278,111 random draws.
  The 165 Hz run drew 8,805 instead of 8,801 and used 1,275,644
  random draws. The first sampled audio difference occurred at step
  2,900. The discrepancy is present after loading the occupied slot,
  before flight controls begin.

These rates describe fixed replay intervals. The tests do not measure
display throughput or relax the existing frame count checks.

## Two lessons on the same campaign slot

The full hp1_school_books run started from an empty save directory and
passed in 1561.21 seconds on Linux x86_64. It used the Release b28c5881
reference interpreter with US retail data-hp1, offline audio and a
640×480 offscreen target. The opening menu uses its original replay
clock. The campaign continues at a 60 Hz step. The ten processes ran
156,034 replay frames with 156,066 offscreen draws including progress.

```sh
b=out/hp1-courtyard
cmake -S . -B "$b"
env -u WAYLAND_DISPLAY ctest --test-dir "$b" --no-tests=error -V -R '^hp1_school_books$'
```

See Testing/HP2/plan-baseline/Artifacts/school-books-control.log and
Testing/HP2/hp1_school_books/Artifacts in that tree. In order, the
processes ran in startup-af6aqpn6, startup-xnp4q9uc, startup-o9jm0urz,
startup-aoc2mihx, startup-kykdgm2c, startup-ett1f1d8, startup-7v_0ra9x,
startup-dq6gl86t, startup-jyjgfzne and startup-wd_h34tb.

The first eight checked the same progression as hp1_broom_school.
The last two loaded the saved slot through the menu and checked
the original spell verdicts, doors, block, gate, star and both books.
The first book held 35 points and the second held 85.
Tests/Hp1SchoolBooks.py owns the two lessons. Build/feature-gates.json
and Docs/BEHAVIOR_MATRIX.md record the new result. The third book
and courtyard exit have a separate test.

## Lower hall and the first grounds save

The invariant is continuous progress by normal menu input across the two
Lev_Tut3b encounters. The 95-point campaign slot from startup-cs7o0760
was the only starting input to this two-process check. Linux x86_64,
data-hp1, Release interpreter b28c5881, 640×480 offscreen, 60 Hz and the
offline mixer. Tests/Hp1LowerHall.py uses Tests/Hp1Flipendo.py and
Tests/Hp1Menu.py. Build/CMake/HP2Targets.cmake registers hp1_lower_hall
as a separate run from New Game. Docs/OPERATIONS.md describes the route.

The first probes died during the encounter or missed the book. One
defeated the opponent on the same step as the player's death. The first
successful book probes (classnext30 and peeve19) failed the test helper's
expectation that both files change bytes. This book keeps the map, stars,
points and other menu fields identical. Only that case opts into requiring
unchanged metadata bytes with a strictly newer write time, a changed
world, an actual save event and slot validation. The old expectation
remains for all other callers. During the duel an idle player died. A
single return missed. Classnext47 defeated the boss and stayed in the
room, so the expected six progress frames failed. Classnext48 included
the turn and walk to the doors.

The strict continuation passed in startup-kd8xhc6t and startup-0qclxobg.
The first run checked four hits, two player hits, door movement, landing
dialogue, the descent and consumption of savepoint10. The 2,860,083-byte
world matched the first slot 0 probe. Reloading it checked that the book
stayed gone. Four projectiles landed, were picked up and thrown. The
last three hit. The checks then observed control return, the exit scene,
replacement of the old actors, arrival in Lev2_HogFront and the first
grounds save. Its 2,504,223-byte world matched classnext48 and the menu
fields retained 95 points. These are local comparisons of engine saves.
Retail Windows save compatibility remains open.

```sh
set -eo pipefail
d=out/hp1-managed/Testing/HP2/hp1_campaign/Artifacts; mkdir -p "$d"
export HP2_ARTIFACT_DIR="$PWD/$d" PYTHONPATH="$PWD/Tests:$PWD/Build:$PWD/$d" PYTHONDONTWRITEBYTECODE=1
export HOME="$HP2_ARTIFACT_DIR/Home" TMPDIR="$HP2_ARTIFACT_DIR" XDG_CONFIG_HOME="$HP2_ARTIFACT_DIR/Home/.config" XDG_DATA_HOME="$HP2_ARTIFACT_DIR/Home/.local/share" XDG_CACHE_HOME="$HP2_ARTIFACT_DIR/Home/.cache" LC_ALL=C TZ=UTC
mkdir -p "$HOME" "$XDG_CONFIG_HOME" "$XDG_DATA_HOME" "$XDG_CACHE_HOME"
unset WAYLAND_DISPLAY
python3 -B - <<'PY' |tee "$d/hall-book.log"
from road import *
import Hp1LowerHall
w=folder/'startup-cs7o0760'
files=slotfiles(next(w.glob('Home/**/Save0.usa')).parent,0)
saved=Hp1LowerHall.hall_book(binary,root,files)
print('new world',len(saved['Save0.usa']),'metadata',saved['GameSaveInfo0'])
PY
python3 -B - <<'PY' |tee "$d/hall-exit.log"
from road import *
import Hp1LowerHall
w=folder/'startup-kd8xhc6t'
files=slotfiles(next(w.glob('Home/**/Save0.usa')).parent,0)
saved=Hp1LowerHall.hall_exit(binary,root,files)
print('new world',len(saved['Save0.usa']),'metadata',saved['GameSaveInfo0'])
PY
```

The private first command used the identical hall_book function in
exit-dev before installing the module in Tests. The original commands,
probe inputs, first failures and binary builds are in campaign-8-probes.txt
under out/hp1-managed/Testing/HP2/hp1_campaign/Artifacts, with
hall-book.log, hall-exit.log and individual menu.log files. No slots,
images or generated game data are included in the source changes.

```sh
b=out/hp1-managed
cmake -S . -B "$b"
env -u WAYLAND_DISPLAY ctest --test-dir "$b" --no-tests=error -V -R '^hp1_courtyard$'
env -u WAYLAND_DISPLAY ctest --test-dir "$b" --no-tests=error -V -R '^hp1_lower_hall$'
```

After the platform input extraction, hp1_courtyard passed in 366.48
seconds. See Testing/HP2/plan-baseline/Artifacts/platform-inputs-control.log.
The lower-hall check starts with an empty save directory and has a
separate log, lower-hall-control.log.

## Three books from New Game

The twelve-process hp1_school_exit replay passed in 1843.35 seconds.
It kept slot 0 from New Game to the 95-point Lev_Tut3b checkpoint,
including the fall and reload, 82 hoops, both lessons, the last block
puzzle, two moving platforms and the ledge climb. The final process
checked the replacement of the old world and control of the new player.
No direct map launch, manual save or injected world was used. The
invariant and code are described in [third book and courtyard](#third-book-and-the-courtyard-exit).
This result updates Docs/HP1_PORT_STATUS.md, Docs/BEHAVIOR_MATRIX.md and
Build/feature-gates.json. The profile remains experimental.

```sh
b=out/hp1-campaign
cmake -S . -B "$b"
env -u WAYLAND_DISPLAY ctest --test-dir "$b" --no-tests=error -V -R '^hp1_school_exit$'
```

Linux x86_64, data-hp1, Release reference interpreter b28c5881, 640×480,
offline mixer. The driver requested 182,862 ticks across the processes.
The renderer reported 182,902 offscreen draws with the expected extra
loading and save frames. See Testing/HP2/plan-baseline/Artifacts/school-exit-control.log
and Testing/HP2/hp1_school_exit/Artifacts under that build directory.
The process directories, in order, were startup-wwwowr5w, startup-x96sz_55,
startup-twyt_zzx, startup-qth2ilh8, startup-ov2fm_ma, startup-gujpjews,
startup-ngqyv7_z, startup-_z9pbo2t, startup-slh97wkf, startup-jkryai1k,
startup-4q_v_j1o and startup-evlm9vni. This covers an opening portion of
the campaign. No sustained frame rate follows from offscreen counts.

## Presentation between loading and the first level tick

Only a simulation step may initialize a new level's scripted view, effects
and HUD. The HP1 reference feature in crates/hp2-engine/src/console_owner.rs
retains the last simulation value of bDrewWorld on an extra draw. This
corrects the four extra fade draws after the menu closed. In a short
3,200-step comparison, 165 Hz then produced 8,801 offscreen draws.
All 24 sampled records matched 60 Hz, as did the first 400 random
outputs and the total of 1,278,111 calls.

This alone left a second fault. On the full flight, 165 and 240 Hz each
used 7,477,677 random draws, 512 fewer than 60 Hz. Audio differed at
13,900 and animation at 13,900, 14,060 and 14,520. The world files differed.
The 60 Hz run on build 2e517172 matched the original 60 Hz build b28c5881
at all 21 sampled records, the two save files and all 12 image captures.
Private instrumentation recorded the first lasting count difference at
the draw following travel. At 165 Hz two extra presents had already called
into the new level and initiated the save before its first simulation step.

The reference-only state in crates/hp2-engine/src/core_owner.rs is marked
at successful return from game_load_map_owner.rs and cleared as the next
60 Hz step begins in game_tick_owner.rs. In that interval game_draw_owner.rs
keeps the load fade black using the usual viewport lock, clear and blit.
The simulation still runs the original view and HUD callbacks. There are
no map-name checks. On the instrumented build cba7ba14 at 120 Hz, all
21 sampled actor, animation, audio and camera records matched 60 Hz.
Both saves matched, including the 3,174,819-byte world, along with 7,478,189
calls and the first 400 random values. Eleven of twelve captures differed
slightly at equal steps. This comparison includes the replay overlay.
The maximum channel mean absolute difference was 0.154 on a 0–255 scale.

The uninstrumented console change on 2e517172 passed hp1_menu_input
(42.12 s), hp1_save_roundtrip (26.78 s), hp1_new_game (255.89 s) and
hp1_match_outcome (405.48 s). Linux x86_64, data-hp1, reference interpreter.
See out/hp1-reload/Testing/HP2/plan-baseline/Artifacts/reload-base-control.log.
The original wrapper, build and probes are in campaign-8-probes.txt.
All campaign probe ledgers live under the managed hp1_campaign artifacts.

```sh
b=out/hp1-reload
cmake -S . -B "$b"
for t in hp1_menu_input hp1_save_roundtrip hp1_new_game hp1_match_outcome; do
env -u WAYLAND_DISPLAY ctest --test-dir "$b" --no-tests=error -V -R "^$t$"
done
```

Tests/Hp1BroomSchool.py, Tests/Hp1Flipendo.py and Build/CMake/HP2Targets.cmake
add the Linux high-refresh hp1_broom_timing check. An empty directory
and normal inputs produce the starting slot. Each of seven fixed intervals
then gets the same input timeline, 14,600 simulation steps and 21 comparisons
at common boundaries. The test checks the referee, control after travel,
all four record types, both files and the random trace. These are offscreen
checks with deterministic audio. No physical refresh rate is claimed.

```sh
set -e
b=out/hp1-travel
d="$b/Testing/HP2/plan-baseline/Artifacts"
mkdir -p "$d"
cmake --preset linux-x64 -B "$b" -DHP1_BUILD_REFERENCE_PLAYER=ON -DHP1_TEST_HIGH_REFRESH=ON -DHP1_TEST_DXT1_GPU=ON >"$d/travel-configure.log" 2>&1 || { tail -24 "$d/travel-configure.log";exit 1; }
test ! -e "$b/hp1-reference/release"
mkdir -p "$b/hp1-reference"
cp -a --reflink=auto out/hp1-reload/hp1-reference/. "$b/hp1-reference/"
set -e
b=out/hp1-travel
d="$b/Testing/HP2/plan-baseline/Artifacts"
CARGO_BUILD_JOBS=4 cmake --build "$b" --target hp1_reference_player >"$d/travel-build.log" 2>&1 || { tail -30 "$d/travel-build.log"; exit 1; }
tail -4 "$d/travel-build.log"
sha256sum "$b/hp1-reference/release/hp2_game_rust"|tee -a "$d/travel-build.log"
env -u WAYLAND_DISPLAY ctest --test-dir "$b" --no-tests=error -V -R '^hp1_broom_timing$'
cmake -S . -B "$b"
env -u WAYLAND_DISPLAY ctest --test-dir "$b" --no-tests=error -V -R '^hp1_broom_timing$'
```

The build produced 03e11de250bdf77c77c36351847afc225e292eb6418d9604b8da3546298c3882.
The first CTest selection had no test because the executable did not exist
at initial configuration. See broom-travel-control.log. After the required
second configure the named test registered, with its own broom-await-control.log.
The build and control logs are under Testing/HP2/plan-baseline/Artifacts
in out/hp1-travel.

These seven shared data-none tests on linux-x64 passed in command order
in 17.55, 17.09, 5.62, 81.74, 32.10, 0.67 and 5.04 seconds.
See hold-shared.log in the preset's plan-baseline artifacts. The HP2
retail data and the four earlier data-independent failures remain open.

```sh
set -eo pipefail
b=out/linux-x64
d="$b/Testing/HP2/plan-baseline/Artifacts"
cmake -S . -B "$b" >"$d/hold-configure.log" 2>&1 || { tail -21 "$d/hold-configure.log";exit 1; }
export CARGO_BUILD_JOBS=4 CARGO_PROFILE_TEST_DEBUG=0
for t in load_map_clock_contracts console_vm_native_owner_contracts render_console_contracts renderer_hp1_effect_state_contracts skeletal_owner save_slot_recovery_contracts input_release_all; do
env -u WAYLAND_DISPLAY ctest --test-dir "$b" --no-tests=error --output-on-failure -R "^$t$"
done | tee "$d/hold-shared.log"
```

## Flight timing across the first level change

On the Linux reference build 2e517172 with only the menu fix, the first
hp1_broom_timing attempt failed after 1797.50 s. The 30 Hz run matched
60 Hz. At 90 Hz the first failing assertion was animation at step 13,900.
The recorded run also diverged in actor state. It used 7,478,072 random
draws and wrote a 3,174,821-byte world. The 60 Hz run used 7,478,189
and wrote 3,174,819 bytes. The metadata matched. See broom-rate-control.log
in out/hp1-courtyard/Testing/HP2/plan-baseline/Artifacts and the test's
startup-vvverxjb, startup-04wpglm2 and startup-20f_195h directories.

```sh
b=out/hp1-courtyard
cmake -S . -B "$b" -DHP1_TEST_HIGH_REFRESH=ON -DHP1_REFERENCE_PLAYER="$PWD/out/hp1-reload/hp1-reference/release/hp2_game_rust"
env -u WAYLAND_DISPLAY ctest --test-dir "$b" --no-tests=error -V -R '^hp1_broom_timing$'
```

The separate 90 Hz flight probe on 03e11de2 using the same input and slot
matched the 60 Hz reference on all four records at 21 checkpoints, both save
files, the random count and the first 400 outputs. One of the 12 images
differed at step 2,260 by at most 0.037 in channel mean absolute difference.
These are 640×480 offscreen comparisons. See startup-d5kyd3k6 and
startup-d9q5zmfu in out/hp1-managed/Testing/HP2/hp1_campaign/Artifacts
and campaign-9-probes.txt there for the commands. The full seven-rate
test on this build must still finish. Wider flight remains unverified.
On a diagnostic 1120×480 flight, the visible actors matched after
isolating an extra pose evaluation, but audio, animation and the world
save still differed. The diagnostic changes are outside the source patch.

## From New Game to the grounds

The registered hp1_lower_hall replay passed in 2107.38 seconds. It
started in an empty home, passed all prior sections and followed the
original menu and slot 0 through both encounters. The final save was
Lev2_HogFront with 95 house points. Both files matched the prior isolated
continuation byte for byte. Linux x86_64, Release b28c5881, data-hp1,
reference interpreter, 640×480 offscreen, deterministic audio.

```sh
b=out/hp1-managed
cmake -S . -B "$b"
env -u WAYLAND_DISPLAY ctest --test-dir "$b" --no-tests=error -V -R '^hp1_lower_hall$'
```

The 14 processes requested 204,610 ticks. Including loading and save
frames, the renderer recorded 204,658 offscreen draws. See lower-hall-control.log
under Testing/HP2/plan-baseline/Artifacts and the hp1_lower_hall artifacts
under that build. Process directories in order were startup-l91b9k_g,
startup-pxnk2wzf, startup-__mtp2uu, startup-gpucq1bt, startup-398wygo6,
startup-kzj1zj9j, startup-_4uhvzjv, startup-l9cnafi7, startup-r_ndx_kt,
startup-oj0fky_k, startup-nkmqyrl7, startup-k35xwwh1, startup-p89k0rk9
and startup-u1qn5pii. Docs/BEHAVIOR_MATRIX.md and Build/feature-gates.json
record this evidence. The profile remains experimental.

## Garden gates and same-map save

Tests/Hp1Grounds.py and Build/CMake/HP2Targets.cmake extend the route
from the original menu through three lanes to the next book. Docs/OPERATIONS.md
lists the new test. Its 35 checks of the final process cover two conversations,
an entrance door, five stunned snails, six shutters, six sliding panels and
the book's removal. The eleven target identities must also match in order.
The invariant is one changed world, a new write of identical slot metadata
and exactly one save to slot 0. The map name and 95 points stay unchanged.

The initial route stopped at the wall beside the passage. Crossing the
third lane at the gap and turning inside the corridor reached the book.
The discovery run startup-upsf7zwc wrote a 4,124,980-byte world. The
general advancement probe rejected the unchanged menu bytes, as expected
for a same-map book on the same score. The named check opts into the same
strict metadata rewrite contract as the lower hall book. The private
probe does not qualify it. Per-test scripts and logs stay local.

```sh
b=out/hp1-courtyard
cmake -S . -B "$b" -DHP1_TEST_HIGH_REFRESH=ON -DHP1_REFERENCE_PLAYER="$PWD/out/hp1-travel/hp1-reference/release/hp2_game_rust"
env -u WAYLAND_DISPLAY ctest --test-dir "$b" --no-tests=error -V -R '^hp1_grounds$'
```

See grounds-control.log under Testing/HP2/plan-baseline/Artifacts.
The reference binary here is 03e11de2. The independent regression run
below passed on this binary. In order the times were 42.58, 26.13, 29.19,
43.56, 255.03, 587.50 and 388.17 seconds. See hold-regression-control.log
in the plan-baseline artifacts of out/hp1-campaign. This covers menu input,
save/load, random draws, New Game, the first transition and match scoring.

```sh
b=out/hp1-campaign
cmake -S . -B "$b" -DHP1_TEST_HIGH_REFRESH=ON -DHP1_REFERENCE_PLAYER="$PWD/out/hp1-travel/hp1-reference/release/hp2_game_rust"
for t in hp1_menu_input hp1_save_roundtrip hp1_save_timing hp1_render_rng hp1_new_game hp1_first_travel hp1_match_outcome; do
env -u WAYLAND_DISPLAY ctest --test-dir "$b" --no-tests=error -V -R "^$t$" || exit 1
done
```

## Widescreen flight and skeletal animation

The HP1 simulation must see the same mesh poses in the same order at
every aspect ratio. At step 10,064 the narrow and wide Ring40 updates
started with the same 72 particles and used the same random draws
(5,180,252 through 5,182,323). The 214 newly emitted particles occupied
different positions. An extra draw of BroomHoopStage152 on the preceding
wide frame had advanced the emitter's animation history. Bounds diverged
one tick later. The emitter became visible at a different time.

An isolated copy of the wide pass fixed both save files and the random
stream but left a HarryShadow1 difference at steps 14,060 and 14,520.
The remaining difference came from the order of visible poses. The
reference renderer now advances animation for visible skeletal meshes
in the 4:3 traversal alongside the particle updates. It skips vertex
skinning in that traversal. The wider draw uses temporary pose state,
which is cleared when the pass ends. This path requires hp1-reference
and the HP1 data profile.

Changed crates/hp2-engine/src/core_owner.rs, render_world_owner.rs,
render_actor_mesh_owner.rs, render_actor_lod_provider.rs and
render_scene_draw_owner.rs. Tests/Hp1Campaign.py, Tests/Hp1Flipendo.py,
Tests/Hp1BroomSchool.py and Build/CMake/HP2Targets.cmake add the
five-width hp1_broom_aspect replay. Docs/OPERATIONS.md describes the
test. The existing rate comparison keeps its own seven cases.

Independent diagnostic runs at 640, 1120 and 1706 pixels wide matched
at all 21 steps with 7,478,189 random draws, equal initial 400 draws,
and identical world and slot metadata files. These were development
runs on Linux x86_64 using the US profile and offline audio. Private
traces in the hp1_campaign artifacts are excluded from the patch.

```sh
b=out/hp1-scope
cmake --preset linux-x64 -B "$b" -DHP1_BUILD_REFERENCE_PLAYER=ON -DHP1_TEST_HIGH_REFRESH=ON -DHP1_TEST_DXT1_GPU=ON
mkdir -p "$b/hp1-reference"
cp -a --reflink=auto out/hp1-travel/hp1-reference/. "$b/hp1-reference/"
CARGO_BUILD_JOBS=4 cmake --build "$b" --target hp1_reference_player
sha256sum "$b/hp1-reference/release/hp2_game_rust"
cmake -S . -B "$b"
env -u WAYLAND_DISPLAY ctest --test-dir "$b" --no-tests=error -V -R '^hp1_broom_aspect$'
```

The release build reused the local Cargo cache in a separate build
directory. The executable SHA-256 is
`811d4e33d73798f80e5e13d49d33306042d322e6add807dbe1d9ec7c06bed75c`.
The comparison run used the previous 03e11de2 executable. See
scope-build.log, flight-width-control.log and flight-width-before-control.log
in the respective Testing/HP2/plan-baseline/Artifacts directories.

```sh
b=out/hp1-campaign
cmake -S . -B "$b" -DHP1_TEST_HIGH_REFRESH=ON -DHP1_REFERENCE_PLAYER="$PWD/out/hp1-travel/hp1-reference/release/hp2_game_rust"
env -u WAYLAND_DISPLAY ctest --test-dir "$b" --no-tests=error -V -R '^hp1_broom_aspect$'
```

On the shared Linux preset renderer_hp1_effect_state_contracts passed
in 27.32 s and engine_actor_anim in 181.15 s. The next test, mesh_owner,
failed in 29.47 s at mesh_owner.rs:620 on missing prototype metadata.
No replacement data was used. The three independent data-none checks
skeletal_owner, render_console_contracts and load_map_clock_contracts
passed in 1.43, 0.25 and 0.44 s. The Rust formatting check also shows
existing differences throughout the five files. No full-file reformat
was applied. The missing HP2 data still prevents HP2 qualification.

```sh
b=out/linux-x64
cmake -S . -B "$b"
export CARGO_BUILD_JOBS=4 CARGO_PROFILE_TEST_DEBUG=0
for t in renderer_hp1_effect_state_contracts engine_actor_anim mesh_owner skeletal_owner render_console_contracts load_map_clock_contracts; do
env -u WAYLAND_DISPLAY ctest --test-dir "$b" --no-tests=error --output-on-failure -R "^$t$" || break
done
for t in skeletal_owner render_console_contracts load_map_clock_contracts; do
env -u WAYLAND_DISPLAY ctest --test-dir "$b" --no-tests=error --output-on-failure -R "^$t$" || break
done
for f in crates/hp2-engine/src/{render_world_owner,render_actor_mesh_owner,render_actor_lod_provider,render_scene_draw_owner,core_owner}.rs; do
rustfmt --check --edition 2024 --config skip_children=true "$f"
done
```

The shared logs are scope-shared.log and scope-shared-cont.log.
The separate regression group on the new reference player uses
scope-width-control.log in the out/hp1-aspect plan-baseline artifacts.

```sh
b=out/hp1-aspect
cmake --preset linux-x64 -B "$b" -DHP1_TEST_HIGH_REFRESH=ON -DHP1_REFERENCE_PLAYER="$PWD/out/hp1-scope/hp1-reference/release/hp2_game_rust"
for t in hp1_wide_effects hp1_wide_cutscene hp1_match_aspect hp1_wingardium hp1_wide_lesson hp1_widescreen_projection hp1_pawn_visibility hp1_frame_independence hp1_match_timing; do
env -u WAYLAND_DISPLAY ctest --test-dir "$b" --no-tests=error -V -R "^$t$" || break
done
```

## Through the hedge garden

The replay must restore the book beyond the three snail gates. In
Tests/Hp1Greenhouse.py it lifts the block twice, verifies the first
placement leaves the plate up, and observes the plate sink and the gate
turn. It follows the conversation through the archway, checks the switch
to Lev2_Inc_A and expects a fresh slot 0 containing 95 points. It stops
while the classroom template is displayed. Build/CMake/HP2Targets.cmake
registers hp1_greenhouse and Docs/OPERATIONS.md records its scope.

A direct continuation from the book on the 811d4e33 build passed in
startup-gcd90np1. The run checked 23 actor samples in 12,324 ticks and
12,330 offscreen draws. The world (3,716,932 bytes) and the 28-byte
metadata matched the earlier startup-1yaz891u continuation on b28c5881.
Both used the original menu. Missed turns in the earlier attempts could
leave the player against a hedge or a pillar. Adjusting the player inputs
cleared the two openings. This changed no game code or save data.
A separate exploratory run on the resulting slot in startup-sk9s2wfb
passed all four Incendio rounds. It wilted both plants and opened both
door panels. It did not reach the next book.

```sh
b=out/hp1-story
cmake --preset linux-x64 -B "$b" -DHP1_TEST_HIGH_REFRESH=ON -DHP1_REFERENCE_PLAYER="$PWD/out/hp1-scope/hp1-reference/release/hp2_game_rust"
env -u WAYLAND_DISPLAY ctest --test-dir "$b" --no-tests=error -V -R '^hp1_greenhouse$'
```

See greenhouse-control.log in Testing/HP2/plan-baseline/Artifacts for
the separate New Game run. The private exploratory commands, including
the diagnostic builds and the continuation from the book, are indexed
in campaign-10-probes.txt under
out/hp1-managed/Testing/HP2/hp1_campaign/Artifacts. Only source, input
sequences, public identifiers and test outcomes belong in the port.

## Flight at seven presentation rates

On Linux x86_64 the corrected 03e11de2 interpreter passed hp1_broom_timing
in 3328.22 s. The first 90 Hz failure and the change to the first draw
after travel are recorded above. The exact CTest invocation was

```sh
b=out/hp1-travel
env -u WAYLAND_DISPLAY ctest --test-dir "$b" --no-tests=error -V -R '^hp1_broom_timing$'
```

Seven processes created the broom-school save from the stock menu.
Another seven reloaded it at 640×480 for 14,600 simulation steps each.
The runs at 30, 60, 90, 120, 144, 165 and 240 Hz matched the 21 actor,
animation, camera and audio samples. All had 7,478,189 random draws,
identical first 400 outputs, the same 3,174,819-byte world and the
same 26-byte menu file. Across all 14 processes the driver requested
319,260 frames and recorded 326,624 offscreen draws, including progress
draws and the intermediate 30 Hz simulation renders. See broom-await-control.log
in Testing/HP2/plan-baseline/Artifacts and broom-timing.json under
Testing/HP2/hp1_broom_timing/Artifacts. Docs/BEHAVIOR_MATRIX.md and
Build/feature-gates.json record the outcome. The profile stays experimental.

This check compares simulation state. It makes no physical refresh or
pixel identity claim. A separate comparison of the 12 PNGs per run found
up to 23.679 mean absolute error in one 8-bit channel at 30 Hz. The capture
counter includes loading pictures, uses zero-based indices and skips
intermediate draws without a blit. At 2,260, 3,960 and 4,000 simulation
steps the 30 Hz images matched the preceding 60 Hz image exactly. The
time labels on the images need separate alignment. None of the simulation
comparisons used these images.

## Fifteen processes through the garden gates

On Linux x86_64, hp1_grounds passed in 2736.74 s on 03e11de2 with
data-hp1, the reference interpreter and a 60 Hz offline replay. The
command under [Garden gates and same-map save](#garden-gates-and-same-map-save)
started from New Game. It requested 219,334 ticks over 15 processes
and recorded 219,384 offscreen draws. The final 14,724 ticks and 35
samples include all three lanes. World and menu bytes in
out/hp1-courtyard/Testing/HP2/hp1_grounds/Artifacts/startup-601i3gft
matched startup-upsf7zwc. The new world contains 4,124,980 bytes.
The refreshed 31-byte menu record still shows 95 points.
Docs/BEHAVIOR_MATRIX.md and Build/feature-gates.json record this
result without changing gate state.

## Three greenhouse books

Tests/Hp1Incendio.py, Tests/Hp1Herbology.py and Build/CMake/HP2Targets.cmake
add two longer checks on the same slot. Docs/OPERATIONS.md lists their
scope. The Linux reference player 811d4e33 replayed the following
continuations using the original menu, US HP1 data, a 60 Hz step and
offline audio. Each continuation read the previous real save. Both output
files matched the separate b28c5881 discovery runs byte for byte.

| Book in Lev2_Inc_A | Process | Ticks | Draws | Samples | World bytes | Points | Stars |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| First | startup-a493dv0l | 13,091 | 13,093 | 28 | 3,890,217 | 145 | 0 |
| Second | startup-b4cfy9u2 | 6,534 | 6,536 | 29 | 3,814,510 | 145 | 1 |
| Third | startup-jflfaomz | 4,704 | 4,706 | 21 | 3,745,608 | 145 | 1 |

The first attempt at the tracing path scored 87. Adjusting only mouse
movement completed all four rounds. Two casts wilted both plants and
a switch opened both door panels. The next replay checked knockback
and stun for three gnomes, the plant switch, the first star and the
book. The third checked both locks, the two pairs of moving doors,
both Doxies and the next book. That last save must replace the world
and freshly rewrite identical 28-byte metadata. A probe expecting a
changed menu record rejected this legitimate same-map save. The test
uses the existing strict timestamp and content check for this case.

The full runs start with a new save directory. Their results are
tracked separately from the three direct continuations.

```sh
b=out/hp1-flame
cmake --preset linux-x64 -B "$b" -DHP1_TEST_HIGH_REFRESH=ON -DHP1_REFERENCE_PLAYER="$PWD/out/hp1-scope/hp1-reference/release/hp2_game_rust"
env -u WAYLAND_DISPLAY ctest --test-dir "$b" --no-tests=error -V -R '^hp1_incendio$'
b=out/hp1-campaign
cmake -S . -B "$b" -DHP1_TEST_HIGH_REFRESH=ON -DHP1_REFERENCE_PLAYER="$PWD/out/hp1-scope/hp1-reference/release/hp2_game_rust"
env -u WAYLAND_DISPLAY ctest --test-dir "$b" --no-tests=error -V -R '^hp1_herbology$'
```

See incendio-control.log and herbology-control.log in each build's
Testing/HP2/plan-baseline/Artifacts and each test's own Artifacts
directory for the New Game replays. Exact isolated commands for the
local continuations, file comparisons, tracing trials and diagnostic
builds are in campaign-11-probes.txt under
out/hp1-managed/Testing/HP2/hp1_campaign/Artifacts. That directory also
holds the discovery runs startup-rgp0akel, startup-pc81_tqk and
startup-nzyo4tpx. No saved world or frame is part of the distribution.

## Matching flight captures by simulation step

Tests/Hp1BroomSchool.py now samples the 12 images on the same side
of each simulation boundary. Frame indices start at zero. Two extra
progress blits during menu loading shift each requested index by one.
At 30 Hz the intermediate simulation render has no separate blit.
The earlier comparison used a neighboring frame. In startup-h1jh9n8j
and startup-7n9bejsy, the 60 and 30 Hz captures matched exactly at all
12 aligned indices. A deliberate one-frame shift failed the new check
at step 2260 with a mean absolute error of 1.9822 in one channel.
The limit is 1.0 per channel. State, audio, random and save checks
remain required. The seven-rate run writes its per-step errors to
broom-timing.json. Its separate log is timed-images-control.log.

```sh
b=out/hp1-pacing
cmake --preset linux-x64 -B "$b" -DHP1_TEST_HIGH_REFRESH=ON -DHP1_REFERENCE_PLAYER="$PWD/out/hp1-scope/hp1-reference/release/hp2_game_rust"
env -u WAYLAND_DISPLAY ctest --test-dir "$b" --no-tests=error -V -R '^hp1_broom_timing$'
```

The earlier command for hp1_broom_aspect reproduced the first failure
on 03e11de2 in 2125.05 s. Audio diverged at step 12560 in the 1120×480
run startup-sm40d4jb. The separate 811d4e33 regressions all passed in
out/hp1-aspect, recorded in scope-width-control.log. Elapsed seconds
were 28.86 for hp1_wide_effects, 37.29 for hp1_wide_cutscene, 233.01
for hp1_match_aspect, 866.03 for hp1_wingardium, 52.88 for hp1_wide_lesson,
42.55 for hp1_widescreen_projection, 40.63 for hp1_pawn_visibility,
44.65 for hp1_frame_independence and 303.86 for hp1_match_timing.
See [Widescreen flight and skeletal animation](#widescreen-flight-and-skeletal-animation)
for the commands. These measure offscreen behavior only.

## Widescreen broom trial

The 811d4e33 reference interpreter passed hp1_broom_aspect in
2669.71 s on Linux x86_64. The [earlier command](#widescreen-flight-and-skeletal-animation)
used the high-refresh build with data-hp1 at a fixed 60 Hz.
The 12 processes requested 185,670 ticks and recorded 185,722
offscreen draws. Each flight had the same 21 gameplay samples,
audio, 7,478,189 random draws, first 400 outputs, 3,174,819-byte world
and 26-byte slot metadata. This covers the previous 1120×480 failure.
The five widths were 640, 1120, 854, 768 and 1706 pixels at 480 high.
Screenshots at different widths naturally cover different horizontal
areas. No cross-width pixel equality or physical refresh is claimed.

See flight-width-control.log in out/hp1-scope/Testing/HP2/plan-baseline/Artifacts
and broom-aspect.json under Testing/HP2/hp1_broom_aspect/Artifacts.
Build/feature-gates.json and Docs/BEHAVIOR_MATRIX.md record this
evidence. The reference profile remains experimental.

## Greenhouse doors and floors

On HP1, high shadow detail on an ordinary BSP surface must keep its
base texture and lightmap. HP2 has its own spell visibility policy.
The first hp1_surface_lighting run on 811d4e33 failed in 8.05 s.
The 640×480 door at frame 120 had a mean luminance of 0.45 in
Lev2_Inc_A-dwogqnos. The gravel and grass were black in both views.

An instrumented build in the private hp1_campaign artifacts showed
valid, nonzero texture and lightmap samples. Both the grass and the
door had flag 0x00800000 and reached DrawComplexSurface with zero
alpha. The shared draw code considered either bit in 0x00800040
sufficient to enter the Lumos branch. The projection and texture
decoder were working. In crates/hp2-engine/src/render_corona_owner.rs,
the HP1 draw owner now identifies a Lumos surface only when the
combined flag is present. The existing flags still reach ordinary
drawing. The HP2 path keeps its previous eligibility and alpha policy.

A local inspection of the largest world model in each map counted
100,021 BSP surfaces. 733 on 23 maps carried the high shadow detail
bit alone, including 170 on Lev2_Inc_A. Another 41 had only the
modulated bit. None had both. This counts flags, not visible defects.
The first diagnostic script attempted to print the maximum vertex
index of Entry's empty model. Allowing an empty diagnostic index
reported that model's zero rows and let the inspection cover all 41.

Tests/Hp1Menu.py and Build/CMake/HP2Targets.cmake register the new
data-hp1 test. It inspects the door, gravel and grass in two views
during the original camera move. Each patch must have both brightness
and texture contrast. The corrected reference player passed in 12.61 s.
Both widths produced the following measurements in the central 4:3 area.
These values report the run, with no new golden.

| Frame | Door mean / deviation | Gravel | Grass |
| ---: | ---: | ---: | ---: |
| 120 | 158.54 / 58.51 | 88.17 / 21.50 | 16.01 / 3.95 |
| 180 | 153.08 / 59.35 | 89.59 / 21.87 | 23.07 / 7.36 |

Linux x86_64, Rust 1.99.1, release interpreter, US data-hp1, WGPU,
60 Hz fixed input and presentation timeline, offscreen. The production
test build has SHA-256
`adf725d7db74fa971bc1dfbb979c701d9817f1a6d94e7848087b88a80f5a449c`.
The new check samples 640×480 and 1120×480. See Lev2_Inc_A-90os3cqg
and Lev2_Inc_A-asqetn72 in out/hp1-light/Testing/HP2/hp1_surface_lighting/Artifacts.
The separate diagnostic captures remained private, including the
same frame 826 in Lev2_Inc_A-hhvrvhuq and Lev2_Inc_A-aek48_4j
before and after the fix. The latter shows the grass, benches and trunk.

```sh
b=out/hp1-courtyard
cmake -S . -B "$b" -DHP1_TEST_HIGH_REFRESH=ON -DHP1_REFERENCE_PLAYER="$PWD/out/hp1-scope/hp1-reference/release/hp2_game_rust"
env -u WAYLAND_DISPLAY ctest --test-dir "$b" --no-tests=error -V -R '^hp1_surface_lighting$'

b=out/hp1-light
cmake --preset linux-x64 -B "$b" -DHP1_BUILD_REFERENCE_PLAYER=ON -DHP1_TEST_HIGH_REFRESH=ON -DHP1_TEST_DXT1_GPU=ON
mkdir -p "$b/hp1-reference"
cp -a --reflink=auto out/hp1-scope/hp1-reference/. "$b/hp1-reference/"
CARGO_BUILD_JOBS=4 cmake --build "$b" --target hp1_reference_player
sha256sum "$b/hp1-reference/release/hp2_game_rust"
cmake -S . -B "$b"
for t in hp1_surface_lighting hp1_wide_cutscene hp1_wide_lesson hp1_widescreen_projection hp1_wide_effects hp1_lesson_target hp1_smoke hp1_extended_smoke; do
env -u WAYLAND_DISPLAY ctest --test-dir "$b" --no-tests=error -V -R "^$t$" || break
done

b=out/linux-x64
export CARGO_BUILD_JOBS=2 CARGO_PROFILE_TEST_DEBUG=0
for t in render_lumos_contracts renderer_light_manager_contracts render_console_contracts renderer_hp1_effect_state_contracts engine_actor_anim; do
env -u WAYLAND_DISPLAY ctest --test-dir "$b" --no-tests=error --output-on-failure -R "^$t$" || break
done

b=out/hp1-courtyard
cmake -S . -B "$b" -DHP1_TEST_HIGH_REFRESH=ON -DHP1_REFERENCE_PLAYER="$PWD/out/hp1-light/hp1-reference/release/hp2_game_rust"
for t in hp1_timeline_sweep hp1_desktop_sweep; do
env -u WAYLAND_DISPLAY ctest --test-dir "$b" --no-tests=error -V -R "^$t$" || break
done
```

The five shared tests passed in order in 0.40, 100.35, 0.34, 29.83
and 280.37 seconds. These use data-none. The new HP1 build also
passed hp1_wide_cutscene in 49.35 s, hp1_wide_lesson in 68.47 s,
hp1_widescreen_projection in 49.58 s and hp1_wide_effects in 47.38 s.
The longer regressions and map sweeps have separate results.
Logs in each build's Testing/HP2/plan-baseline/Artifacts are
surface-before-control.log, light-build.log, surface-after-control.log,
light-shared.log and lit-sweep-control.log. Private commands and probes
are indexed in campaign-11-probes.txt and campaign-12-probes.txt in
out/hp1-managed/Testing/HP2/hp1_campaign/Artifacts. Docs/OPERATIONS.md,
Docs/BEHAVIOR_MATRIX.md and Build/feature-gates.json describe the new
check. No HP2 data was supplied and no gate changed state.

## From New Game to the greenhouse

The 811d4e33 release interpreter passed hp1_greenhouse in 2992.86 s
with US HP1 data on Linux x86_64. The [original command](#through-the-hedge-garden)
requested 231,658 ticks and recorded 231,714 offscreen draws across
16 processes at a fixed 60 Hz. The final process checked 23 samples,
including the two lifts, the plate, the gate and arrival in Lev2_Inc_A.
The 3,716,932-byte world and 28-byte menu file matched startup-gcd90np1
exactly. See startup-5hpa8fnf in
out/hp1-story/Testing/HP2/hp1_greenhouse/Artifacts and greenhouse-control.log
under Testing/HP2/plan-baseline/Artifacts. The menu still shows 95 points.
This result stops at the start of the lesson.

## Shared and HP1 checks after the lighting change

On adf725d7, hp1_lesson_target passed in 219.13 s, hp1_smoke
in 44.40 s and hp1_extended_smoke in 104.83 s. The 41-map
hp1_timeline_sweep passed in 325.52 s. The [lighting commands](#greenhouse-doors-and-floors)
use separate builds for the two smoke tests and the sweeps. Each report
showed data-hp1, a pass, and exactly the requested presented frames
with zero occluded, outdated or failed frames. The three startup maps
presented 360 frames, the seven extended maps presented 840 and the
41-map timeline presented 9,840. The 41 unique names matched the
retail map directory. See wgpu-smoke-report.json in each map's
wgpu-smoke-* directory under that test's Artifacts. These counts
do not measure physical refresh.

The shared HP2 build completed hp2_verification_binaries. Its separate
data-none run covers the 304 registered names, including the five
already checked in light-shared.log. After importer_parity passed,
the local result recorder tried to relativize an absolute path against
a relative build directory. It kept the original test log, resolved the
base path and continued with the next name. The first test failure was
core_script_execution_disabled (0.47 s), the existing bootstrap
declaration failure at script_execution_disabled.rs line 167. No
authentication or declaration rule was relaxed. This is a build result
and partial regression evidence. HP2 retail and prototype roots remain
absent.

```sh
b=out/linux-x64
CARGO_BUILD_JOBS=2 cmake --preset linux-x64
CARGO_BUILD_JOBS=2 cmake --build "$b" --target hp2_verification_binaries --parallel 1
sha256sum out/linux-x64/{hp2_import,hp2_game_rust,hp2_ucc_rust}
ctest --test-dir "$b" --show-only=json-v1 -L '^data-none$'
# One exact selection per remaining registered name, with t set by the local runner.
CARGO_BUILD_JOBS=2 CARGO_PROFILE_TEST_DEBUG=0 env -u WAYLAND_DISPLAY ctest --test-dir "$b" --no-tests=error --output-on-failure -R "^$t$"
```

Shared hashes begin 87284392 (import), 2f2dcc1d (game), 59dc3b88
(UCC). See garden-hp2-build.log, light-shared.log and light-data-none.tsv
under out/linux-x64/Testing/HP2/plan-baseline/Artifacts. Individual
logs are in each test's Artifacts/light-data-none.log. The exact
driver commands are indexed in campaign-11-probes.txt and
campaign-12-probes.txt.

The adf725d7 hp1_desktop_sweep passed in 603.47 s. All 41 maps
presented 120 frames each with no failures, occlusion or outdated
frames (4,920 total). The script compared the names against the
US map directory. See lit-sweep-control.log in
out/hp1-courtyard/Testing/HP2/plan-baseline/Artifacts.

engine_world_collision_contracts failed in 3.91 s. The 104 skeletal
differences were seven for apply_anim, eight for bounds, 86 for frame
and three for root. The extracted 108 lines matched 1f8aa95 byte
for byte, including the four summaries. No fixture changed.

```sh
set -eo pipefail
b=out/linux-x64/Testing/HP2
d="$b/plan-baseline/Artifacts"
s="$b/engine_world_collision_contracts/Artifacts/light-data-none.log"
grep -E '^case [0-9]+:|^[a-z_]+: [0-9]+ mismatching fields' "$s" > "$s.skeletal"
wc -l "$s.skeletal"
sha256sum "$s.skeletal"
cmp "$d/shape-baseline.log.skeletal" "$s.skeletal" && echo 'Match to 1f8aa95'
```

## Flight image regression at 120 Hz

The [strengthened hp1_broom_timing command](#matching-flight-captures-by-simulation-step)
failed after 2381.23 s on 811d4e33. The first 120 Hz capture
in startup-mk7lwcno had a worst channel mean absolute difference
of 1.2851 at step 2260. The limit is 1.0. All 12 images matched
at 30 Hz. The highest difference at 90 Hz was 0.0397. The check
had already matched 21 simulation samples, RNG and the saved
files at 120 Hz. Later rates were not run in this attempt. The
earlier seven-rate gameplay evidence stands. The current test
is counted as a failure until the image comparison also passes.
See timed-images-control.log and the partial broom-timing.json
in the pacing build. No limit or gameplay check changed.

## Incendio from New Game

The [hp1_incendio command](#three-greenhouse-books) passed on the Linux
811d4e33 interpreter in 2874.97 s. The US data-hp1 replay requested
244,749 simulation steps and recorded 244,807 offscreen draws in 17
processes at 60 Hz. The result covers four rounds from the stock menu,
both plants, the switch and the first book. All 28 samples in the last
process passed. Both files in startup-25kdy6xz matched the earlier
startup-a493dv0l continuation byte for byte. The 3,890,217-byte world
and 28-byte menu record held 145 points. See incendio-control.log
under out/hp1-flame/Testing/HP2/plan-baseline/Artifacts and the replay
directory under Testing/HP2/hp1_incendio/Artifacts.

## The tree and the courtyard

The invariant for Tests/Hp1Rain.py is a single slot through the
fourth book and out of Lev2_Inc_A. The player must be able to reach
the new map using the original controls, spells and saved state.
Build/CMake/HP2Targets.cmake registers hp1_rain. Docs/OPERATIONS.md
and Docs/BEHAVIOR_MATRIX.md record its scope. Build/feature-gates.json
records hp1_incendio. The gate remains experimental.

Two continuations from the third book passed using the occupied menu
slot and offline audio at 60 Hz on Linux x86_64 with US retail data.
The tree climb and jump used 811d4e33. The courtyard used adf725d7.
The following saves matched separate b28c5881 discovery runs byte
for byte, including the new 28-byte menu records.

| Stage | Run | Comparison | Steps | Draws | Samples | World bytes | Stars |
| --- | --- | --- | ---: | ---: | ---: | ---: | ---: |
| Fourth book | startup-sfzcm9nl | startup-ivl3g5ic | 4,533 | 4,535 | 22 | 3,684,778 | 2 |
| Lev2_Inc_B | startup-c1sfqeby | startup-hzarvnvc | 9,940 | 9,946 | 30 | 2,706,089 | 3 |

The first route checks the entrance, climbs, spiral steps, second star
and save. In the next room four gnomes were knocked back and stunned.
In one attempt the second block drifted toward the third piston.
Turning during the lift placed one block on each piston. The test checks
all three lifts and positions, the barrier, the wall switch and paired
exit doors. The third star and a cutscene led to Lev2_Inc_B, which
saved 145 points in slot 0. The full run starts with an empty user
directory and is assessed separately.

```sh
b=out/hp1-story
cmake --preset linux-x64 -B "$b" -DHP1_TEST_HIGH_REFRESH=ON -DHP1_REFERENCE_PLAYER="$PWD/out/hp1-light/hp1-reference/release/hp2_game_rust"
env -u WAYLAND_DISPLAY ctest --test-dir "$b" --no-tests=error -V -R '^hp1_rain$'
```

See rain-control.log under Testing/HP2/plan-baseline/Artifacts.
Direct runs and the exact diagnostic commands are under
out/hp1-managed/Testing/HP2/hp1_campaign/Artifacts, in the named
directories and campaign-12-probes.txt and campaign-13-probes.txt.

## Counting presented images in broom school

The [first failure](#flight-image-regression-at-120-hz) came from
comparing different simulation steps. The old comment about two
extra blits was wrong. In crates/hp2-launcher/src/reporters/fidelity.rs
after_tick counts completed host ticks starting at one. In
crates/hp2-wgpu/src/capture.rs the first presented index is zero.
The slot load replaces a client draw. At 30 Hz that draw would have
been on an intermediate simulation step without a blit. In this
route only that rate has one additional blit after the slot load.

The first short probe assumed two additional draws. It failed the
draw tally at 8,101 instead of 8,102. Subsequent probes used the
observed single additional draw before departure. HP2_RON_RENDER_TRACE
and HP1_CLOCK_TRACE on 811d4e33 distinguished blits from offscreen
draws and compared level time after the same number of simulation
steps. Over 14,600 steps, the counts were 7,301 blits at 30 Hz,
14,600 at 60 Hz and 29,200 at 120 Hz. The same index correction held
after departure and the autosave. For the 12 aligned captures the
worst channel mean absolute error against 60 Hz was zero at 30 Hz
and 0.15987 at 120 Hz. The limit remains 1.0. See startup-rxdbu5uk,
startup-r2v60b7m and startup-c9jr6p20 in the local campaign artifacts.

Tests/Hp1BroomSchool.py now checks the requested boundaries are whole
frames, uses the completed tick count minus one plus the slot blit
when applicable, and writes all indices to the result. Simulation,
audio, input, random stream, save and image checks remain in place.
The seven-rate test is in progress on adf725d7.

```sh
b=out/hp1-aspect
cmake --preset linux-x64 -B "$b" -DHP1_TEST_HIGH_REFRESH=ON -DHP1_REFERENCE_PLAYER="$PWD/out/hp1-light/hp1-reference/release/hp2_game_rust"
env -u WAYLAND_DISPLAY ctest --test-dir "$b" --no-tests=error -V -R '^hp1_broom_timing$'
```

See boundary-control.log in Testing/HP2/plan-baseline/Artifacts
and broom-timing.json in Testing/HP2/hp1_broom_timing/Artifacts.

## Shared Linux suite after the lighting fix

The [exact data-none selections](#shared-and-hp1-checks-after-the-lighting-change)
produced 299 passes and five failures for 304 distinct CTest names
on the Unix Makefiles preset. The first two failures are documented
above. native_free_import, native_free_ucc and native_free_game all
stopped because the inspector requires a Ninja build graph. The
five previously run shared checks are logged in light-shared.log
beside light-data-none.tsv. The initial log verifier looked for this
shared log at the build root. After resolving the five relative paths
against the ledger directory it verified all 304 names against CTest
and the original logs. This did not rerun any test.

A separate Ninja build uses a fresh codemodel query and the same five
pinned source trees in its own _deps directory. Each source copy was
compared recursively before the offline configuration. An independent
rebuild on the regular preset covers the full shared binary target.

The command ledger in campaign-13-probes.txt contains the complete
guard and shared build commands. Both use CARGO_BUILD_JOBS=2, the
linux-x64 preset and the hp2_verification_binaries target with
--parallel 1. Each provenance test uses an exact CTest name.

```sh
b=out/hp1-guard
mkdir -p "$b/.cmake/api/v1/query" "$b/_deps"
touch "$b/.cmake/api/v1/query/codemodel-v2"
for f in zlib bzip2 xz libarchive corrosion; do
    cp -a --reflink=auto "out/linux-x64/_deps/hp2_$f-src" "$b/_deps/"
    diff -qr "out/linux-x64/_deps/hp2_$f-src" "$b/_deps/hp2_$f-src"
done
cmake --preset linux-x64 -G Ninja -B "$b" -DFETCHCONTENT_FULLY_DISCONNECTED=ON
CARGO_BUILD_JOBS=2 cmake --build "$b" --target hp2_verification_binaries --parallel 1
for t in native_free_import native_free_ucc native_free_game; do
    env -u WAYLAND_DISPLAY ctest --test-dir "$b" --no-tests=error -V -R "^$t$"
done
```

These builds are in progress. See guard-configure.log and guard-build.log
in out/hp1-guard/Testing/HP2/plan-baseline/Artifacts, each native test’s
Artifacts/guard.log, and light-hp2-build.log under the regular preset.
The data-hp1 width comparison is also running with the corrected
capture indices. Its log is angles-control.log in the courtyard build.

```sh
b=out/hp1-courtyard
cmake --preset linux-x64 -B "$b" -DHP1_TEST_HIGH_REFRESH=ON -DHP1_REFERENCE_PLAYER="$PWD/out/hp1-light/hp1-reference/release/hp2_game_rust"
env -u WAYLAND_DISPLAY ctest --test-dir "$b" --no-tests=error -V -R '^hp1_broom_aspect$'
```

## All three books from New Game

The [hp1_herbology command](#three-greenhouse-books) passed in 3029.84 s
on Linux x86_64 with US data-hp1, the 811d4e33 interpreter, offline
audio and a fixed 60 Hz step. Its 19 processes requested 255,987
simulation steps and recorded 256,049 offscreen draws. The last three
processes checked 28, 29 and 21 samples. All six files matched the
direct continuations exactly. The second and third book records are
identical, but the third book rewrote both the metadata and the changed
world. It retained 145 points and one star.

See herbology-control.log under
out/hp1-campaign/Testing/HP2/plan-baseline/Artifacts and
startup-aiuizoyp, startup-0hv6lt5p and startup-iovgbe4x under
Testing/HP2/hp1_herbology/Artifacts. The comparison command is in
campaign-14-probes.txt. Build/feature-gates.json and
Docs/BEHAVIOR_MATRIX.md record the result without a gate change.

## Five stars in the second greenhouse

Tests/Hp1Vines.py follows one occupied slot into the next two books.
The invariant is that the player can earn the fourth and fifth stars,
open the exit and save again without an edited world or an extra save
binding. Build/CMake/HP2Targets.cmake registers hp1_vines.
Docs/OPERATIONS.md describes the route and Docs/BEHAVIOR_MATRIX.md
separates local continuations from New Game evidence.

Linux x86_64, US data-hp1, adf725d7 reference interpreter, 640 × 480
offscreen, 60 Hz, offline audio. The first menu continuation used
startup-c1sfqeby. The second used the resulting book. Each selected
slot 0, matched the ordered spell targets and wrote one save.
The menu records are 28 bytes with 145 points. Both world files and
both records matched the respective discovery runs byte for byte.

| Stage | Run | Comparison | Steps | Draws | Samples | World bytes | Stars |
| --- | --- | --- | ---: | ---: | ---: | ---: | ---: |
| First book | startup-rwthupeg | startup-4m1u2ube | 7,241 | 7,243 | 30 | 2,782,415 | 4 |
| Second book | startup-q_lt4vnx | startup-0jibcrc0 | 14,403 | 14,405 | 79 | 2,952,253 | 5 |

The first book checks two switches, the knockback and stun of two
gnomes, six limbs retracting and recovering twice, the exit and star.
The second checks the replacement of six bushes in place, two sliding
blocks and both wall switches, then the ascent, four jumps, the upper
switch and the exit doors. Earlier takeoffs missed the upper ledge.
Moving forward before casting brought the switch into aim. A plant hit
interrupted the return through the doors in beet147. Stunning the plant
first in beet152 allowed the player to collect the frog and reach
the book. The final replay checks both pickups and the book disappearing.

Exploration used disposable quick saves. In beet93 a save to slot 99
added an unexpected draw. In beet114 a manual save changed the same
file supplied for loading. In beet121 and beet122 the player fell or
died and the restart requested slot 99, absent in those probe homes.
These runs failed their setup or save checks and contribute no passes.
The committed test uses the menu, keeps its save checks and starts
from New Game. The full 23-process run is in progress.

```sh
b=out/hp1-flame
cmake --preset linux-x64 -B "$b" -DHP1_TEST_HIGH_REFRESH=ON \
    -DHP1_REFERENCE_PLAYER="$PWD/out/hp1-light/hp1-reference/release/hp2_game_rust"
env -u WAYLAND_DISPLAY ctest --test-dir "$b" --no-tests=error -V -R '^hp1_vines$'
```

See vine-control.log under Testing/HP2/plan-baseline/Artifacts.
Direct runs, their input and comparison commands are under
out/hp1-managed/Testing/HP2/hp1_campaign/Artifacts, in the directories
above and campaign-13-probes.txt and campaign-14-probes.txt.
The fountain, subsequent travel and campaign ending remain open.

## Rebuilt Linux verification binaries

The shared rebuild in [the Linux verification directory](#shared-linux-suite-after-the-lighting-fix)
finished on Linux x86_64, Rust 1.99.1, Release, Unix Makefiles. These
are the regular compiled-script products, separate from the interpreter.
Seven data-none tests invoking the rebuilt products passed.
The three native provenance contracts require the separate Ninja build.
No HP2 retail or prototype data was present.

```sh
cmake --preset linux-x64
b=out/linux-x64
CARGO_BUILD_JOBS=2 cmake --build "$b" --target hp2_verification_binaries --parallel 1
sha256sum "$b"/{hp2_import,hp2_game_rust,hp2_ucc_rust}
for t in importer_parity import_cli_contracts import_path_process_contracts no_startup_launcher_contracts game_script_mode_contracts content_mod_argument_contracts ucc_help_smoke; do
    env -u WAYLAND_DISPLAY ctest --test-dir "$b" --no-tests=error -V -R "^$t$"
done
```

The build terminal returned 143 while the detached command was still
running. light-hp2-build.log reached 100% and light-hp2-control.log
recorded successful completion. SHA-256 prefixes were 87284392 for
hp2_import, 2f2dcc1d for hp2_game_rust and 105bf088 for hp2_ucc_rust.
See light-hp2-products.txt and light-products-control.log under
out/linux-x64/Testing/HP2/plan-baseline/Artifacts and each test's
Artifacts/light-products.log. The checks took 7.65, 1.15, 0.63, 0.26,
1.07, 0.61 and 0.24 seconds in that order. These passes do not
resolve the earlier suite failures.

## Linux provenance and flight images

Both Ninja and Unix Makefiles produced the same SHA-256 values for all
three [products](#rebuilt-linux-verification-binaries). The detached
Ninja build reached step 234 of 234 after the controlling shell exited
143. The empty guard-products.txt and absence of guard.log showed the
hash output pipeline had stopped before CTest. I redirected the hashes
to the file and ran the [three exact selections](#shared-linux-suite-after-the-lighting-fix)
once against that build.

- native_free_ucc passed in 11.43 s.
- native_free_import failed in 78.57 s. The generic-array build script
  hash differed and 24,166 dependency findings covered 207 distinct
  headers under /usr/include. Rust ABI provenance was unavailable.
- native_free_game failed in 20.68 s. The inspector rejected the
  libudev-sys /usr/lib search path and libudev.so.1.7.15 provenance
  and could not resolve the x11-dl dependency on dl.

See guard-products.txt and guard-tests-control.log under
out/hp1-guard/Testing/HP2/plan-baseline/Artifacts and the three
Artifacts/guard.log files. No allowlist, dependency, pin or fixture
changed. Across the recorded Linux builds 300 of the 304 data-none
names have passing evidence. The two remaining failures outside
provenance are core_script_execution_disabled and
engine_world_collision_contracts. No HP2 data-backed pass is implied.

On the adf725d7 interpreter the [updated width test](#shared-linux-suite-after-the-lighting-fix)
hp1_broom_aspect passed in 2520.87 s. It checked the timed trial
from slot 0 at 640, 1120, 854, 768 and 1706 pixels wide by 480 high
with 60 Hz simulation and rendering. Each width captured 12 images. The comparison checked 21
gameplay samples, the RNG trace with 7,478,189 calls and both saved files
on arrival in Lev_Tut3. Pixel comparisons apply only at equal widths. Across the seven setup and five flight processes
the player ran 185,670 simulation steps and 185,722 offscreen draws.
See angles-control.log in out/hp1-courtyard/Testing/HP2/plan-baseline/Artifacts
and broom-aspect.json under Testing/HP2/hp1_broom_aspect/Artifacts.

## The greenhouse exit from New Game

The [hp1_rain command](#the-tree-and-the-courtyard) passed in 3170.10 s
from a fresh user directory on Linux x86_64 with US data-hp1,
adf725d7, offline audio and the 60 Hz interpreter. The 21 processes
ran 270,460 simulation steps and made 270,530 offscreen draws.
The last two checked 22 and 30 samples,
respectively. Both files in slot 0 matched byte for byte at both stops.
The fourth book held two stars and the autosave in Lev2_Inc_B held
three stars and 145 points.

The terminal exited 143 while the detached test was running.
rain-control.log records the CTest verdict. The two directories are
startup-vhqf2jt1 and startup-jmeftnc2 under
out/hp1-story/Testing/HP2/hp1_rain/Artifacts. Build/feature-gates.json
records the result. No feature was promoted.

## The fountain and return to the grounds

Tests/Hp1Fountain.py must use the same book to finish the maze, raise
the fountain, collect the points and exit with the new total. The route
only supplies retail inputs. Build/CMake/HP2Targets.cmake registers
hp1_fountain. Docs/OPERATIONS.md and Docs/BEHAVIOR_MATRIX.md record
the additional coverage.

In beet153 walking straight ahead led to repeated hits. The player
needs to clear the opening around the first corner, then time the tight
turns before the plants recover. The menu replay checks the aim, wilt
and recovery of seven plants, the switch, gate height and the sixth
star. Casting from the doorway missed the fountain in beet179.
Moving inside enabled all four casts in beet181. The test checks each
paddle, the three water heights, both pairs of doors, the scene and
the new map. Two transfer checks require a walking player and no actors
with the saved package prefix in the new map.

The direct continuation from startup-q_lt4vnx passed 49 samples
on Linux x86_64 with US data-hp1, adf725d7, 640 × 480 offscreen at 60 Hz
and offline audio. startup-vlxf6_5p ran 10,941 steps, drew 10,947
frames and saved exactly once in slot 0. The 966,059-byte world and
33-byte metadata matched startup-26x1t81c. The return to Lev2_HogFront_2
carried 155 points and reset the challenge stars to zero.
The full 24-process test is in progress.

```sh
b=out/hp1-pacing
cmake --preset linux-x64 -B "$b" -DHP1_TEST_HIGH_REFRESH=ON \
    -DHP1_REFERENCE_PLAYER="$PWD/out/hp1-light/hp1-reference/release/hp2_game_rust"
env -u WAYLAND_DISPLAY ctest --test-dir "$b" --no-tests=error -V -R '^hp1_fountain$'
```

See canopy-control.log in Testing/HP2/plan-baseline/Artifacts.
See out/hp1-managed/Testing/HP2/hp1_campaign/Artifacts for the direct
runs and campaign-14-probes.txt and campaign-15-probes.txt for the
diagnostic commands and comparisons.

## The broom chase

Tests/Hp1Chase.py requires the saved point total in slot 0 to survive both
transitions. Build/CMake/HP2Targets.cmake registers hp1_chase.
Docs/BEHAVIOR_MATRIX.md and Docs/OPERATIONS.md describe the scope.
The route waits for control after the gardener and crosses the grounds
to start the chase. On reloading the chase it uses acceleration,
steering and one Ctrl press. It checks the close pass, GameBump,
SpinOut, GameWon, the return of the object and the next scene.

Diagnostic quick loads reached the following map unexpectedly.
beet187 drew ten extra frames and red12, red13 and red14 drew seven
against an expected five. Travel wrote the diagnostic slot. These
runs do not qualify. The initial distance check against a trace
subtracted two rounded positions. It failed at step 1310. Subtracting
the recorded coordinates before rounding gives (-1, 0, -1) there
and (4, 1, -32) at step 2590.

Both menu continuations passed from startup-vlxf6_5p on Linux x86_64
with US data-hp1, adf725d7, 640 × 480 offscreen, 60 Hz and offline audio.
They saved once each and retained 155 points. Each pair of files
matched a separate run byte for byte. The full 26-process run is
in progress.

| Directory | Checks | Steps | Draws | Save map | World and metadata in bytes |
| --- | ---: | ---: | ---: | --- | ---: |
| startup-iakn4ytj | 17 | 7,143 | 7,149 | Lev2_RemChase | 2,582,686 and 31 |
| startup-dreojbn9 | 18 | 5,745 | 5,748 | Lev2_HogFront_3 | 878,625 and 33 |

```sh
b=out/hp1-forest
cmake --preset linux-x64 -B "$b" -DHP1_TEST_HIGH_REFRESH=ON \
    -DHP1_REFERENCE_PLAYER="$PWD/out/hp1-light/hp1-reference/release/hp2_game_rust"
env -u WAYLAND_DISPLAY ctest --test-dir "$b" --no-tests=error -V -R '^hp1_chase$'
```

See return-control.log in Testing/HP2/plan-baseline/Artifacts.
The menu logs and campaign-15-probes.txt are under
out/hp1-managed/Testing/HP2/hp1_campaign/Artifacts.

## Seven rates with aligned captures

The corrected [hp1_broom_timing command](#counting-presented-images-in-broom-school)
passed in 3456.22 s on Linux x86_64 with US data-hp1, adf725d7,
offline audio and a 640 × 480 offscreen surface. All seven menu loads
ran for 14,600 simulation steps each. The test matched 21 samples of
actors, animation, audio and camera, the random trace with 7,478,189
calls, the 3,174,819-byte world and the 26-byte metadata. All 12
image comparisons at each rate passed the original limit of 1.0 on
the maximum per-channel mean absolute difference against 60 Hz.

| Requested rate in Hz | First image index | Largest difference |
| ---: | ---: | ---: |
| 30 | 1130 | 0 |
| 60 | 2259 | 0 |
| 90 | 3389 | 0.03071 |
| 120 | 4519 | 0.15987 |
| 144 | 5423 | 0.04640 |
| 165 | 6214 | 0.04640 |
| 240 | 9039 | 0.24026 |

The maximum occurred at step 14060. These are fixed timeline tests.
They do not measure achieved FPS or physical display refresh. See
boundary-control.log in out/hp1-aspect/Testing/HP2/plan-baseline/Artifacts
and broom-timing.json in Testing/HP2/hp1_broom_timing/Artifacts.
Build/feature-gates.json and Docs/BEHAVIOR_MATRIX.md record the new
evidence. HP1 remains experimental.

## Five stars from New Game

The [hp1_vines command](#five-stars-in-the-second-greenhouse) passed
in 2897.35 s on Linux x86_64 with US data-hp1, adf725d7, 640 × 480
offscreen, offline audio and a 60 Hz step. The shell that collected
the output exited with status 143. The CTest record in
out/hp1-flame/Testing/HP2/plan-baseline/Artifacts/vine-control.log
shows the pass. The 23 player processes completed 292,104 steps
and 292,178 draws. Under hp1_vines/Artifacts the last two processes
startup-zqdcyw94 and startup-z4aizmc0 checked 30 and 79 samples.
The 2,782,415 and 2,952,253 byte worlds and both 28-byte sidecars
matched startup-rwthupeg and startup-q_lt4vnx byte for byte. See
vinehits and vinetestmatch in campaign-16-probes.txt.

## From the chase to the forest

The first continuation in Tests/Hp1Forest.py must preserve the slot
and wait for both parts of the conversation before taking control.
Twenty samples check the three actors, the path to the gate, travel,
the change of player package and the first rolling log settling into
position. The exploratory quick load beet192 unexpectedly rewrote slot
99 when the map changed. The qualified route instead loads slot 0
through the title menu and requires that exact slot to advance once.

On Linux x86_64 with US data-hp1, adf725d7, offline audio, 640 × 480
offscreen and the 60 Hz interpreter, the direct continuation from
startup-dreojbn9 in startup-v1z5g7rs passed with 8,602 simulation steps
and 8,608 draws. The 1,954,412-byte Lev2_Fire2 world and 28-byte
metadata with 155 points matched startup-i66jet5e. See edgepath.log,
menu.log and campaign-16-probes.txt under
out/hp1-managed/Testing/HP2/hp1_campaign/Artifacts.

## Forest save overflow

A forest book must serialize the active level and allow the game
to continue. On the same Linux build and profile as the chase,
the first complete slot 0 route, classnext127, faulted in
startup-r1gcurcf during the first Lev2_Fire2 book save. The private
core and Logs/stack-full.txt showed a write 16 bytes outside the
8 MiB main stack with 2,322 nested tag_export calls. For diagnosis
only, oldstack repeated the same input with a 32 MiB stack. It
completed 10,190 steps and 10,192 draws in startup-ybrwgftu.
The 4,783,096 byte v76 package exported 2,727 snail trail collision
actors, including 2,677 marked for deletion and linked through
Deleted. Only 50 were in the level actor list. The new forest check
rejected that package after matching the 47 input route samples.
The diagnostic run does not count as a pass.

While finding this route, beet193 fell and reloaded. The drawing
count was 10 higher than the tick count instead of 5. The input
for beet195 was invalid before launch. A discovery save replaced
the input to beet220. Trials 225–227, 229 and 235 missed the book.
The same-map pickup in 228 produced one additional draw instead of
the two expected by that probe. Trial 236 wrote slot 99 and failed
the file comparison. In classnext125 and 126 four hits and one
hit respectively interrupted the approach. Draw counts of 9,299
and 10,135 each fell one short of the expected total. No discovery
save is an input to the New Game test.

The direct lifecycle owner removed active references but retained
the entire queue through ULevel.first_deleted. In
crates/hp2-engine/src/game_save_owner.rs the synchronous save now
uses the forced cleanup entry in level_lifecycle_owner.rs. Only an
HP1 reference game outside the editor releases the level's queue
root after the existing reference pass. UnlinkAndDestroy has
already invoked Destroy. Core retains allocation ownership through
collection. CoreAccess in crates/hp2-core/src/core_access.rs can
check teardown state without reading a dead actor. For old saves,
live queue entries must be published actors marked for deletion.
A live cycle, invalid pointer or wrong class stops the save.
This leaves ordinary ticks, HP2, stack sizes, tag traversal and
serialization code unchanged.

Tests/Hp1Forest.py and Build/CMake/HP2Targets.cmake add hp1_forest.
After travel it checks the rolling log, crab, climbs, hit, recovery,
consumed book and unconsumed next book. The exported trail objects
must exactly match the 50 active ones. Commands for the fault,
control, package inspection and replays are in campaign-16-probes.txt.
Core images, saved worlds and frame captures stay private.

## The fountain from New Game

The [hp1_fountain command](#the-fountain-and-return-to-the-grounds)
passed in 2832.50 s on Linux x86_64, US data-hp1, adf725d7, 640 × 480
offscreen with offline audio. The test completed 303,045 simulation
steps and 303,125 draws. The 24th process finished the maze, collected
the sixth star, cleared the fountain and returned to the grounds
with 155 points. All 49 samples passed. The 966,059-byte world and
33-byte metadata matched the earlier slot 0 continuation in
startup-vlxf6_5p byte for byte. See startup-mdg72z4y under
out/hp1-pacing/Testing/HP2/hp1_fountain/Artifacts, canopy-control.log
under Testing/HP2/plan-baseline/Artifacts and the fountaingatefacts
and fountaincmp commands in campaign-16-probes.txt.
Build/feature-gates.json records both this and the vines result
without changing the experimental gate.

## First forest book on the normal stack

On Linux x86_64, Rust 1.99.1, US data-hp1, 640 × 480 offscreen and
offline audio, the rebuilt interpreter a01777fc passed the direct
climb_logs continuation from startup-v1z5g7rs. The process used
the ordinary 8192 KiB stack. All 47 movement, encounter and book
checkpoints matched the earlier diagnostic. startup-wuju6avc ran
10,190 steps and drew 10,192 frames. The 1,979,857-byte world
contained 50 live trail objects, no deleted ones and no links
between deleted trail objects. The 28-byte sidecar still recorded
155 points in Lev2_Fire2. Another process, startup-kr_60izu,
loaded the saved slot through the menu, defeated three Doxies
and triggered both log bridges. Its 6,328 steps and 6,329 draws
are exploration evidence. See treetops.log, classnext128.log,
cedarcount and the input commands in campaign-16-probes.txt under
out/hp1-managed/Testing/HP2/hp1_campaign/Artifacts.

```sh
b=out/hp1-cedar
cmake --preset linux-x64 -B "$b" -DHP1_BUILD_REFERENCE_PLAYER=ON \
    -DHP1_TEST_HIGH_REFRESH=ON -DHP1_TEST_DXT1_GPU=ON
CARGO_BUILD_JOBS=4 cmake --build "$b" --target hp1_reference_player
sha256sum "$b/hp1-reference/release/hp2_game_rust"
cmake -S . -B "$b"
env -u WAYLAND_DISPLAY ctest --test-dir "$b" --no-tests=error -V -R '^hp1_forest$'
```

The [28-process run passed](#forest-from-new-game). See save-build.log,
forest-control.log in Testing/HP2/plan-baseline/Artifacts and
hp1_forest/Artifacts for each process. The HP2 data-none checks used
the existing linux-x64 Unix Makefiles tree.

```sh
b=out/linux-x64
export CARGO_BUILD_JOBS=4 CARGO_PROFILE_TEST_DEBUG=0
for t in package_flow_contracts property_tag_contracts object_lifecycle_contracts content_saved_package_admission_contracts save_completion_contracts save_slot_recovery_contracts save_notification_contracts; do
    env -u WAYLAND_DISPLAY ctest --test-dir "$b" --no-tests=error -V -R "^$t$"
done
```

The first two checks before the edit passed in 0.25 and 0.19 s.
Afterward all seven passed in 9.73, 8.38, 1.07, 21.84, 102.23,
0.38 and 0.30 s respectively. See forest-before-control.log and
forest-after-control.log in Testing/HP2/plan-baseline/Artifacts.
HP2 retail and prototype gameplay remain untested on this host.

## Classroom checkpoint position

The new save path must restore the exact position at contact.
On Linux x86_64 with US data-hp1, the a01777fc release interpreter,
640 × 480 offscreen and offline audio, hp1_save_roundtrip passed
in 24.55 s. hp1_savepoint failed in 108.79 s at the restore
position check in Lev_Tut3-3pu86_08. The control run on adf725d7
before the forest change failed at the same check in 118.30 s
in Lev_Tut3-qeal0woc. The control also used the earlier, larger
package. All 12 writer samples and nine restore samples matched
across both builds for actors, animation, audio and camera.

```sh
b=out/hp1-canter
cmake --preset linux-x64 -B "$b" -DHP1_TEST_HIGH_REFRESH=ON \
    -DHP1_REFERENCE_PLAYER="$PWD/out/hp1-cedar/hp1-reference/release/hp2_game_rust"
for t in hp1_save_roundtrip hp1_savepoint; do
    env -u WAYLAND_DISPLAY ctest --test-dir "$b" --no-tests=error -V -R "^$t$"
done
env -u WAYLAND_DISPLAY ctest --test-dir out/hp1-light --no-tests=error -V -R '^hp1_savepoint$'
for t in hp1_save_timing hp1_challenge_save hp1_courtyard; do
    env -u WAYLAND_DISPLAY ctest --test-dir "$b" --no-tests=error -V -R "^$t$"
done
```

See canter-control.log, forest-before-control.log and
canter-follow-control.log under the respective builds'
Testing/HP2/plan-baseline/Artifacts. The independent follow-up
started with passes for hp1_save_timing (28.74 s) and
hp1_challenge_save (230.69 s) using their existing checks.

The [earlier walking fix](#walking-and-aiming-after-key-release)
removed residual motion on release. The previously passing
caa99be8 run already differs at step 8900 while coasting,
well before writing the book. At step 10100 Y moved from
−9616.03 to −9618.05. The continuous approach in stridebook
reproduced the 3,202,996-byte failed run's save byte for byte.
At step 10124 the book disappeared. Its contact coordinates
(−3505282, −9766969, 766841) in units of 1/1024 matched the
restored coordinates at steps 121 and 160 exactly. That point
was just outside the standalone test's two-unit radius.

Tests/Hp1Campaign.py now samples the tick before and the tick
of contact. A two-step release in coastbook still missed the
desired spot. A single step of coasting in tapbook placed
contact at step 10125, Y −9535.697. The standalone test uses
that approach with the original time budget, position target,
two-unit limit, locked door checks and lesson deadline. It also
requires exact agreement with the contact coordinates. The
challenge route retains uninterrupted input and checks exact
agreement at the same two restore steps. No simulation, timing,
fixture or golden changed. See savepositions, writerdiff,
stridecmp and the three diagnostic inputs in campaign-16-probes.txt.

## Verified classroom contact on release

The standalone replay now restores the original classroom position
within the existing two-unit tolerance and exactly matches all three
coordinates from contact at step 10125. The fresh hp1_savepoint
run passed in 118.36 s on Linux x86_64, US data-hp1, a01777fc,
640 × 480 offscreen at 60 Hz with offline audio. See Lev_Tut3-1c9s715v
and Lev_Tut3-k28es5lu in out/hp1-bark/Testing/HP2/hp1_savepoint/Artifacts
and pickup-control.log in Testing/HP2/plan-baseline/Artifacts.

```sh
b=out/hp1-bark
cmake --preset linux-x64 -B "$b" -DHP1_TEST_HIGH_REFRESH=ON \
    -DHP1_REFERENCE_PLAYER="$PWD/out/hp1-cedar/hp1-reference/release/hp2_game_rust"
for t in hp1_savepoint hp1_challenge_save; do
    env -u WAYLAND_DISPLAY ctest --test-dir "$b" --no-tests=error -V -R "^$t$"
done
```

The second command in the loop is checking the uninterrupted
approach after adding its two contact comparisons.

## Broom chase from New Game

The [hp1_chase command](#the-broom-chase) passed in 3087.63 s
on Linux x86_64, US data-hp1, adf725d7 with offline audio,
a 640 × 480 offscreen surface and the 60 Hz interpreter. All
26 processes advanced the same slot through 315,933 steps and
316,022 draws. The last two processes checked 17 and 18 samples,
including the close pass, win and transfer back to Lev2_HogFront_3.
Both saved worlds and both sidecars were byte identical to the
separate menu continuations. Build/feature-gates.json records the
result at the existing experimental level.

* See out/hp1-forest/Testing/HP2/plan-baseline/Artifacts/return-control.log.
* The chase entry and exit are in startup-x7ajz16p and startup-4cwbc3lk
  in Testing/HP2/hp1_chase/Artifacts under the same build.
* The comparison commands chasegate and chasecompare are in
  campaign-17-probes.txt in out/hp1-managed/Testing/HP2/hp1_campaign/Artifacts.

## Classroom and courtyard results

The [uninterrupted approach](#verified-classroom-contact-on-release)
completed in hp1_challenge_save in 240.49 s on a01777fc. The
player matched the precise step 10124 position on reload at steps
121 and 160, passed the lesson and advanced to the next book.
See pickup-control.log under out/hp1-bark/Testing/HP2/plan-baseline/Artifacts.
The independent [hp1_courtyard command](#classroom-checkpoint-position)
also passed in 420.49 s. See canter-follow-control.log under
out/hp1-canter/Testing/HP2/plan-baseline/Artifacts. Each test
retains its own process directories under Testing/HP2/<name>/Artifacts.

## Second forest book and Fire Seeds travel

Tests/Hp1Bridges.py continues the same New Game route through two
more title menu loads. Build/CMake/HP2Targets.cmake registers
hp1_bridges, with usage and scope in Docs/OPERATIONS.md and
Docs/BEHAVIOR_MATRIX.md. The Linux x86_64 checks use local US
data-hp1, 640 × 480 offscreen, 60 Hz and offline audio. The
reference player SHA-256 starts with a01777fc.

The first approach to the second tree missed its trigger, including
the high cast in beet252. Angling the spell from the far side of the
path felled the tree. The first straight approach stuck against
the end of the tree and beet258 fell to a lower ledge. Three mistimed
jumps in beet261 through 263 fell into the pit. The diagnostic
session requested its missing standalone slot 99, so those processes
failed. In the real route, second_book reopens slot 0, checks the
rotation of two trunks, three Doxies, seven jumps and the disappearance
of the second book. The earlier book must stay absent. There are
29 samples and a strict six-cast target sequence.

For the final route the button needs a lower cast than the previous
one. Discovery saves 269 and 270 rewrote their input. On 275, 276 and
278 the approach fell short of the far bank, leading back to the
missing diagnostic slot. The earlier jump in beet277 reached the
top of the rotating log. The player must clear both bushes across
the gap and pass both plants before they recover. Taking too long
led to repeated hits in beet284.

The diagnostic beet296 reached Lev2_fire1 and wrote slot 99. It
drew 1,751 frames against an estimate of 1,746. Similarly,
classnext130 drew 8,458 against an estimate of 8,453 because
the input reached travel. An alternate approach in classnext131
missed the gate and drew 9,030 of 9,035 expected frames. The first
trace check expected a turn at 8141, when the second actor was
still patrolling. The test now checks patrol on arrival, the
subsequent gesture, idle and speech. It requires all six draws in
addition to the 8,452 steps, eight spell targets, all five bushes,
exact log and switch angles, movement after hits, gate motion,
the new player, no remaining save0 actors and a single advance
of slot 0 to Lev2_fire1 with 155 points.

The direct calls from startup-wuju6avc through both checkpoints
passed with the following results. Each row's two output files
matched the separate run in the final column byte for byte.

| Process | Samples | Steps | Draws | World and metadata bytes | Compared with |
| --- | ---: | ---: | ---: | --- | --- |
| startup-1ybl2cix | 29 | 8,752 | 8,754 | 1,967,143 and 28 | startup-p4phd6_g |
| startup-mdbk_o8d | 35 | 8,452 | 8,458 | 5,341,372 and 28 | startup-iex_49_g |

See stumpjump.log, firgate.log and campaign-17-probes.txt under
out/hp1-managed/Testing/HP2/hp1_campaign/Artifacts. The [30-process
test from New Game passed](#forest-exit-from-new-game). See bridges-control.log in
out/hp1-canter/Testing/HP2/plan-baseline/Artifacts.

```sh
b=out/hp1-canter
cmake -S . -B "$b" -DHP1_TEST_HIGH_REFRESH=ON \
    -DHP1_REFERENCE_PLAYER="$PWD/out/hp1-cedar/hp1-reference/release/hp2_game_rust"
env -u WAYLAND_DISPLAY ctest --test-dir "$b" --no-tests=error -V -R '^hp1_bridges$'
```

## Linux HP2 checks after forest saves

The HP1 actor lifetime change must preserve the HP2 product boundaries.
I reconfigured the Linux x86_64 Release preset and rebuilt the importer,
compiled player and UCC. These checks use data-none. The HP2 retail
root remains unavailable.

```sh
cmake --preset linux-x64
b=out/linux-x64
CARGO_BUILD_JOBS=2 cmake --build "$b" --target hp2_verification_binaries --parallel 1
sha256sum "$b"/{hp2_import,hp2_game_rust,hp2_ucc_rust}
for t in importer_parity import_cli_contracts import_path_process_contracts no_startup_launcher_contracts game_script_mode_contracts content_mod_argument_contracts ucc_help_smoke; do
    env -u WAYLAND_DISPLAY ctest --test-dir "$b" --no-tests=error -V -R "^$t$"
done
cmp out/{hp1-guard,linux-x64}/hp2_import
```

All seven named checks passed in the listed order (5.18, 0.89, 0.45,
0.19, 232.74, 0.80 and 0.20 seconds). The importer matched the
out/hp1-guard binary byte for byte. The game and UCC executables
differed. Their SHA-256 prefixes changed from 2f2dcc1d to e5006bca
and from 105bf088 to 3c665bce respectively. The ELF code sections
changed by −48 and +112 bytes. This comparison spans two builds and
does not establish a cause or gameplay parity. The four previously
recorded data-none failures and the missing HP2 retail run remain open.

Under out/linux-x64/Testing/HP2, see plan-baseline/Artifacts/cedar-configure.log,
cedar-hp2-build.log, cedar-hp2-products.txt, cedar-hp2-control.log
and cedar-elf.txt, plus <test>/Artifacts/cedar-products.log.
The local campaign-18-probes.txt ledger includes cedarhp2 and
sectioncmp for the exact build and ELF comparison commands.

## Forest from New Game

The [28-process command](#first-forest-book-on-the-normal-stack)
passed in 3,336.86 seconds on Linux x86_64 with the Release reference
interpreter a01777fc, US retail data-hp1, 60 Hz, offscreen rendering
and offline audio. It covered 334,725 simulation steps and 334,822
draws through the opening forest book. Slot 0 retained 155 points.
The new book contained 50 active snail trails and no expired trail
exports. Build/feature-gates.json and Docs/BEHAVIOR_MATRIX.md record
the result at the experimental level.

Across the first 26 processes, 763 actor, camera, animation and audio
checkpoints and all 26 metadata files matched the earlier hp1_chase
run. Nineteen saved worlds were smaller by a combined 3,319,740 bytes.
The last two processes matched all 67 checkpoints, including ticks,
and both metadata files from the earlier direct continuations.

* At travel, startup-96kr_p5e had 666 exports. The earlier
  startup-v1z5g7rs had 688, including 22 additional HProps.TreeSprite01
  exports. Both had the same active class counts across 641 actors.
* At the first forest book, startup-smjdhezb and startup-wuju6avc
  each had 719 exports, 694 active actors and a 1,979,857-byte world.
  The files differed in 173 export payloads. Matching checkpoints
  and active counts do not establish identical serialized state.

Artifacts live under out/hp1-cedar/Testing/HP2 in
plan-baseline/Artifacts/forest-control.log and hp1_forest/Artifacts.
See cfcheck, fresults, fmatch, finalfmatch and fortags in the
campaign-18-probes.txt ledger below.

## First two Fire Seeds books

Tests/Hp1FireCaves.py advances slot 0 from the forest exit, using
only the title menu, held keys and pointer input. It checks the
introduction, two Doxie encounters, snail stun and recovery, three
jumps between banks and pillars, and the first book. The next
process opens the gear gate, crosses the ledges, fells a tree
and reaches the second book. It samples the gate height and
bridge angle during motion. Both calls require one new world save,
the same map and a 28-byte metadata file with 155 points.

The direct calls from startup-mdbk_o8d passed on a01777fc with
the same platform and settings as hp1_forest. Both saved files
matched the separate menu run in the final column byte for byte.

| Process | Samples | Steps | Draws | World bytes | Compared with |
| --- | ---: | ---: | ---: | ---: | --- |
| startup-wdx_qih6 | 30 | 16,893 | 16,895 | 5,378,326 | startup-vbfadmbh |
| startup-soto_yh4 | 25 | 7,506 | 7,508 | 5,375,975 | startup-vz8pgzsl |

Early exploration hit the cave arch in classnext133.
The F6 key in classnext134 lacked a save binding, so it drew 14,174
of 14,175 expected frames. Several exploratory falls, including
beet347, attempted to respawn without a slot 99 file and failed
with the missing-slot diagnostic. In beet378 a fall reloaded
the existing diagnostic book, adding five unexpected draws.
The accepted continuations require the actual slot 0 book save
and the full draw count. No manual saves enter the named test.

Build/CMake/HP2Targets.cmake registers hp1_fire_caves and
Docs/OPERATIONS.md and Docs/BEHAVIOR_MATRIX.md explain its limits.
The [32-process run passed](#river-crossing-from-new-game). See caves-control.log under
out/hp1-bark/Testing/HP2/plan-baseline/Artifacts. For the direct
checks see cavebook.log, riverbook.log, b1match, b2match and
campaign-18-probes.txt under out/hp1-managed/Testing/HP2/hp1_campaign/Artifacts.
The ledger includes the input commands and both comparison scripts.

```sh
cmake -S . -B out/hp1-managed
ctest --test-dir out/hp1-managed -N -L data-hp1
b=out/hp1-bark
cmake -S . -B "$b" -DHP1_TEST_HIGH_REFRESH=ON \
    -DHP1_REFERENCE_PLAYER="$PWD/out/hp1-cedar/hp1-reference/release/hp2_game_rust"
env -u WAYLAND_DISPLAY ctest --test-dir "$b" --no-tests=error -V -R '^hp1_fire_caves$'
```

## Forest exit from New Game

The [30-process command](#second-forest-book-and-fire-seeds-travel)
passed in 3,343.44 seconds. The Release reference interpreter a01777fc
ran on Linux x86_64 with US data-hp1, 60 Hz simulation, offscreen
rendering and offline audio. It completed 351,929 steps and 352,034
draws. The first 28 processes matched hp1_forest at all 830 samples
for tick, actors, camera, audio and animation. All 28 pairs of slot
files were byte-identical. Processes 29 and 30 reached the second
forest book and entered Lev2_fire1 with 155 points.

Both final metadata files and all 64 samples matched the earlier
direct continuations. Both world files differed in bytes. At the
second book, startup-cdevxcdi and startup-1ybl2cix each had 714
exports and 689 active actors. At travel, startup-pywg8jl6 and
startup-mdbk_o8d each had 1,523 exports and 1,443 active actors.
Total and active counts by class matched in both pairs.

See out/hp1-canter/Testing/HP2, plan-baseline/Artifacts/bridges-control.log
and hp1_bridges/Artifacts. Build/feature-gates.json records the passed
route at the experimental level. The comparison scripts are branchcheck,
brresults, brmatch and brfields in the local ledger below.

## Third and fourth Fire Seeds books

Tests/Hp1FireSeeds.py extends the verified menu calls from startup-soto_yh4.
Three boulders, the first harvest and a gate lead to the waterfall book.
Across the river ledges and upper chamber, three more plants yield nine
seeds. A fourth boulder opens the crab passage. The test checks the target
sequence, climbing, pickups, door movement, crab response, book lifetime
and player inventory in each fresh slot 0 world. Both title continuations
passed on the same reference player and settings as hp1_bridges. World
and metadata bytes matched the respective independent continuation.

| Process | Samples | Steps | Draws | World bytes | Seeds | Compared with |
| --- | ---: | ---: | ---: | ---: | ---: | --- |
| startup-x5m_dorg | 27 | 10,403 | 10,405 | 5,367,308 | 3 | startup-om9o91_t |
| startup-xv9r230d | 38 | 15,229 | 15,231 | 5,348,042 | 12 | startup-7gtm7g9n |

Classnext138 selected the forest exit by mistake. Early attempts beet426
and beet427 stopped at the wall. The accepted path goes behind the
waterfall. The direct calls used the draft module. The final shared
pickup check passed on all 65 captured checkpoints in seedproof.

The map property reader first lost alignment at offset 3,327 when
reading beet416's saved player. Build/spell_interaction_audit.py now
offers an explicit hp1_save mode. In these saves the Boolean tag carries
the value and no payload follows, even for a declared one-byte size.
Map reads retain their existing byte consumption. Synthetic true, false,
map and invalid-size checks passed. The parser read 0, 3, 6, 12 and 4
seeds in five saves and rejected the four-seed save when six were
required. This is evidence for reference-player saves only.

Build/CMake/HP2Targets.cmake registers hp1_fire_seeds. Docs/OPERATIONS.md
and Docs/BEHAVIOR_MATRIX.md describe its scope. The [34-process replay passed](#fire-seed-inventory-from-new-game). The HP1 spell inventory passed before and after
the reader change in 2.75 and 3.10 seconds. Its hp1_rust_package_audit
fixture passed in 18.71 and 2.61 seconds. No HP2 retail data was present.

```sh
b=out/hp1-managed
env -u WAYLAND_DISPLAY ctest --test-dir "$b" --no-tests=error -V -R '^hp1_spell_inventory$'
cmake -S . -B out/hp1-managed
ctest --test-dir out/hp1-managed -N -L data-hp1
b=out/hp1-forest
cmake -S . -B "$b" -DHP1_TEST_HIGH_REFRESH=ON \
    -DHP1_REFERENCE_PLAYER="$PWD/out/hp1-cedar/hp1-reference/release/hp2_game_rust"
env -u WAYLAND_DISPLAY ctest --test-dir "$b" --no-tests=error -V -R '^hp1_fire_seeds$'
```

See plan-baseline/Artifacts/seeds-control.log under out/hp1-forest/Testing/HP2.
Under out/hp1-managed/Testing/HP2 see hp1_spell_inventory/Artifacts for
before-tag.log and after-tag.log. See hp1_campaign/Artifacts for
mistbook.log, crabbook.log, canter-shared.txt and campaign-19-probes.txt
with the commands, tagcases, seedproof, b3match and b4match.

## River crossing from New Game

The [32-process command](#first-two-fire-seeds-books) passed in 3,426.04
seconds on Linux x86_64. The a01777fc Release reference interpreter ran
US data-hp1 at 60 Hz with offscreen rendering and offline audio. It
completed 376,328 steps and 376,437 draws. The first 30 processes matched
hp1_bridges at all 894 samples for tick, actors, camera, audio and
animation. All 30 pairs of save and metadata files matched byte for byte.

The final two processes reached the first cave book and the far bank
with 155 points. Both metadata files and all 55 samples matched the
earlier direct continuations. Both worlds differed in bytes. The first
pair (startup-i6qp7d92 and startup-wdx_qih6) had 1,555 exports and
1,475 active actors each. The second pair (startup-y_jwd4pt and
startup-soto_yh4) had 1,557 exports and 1,477 active actors each.
Total and active counts by class matched in both pairs.

See out/hp1-bark/Testing/HP2, plan-baseline/Artifacts/caves-control.log
and hp1_fire_caves/Artifacts. Build/feature-gates.json records the
experimental result. The comparison commands are riverresults,
cavematch, cavessmatch and cavessfields in the local ledger below.

## From the fifth cave book to campaign Quidditch

Tests/Hp1CaveReturn.py uses two more title menu loads on the same
reference player and settings. Starting with startup-xv9r230d, the first
load reached the last cave book with 15 seeds. The second crossed five
platforms, collected two more groups of three seeds, stunned both
snails, flipped the crab, rolled the last boulder and returned through
the gate. The hut sequence played and the game replaced slot 0 with a
Lev2_Quid1 save at 155 points. The test checks the new pawn and the
referee's first two states before control returns.

| Process | Samples | Steps | Draws | World bytes | Compared with |
| --- | ---: | ---: | ---: | ---: | --- |
| startup-ds7j_p0u | 17 | 6,534 | 6,536 | 5,343,566 | startup-68uifhdb |
| startup-695gntai | 78 | 21,733 | 21,739 | 908,465 | startup-9_ac1dsx |

Both worlds and both metadata files matched the independent title
continuations byte for byte. The final six pickups are checked by actor
lifetime. Two separate diagnostic saves before the exit (beet577 and
beet586) showed 21 seeds. The broom pawn in beet585 showed zero.
No diagnostic save is used by the CTest.

Classnext147 took a hit and stopped short of the fifth book. Attempts
152, 154 and 156 died near the crab. The changed approach jumps earlier
and crosses while the crab is flipped. Attempt 157 opened the exit but
stopped under the arch. The final replay changes the turn on the return
path. The arrival requires six additional draws including travel.

Build/CMake/HP2Targets.cmake registers hp1_cave_return. Docs/OPERATIONS.md
and Docs/BEHAVIOR_MATRIX.md describe the test. The [36-process replay passed](#cave-exit-from-new-game). This gate ends before the first campaign match
is played.

```sh
cmake -S . -B out/hp1-managed
ctest --test-dir out/hp1-managed -N -L data-hp1
b=out/hp1-canter
cmake -S . -B "$b" -DHP1_TEST_HIGH_REFRESH=ON \
    -DHP1_REFERENCE_PLAYER="$PWD/out/hp1-cedar/hp1-reference/release/hp2_game_rust"
env -u WAYLAND_DISPLAY ctest --test-dir "$b" --no-tests=error -V -R '^hp1_cave_return$'
```

See plan-baseline/Artifacts/hut-control.log under out/hp1-canter/Testing/HP2.
Under out/hp1-managed/Testing/HP2/hp1_campaign/Artifacts see icebook.log,
hutbook.log, bark-shared.txt and campaign-20-probes.txt for the probes,
hutproof, qstatsave, b5match and b6match.

## Winning the first campaign match

Tests/Hp1CampaignMatch.py continues from the slot the game writes in
Lev2_Quid1. It plays the three opening stages, steers and boosts at
seven-step intervals, releases steering and presses the stock catch
key for one step. It checks the player, Snitch and referee, including
GamePlay, GameCatch and GameWon, then follows the victory lap and the
change back to a walking player in Lev3_Intro. It requires one load
and one game-selected save in slot 0 with 155 house points.

Two direct menu replays passed on Linux x86_64 with US data-hp1, the
a01777fc Release reference player, 60 Hz simulation, 640×480 offscreen
rendering and offline audio. Each used 13,154 steps and 13,157 draws.
The first (startup-bhteana6) used the save from startup-9_ac1dsx.
The 19 campaign assertions passed against its captured state. The
second (startup-r94nwze3) ran the test function with the independent
save from startup-695gntai. The 4,920,922-byte worlds and 28-byte
metadata files were byte-identical.

The first attempt (startup-q9wrgk19) used timing from a diagnostic
quickload. It missed the catch, drew 12,135 frames instead of 12,137
and never traveled. The successful route uses input timings measured
from a title load. A local instrumented player helped find the inputs.
Both final replays used the regular reference player with fixed keys.
The test asserts the referee's win state and the destination save.
It makes no claim about the exact match score. The earlier 240–70
result is for the separate Quid_HuffleA test.

Build/CMake/HP2Targets.cmake registers hp1_campaign_match.
Docs/BEHAVIOR_MATRIX.md and Docs/OPERATIONS.md describe the boundary.
The [37-process replay passed](#first-campaign-win-from-new-game).

```sh
cmake -S . -B out/hp1-managed
ctest --test-dir out/hp1-managed -N -L data-hp1
b=out/hp1-bark
cmake -S . -B "$b" -DHP1_TEST_HIGH_REFRESH=ON \
    -DHP1_REFERENCE_PLAYER="$PWD/out/hp1-cedar/hp1-reference/release/hp2_game_rust"
env -u WAYLAND_DISPLAY ctest --test-dir "$b" --no-tests=error -V -R '^hp1_campaign_match$'
```

See plan-baseline/Artifacts/cup-control.log under out/hp1-bark/Testing/HP2.
Under out/hp1-managed/Testing/HP2/hp1_campaign/Artifacts see classnext159.log,
classnext160.log, cupbook.log and campaign-20-probes.txt and
campaign-21-probes.txt for the route search, matchproof and cupmatch.

## Fire Seed inventory from New Game

The [34-process test](#third-and-fourth-fire-seeds-books) passed in
3,765.18 seconds on Linux x86_64 with the a01777fc Release interpreter
and US data-hp1. At 60 Hz with offline audio and offscreen rendering,
the player completed 401,960 simulation steps and 402,073 draws.
All 949 earlier checkpoints matched hp1_fire_caves for tick, actors,
camera, audio and animation. Both slot files matched byte for byte
at each of those 32 saves. The final two processes reached the third
and fourth books with three and twelve seeds, respectively.

The final 65 checkpoints and both metadata files matched the separate
menu continuations. Both world files differed in bytes. The third book
(startup-rxk95kbo and startup-x5m_dorg) had 1,550 exports and 1,470
active actors in both saves. The fourth (startup-ererk1ty and
startup-xv9r230d) had 1,535 exports and 1,455 active actors. Total and
active counts by class matched in each pair.

See out/hp1-forest/Testing/HP2, plan-baseline/Artifacts/seeds-control.log
and hp1_fire_seeds/Artifacts. Build/feature-gates.json records the
experimental result. The comparisons are in forest-shared.txt and
the commands seedresults, scm, seedmat and seedfld in the ledger below.

## The book below the spiral staircase

Tests/Hp1Lumos.py continues from the first campaign win. The first
title load follows the conversation and both sides of the stairs.
It checks the pause in the upper hall, the approach round the vases
and a student passing in the opposite direction. The book vanishes
between samples 5,667 and 5,678. The save must have a new world and
a new write of the same metadata, including 155 points in Lev3_Intro.

Two direct loads at 640×480 on the a01777fc Release reference player
(Linux x86_64, US data-hp1, 60 Hz, offscreen, offline audio) reached
that book. Startup-gb5eq842 used the win from startup-bhteana6.
Startup-v65fmhnn replayed the 22 checks from startup-r94nwze3.
Both ran 8,327 steps and 8,329 draws. Their 4,927,033-byte worlds
and 28-byte metadata matched exactly.

Classnext162 stopped at a vase. Classnext163 and 164 reached the wall
instead of the passage. The first route through it met the student
head-on in beet599. The accepted route passed on the left. Exploratory
quickloads and manual saves used only to time inputs stay outside the
test. See stairproof and stairmatch in the local ledger below.

## Four Lumos rounds

From the staircase book, Tests/Hp1Lumos.py climbs both turns of the
spiral staircase, follows the scripted encounter in the upper hall,
enters the classroom and traces four crescents using the stock relative
mouse controls. It checks all four correct grades, removal of the
lesson trigger, the transfer to Lev3_Lumos and the return of walking
control. The game replaces slot 0 with a new map and 205 points.

The two direct title loads used the same binary and configuration as
[the book](#the-book-below-the-spiral-staircase). Startup-r2raozj4
loaded startup-gb5eq842 and startup-ine4web_ loaded startup-v65fmhnn.
Each ran for 19,856 steps and 19,862 draws. The 52 state checks passed
on both. The 4,812,430-byte worlds and both metadata files matched
byte for byte.

Beet604 stopped beside the arch below the hall. Moving to the middle
of the arch cleared it. The first diagnostic traces in beet609 missed
the outline. The revised relative mouse input followed the curve, but
pressing before the teacher finished left beet612 with two correct
grades and 170 points. Beet613 passed all four using a manual diagnostic
save. Those quickloads drew four more frames than predicted on travel.
The first title attempt, startup-7ujft52f, started round two early,
saved at 160 points and drew 19,749 frames against the initial estimate
of 19,746. The grade check rejected that run. The accepted title path
waits 1,483 steps between strokes and accounts for all six loading
draws. No diagnostic save or game content is part of the test.
The four previously recorded missing CommonRoom texture lookups and
script null reads remain visible in the logs.

Build/CMake/HP2Targets.cmake registers hp1_lumos. Docs/BEHAVIOR_MATRIX.md
and Docs/OPERATIONS.md describe the route. The 39-process replay from
New Game is in progress. The test stops before the first challenge cast.

```sh
cmake -S . -B out/hp1-managed
ctest --test-dir out/hp1-managed -N -L data-hp1
b=out/hp1-forest
cmake -S . -B "$b" -DHP1_TEST_HIGH_REFRESH=ON \
    -DHP1_REFERENCE_PLAYER="$PWD/out/hp1-cedar/hp1-reference/release/hp2_game_rust"
env -u WAYLAND_DISPLAY ctest --test-dir "$b" --no-tests=error -V -R '^hp1_lumos$'
```

See plan-baseline/Artifacts/lumos-control.log under out/hp1-forest/Testing/HP2.
Under out/hp1-managed/Testing/HP2/hp1_campaign/Artifacts see stairbook.log,
classnext168.log, classnext169.log, moonbook.log and campaign-22-probes.txt
for the commands, l169proof, lproof and moonmatch.

## Three Lumos books

Tests/Hp1Gargoyles.py continues from the [lesson](#four-lumos-rounds).
The game must carry both the occupied slot and the saved player inventory
across each fresh process. We read the serialized star and point totals
from the player as well as the menu metadata. On Linux x86_64 these
runs used the US data-hp1 profile, Release reference interpreter a01777fc,
640 × 480 offscreen at 60 Hz, offline audio and the original title menu.

| Operation | Exploratory run | Contract replay | Simulation steps | Draws | Samples | Stars | World bytes |
| --- | --- | --- | ---: | ---: | ---: | ---: | ---: |
| First book | startup-w5tt7pex | startup-6g68if_i | 13,446 | 13,448 | 52 | 2 | 4,812,881 |
| Second book | startup-68wsr8a0 | startup-g4e1rc7h | 17,391 | 17,393 | 57 | 4 | 4,806,162 |
| Automatic recovery | startup-ipzmgnj2 | startup-5fr9ny1v | 6,714 | 6,720 | 17 | 4 | 4,806,162 |
| Third book | startup-i0s4vqnf | startup-18odio4s | 6,598 | 6,600 | 36 | 5 | 4,795,701 |

The first book follows two switches, the central lift and four ledge
grabs. The second follows the three-platform bridge, levitation puzzle
and moving platform. On the last crossing the player catches the edge,
climbs onto the platform and jumps through the arch. Both save files
matched byte for byte within every pair. All 162 actor, animation,
camera and audio samples matched, including the moving doors. The 28-byte
metadata kept 205 points throughout. These comparisons use the same
Rust binary. The runs started from the previous lesson save.

### Losing and winning the second Peeves fight

On the loss path the player picked up a fifth star and took repeated
hits. Death triggered the second load of slot 0 without another menu
selection or a save. The star returned, the encounter reset, all four
gates reopened and the two original files stayed unchanged. An initial
check assumed equal gate speeds and failed at door 42 after 635 steps
from selection. The map uses 2, 0.5, 2 and 1 second movements. The
test checks the four different intermediate heights.

On the winning path the original title save led to a different aim
than a diagnostic quickload. The first title attempt (startup-6r0_epcw)
left the encounter active. A small turn on the approach put the player
near the center. Six casts included a late shot and a miss. The four hits,
the encounter gates, the exit door and the third book are all checked.
The side passage past the barred door and its optional star remain open.

Earlier diagnostics are retained. Beet620 turned too early on a moving
platform, beet623 fell short, beet628 missed a gargoyle, beet631 fell
from the third platform and beet644 missed the jump across the upper gap.
Manual saves in beet640 and beet641 triggered the diagnostic harness's
unchanged-slot check. Death in beet650 and beet651 drew five additional
loading frames. Loading slot 0 directly with a key in beet655 and beet656
left the default slot at 99. Death requested that absent slot and the
process stopped. The title route tests selection and recovery together.
The missing CommonRoom lookups and script null reads persist. No game
files, captures, logs or saves are part of this distribution.

Build/CMake/HP2Targets.cmake registers hp1_gargoyles. Docs/OPERATIONS.md
and Docs/BEHAVIOR_MATRIX.md describe the coverage. The 43-process replay
from New Game is in progress. The next platform room and the end of
the challenge remain outside this test.

```sh
cmake -S . -B out/hp1-managed
ctest --test-dir out/hp1-managed -N -L data-hp1
b=out/hp1-courtyard
cmake -S . -B "$b" -DHP1_TEST_HIGH_REFRESH=ON \
    -DHP1_REFERENCE_PLAYER="$PWD/out/hp1-cedar/hp1-reference/release/hp2_game_rust"
env -u WAYLAND_DISPLAY ctest --test-dir "$b" --no-tests=error -V -R '^hp1_gargoyles$'
```

See plan-baseline/Artifacts/gargoyles-control.log under
out/hp1-courtyard/Testing/HP2. The managed configuration lists 102
data-hp1 tests. The cumulative index also includes opt-in live audio.
Under out/hp1-managed/Testing/HP2/hp1_campaign/Artifacts see
campaign-23-probes.txt for commands and helper sources, gcompare,
torchmatch, glassmatch, backmatch, peepmatch and gstats. The direct
logs are torchbook.log, glassbook.log, backglass.log and peepbook.log.

## Campaign match at seven rates

The first campaign win also passed a direct timing and width comparison
from the slot at the cave exit. The same interpreter and US profile
ran the 60 Hz input schedule in Tests/Hp1CampaignMatch.py for 13,160
simulation steps per case. Each run selected the occupied slot, caught
the Snitch, won, traveled to Lev3_Intro and returned control on foot.
All 26 samples of actors, animation, camera and offline audio matched.
The random seed, first 400 outputs, total count of 11,398,786 calls,
4,920,922-byte world and menu metadata matched across all eleven runs.

At 640 × 480 the configured render rates were 30, 60, 90, 120, 144, 165
and 240 Hz. Twelve captures per rate used aligned simulation boundaries.
The largest mean absolute channel difference against 60 Hz was 0.554
at 120 and 240 Hz, within the existing 1.0 threshold. At 60 Hz the
additional widths were 854, 1120, 768 and 1706, all at 480 pixels tall.
The width comparison covers state and saves. It makes no pixel equality
claim across aspect ratios. These were offscreen scheduling checks.
They do not measure achieved frame rate, audio device latency or
physical display output.

See seekerclock.log and the seekerclockcmd entry in campaign-23-probes.txt
in the same local artifact directory. This was a direct comparison,
separate from the New Game gate.

## Cave exit from New Game

The exact [hp1_cave_return command](#from-the-fifth-cave-book-to-campaign-quidditch)
passed in 4169.76 s on Linux x86_64, Release reference player a01777fc,
US data-hp1, offline audio and 60 Hz simulation. The 36 processes ran
430,227 simulation steps and 430,348 offscreen draws. The game saved
Lev2_Quid1 at 155 points after the fifth cave book and the last six
pickups. This test ends before the first match is played.

The first 34 processes matched the preceding hp1_fire_seeds run across
all 1,014 samples and both saved files at every stage. The last two
processes matched the two standalone title loads at 17 and 78 samples.
All comparisons covered tick, actors, animation, camera and audio.
The last two metadata files also matched. The world files had equal
lengths but different bytes.

| Stage | Full run | Direct load | Bytes different | Name positions different | Export bodies different |
| --- | --- | --- | ---: | ---: | ---: |
| Fifth book | startup-4qiwk7xz | startup-ds7j_p0u | 8,749 | 398 of 3,689 | 54 of 1,534 |
| Match entry | startup-ihf72wot | startup-695gntai | 208 | 15 of 2,299 | 0 of 355 |

The independent reader found equal package summaries, sets of names,
ordered import and export paths and counts of active exports by class.
Raw import records differed. These observations leave the origin and
impact of the serialization differences open. No comparison was
normalized in the gate. The same inspection of the first four cave
books found 406, 406, 398 and 398 reordered name positions and 55, 55,
54 and 54 differing export bodies respectively.

See out/hp1-canter/Testing/HP2/plan-baseline/Artifacts/hut-control.log
and hp1_cave_return/Artifacts under the same Testing/HP2 directory.
Build/feature-gates.json records this result without promotion.

## Campaign timing contract

Tests/Hp1CampaignMatch.py now exposes the [eleven-case comparison](#campaign-match-at-seven-rates)
through --timing. The default still plays the single original match.
Build/CMake/HP2Targets.cmake registers the extra test on Linux under
HP1_TEST_HIGH_REFRESH. Docs/OPERATIONS.md and Docs/BEHAVIOR_MATRIX.md
record the scope of this check. The new comparator read all eleven
recorded runs and matched all 26 samples per case, the random trace
and both saves. It checked twelve captures per rate at 640 × 480.
The [47-process replay from New Game passed](#campaign-timing-from-new-game).

```sh
cmake -S . -B out/hp1-managed
ctest --test-dir out/hp1-managed -N -L data-hp1
b=out/hp1-canter
cmake -S . -B "$b" -DHP1_TEST_HIGH_REFRESH=ON \
    -DHP1_REFERENCE_PLAYER="$PWD/out/hp1-cedar/hp1-reference/release/hp2_game_rust"
env -u WAYLAND_DISPLAY ctest --test-dir "$b" --no-tests=error -V -R '^hp1_campaign_timing$'
```

The managed configuration lists 103 HP1 tests. The cumulative index
also includes live audio. See campaign_timing-control.log in the same
canter log directory and campaign-timing.json, hut-shared.txt and
campaign-24-probes.txt under out/hp1-managed/Testing/HP2/hp1_campaign/Artifacts.
That local ledger includes hutresults, hmat, hfld, horder, hbyte, hutm
and tmproof. See campaign-23-probes.txt for bytecheck and ordertest.

## First campaign win from New Game

The [hp1_campaign_match command](#winning-the-first-campaign-match)
passed in 4360.29 s on Linux x86_64, Release reference player a01777fc,
US data-hp1. New Game through the first campaign Quidditch win took
443,381 simulation steps and 443,505 offscreen draws in 37 processes.
Walking resumed in Lev3_Intro with the same slot selected at 155 points.
The first 36 processes matched hp1_cave_return across 1,109 samples
and both save files at every stage.

The final process startup-vkffkhzw ran 13,154 steps and 13,157 draws.
It matched the standalone title replay startup-r94nwze3 in ticks, actors,
animation, camera and audio at all 19 samples. The 28-byte metadata file
matched. Both worlds were 4,920,922 bytes. They differed at 115 bytes,
with eight name positions different out of 3,607. The 462 import paths
and 1,512 export paths stayed in order, with 1,464 active exports in each.
No serialized export body differed. This comparison leaves both files
unchanged and does not establish byte identity.

See out/hp1-bark/Testing/HP2/plan-baseline/Artifacts/cup-control.log
and hp1_campaign_match/Artifacts under the same Testing/HP2 directory.
The local campaign-25-probes.txt described below includes cupresults,
cupm, cumat, cufld, cuorder and cubyte. The 36 earlier comparisons are
also in cup-shared.txt. Build/feature-gates.json records the result only
for the experimental profile.

## Fourth Lumos book and dungeon entrance

Tests/Hp1LumosExit.py continues the original campaign slot via the
stock title menu. Linux x86_64, Rust 1.99.1, Release reference player
a01777fc, US data-hp1, offline audio, 640 × 480 offscreen and 60 Hz
simulation. No runtime or shipping configuration changed in this slice.

| Menu continuation | Result | Steps | Draws | Samples | World and metadata bytes |
| --- | --- | ---: | ---: | ---: | --- |
| Fourth book | Seven targeted casts, both Doxies, three gargoyles, the lower island and the upper lift, then six stars and 205 points | 19,551 | 19,553 | 46 | 4,777,479 and 28 |
| Challenge exit | Ride the circulating platform, speak to the teacher and reach Lev3_PreDungeon with 225 points and zero current stars | 7,108 | 7,114 | 18 | 1,861,144 and 33 |
| Dungeon entrance | Pass the table and stair scenes, open the doors and regain walking control in Lev3_Dungeon at 225 points | 8,126 | 8,132 | 25 | 2,881,953 and 30 |

The second execution of each title route matched the exploratory run
at all 89 shared ticks for actors, animation, camera and audio. Both
files matched byte for byte at every save. The logs still contain
14,074, 4,044 and 3,860 Accessed None messages respectively, plus
the four known storybook texture lookups per run. These counts remain
visible. The results do not qualify warning-free playback.

On the way to the fourth book, jumping late lost the lift. Going
upstairs before using the lower passage left the far crossing dark.
The first full approach with all seven hits stopped at the railing
near (4895, 407). A shorter return and a diagonal approach cleared it.
In a diagnostic reload the next map drew five more frames than an
estimate that omitted travel. The title route checks six extra draws
including the initial load. In the next hall a turn at y = −1955
stopped against the pillar. Crossing at y = −2018 reached the scene
on the landing. No quick saves or state edits enter the test.

Build/CMake/HP2Targets.cmake registers hp1_lumos_exit. Docs/OPERATIONS.md
and Docs/BEHAVIOR_MATRIX.md describe the boundary. The 46-process run
from New Game is in progress. It ends before the Potions classroom.

```sh
cmake -S . -B out/hp1-managed
ctest --test-dir out/hp1-managed -N -L data-hp1
b=out/hp1-bark
cmake -S . -B "$b" -DHP1_TEST_HIGH_REFRESH=ON \
    -DHP1_REFERENCE_PLAYER="$PWD/out/hp1-cedar/hp1-reference/release/hp2_game_rust"
env -u WAYLAND_DISPLAY ctest --test-dir "$b" --no-tests=error -V -R '^hp1_lumos_exit$'
```

The managed configuration listed 104 data-hp1 tests, plus live audio
in a separate configuration. See out/hp1-bark/Testing/HP2 under
plan-baseline/Artifacts/lumos_exit-control.log and hp1_lumos_exit/Artifacts.
Under out/hp1-managed/Testing/HP2/hp1_campaign/Artifacts see
campaign-25-probes.txt, classnext177.log through classnext179.log,
vaultbook.log, valeslot.log and sumpgate.log. The local ledger includes
vproof, finishproof, baseproof, vaultmatch, valematch, basematch,
vcompare, basecompare and vstats.

## First two dungeon books

Tests/Hp1Potions.py loads the existing slot twice through the title
screen. Linux x86_64, Rust 1.99.1, Release HP1 reference player a01777fc
with US data-hp1, offline audio, 640 × 480 offscreen, 60 Hz simulation.
The test checks the saved player independently of the slot metadata.
No runtime code changed in this slice.

* The first load followed both stair flights, the classroom scene,
  a jump over the cauldron, the opening trapdoor, the fall and arrival
  below the classroom. Both door panels rotated. The first book held
  220 points, a last award of −5 and no Moly. The replay ran 8,412
  simulation steps, 8,414 draws and 29 checkpoints. The saved world
  was 2,887,657 bytes.
* The second load moved the tall blocks into the two halves of the pit,
  waited for both gates and pushed the short block back to the ledges.
  It checked all 14 spell targets, the ingredient disappearing, the gate
  opening and the rider rising with the lift. At book two the player had
  Moly and 220 points. The replay ran 14,903 steps, 14,905 draws and
  38 checkpoints. The saved world was 2,885,043 bytes.

The first approach stopped against the cauldron. A side approach caught
the table edge. A running jump reached the scene. In the pit room the
first crossing clipped the ledge. The successful route finishes the
climb before turning behind the block. Some manual probes also attempted
to overwrite the supplied quick slot. The save check rejected those
changes. The test uses campaign book saves only.

The first title probe of book two (classnext181) rejected an unchanged
GameSaveInfo0. Neither the map nor the three counters changed between
books, so both headers were identical. The existing same_info path
requires identical metadata, a fresh write timestamp and a changed world.
The strict replay (molybook) passed this check. In each of the two loads
both files matched the corresponding probe exactly. This includes both
30-byte headers. All 67 shared actor, animation, camera and audio samples
matched by tick. The two logs still recorded 2,718 and 8,639 Accessed None
messages and four storybook texture misses each.

Build/CMake/HP2Targets.cmake registers hp1_potions. The [48-process replay
from New Game passed](#potions-from-new-game). Docs/BEHAVIOR_MATRIX.md and Docs/OPERATIONS.md
record this boundary. The remaining dungeon crossings and ingredients
are outside this test.

```sh
cmake -S . -B out/hp1-managed
ctest --test-dir out/hp1-managed -N -L data-hp1
b=out/hp1-campaign
cmake -S . -B "$b" -DHP1_TEST_HIGH_REFRESH=ON \
    -DHP1_REFERENCE_PLAYER="$PWD/out/hp1-cedar/hp1-reference/release/hp2_game_rust"
env -u WAYLAND_DISPLAY ctest --test-dir "$b" --no-tests=error -V -R '^hp1_potions$'
```

The managed build listed 105 data-hp1 tests, with live audio registered
separately. See out/hp1-campaign/Testing/HP2 under plan-baseline/Artifacts/potions-control.log
and hp1_potions/Artifacts. Under out/hp1-managed/Testing/HP2/hp1_campaign/Artifacts
see campaign-26-probes.txt, classnext180.log, classnext181.terminal,
potbook.log and molybook.log. The ledger includes the exact probes,
potcase, pittag, mocase, moresult, potstats, p2trapcheck and p2ok.

## Lumos from New Game

The [hp1_lumos command](#four-lumos-rounds) passed in 4669.70 s.
The Linux x86_64 Release reference player a01777fc ran 39 processes,
471,564 simulation steps and 471,696 offscreen draws on US data-hp1.
The slot reached Lev3_Lumos with 205 points. The first 37 processes
matched hp1_campaign_match at 1,128 samples and in both save files at
every stage.

The last two processes matched the standalone title loads in tick,
actors, animation, camera, audio and both 28-byte metadata files.
The saved packages differed. Import and export paths retained their
order, and all serialized export bodies matched.

| Stage | Process | Compared with | Samples | World bytes | Different bytes | Changed name positions |
| --- | --- | --- | ---: | ---: | ---: | ---: |
| Staircase | startup-5izvalfe | startup-v65fmhnn | 22 | 4,927,033 | 117 | 8 of 3,681 |
| Lesson | startup-ep3pi5s3 | startup-ine4web_ | 52 | 4,812,430 | 69 | 5 of 3,351 |

See out/hp1-forest/Testing/HP2 under plan-baseline/Artifacts/lumos-control.log
and hp1_lumos/Artifacts. The local ledger below includes lumresults,
lumm, lmat, lfld, lorder and lbyte. The earlier comparisons are also in
lumos-shared.txt. Build/feature-gates.json records this result under
the experimental profile.

## Moving stones and dungeon recovery

Tests/Hp1Stones.py continues slot zero at book two. Linux x86_64,
Rust 1.99.1, Release HP1 reference player a01777fc, US data-hp1,
640 × 480 offscreen, 60 Hz simulation and offline audio.

* The first title load rode the sliding and rising platforms, took
  the first star, unlocked the gate, activated the next platform and
  reached the third book. Casting while the lift rose initially missed.
  The successful route takes the star before turning back to the switch.
* The next load jumped the falling stones and crossed two moving
  platforms. Walking onto the first gap fell short. Jumping cleared
  the stones, and a final left turn reached book four. Both books
  retained Moly, one star and 220 points. The seven spell targets,
  rotations, lock removal and fresh writes with identical metadata
  are checked separately.
* A third load collected the second star and stayed in the corridor.
  The ghost hit twice before the player died. A quick-slot probe
  lacked the selected campaign save for recovery. The menu run loaded
  slot zero twice in the same process, restored the player at the
  fourth book, raised all four stones, reset the door and restored
  the second pickup. The first star and the fourth book stayed
  collected. Neither file changed.

| Title replay | Steps | Draws | Samples | World bytes | Accessed None |
| --- | ---: | ---: | ---: | ---: | ---: |
| rockbook | 6,594 | 6,596 | 38 | 2,877,980 | 4,020 |
| jumpbook | 5,744 | 5,746 | 40 | 2,870,776 | 3,419 |
| ghostbook | 5,268 | 5,274 | 25 | 2,870,776 | 2,477 |

All 103 shared samples matched the three probes in tick, actors,
animation, camera and audio. The corresponding worlds and 30-byte
metadata files matched byte for byte. All three runs still logged
four storybook texture misses each.

Build/CMake/HP2Targets.cmake registers hp1_stones. Docs/OPERATIONS.md
and Docs/BEHAVIOR_MATRIX.md describe its coverage. No runtime code
changed. The 51-process run from New Game is in progress. The next
room and second ingredient remain outside this replay.

```sh
cmake -S . -B out/hp1-managed
ctest --test-dir out/hp1-managed -N -L data-hp1
b=out/hp1-forest
cmake -S . -B "$b" -DHP1_TEST_HIGH_REFRESH=ON \
    -DHP1_REFERENCE_PLAYER="$PWD/out/hp1-cedar/hp1-reference/release/hp2_game_rust"
env -u WAYLAND_DISPLAY ctest --test-dir "$b" --no-tests=error -V -R '^hp1_stones$'
```

The managed configuration listed 106 data-hp1 tests, with live audio
registered separately. See out/hp1-forest/Testing/HP2 under
plan-baseline/Artifacts/stones-control.log and hp1_stones/Artifacts.
The local out/hp1-managed/Testing/HP2/hp1_campaign/Artifacts directory
holds campaign-27-probes.txt, classnext182 through classnext184 and the
three title replays. The ledger includes the exact commands, d3proof,
d4proof, d5proof, dmatch, dcompare, d5match, d5compare and dsstats.

## Second ingredient and dungeon transfer

Tests/Hp1Bark.py resumes the fourth book through the title menu.
It checks the second star, the route past the ghost, the six gnomes,
Wiggentree Bark and all three pressure plates. Tests/Hp1Potions.py
now takes the exact expected pawn name for the saved world. It still
defaults to Harry1. The second map uses Harry0. No runtime code changed.

The first six-cast quick-load route opened both gates. The same route
from the menu left a gate shut. The second cast selected a gnome near
the statue but failed to stun it. It later hit the player. The new
route keeps that interaction and stuns the gnome in the open. The test
checks seven target selections, six knockbacks, six stuns and both
gates opening together. An early turn during the camera sequence left
the player facing the wall. Waiting for walking control fixed the angle.

The two blocks must move three times. The first holds the switch below
the second cage. The second raises the cage over the exit plate. Steering
the first block directly past the lowering cage hit the bars. Pulling
it closer before turning allowed the block to reach the last plate.
The test checks the cage coming back down and the exit opening.

On Linux x86_64, Rust 1.99.1, US data-hp1, Release reference a01777fc,
640 × 480 offscreen with offline audio at 60 Hz, the strict menu replay
startup-rwm_ae9m matched the exploratory startup-2sp129z0 in all 59
shared actor, animation, camera and audio samples. Each ran 12,794 steps
and 12,800 draws. Both wrote a byte-identical 2,527,645-byte world and
31-byte metadata file to slot zero. The player had two stars, 220 points,
Moly and Wiggentree Bark. The other two ingredient flags were clear.
Walking resumed in Lev3_DungeonB. Both logs still recorded 11,072
Accessed None messages and four storybook texture misses.

Build/CMake/HP2Targets.cmake registers hp1_bark. The 52-process replay
from New Game is in progress. Docs/OPERATIONS.md and Docs/BEHAVIOR_MATRIX.md
describe this boundary.

```sh
cmake -S . -B out/hp1-managed
ctest --test-dir out/hp1-managed -N -L data-hp1
b=out/hp1-story
cmake -S . -B "$b" -DHP1_TEST_HIGH_REFRESH=ON \
    -DHP1_REFERENCE_PLAYER="$PWD/out/hp1-cedar/hp1-reference/release/hp2_game_rust"
env -u WAYLAND_DISPLAY ctest --test-dir "$b" --no-tests=error -V -R '^hp1_bark$'
```

The managed configuration listed 107 data-hp1 tests. Live audio has
a separate registration. See out/hp1-story/Testing/HP2 under
plan-baseline/Artifacts/bark-control.log and hp1_bark/Artifacts.
The local out/hp1-managed/Testing/HP2/hp1_campaign/Artifacts directory
holds campaign-28-probes.txt, classnext185 through classnext189 and
barkbook. The ledger includes bproof, bkmat, bkcompare and bkstats.

## Three Lumos books from New Game

The [hp1_gargoyles command](#three-lumos-books) passed in 5253.95 s.
The Linux x86_64 Release reference player a01777fc ran 43 processes,
515,713 simulation steps and 515,857 offscreen draws on US data-hp1.
All 1,202 samples and both files at every save through process 39
matched hp1_lumos. The next four loads reached two more books, recovered
the second book after death, defeated Peeves and saved five stars and
205 points at the third book.

All 162 remaining samples matched the independent menu replays in
tick, actors, animation, camera and audio. Each 28-byte metadata file
matched. Each world differed at 69 bytes, with five changed name
positions. Imports, export order and all serialized export bodies
matched. No save data was rewritten for comparison.

| Stage | Process | Compared with | Samples | World bytes |
| --- | --- | --- | ---: | ---: |
| Book one | startup-am90ad6z | startup-6g68if_i | 52 | 4,812,881 |
| Book two | startup-_6dw6lk0 | startup-g4e1rc7h | 57 | 4,806,162 |
| Loss and recovery | startup-20bnhmot | startup-5fr9ny1v | 17 | 4,806,162 |
| Book three | startup-i5f_7z6f | startup-18odio4s | 36 | 4,795,701 |

See out/hp1-courtyard/Testing/HP2 under plan-baseline/Artifacts/gargoyles-control.log
and hp1_gargoyles/Artifacts. The local ledger below includes
gargoylesresults, gargoylesm, ggmat, ggfld, ggorder and ggbyte.
The prefix comparison is in gargoyles-shared.txt. Build/feature-gates.json
records this result under the experimental profile.

## First book on the rotating wall platforms

Tests/Hp1Potions.py lets the caller specify the exact pawn expected at
each position, keeping Harry1 as the existing default. The wall route
in the second dungeon map checks Harry0. The first approach fell when
the wall folded. Jumping sooner missed the ledge, and jumping after
running off the edge also fell. At the successful approach the player
jumped from the outer edge while each floor was horizontal. The test
checks the roll of all three movers and all four climbs.

In the first comparison of the checkpoint table, the player position
at step 1298 failed. The stored Y was −1702 in units of 1/1024, which
rounds to −2. I had transcribed it as +2. The corrected check keeps
exact equality. The last turn in two exploratory runs passed beside
the book. A shorter turn reached it. The fresh metadata file was
identical to the existing header. The saved world changed.

The strict title load startup-loegtmbq matched startup-4znfu9tb in all
26 shared samples and both files. Each load ran 4,504 steps and 4,506
offscreen draws and saved two stars, 220 points, Moly and Wiggentree
Bark in a 2,532,605-byte world with a 31-byte header.

## Upper wall and third star

Tests/Hp1Wall.py starts both sections from the menu. Lighting the
gargoyle raises three platforms to the star. The second cast raises
the central cage. Walking at the grate beside the star left the player
against the wall. Returning to the first book instead lets the player
climb the next three folding platforms. The checks cover both targets,
platform positions, pickups, switch rotation, cage height and the
disappearance of each book.

The second strict load startup-kmi61bei matched startup-fhk6n462 in all
37 samples, the 2,528,499-byte world and the 31-byte metadata file.
Both ran 8,102 steps and 8,104 offscreen draws. Slot zero held three
stars, 220 points and the same two ingredients. The first and second
pairs logged 2,212 and 4,572 Accessed None messages per run respectively,
plus four storybook texture misses each. These comparisons used
Linux x86_64, Rust 1.99.1, US data-hp1, reference a01777fc at 640 × 480
with a 60 Hz step and offline audio.

Build/CMake/HP2Targets.cmake registers hp1_wall. Docs/OPERATIONS.md and
Docs/BEHAVIOR_MATRIX.md describe its coverage. The 54-process run from
New Game is in progress. No runtime code changed.

```sh
cmake -S . -B out/hp1-managed
ctest --test-dir out/hp1-managed -N -L data-hp1
b=out/hp1-courtyard
cmake -S . -B "$b" -DHP1_TEST_HIGH_REFRESH=ON \
    -DHP1_REFERENCE_PLAYER="$PWD/out/hp1-cedar/hp1-reference/release/hp2_game_rust"
env -u WAYLAND_DISPLAY ctest --test-dir "$b" --no-tests=error -V -R '^hp1_wall$'
```

The managed tree listed 108 tests. Live audio registers separately.
See out/hp1-courtyard/Testing/HP2 under plan-baseline/Artifacts/wall-control.log
and hp1_wall/Artifacts. The local out/hp1-managed/Testing/HP2/hp1_campaign/Artifacts
directory holds campaign-29-probes.txt, classnext190, wallbook,
classnext191 and upperbook. The ledger includes floorproof, upperproof,
flmat, flcmp, fwm, fwqc and fwstats.

## Third ingredient and gallery

Tests/Hp1Mucus.py and Tests/Hp1Gallery.py use three more title loads
on the same slot. No manual saves or changes to runtime behavior enter
the tests. These checks used Linux x86_64, Rust 1.99.1, Release reference
a01777fc, US data-hp1, 640 × 480 offscreen, 60 Hz and offline audio.

| Stage | Menu check | Exploratory run | Samples | Steps | Draws | World bytes |
| --- | --- | --- | ---: | ---: | ---: | ---: |
| Third book | startup-n3g2wreh | startup-v_99zak1 | 47 | 8,828 | 8,830 | 2,525,807 |
| Fall and reload | startup-ya_uadar | startup-w50rqqjl | 20 | 5,303 | 5,309 | 2,525,807 |
| Fourth book | startup-gzau2zjk | startup-w55ot5b8 | 47 | 7,686 | 7,688 | 2,518,444 |

All 114 shared actor, animation, camera and audio samples matched.
The worlds and 31-byte metadata files also matched byte for byte.
The saves held three stars, 220 points, Moly, Wiggentree Bark and
Flobberworm Mucus. Dittany was still absent. The two books wrote new
worlds and refreshed the unchanged header. The loss left the slot intact.
The logs contain 5,879, 2,473 and 5,143 Accessed None messages per run
respectively, and four storybook texture misses each.

The third ingredient requires a second jump from the rim. The outer
walkway leads through an arch to the first switch. Casts from the
outside stopped at the wall. Riding the edge of the lift caught the
ceiling at the upper opening. Centering the player before casting
allowed the full ascent. The next switch starts the platform below
the stairs. Stopping short at the top missed the book. Two exploratory
falls from manually loaded slots reported a missing respawn slot.
The title test uses the campaign's actual slot zero.

The first approach to the gallery patrol took a hit. Waiting on the
landing let it pass. An early jump missed the light platform and
reloaded the third book. The test checks death, two loads of slot zero,
the original player position, inactive gargoyle, returned platform and
idle patrol. Taking off farther along the same ledge let the player
ride across. The first check for the successful crossing assumed
BloodyBaron1 still existed after the stairs. The capture showed that
both it and DestroyTrigger0 disappeared between steps 3615 and 3644.
The test now checks their presence before that crossing and their
absence afterward. It follows both vertical platforms through their
height change and checks the pull-up to the last stairs.

Build/CMake/HP2Targets.cmake registers hp1_gallery. Docs/OPERATIONS.md
and Docs/BEHAVIOR_MATRIX.md describe the boundary. The 57-process replay
from New Game is in progress.

```sh
cmake -S . -B out/hp1-managed
ctest --test-dir out/hp1-managed -N -L data-hp1
b=out/hp1-aspect
cmake -S . -B "$b" -DHP1_TEST_HIGH_REFRESH=ON \
    -DHP1_REFERENCE_PLAYER="$PWD/out/hp1-cedar/hp1-reference/release/hp2_game_rust"
env -u WAYLAND_DISPLAY ctest --test-dir "$b" --no-tests=error -V -R '^hp1_gallery$'
```

The managed tree listed 109 tests. Live audio registers separately.
See out/hp1-aspect/Testing/HP2 under plan-baseline/Artifacts/gallery-control.log
and hp1_gallery/Artifacts. The local out/hp1-managed/Testing/HP2/hp1_campaign/Artifacts
directory holds campaign-30-probes.txt, classnext192 through classnext194,
thirdbook, missbook and lightbook. The ledger includes mcproof, looseproof,
libproof, mcm, mcqc, mcstats, gam, gaqc and gastats.

## Lumos exit from New Game

The [hp1_lumos_exit command](#fourth-lumos-book-and-dungeon-entrance)
passed in 5855.71 s. The Linux x86_64 Release reference player a01777fc
completed 46 processes, 550,498 steps and 550,656 offscreen draws on
US data-hp1. All 1,364 samples and both files at every save through
the first 43 processes matched hp1_gargoyles. The last three loads
reached the fourth book and the award, saved 225 points and returned
walking control in Lev3_Dungeon.

All 89 remaining samples matched the independent menu runs in tick,
actors, animation, camera and audio. The metadata files matched. The
world differences were confined to name table positions. Import order,
export order and every export body matched.

| Stage | Process | Compared with | Samples | World bytes | Metadata bytes | Changed bytes | Changed names |
| --- | --- | --- | ---: | ---: | ---: | ---: | ---: |
| Fourth book | startup-9sjh2ehx | startup-ekox3_5_ | 46 | 4,777,479 | 28 | 69 | 5 of 3,337 |
| Award and travel | startup-fwxr2vi_ | startup-6wjyxs9q | 18 | 1,861,144 | 33 | 69 | 5 of 2,524 |
| Dungeon entrance | startup-o27vvjpb | startup-5ltm_vxt | 25 | 2,881,953 | 30 | 40 | 3 of 3,029 |

See out/hp1-bark/Testing/HP2 under plan-baseline/Artifacts/lumos_exit-control.log
and hp1_lumos_exit/Artifacts. The local ledger includes lumos_exitresults,
lumos_exitm, lxmat, lxfld, lxorder and lxbyte. The prefix comparison
is in lumos_exit-shared.txt. Build/feature-gates.json records this
result under the experimental profile.

## Dittany and the troll entrance

Tests/Hp1Dittany.py resumes the fourth gallery book through the menu.
Taking the upper corridor straight across the gate ran into the patrol.
Turning into the side opening before the patrol reached it allowed the
player to drop beside the block at full health. The route circles the
block and moves it 96 units with one cast. Later attempts to cast at the
same block from the original position selected a free target. A single
move was sufficient for all three climbs.

The first load checks the patrol, the moving gate, the block, three
pull-ups, the Dittany pickup, the classroom door and the teacher's
scene. The saved player in Lev3_PreTroll retained all four ingredients
and three stars. Both point counters changed from 220 to 217. The
second load climbs two staircases, enters Lev3_Troll through map travel
and stops at the roar with walking control. The same counters and all
four flags persisted again. No manual save enters the test. A longer
diagnostic that stood still at the roar led to defeat and an automatic
reload, adding five draws to that diagnostic.

Tests/Hp1Potions.py and Tests/Hp1Bark.py accept the expected saved
pawn and points for this transition. Earlier tests keep the same pawn
names and 220-point expectation. No runtime code changed.

On Linux x86_64, Rust 1.99.1, Release reference a01777fc, US data-hp1,
640 × 480 offscreen at 60 Hz with offline audio, both replays matched
the exploratory runs at every shared actor, animation, camera and audio
checkpoint and in both slot files.

| Destination | Menu check | Compared with | Samples | Steps | Draws | World and metadata bytes |
| --- | --- | --- | ---: | ---: | ---: | --- |
| Lev3_PreTroll | startup-qdao7w2n | startup-gmoxqzh7 | 42 | 11,785 | 11,791 | 1,517,055 and 31 |
| Lev3_Troll | startup-wf6zks6o | startup-qirrlvtt | 23 | 6,875 | 6,881 | 5,347,015 and 28 |

There were 6,605 and 2,576 Accessed None messages per run respectively
and four storybook texture lookups per run still failed. The actual
transition was directly from Lev3_DungeonB to Lev3_PreTroll. The
second campaign match remains unverified.

Build/CMake/HP2Targets.cmake registers hp1_dittany. Docs/OPERATIONS.md
and Docs/BEHAVIOR_MATRIX.md describe the boundary. The 59-process run
from New Game is in progress.

```sh
cmake -S . -B out/hp1-managed
ctest --test-dir out/hp1-managed -N -L data-hp1
b=out/hp1-bark
cmake -S . -B "$b" -DHP1_TEST_HIGH_REFRESH=ON \
    -DHP1_REFERENCE_PLAYER="$PWD/out/hp1-cedar/hp1-reference/release/hp2_game_rust"
env -u WAYLAND_DISPLAY ctest --test-dir "$b" --no-tests=error -V -R '^hp1_dittany$'
```

The managed tree listed 110 tests. Live audio registers separately.
See out/hp1-bark/Testing/HP2 under plan-baseline/Artifacts/dittany-control.log
and hp1_dittany/Artifacts. The local out/hp1-managed/Testing/HP2/hp1_campaign/Artifacts
directory holds campaign-31-probes.txt, classnext195, classnext196,
lastleaf and chasedoor. The ledger includes ditproof, preproof, ditm,
ditqc and ditstats.

## Campaign timing from New Game

The [hp1_campaign_timing command](#campaign-timing-contract) passed
in 7140.69 s on Linux x86_64 with Rust 1.99.1, Release reference
a01777fc and US data-hp1. The first 36 loads matched hp1_cave_return
in all 1,109 samples and both save files at every step. They covered
430,227 steps and 430,348 offscreen draws.

Each replay from that match slot ran 13,160 simulation steps, won the
match and returned walking control in Lev3_Intro. At all 26 checkpoints
actors, animation, camera and offline audio matched. So did the random
seed, first 400 outputs, call count of 11,398,786 and both slot files
(4,920,922 and 28 bytes). All 47 processes together covered 574,987
simulation steps and 675,815 offscreen draws including progress frames.

| Width at 480 high | Requested Hz | Process | Draws | Largest mean channel error across 12 images |
| ---: | ---: | --- | ---: | ---: |
| 640 | 60 | startup-5vefilcr | 13,163 | Reference |
| 640 | 30 | startup-fdllkk3v | 13,163 | 0 |
| 640 | 90 | startup-o80for7p | 19,743 | 0.0000163 |
| 640 | 120 | startup-32mfjvox | 26,323 | 0.5535710 |
| 640 | 144 | startup-sjcf53p7 | 31,587 | 0.0000326 |
| 640 | 165 | startup-l814iggm | 36,193 | 0.0000326 |
| 640 | 240 | startup-xbf0aotp | 52,643 | 0.5535710 |
| 854 | 60 | startup-xf1fg58a | 13,163 | State only |
| 768 | 60 | startup-1qj9gbkf | 13,163 | State only |
| 1120 | 60 | startup-yza5hutb | 13,163 | State only |
| 1706 | 60 | startup-r2yd_b38 | 13,163 | State only |

The image limit was 1.0. The 30 Hz case requested 6,580 output ticks.
The engine also drew intermediate simulation steps offscreen. These
counts do not measure sustained FPS or physical scanout.

See out/hp1-canter/Testing/HP2 under plan-baseline/Artifacts/campaign_timing-control.log
and hp1_campaign_timing/Artifacts/campaign-timing.json. The local probe
ledger below includes campaign_timingresults, campaign_timingm and
ctdetail. See also campaign_timing-shared.txt. Build/feature-gates.json
records the pass without promotion.

## Chase save book

Tests/Hp1Troll.py continues hp1_dittany through the title menu. The
route holds forward, jumps nine times and steers through the bends
during the last four jumps. It checks takeoff, flight and landing,
the pursuing actor's position, the disappearance of the book and
the saved counters. Reaching the book saved 61 beans, three stars,
217 points and the four ingredients. Staying still beyond the book
led to defeat in the longer diagnostic. The test ends with the
player still ahead of the pursuer.

Early runs missed the bends or landed short. Two runs that reached
the book changed slot 99 unexpectedly in the diagnostic harness.
The files passed the world check. Declaring the expected save in
beet907 verified that transition. The title-menu test uses slot 0
and normal movement only.

On Linux x86_64 with Rust 1.99.1, Release reference a01777fc and US
data-hp1 at 640 × 480, 60 Hz offscreen with offline audio, startup-4k5kn75p
completed 6,740 steps and 6,742 draws. All 32 tick, actor, animation,
camera and audio samples matched startup-14ycmeqc. The world and
metadata matched byte for byte at 5,334,682 and 28 bytes. Both runs
logged 37 Accessed None messages and four failed storybook texture
lookups.

Build/CMake/HP2Targets.cmake registers hp1_troll. Docs/OPERATIONS.md
and Docs/BEHAVIOR_MATRIX.md describe the coverage. No runtime change
was needed. The 60-process replay from New Game is in progress.

```sh
cmake -S . -B out/hp1-managed
ctest --test-dir out/hp1-managed -N -L data-hp1
b=out/hp1-canter
cmake -S . -B "$b" -DHP1_TEST_HIGH_REFRESH=ON \
    -DHP1_REFERENCE_PLAYER="$PWD/out/hp1-cedar/hp1-reference/release/hp2_game_rust"
env -u WAYLAND_DISPLAY ctest --test-dir "$b" --no-tests=error -V -R '^hp1_troll$'
```

The managed tree listed 111 tests, with live audio available separately.
See out/hp1-canter/Testing/HP2 under plan-baseline/Artifacts/troll-control.log
and hp1_troll/Artifacts. Under out/hp1-managed/Testing/HP2/hp1_campaign/Artifacts
see campaign-32-probes.txt, classnext197, racebook, beet905 through
beet907 and the trproof, trm, trqc and trstats ledger entries.

## Potions from New Game

The [hp1_potions command](#first-two-dungeon-books) passed in 6511.69 s.
On Linux x86_64, US data-hp1, Release reference a01777fc, 640 × 480 with
offline audio, the 48 processes covered 573,813 steps and 573,975
offscreen draws. All 1,453 samples and both files at every save through
process 46 matched hp1_lumos_exit. The next two launches reached both
dungeon books with 220 points and saved the first ingredient.

The last 67 samples matched the independent menu runs in tick, actor
state, animation, camera and audio. The 30-byte metadata files matched.
The world files differed by 40 bytes each, all in three name positions.
Package summaries, import records, export order and every export body
matched.

| Book | Process | Compared with | Samples | World bytes | Names | Exports |
| --- | --- | --- | ---: | ---: | ---: | ---: |
| First | startup-ggw86bam | startup-ia4uh36i | 29 | 2,887,657 | 3,106 | 1,022 |
| Second | startup-u1gv7tnn | startup-5_r4qtou | 38 | 2,885,043 | 3,101 | 1,020 |

See out/hp1-campaign/Testing/HP2 under plan-baseline/Artifacts/potions-control.log
and hp1_potions/Artifacts. See potions-shared.txt and the ledger below
for potionsresults, potionsm, ptmat, ptfld, ptorder and ptbyte.
Build/feature-gates.json records the pass without promotion.

## Bathroom and second campaign match

Tests/Hp1Bathroom.py starts from the chase book and checks the return
to the bathroom, fast spell projectiles, interruptions to the ally,
the rising and moving club, its fall and the troll's Concussed state.
The match save contains the broom pawn with 64 beans, three stars,
217 points, full health and all four ingredients. Travel showed all
three intro stages and then movement across the pitch.

In direct diagnostics, stopping early or leaving long intervals
between casts led to defeat and extra automatic reloads. Beet913 reached
the match, but its diagnostic expected ten extra draws and measured
seven. That run did not pass. The title-menu attempts classnext198
through classnext200 lost the fight. The first menu win used short
casts every 25 simulation steps. A second pattern with 33-step spacing
also reached the match.

A shorter input ending at the last visible spell (startup-y_th4te3)
passed the 37 local assertions but differed from startup-2e4mmqec in
five actor, eleven animation, one camera and six audio samples. Metadata
matched. The world differed by 113 bytes in 30 export bodies, including
the broom, Snitch, camera and bludgers. The input timelines differed
during the scene change. Keeping the full input through the change
reproduced both files byte for byte.

Tests/Hp1SecondMatch.py uses the occupied slot from that fight. After
two missed catch windows it recovers the Snitch and catches it in the
third. The referee reaches GameWon. The victory lap and scenes lead to
Lev4_Sneak, where the invisible pawn walks and the first guard starts
patrolling. A local input diagnostic recorded a 190–120 win on this
course. The ordinary player checks the win and travel states, not
the numerical score. The 170 key assignments reproduce all the held
keys from the diagnostic. No diagnostic player is needed by CTest.

Both checks used Linux x86_64, Rust 1.99.1, Release reference a01777fc,
US data-hp1, 640 × 480 at 60 Hz offscreen and offline audio. All shared
actor, animation, camera and audio samples and both files at each save
matched the runs with identical controls.

| Destination | Test function | Compared with | Samples | Steps | Draws | World and metadata bytes |
| --- | --- | --- | ---: | ---: | ---: | --- |
| Lev3_Quid2 | startup-8x585tp7 | startup-2e4mmqec | 37 | 13,254 | 13,257 | 1,463,023 and 28 |
| Lev4_Sneak | startup-4dpqr8dt | startup-q54omfjf | 26 | 13,260 | 13,263 | 3,403,710 and 28 |

The test functions logged 8,603 and 2,104 Accessed None messages
respectively, plus four failed storybook lookups each. The exploratory
bathroom run continued another 945 steps and logged 9,548 Accessed None
messages. Build/CMake/HP2Targets.cmake registers hp1_second_match.
Docs/OPERATIONS.md and Docs/BEHAVIOR_MATRIX.md record coverage. The
62-process replay from New Game is in progress.

```sh
cmake -S . -B out/hp1-managed
ctest --test-dir out/hp1-managed -N -L data-hp1
b=out/hp1-campaign
cmake -S . -B "$b" -DHP1_TEST_HIGH_REFRESH=ON \
    -DHP1_REFERENCE_PLAYER="$PWD/out/hp1-cedar/hp1-reference/release/hp2_game_rust"
env -u WAYLAND_DISPLAY ctest --test-dir "$b" --no-tests=error -V -R '^hp1_second_match$'
```

The managed configuration reported 112 HP1 tests. Live audio registers
separately. See out/hp1-campaign/Testing/HP2 under plan-baseline/Artifacts/second_match-control.log
and hp1_second_match/Artifacts. The local ledger is
out/hp1-managed/Testing/HP2/hp1_campaign/Artifacts/campaign-33-probes.txt.
See brproof, brorder, brbyte, brqc, brbigproof, brfm, brfqc, brfstats,
qcourse4, qencode, qvalidate, qqproof, qqm, qqqc and qqstats. The
instrumented input recorder is described in campaign-20-probes.txt.

## Second match direct launch

Launching Lev3_Quid2 directly and quickloading the diagnostic slot
both left the player at (478, -1581, -1190). Forward input changed
velocity without moving the broom. Two diagnostic pursuits stayed at
zero progress. They also drew five loading frames against an initial
estimate of four. The regular player then reproduced the blocked motion
with and without a quickload (beet915 and beet916).

A local movement trace showed GameIntro going straight to GameIntro3.
At step 1667 the broom moved back from the flight path to z = -1093.
At step 1668 MoveSmooth applied a 100-unit downward move while world
collision was off. Collision resumed at step 1670 with the pawn below
the BSP boundary at z = -1152. The campaign slot loaded via the title
includes GameIntro2 and avoids this transition. No collision bypass,
coordinate correction or script substitution was added.

See the same ledger for q2geom, qall, altprobe, alt2, beet917, beet918,
altorigin and qintro. The private altitude diagnostic builds 73125b93
and 4f67a7f7 were made in the campaign artifact tree from the isolated
source assembly at 6ba8eff. The trace is in Lev3_Quid2-c5jepwt5/menu.log.
Direct entry remains unresolved.

## First cloak patrol

The first Lev4_Sneak patrol must catch a player crossing too early,
restore the original slot and return control. Waiting until the patrol
turns instead allows an aimed cast, gate rotation and a new book save.
Tests/Hp1Sneak.py checks both from the title. Tests/Hp1Potions.py now
checks the Hub4.InvisibleHarry class for this pawn. It still requires
HarryPotter.Harry for the dungeon saves.

The first capture diagnostic expected three additional draws and got
six as the slot loaded twice. The strict contract now checks both map
loads, possessions, capture, frozen and death states, restored patrol,
zero casts and both original files. In the success case it checks the
investigation, gate rotation, disappearing book and a rewritten world
with identical, freshly written metadata. All four ingredients, three
stars and 217 points survived. The slot displayed 64 beans.

Tests/Hp1Resume.py records a private checkpoint after a successful
Tests/Hp1SecondMatch.py or Tests/Hp1Sneak.py run. Build/CMake/HP2Targets.cmake
registers hp1_sneak for the full replay and hp1_campaign_resume only
with HP1_TEST_CAMPAIGN_CHECKPOINT. The latter validates the data tree
and checks the local manifest, player and both slot hashes. This checks
identity and accidental changes. It requires a trusted local source.
Seven separate mutations of version, profile, player, manifest, slot
digests and each save file were rejected.

Linux x86_64, US retail data-hp1, Release interpreter a01777fc, offline
audio, 640 × 480 at 60 Hz. For this measurement skseed used the existing
second_win result from cloakentry and required both recorded hashes
and the binary identity. No new playthrough is inferred from this run.

```sh
cmake -S . -B out/hp1-managed
ctest --test-dir out/hp1-managed -N -L data-hp1
b=out/hp1-flame
p=out/hp1-managed/Testing/HP2/hp1_campaign/Artifacts
cmake -S . -B "$b" -DHP1_TEST_CAMPAIGN_CHECKPOINT="$PWD/$p/checkpoint-ctrtee1s/checkpoint.json" -DHP1_TEST_HIGH_REFRESH=ON -DHP1_REFERENCE_PLAYER="$PWD/out/hp1-cedar/hp1-reference/release/hp2_game_rust"
env -u WAYLAND_DISPLAY ctest --test-dir "$b" --no-tests=error -V -R '^hp1_campaign_resume$'
```

The managed tree listed 113 HP1 tests without the optional checkpoint.
The two-process segment passed in **124.79 s**. hp1_sneak remains a
separate 64-process New Game test with no result yet. Its assertions
also passed in two independent title loads from the same local save.

| Result | Segment process | Independent | Steps | Offscreen draws | Samples |
| --- | --- | --- | ---: | ---: | ---: |
| Caught and restored | startup-bmpc36_9 | startup-y8a_r6zg | 5,086 | 5,092 | 11 |
| First book | startup-ivfs7dp6 | startup-ea1qiy0z | 5,155 | 5,157 | 10 |

Actors, animation, audio, camera and both files matched in each pair.
See out/hp1-flame/Testing/HP2 under plan-baseline/Artifacts/sk-short-control.log
and hp1_campaign_resume/Artifacts. The new checkpoint is checkpoint-xgh7z9at.
The local ledger at $p/campaign-34-probes.txt includes beet919 through
beet927, classnext204 and 205, cloakloss, cloakbook, skdata, skproof,
skm, skqc, skstats, skcm, resinit, skconf, skseed, skreject, skgate1,
skshort, skq2 and the edits to this file, Docs/BEHAVIOR_MATRIX.md,
Docs/OPERATIONS.md and Build/feature-gates.json. The gate stays experimental.

## Stones from New Game

The full Linux data-hp1 run of hp1_stones passed in **6856.90 s**
with the 64-bit a01777fc reference player. From the same US profile
it ran 51 processes for 591,419 steps and 591,591 offscreen draws.
The first 48 matched the hp1_potions run at 1,520 samples and in
both files at every slot. The final three matched the independent
title loads for actors, animation, camera and offline audio.

| Step | New Game | Independent | Samples | World bytes | Names | Exports |
| --- | --- | --- | ---: | ---: | ---: | ---: |
| Third dungeon book | startup-vv53i7kp | startup-zzgbm9u2 | 38 | 2,877,980 | 3,097 | 1,015 |
| Fourth dungeon book | startup-c83n59ty | startup-vvx1u_yb | 40 | 2,870,776 | 3,089 | 1,010 |
| Recovery | startup-j8_dzinh | startup-bm7ty4cd | 25 | 2,870,776 | 3,089 | 1,010 |

The three pairs had matching 30-byte metadata. Each world differed
by 40 bytes at three name positions. Summaries, imports, export order
and every export body matched. See the [stones command](#moving-stones-and-dungeon-recovery),
out/hp1-forest/Testing/HP2 under plan-baseline/Artifacts/stones-control.log
and hp1_stones/Artifacts. The prefix comparison is at
out/hp1-managed/Testing/HP2/hp1_campaign/Artifacts/stones-shared.txt.

Six concurrent New Game tests were interrupted during host memory
exhaustion. These have no CTest verdict. The last observed process
counts include partially executed processes.

| Build under out | Test | Launched |
| --- | --- | ---: |
| hp1-story | hp1_bark | 41/52 |
| hp1-courtyard | hp1_wall | 34/54 |
| hp1-aspect | hp1_gallery | 23/57 |
| hp1-bark | hp1_dittany | 16/59 |
| hp1-canter | hp1_troll | 13/60 |
| hp1-campaign | hp1_second_match | 6/62 |

The first hp1_sneak run in out/hp1-forest was interrupted in its
first process when work paused. Subsequent verification uses one
long replay at a time. Each earlier segment result stands separately.

## Second cloak book

The campaign slot must survive the second guard and both switches,
keeping the ingredients and progress intact. Tests/Hp1Stacks.py
and Tests/Hp1Resume.py follow the patrol from the first cloak book.
The guard investigates the first cast, passes the recess, then looks
toward the second switch. Crossing early in the development runs led
to capture. Quickloads from an isolated manual save then found no
automatic slot. The title route uses the real campaign slot throughout.

```sh
b=out/hp1-flame
cmake -S . -B "$b" -DHP1_TEST_CAMPAIGN_CHECKPOINT="$PWD/$b/Testing/HP2/hp1_campaign_resume/Artifacts/checkpoint-xgh7z9at/checkpoint.json" -DHP1_TEST_HIGH_REFRESH=ON -DHP1_REFERENCE_PLAYER="$PWD/out/hp1-cedar/hp1-reference/release/hp2_game_rust"
env -u WAYLAND_DISPLAY ctest --test-dir "$b" --no-tests=error -V -R '^hp1_campaign_resume$'
```

Linux x86-64, data-hp1, reference player a01777fc, 640×480,
60 Hz with offline audio. The test passed in **369.39 s** from
the first book to checkpoint-k3to5gn6. The 9,843 steps produced
9,845 offscreen draws. All 23 actor, animation, audio and camera
samples from startup-ib7zrovz matched startup-qnyspp3p. Both files
matched byte for byte, 3,402,407 bytes for the world and 28 for
metadata. The save had 64 beans, three stars, 217 points and all
four ingredients. See $b/Testing/HP2 under hp1_campaign_resume/Artifacts
and plan-baseline/Artifacts/stacks-short-control.log. Local diagnostics
beet928 through beet955 and classnext206 through classnext208 are
under out/hp1-managed/Testing/HP2/hp1_campaign/Artifacts. An initial
same-metadata check without the slot advance option was rejected
before launch. It was corrected for the real book write.

## Bookcase collision

The control player a01777fc activated spellTrigger12. Mover15 froze
at a pitch of **1,466**, blocking access to the upper walkway. A
breakpoint in our Rust mover dispatch identified the contact at
(3358.493, −1621.294, 259.563), collision radius and height 5. The
matching spellFlip projectile had world collision and neither blocking
flag. It disappeared two steps later. Treating this bounds hit as a
blocking hit stopped interpolation permanently. The map's second key
moves X from 3,424 to 3,408 and tilts the brush by **8,800** over
0.3 seconds.

In crates/hp2-engine/src/level_move_owner.rs the HP1 moving-brush
sweep now treats an Engine.Projectile with neither blocking flag as
a touch. The change is directional. Projectile movement against the
world, transformed brush encroachment, blocking actors and HP2 retain
the existing checks. Tests/Hp1Shelf.py and Build/CMake/HP2Targets.cmake
exercise the path from the second cloak book. Supply the exact player
that produced the checkpoint when comparing builds. The test rehashes
that player, the data manifest and both save files before launching
the candidate, whose identity is also logged.

```sh
export CARGO_PROFILE_TEST_DEBUG=0 CARGO_BUILD_JOBS=3
env -u WAYLAND_DISPLAY ctest --test-dir out/linux-x64 --no-tests=error -V -R '^engine_actcol_contracts$'
checkpoint="$PWD/out/hp1-flame/Testing/HP2/hp1_campaign_resume/Artifacts/checkpoint-k3to5gn6/checkpoint.json"
producer="$PWD/out/hp1-cedar/hp1-reference/release/hp2_game_rust"
b=out/hp1-cedar
cmake -S . -B "$b" -DHP1_TEST_STACKS_CHECKPOINT="$checkpoint" -DHP1_TEST_STACKS_PLAYER="$producer"
env -u WAYLAND_DISPLAY ctest --test-dir "$b" --no-tests=error -V -R '^hp1_bookshelf$'
```

The data-none control passed in 175.87 s. On the old player the
first hp1_bookshelf failed at step 3,299 with pitch 1,466 (60.22 s,
startup-gu_a2ih3). The isolated build 68fa5df5 reached the final key
and climbed onto the upper shelves. The changed source file matched
the one used for the following Linux Release build.

```sh
b=out/hp1-thorn
mkdir -p "$b/Testing/HP2/plan-baseline/Artifacts"
cp -a --reflink=auto out/hp1-cedar/hp1-reference "$b/"
cmake -S . -B "$b" -DCMAKE_BUILD_TYPE=Release -DHP1_BUILD_REFERENCE_PLAYER=ON -DHP1_TEST_HIGH_REFRESH=ON -DHP1_TEST_DXT1_GPU=ON
cmake -S . -B "$b" -DHP1_TEST_STACKS_CHECKPOINT="$checkpoint" -DHP1_TEST_STACKS_PLAYER="$producer"
cmake --build "$b" --target hp1_reference_player --parallel 2
for t in hp1_bookshelf hp1_mover_resume hp1_spell hp1_save_roundtrip; do
  env -u WAYLAND_DISPLAY ctest --test-dir "$b" --no-tests=error -V -R "^$t$" || exit 1
done
for t in engine_actcol_contracts engine_physic_dispatch_contracts engine_hp1_coasting_contracts; do
  env -u WAYLAND_DISPLAY ctest --test-dir out/linux-x64 --no-tests=error -V -R "^$t$" || exit 1
done
```

With player 51ce8423 the four data-hp1 tests passed in 68.05,
61.00, 20.07 and 24.31 s. The three data-none controls passed in
80.50, 3.93 and 0.23 s. These controls do not qualify HP2 retail.
The stronger test adds checks during interpolation, projectile removal,
the jump onto the shelf, two ledge grabs, a fifth target and both
panels of the lower gate.

```sh
env -u WAYLAND_DISPLAY ctest --test-dir out/hp1-thorn --no-tests=error -V -R '^hp1_bookshelf$'
```

It passed in **71.66 s**, 8,244 steps and 8,245 offscreen draws at
640×480 and 60 Hz with offline audio. All 28 shared samples and
both unchanged slot files in startup-12y57mm5 matched startup-luzly33d.
See the build trees under Testing/HP2, hp1_bookshelf/Artifacts and
plan-baseline/Artifacts/shelf-{before,after,climb}-control.log.
Additional private diagnostics are under the managed campaign artifacts,
beet956 through beet986, classnext209 through classnext211, shelf.gdb,
flags.gdb and shelf-dev. The gate remains experimental.

## Player checks after the shelf fix

The Linux x86_64 Release reference player 51ce8423 must still reject a
mixed data root, use a separate save directory and present the three
entry maps. These runs use US data-hp1 under Xwayland, RADV NAVI10 on the
Radeon RX 5600M. The desktop reported 1920×1080 at 59.88 Hz.

```sh
export DISPLAY="$(systemctl --user show-environment|sed -n 's/^DISPLAY=//p')" XAUTHORITY="$(systemctl --user show-environment|sed -n 's/^XAUTHORITY=//p')"
test -n "$DISPLAY" && test -r "$XAUTHORITY" && xdpyinfo |grep 'dimensions:' || exit 1
b=out/hp1-thorn
for t in hp1_data_admission hp1_save_isolation hp1_smoke
do
    env -u WAYLAND_DISPLAY ctest --test-dir "$b" --no-tests=error -V -R "^$t$" || exit 1
done
```

All three passed in 1.11, 14.18 and 43.22 s. The driver presented
120 frames each in startup, Entry and Lev_Tut1 with zero occluded.
See Testing/HP2/plan-baseline/Artifacts/shelf-screen-control.log and
hp1_smoke/Artifacts/wgpu-smoke-* in that tree.

I also sampled the active 640×480 library replay in classnext213.
The work directory w was startup-app254rn under
out/hp1-managed/Testing/HP2/hp1_campaign/Artifacts. The PID matched
both that working directory and the 51ce8423 executable.

```sh
perf record -e cpu-clock:u -F 333 -p "$pid" -o "$w/shelf-samples.data" -- sleep 19
perf record -e cpu-clock:u -F 333 -p "$pid" -o "$w/shelf-steady.data" -- sleep 41
for label in shelf-samples shelf-steady
do
    perf report -i "$w/$label.data" --stdio --no-children --percentage absolute --percent-limit 0.32 --sort symbol >"$w/$label.txt"
done
```

The two CPU profiles recorded 5,769 and 10,827 samples with zero lost.
PNG deflate spent 12.93% and 10.83% in compress_inner. Actor cleanup
spent 2.74% and 2.76% in cleanup_destroyed_direct. I selected fewer
screenshots for exploratory route searches. Named tests kept their
capture requirements. These are offscreen profiling samples during
concurrent work. They establish neither display FPS nor GPU time.

## Third cloak book

Continue from the second book through the library using only the
normal title slot, movement, jumps, aiming and spells. The guard must
respond to the lower switch. Three trips over the tilted shelf and
the Lumos platforms must open the remaining passages. Check the actual
tower book, stored inventory and new save pair.

Tests/Hp1Library.py reuses the mover and patrol checks in Hp1Shelf.
Build/CMake/HP2Targets.cmake registers hp1_library alongside
hp1_bookshelf. Tests/Hp1Resume.py also recognizes same-player stacks
checkpoints. This run checks the older producer a01777fc and runs
the candidate 51ce8423 on the original slot. The local checkpoint
records the candidate, manifest, source receipt and both file hashes.

```sh
b=out/hp1-thorn
cmake -S . -B "$b" -DHP1_TEST_STACKS_CHECKPOINT="$PWD/out/hp1-flame/Testing/HP2/hp1_campaign_resume/Artifacts/checkpoint-k3to5gn6/checkpoint.json" -DHP1_TEST_STACKS_PLAYER="$PWD/out/hp1-cedar/hp1-reference/release/hp2_game_rust"
env -u WAYLAND_DISPLAY ctest --test-dir "$b" --no-tests=error -V -R '^hp1_library$'
```

First continuous attempts classnext215 and classnext216 missed the red
carpet. The climb finished at yaw 16,383. At step 21,724 Harry was on
the divider at (3058, −786, 428) and the next spell missed the switch.
A five-unit horizontal mouse turn before the jump reached yaw 16,631
and cleared the divider. No collision or script change was needed.
The manual diagnostics beet987 through beet1078 and title attempts
classnext212 through classnext217 are under the managed campaign
artifacts. Quickloads and missed spells do not qualify the route.

**hp1_library passed in 478.26 s** on Linux x86_64, experimental
data-hp1 at 640×480, 60 Hz, offline audio. In startup-s0xuv_ir,
34,878 steps and 34,880 offscreen draws reached the third book with
14 exact spell targets, 68 beans, three stars, 217 points and all
four ingredients. The 72 samples matched classnext217 on actors,
camera, audio and animation. Both save files matched byte for byte.
Save0.usa was 3,384,818 bytes (350b2ecb2269) and GameSaveInfo0 was
28 bytes (e5097c013dc2), with SHA-256 prefixes in parentheses.
See out/hp1-thorn/Testing/HP2/hp1_library/Artifacts, including
checkpoint-i6unc2hq, and plan-baseline/Artifacts/library-control.log.
This run starts from a local second book. It does not extend the
verified replay from New Game.

## Tower and return

A verified third book must lead to the next level through normal travel.
Tests/Hp1Tower.py and Tests/Hp1Resume.py add the library to tower segment.
No slot renaming or direct map selection is involved. The
first joined diagnostic beet1101 started its turn during a scene.
After waiting for player control, the first title replay classnext218
got caught. SneakFilch7 was already turning back as the player
passed the arch and the game reloaded the old slot. Starting earlier
and crossing straight ahead keeps the guard at the far patrol point.
Short diagnostics beet1080 through beet1104 are in the managed campaign
artifacts. They include interrupted movements and manual saves.

```sh
b=out/hp1-thorn
cpfile="$PWD/out/hp1-thorn/Testing/HP2/hp1_library/Artifacts/checkpoint-i6unc2hq/checkpoint.json"
cmake -S . -B "$b" -DHP1_TEST_CAMPAIGN_CHECKPOINT="$cpfile"
env -u WAYLAND_DISPLAY ctest --test-dir "$b" --no-tests=error -V -R '^hp1_campaign_resume$'
```

**hp1_campaign_resume passed in 115.14 s** with 51ce8423, Linux
x86_64, data-hp1, 640×480 at 60 Hz with offline audio. The slot led
through the light platforms, bridge rotation, both patrols, tower lift,
roof and the return to Lev4_Sneak2. The lift rose from 1,184 to 2,512.
The new world had no old slot actors in the three arrival samples.
Control returned, the guard resumed patrol and the save held 68 beans,
three stars, 217 points and all four ingredients. The 11,156 steps
required 11,159 offscreen draws. All 27 actor, camera, audio and
animation samples and both save files matched classnext219.
Save0.usa was 6,929,046 bytes (eb9729c1b056), GameSaveInfo0 was
29 bytes (73ec4067402e). See Testing/HP2/plan-baseline/Artifacts/tower-control.log
and hp1_campaign_resume/Artifacts/{startup-vkns637d,checkpoint-dp074v5g}
in the same tree. The return patrol and subsequent books remain separate.

## Local Linux player

For local testing I removed unused symbols from a separate copy of the
same Release reference player. The original remains available for debug
symbols and checkpoint identity checks. HP2 build and install targets
stay unchanged. The copy remains outside Git.

```sh
b=out/hp1-lantern
d="$b/Testing/HP2/plan-baseline/Artifacts"
mkdir -p "$d"
test ! -e "$b/bin/hp2_game_rust"
mkdir -p "$b/bin"
objcopy --strip-unneeded out/hp1-thorn/hp1-reference/release/hp2_game_rust "$b/bin/hp2_game_rust"
sha256sum "$b/bin/hp2_game_rust" | tee "$d/player.sha256"
stat -c '%n %s' out/hp1-thorn/hp1-reference/release/hp2_game_rust "$b/bin/hp2_game_rust"
readelf -d "$b/bin/hp2_game_rust" >"$d/dynamic.txt"
ldd "$b/bin/hp2_game_rust" >"$d/dependencies.txt";if grep -q 'not found' "$d/dependencies.txt";then exit 1; fi
cmake -S . -B "$b" -DCMAKE_BUILD_TYPE=Release -DHP1_REFERENCE_PLAYER="$PWD/$b/bin/hp2_game_rust" -DHP1_TEST_HIGH_REFRESH=ON -DHP1_TEST_DXT1_GPU=ON >"$d/configure.log" 2>&1 || { tail -12 "$d/configure.log";exit 1; }
export DISPLAY="$(systemctl --user show-environment|sed -n 's/^DISPLAY=//p')" XAUTHORITY="$(systemctl --user show-environment|sed -n 's/^XAUTHORITY=//p')"
test -n "$DISPLAY" && test -r "$XAUTHORITY" && xdpyinfo |grep 'dimensions:' || exit 1
for t in hp1_data_admission hp1_save_isolation hp1_smoke hp1_extended_smoke hp1_desktop_sweep
do
    env -u WAYLAND_DISPLAY ctest --test-dir "$b" --no-tests=error -V -R "^$t$" || exit 1
done
```

The file shrank from 129,568,560 to 24,564,176 bytes.
SHA-256 `6cec326ed49fddd5da414a3bbacdf577a0bf8d5703622f5200802b01135211f5`.
All shared libraries resolved locally. The first four tests passed in
0.18, 10.27, 42.04 and 102.04 s. The two smoke tiers cover ten maps.

**hp1_desktop_sweep passed in 612.76 s** with the separate copy.
All 41 reports show data-hp1 and exactly 120 frames presented, zero
occluded, zero outdated and zero other failures, a total of 4,920
presentations on RADV NAVI10. See Testing/HP2/plan-baseline/Artifacts
in this tree for local-binary-control.log, the hash and dependency
reports. Per-map wgpu-smoke-report.json files are under each named
test's Artifacts/wgpu-smoke-* directories. This measures desktop map
startup. The file is still the experimental interpreter and depends on
the host libraries and user-provided data. No player was published.

## Fourth cloak book

Tests/Hp1Return.py and Tests/Hp1Resume.py verify the first save book
of Lev4_Sneak2 from the tower receipt. Load the same slot through the
menu, let the guards leave, check both doors and the second tilting
case, wait for the cat and cross the upper shelves. The book should
save two additional beans. The checkpoint name is return_book.

Short route searches under the managed campaign artifacts, beet1102
through beet1153, included capture by the guard, failed jumps and
manual slots without a restart save. Those runs are diagnostic.
Classnext220 through classnext222 reached the upper path but the cat
caught Harry. Even with an extra 330 steps before crossing, the cat
was still looking around on the walkway. Waiting through its jump
in classnext223 cleared the path without changing the patrol.

```sh
b=out/hp1-thorn
cpfile="$PWD/out/hp1-thorn/Testing/HP2/hp1_campaign_resume/Artifacts/checkpoint-dp074v5g/checkpoint.json"
cmake -S . -B "$b" -DHP1_TEST_CAMPAIGN_CHECKPOINT="$cpfile"
env -u WAYLAND_DISPLAY ctest --test-dir "$b" --no-tests=error -V -R '^hp1_campaign_resume$'
```

**hp1_campaign_resume passed in 221.96 s** on Linux x86_64, 51ce8423,
experimental data-hp1, 640×480 at 60 Hz with offline audio.
The 16,611 steps required 16,613 offscreen draws. The four spells
hit the bridge lock, first room lock, shelf and stair door. Mover134
reached pitch 8,832. The book saved 70 beans, three stars, 217 points
and all four ingredients. All 30 actor, camera, audio and animation
samples matched classnext223. The new Save0.usa (6,923,868 bytes,
837436104185) and GameSaveInfo0 (29 bytes, b3cd41978cf3) matched
byte for byte. See Testing/HP2/plan-baseline/Artifacts/return-control.log
and hp1_campaign_resume/Artifacts/{startup-ecxzdrvl,checkpoint-fc91o9ao}
in that tree. This is segment evidence from the preceding save.

## Local player frame pacing

Test the actual client size, movement, elapsed level time and
presentation on the 6cec326e Linux player. The first live run on the
1920×1080 desktop failed at 30 FPS after 27.87 s. The window manager
gave the game a 1904×1036 client. The dimension assertion caught it.
See paced-control.log and the first player.log in
hp1_realtime_gameplay/Artifacts/Lev3_DungeonB-1920x1080-30-i3kew_qu.
Use the existing focused virtual display for exact client sizes.
The machine's own display remains at 59.88 Hz.

```sh
b=out/hp1-lantern
export DISPLAY="$(systemctl --user show-environment|sed -n 's/^DISPLAY=//p')" XAUTHORITY="$(systemctl --user show-environment|sed -n 's/^XAUTHORITY=//p')"
test -n "$DISPLAY" && test -r "$XAUTHORITY" && xdpyinfo |grep 'dimensions:' || exit 1
env -u WAYLAND_DISPLAY ctest --test-dir "$b" --no-tests=error -V -R '^hp1_realtime_gameplay$'
# After the client size failure, use the documented Gamescope path.
export HP1_TEST_GAMESCOPE=1
for t in hp1_realtime_gameplay hp1_high_refresh hp1_widescreen_projection hp1_ui_alignment hp1_mouse_accuracy hp1_frame_independence hp1_gameplay_timing hp1_jump_timing
do
    env -u WAYLAND_DISPLAY ctest --test-dir "$b" --no-tests=error -V -R "^$t$" || exit 1
done
```

The live movement check passed in 81.78 s. These results come from
hp1_realtime_gameplay/Artifacts/realtime.json under Testing/HP2.
This run used Lev3_DungeonB on RADV NAVI10, the virtual 240 Hz
Xwayland display, no audio and a concurrent campaign replay.
Cadence uses callback starts after 60 warmup frames. The 1% low is
the reciprocal of the slowest 1% of intervals averaged in seconds.
The GPU column measures the available timestamp span. The 30 FPS
case had no valid span. Drift is the maximum absolute level-clock
difference in milliseconds. Each case uses the same movement input
with a different duration. The equal-time tests are separate.

| Height | Cap | Mode | Intervals | FPS | 1% low | Median ms | p99 ms | SD ms | Median tick ms | Median GPU ms | Drift ms |
|---:|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1080 | 30 | Immediate | 179 | 30.000 | 29.591 | 33.329 | 33.738 | 0.108 | 14.661 | n/a | 0.471 |
| 1080 | 60 | Immediate | 179 | 60.005 | 59.024 | 16.664 | 16.912 | 0.082 | 8.028 | 0.677 | 0.356 |
| 1080 | 90 | Immediate | 209 | 90.001 | 87.936 | 11.113 | 11.315 | 0.069 | 7.037 | 0.678 | 11.128 |
| 1080 | 120 | Immediate | 299 | 120.001 | 114.454 | 8.338 | 8.580 | 0.096 | 5.322 | 0.673 | 9.016 |
| 1080 | 144 | Immediate | 371 | 143.997 | 134.726 | 6.945 | 7.286 | 0.086 | 3.851 | 0.697 | 11.118 |
| 1080 | 165 | Immediate | 434 | 164.999 | 127.569 | 6.062 | 7.647 | 0.504 | 4.041 | 0.668 | 14.135 |
| 1080 | 240 | Immediate | 659 | 172.670 | 97.169 | 4.976 | 10.034 | 1.641 | 4.851 | 0.670 | 14.156 |
| 1080 | Free | Immediate | 659 | 170.525 | 97.687 | 4.947 | 9.949 | 1.668 | 4.851 | 0.669 | 12.729 |
| 1080 | Free | Fifo | 659 | 174.308 | 97.167 | 4.875 | 10.135 | 1.648 | 4.790 | 0.665 | 16.180 |
| 1440 | Free | Immediate | 659 | 181.574 | 97.096 | 4.737 | 9.541 | 1.608 | 4.643 | 0.890 | 15.634 |
| 2160 | Free | Immediate | 659 | 143.636 | 75.908 | 6.055 | 12.890 | 1.922 | 5.963 | 1.302 | 11.388 |

At 1080p the 165 cap averaged 165 FPS, with a 127.6 FPS 1% low.
At the 240 cap the average was 172.7 FPS and the 1% low was 97.2.
The GPU span stayed under a millisecond at 1080p, while the median
tick was 4.85 ms at the 240 cap. Host load varied during the run.
These measurements do not establish physical high-refresh output,
a consistent 240 FPS or performance across the campaign.

The other seven checks passed on the same executable. In order,
hp1_high_refresh took 53.12 s, hp1_widescreen_projection 37.27 s,
hp1_ui_alignment 172.19 s, hp1_mouse_accuracy 211.10 s,
hp1_frame_independence 32.09 s, hp1_gameplay_timing 81.54 s and
hp1_jump_timing 49.05 s. Only the live movement test uses the Gamescope
wrapper. hp1_high_refresh requests a fixed simulation delta on the
1280×720 desktop window. See virtual-pacing-control.log under
Testing/HP2/plan-baseline/Artifacts and the named artifact directories.

I inspected frame 89 from each of the following local
hp1_widescreen_projection/Artifacts captures.

```text
Lev3_DungeonB-960x720-0-k1s3ra9g/capture/frame_000089.png
Lev3_DungeonB-1280x720-0-_o_kx31v/capture/frame_000089.png
Lev3_DungeonB-1680x720-0-b7vk3c36/capture/frame_000089.png
```

At 4:3, 16:9 and 21:9 the central arch, player and floor line keep
their vertical positions. The wider windows expose more side wall.
The upper-left HUD mark keeps its shape and margin. The test also
checks the shared center image at 16:10 and 32:9. All captures and
timing JSON stay local.

## Interrupted stealth replay

This run checks whether a New Game with the moving shelf fix can reach
the first stealth book. The earlier pause and host interruptions are
recorded [above](#stones-from-new-game). The candidate was the Linux
x86_64 Release reference player 51ce8423 on US data-hp1. No test
assertion or timeout was changed.

```sh
b=out/hp1-raven
export CARGO_PROFILE_TEST_DEBUG=0 CARGO_BUILD_JOBS=3
cmake -S . -B "$b" -DCMAKE_BUILD_TYPE=Release -DHP1_TEST_HIGH_REFRESH=ON -DHP1_REFERENCE_PLAYER="$PWD/out/hp1-thorn/hp1-reference/release/hp2_game_rust"
env -u WAYLAND_DISPLAY ctest --test-dir "$b" --no-tests=error -V -R '^hp1_sneak$'
```

The command session reported exit 143 during launch 31 of 64. The
test log stops at startup-bvuonlk7. The reason for termination is
unknown. There is no completed CTest result. See $b/Testing/HP2
under plan-baseline/Artifacts/sneak-control.log and hp1_sneak/Artifacts.

The 30 completed processes account for 351,929 simulation steps.
Compared with the completed hp1_stones run in out/hp1-forest, the
same steps had identical actors, animation, audio and camera values
at 894 samples. All 30 slot pairs matched byte for byte. The local
comparison and output are raven-compare.py and raven-compare.txt in
out/hp1-managed/Testing/HP2/hp1_campaign/Artifacts. This comparison
does not count as a pass for hp1_sneak.

## Bookcase timing

A spell must clear the mover, the shelf must complete its swing and the
player must reach the lower gate on the same simulation steps at three
different render rates. Tests/Hp1Shelf.py shares one input sequence
between the original climb and the new hp1_bookshelf_timing case in
Build/CMake/HP2Targets.cmake. The original check still requires its
28 specific samples including the odd simulation steps. The additional
comparison uses every even step in that set and both neighboring even
steps for each odd one. All three runs use the same 60 Hz input clock.
Docs/OPERATIONS.md describes setup. Docs/BEHAVIOR_MATRIX.md and
Build/feature-gates.json record the result at the experimental level.

```sh
b=out/hp1-lantern
export CARGO_PROFILE_TEST_DEBUG=0 CARGO_BUILD_JOBS=3
cmake -S . -B "$b" -DHP1_TEST_STACKS_CHECKPOINT="$PWD/out/hp1-flame/Testing/HP2/hp1_campaign_resume/Artifacts/checkpoint-k3to5gn6/checkpoint.json" -DHP1_TEST_STACKS_PLAYER="$PWD/out/hp1-cedar/hp1-reference/release/hp2_game_rust"
for t in hp1_bookshelf_timing hp1_bookshelf; do
    env -u WAYLAND_DISPLAY ctest --test-dir "$b" --no-tests=error -V -R "^$t$" || exit 1
done
```

Linux x86_64, US data-hp1, [stripped reference player](#local-linux-player)
6cec326e with HP1_TEST_HIGH_REFRESH enabled. The second-book checkpoint
was created by a01777fc. Both identities and the manifest were checked.
**hp1_bookshelf_timing passed in 402.63 s**. Actors, animation, camera
and offline audio matched at all 43 common times over 137.4 simulated
seconds. The lock, shelf, pickup, climb and gate checks ran on the same
title-slot route. **hp1_bookshelf passed in 79.97 s** on the same binary.

| Test | Requested Hz | Host frames | Offscreen draws including loading | Artifact |
| --- | ---: | ---: | ---: | --- |
| hp1_bookshelf_timing | 60 | 8,244 | 8,245 | startup-k_c03od6 |
| hp1_bookshelf_timing | 30 | 4,122 | 8,245 | startup-ljkl83s0 |
| hp1_bookshelf_timing | 240 | 32,976 | 32,977 | startup-e9wl2chb |
| hp1_bookshelf | 60 | 8,244 | 8,245 | startup-ljefx4p2 |

See $b/Testing/HP2/plan-baseline/Artifacts/shelf-clock-control.log and
the respective test's Artifacts directory. At 30 Hz each host frame
includes two simulation updates and both draws. These are fixed-clock
640×480 offscreen tests. For live measurements see [frame pacing](#local-player-frame-pacing).

## Fifth cloak book

From a return_book checkpoint, the player must clear the balcony,
open both doors, enter and leave the mirror scene, pass the closing
shelves and save all four ingredients in the same slot. Tests/Hp1Mirror.py
checks the route and Tests/Hp1Resume.py issues the mirror checkpoint.
Build/feature-gates.json, Docs/OPERATIONS.md and Docs/BEHAVIOR_MATRIX.md
record segment evidence for the experimental profile.

The classnext229 title run in the managed hp1_campaign artifacts stopped
at the downstairs railing. At local step 29,023 Harry was at
(2399, −3857, 940) and the spell selected a generic target. Shortening
the right turn from 34 steps to 33 cleared the railing. In classnext230
the spell hit spellTrigger1, both shelves opened, and the fifth book
was gone by local step 30,010. No collision rules changed.

```sh
b=out/hp1-thorn
cpfile="$PWD/out/hp1-thorn/Testing/HP2/hp1_campaign_resume/Artifacts/checkpoint-fc91o9ao/checkpoint.json"
cmake -S . -B "$b" -DHP1_TEST_CAMPAIGN_CHECKPOINT="$cpfile"
env -u WAYLAND_DISPLAY ctest --test-dir "$b" --no-tests=error -V -R '^hp1_campaign_resume$'
```

**hp1_campaign_resume passed in 348.21 s** on Linux x86_64, 51ce8423,
US data-hp1 at 640×480 and 60 Hz with offline audio. The controller
log records a completed CTest run despite the outer shell later
exiting with status 143. The 32,627 steps took 32,629 offscreen draws.
All four spell targets, 74 beans, three stars, 217 points and the
four ingredients were verified. All 96 actor, camera, animation and
audio samples matched classnext230. So did Save0.usa (6,913,070 bytes,
dfeb681c14b9) and GameSaveInfo0 (29 bytes, 28aa9393515a).
See Testing/HP2/plan-baseline/Artifacts/mirror-control.log and
hp1_campaign_resume/Artifacts/{startup-xvbnct_s,checkpoint-nvnt3law}
under that build. The run starts at the fourth book.

## Table collision and cloak exit

From the fifth cloak book, `Tests/Hp1Weights.py` moves all four
counterweights and triggers the distraction vase across the room. On
the prior player `51ce8423`, `hp1_weights` passed in 359.90 s
(`out/hp1-thorn/Testing/HP2/plan-baseline/Artifacts/weights-control.log`),
but `hp1_table_collision` failed in 377.96 s (`startup-jau2h_gg`,
`out/hp1-raven/Testing/HP2/plan-baseline/Artifacts/table-before-control.log`)
because the spell hit `save0.Target6` instead of `save0.spellTrigger14`.
HP1 can place a skeletal prop's pivot completely above its mesh, causing
symmetric collision bounds to enclose empty space above the table.

In `crates/hp2-engine/src/collision_owner.rs`, `hp1_shape_bounds` now
traces the scaled local box for HP1 `CT_SHAPE` skeletal meshes whose
`max.z < 0.0`, and `can_snapshot_line_cells` enables sparse line-cell
snapshotting for the HP1 reference path (callbacks remain after the
trace). `Tests/Hp1Potions.py` maps `HarryL0` to `hub5.harryl502`,
`Tests/Hp1Vault.py` verifies the cloak exit, card trade, lift and
travel save into `Lev5_fluffy`, and `Tests/Hp1Resume.py` registers the
`mirror` -> `fluffy` segment. `Build/CMake/HP2Targets.cmake` registers
`hp1_weights`, `hp1_table_collision` and `hp1_cloak_exit`.

Intermediate compatibility checks caught a chest-drop regression
(`out/hp1-raven/Testing/HP2/plan-baseline/Artifacts/table-compat-control.log`,
`hp1_chest_collision` failed in 67.35 s) and two `hp1_table_collision`
failures (`table-after-control.log` on `02324043`, 321.41 s;
`top-plate-control.log` on `22742689`, 365.22 s). On the final player
`out/hp1-oak/hp1-reference/release/hp2_game_rust`
(SHA-256 `46d8fa712972e22ec90b1c1a9b6087c538e584757ad99bf5eac9cb2e1990c9d5`,
129,567,056 bytes; Linux x86-64, experimental `data-hp1`, 640×480 at
60 Hz with offline audio), the following passed:

| Test | Tree | Time | Notes |
| --- | --- | ---: | --- |
| `hp1_chest_collision` | `out/hp1-raven` | 73.91 s | `oak-compat-control.log` |
| `hp1_bookshelf` | `out/hp1-raven` | 92.33 s | `oak-compat-control.log` |
| `hp1_mover_resume` | `out/hp1-raven` | 67.65 s | `oak-compat-control.log` |
| `hp1_spell` | `out/hp1-raven` | 20.37 s | `oak-compat-control.log` |
| `hp1_save_roundtrip` | `out/hp1-raven` | 24.23 s | `oak-compat-control.log` |
| `hp1_weights` | `out/hp1-raven` | 710.39 s | Includes ~5 min external pause; `plategate-control.log` |
| `hp1_table_collision` | `out/hp1-oak` | 714.38 s | Includes ~5 min external pause; `vasegate-control.log` |
| `hp1_cloak_exit` | `out/hp1-arch` | 868.17 s | Includes ~5 min external pause; `cloak-exit-control.log` |
| `engine_actcol_contracts` | `out/linux-x64` | 0.88 s | data-none |
| `engine_physic_dispatch_contracts` | `out/linux-x64` | 0.42 s | data-none |

`engine_world_collision_contracts` (`out/linux-x64`, 0.82 s) failed
with the same 104 `skeletal_scene` ULP mismatches (108 extracted lines
byte-identical to the untouched `1f8aa95` baseline).

`hp1_cloak_exit` produced validated `fluffy` checkpoint
`out/hp1-arch/Testing/HP2/hp1_cloak_exit/Artifacts/checkpoint-gjgqk_in/checkpoint.json`
(`Save0.usa` 2,333,427 bytes, SHA-256 `757fbf09961800ceefb94dae219976fbeee0a1fa90a5d8cd3d9f5c2575e8fa4f`;
`GameSaveInfo0` 29 bytes, SHA-256 `7094f817f9a662ae40d1d88556f05feab2d4f9100382c789e63acb1194524692`),
matching title-menu probe `classnext234` byte for byte. On the stripped
copy `out/hp1-elm/bin/hp2_game_rust` (24,564,392 bytes, SHA-256
`90123daa2fc9981295e1bfa33b4123448732d3a9f2121c68b9c32b5403df3c1f`),
`hp1_smoke` passed in 41.89 s (`desktop-coverage-control.log`). The
paused `hp1_extended_smoke` run hit a pause-induced `process.timeout`
on `Lev3_Lumos` (all 5 maps presented 120/120 frames, zero occluded;
preserved in `out/hp1-elm/Testing/HP2/plan-baseline/Artifacts/desktop-coverage-control.log`).
An unpaused rerun of `hp1_extended_smoke` passed in 99.83 s
(`out/hp1-elm/Testing/HP2/plan-baseline/Artifacts/desktop-coverage-unpaused-control.log`),
and the unpaused 41-map `hp1_desktop_sweep` passed in 579.03 s on the
same stripped player (`41/41` maps with 120 frames presented, zero
occluded, zero outdated and zero other failures).

## Fluffy and Devil's Snare entrance

`Tests/Hp1Fluffy.py` and `Tests/Hp1Resume.py` register two campaign
segments on player `46d8fa71` (`out/hp1-arch`, Linux x86-64,
experimental `data-hp1`, 640×480 at 60 Hz with offline audio):

- `fluffy` -> `fluffy_book` from `checkpoint-gjgqk_in` passed
  `hp1_campaign_resume` in **70.95 s** (`startup-1isolqzy`,
  `out/hp1-arch/Testing/HP2/plan-baseline/Artifacts/fluffy-book-control.log`),
  producing `checkpoint-o1v4hd9k/checkpoint.json` (`Save0.usa`
  2,336,701 bytes, SHA-256 `8e87daf27b1d78641c6a5130460864ee690a91c2725f9dd74877be4e11fbbfa5`;
  `GameSaveInfo0` 29 bytes, `(49, 3, 217, -1)` + `LEV5_FLUFFY`,
  SHA-256 `7094f817f9a662ae40d1d88556f05feab2d4f9100382c789e63acb1194524692`).
  All 18 samples and both saves matched probe `classnext236` byte for byte.

The title-menu Fluffy fight probe `classnext237` (replaying the
`R -> L -> M` order from manual-load probe `beet1451`) stayed in
`save0.usa` and drew 12,828 frames instead of 12,830. Comparing
`classnext237` and `classnext238` against `o1v4hd9k`'s `Save0.usa`
showed no engine or save defect: the actual head timers are
`FluffyHeadR0` (`ListenTime=11.0`, `SleepTime=20.0`), `FluffyHeadM0`
(`ListenTime=7.0`, `SleepTime=9.0`) and `FluffyHeadL0`
(`ListenTime=4.0`, `SleepTime=4.0`). Because `classnext237` entered
with different idle animation phases than `beet1451`, `FluffyHeadL0`
fell asleep earlier and woke while `FluffyHeadM0` was still listening.
Switching to the intended `R -> M -> L` order in `classnext239` put
all three heads into `all_asleep` by step 7,840 and traveled cleanly
to `LEV5_SNARE.UNR`.

- `fluffy_book` -> `snare` from `checkpoint-o1v4hd9k` passed
  `hp1_campaign_resume` in **98.81 s** (`startup-rz6d5bwg`,
  `out/hp1-arch/Testing/HP2/plan-baseline/Artifacts/fluffy-snare-control.log`),
  producing `checkpoint-bzi_tkk3/checkpoint.json` (`Save0.usa`
  487,880 bytes, SHA-256 `d8379b9e47b01c1b45354196b71c8ca3178c41e82f5922b555bbeea2819162c8`;
  `GameSaveInfo0` 28 bytes, `(49, 3, 217, -1)` + `LEV5_SNARE`,
  SHA-256 `4891a8658c3871de60b32e58bc0930e495a3217ed978e479e70a8bd57238f6bd`).
  All 22 samples and both saves matched probe `classnext239` byte for
  byte. All four ingredients and 217 points carried into `Lev5_Snare`
  with zero stale `save0.` actors and `PlayerWalking` at
  `(192, 561, -448)` (yaw 48,372).

## Devil's Snare

`Tests/Hp1Snare.py` and `Tests/Hp1Resume.py` add the `snare` ->
`flykeys` segment from `checkpoint-bzi_tkk3` on player `46d8fa71`
(`out/hp1-arch`, Linux x86-64, experimental `data-hp1`, 640×480 at
60 Hz with offline audio). No engine change was required.

Each `SausageRollKidOnAStick` requires five Incendio hits on its
`DevilKidHead` (`idle1` -> `Idle2` -> `idle3` -> `idle4` -> `idle5`
-> `idle6`). With `axis MouseY 12` and a `c60 i48` cast cadence,
firing from `x=-50` (`l72`) freed `SausageRollKidOnAStick0` and
firing from `x=215` (`r79`) freed `SausageRollKidOnAStick1`,
triggering `EndCutScene2` into `LEV5_FLYKEYS`.

- `snare` -> `flykeys` passed `hp1_campaign_resume` in **80.78 s**
  (`startup-btxvsoyi`,
  `out/hp1-arch/Testing/HP2/plan-baseline/Artifacts/snare-flykeys-control.log`),
  producing `checkpoint-ct6edvoi/checkpoint.json` (`Save0.usa`
  1,131,885 bytes, SHA-256 `7c15b9ad42a435f39d1cf36346148db83f169a6ab09c2624f6b00da30a9852c6`;
  `GameSaveInfo0` 30 bytes, `(49, 3, 217, -1)` + `LEV5_FLYKEYS`,
  SHA-256 `2d4a1b973d38a045b57b1707869a7acd448db0cbf24f7a5bb68ce662ee8ce7f5`).
  All 19 samples and both saves matched probe `classnext249` byte for
  byte. `BroomHarry0` arrived in `Lev5_FlyKeys` with zero stale
  `save0.` actors, 49 beans, 3 stars, 217 points and all four
  ingredients.

## Flying Keys

`Tests/Hp1FlyKeys.py` and `Tests/Hp1Resume.py` add the `flykeys` ->
`chess` segment from `checkpoint-ct6edvoi` on player `46d8fa71`
(`out/hp1-arch`, Linux x86-64, experimental `data-hp1`, 640×480 at
60 Hz with offline audio). No engine change was required.

Following `FlyingKey0` along the outer ring (`A` boost, steering
`Right` to yaw 19,588, diving at steps 2065–2144 and pulling up at
2145) filled the pursuit meter and entered `GameCatch` / `Pursue` by
step 2275. Tapping `Ctrl` (`Jump`) at step 2298 while the reaching hand
overlapped the key on the catch bar transitioned `FlyingKeyReferee0` to
`GameWon` (`Catching`) by step 2305 and traveled to `LEV5_CHESS`.

- `flykeys` -> `chess` passed `hp1_campaign_resume` in **59.75 s**
  (`startup-x40j0b8z`,
  `out/hp1-arch/Testing/HP2/plan-baseline/Artifacts/flykeys-chess-control.log`),
  producing `checkpoint-fe1vfdmx/checkpoint.json` (`Save0.usa`
  731,796 bytes, SHA-256 `d83033a31a9111fe5ebca70fe01afd83448fc8138e477a0ec4b2c5c9a17e0e38`;
  `GameSaveInfo0` 28 bytes, `(49, 3, 217, -1)` + `LEV5_CHESS`,
  SHA-256 `ce6f47e5d2b04f29b143f46c3c345d1ac21bc5b0279530b8b1796df992364727`).
  All 12 samples and both saves matched probe `classnext262` byte for
  byte. `Lev5_Chess.Harry0` arrived with zero stale `save0.` actors,
  49 beans, 3 stars, 217 points and all four ingredients, reaching
  `PlayerWalking` at `(-330, 5375, -596)` by step 4600.

## Chess save book

After transfer to Arch Linux x86-64, the private handoff verifier checked
12 original receipts, three players and the US data. The new build tree
uses the same five pinned dependency checkouts, Rust 1.101.0 and isolated
X11 displays on a Quadro T1000. The tests below used the original
Release interpreter 46d8fa71, 640 × 480, 60 Hz, offline audio. The
workstation wrapper supplies the headless X server and local libraries.

```sh
b=out/hp1-workstation
p="$PWD/out/hp1-oak/hp1-reference/release/hp2_game_rust"
c="$PWD/out/hp1-arch/Testing/HP2/hp1_campaign_resume/Artifacts"
cmake -S . -B "$b" -DCMAKE_BUILD_TYPE=Release -DHP1_REFERENCE_PLAYER="$p" \
  -DHP1_TEST_DATA_ROOT="$PWD/HarryPotter1/Unreal" \
  -DHP1_TEST_CAMPAIGN_CHECKPOINT="$c/checkpoint-fe1vfdmx/checkpoint.json"
ctest --test-dir "$b" --no-tests=error -V -R '^hp1_package_manifest$'
ctest --test-dir "$b" --no-tests=error -V -R '^hp1_loader_manifest$'
~/.local/bin/game-headless -- ctest --test-dir "$b" --no-tests=error -V -R '^hp1_campaign_resume$'
```

The manifests passed in 0.86 s and 5.35 s. Tests/Hp1Chess.py and
Tests/Hp1Resume.py cover the staircase, the book disappearing, a new
world and a fresh write of unchanged slot metadata. The book adds two
progress draws including the menu load. The exploratory three-draw
expectation was one high. The named segment passed in 43.94 s
(`startup-a3d9bvmj`, `checkpoint-h_q8s9ag`). All 233 serialized exports
matched the earlier staircase probe except LevelInfo0. Its only changed
property was ComputerName. The new world matched the local probe
(`2507c1ba781b`, 736,138 bytes). See `Testing/HP2/plan-baseline/Artifacts`
in this tree for manifest.log, loader.log and chess-book-oak.log.

## Wizard's Chess and the final chamber

Linux x86-64, experimental data-hp1. In classnext268 the menu replay
entered ChessMode but never progressed past GameActive. Harry kept
crossing the middle of the starting square. At step 5799 he was still
moving. HP1's player and piece scripts both test for a full stop as
soon as the MoveTo poll returns. The shared HP2 arrival path cleared
acceleration and retained velocity. The HP1 poll now also stops velocity
on a successful walking MoveTo. Position remains collision-resolved.
HP2, strafe, timeout and non-walking paths retain the previous behavior.
The change lives in pawn_native_move_owner.rs, pawn_native_move.rs and
pawn_sense.rs under crates/hp2-engine/src, with coverage in latent_poll_tests.rs.

Tests/Hp1Chess.py checks the menu reload, board activation, four pairs
of attackers and defenders, three highlighted squares, stopped player,
piece removal, exit sequence and transition to Lev5_Final. Tests/Hp1Resume.py
accepts the same-player chess_book receipt. Build/CMake/HP2Targets.cmake
also registers hp1_chess for a comparison across two builds. It checks
the earlier player's hash before using the slot and records the new
player's identity in the result. The exploratory classnext271 count
assumed three progress draws. The full travel sequence produced six,
including the slot load and final level transition.

```sh
b=out/hp1-workstation
a="$PWD/$b/Testing/HP2"
p="$PWD/out/hp1-oak/hp1-reference/release/hp2_game_rust"
CARGO_INCREMENTAL=1 cargo build --locked --offline --release --target-dir="$b/hp1-reference" \
  --package=hp2-game --bin=hp2_game_rust --no-default-features --features=hp1-reference -j 8
cp -n "$b/hp1-reference/release/hp2_game_rust" "$b/player-4cdb672b"
cmake -S . -B "$b" -DHP1_REFERENCE_PLAYER="$PWD/$b/player-4cdb672b" \
  -DHP1_TEST_CHESS_PLAYER="$p" \
  -DHP1_TEST_CHESS_CHECKPOINT="$a/hp1_campaign_resume/Artifacts/checkpoint-h_q8s9ag/checkpoint.json"
~/.local/bin/game-headless -- ctest --test-dir "$b" --no-tests=error -V -R '^hp1_chess$'
cmake -S . -B "$b" -DHP1_TEST_CAMPAIGN_CHECKPOINT="$a/hp1_chess/Artifacts/checkpoint-e2isrjwv/checkpoint.json"
~/.local/bin/game-headless -- ctest --test-dir "$b" --no-tests=error -V -R '^hp1_campaign_resume$'
```

- hp1_chess passed in **71.00 s** on 4cdb672b with offline audio at
  640 × 480, 60 Hz. East, north, northeast cleared the board after the
  opening exchange. All eight pieces were gone at step 5720. Harry1
  regained control in Lev5_Final at (−1908, 3634, −148). The 2,273,472-byte
  world (`aab52ce966ce`) and 28-byte metadata (`06844e801211`) matched
  classnext271. See startup-0m3xe3m8 and checkpoint-e2isrjwv.
- Tests/Hp1Final.py verified a fresh menu load, both stair bends, and
  the first book disappearing between 1280 and 1290 with the puzzle
  still idle. hp1_campaign_resume passed in **35.24 s**. The 2,278,735-byte
  world (`a35e6f84f5c2`) and metadata matched classnext273. The book
  preserved 49 beans, three stars, 217 points and all four ingredients.
  See startup-wc8fal7t and checkpoint-0typ43zj.
- Logs under `$a/plan-baseline/Artifacts` include chess-final.log and
  potion-book.log. The data-none pawn_native_move_fixtures test passed
  its bit-exact HP2 movement comparison in 292.69 s including compilation.
- native_script_state_latent_contracts timed out compiling the cold test
  profile at 600 s. After a separate offline compile, the new timeout
  fixture expected exactly 500 after normalizing a 97-unit vector. The
  result was 499.99997. Using a 64-unit vector makes the comparison exact.
  The fixture also starts with negative acceleration to require a fresh
  steering calculation on timeout. All five tests passed in 11.38 s.
  pawn_move_vm_native_owner_contracts passed in 3.16 s and
  engine_physic_dispatch_contracts passed in 64.18 s. The logs are
  latent.log, latent-build.log, latent-built.log, latent-exact.log,
  pawn_move_vm_native_owner_contracts.log and engine_physic_dispatch_contracts.log.
  Each used a single named CTest as below.

```sh
for t in pawn_native_move_fixtures native_script_state_latent_contracts \
         pawn_move_vm_native_owner_contracts engine_physic_dispatch_contracts; do
  CARGO_PROFILE_TEST_DEBUG=0 CARGO_BUILD_JOBS=3 \
    ctest --test-dir "$b" --no-tests=error -V -R "^${t}$" || exit 1
done
```

## Final potion puzzle

Linux x86-64, experimental data-hp1, player 4cdb672b. From the occupied
first slot in Lev5_Final, classnext275 hit a decoy and the original game
reloaded the book. In classnext279 the targeting log named the correct
bottle, but the projectile hit a nearer decoy. Moving along the table
opened a clear line to the back row. The selected slot remained unchanged
on the failed attempts.

Tests/Hp1Final.py now checks five shuffles, five separate target locks
and casts, the real bottle's DrinkingPotion state and all five decoys.
Harry then walked around the table, passed the fire, watched the next
sequence and reached the second book. The book disappeared between
steps 11390 and 11410. The slot still held 49 beans, three stars,
217 points and all four ingredients. Tests/Hp1Resume.py names that
stage quirrell_book.

```sh
b=out/hp1-workstation
a="$PWD/$b/Testing/HP2"
cmake -S . -B "$b" -DHP1_REFERENCE_PLAYER="$PWD/$b/player-4cdb672b" \
  -DHP1_TEST_CAMPAIGN_CHECKPOINT="$a/hp1_campaign_resume/Artifacts/checkpoint-0typ43zj/checkpoint.json"
~/.local/bin/game-headless -- ctest --test-dir "$b" --no-tests=error -V -R '^hp1_campaign_resume$'
```

**Passed in 103.42 s.** Offline audio, 640 × 480, 60 Hz. The replay
produced 13,786 offscreen draws. See startup-sz0yc7j0,
checkpoint-vp7qozqo and plan-baseline/Artifacts/potion-puzzle.log.
Both files matched classnext288 byte-for-byte. Save0.usa was 2,273,054
bytes (SHA-256 prefix `daa3311fc658`) and GameSaveInfo0 retained its
28 bytes (`06844e801211`).

## Linux workstation graphics checks

On player 4cdb672b the NVIDIA Quadro T1000 presented 120 frames each on
startup, Entry and Lev_Tut1 under Xvfb. hp1_smoke passed in 45.69 s.
On the Intel UHD Graphics (CML GT2), the same Xvfb display lacked DRI3.
The first Intel smoke failed at Vulkan presentation setup in 2.95 s.
An isolated Gamescope 3.17.4 headless compositor with Xwayland supplied
the missing presentation support. No engine or test code changed.

| Intel test under Gamescope | Result |
| --- | --- |
| hp1_smoke | 3 maps, 120 frames each, 12.54 s |
| hp1_desktop_sweep | 41 maps, 120 frames each, 209.73 s |
| hp1_high_refresh | Seven fixed callback rates from 30 through 240 Hz, uncapped and VSync, 51.97 s |

All sweep tallies had zero occluded, outdated and failed frames.
hp1_high_refresh checked requested caps and negotiated Immediate or Fifo
presentation. It used a fixed timestep and a virtual 240 Hz display.
Physical scanout and sustained frame rates still require separate tests.

```sh
~/.local/bin/game-headless -- ctest --test-dir out/hp1-workstation --no-tests=error -V -R '^hp1_smoke$'
b=out/hp1-display
for t in hp1_smoke hp1_desktop_sweep hp1_high_refresh; do
  size=1920x1080
  if test "$t" = hp1_high_refresh; then size=1280x720; fi
  HP1_SCREEN="$size" HP1_DRIVER=intel HP1_DISPLAY_MODE=gamescope HP1_SCOPE_DIR="$b" \
    ~/.local/bin/game-headless -- ctest --test-dir "$b" --no-tests=error -V -R "^${t}$" || exit 1
done
```

The display variables select this host's local wrapper. Both CMake trees
used the same HP1_REFERENCE_PLAYER and HP1_TEST_DATA_ROOT with
HP1_TEST_HIGH_REFRESH enabled. Logs under Testing/HP2/plan-baseline/Artifacts
are host-smoke.log in the workstation tree, hp1_smoke-intel-4cdb672b.log
and the three `*-intel-gs-4cdb672b.log` results in the display tree.

## Walking arrivals and tutorial replay

The first full campaign attempts exposed three timing differences on
this Linux x86-64 workstation. An early hp1_sneak run ended with status
143 and no verdict. The next run failed the ledge grab at step 16412,
also reproducible on the control before the movement changes. Starting
the approach 11 steps earlier preserved the exact jump times and the
end of the run. On player 4cdb672b hp1_campaign_chain reached the
classroom and failed the cutscene check at 42123. Starting the second
gesture 24 steps sooner placed the same checks inside the reaction.
The gesture samples, elapsed time, awards and movement assertions stayed
fixed. The replay then reached the first Flipendo challenge.

The barrel stopped at −8320.914 at step 4490, outside the original
one-unit tolerance around −8322. The control stopped at −8321.758.
Zeroing every walking pawn's velocity on arrival interfered with
momentum between waypoints. A player-only stop restored the tutorial
but left the first chess pawn alternating across its square in
hp1_chess (7f83a223, 66.98 s).

Player 2ccc8c57 retains the stop for the player. An AI pawn can coast
through a waypoint. Repeating MoveTo for the same point within the
existing four-unit stationary arrival radius settles it for the next
latent poll. This uses neither actor names nor level-specific logic.
HP2 retains the original steering. A focused two-push replay reproduced
the control barrel's Y coordinate at all five samples,
including −8321.758 at 4490.

The first chess run with these semantics exited the level but failed
the battle check at 2440 (71.84 s). The updated gate checks the
stationary pawn at 2440 and both combatants at 2460. Starting the last
move five steps earlier restored all four exit samples exactly. The
same movement, eight pieces, three choices, four exchanges, slot and
travel assertions remain in force.

- hp1_chess passed in 78.13 s from checkpoint-h_q8s9ag on 46d8fa71.
  See startup-zc4jr5f4 and checkpoint-kiq8ttoj in out/hp1-final.
- hp1_campaign_resume from that receipt passed in 36.50 s to the
  first potion book, checkpoint-7ujd_iuc.
- A new Rust fixture initially read the frame by reference inside the
  closure that also mutates it through the pawn. Using one raw frame
  pointer throughout the callback fixed that test aliasing error.
  native_script_state_latent_contracts passed all six tests in 9.34 s.
  pawn_native_move_fixtures passed in 11.51 s,
  pawn_move_vm_native_owner_contracts in 2.25 s and
  engine_physic_dispatch_contracts in 14.63 s. Logs are under
  out/hp1-workstation/Testing/HP2/plan-baseline/Artifacts with suffix
  -2ccc8c57-state.log.

The potion order also changed. Replaying the earlier actions in
out/hp1-final hit a decoy and failed hp1_campaign_resume in 107.40 s
(startup-3zn2lh87). In classnext319 a cast from X = −1050 missed the
third bottle. Moving to −1036 cleared the decoy. The revised replay
preserves the five shuffle checks, five aim and bottle positions,
potion consumption, passage through the fire and full save validation.
It passed in 105.45 s in startup-m8ft9i6h, from checkpoint-7ujd_iuc
to checkpoint-49pf7303. The resulting book is the start of the first
Quirrell encounter. The earlier 4cdb672b inputs and results in this
document remain historical.

## Quirrell and the third book

With the earlier player 4cdb672b, hp1_campaign_resume reloaded
checkpoint-vp7qozqo through the slot page. Harry crossed the broken
walkway with four jumps. He moved two blocks into place under fire,
mounted both blocks and the ledge, picked up three frogs and reached
the third book in Lev5_Final. Tests/Hp1Final.py checks the actor states,
grid coordinates, spells and pickups during the run. The saved slot
retained 49 beans, three stars, 217 points and four ingredients.

The 157.29 s run in out/hp1-workstation, startup-gbxmyp7e, created
checkpoint-njb9ul2f. Its 2,276,746-byte world (91cbea3522bb) and
28-byte metadata (06844e801211) matched classnext320 byte for byte.
The log is Testing/HP2/plan-baseline/Artifacts/quirrell-block-chamber.log.
Loading this book also exposed the next encounter. In classnext325
the player stood still, died and the game reloaded the book automatically.
No campaign completion credit is assigned for this probe.

Repeating the block room from checkpoint-49pf7303 on 2ccc8c57 exposed
different attack timing. The original replay turned during a hit,
missed a sideways push and died. hp1_campaign_resume failed at the
frame-count check in 104.35 s (startup-4udcogta in out/hp1-final).

The revised inputs in Hp1Final.block_chamber passed in 122.26 s,
with four jumps on the approach and nine in the block room.
All 54 target events, both block positions, the three climbs, three
pickups and the final book were checked. See startup-w80n1cq4 in
out/hp1-final and hp1_campaign_resume-2ccc8c57-blocks-02.log in
Testing/HP2/plan-baseline/Artifacts. Both files in checkpoint-omnkozw_
matched classnext365 byte for byte. Save0.usa contained 2,276,779 bytes
(SHA-256 prefix 517a1e6662cd) and GameSaveInfo0 contained 28 bytes
(06844e801211). The slot still held all four ingredients. The next
challenge is the Mirror.

```sh
b=out/hp1-final
s="$PWD/$b/Testing/HP2/hp1_campaign_resume/Artifacts"
cmake -S . -B "$b" -DHP1_TEST_CAMPAIGN_CHECKPOINT="$s/checkpoint-49pf7303/checkpoint.json"
~/.local/bin/game-headless -- ctest --test-dir "$b" --no-tests=error -V -R '^hp1_campaign_resume$'
```

## Linking campaign checkpoints to New Game

Tests/Hp1Chain.py runs the existing segments with one player and one
data manifest. The first invocation starts at New Game. After each
group it writes a receipt, reloads both saved files and records the
previous receipt's SHA-256 digest. A later invocation accepts a linked
receipt from the same test's artifact directory. The walk back to New
Game checks the ordered stages, player, manifest, file hashes and
predecessors. The focused check in chain-integrity-groups.log validated
two genuine linked stages and rejected twelve invalid cases. A
standalone probe or a checkpoint from another player cannot qualify
this route. See Docs/OPERATIONS.md for the CMake setting.

Logs in out/hp1-route/Testing/HP2/plan-baseline/Artifacts are named
hp1_campaign_chain-2ccc8c57-NN.log. These runs used the Quadro T1000,
640 × 480, 60 Hz, offline audio and separate Xvfb displays.

- 01 reached the second challenge book and timed out on the tower
  recovery at 1000 s. Total test time was 2000.62 s.
- 02 completed recovery with the process-local glibc thresholds
  described below. Platform contact exceeded the 36-unit bound at
  step 8260. The first two distances were 37.51 and 37.63 in the
  diagnostic replay. See startup-5cqxq9vr, 323.16 s.
- 03 moved the approach four steps. The third contact missed by
  0.73 units, and Harry missed the final ramp. See startup-yzq8noxk,
  191.61 s.
- 04 moved the approach one step with the same release time. Harry
  completed all six platforms and reached the third book in
  startup-tguhr7ti. The next replay missed the expected gnome targets
  in startup-rxykr9k1. Total time was 348.26 s. The third book now
  has its own receipt, retaining the fall and all six crossings.

## Live gameplay and GPU uploads

On the Intel UHD (Comet Lake GT2) under headless Gamescope, the first
hp1_realtime_gameplay run on 2ccc8c57 failed in 66.88 s. Fullscreen
forced the first window to 3840×2160. With a windowed desktop of that
size the test used all its requested sizes but failed the 4K clock
check after 311.98 s. The renderer was submitting a complete GPU scene
for every unpresented simulation step during catch-up.

Player dc1fffbf retains those draws until the next frame. A readback
or a texture update first submits the pending draws. A new frame can
replace an unread scene. Simulation, script drawing callbacks and audio
still run each step. Explicit captures and ordinary replay frames keep
their original submission path. HP2 has no deferred scene by default.

The windowed hp1_realtime_gameplay run passed all eleven configurations
in 140.85 s. The largest measured clock difference was 16.57 ms. These
were concurrent runs on a virtual display. Frame rates describe this
workload and machine, including contention with other processes.

| Intel measurement | 2ccc8c57 | dc1fffbf |
| --- | ---: | ---: |
| 2560×1440 FPS | 31.59 | 53.13 |
| 3840×2160 FPS | 3.70 | 23.53 |
| 4K 1% low FPS | 3.46 | 19.19 |
| 4K p99 frame time in ms | 286.65 | 50.95 |
| 4K clock difference in ms | 90091.07 | 14.95 |

See realtime-intel-2ccc8c57.json, realtime-intel-dc1fffbf.json and
hp1_realtime_gameplay-intel-gs-*.log under
out/hp1-display/Testing/HP2/plan-baseline/Artifacts. The host wrapper
used HP1_DRIVER=intel, HP1_DISPLAY_MODE=gamescope,
HP1_SCOPE_DIR=out/hp1-display, HP1_SCREEN=3840x2160 and HP1_WINDOWED=1.
No measurement here certifies physical scanout, VRR or sustained 240 FPS.

On the same display tree, the following CTests passed with dc1fffbf.
Individual verbose logs end with -intel-gs-dc1fffbf.log.

| Test | Seconds | Test | Seconds |
| --- | ---: | --- | ---: |
| hp1_deferred_scene_gpu | 23.84 | hp1_widescreen_projection | 40.09 |
| hp1_slot_metadata | 42.93 | hp1_slot_palette | 32.69 |
| hp1_save_roundtrip | 28.88 | hp1_savepoint | 110.45 |
| hp1_save_timing | 28.58 | hp1_ui_alignment | 175.16 |
| hp1_mouse_accuracy | 215.22 | hp1_jump_timing | 57.55 |
| hp1_frame_independence | 35.13 | hp1_gameplay_timing | 86.37 |
| hp1_wide_cutscene | 39.82 | hp1_wide_lesson | 52.05 |

### Parameter uploads on Linux

Two CPU profiles of a slow offscreen tower replay on NVIDIA showed
85.51% and 94.81% of samples in the same libc byte-fill instruction.
The first hp1_campaign_chain stopped at the 1000 s limit in
Hp1Flipendo.fall_resume. Changing the process-local libc fill threshold
let the same player complete the recovery. All four captured images
available from the timeout matched byte for byte. The new profile then
showed 30.43% of samples at a bulk copy instruction. These profiles
identify the instructions, without attributing all of the samples to a
single call site.

One repeated fill came from clearing each unused parameter window on
mapped staging memory. The Linux hp1-reference path in
crates/hp2-wgpu/src/draw.rs now clears a fresh GPU buffer once and
copies the occupied portions from a compact upload. Binding offsets,
window sizes, zero tails and draw order are unchanged. In
out/hp1-workstation, hp1_draw_arena_gpu passed four GPU tests in
42.58 s, including the new readback of prefilled active and empty windows.
hp1_deferred_scene_gpu passed in 0.61 s. The default-feature
wgpu_background_capture_contracts passed in 6.22 s.

On the Quadro T1000, wgpu_world_scale_gpu passed 17 of 18 tests.
gpu_bloom_lifecycle_and_disabled_equivalence returned alpha 127 for
a background pixel whose expected alpha was 128. An independent
git archive of unmodified 1f8aa95 in out/hp1-hp2-ctrl reproduced the
same test, pixel and count (65.33 s). The working tree passed all 18
on Intel (7.11 s). The assertion remains unchanged. See the
gpu-arena-01, hp1_deferred_scene_gpu-arena-01,
wgpu_background_capture_contracts-arena-01, wgpu_world_scale_gpu-arena-01,
wgpu-world-scale-1f8aa95-nvidia and wgpu-world-scale-worktree-intel logs
under out/hp1-workstation/Testing/HP2/plan-baseline/Artifacts.

Player 4e00f899 also splits writes to mapped staging memory into
4 KiB chunks. The four hp1_draw_arena_gpu tests passed in 6.52 s,
including an 8,448-byte payload crossing two boundaries. See
gpu-arena-chunk-4e00f899.log. With dc1fffbf, hp1_broom_timing
failed after 1035.83 s on the same early platform contact at step
8260, before reaching the flight comparison.

On Intel the eleven hp1_realtime_gameplay cases passed on 4e00f899
in 138.94 s with a maximum clock difference below 16.62 ms.
The 4K run measured 21.07 FPS with a 16.12 FPS 1% low. This test
checks clock behavior under load. The higher requested presentation
limits exceeded the throughput of this device in this run.
See realtime-intel-4e00f899.json.

## From the Mirror to the endgame folio

The last save book in Lev5_Final loads through the occupied slot.
Four column hits are followed by four tracking spells and four direct
volleys. Tests/Hp1Ending.py checks each column wobbling, falling and
disappearing. It checks the tracking projectiles in flight and gone,
the four reflected impacts, Harry's positions, the Mirror rotations
and Quirrell's transition into stateDead. The log must contain all
43 targeting events, including the lost locks. Seven projectiles
reflected in the successful run. Four struck the opponent.

The fight took place at 640 × 480 with offline audio. The ending
storybook played ten narration clips on this save. The game then
travelled to Snapes_Office and saved automatically. This additional
campaign map has no Lev prefix. The house award raised the score
from 217 to 277. The save retained 49 beans, three stars and all
four ingredients. This route does not collect every card.

The earlier player died on the first tracking spell. Moving while
the opponent changed position, running away from the tracking spell
and returning behind the glass before the volley let Harry survive.
The first successful exploratory fight, classnext392 on 4e00f899,
entered the storybook. The 30 Hz extension classnext395 reached the
folio. It recorded 30,727 draws where the probe expected 30,725.
The extra two draws came from the office transition. As with the other
map changes the 60 Hz test checks all three progress draws, including
the initial slot load. A sample at simulation step 8200 matched the
60 Hz exploratory run in actors, animation, camera and audio.

On 2ccc8c57 in out/hp1-final the first hp1_campaign_resume attempt
stopped after 23,400 simulation steps relative to the load. It
failed in 225.94 s at the missing folio check (startup-gw6crojs).
The fight, narration, office cutscene positions and both save files
matched the probes. The previous capture at 24,500 showed the folio.
The extended test keeps the same inputs and adds that capture before
stopping at 24,600. The input timeline follows the selected slot with
11,163 steps of movement, waiting and casting.


The extended hp1_campaign_resume passed in 342.20 s
(startup-q7xtvlh1, checkpoint-gegsnee7). The office world was
1,102,692 bytes with SHA-256 prefix 8a434ea194d3. The 31-byte slot
record had prefix f1bab93a24d9. Both matched classnext395 byte for
byte. The handoff verifier accepted this checkpoint along with
32 others and ten player identities.

## Office reload and credits

From the new office save, hp1_campaign_resume passed in 186.57 s
(startup-yx6f0mp9). The office scene played again. Escape from
the folio started the credits. The test compared the heading at
four positions, including its first return after a complete roll.
Thirteen samples through the body of the credits contained distinct
text. Escape returned to the main menu. The slot was unchanged.
The named run used 60 Hz, 640 × 480 and offline audio. The earlier
classnext396 ran the same scene from the separate classnext395 save.

The first hp1_campaign_ending selection raced configuration and
found no test. The first actual uninterrupted run on 2ccc8c57 in
out/hp1-credits reached the main menu and failed in 422.27 s
(startup-9f86cuw6). The heading at relative step 640 was one row
lower than it was after a reload. Pixel comparisons at steps 300,
640, 1030 and 13900 found it at rows 420, 250, 55 and 441. After a
reload the rows were 420, 249, 55 and 440. Each comparison uses
the opening heading captured in the same run. The test keeps exact
rows and requires the full 280 × 17 luminance sample to match.

When the wait for the fully opened folio also moved Escape later by
1,000 steps, the heading reappeared at row 440. Run 03 failed the old
441 expectation in 400.24 s (startup-bhhrk8k3). The revised comparison
keeps 420, 250, 55 and 440 for this timing. The sample numbers are
relative to the test's capture base, 192 steps before the key press.

**hp1_campaign_ending passed in 328.98 s** on the next independent
run (startup-hj0pmx35, hp1_campaign_ending-2ccc8c57-04.log).
This single launch loaded the Mirror book, won the fight, played the
storybook, saved in the office and completed a full credits cycle
before returning to the title screen. All 42,437 offscreen draws were
accounted for. Both office files matched checkpoint-gegsnee7. Neither
ending test starts at New Game.

To reproduce, use a locally verified mirror_book receipt with the same
HP1_REFERENCE_PLAYER and HP1_TEST_DATA_ROOT. Configure
HP1_TEST_ENDING_CHECKPOINT with that receipt's checkpoint.json. Select
only hp1_campaign_ending. For separate processes, configure
HP1_TEST_CAMPAIGN_CHECKPOINT with the same receipt, select
hp1_campaign_resume, then repeat with the resulting office receipt.
See Docs/OPERATIONS.md for commands. Keep all saves and images private.

## Linked campaign through the levitation lesson

The 2ccc8c57 New Game chain continued in out/hp1-route. In
hp1_campaign_chain-2ccc8c57-05.log, the fall and all six platforms
passed, yielding checkpoint-xxj0f6pr. The third book world matched
the previous successful crossing byte for byte. The gnome room
opened and Harry reached the flight lesson. The test failed in
280.81 s at the inventory check. Two gnomes had taken both beans,
leaving zero on the save where the route requires one.

The revised angle let Harry pick up one of the dropped beans and
interrupt the second attack. A later spell locked onto a vase before
the final adjustment. The checked route retains the hit, all three
stuns, both opening door angles, the fifth star, story poses, start
of the flight trial and the first two changes of hoop. Run 06 passed
that room (startup-48lcpjnh, checkpoint-7gbk7lk3), all 82 hoops
(startup-dv6x_jri, checkpoint-durk5hiy), the locks and levitation
lesson (startup-qus43zbw, startup-kom6oc9s, checkpoint-aq5lao_g).

The next two grates opened. The first levitation spell missed its
block, and no book was written in startup-2phjo3z5. The frame tally
was 12,565 against 12,566 required, stopping run 06 in 613.40 s.
A comparison of the 80 ordered gameplay segments before and after
splitting later groups at individual books found identical function
order. The new grouping records 73 receipts and checks the final
credit roll separately, without manufacturing a save on return to
the title. See more-save-groups.log in the workstation test logs.


A different route out of the second grate passed the gnome while it
hid. A small pitch change selected the far block first. The nearer
block then landed on the other plate. The first two-block probe to
reach the book on this player (classnext409) registered an extra
target and collected the book before the required 9,600-step sample.
Waiting instead of making that cast kept the target sequence intact.
Exiting the gnome room immediately and turning towards the book in
the courtyard avoided repeated hits in the doorway. The direct map
version of grate_inputs still emits exactly its original input stream.

Run 07 completed that stage in startup-6ahfroaj, producing
checkpoint-7_0u80o5. All 12,566 offscreen draws, 81 targeting
events, two block positions, plate heights, star and book lifetimes,
inventory and recovery checks passed before the driver opened the
new save for the courtyard. This is an intermediate result.

## Intel timeline, controls and sound

These CTests passed with player 4e00f899 on Intel UHD under headless
Gamescope. The timeline sweep reported 240 presented frames per map
for 41 maps, 9,840 in total. All 41 records reported zero occluded,
outdated or other failed frames. The audio tests use offline output.
See out/hp1-display/Testing/HP2/plan-baseline/Artifacts, with the test
name followed by -intel-gs-4e00f899.log.

| Test | Seconds | Test | Seconds |
| --- | ---: | --- | ---: |
| hp1_alohomora_timing | 296.19 | hp1_audio | 43.41 |
| hp1_audio_sweep | 140.92 | hp1_audio_timing | 25.97 |
| hp1_cutscene | 8.31 | hp1_data_admission | 0.48 |
| hp1_dxt1_gpu | 285.51 | hp1_flight | 30.13 |
| hp1_high_refresh | 52.16 | hp1_lesson_target | 195.50 |
| hp1_level_audio | 15.33 | hp1_match_aspect | 154.55 |
| hp1_match_timing | 235.18 | hp1_menu_input | 42.79 |
| hp1_mover_resume | 61.06 | hp1_pawn_visibility | 32.28 |
| hp1_quidditch | 8.32 | hp1_release_aim | 67.55 |
| hp1_render_rng | 42.13 | hp1_save_isolation | 17.97 |
| hp1_spell | 23.17 | hp1_spell_lesson | 163.53 |
| hp1_spell_projection | 49.17 | hp1_surface_lighting | 10.06 |
| hp1_target_timing | 363.06 | hp1_timeline_sweep | 265.52 |
| hp1_title_music | 35.17 | hp1_wand | 31.33 |
| hp1_wide_effects | 34.29 | hp1_wingardium_timing | 613.67 |

## Web request bindings and class default storage

Linux x86-64, experimental interpreter. The package declarations for
WebRequest and WebResponse now have native object owners. The handlers
cover repeated form keys and their counts, indexed lookup, Base64 text,
response substitutions and local template and binary includes. Values
are kept in the engine owner and removed when their object is destroyed.
Neither class starts a listener. Include files stay under the local Web
directory and their input and expanded output are limited to 8 MiB each.

The first class bind passed in 29.92 s. The first reconciliation failed
after 48.94 s with an invalid free while relinking UWeb class defaults.
The constructor chain already described the larger reflected class. The
old native buffer ended before the new fields. Property teardown now
validates the byte extent, destroys complete old values, skips fields
entirely beyond the old defaults and rejects partial or overflowing
extents. The isolated UWeb probe now returns the missing InternetLink
binding instead of crashing.

| Named CTest | Result |
| --- | --- |
| core_default_storage_contracts | Pass, 15.39 s. The first build had a type mismatch in the destructor result. |
| class_lifecycle_contracts, property_construction_contracts, object_lifecycle_contracts | Pass, 3.57, 0.35, 0.38 s |
| object_construction_contracts, class_metadata_contracts, class_storage_kernel_contracts | Pass, 0.46, 0.47, 0.12 s |
| native_script_binding_lifetime_contracts | Blocked, 33.85 s. The separate HP2 retail System directory is absent. |
| hp1_web_includes | Pass, 47.59 s. The first unit-test build omitted the catalog used by the engine's other test modules. Two tests ran after using the existing engine library test feature set. |
| hp1_web_requests | Pass, 33.51 s. Nine US parameter chains checked, request and substitution handlers exercised on live objects. |
| hp1_internet_link, hp1_udp_link | Pass, 14.36 and 4.41 s. Sandbox bind failed with EPERM in 5.13 s before host loopback verification. |
| hp1_class_bind | Pass, 22.90 s |
| hp1_rust_package_audit, hp1_native_inventory, hp1_map_class_bind, hp1_auxiliary_class_bind | Pass, 1.99, 16.62, 23.67, 21.09 s |
| hp1_binding_reconciliation | Pass, 63.23 s. See Testing/HP2/hp1_binding_reconciliation/Artifacts/bindings.tsv. |

Reconciliation still reports 1,501 bound rows, 104 in packages that
failed to load and 25 outside the script root. IpDrv, IpServer, UBrowser
and UWeb all stop at InternetLink.Validate. The full-layout gate remains
open. The tests exercise local path and size checks, single-pass template
expansion, input handling and teardown. They do not verify response
delivery through a loaded UWeb application or prove retail ordering of
repeated form values. The reference player still builds separately with
its default features disabled.

## Courtyard and lower hall from New Game

The linked 60 Hz run on 2ccc8c57 reached the third school book, then
missed the first block on the west-facing approach. Run 07 stopped after
223.87 s in startup-vu0zkdpe with 14,265 draws instead of 14,270. The
next inputs reached both platforms, but the second block was 12.134765
units off on Y. A short steering correction put it 7.067 units off on Y
and 5.101 on X, inside the existing 12-unit limit. A separate 30 Hz probe
stopped at the map change with 10,980 draws instead of 10,975. That probe
does not qualify courtyard timing at 30 Hz.

Run 08 passed the courtyard in startup-e9jc13o4 and wrote
checkpoint-969wlber. It stopped after 211.08 s in startup-b1t12r1f,
where the player missed the expected Hit state at step 3317. Entering
16 steps earlier and waiting those 16 steps before the cast kept the
subsequent checks aligned. Run 09 passed the encounter and descent in
startup-jmcfzkbs and wrote checkpoint-rv15n4lp. The old duel inputs
then missed a pickup. The player died and the slot stayed unchanged
in startup-jpn3u7bj. The run stopped after 178.02 s.

Classnext451 caught all four firecrackers. Classnext452 continued
through the doors. The revised approach, backsteps and throws retain all
the original sample times, projectile states, enemy hits, player damage,
transition, score and save checks. Run 10 of hp1_campaign_chain passed
the duel in startup-8nv81jir. Both files in checkpoint-_61lhx5i matched
classnext452 byte for byte, including the 2,470,333-byte world. The
eleven grounds targets, doors, stuns and book also passed in
startup-h_m8aqu5, producing checkpoint-8w7tjag6. These are intermediate
campaign results. Receipts and named logs are under out/hp1-route in
Testing/HP2/hp1_campaign_chain and Testing/HP2/plan-baseline.

## Broom timing on Intel

After the early platform correction, hp1_broom_timing passed in
2,786.02 s on 4e00f899. The 30, 60, 90, 120, 144, 165 and 240 Hz cases
each ran 14,600 simulation steps with 7,458,300 random calls. They
matched the 21 timed checks, random stream and both save files and
passed the aligned image checks. The measurements in
out/hp1-display/Testing/HP2/hp1_broom_timing/Artifacts/broom-timing.json
describe fixed replay rates. They do not measure physical presentation.

## Local Linux preview

The first stripped workstation binary (83c4623f) still contained local
paths. In out/hp1-preview it passed hp1_data_admission, hp1_smoke,
hp1_save_isolation, hp1_menu_input, hp1_slot_metadata, hp1_slot_palette,
hp1_save_roundtrip, hp1_audio, hp1_level_audio and hp1_title_music in
0.16, 46.97, 17.56, 43.86, 44.04, 34.31, 29.92, 44.02, 15.71 and
35.62 s respectively.

The opt-in hp1_linux_preview target now builds a separate, stripped,
path-remapped interpreter. Cargo must report the HP1 feature and a single
player with no compiled catalog. Only named files enter the archive.
The package has no game data or saves and needs local US English data.
The test archive and all inputs stay private. The launcher uses the
ordinary player and data admission path. The native HP2 build, install
component, script inputs and default features are unchanged.

The first local archive had these SHA-256 digests.

```text
868276dd6081da0acbd5a18c453fc8d30c2eed5ed876ce763289a97fe066d696  hp1-linux-x86_64-preview-868276dd6081da0a.tar.gz
fe6a1cd84f901ed67819b3d15ca8d4c373b7d50c20e2b614122734d6ece508f6  bin/hp1
```

The data-none hp1_preview_package test passed in 1.63 s. It checked
all 16 entries and repacked identical bytes. The included data checker
verified 297 local files. With the extracted player, hp1_data_admission,
hp1_smoke, hp1_save_roundtrip, hp1_menu_input and hp1_audio passed in
0.14, 46.74, 31.89, 43.32 and 44.19 s. The separate hp1_preview_launch
test started the packaged launcher with spaces in its paths, generated
fresh HP.ini and User.ini files and drew 180 Startup frames without
a replay, passing in 23.06 s.

This is a development artifact. The Arch ELF imports versioned symbols
through GLIBC_2.44. An older Linux ABI, full campaign and release
qualification remain open. The engine's upstream tree at 1f8aa95
also lacks the generalized RetailExport producer and its required
source inputs. No shipping catalog was generated.

## Linux preview with glibc 2.35

Two invocations of hp1_linux_preview produced these same SHA-256
digests on the Arch host. The final link used an Ubuntu 22.04 x86-64
sysroot. Its development files came from 14 packages checked against
the signed Jammy archive. See **Select a Linux ABI for the preview**
in the assembled engine's Docs/OPERATIONS.md.

```text
c14e31c1e1cbffb299dccd107508cebadee5e155023303835f260d3a55769aa1  hp1-linux-x86_64-preview-c14e31c1e1cbffb2.tar.gz
9e24ac06bf1bb874633bfe587273e8a4df6495554f32880178c0d83a3cf1f617  bin/hp1
```

The original archive test passed in 2.05 s. During the addition of the
version check, hp1_preview_package failed in 0.33 s because the loop over
members overwrote the glibc limit with a byte count. Separating the two
parameters fixed that. The new test passed in 1.82 s, including seven
version cases, an ELF check and a byte-identical repack. The executable
has no RPATH or RUNPATH and requires symbols through GLIBC_2.35. The
same ceiling rejected the earlier Arch binary.

The first runtime setup picked up host zlib and later X11 libraries.
The loader exposed a RELR dependency in the host zlib. After adding
the matching target zlib, hp1_data_admission exited with signal 11 in
0.16 s. The dynamic X11 lookup could still reach Arch libraries. With
the host library directory masked, the Jammy loader, glibc 2.35, GTK 3
and their dependencies ran the extracted player. The host supplied
the kernel, NVIDIA driver and virtual X server. In out/hp1-compat,
hp1_data_admission, hp1_smoke, hp1_menu_input, hp1_save_roundtrip and
hp1_audio passed in 0.22, 47.71, 43.87, 28.79 and 43.82 s respectively.
This tests one library set. Physical displays, audio devices and a full
distribution installation still need separate qualification.

## Two New Game runs through Incendio

The second route used the extracted fe6a1cd8 interpreter on Intel.
The first used 2ccc8c57 on NVIDIA. Each started from an empty profile
and used the 60 Hz campaign test. In out/hp1-route, hp1_chain_compare
passed in 2.59 s. It followed the two histories to New Game, checked
both player identities and the retail manifest, and compared all 26
files through the greenhouse. Separate negative checks rejected reuse
of one build tree, the wrong executable and a different final stage.

Both runs first stopped at the Incendio book. The NVIDIA continuation
through the lower hall, snail gates and garden failed at 412.32 s.
Intel reached the same failure in 2240.37 s from New Game. Both needed
13093 frames for the lesson and delivered 13092. A thorn landed early,
leaving a turn active and steering the player into a wall. One probe
aligned the thorn hits but failed the earlier cutscene state at step
8530. Advancing the third and fourth drawings by 3 and 47 steps,
waiting out the remaining class and moving the turn inside the first
hit preserved all 28 samples. The 60 Hz continuations passed the grades,
door angles, two plant replacements, switch and book checks. Both
Incendio slot files matched the successful probe and the other run.

The following gnome encounter caused another load of the same slot
in both builds. The NVIDIA run stopped at 159.32 s and the Intel run
at 159.54 s. Each expected 6536 frames and got 6540.

Confirming the slot 25 menu steps sooner gave the first gnome time to
attack and Harry time to recover before the turn. The total input
length and sample times are unchanged. The revised inputs stun all
three in order, open both pairs of panels, take a thorn hit, collect
the star and reach the book. Both files match the isolated approach.
The next book initially failed at tick 2542 on both builds. The first
gate was a simulation step late and the second was two steps late.
The two continuations stopped after 113.22 s and 99.85 s. Shortening
the two holds while keeping subsequent inputs at the same times
restored both door rotations. Both runs then passed all the Doxie
attack, removal and book checks.

The first tree approach ended in a fall and reload. NVIDIA and Intel
each drew 4539 frames against 4535 expected. The continuations stopped
in 81.77 and 92.45 s.

hp1_chain_compare passed through the Incendio book in 2.38 s and
again through the third greenhouse book in 2.69 s. All 32 files matched
through the first 16 stages, with a separate chain of receipts on each
build. The comparison reports stay under hp1_chain_compare/Artifacts.
See Docs/OPERATIONS.md for the three checkpoint options.

## InternetLink name lookup

The HP1 profile registers InternetLink.Resolve. It accepts an IPv4
literal or queues a name on a single bounded worker. The worker holds
no engine objects. A live actor consumes one result at tick completion.
Destroying an actor removes the receiver even when a lookup is still
pending. Nothing treats a saved integer as an OS or worker handle.

In out/hp1-workstation the new data-none hp1_link_resolver passed three
cases in 23.40 s. The tests cover the loopback host name, literal and
invalid inputs, duplicate requests, queue pressure and reuse of a
cancelled receiver's slot. The data-hp1 hp1_internet_link test passed in
14.60 s. It checks the retail Resolve, Resolved and ResolveFailed
declarations, calls the registered native and destroys the test actor.
The queue is tested separately from dispatch into a retail script.

The data-hp1 native inventory passed in 19.27 s and hp1_class_bind in
18.90 s. In the hp1_binding_reconciliation run, the audit, inventory,
map and auxiliary fixtures passed in 2.23, 5.24, 23.70 and 15.72 s.
Reconciliation passed in 46.73 s and still reports 1501 bound entries,
104 in four failed packages and 25 outside the script root. The first
blocking function is still InternetLink.Validate. The new binding has
no fallback response for that challenge.

Four data-none contracts passed on the same checkout. In order,
class_registration_contracts, actor_script_vm_native_owner_contracts,
object_lifecycle_contracts and network_archive_contracts took 0.11,
41.14, 0.10 and 0.28 s. The data-retail
native_script_frame_free_engine_native_contracts test failed after
65.48 s. It could not copy the missing HP2 System directory into its
private test root. No other game data was substituted.

The loopback hp1_udp_link regression passed in 4.92 s. The HP1 receiver
now drops pending lookups and its UDP socket on destruction. No test
contacted a remote game service.

## Wider checks on the glibc 2.35 build

In out/hp1-compat, the extracted 9e24ac06 interpreter completed these
data-hp1 checks with the same Linux library setup. The title and level
tests check decoded audio. They do not verify physical speaker output.

| Test | Seconds |
| --- | ---: |
| hp1_timeline_sweep, all 41 maps at 240 frames each | 401.51 |
| hp1_widescreen_projection | 35.00 |
| hp1_ui_alignment | 177.40 |
| hp1_mouse_accuracy | 218.35 |
| hp1_save_isolation | 21.64 |
| hp1_slot_metadata | 44.11 |
| hp1_slot_palette | 30.52 |
| hp1_level_audio | 16.11 |
| hp1_title_music | 36.01 |
| hp1_flight | 30.53 |
| hp1_quidditch | 7.79 |
| hp1_cutscene | 7.21 |
| hp1_wand | 30.40 |
| hp1_spell | 20.04 |
| hp1_pawn_visibility | 30.37 |
| hp1_alohomora | 208.84 |

## Quadro T1000 presentation

The 4e00f899 interpreter ran hp1_high_refresh at 1280×720 on the
virtual X11 displays in out/hp1-display. The scene was Lev3_DungeonB.
Each row uses 179 callback intervals after 60 warm-up frames. The
simulation delta was fixed. The checks cover the requested cap and
the selected Immediate or Fifo mode. They make no guarantee about the
frame rate the hardware can sustain.

The first Gamescope CTest passed in 52.58 s but the compositor exited
with status 139 after the test. An empty session reproduced that failure.
A local debugger traced the signal to compositor teardown at an address
previously occupied by the NVIDIA EGL core. Xvfb passed with a clean
exit in 79.47 s, with much lower throughput. The third run kept the
Vulkan loader and NVIDIA EGL provider loaded in Gamescope only. It passed
in 54.30 s with a clean exit. The player retained its normal library
selection. The driver was 620.85.02. The workaround stays local to this
test machine.

| Requested FPS | Xvfb | Gamescope with exit failure | Gamescope clean exit | Clean run 1% low |
| --- | ---: | ---: | ---: | ---: |
| 30 | 30.00 | 30.00 | 30.00 | 29.75 |
| 60 | 49.58 | 60.00 | 60.00 | 58.77 |
| 90 | 47.39 | 90.00 | 90.02 | 87.93 |
| 120 | 42.09 | 120.00 | 120.00 | 118.45 |
| 144 | 41.79 | 144.00 | 142.67 | 78.36 |
| 165 | 41.91 | 165.00 | 165.00 | 150.98 |
| 240 | 42.15 | 239.97 | 240.00 | 237.81 |
| Uncapped | 44.94 | 468.95 | 490.71 | 228.11 |
| VSync | 55.77 | 239.90 | 240.01 | 204.58 |

The 144 FPS case showed a large slow-frame tail. The test shared CPU
time with Intel offscreen probes. These virtual display samples cannot
verify physical scanout, input latency or tear-free operation.

### Live movement with the NVIDIA driver

The same workstation ran hp1_realtime_gameplay in a window on a
3840×2160 Gamescope desktop. CTest and the wrapper passed in 75.48 s.
The test used the live clock and checked movement, scene dimensions,
field of view, each requested presentation mode, the number of presented
frames, the 60 Hz simulation grid and its drift against elapsed time.
The 11 short runs used the same dungeon scene. The maximum drift was
15.58 ms.

The last column counts extra offscreen simulation frames. The renderer
shares that counter with occluded frames. The check derives the exact
extra count from the level clock and rejects any discrepancy. All
expected frames presented. The logs reported no outdated frames or
other failures. FPS here measures callback intervals on the virtual
desktop. The measurements exclude the first 60 frames of each run.

| Viewport | Limit | FPS | 1% low | Max drift (ms) | Presented | Extra |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 1920×1080 | 30 | 30.00 | 29.81 | 0.18 | 240 | 254 |
| 1920×1080 | 60 | 60.00 | 59.41 | 0.18 | 240 | 9 |
| 1920×1080 | 90 | 90.00 | 88.59 | 11.31 | 270 | 9 |
| 1920×1080 | 120 | 120.01 | 118.03 | 8.34 | 360 | 9 |
| 1920×1080 | 144 | 143.99 | 134.90 | 9.90 | 432 | 10 |
| 1920×1080 | 165 | 165.00 | 149.14 | 9.25 | 495 | 10 |
| 1920×1080 | 240 | 240.00 | 182.58 | 12.52 | 720 | 10 |
| 1920×1080 | Uncapped | 322.50 | 167.83 | 15.58 | 720 | 11 |
| 1920×1080 | VSync | 239.63 | 144.26 | 8.72 | 720 | 11 |
| 2560×1440 | Uncapped | 294.79 | 160.36 | 9.70 | 720 | 17 |
| 3840×2160 | Uncapped | 269.87 | 149.02 | 15.33 | 720 | 33 |

The reports are in hp1_high_refresh/Artifacts/cadence.json and
hp1_realtime_gameplay/Artifacts/realtime.json under the display build's
Testing/HP2 directory. Per-run copies and logs are in
plan-baseline/Artifacts, using the nvidia-gs-egl-4e00f899 suffix and
an additional -windowed for live movement.

## The tree, greenhouse and chase takeoff from New Game

An earlier report records the fall on the spiral. A small correction
before the bridge, a shorter crossing and a two-step forward tap before
the last run now reach the fourth book. Both hp1_campaign_chain runs
preserved the original 22 samples including the two climbs, the
entrance rotations and both pickups. The NVIDIA and Intel saves
matched a separate approach. In out/hp1-route, hp1_chain_compare
verified both files at all 17 stages in 2.52 s.

The courtyard first hit the fourth gnome twice. The third remained
active, the gate stayed closed and the player reloaded the old save.
The NVIDIA and Intel runs stopped on the unchanged file after 146.04
and 147.68 s. Moving the slot confirmation 30 steps earlier preserved
the control start and put the four targets in range in order. The first
probe through the exit missed the second block by nine units on X.
Delaying the push after the turn brought that block to its original
piston coordinates. Both continuations passed the four hit and stun
pairs, all three exact block placements, the gate and switch rotations,
the star and level change. Both files matched the separate probe.

Both runs continued through the two plant encounters, six bushes,
climbing shaft, maze, fountain and broom takeoff. The subsequent chase
reached victory and the grounds on both builds, but failed the earlier
separation check at tick 3434. The observed vector was (-3, -16, -1)
and the test requires (-1, 0, -1). Those continuations ended at
491.16 and 495.63 s. hp1_chain_compare passed 44 independent files
in 2.73 s through takeoff. The two builds use the same interpreter
and data manifest as the [Incendio runs](#two-new-game-runs-through-incendio).

Delaying the first turn, moving the second one earlier and tapping
right then left near the bend brought the first separation back to
(-1, 0, -1). The first corrected approach missed the bump window.
Three steps of right steering after the close pass put the brooms
back in range. Both builds passed chase_win with the original bump,
spin, victory, catch separation (4, 1, -32) and return checks.
The 857,034-byte world and 33-byte slot record matched a third replay.

With the runs still active, the data-only comparison below checked
both histories and all 46 files through chase. The last two SHA-256
prefixes were 42c0c28d5262 and 79579dbb74af. The full report is in
out/hp1-route/Testing/HP2/hp1_chain_compare/Artifacts. The gameplay
logs are hp1_campaign_chain-2ccc8c57-16.log and
hp1_campaign_chain-fe6a1cd8-intel-07.log in the respective
Testing/HP2/plan-baseline/Artifacts directories.

```sh
python3 -B Tests/Hp1Chain.py "$player" "$root" "$chase_receipt" "$peer" "$peer_chase_receipt" --compare-saves
```

Use a private HP2_ARTIFACT_DIR for this comparison. Each receipt
is the checkpoint.json from the corresponding run. Reproduce the
gameplay with the same settings as the Incendio runs and set
HP1_TEST_CHAIN_CHECKPOINT to the takeoff receipt in each build.

## Linux TCP and receive events

The HP1 Linux profile now registers all nine TcpLink methods. A bound
nonblocking socket keeps its local port across the choice of Listen or
Open. The engine owns the sockets, pending writes and partial lines
until closure or actor destruction. The actor tick drops its socket
table borrow before calling a receive handler or spawning a child.
No saved script integer can supply a descriptor.

In out/hp1-workstation the first manual hp1_tcp_link passed in 26.24 s.
The first build with event handling stopped at two untyped pointer casts
in the accept path (E0282, 2.99 s). Passing the typed pointers to the
object registry fixed compilation. The same loopback test then passed
in 16.40 s. After adding checks for all three incoming packet
declarations to both tests, hp1_tcp_link and hp1_udp_link passed in
12.96 and 4.93 s. These tests check the retail declaration chains, invoke
the handlers on private rooted actors and exchange real loopback data.
The TCP test checks port reservation, collisions, connection state,
partial binary reads, string conversion, line endings, shutdown and
reuse of the listener port after actor destruction.

In hp1_link_events, all three stream tests passed in 35.23 s including
the build. They cover a split CRLF, two lines followed by a mode switch,
769 bytes in bounded binary events and a queued write before EOF.
hp1_link_resolver passed in 0.25 s and hp1_internet_link in 4.82 s.
No test contacted an external server.

Only InternetLink.Validate lacks a direct IpDrv function match. The
inventory and base class checks passed in 31.16 and 15.01 s.
hp1_map_class_bind and hp1_auxiliary_class_bind passed in 21.42 and
14.18 s. hp1_binding_reconciliation passed in 49.99 s after all four
required fixtures. It still records 1501 bound declarations, 104 in the
four packages blocked on Validate and 25 outside the script root.
Dispatch into live network scripts and AcceptClass spawning remain
unverified. The two campaign players predate the TCP work.

The data-none controls network_archive_contracts, spawn_owner,
object_lifecycle_contracts, native_script_state_latent_contracts and
engine_physic_dispatch_contracts passed in 0.11, 12.91, 0.10, 30.31
and 0.66 s respectively.

Run data-only checks one by one in the configured tree. Use a host
that permits loopback for the two socket tests. The corresponding
logs are under Testing/HP2/plan-baseline/Artifacts with the suffix
-signals-01.log.

```sh
ctest --test-dir out/hp1-workstation --no-tests=error -V -R '^hp1_tcp_link$'
ctest --test-dir out/hp1-workstation --no-tests=error -V -R '^hp1_udp_link$'
ctest --test-dir out/hp1-workstation --no-tests=error -V -R '^hp1_link_events$'
ctest --test-dir out/hp1-workstation --no-tests=error -V -R '^hp1_binding_reconciliation$'
```

## Preparing the US runtime from disc

Linux x86-64, data-hp1. The desktop profile still checks the same
aggregate identity before launching. The optional copy in
Build/prepare_hp1_data.py takes a directory, copies only the runtime
files to a temporary sibling and verifies them before renaming it.
It leaves the source alone and refuses to merge with an existing tree.
The ordinary inventory and check commands remain available. The tool
uses os.walk so it can also run on Python 3.10.

For the source on this host, bsdtar reported zero entries. A local
7-Zip reader selected only the packages, English localization, default
user settings and System/0/Default.ini from the supplied US disc image.
No original game executable was required. The 269 files total
396,637,550 bytes. Every file matched the corresponding developer file
byte for byte. The two configurations and 25 localization files are in
addition to the 242 packages. The English template is copied to
System/Default.ini. The runtime tree has an empty Help directory.

In out/hp1-client the new tree passed hp1_package_manifest in 1.16 s.
hp1_loader_manifest failed in 6.30 s when given a copy of the
developer audit. That audit records the original path and 297 files.
An in-memory comparison with the independent package reader matched
every field of all 242 package records and 27 text records. The omitted
28 files are auxiliary payloads, including Windows libraries, icons and
bitmaps. No existing audit was regenerated or changed. The package-only
comparison hp1_rust_package_audit passed on the staged tree in 16.33 s,
reading all 242 packages against the original reference. On the developer
tree in out/hp1-workstation, hp1_package_manifest and hp1_loader_manifest
passed in 1.10 and 7.14 s.

The first hp1_disc_stage passed in 6.02 s. After checking for an
existing destination again just before publishing, it passed in
6.00 s. The test stages the supplied directory and verifies the file
list and every digest against the developer manifest. It also checks
an existing destination, nested output, missing locale, linked template
and incorrect template. A failed copy must leave no partial tree.

```sh
cmake -S . -B out/hp1-workstation -DHP1_TEST_DISC_ROOT="$disc"
ctest --test-dir out/hp1-workstation --no-tests=error -V -R '^hp1_disc_stage$'
ctest --test-dir out/hp1-workstation --no-tests=error -V -R '^hp1_package_manifest$'
ctest --test-dir out/hp1-workstation --no-tests=error -V -R '^hp1_loader_manifest$'
ctest --test-dir out/hp1-client --no-tests=error -V -R '^hp1_rust_package_audit$'
```

## Linux preview with the disc preparation tool

The glibc 2.35 build used the same local SDK as before, now with the
Linux TCP implementation. Compilation took 46.50 s. The first archive
e4e016be7981e5c7 passed hp1_preview_package in 1.62 s. The updated
archive includes the copy tool and help. The two packages contain the
same stripped interpreter, byte for byte. Neither is a release build.

```text
b636a29f562853a1615dd3c431e20a05eb3667a0683308e099c769353015ef15  hp1-linux-x86_64-preview-b636a29f562853a1.tar.gz
0c8bc42762808b610ec00bdbcf56c9627f6bac8402b5cebda9a1cd40758e1a32  bin/hp1
```

The data-none hp1_preview_package passed in 1.54 s, including a
byte-identical repack. All 15 entries in SHA256SUMS passed after
extraction. Testing with Ubuntu's Python 3.10.12 first failed at
startup because the base Expat library lacked XML_SetHashSalt16Bytes.
Using the matching Jammy update allowed the bundled tool to stage and
check all 269 files. Its manifest matched the host Python result.

With the minimal tree, hp1_smoke passed in 48.99 s and
hp1_preview_launch passed in 22.49 s in out/hp1-client. The latter
checked --help, no arguments and a missing directory before opening
the title screen through play and writing the first-run preferences.
On the same 269-file installation, hp1_data_admission passed in
0.12 s, hp1_save_isolation in 20.01 s and hp1_save_roundtrip in
29.49 s. Missing slots, invalid indices and unsupported repair all
returned the expected diagnostics. The reload possessed the saved
pawn and left the separate persistent actor cache alone.

On the full tree the earlier package passed hp1_preview_launch in
22.97 s. Its hp1_live_audio test passed in 35.52 s with 947,370
nonzero stereo frames submitted at 48 kHz. This used a private
PulseAudio 17.0 server with a single null sink. There was no
physical speaker test.

Additional data-hp1 checks in out/hp1-compat used 0c8bc427 with
Ubuntu 22.04 libraries and the host NVIDIA driver on the full tree.

| CTest | Seconds |
| --- | ---: |
| hp1_smoke | 47.37 |
| hp1_save_roundtrip | 28.65 |
| hp1_menu_input | 42.94 |
| hp1_audio | 43.27 |
| hp1_quidditch | 6.55 |
| hp1_cutscene | 6.53 |
| hp1_wand | 30.57 |
| hp1_spell | 21.98 |
| hp1_gameplay_timing | 65.22 |
| hp1_jump_timing | 43.00 |
| hp1_frame_independence | 26.51 |
| hp1_match_outcome | 341.96 |
| hp1_target_timing | 320.25 |

Reproduce with the SDK and extracted archive setup in Docs/OPERATIONS.md.
Set HP1_TEST_LIVE_AUDIO=ON with an available PulseAudio sink. Use each
test name separately. The logs are under Testing/HP2/plan-baseline/Artifacts
in the three indicated builds. The Ubuntu library tests have the suffix
-jammy-0c8bc427-01.log.

```sh
cmake --build out/hp1-workstation --target hp1_linux_preview
ctest --test-dir out/hp1-workstation --no-tests=error -V -R '^hp1_preview_package$'
~/.local/bin/game-headless -- ctest --test-dir out/hp1-client --no-tests=error -V -R '^hp1_preview_launch$'
~/.local/bin/game-headless -- ctest --test-dir out/hp1-client --no-tests=error -V -R '^hp1_data_admission$'
~/.local/bin/game-headless -- ctest --test-dir out/hp1-client --no-tests=error -V -R '^hp1_save_isolation$'
~/.local/bin/game-headless -- ctest --test-dir out/hp1-client --no-tests=error -V -R '^hp1_save_roundtrip$'
~/.local/bin/game-headless -- ctest --test-dir out/hp1-client --no-tests=error -V -R '^hp1_live_audio$'
~/.local/bin/game-headless -- ctest --test-dir out/hp1-compat --no-tests=error -V -R '^hp1_match_outcome$'
```

## Save recovery and HP2 collision controls on Kuznya

Linux x86-64, data-none. Eight save and load controls passed. The
recovery fixtures include preserving a usable backup, a missing
primary file, a truncated or empty file, two unusable copies and
validation of damaged saves. No new Windows save was available.

| CTest | Seconds |
| --- | ---: |
| save_slot_recovery_contracts | 60.58 |
| save_completion_contracts | 0.28 |
| save_notification_contracts | 0.24 |
| actor_save_game_exists | 158.22 |
| load_map_clock_contracts | 0.23 |
| content_save_profile_contracts | 0.13 |
| content_saved_package_admission_contracts | 0.11 |
| save_format_contract | 0.09 |
| engine_physic_walk_contracts | 1.55 |
| engine_actcol_contracts | 0.22 |
| pawn_native_ai_owner_contracts | 0.22 |

engine_world_collision_contracts failed after 4.88 s. Stripping
only the CTest number prefix, the four skeletal_scene mismatch
counts and 104 values matched the earlier untouched 1f8aa95 result
byte for byte. The 108 lines still hash to
52d820c8a50e84ef0069d823abd7b4473d76edc0489c27862b7d97171d62fa4d.
The collision test remains failed.

The original logs are under out/hp1-workstation/Testing/HP2/plan-baseline/Artifacts
with suffixes -save-hp2-01.log and -wphysics-01.log. Use each name
separately in the configured tree.

```sh
export CARGO_PROFILE_TEST_DEBUG=0 CARGO_BUILD_JOBS=3
ctest --test-dir out/hp1-workstation --no-tests=error -V -R '^save_slot_recovery_contracts$'
ctest --test-dir out/hp1-workstation --no-tests=error -V -R '^engine_world_collision_contracts$'
```

## HP2 interpreter compatibility checks on Kuznya

The same data-none build passed the 34 named controls below. Each
test ran independently. These cover input, settings, audio, file and
network events, iterators, rendering commands, script calls and paths.
The tests use synthetic inputs. HP2 retail gameplay remains untested.

| CTest | Rust cases passed | Seconds |
| --- | ---: | ---: |
| input_binding_foundation | 12 | 0.18 |
| input_binding_analysis | 5 | 0.17 |
| input_binding_config | 4 | 0.18 |
| actor_audio_contracts | 10 | 0.18 |
| actor_audio_vm_native_owner_contracts | 1 | 0.26 |
| actor_file_contracts | 2 | 0.16 |
| actor_file_vm_native_owner_contracts | 4 | 0.30 |
| actor_file_transfer_owner_contracts | 2 | 0.27 |
| actor_spawn_contracts | 3 | 0.17 |
| actor_iterator_contracts | 11 | 0.16 |
| actor_iterator_owner_contracts | 2 | 0.27 |
| actor_process_state_contracts | 9 | 0.16 |
| actor_remote_function_contracts | 11 | 0.17 |
| actor_script_vm_native_owner_contracts | 3 | 0.25 |
| console_vm_native_owner_contracts | 1 | 0.27 |
| scripted_texture_vm_native_owner_contracts | 1 | 0.22 |
| pawn_path_vm_native_owner_contracts | 2 | 0.23 |
| pawn_reach_owner_contracts | 1 | 0.23 |
| engine_settings_launcher_parity | 4 | 0.20 |
| engine_settings_config | 6 | 0.21 |
| engine_settings_policy | 4 | 0.19 |
| paused_mouse_history_contract | 1 | 0.19 |
| font_owner_contracts | 1 | 0.46 |
| actor_iterator_unaligned_out_contracts | 1 | 0.18 |
| actor_color_contracts | 2 | 0.18 |
| actor_unactor_contracts | 26 | 0.23 |
| decal_contracts | 12 | 0.18 |
| decal_vm_native_owner_contracts | 1 | 0.27 |
| stat_log_vm_native_owner_contracts | 2 | 0.26 |
| editor_transaction_owner_contracts | 1 | 0.45 |
| path_scout_contracts | 13 | 0.19 |
| path_creation_contracts | 10 | 0.18 |
| path_maintenance_contracts | 9 | 0.18 |
| path_build_contracts | 4 | 0.18 |

Logs use the suffix -interop-01.log in the same directory as the save
recovery checks. Use each name in turn with the same environment.

```sh
ctest --test-dir out/hp1-workstation --no-tests=error -V -R '^input_binding_foundation$'
```

## First forest book from New Game

From the two chase saves, hp1_campaign_chain passed the conversation,
all six positions at the gate and travel to Lev2_Fire2. Both builds
then fired four extra untargeted spells. Harry reached the first book
but the test rejected the attack sequence. The NVIDIA and Intel runs
stopped in 211.71 and 213.67 s. The data-only hp1_chain_compare test
passed through the entrance with 48 matching files in 2.49 s.

Moving the confirmation click 20 steps earlier restored the initial
crab attack but the resulting slot contained 57 active trails instead
of 50. Other approaches took the hit early or suffered a second hit
while recovering. Moving the click 11 steps earlier, delaying the
second cast by six steps and taking two running jumps restored the
14 attacks in order. The test also checks heights of 611 and 613 on
the jumps. All the existing checks on the log, crab, mounts, heights,
hit, recovery, book timing and final position remain in place. Both
players produced the same book as the separate replay. All 50 live
trail actors, and no expired ones, were serialized.

After reload Harry was one unit off on each horizontal axis. The
bridge replay hit all six targets but missed the last bank. The
NVIDIA and Intel runs stopped after 165.88 and 167.60 s with 8,753
draws instead of 8,754. The comparison through this first version of
the book passed in 2.81 s. It remained separate from the subsequent
attempts starting at the forest entrance.

## Both forest books from New Game

Two short steering inputs on the approach to the first book put
Harry at the expected coordinates on reload. Another two before the
first tree and the climb restored the bridge crossing. The replay
keeps the same six targeting checks, three Doxie sequences, five tree
angle samples, four mount states, 16 positions and both book lifetimes.
From the two verified forest entrances, both runs produced exactly
the same pairs of files as independent replays of each segment.

The original exit inputs cleared all eight targets, reached the far
bank and stunned the snail. A one-unit horizontal error at the jump
and a late turn near the gate showed up in a separate replay. The
gate transition never began. The chain reported 8,453 of 8,458 draws
in startup-9_289wzm and startup-c_fn8a6_, after 252.65 s and 257.12 s.
The named hp1_chain_compare passed the 52 files through the second
book in 4.68 s. Logs are in out/hp1-route and out/hp1-preview under
Testing/HP2/plan-baseline/Artifacts. Look for 2ccc8c57-18 and
fe6a1cd8-intel-09.

## Forest exit on both builds

Steering while running kept the position on the approach to the
rotated trunk. Turning for two fewer steps and following the edge of
the valley brought Harry through the gate. In exploratory replays,
it was possible to reach the same map but miss the introduction by
several steps. The test continues to require both characters in the
correct states on all four arrival samples. It also checks the bush
lifetimes, trunk and switch angles, both plant recoveries, five hits,
the stunned snail, all 12 positions and the gate angle.

Both runs passed the exit from their own second forest books. The
comparison mode of Tests/Hp1Chain.py read both histories through the
cave entrance while the runs continued. All 54 files in the 27 pairs
matched byte for byte. An independent 60 Hz replay also produced the
same 5,341,369-byte world and 28-byte slot metadata. Their hashes are
916a3e3b79f5d40d972b870864ffcc3ce27130edae65b5aa2531d397fb1be432
and 860354e8b38d6e2b5db45bbf6fa108100ac0913240ca371f1accf9f64dfbb3ad.
This is consistency between Linux builds. Windows saves remain untested.

See the campaign logs with 2ccc8c57-19 and fe6a1cd8-intel-10 in the
two builds, plus the comparison report in the primary build under
Testing/HP2/hp1_chain_compare/Artifacts. Use a separate display
wrapper for each game invocation. Set the receipt paths to the matching
stage in each build for a comparison, or to the two preceding books
before continuing. Configure only when the corresponding test is idle.

```sh
cmake -S . -B out/hp1-route -DHP1_TEST_CHAIN_CHECKPOINT="$primary" \
  -DHP1_TEST_PEER_CHAIN="$peer" -DHP1_TEST_PEER_PLAYER="$peer_player"
ctest --test-dir out/hp1-route --no-tests=error -V -R '^hp1_chain_compare$'
cmake -S . -B out/hp1-preview -DHP1_TEST_CHAIN_CHECKPOINT="$peer"
~/.local/bin/game-headless -- ctest --test-dir out/hp1-route --no-tests=error -V -R '^hp1_campaign_chain$'
~/.local/bin/game-headless -- ctest --test-dir out/hp1-preview --no-tests=error -V -R '^hp1_campaign_chain$'
```

## Switching between occupied slots

Linux x86-64, hp1-reference. The new hp1_slot_switch uses the regular
SAVEGAME and LOADGAME bindings in the broom lesson. The first attempt
saved both states during the introduction. Harry was stationary in
both, and the position guard failed in 16.50 s. Loading the first save
gave control back and produced a moving save in slot 5. The next test
failed in 34.46 s at 119 draws versus an initial estimate of 120.
The second load used one more simulation step before the command ran.
The test now checks slot 5 at steps 41 and 75, slot 1 at 76 and 105,
and exactly 119 draws. The first session takes 162 draws for 155 ticks.

The initial in-flight restore check failed on velocity in 35.18 s.
The independent package reader found all three components in the
saved pawn. The script resets roll from 2062 to zero during Game.Login.
That event preserves the velocity, which the following Possess event
resets to zero. This explains why the first visible frame differed
from the serialized pawn. The reference trace now observes the values
on both sides of login, after possession and after PostLogin. No
movement or save behavior changed. HP2 does not enable the trace.

Both runs used private directories under out/hp1-client. The diagnostic
player d82add83 recorded velocity on both sides of login, using the
two files from the failed case. The second instrumented build confirmed
the reset when the pawn took control. The original three failures are
in hp1_slot_switch-us-disc-b636a29f-01.log through -03.log. The diagnostic
logs are slot-velocity-inspect-d82add83.log and
slot-velocity-inspect-0e68a061.log.

With bin/hp1 0e68a061, the full hp1_slot_switch passed in 33.04 s
using the 269-file tree. The test writes slot 1, loads it, flies and
writes slot 5. A fresh process loads 5 and then 1. Both snapshots must
have the correct package identities, positions, rotations and velocities.
The three saved velocity components are compared bit for bit through
login. The test checks the 516 restored actors in each slot, continued
flight after each load and byte-for-byte preservation of the two saves.

The two private glibc 2.35 builds took 48.62 s and 51.69 s. Both passed
hp1_preview_package, in 2.24 and 1.91 s. The latter archive and binary
are identified below.

```text
167acc3a2fc40b9153db4eda0b00122c3d85c31254eeda5436799c2b3b61cf16  hp1-linux-x86_64-preview-167acc3a2fc40b91.tar.gz
0e68a061131361ab1c082e8ec4cea49f2089a87b715281177f6509d644406260  bin/hp1
```

The packaged player also passed hp1_preview_launch (22.79 s),
hp1_save_roundtrip (27.64 s), hp1_save_timing (26.80 s) and
hp1_save_isolation (20.38 s). The timing check here compares the
restored world at 30, 60 and 240 Hz. A separate byte comparison of the
three saves found a difference of 58 bytes in the level model at 240 Hz.
The files at 30 and 60 Hz were identical.

With the Ubuntu 22.04 libraries and the full developer data tree, the
same binary passed hp1_save_timing (28.79 s), hp1_slot_metadata
(43.27 s), hp1_slot_palette (31.69 s), hp1_slot_switch (35.87 s) and
hp1_savepoint (104.54 s). The HP2 controls spawn_owner (13.22 s),
actor_spawn_contracts (11.85 s) and object_lifecycle_contracts (0.13 s)
passed. These controls run without HP2 game data.

See the us-disc-167acc3a-01 and jammy-0e68a061-01 logs in the two
builds and the vel-01 logs under out/hp1-workstation. Each build
keeps its logs in Testing/HP2/plan-baseline/Artifacts. Run each named
test separately, for example

```sh
~/.local/bin/game-headless -- ctest --test-dir out/hp1-client --no-tests=error -V -R '^hp1_slot_switch$'
~/.local/bin/game-headless -- ctest --test-dir out/hp1-compat --no-tests=error -V -R '^hp1_savepoint$'
ctest --test-dir out/hp1-workstation --no-tests=error -V -R '^spawn_owner$'
```

## First Fire Seeds books from New Game

The two builds continued through the cave introduction, the two
Doxies, the snail and the waterfall approach. Both passed the first
and second cave books, including 20 positions on the first leg,
the river gate, rotating bridge and 18 more positions. The three
boulders, first harvest, Doxie, seed count and creation of the third
book all succeeded on the following leg. The gate was late. At step
5,296 its height was 49.348 instead of 74. At 5,345 it was 156.648
instead of 188. Both campaign tests rejected the result. The NVIDIA
run stopped after 447.37 s in startup-kvm0jkru and the Intel run
after 432.02 s in startup-pnxlbvqi. hp1_chain_compare passed through
the second cave book, comparing 58 files in 2.66 s.

The two heights put the 120-step gate motion at steps 22 and 71.
The expected values correspond to steps 36 and 85. Taking the
last seed 14 steps earlier and waiting the same amount afterward
produced heights of 74.336 and 187.705. A separate replay only
13 steps earlier gave 72.295 and 185.664. The route now also checks
the third pickup while the seed is rising at step 5,194.

Both builds accepted the third book with the new inputs and three
seeds in the save. The named hp1_chain_compare passed through 30
receipts per build in 2.76 s. All 60 files matched, including the
5,365,820-byte world and 28-byte slot record at the third book.

The next leg failed after 231.33 s on NVIDIA (startup-8jz6qrbr) and
234.84 s on Intel (startup-une3d102). Each drew 15,230 of 15,231
expected frames. All scheduled player positions through the jump
at step 8,473 matched. The third seed on the second ledge was still
there at 6,624 and one more remained in the high room. Harry landed
below the fourth book. Neither run wrote the expected save.

See hp1_campaign_chain-2ccc8c57-20.log in out/hp1-route and
hp1_campaign_chain-fe6a1cd8-intel-11.log in out/hp1-preview under
Testing/HP2/plan-baseline/Artifacts. Use the commands in
[the forest exit results](#forest-exit-on-both-builds) with
checkpoint-_we6qxwl and checkpoint-42rr312s for the comparison.
The preceding pair is checkpoint-t_x49118 and checkpoint-f7d6xbrb.

## Identical broom saves across seven render rates

The earlier save test compared actors at steps 180, 282, 284 and
374. On the 0e68a061 packaged Linux player those comparisons passed
at 30, 60 and 240 Hz. Save0.usa still differed at 240 Hz. An
independent reader used the export table and the model's serialized
vectors, points and 1,365 BSP nodes to locate every differing byte.
All changes were in the two visibility bits that scene_pipeline writes
while rendering. Other bits in those same bytes were identical.

The first extension to seven rates sampled a step too late twice at
144 Hz. It failed on actor state in 41.88 s. The scheduler advances at
the start of an interval, so the test now uses the last draw in that
interval and checks the inverse mapping. This preserves the original
checkpoints. On the same unchanged binary, all 516 actors matched at
all four steps at every rate. The new file comparison failed in
71.31 s.

| Hz | Bytes differing from the old 60 Hz save | Nodes with at least one visibility bit set |
| ---: | ---: | ---: |
| 30 | 0 | 651 |
| 60 | 0 | 651 |
| 90 | 34 | 659 |
| 120 | 47 | 671 |
| 144 | 70 | 666 |
| 165 | 48 | 663 |
| 240 | 58 | 669 |

For a persistent save by the HP1 owner, model_struct_archive now
writes a local copy of the flag byte with PolyOccluded and BoxOccluded
cleared. The live node, load policy, transaction archives and HP2 saves
keep their existing behavior. The test compares the actual files
without transforming them.

The private glibc 2.35 package built in 53.74 s. hp1_preview_package
passed in 1.52 s. On the new binary, hp1_save_timing passed with
the 269-file US disc tree in 68.39 s and with the Ubuntu 22.04
libraries and 297-file developer tree in 71.57 s. All fourteen saves
were identical. Each contained exactly the 1,332,988 bytes predicted by
clearing only those two bits in the old saves. The SHA-256 values are

```text
3032d62dce376b7195ddfc0ed364944fad17512816d603d4deb38eb2b0b78752  hp1-linux-x86_64-preview-3032d62dce376b71.tar.gz
be7a9e543e388c094b48a3cef0572bae20d8afd56c1e709b1abe8940b7c6c4db  bin/hp1
07d090a48b8c7b493deaa981306b512e0b526d9556aa7610d65fe6ed882c1ad6  Save0.usa
```

The new Linux player loaded the old 240 Hz world, and the previous
player loaded the new 60 Hz world. Each direction used Hp1Menu.cold_load
in four fresh processes, including three negative cases with a valid
backup beside the bad slot. The original saves remained intact. Windows
save compatibility remains open.

The full HP2 model_owner test failed after 34.83 s. Its package
reload requires prototype System/Core.u and System/Engine.u, which
are absent here. Its shutdown test passed. A separate data-none test
initially aborted after 1.91 s when the fixture assumed a non-null
object for an empty surface reference. The test mapping now maps
index zero to null in both directions. model_node_flag_contracts passed
in 1.37 s. A persistent HP2 archive preserved all 256 combinations in
the live model and cleared exactly IsNew, IsFront and IsBack on load.
The full prototype test remains required.

The package also passed hp1_preview_launch (23.50 s),
hp1_save_isolation (20.63 s), hp1_savepoint (110.17 s), hp1_challenge_save (220.94 s),
hp1_slot_switch (35.29 s) and hp1_save_roundtrip (31.80 s).
With Ubuntu 22.04 libraries, hp1_slot_switch (35.10 s),
hp1_save_roundtrip (32.82 s) and hp1_mover_resume (70.30 s) passed.

See the us-disc-167acc3a-02 and -03 logs in out/hp1-client for the
two failures. The passing runs have suffixes us-disc-3032d62d-01 and
jammy-be7a9e54-01 in out/hp1-client and out/hp1-compat. In
out/hp1-workstation see the bsp-01, bsp-02, bsp-diagnosis-03 and
upgrade-saves-01 logs. All three builds keep these logs under
Testing/HP2/plan-baseline/Artifacts. Reconfigure the selected builds
with the corresponding players before testing.

```sh
~/.local/bin/game-headless -- ctest --test-dir out/hp1-client --no-tests=error -V -R '^hp1_save_timing$'
~/.local/bin/game-headless -- ctest --test-dir out/hp1-compat --no-tests=error -V -R '^hp1_save_timing$'
export CARGO_PROFILE_TEST_DEBUG=0 CARGO_BUILD_JOBS=3
ctest --test-dir out/hp1-workstation --no-tests=error -V -R '^model_node_flag_contracts$'
ctest --test-dir out/hp1-workstation --no-tests=error -V -R '^model_owner$'
```

## Fourth and fifth cave books on both builds

The first discrepancy on the fourth book route was a seed that landed
at (5521, -3254, 102). By step 6,624 Harry had stopped at
(5407, -3283, 141). Walking farther rescued the seed but missed
the jump back. Casting four steps earlier took the third seed but
left the first pickup late. Moving that cast forward by one step
and casting at the high plant five steps earlier yielded all nine
pickups on schedule. The two waits after casting increased by the
same amounts. No movement, spell duration or expected result changed.

At 60 Hz both hp1_campaign_chain runs now pass all the pickups, the
boulder, the two door positions, the crab encounter and the jump to the
book. Harry held 12 seeds at the fourth book and 15 at the fifth.
The following table gives the world sizes in bytes. Each pair of
28-byte metadata files matched as well.

| Book | NVIDIA on 2ccc8c57 | Intel on fe6a1cd8 | World | Matching files from New Game |
| --- | --- | --- | ---: | ---: |
| Fourth | checkpoint-_e7s7twe | checkpoint-gd5xsxw_ | 5,351,074 | 62 |
| Fifth | checkpoint-ha7dwil0 | checkpoint-_5rkfrps | 5,342,055 | 64 |

The counters come from Tests/Hp1Chain.py --compare-saves during
the longer runs. See compare-fire-seeds-01.log and compare-fifth-01.log
in out/hp1-workstation/Testing/HP2/plan-baseline/Artifacts. See also
hp1_campaign_chain-2ccc8c57-21.log under out/hp1-route and
hp1_campaign_chain-fe6a1cd8-intel-12.log under out/hp1-preview.
The inputs came from 30 Hz exploratory runs with the same 60 Hz
simulation. The campaign tests loaded the actual third book from
each [linked run](#first-fire-seeds-books-from-new-game).

The named hp1_chain_compare passed through the fifth book in 3.49 s.
Both runs later loaded the Quidditch map. Neither earned the next
checkpoint. Both missed a seed on the island and saw one untargeted
cast before the final plant and three after the boulder instead of
three and one. The first unexpected player position came at step
7,862. Harry crossed the crab at (11276, 407, 74) instead of
(11273, 429, 74). The comparison failed at the spell sequence
in startup-5ywj9nrl after 414.41 s and startup-ixk9ny2n after
424.41 s. The runs retain all the earlier receipts.

## Independent audit of the English runtime

The first [disc installation](#preparing-the-us-runtime-from-disc)
failed hp1_loader_manifest with a reference from a different input tree.
The 297-file developer reference remains intact. For a new build in
out/hp1-retail the Python reference reader audited the 269-file
installation independently. The initial reconciliation omitted five
bitmap records from the texture family. Those five records account
for 182,400 bytes. Accounting for every omitted file by digest, size
and family recovered the full original census. All fields for 242
packages, 25 English localization files and two configuration files
matched. Both stored developer audits still have SHA-256 prefix
d7ac5b6f91d4. The new runtime audit has prefix 5fb8af0f4755 and applies
only to this installation. No game data or audit files are distributed.

The following tests ran individually. See initial-audit-acceptance.md,
accept-01.log, accept-02.log, the three disc-audit-01 test logs and
hp1_data_admission-be7a9e54-01.log under
out/hp1-retail/Testing/HP2/plan-baseline/Artifacts. The data-only
sequence stopped before launching the player. The separate admission
test ran through the display wrapper.

| Test | Seconds | Result |
| --- | ---: | --- |
| hp1_package_manifest | 1.14 | Passed |
| hp1_loader_manifest | 7.67 | Passed |
| hp1_rust_package_audit | 21.69 | Passed |
| hp1_data_admission | 0.12 | Passed |

```sh
ctest --test-dir out/hp1-retail --no-tests=error -V -R '^hp1_package_manifest$'
ctest --test-dir out/hp1-retail --no-tests=error -V -R '^hp1_loader_manifest$'
ctest --test-dir out/hp1-retail --no-tests=error -V -R '^hp1_rust_package_audit$'
~/.local/bin/game-headless -- ctest --test-dir out/hp1-retail --no-tests=error -V -R '^hp1_data_admission$'
```

## Broom lesson across both campaigns and twelve display cases

On Kuznya the NVIDIA player 2ccc8c57 used its fifth linked New Game
save, checkpoint-7gbk7lk3 in out/hp1-route, for both comparisons. Each
case ran the whole broom lesson with the same 60 Hz input and 14,600
simulation steps. At 21 aligned steps the actor, audio, animation and
camera records agreed. The random generator seed, first 400 outputs
and count of 7,458,300 calls also matched.

The aspect test passed at widths of 640, 1120, 854, 768 and 1706 with
a height of 480 in 750.44 s. The timing test at 640×480 passed in
1,644.52 s. Each rate supplied 12 aligned images. The largest mean
channel difference against the 60 Hz reference was 0.216 on an 8-bit
scale. The limit remains 1.0. These are fixed-time comparisons.

| Render rate in Hz | 30 | 60 | 90 | 120 | 144 | 165 | 240 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Maximum mean channel difference | 0 | 0 | 0.027 | 0.213 | 0.041 | 0.041 | 0.216 |

A separate byte comparison included all twelve results plus the sixth
save from each running campaign, checkpoint-durk5hiy on 2ccc8c57 and
checkpoint-xzd9jkg1 on fe6a1cd8. All 14 worlds were 3,174,817 bytes
with SHA-256 prefix 1d5fbadb4444. All 14 metadata files were 26 bytes
with prefix 79e207de90b8. Each file had a distinct inode.

The two reports are broom-aspect.json and broom-timing.json under
the respective test artifacts in out/hp1-route/Testing/HP2. See
hp1_chain_broom_aspect-2ccc8c57-aspect-01.log and
hp1_chain_broom_timing-2ccc8c57-timing-01.log in plan-baseline/Artifacts.
The independent comparison is in broom-bytes-01.log under the
workstation build. Configure HP1_TEST_BROOM_CHAIN with the local
broom_school receipt and HP1_TEST_HIGH_REFRESH=ON.

```sh
~/.local/bin/game-headless -- ctest --test-dir out/hp1-route --no-tests=error -V -R '^hp1_chain_broom_aspect$'
~/.local/bin/game-headless -- ctest --test-dir out/hp1-route --no-tests=error -V -R '^hp1_chain_broom_timing$'
```

## From the fifth cave book to the match on both builds

Both New Game histories now have **33 matching saves**. The US player
2ccc8c57 on NVIDIA and the Arch preview fe6a1cd8 on Intel resumed their
own fifth cave books, collected the final six seeds and reached
Lev2_Quid1. The game wrote a 908,462-byte world with SHA-256 prefix
d98f678c3b71 and a 28-byte record with prefix 0f7e6091e0c7. Both
slots have 155 house points. The independent comparison verified
66 files from New Game through checkpoint-ufyyotxp and
checkpoint-5zh_pm6e, including the complete predecessor histories.

After the [first missed pickup](#fourth-and-fifth-cave-books-on-both-builds),
starting the island cast three steps earlier worked for the pickups but
one seed had already landed at the flight check. Holding the button for
two more steps and adding one step to the wait preserved the three
flying seeds at 3,074 and all four pickup checks. At the crab the
second hit comes twelve steps later. Steering while running around the
overturned crab put Harry in position for the climb. The overall
route length and all of Harry's spell targets, sampled positions and
states, item counts, platforms, doors and cutscene checks stayed fixed.

The first full attempts on that line reached the match but failed
the climb check at 8,191 after 198.72 s and 204.55 s. The 30 Hz probe
had sampled step 8,190. The following step in startup-pdx7i9eb was
(11587, 454, 52), above the required (11587, 453, 52) on the Y axis.
Two small horizontal mouse corrections gave Y 453.489 at the required
step in startup-_xijp_aw. Both runs stopped at the cast log
after 203.49 s and 208.97 s. Separate inspection of the recorded
samples confirmed the required positions and pickups. The crab launched three shots on the return instead of
the four seen with the first steering inputs.

The final route draws five shots before the last plant and three
after the boulder. The older straight jump drew three and one.
Tests/Hp1CaveReturn.py requires the exact new 18-entry cast sequence.
It also checks the crab's state at seven more steps, the identities,
flight states and rounded three-dimensional positions of all eight
projectiles, and two empty intervals. The tests reached the match
in startup-4gzg9k48 and startup-lnjad6as with 21,739 offscreen draws.
The rejected attempts did not contribute receipts.

Both runs then reached GameCatch at the expected player and Snitch
positions at 4,991. The catch key at 7,154 on the input timeline missed.
The next map never loaded and both runs stopped at 13,155 of the
13,157 required draws. The last verified save is the match entrance.

See hp1_campaign_chain-2ccc8c57-22.log through -24.log in
out/hp1-route and hp1_campaign_chain-fe6a1cd8-intel-13.log through
-15.log in out/hp1-preview, under Testing/HP2/plan-baseline/Artifacts.
The data-only comparison during the runs used Tests/Hp1Chain.py
--compare-saves. See compare-cave-return-01.log in the workstation tree
and comparison-13a2ebe85466-8297fac930bb.txt under the route build's
hp1_chain_compare/Artifacts. Each campaign invocation used its own
HP1_TEST_CHAIN_CHECKPOINT and data-hp1 profile.

```sh
~/.local/bin/game-headless -- ctest --test-dir out/hp1-route --no-tests=error -V -R '^hp1_campaign_chain$'
HP1_DRIVER=intel ~/.local/bin/game-headless -- ctest --test-dir out/hp1-preview --no-tests=error -V -R '^hp1_campaign_chain$'
```

### Recovery without a selected menu slot

A separate diagnostic went straight to a level and used a custom
LOADGAME 0 binding. With no menu selection a fall requests the
standalone slot 99, which was absent in classnext699. The player
rejected the missing file. In classnext723 the same diagnostic
saved a real slot 99 before the fall. The restart succeeded, and
the probe missed six progress draws from the second load. In
classnext725 with both loads counted, the player died at frame 610
and was walking again by frame 700. Location and facing in Save99
matched the pre-fall sample exactly. A fall after title selection in
classnext683 reloaded slot 0. These were separate probes with player
4e00f899 in the managed hp1_campaign artifacts.

## Per-user installation from the packaged launcher

Build/package_hp1.py now includes a Bash launcher that can install
the mounted US English game, verify it and run it without repeating
the directory argument. Its data path follows the Linux player. The
installer and the player keep the retail tree separate from User.
The explicit directory form also works. These commands use the
private interpreter preview and a disc directory supplied by the user.

```sh
./play --install-data "$disc"
./play --check-data
./play -window
```

The archive with SHA-256 prefix 46dad18634156d3d contains the same
be7a9e54 player as 3032d62dce376b71. The existing release build was
reused. All 16 archive entries passed the allowlist and byte-identical
repack. The highest numeric glibc requirement remains 2.35. The
hp1_preview_package test passed in 2.41 s. The initial explicit-path
hp1_preview_launch passed in 25.19 s and the expanded check in 23.08 s.

Tests/Hp1PreviewLaunch.py checks the archive, extracted launcher,
player and bundled Python tool before testing. The new
hp1_preview_install test uses a symlink and a private data home with
spaces. It checked guidance for invalid arguments, refused to verify
a missing tree without creating a profile, copied all 269 files,
compared their manifest with the independent reference, rejected
a second installation and verified the data. The game launched with
no data argument, rendered 180 frames offscreen and created its own
configuration and save directory. The first check passed in 27.69 s.
Adding a second check of the installed files after the game exited
passed in 27.37 s.

See out/hp1-retail/Testing/HP2/plan-baseline/Artifacts, logs ending
in 46dad186-01.log and 46dad186-02.log. For this Linux x86-64 build
use the [glibc 2.35 setup](#linux-preview-with-glibc-235) and set
HP1_TEST_DISC_ROOT to the private disc directory as well as
HP1_PREVIEW_ARCHIVE, HP1_REFERENCE_PLAYER and HP1_TEST_DATA_ROOT.

```sh
cmake --build out/hp1-workstation --target hp1_linux_preview
ctest --test-dir out/hp1-retail --no-tests=error -V -R '^hp1_preview_package$'
~/.local/bin/game-headless -- ctest --test-dir out/hp1-retail --no-tests=error -V -R '^hp1_preview_launch$'
~/.local/bin/game-headless -- ctest --test-dir out/hp1-retail --no-tests=error -V -R '^hp1_preview_install$'
```

## Live flight and dungeon movement under load

The Linux interpreter preview be7a9e54 ran on the Quadro T1000
in a 3840×2160 Gamescope session at a virtual 240 Hz. Other campaign
runs shared the host. Both tests used the independently prepared US
runtime. They exercised real-time callbacks, movement, configured
presentation mode and 60 Hz simulation. These short samples describe
this workload. They do not measure physical scanout.

Tests/Hp1Display.py adds a moving Quid_HuffleA opening alongside
Lev3_DungeonB. An initial Lev_Tut2 probe stayed still in the intro.
The new test requires the opening flight state, a broom animation
and movement. It keeps the dungeon test's level-clock checks,
including the two-step drift bound. The 12 flight cases passed in
120.98 s. The 11 dungeon cases passed in 86.39 s.

At 1920×1080 with a 240 FPS limit the dungeon averaged 239.95 FPS and
the flight averaged 97.48 FPS. The flight's median GPU interval was
2.30 ms. The longer callback intervals warrant investigation of CPU
work and transfers. The table shows callback rates, frame intervals,
the median measured GPU interval and maximum level-clock drift after
warm-up. Times are in milliseconds. Free uses Immediate presentation
with no rate limit. VSync uses Fifo with no software limit.

| Scene | Resolution | Limit | FPS | 1% low | Median | P99 | GPU | Drift |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Flight | 1920×1080 | 30 | 30.00 | 29.73 | 33.33 | 33.61 | 2.50 | 0.26 |
| Flight | 1920×1080 | 60 | 59.62 | 38.23 | 16.67 | 21.90 | 2.48 | 14.37 |
| Flight | 1920×1080 | 90 | 88.63 | 43.69 | 11.16 | 14.36 | 2.38 | 11.68 |
| Flight | 1920×1080 | 120 | 92.53 | 41.33 | 11.16 | 19.19 | 2.20 | 16.52 |
| Flight | 1920×1080 | 144 | 102.33 | 50.93 | 10.11 | 15.35 | 2.19 | 11.18 |
| Flight | 1920×1080 | 165 | 96.40 | 48.92 | 10.98 | 14.71 | 2.25 | 12.56 |
| Flight | 1920×1080 | 240 | 97.48 | 51.07 | 10.71 | 15.69 | 2.30 | 12.23 |
| Flight | 1920×1080 | Free | 114.91 | 70.99 | 9.02 | 12.13 | 2.43 | 13.17 |
| Flight | 1920×1080 | VSync | 116.23 | 70.22 | 8.82 | 12.19 | 2.37 | 10.32 |
| Flight | 2560×1440 | Free | 107.08 | 59.23 | 9.86 | 13.44 | 2.88 | 11.33 |
| Flight | 3840×2160 | Free | 92.90 | 63.73 | 11.57 | 13.96 | 5.18 | 15.16 |
| Flight | 2520×1080 | Free | 101.35 | 65.05 | 10.33 | 13.14 | 2.80 | 16.52 |
| Dungeon | 1920×1080 | 30 | 30.00 | 29.69 | 33.33 | 33.68 | 3.22 | 0.35 |
| Dungeon | 1920×1080 | 60 | 60.00 | 58.54 | 16.67 | 17.04 | 3.45 | 0.46 |
| Dungeon | 1920×1080 | 90 | 90.00 | 88.17 | 11.11 | 11.30 | 1.55 | 5.75 |
| Dungeon | 1920×1080 | 120 | 120.00 | 116.76 | 8.33 | 8.56 | 1.55 | 8.38 |
| Dungeon | 1920×1080 | 144 | 144.00 | 125.40 | 6.94 | 7.23 | 1.45 | 11.00 |
| Dungeon | 1920×1080 | 165 | 165.00 | 128.43 | 6.06 | 6.76 | 1.36 | 9.06 |
| Dungeon | 1920×1080 | 240 | 239.95 | 150.93 | 3.74 | 6.48 | 1.06 | 9.48 |
| Dungeon | 1920×1080 | Free | 258.36 | 136.10 | 3.42 | 6.60 | 1.02 | 14.62 |
| Dungeon | 1920×1080 | VSync | 238.61 | 132.39 | 3.73 | 6.74 | 1.06 | 8.24 |
| Dungeon | 2560×1440 | Free | 247.86 | 142.41 | 3.57 | 6.53 | 1.56 | 15.69 |
| Dungeon | 3840×2160 | Free | 220.54 | 128.14 | 3.94 | 7.17 | 3.27 | 8.88 |

Reports are realtime-quidditch.json and realtime.json in the two
test artifact directories under out/hp1-retail/Testing/HP2.
See hp1_realtime_quidditch-be7a9e54-nv-load-01.log and
hp1_realtime_gameplay-46dad186-nv-load-01.log in plan-baseline/Artifacts.
Use HP1_TEST_HIGH_REFRESH=ON and a working Vulkan display.

```sh
export GLIBC_TUNABLES=glibc.cpu.x86_rep_stosb_threshold=16777216:glibc.cpu.x86_rep_movsb_threshold=16777216
export HP1_SCOPE_DIR=out/hp1-retail HP1_SCREEN=3840x2160 HP1_DRIVER=nvidia HP1_SCOPE_NV_EGL=1 HP1_WINDOWED=1 HP1_DISPLAY_MODE=gamescope
~/.local/bin/game-headless -- ctest --test-dir out/hp1-retail --no-tests=error -V -R '^hp1_realtime_quidditch$'
~/.local/bin/game-headless -- ctest --test-dir out/hp1-retail --no-tests=error -V -R '^hp1_realtime_gameplay$'
```

## First match replay from the two linked saves

The count remains **33 of 73**. A private diagnostic pressed Jump
50 steps later and won the match. It changed the catch position.
A second approach paused for 20 more simulation steps at the title
before opening the occupied slot. It kept the original flight inputs
relative to the load, including the Jump step. Both players caught
the Snitch, finished the lap, loaded Lev3_Intro and wrote slot 0 with
155 points. The two 4,920,919-byte worlds matched byte for byte, as did
the two metadata files. Both drew 13,177 offscreen frames. Neither earned a
first_match receipt.

The title pause also changed the timing of the closing sequence.
The exact position check at step 6,656 rejected both runs. The
following table compares the recorded positions with the original
requirements. All sampled flight positions through 6,010 agreed.
The player was walking again at 8,935 and 11,028.

| Step after the menu offset | Expected | Observed |
| ---: | --- | --- |
| 6,656 | (755, 1419, 0) | (752, 1420, 0) |
| 7,144 | (-1412, -1183, 0) | (-1409, -1184, 0) |
| 7,558 | (-666, -728, -291) | (-618, -812, -292) |

This was an experiment in the private working tree. The linked runs
used the two receipts from the [cave exit](#from-the-fifth-cave-book-to-the-match-on-both-builds)
and the same individual hp1_campaign_chain commands. The failures took
142.60 s and 145.17 s. See hp1_campaign_chain-2ccc8c57-25.log in the
route build and hp1_campaign_chain-fe6a1cd8-intel-16.log in the preview
build under Testing/HP2/plan-baseline/Artifacts. The two replay directories
are startup-doo1zagl and startup-5nqfdva0. The timing probes were
classnext768, classnext770 and classnext771. The last probe recorded its
samples, then its local reporting helper failed on a Path argument.
Reading the stored report separately confirmed the catch.

## Texture upload experiment on Linux

Profiling Quid_HuffleA found a recurring 256×256 upload and a large
slowdown when the host used bulk memory copies. In a short diagnostic
with the glibc rep movsb threshold set to 4,096, staging narrow strips
of the same pixels cut median upload time from 21,461 to 636 µs for
single 262,144-byte updates. See flight-perf-05 and flight-perf-06
in out/hp1-display/Testing/HP2/plan-baseline/Artifacts. This is a
stress test. The normal live measurements are [reported separately](#live-flight-and-dungeon-movement-under-load).

The strip upload passed GPU readback on Intel and NVIDIA, including
all mip levels and repeated writes. A separate opaque filter passed
all six wgpu_mipmap_contracts checks. The combined candidate passed
hp1_texture_upload_gpu, hp1_draw_arena_gpu and hp1_deferred_scene_gpu
on NVIDIA. See the workstation logs ending in strip-01, strip-intel-01,
opaque-01 and mip-nv-01.

A private glibc 2.35 package containing d8a9258c passed the archive
test in 2.02 s. The same-adapter comparison with be7a9e54 failed in
26.20 s. All ten 960×720 flight captures matched. At 1680×720 the
frame hash differed at tick 90. Inspection of the ten saved pairs at
that width found 141 differing channel values within a 19×26 region
of that frame, with a maximum difference of two. The remaining state
fields matched. The test stopped before its dungeon comparison. The
cause is unresolved. The renderer experiment remains outside the
published source overlay.

See hp1_render_compare-d8a9258c-nvidia-01.log under
out/hp1-retail/Testing/HP2/plan-baseline/Artifacts and
tex-diff-d8a9258c-nv-01.log under the workstation artifacts.

## Renderer upload qualification and live performance (`d8a9258c`)

Two identical runs of the baseline player `be7a9e54` differed by 2–8 LSBs on
the same distant actor at 1680×720 ticks 58 and 90 because
`crates/hp2-engine/src/render_owner.rs::post_render` falls back to wall-clock
`unix_clock::seconds_slow()` for dynamic shape LOD adjustment whenever
`HP2_DETERMINISTIC_VERIFICATION=1` is unset. Updating `Tests/Hp1Display.py`
to set `HP2_DETERMINISTIC_VERIFICATION=1` and keep offline audio active during
`compare_rendering()` eliminated the wall-clock LOD drift.

With deterministic LOD enabled, 18/18 pairs comparing `be7a9e54` and `d8a9258c`
matched bit-for-bit across `Quid_HuffleA` (960×720, 1680×720) and
`Lev3_DungeonB` (1280×720). The official `hp1_render_compare` CTest passed
100% bit-exact on both GPUs in `out/hp1-retail`:

- NVIDIA Quadro T1000 Max-Q: `hp1_render_compare-d8a9258c-nvidia-02.log` (PASS, 40.06 s)
- Intel UHD Graphics (`HP1_DRIVER=intel`): `hp1_render_compare-d8a9258c-intel-01.log` (PASS, 51.66 s)

The glibc 2.35 preview candidate `d8a9258c` (archive `e42290e8`) passed all
30/30 retail CTests in `out/hp1-retail` against the 269-file English disc
installation (including `hp1_preview_install`, `hp1_preview_launch`,
`hp1_data_admission`, `hp1_desktop_sweep` across 41/41 maps, widescreen/aspect
tests, timing tests, and live benchmarks) plus all 5/5 Ubuntu 22.04 Jammy
glibc 2.35 runtime checks in `out/hp1-compat` (`hp1_data_admission`,
`hp1_smoke`, `hp1_menu_input`, `hp1_audio`, `hp1_save_roundtrip`; logs
`*-jammy-d8a9258c-01.log`), plus 29/29 CPU/engine/class-binding contracts in
`out/hp1-workstation`.

Uncontended live Quadro T1000 Max-Q frame pacing on `d8a9258c` (Gamescope,
without `GLIBC_TUNABLES` workaround; `hp1_realtime_quidditch-d8a9258c-nv-02.log`
and `hp1_realtime_gameplay-d8a9258c-nv-02.log`):

| Scene | Mode | Average FPS | 1% Low | Median Frame |
| --- | --- | ---: | ---: | ---: |
| `Quid_HuffleA` | 1080p @ 30–165 caps | 30.00–164.38 (locked) | — | — |
| `Quid_HuffleA` | 1080p @ 240 cap | 200.66 | 116.70 | 4.48 ms |
| `Quid_HuffleA` | 1080p uncapped | 200.57 | — | — |
| `Quid_HuffleA` | 1440p uncapped | 183.92 | — | — |
| `Quid_HuffleA` | 21:9 2520×1080 | 182.05 | — | — |
| `Quid_HuffleA` | 4K uncapped | 155.35 | 97.19 | — |
| `Lev3_DungeonB` | 1080p @ 240 cap | 240.00 (locked) | 234.44 | — |
| `Lev3_DungeonB` | 1080p uncapped | 504.49 | 273.91 | 1.80 ms |
| `Lev3_DungeonB` | 1440p uncapped | 483.26 | — | — |
| `Lev3_DungeonB` | 4K uncapped | 299.59 | 214.01 | 3.33 ms |

## Linked New Game chains through 70 of 73 saves (`potion_book`)

All three independent campaign chains — NVIDIA (`out/hp1-route`, `player-2ccc8c57`),
Intel (`out/hp1-preview`, `pack 868276dd`), and the 269-file English disc
installation (`out/hp1-client`, `staged 3032d62d`) — advanced continuously from
New Game through save **70 of 73** (`potion_book` in `Lev5_Final.unr`, reaching
29 of 30 campaign maps directly from New Game):

- NVIDIA (`out/hp1-route`): `checkpoint-btkbnuf3` (save 70 `potion_book`)
- Intel (`out/hp1-preview`): `checkpoint-dmuo8fq4` (save 70 `potion_book`)
- Disc installation (`out/hp1-client`): `checkpoint-p7bnrvf5` (save 70 `potion_book`)

Cross-GPU verification (`comparison-6b867cc80802-d5662b03f575.txt`) confirmed
**70 of 73 matching saves (140 files)** byte-for-byte identical between NVIDIA
and Intel from `opening` through `potion_book` (`Save0.usa` 2,278,735 bytes,
`d00f6138ac38...`).

Each linked-chain divergence investigated and resolved along saves 34–70 traced
to normal UnrealScript `FRand()` state differences (randomized commentator
voice clips/gaps in `Hp1CampaignMatch`, Quirrell praise clip duration in
`Hp1Lumos`, Peeves throw/station timing in `Hp1Gargoyles`, gnome cover timing
in `Hp1Bark`, troll projectile cadence in `Hp1Bathroom`, bludger pursuit in
`Hp1SecondMatch`, Filch caught voice clip in `Hp1Sneak`, Mrs. Norris patrol
cycle in `Hp1Return`, Fluffy's per-head 20 s / 9 s / 4 s sleep timers solved in
`L -> M -> R` order in `Hp1Fluffy`, extra Devil's Snare tentacle interceptions
in `Hp1Snare`, and `baseQHudGame` key bar overlap at step 2390 in `Hp1FlyKeys`)
or 1–8 unit rigid-position offsets (`Hp1Gargoyles`, `Hp1LumosExit`,
`Hp1Weights`), with every gameplay, combat, inventory, star, door, and save
contract preserved intact.

At this checkpoint, save 71 (`quirrell_book` via
`Hp1Final.potion_puzzle`) was next. The first shuffle placed
`MagicPotionBottle0` in the middle of the back row at `(-1039, 1753)`,
behind `DummyPotionBottle2` at `(-1041, 1846)`. Saves 71–73 and the
credits were the last segments left to link from New Game.

## New Game through the credits

Linux x86-64, `data-hp1`, Vulkan, shared reference interpreter. The three
resumed campaigns below completed the full ordered route. The check
validates the player, data manifest, predecessor digest and both slot
files at every stage back to a New Game with no predecessor. The
verification driver uses ordinary menu and gameplay inputs. It keeps
the death and recovery checks in the route.

| Build | GPU | Player | Manifest | Last campaign invocation | Result |
| --- | --- | --- | --- | --- | ---: |
| hp1-route | Quadro T1000 Max-Q | 2ccc8c57 | 45603978f395 | 2ccc8c57-41, from save 70 | 654.01 s |
| hp1-preview | Intel UHD Graphics | fe6a1cd8 | 45603978f395 | fe6a1cd8-intel-33, from save 71 | 553.66 s |
| hp1-client | Quadro T1000 Max-Q | be7a9e54 | d9580d052e05 | be7a9e54-18, from save 71 | 539.10 s |

The durations cover only the last invocation. Each complete campaign used
80 player launches through the office and one more for credits. Each
history spans 30 campaign maps. The separate 41-map presentation sweep
includes maps outside that route. The final campaign logs are in each
build's `Testing/HP2/plan-baseline/Artifacts/hp1_campaign_chain-<label>.log`.
Retained verification inputs and outputs are private.

| Build | 71 quirrell_book | 72 mirror_book | 73 office |
| --- | --- | --- | --- |
| hp1-route | `checkpoint-_xv3ivr_` | `checkpoint-q__446mg` | `checkpoint-_jrul5jc` |
| hp1-preview | `checkpoint-3yemqm57` | `checkpoint-d_bbxlr2` | `checkpoint-mpwn_g04` |
| hp1-client | `checkpoint-561w3tbf` | `checkpoint-9v092qwt` | `checkpoint-1ckj0oct` |

A separate read-only audit checked the successful segment log for every
receipt. It found the selected adapter on each launch, 974,743 offscreen
draws including credits per campaign and the exact on-disk slot pair for
all 73 receipts. The final office reload left both files intact. The
credits test sampled 19 frames, followed the opening line through its
scroll and restart, checked distinct text frames and verified the return
to the main menu. No save was written during the credits.

The 297-file NVIDIA and Intel builds produced **73 matching pairs**
of `Save0.usa` and `GameSaveInfo0`, totaling 240,665,782 bytes per
history. The two files were compared independently at each stop. A
second comparison with the registered `hp1_chain_compare` test took
4.03 seconds and reproduced the report exactly. Its name under
`Testing/HP2/hp1_chain_compare/Artifacts` is
`comparison-fa2984fb1b19-4b5828f94bcb.txt`, SHA-256
`9fcb932a8f2fb6dd3f8e1410c62f5717612194331d6228502d11525a0d664109`.
Keep the 269-file English installation separate. It has a different
manifest and its player includes the fix for render-dependent model flags.

### The last three saves

The linked slot starts with a different random sequence from the stand-alone
routes. The first failed potion replay (NVIDIA run 40) put the first
magic bottle behind a decoy. Both the Intel and English disc runs then
reached save 71 but failed the block chamber (runs 32 and 17). Those
failed logs remain with their respective builds. The fixes change menu
timing, movement and aim in the input replays. The engine, random stream,
slot bytes and retail packages were left alone.

* **71, quirrell_book.** Move right for the first two rounds, return to
  the center, then line up the fifth shot from farther right. Four vertical
  sweeps and one stationary cast lock onto the real bottle. The test now
  also checks all five actual impacts. An apparent lock followed by a
  collision with a decoy fails. The second book disappears at step 11410.
* **72, mirror_book.** Confirm the occupied slot ten ticks earlier, moving
  that wait to the other side of confirmation. Jump the four gaps, push
  both blocks to the required cells and climb to the upper ledge. The
  checks include 28 aiming positions, the complete target sequence,
  the final three mounts, recovery of three frogs and collection of the book at
  step 10681. Quirrell interrupts two casts after lock. The checks count
  the 26 releases separately from the 28 locks.
* **73, office.** Enter the Mirror phase 24 ticks earlier after the last
  column and adjust the running arcs between volleys. Verify four wobbling,
  falling and removed columns, then four flying tracking spells, five
  Mirror turns and four distinct hits. The linked fight reflects two
  spells on each return. The check rejects a missing pair even if stray
  reflections make up the total. The previous stand-alone route had
  seven reflections. Quirrell is dead at step 11472. Ten narration
  clips play before the office sequence. Slot zero has 49 beans, three
  stars, 277 points for both Harry and Gryffindor and all four ingredients.

### First campaign match

The linked NVIDIA test used the save at cave_return with TITLE_PAUSE
set to 20. Each case compared 26 checkpoints over 13,180 simulation
steps, 400 random samples and the final count of 11,365,807 random
calls. Both saved files matched across all eleven cases. At each render rate, 12
aligned 4:3 captures stayed within the allowed mean absolute channel
difference of 1. The largest was 0.5541.

* 640 by 480 at 30, 60, 90, 120, 144, 165 and 240 render frames per second.
* 768, 854, 1120 and 1706 by 480 at 60 render frames per second.

The test took 1999.30 seconds. The private report is
`hp1_chain_match_timing/Artifacts/campaign-timing.json` under the route
build's `Testing/HP2` directory. Its SHA-256 starts with `47c1f0a2a7bf`.
These are fixed replay rates. See the separate live measurements above
for real frame pacing.

### Uninterrupted ending on the installed game

The 269-file disc client also passed `hp1_campaign_ending` from the new
Mirror receipt in **324.16 seconds**. This separate run stayed in one
player process from the last book through the return to the title,
including all ten story clips, the office autosave and the entire credits
scroll. It recorded 42,437 offscreen draws and 21,234,102 nonzero audio
frames. Both files of the final slot matched the linked campaign exactly.

The first attempt ended with SIGTERM before CTest produced a result.
Its 7,839 logged map, sound, targeting, impact and Mirror events matched
the beginning of the successful office replay. The cause of the signal
is unknown. The second run used the same inputs and assertions, with the
NVIDIA display sweep finished first. Both logs are retained in the client
build as `hp1_campaign_ending-be7a9e54-uninterrupted-01.log` and
`hp1_campaign_ending-be7a9e54-uninterrupted-02.log`.

### Reproducing the campaign checks

Use an isolated configured build for each player and retail root.
For a new campaign leave the chain checkpoint empty. To resume after
an interruption, set it to the last verified receipt in that same build
and keep its entire history. A new player needs a new campaign. Use
the host display wrapper once around each graphical CTest on headless
systems. The following example uses the Kuznya wrapper.

```sh
cmake -S . -B "$b" -DHP1_TEST_CHAIN_CHECKPOINT="${chain_receipt:-}"
~/.local/bin/game-headless -- ctest --test-dir "$b" --no-tests=error -V -R '^hp1_campaign_chain$'
cmake -S . -B "$b" -DHP1_TEST_ENDING_CHECKPOINT="$mirror_receipt"
~/.local/bin/game-headless -- ctest --test-dir "$b" --no-tests=error -V -R '^hp1_campaign_ending$'
cmake -S . -B "$b" -DHP1_TEST_HIGH_REFRESH=ON -DHP1_TEST_MATCH_CHAIN="$cave_return_receipt"
~/.local/bin/game-headless -- ctest --test-dir "$b" --no-tests=error -V -R '^hp1_chain_match_timing$'
```

The quick comparison reads two histories without starting the player.
Both must use the same retail manifest. Use the absolute paths to the
two office receipts and the executable that produced the other history.

```sh
cmake -S . -B "$b" -DHP1_TEST_CHAIN_CHECKPOINT="$office" \
  -DHP1_TEST_PEER_CHAIN="$peer_office" -DHP1_TEST_PEER_PLAYER="$peer_player"
ctest --test-dir "$b" --no-tests=error -V -R '^hp1_chain_compare$'
```

All paths in these examples are local. See the campaign instructions
in `Docs/OPERATIONS.md` in the assembled engine tree for setup.

## Linux release readiness

**The interpreter has passed campaign qualification.** On 2026-12-28 the
project owner accepted a standalone Linux x86-64 release using this
interpreter. The v1.0.0 scope is offline single-player with the US English
retail data and saves written by the Linux player. The packaged player,
installer, launcher and saves have passed the [candidate checks](#candidate-checks-and-campaign-coverage).
Independent playtesting is next. Version 1.0.0 remains unpublished.

Seven of the ten broader engine milestones have passed. Full native
bindings, Windows save compatibility and the shared engine shipping
build remain open. The HP2 compiled-script policy and defaults are
unchanged. The shared engine still marks `hp1_reference` experimental
and disabled by default. The standalone package opts in explicitly.

### Earlier preview checks

The local Linux x86-64 preview contains 16 files. The player's SHA-256 is
`d8a9258ce6d0091392495c497039b55576604e5c7bdc6f80d1679bb21a3dabfe`.
The archive SHA-256 is
`e42290e836cfb7990c23a40a009daf3ac728057c4d84d1de510561fb63d14bf3`.
The extracted files passed checksum verification and repacking produced
identical archive bytes. The launcher, installer, notices and player
are separate from the private data installation.

The earlier retail result counted 30 successful invocations, including
the archive test under its archive digest and the rendering check on two
GPUs. Follow-up checks passed `hp1_preview_package`, `hp1_render_rng`,
`hp1_mover_resume`, `hp1_save_isolation`, `hp1_slot_metadata`,
`hp1_slot_palette`, `hp1_title_music`, `hp1_level_audio`,
`hp1_release_aim` and `hp1_live_audio`. The last test sent 957,528
nonzero stereo frames at 48 kHz to an isolated PulseAudio 17 null sink.
The first local audio server could not locate its modules. Correcting
the module search path allowed the audio test to run. Physical speaker
output remains unverified.

The renderer comparison checks the old and new players on each adapter
separately. All 30 RGBA frame and state pairs matched on each of the two
GPUs, covering Quidditch at 960 by 720 and 1680 by 720 and the dungeon
at 1280 by 720. The earlier NVIDIA failure and the correction to the
verification clock are recorded above. The first Gamescope launches
for each pacing test had a read-only CTest log directory. The measured
values come from the successful second runs with writable output.

The Ubuntu 22.04 check uses Jammy runtime libraries and the host NVIDIA
driver on Kuznya. The packaged player also passed
`hp1_timeline_sweep` in 340.08 seconds in `out/hp1-compat`.
All 41 fresh reports show 240 presented frames, 120 requested simulation
steps and zero occluded, outdated or failed frames per map. That is
9,840 presentations on a virtual display.

Sixteen additional checks brought the total to 22 distinct passes with
this player under Jammy libraries. They included the full audio sweep,
high refresh, visibility, a moving door restored from a save, slot
switching, release aim, target timing, Alohomora, Wingardium, first-match
timing, widescreen cinematics and lessons, spell projection, interface
alignment, mouse coordinates and widescreen projection.

### Standalone Linux package

The local `hp1_linux_release` target opts in to the HP1 interpreter on
Linux x86-64. It uses locked dependencies, disables the default Cargo
features and restricts direct glibc imports to 2.35 or earlier. The
preview target retains its original content-addressed names. The
release target refuses to overwrite different contents under a fixed
name. Keep the archive and its adjacent checksum together.

The following first package was superseded by the [menu correction](#corrected-standalone-build).

| Earlier candidate artifact | SHA-256 |
| --- | --- |
| `hp1-linux-x86_64-v1.0.0.tar.gz` | `09d2d77c9a9807d7cde3bc2a457a690e10dd5c247be925c64dbecebf80b3ae99` |
| Extracted `bin/hp1` | `27bac3625b101c3759e6148bfe57bc8c6b496346f9d68ee946b1e9d38e475b07` |

The first build used the development tree. An independent build used
the offline assembly from upstream commit `1f8aa95` and the HP1 overlay,
a new build directory, Rust 1.101.0 and a Jammy development sysroot.
The second build took 185 seconds. The two executables, archives and
external checksums were byte-identical. These hashes identify the tested
build environment. Other toolchains can produce different bytes.

The 16 regular files include the launcher, native player, data preparation
tool, instructions, checksums and license notices. The package test
checked both checksum layers, permissions, metadata, file contents,
ELF architecture and versioned symbols, then produced an identical repack.
The two build input lists each contained 728 paths. The non-Rust inputs
were eight shaders, one SVG, the SADIE impulse responses and two controller
database paths. The first audit assumed the latter shared a directory.
The build script actually filters the database for Linux into its output
directory. A separate reconstruction matched the filtered bytes embedded
in the player. All 175 external dependencies in the 191-package normal
Cargo graph matched names and versions in the runtime notices. The ELF
has no embedded library search path.

Eighteen negative checks on disposable copies rejected bad archives,
checksums, link substitutions, missing notices, unexpected files,
changed launchers, wrong modes and attempts to overwrite the package.
An identical rebuild preserved both existing files. The new installer
checks used a fresh home, paths containing spaces and the 269-file US
English installation. The package and the retail data remained unchanged
after launch. A separate check passed the original preview package,
installation and launch tests.

#### Desktop close and save continuity

The earlier player `d8a9258c` reached the tutorial with live audio when
driven through the stock menu with real X11 pointer events. It ignored
the window manager's close request. The first interactive check required
termination after 20 seconds. The automated `hp1_window_close` test
reproduced the timeout on that executable.

The Linux HP1 event handler now recognizes a close request for the
registered game window and asks the main loop to exit after the current
callback. Other windows and the HP2 dispatch path keep their behavior.
The corrected player resumed the earlier Linux slot from the stock menu
and closed in 0.31 seconds with exit code zero. Both save files matched
and the disc data passed verification before and after play. On a managed
1920 by 1080 virtual display the default borderless mode presented
1,371 frames before a clean close. The bare virtual X server selected a
smaller mode. These runs did not measure physical display scanout.

The native platform library passed all 111 unit cases with both
`native-window` and `hp1-reference`. The named checks exercised 12
display-mode cases, eight HP1 crash-log cases and two each for input
edges, axis order and releasing held controls. The Linux filter for
`window_chrome_round_trip` selected zero cases and contributes no evidence.

#### Checks on the extracted executable

The first twelve checks passed on the NVIDIA host. These were
`hp1_release_package`, `hp1_release_install`, `hp1_release_launch`,
`hp1_window_close`, `hp1_data_admission`, `hp1_save_isolation`,
`hp1_smoke`, `hp1_menu_input`, `hp1_save_roundtrip`, `hp1_slot_switch`,
`hp1_render_compare` and `hp1_audio`. The renderer comparison against
`d8a9258c` matched 30 frame and state pairs on the Quadro and another
30 on Intel UHD Graphics. Each comparison used the same adapter for both
players.

Intel rendered offscreen under Xvfb. Its first `hp1_extended_smoke`
attempt failed at surface creation because that display lacked DRI3.
With Gamescope and Xwayland the same test passed in 39.37 seconds.
`hp1_desktop_sweep` passed in 264.54 seconds. A separate check of the
41 fresh map reports confirmed all 4,920 frames were presented, with
zero occluded, outdated or failed frames.

The complete check of this earlier candidate (`27bac362`) found 64
successful invocations across 51 distinct CTest names, including 12
under Jammy libraries. Those results describe the desktop close fix.
The next build has its own package and test records.

#### Correcting 2× bitmap fonts

The earlier checks compared equal-height 720p menus and verified mouse
targets. A real pointer session exposed a separate problem at 1280 by
1024. In the Options menu, the ends of several labels vanished at the
edges of their fields. The exit confirmation, Cancel, Options, Back
and Exit worked. A private probe initially selected the wrong wrapper
after switching the home directory. Resolving the host wrapper before
entering the temporary home fixed the probe setup.

The US interface already selects larger bitmap fonts at **exactly**
twice the 640 by 480 reference size. The canvas multiplied those glyphs
by two a second time. This also affected 1280 by 960 and 1920 by 960.
The same issue on two screens can pass an image comparison between
them. The new `hp1_options_scale` check clicks through the real title
and measures the text inside three fields on each screen independently.
It rejected the earlier Options captures at all three affected sizes.

The modified canvas uses the selected bitmap's native metrics for those
HP1 console fonts. The script, title font, HUD, shared service ABI and
HP2 policy remain unchanged. Measurement and drawing use the same scale.
In a live 1280 by 1024 session the three labels fit, the audio volume
and broom setting were saved to the profile, and the stock menu exited
cleanly. All 269 installed files verified again after exit.

The original private 5:4 probe also tripped the wide-screen checker's
vertical field of view assertion. It recorded 90 degrees horizontally.
The engine preserves authored horizontal FOV at 4:3 and narrower,
so 5:4 shows more vertically. The existing 4:3 and wide-screen projection
checks are unchanged. The live 5:4 result above covers menu layout.

#### Corrected standalone build

| Candidate artifact | SHA-256 |
| --- | --- |
| `hp1-linux-x86_64-v1.0.0.tar.gz` | `d23048d9ccea13508ca571c53b8a42d3723c5a7e9ce3f0453fb06348c16d09ac` |
| Extracted `bin/hp1` | `382cf7c9969de41dca6c289078aa11ef45712828c9e3a5b0c32bd8824dbf127e` |

A second offline assembly and fresh build reproduced this player,
archive and checksum in 203 seconds of compilation. Both dependency lists
again contained 728 direct inputs. All 175 external normal dependencies
matched the runtime notices. The file allowlist, direct library imports
and glibc 2.35 ceiling held. The NVIDIA package, installation, launch and
window close checks passed. So did the Intel window close check through
Xwayland. The new menu test passed on NVIDIA in 229.51 seconds at 1280
by 960, 1920 by 960, 1920 by 1080, 2560 by 1440 and 3840 by 2160.
The last three Options captures matched the earlier player pixel for
pixel. The 1080p title image was also identical.

Intel passed the same five Options sizes in 220.14 seconds. On each GPU
`hp1_render_compare` matched all 30 frame and state pairs between
`27bac362` and `382cf7c9`. Both players used the same adapter for each
comparison. The NVIDIA run took 57.97 seconds and the Intel run took
70.02 seconds.

The two independent package outputs both contain the same 11,544,793
archive bytes. All 18 checks of damaged or substituted files on scratch
copies rejected the invalid input. A separate installation with Python
3.10.12 used a symlink to the launcher and an absolute data home with
spaces and accented characters. The data check verified 269 files both
before and after the second installation attempt. That attempt refused
to overwrite the installation. Neither the package nor a player profile
changed. The live PulseAudio test delivered 957,389 nonzero stereo
frames at 48 kHz to an isolated virtual sink.

#### Shared text and platform checks

The four data-independent tests `canvas_native_text_scalar_contracts`,
`font_owner_contracts`, `canvas_hotkey_xy_normal_comparison` and
`canvas_hotkey_scalar_local_witness` each executed a case and passed.
The console scale unit case also passed with `hp1-reference` and the
default HP2 catalog available to the test harness. Building all library
test fixtures with the catalog disabled first reported 52 errors.
Several fixtures call HP2 APIs unavailable in that configuration.
The standalone player still builds with default features disabled.

Six cases from `canvas_compatibility_contracts` run without game files.
They passed both in the default build and with `hp1-reference` added.
They cover bitmap glyph pages, cursor advancement, shaped metrics,
clipping, wrapped text and an unavailable backend. The remaining three
need HP2 prototype data. The data-backed CTest was unavailable.

Clippy still reports five errors in the shared engine at lines unchanged
from `1f8aa95`. Three unsigned comparisons in `actor_audio_core.rs`
are always false. Clippy also flags a zero result in `net_demo.rs` and
an unchanged loop condition in `net_driver.rs`. All five were present
before the desktop fixes. Comparing primary diagnostics showed no new
warnings or errors from the bitmap change. No lint was suppressed.

#### Candidate checks and campaign coverage

The candidate is ready for independent testing. The release archive and
its adjacent checksum remain local. On a fresh installation the launcher
verified all 269 files before and after presenting 180 title frames. All
16 package members still passed verification. The profile and retail
files live outside the package. A fresh offline assembly configured with
the Linux x64 preset and Clang 23.1.7 passed the build state check. Its
package, installer, launcher, desktop close and external save tests passed
against the final archive and extracted player without changing the
playtest profile.

The first audit of `382cf7c9` found 64 successful CTest invocations
covering 52 distinct tests. Each saved log identified the archive or
player. The host NVIDIA checks contributed 36 passes, Intel contributed
18 and ten used Ubuntu 22.04 runtime libraries with the host driver.
The Intel desktop and timeline sweeps produced 41 fresh map reports
each, with 4,920 and 9,840 presentations respectively and no occluded,
outdated or failed frames. The three-tick audio samples contained
434,800 nonzero frames across 36 maps. Entry, the troll, Flying Keys,
the office and startup were silent in that short interval. The live
audio check above used a virtual sink. The additional Jammy high-refresh
run was interrupted and its follow-up timeline run did not start.
Neither contributes to the count.

The three [complete campaign runs](#new-game-through-the-credits) used
earlier players. The team stopped three repeat runs on the 269-file
installation to focus on upgrades and independent testing. Each saved
prefix matched the original disc campaign on both files at every stage.

| Repeat player | Last verified save | Matching files |
| --- | --- | ---: |
| Intel `d8a9258c` | 58, `stacks` | 116 |
| NVIDIA `27bac362` | 31, `fire_seeds` | 62 |
| NVIDIA `382cf7c9` | 7, `levitation` | 14 |

These partial runs do not establish a new continuous completion on the
candidate. The compatibility test below covers its ending separately.

#### Save import and upgrades

`Build/import_hp1_save.py` inspects a trusted, local pair without writing
anything by default. It requires an HP1 v76 world, the HP1 package
imports and one level. It compares the map in the level's local URL
with the menu metadata and the installed maps. It rejects duplicate
case variants and linked files. The optional copy preserves the slot
number and all bytes and requires a new, absolute data home outside
the source and installation.

In the assembled engine tree, inspect a slot using the number in its
filenames. This example uses `Save0.usa` and `GameSaveInfo0`.

```sh
data="${XDG_DATA_HOME:-$HOME/.local/share}/harry-potter-1/Unreal"
python3 -B Build/import_hp1_save.py --source "/path/to/Save" --slot 0 --data-root "$data"
```

To try it separately, append `--new-data-home "$HOME/hp1-import-trial"`
to that command. From the extracted player directory launch with
`XDG_DATA_HOME="$HOME/hp1-import-trial" ./play "$data" -window`.
Keep the original files and your regular profile backed up. See
**Inspect a save pair and test a Linux upgrade** in the assembled
`Docs/OPERATIONS.md` for CTest settings. The importer ships as source
only. A structural match cannot establish that the player will load
all serialized objects.

All 73 Linux pairs from the earlier disc run named the correct levels
across 30 maps. After the 64 checks above, `hp1_save_import` created a
fresh sixth slot through the menu. `hp1_save_import_external` used the
first slot from the earlier Mirror checkpoint. Both checks verified a
dry run, case-insensitive filenames, refusal to overwrite and rejection
of ten invalid inputs. They loaded the copied world in a fresh player
process without changing either file. The original `hp1_new_game`
test also passed with the default first slot.

Using the earlier disc player `be7a9e54` as the source, the upgrade check
verified the entire linked history before loading a copy of save 72 on
`382cf7c9`. The new player completed the Mirror fight, story, office,
credits and return to title without interruption. Its two office files
matched the earlier save 73 byte for byte. Reloading that office verified
the full credits and title transition a second time. The previous chain
remained intact. `hp1_save_upgrade_ending` makes this check repeatable
without copying a receipt to a new player or replaying the full campaign.
The registered test passed in 479.04 seconds. A separate Python 3.10.12
check copied the Mirror pair from a directory containing spaces and a
non-ASCII character. It preserved the file hashes, refused seven invalid
path or slot combinations and reproduced the script input report.

The original Windows disc contained no saved slot. A private Wine trial
with a read-only disc image saw the game executable but the Windows
game could not locate the CD-ROM. It produced no save. Compatibility
with original Windows saves remains unverified.

#### Script inputs and network declarations

`hp1_script_inputs` compared the independent Python reader with the Rust
report for all 242 packages. Package headers, 11,505 imports and the
identities, positions, spans, object flags, parents and native indices
of script declarations agreed. The 269-file and 297-file installations
produced identical inventory reports. On the fresh installation the
initial independent audit differed from the earlier 269-file audit only
in its root path. The loader check passed. Rust regenerated the same
package rows and the script report matched byte for byte. Seven
negative checks rejected a
malformed row, a duplicate or missing package, a changed import, a
missing export, a changed header and a changed native index.

| Scope | Classes | Functions | Native functions | States | Enums | Structs |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| All packages | 1,259 | 4,933 | 371 | 560 | 82 | 64 |
| 29 System packages | 1,247 | 4,900 | 358 | 560 | 81 | 63 |
| Four network packages within System | 73 | 519 | 31 | 10 | 5 | 2 |

The version 69 texture package `Textures/Editor.utx` shares a name with
`System/Editor.u` at version 76. The report keeps its declarations
separate. The dependency order contains all 29 System packages and
`Textures/HPEdit.utx`. The test verifies the order and produces a
private inventory, with no extracted script source or compiled output.

Six network checks passed. They covered `hp1_internet_link`,
`hp1_tcp_link`, `hp1_udp_link`, `hp1_web_requests`, `hp1_link_resolver`
and `hp1_link_events`. The new declaration check compares the two
string arguments and string return value of `InternetLink.Validate`
against the original property chain. It verifies that each string has
independent storage. No handler was registered. The five reconciliation
checks passed and still identify the four blocked packages below.

#### Shared engine verification

The shared importer now records and verifies Cargo directives in both
the older unit's `output` file and the newer package/hash layout's
`run/stdout`. It selects the layout from the build unit and rejects a
second candidate, a missing file or a symlink. The first importer test
had no executable. The original capture tool then failed on Cargo
1.101.0's new layout. After the change, Make and Ninja builds produced
an identical importer. The importer comparison, CLI, library, process
and path safety checks passed. All 57 native producer cases passed with
the matching LLVM 23.1.7 tools exposed to the test in a private mount.
The host Rust tool directory initially lacked `llvm-nm`.

Regeneration of the frozen HP2 catalog and the script input, retail
script campaign, prototype archive, save profile, saved package admission
and network archive contracts passed. A clean assembly repeated the
regeneration, script input, retail campaign and prototype checks and
passed the progress report contract. These checks can run without the
HP2 game. The native script binding lifetime test failed on the
missing retail input.

The separate `native_free_import` audit still fails on the host's Linux
headers. After using Ninja and the pinned sources under the build tree,
the audit reported 26,346 references to 324 distinct system headers.
An independent check matched all 324 files against five signed Linux
distribution packages. The shared audit does not accept that evidence.
Its trust rules and the HP2 shipping policy remain unchanged.

### Work outside the standalone Linux release

| Requirement | Evidence and remaining work |
| --- | --- |
| Native bindings | Reconciliation recorded 1,501 bound declarations, 104 in packages that failed to load and 25 outside the script root. Full layout still fails on `IpDrv.InternetLink.Validate`. This blocks `IpDrv`, `IpServer`, `UBrowser` and `UWeb`. The single-player route does not exercise this native function. |
| Original saves | The [source importer](#save-import-and-upgrades) passed with Linux saves. A trusted 2001 Windows slot and its matching metadata are still needed for a compatibility result. |
| Compiled scripts | Kuznya lacks `dotnet` and the generalized `RetailExport.dll`. The pinned engine also lacks `Program.cs`, `Hp2Branch.cs`, `AuditExport.cs` and `RetailExport.csproj` for that producer. The recovery step in `Build/script_port.py` needs the exporter, producer sources and a reconciled inventory. No HP1 shipping catalog was generated. HP2's frozen inputs are unchanged. |
| Physical display | The only connected output reports 1920 by 1080 at 60.003 and 48.004 Hz. Verify scanout on a physical high-refresh display. Virtual frame pacing and fixed replay rates measure different properties. |
| HP2 regressions | No runnable HP2 retail or prototype packages are available. The source tree lacks the required System and Maps directories. The earlier NVIDIA world-scale alpha discrepancy and skeletal collision mismatches also occurred on the pinned upstream baseline. Keep those failures open and run the data-backed suite when the proper inputs are available. |

No public archive, proprietary data, saves, extracted scripts, screenshots or game
audio are part of this source update. There is no v1.0.0 tag.

## Changed files

```text
Build/CMake/HP2Targets.cmake
Build/capture_cargo_provenance.py
Build/check_native_free.py
Build/feature-gates.json
Build/hp2_state.py
Build/import_hp1_save.py
Build/install_hp1_fonts.py
Build/package_hp1.py
Build/prepare_hp1_data.py
Build/run_wgpu_smoke.py
Build/smoke_maps.py
Build/spell_interaction_audit.py
Cargo.lock
Cargo.toml
Docs/ARCHITECTURE.md
Docs/BEHAVIOR_MATRIX.md
Docs/HP1_PORT_STATUS.md
Docs/OPERATIONS.md
Tests/CargoCachePolicyTests.py
Tests/Hp1Admission.py
Tests/Hp1Bark.py
Tests/Hp1Bathroom.py
Tests/Hp1BindingReconciliation.py
Tests/Hp1Bridges.py
Tests/Hp1BroomSchool.py
Tests/Hp1Campaign.py
Tests/Hp1CampaignMatch.py
Tests/Hp1CaveReturn.py
Tests/Hp1Chain.py
Tests/Hp1Chase.py
Tests/Hp1Chess.py
Tests/Hp1ClassLayout.py
Tests/Hp1DiscStage.py
Tests/Hp1Display.py
Tests/Hp1Dittany.py
Tests/Hp1Ending.py
Tests/Hp1Final.py
Tests/Hp1FireCaves.py
Tests/Hp1FireSeeds.py
Tests/Hp1Flight.py
Tests/Hp1Flipendo.py
Tests/Hp1Fluffy.py
Tests/Hp1FlyKeys.py
Tests/Hp1Forest.py
Tests/Hp1Fountain.py
Tests/Hp1Gallery.py
Tests/Hp1Gargoyles.py
Tests/Hp1Greenhouse.py
Tests/Hp1Grounds.py
Tests/Hp1Herbology.py
Tests/Hp1Incendio.py
Tests/Hp1Library.py
Tests/Hp1LowerHall.py
Tests/Hp1Lumos.py
Tests/Hp1LumosExit.py
Tests/Hp1Menu.py
Tests/Hp1Mirror.py
Tests/Hp1Mucus.py
Tests/Hp1PackageAudit.py
Tests/Hp1Potions.py
Tests/Hp1Preview.py
Tests/Hp1PreviewLaunch.py
Tests/Hp1Rain.py
Tests/Hp1Resume.py
Tests/Hp1Return.py
Tests/Hp1SaveImport.py
Tests/Hp1SchoolBooks.py
Tests/Hp1SchoolExit.py
Tests/Hp1ScriptInputs.py
Tests/Hp1SecondMatch.py
Tests/Hp1Shelf.py
Tests/Hp1SlotSwitch.py
Tests/Hp1Snare.py
Tests/Hp1Sneak.py
Tests/Hp1Stacks.py
Tests/Hp1Stones.py
Tests/Hp1Systems.py
Tests/Hp1Tower.py
Tests/Hp1Troll.py
Tests/Hp1Vault.py
Tests/Hp1Vines.py
Tests/Hp1Wall.py
Tests/Hp1Weights.py
Tests/Hp1WindowClose.py
Tests/NativeFreeProducerTests.py
crates/hp2-audio/Cargo.toml
crates/hp2-audio/src/embedded_music.rs
crates/hp2-audio/src/lib.rs
crates/hp2-audio/src/linux_output.rs
crates/hp2-audio/src/subsystem.rs
crates/hp2-audio/src/verification.rs
crates/hp2-bootstrap-paths/Cargo.toml
crates/hp2-bootstrap-paths/src/bootstrap_paths.rs
crates/hp2-bootstrap-paths/src/bootstrap_paths/hp1.rs
crates/hp2-codecs/Cargo.toml
crates/hp2-codecs/src/layer2.rs
crates/hp2-codecs/src/lib.rs
crates/hp2-codecs/tests/hp1_layer2.rs
crates/hp2-core/Cargo.toml
crates/hp2-core/src/core_access.rs
crates/hp2-core/src/core_config.rs
crates/hp2-core/src/core_construction.rs
crates/hp2-core/src/core_loader.rs
crates/hp2-core/src/core_metadata.rs
crates/hp2-core/src/core_property.rs
crates/hp2-core/src/core_reflection.rs
crates/hp2-core/src/core_save.rs
crates/hp2-core/src/core_vm.rs
crates/hp2-core/src/expression_archive.rs
crates/hp2-core/src/localize.rs
crates/hp2-core/src/native_runtime_init.rs
crates/hp2-core/src/property_archive.rs
crates/hp2-core/src/property_link.rs
crates/hp2-core/src/property_link/hp1.rs
crates/hp2-core/src/rng_private.rs
crates/hp2-core/src/saved_package_admission.rs
crates/hp2-core/src/script_profile.rs
crates/hp2-core/src/script_profile/hp1.rs
crates/hp2-core/tests/hp1_package_audit.rs
crates/hp2-core/tests/snapshot_forwarding.rs
crates/hp2-engine/Cargo.toml
crates/hp2-engine/src/actcol.rs
crates/hp2-engine/src/actcol/sparse.rs
crates/hp2-engine/src/actor_audio_core.rs
crates/hp2-engine/src/actor_audio_vm_native.rs
crates/hp2-engine/src/actor_owner.rs
crates/hp2-engine/src/actor_physics_owner.rs
crates/hp2-engine/src/actor_script_vm_native.rs
crates/hp2-engine/src/actor_tick_owner.rs
crates/hp2-engine/src/audio.rs
crates/hp2-engine/src/audio_core_host.rs
crates/hp2-engine/src/audio_core_host_sound.rs
crates/hp2-engine/src/audio_owner.rs
crates/hp2-engine/src/audio_owner/hp1.rs
crates/hp2-engine/src/brush_builder.rs
crates/hp2-engine/src/camera_owner.rs
crates/hp2-engine/src/canvas_owner.rs
crates/hp2-engine/src/canvas_text.rs
crates/hp2-engine/src/canvas_vm_native.rs
crates/hp2-engine/src/collision_owner.rs
crates/hp2-engine/src/console_owner.rs
crates/hp2-engine/src/console_vm_native.rs
crates/hp2-engine/src/core_owner.rs
crates/hp2-engine/src/game_draw_owner.rs
crates/hp2-engine/src/game_exec_owner.rs
crates/hp2-engine/src/game_init_owner.rs
crates/hp2-engine/src/game_load_map_owner.rs
crates/hp2-engine/src/game_save_owner.rs
crates/hp2-engine/src/game_tick_owner.rs
crates/hp2-engine/src/game_travel_owner.rs
crates/hp2-engine/src/hp1_menu.rs
crates/hp2-engine/src/hp1_menu/art.rs
crates/hp2-engine/src/hp1_menu/typography.rs
crates/hp2-engine/src/hp1_web.rs
crates/hp2-engine/src/hp1_web/include.rs
crates/hp2-engine/src/internet_link.rs
crates/hp2-engine/src/internet_link/events.rs
crates/hp2-engine/src/internet_link/resolve.rs
crates/hp2-engine/src/internet_link/tcp.rs
crates/hp2-engine/src/internet_link/tcp/peers.rs
crates/hp2-engine/src/internet_link/tcp/socket.rs
crates/hp2-engine/src/latent_poll_tests.rs
crates/hp2-engine/src/level_lifecycle_owner.rs
crates/hp2-engine/src/level_move_owner.rs
crates/hp2-engine/src/level_player_owner.rs
crates/hp2-engine/src/lib.rs
crates/hp2-engine/src/model_owner.rs
crates/hp2-engine/src/model_struct_archive.rs
crates/hp2-engine/src/particle.rs
crates/hp2-engine/src/particle_fx.rs
crates/hp2-engine/src/particle_fx_owner.rs
crates/hp2-engine/src/particle_fx_owner/preview.rs
crates/hp2-engine/src/particle_list_owner.rs
crates/hp2-engine/src/pawn_native_move.rs
crates/hp2-engine/src/pawn_native_move_owner.rs
crates/hp2-engine/src/pawn_sense.rs
crates/hp2-engine/src/physic/dispatch.rs
crates/hp2-engine/src/physic/walk.rs
crates/hp2-engine/src/platform_owner.rs
crates/hp2-engine/src/render_actor_dynamic_owner.rs
crates/hp2-engine/src/render_actor_lod_provider.rs
crates/hp2-engine/src/render_actor_mesh_owner.rs
crates/hp2-engine/src/render_actor_owner.rs
crates/hp2-engine/src/render_actor_particle_provider.rs
crates/hp2-engine/src/render_actor_sprite_owner.rs
crates/hp2-engine/src/render_corona_owner.rs
crates/hp2-engine/src/render_device_owner.rs
crates/hp2-engine/src/render_device_owner/content_texture_tests.rs
crates/hp2-engine/src/render_owner.rs
crates/hp2-engine/src/render_scene_draw_owner.rs
crates/hp2-engine/src/render_stats_owner.rs
crates/hp2-engine/src/render_world_owner.rs
crates/hp2-engine/src/script_console_owner.rs
crates/hp2-engine/src/script_layout.rs
crates/hp2-engine/src/sound_owner.rs
crates/hp2-engine/src/stock_graphics_menu.rs
crates/hp2-engine/src/texture_image_owner.rs
crates/hp2-engine/src/ui_mirror.rs
crates/hp2-engine/src/url_owner.rs
crates/hp2-engine/src/wind.rs
crates/hp2-engine/src/wind_owner.rs
crates/hp2-engine/tests/console_ini_retail_numeric_enum.rs
crates/hp2-engine/tests/console_ini_retail_restart.rs
crates/hp2-engine/tests/console_ini_transactional_runtime.rs
crates/hp2-engine/tests/hp1_native_inventory.rs
crates/hp2-engine/tests/hp1_native_inventory/calls.rs
crates/hp2-engine/tests/hp1_native_inventory/internet_link.rs
crates/hp2-engine/tests/hp1_native_inventory/internet_link/tcp.rs
crates/hp2-engine/tests/hp1_native_inventory/web.rs
crates/hp2-engine/tests/model_owner.rs
crates/hp2-game/Cargo.toml
crates/hp2-game/src/boot_services.rs
crates/hp2-game/src/main.rs
crates/hp2-game/src/main_loop_services.rs
crates/hp2-platform/Cargo.toml
crates/hp2-platform/src/crash_reporter.rs
crates/hp2-platform/src/crash_reporter/log.rs
crates/hp2-platform/src/native_window.rs
crates/hp2-platform/src/window_lifecycle.rs
crates/hp2-render/src/scene_pipeline.rs
crates/hp2-wgpu/Cargo.toml
crates/hp2-wgpu/src/draw.rs
crates/hp2-wgpu/src/lib.rs
crates/hp2-wgpu/src/mipmaps.rs
crates/hp2-wgpu/src/texture.rs
```
