# Harry Potter 1 PC • experimental Rust port

This repository contains the HP1 porting changes for [cefege’s shared Rust engine](https://github.com/cefege/harry-potter-2-chamber-of-secrets-pc/tree/1f8aa95d0a8dde62eb58de628815d3a07df80428). The engine reads user-supplied US retail PC data. No game assets, executables, disc images, saved games, upstream history, or generated script catalogs are distributed here.

## Port progress

![60% • 6 of 10 port milestones verified](Docs/progress.svg)

**The Linux reference player boots the original menu and renders all 41 maps.** A new game can reach the first Flipendo challenge in `Lev_Tut1b` and keep the player’s selected save slot. A separate `Lev_Tut3` route now reaches the third save book and crosses the courtyard. A continuous playthrough between these routes is still open.

### Campaign progress

| Route | What passed |
| --- | --- |
| [First school climb](Docs/HP1_PORT_STATUS.md#opening-save-and-first-three-climbs) | Start a new game, load the opening save, climb three ledges and regain control after the patrol. This route previously crashed during a script data copy. |
| [First level transition](Docs/HP1_PORT_STATUS.md#first-campaign-transition) | Collect 26 beans, trade for a card, learn Flipendo and travel from `Lev_Tut1` to `Lev_Tut1b`. The game replaces the opening save in slot 0. |
| [Alohomora](Docs/HP1_PORT_STATUS.md#first-lock-and-timing-results) | Trace the spell, miss a target, open a lock and watch both door panels swing open. |
| [Chest and pickup](Docs/HP1_PORT_STATUS.md#pickup-collision-cost) | Open a chest, collect a bean and keep walking. The same 14 checkpoints matched at 30, 60 and 240 Hz. |
| [Save book](Docs/HP1_PORT_STATUS.md#standalone-save-book) | Reach the book, write a checkpoint, load it in a new process and enter the next class. |
| [Wingardium Leviosa](Docs/HP1_PORT_STATUS.md#wingardium-lesson-and-puzzle) | Complete four rounds, lift a block onto its pedestal and open the door. The puzzle passed at five aspect ratios through 32:9. All 23 checkpoints matched at 30, 60 and 240 Hz. |
| [Second save book](Docs/HP1_PORT_STATUS.md#second-challenge-checkpoint) | Hit the switch with Flipendo, open the gate, collect the star and save again. On reload, the gate stays open, the star stays collected and the player descends the stairs. |
| [Third book and courtyard](Docs/HP1_PORT_STATUS.md#third-challenge-book-and-moving-platform) | Move two blocks onto plates, reach the third book and reload. Activate the next switch, ride a moving platform and jump off to collect a star. |
| [Saving in motion](Docs/HP1_PORT_STATUS.md#door-motion-across-a-manual-save) | Save while a door swings open. Both panels now follow the same path after reloading as they do during uninterrupted play. |
| [Quidditch](Docs/HP1_PORT_STATUS.md#widescreen-effects-and-the-second-catch) | In a standalone match, miss the first catch, recover and win 240–70. The same result held at five aspect ratios at 60 Hz and seven render rates at 4:3. |

The bar counts ten equally weighted milestones. Progress within an open milestone appears in the table above.

### Verified on Linux x86-64

- [x] **Retail data** — The Rust loader and independent reader agreed on all 242 packages from the US PC release.
- [x] **Menu and maps** — The original menu opened the tutorial. All 41 maps presented 240 frames each in the [map sweep](Docs/HP1_PORT_STATUS.md#full-map-qualification-after-collision-changes).
- [x] **Rendering and audio** — The GPU rendered all 30 dual-format textures in both P8 and DXT1. Audio checks covered music, dialogue and ambient effects.
- [x] **Widescreen and input** — Hor+ projection preserved vertical visibility. Menu alignment, mouse clicks and spell trajectories passed at five aspect ratios through 32:9.
- [x] **Gameplay timing** — The 60 Hz simulation reproduced the same 3,060 steps of Quidditch scoring and pursuit at seven fixed render rates from 30 to 240 FPS. [Live movement tests](Docs/HP1_PORT_STATUS.md#live-clock-results) reached 4K on a virtual display.
- [x] **Save and resume** — The player created a tutorial autosave and resumed it in a fresh process.

### Still open

- [ ] **Native bindings** — Resolve the remaining networking and web functions. The full layout check currently stops at `IpDrv.InternetLink.Validate`.
- [ ] **Campaign** — Connect the tested routes into a full playthrough. Verify the remaining puzzles, broom training, other opponents and campaign transitions.
- [ ] **Original saves** — Check compatibility with saves created by the retail Windows game.
- [ ] **Release build** — Compile HP1 scripts for the shipping player, verify physical high-refresh output and finish HP2 regression testing.

**[77 of 78 HP1 checks](Docs/HP1_PORT_STATUS.md#named-hp1-tests)** have passing evidence across recorded Linux builds. The remaining failure is the full native layout check. See the [port report](Docs/HP1_PORT_STATUS.md) for failures, hardware limits and reproduction steps.

## Assemble the source tree

Run from this repository with Bash and Git. The script creates a **new** directory, fetches the pinned engine revision without adding an upstream remote, checks and applies [engine.patch](engine.patch), and installs the [new source files](new-files.txt). It refuses to overwrite an existing directory.

```sh
./prepare-engine.sh ../hp1-engine
cd ../hp1-engine
```

To work offline, pass an existing local checkout containing the pinned commit as the second argument to `prepare-engine.sh`. The script reads only committed engine files from it. The resulting working tree contains the port as local changes. Keep the assembled tree separate from this distribution repository.

## Run on Linux x86-64

Follow `Docs/BUILDING.md` in the assembled tree for toolchain and dependency setup. Stage your own English retail data locally in `HarryPotter1/Unreal/` following `Build/prepare_hp1_data.py`. Use the English `System/0/Default.ini` as `System/Default.ini`. The original game executable is unnecessary. Keep game data, manifests and verification artifacts private.

```sh
python3 Build/prepare_hp1_data.py --root HarryPotter1/Unreal
python3 Build/prepare_hp1_data.py --root HarryPotter1/Unreal --check
cmake --preset linux-x64 -B out/hp1-managed -DHP1_BUILD_REFERENCE_PLAYER=ON
cmake --build out/hp1-managed --target hp1_reference_player
cmake -S . -B out/hp1-managed
ctest --test-dir out/hp1-managed --no-tests=error -R '^hp1_data_admission$'
env -u WAYLAND_DISPLAY out/hp1-managed/hp1-reference/release/hp2_game_rust -datadir="$PWD/HarryPotter1/Unreal" -window
```

See `Docs/OPERATIONS.md` in the assembled tree for display settings, GPU tests and live audio. The reference player is opt-in. HP2 retains its own data and default player.

The shared engine is MIT licensed. See [LICENSE](LICENSE). Game content and trademarks belong to their respective owners.
