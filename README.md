# Harry Potter 1 PC • experimental Rust port

This repository contains the HP1 porting changes for [cefege’s shared Rust engine](https://github.com/cefege/harry-potter-2-chamber-of-secrets-pc/tree/1f8aa95d0a8dde62eb58de628815d3a07df80428). The engine reads user-supplied US retail PC data. No game assets, executables, disc images, saved games, upstream history, or generated script catalogs are distributed here.

## Port progress

![60% of port milestones verified. All 30 campaign maps reached. 33 of 73 saves matched across two builds.](Docs/progress.svg)

**The ending and credits run on Linux.** From the last book, Harry won the Mirror fight, saved in the office with 277 points, rolled the credits and returned to the title screen in one launch. A second test reloaded that save and verified the credits again. Verification of the whole route from New Game is still in progress.

| How the run started | Furthest point reached |
| --- | --- |
| [New Game](Docs/HP1_PORT_STATUS.md#stones-from-new-game) | **18 maps.** The longest verified run reached the fourth dungeon book and recovered from defeat across 51 launches. |
| [Campaign checkpoints](Docs/HP1_PORT_STATUS.md#wizards-chess-and-the-final-chamber) | **12 more maps.** The same slot progressed through the troll, the second Quidditch match, both stealth levels, the chambers beyond Fluffy and the final office. |

The map bar counts 29 `Lev*.unr` maps and `Snapes_Office.unr`, which the game loads after the last storybook. Each map counts once. Direct launches don’t count. The upper bar credits the campaign only after a verified playthrough from New Game through the ending.

The final bar tracks [two runs from New Game](Docs/HP1_PORT_STATUS.md#from-the-fifth-cave-book-to-the-match-on-both-builds). The Intel and NVIDIA builds have produced byte-identical world and slot files at **33 of 73 saves**. The credits come after the last save.

### Latest campaign tests

Both builds [collected the last six Fire Seeds](Docs/HP1_PORT_STATUS.md#from-the-fifth-cave-book-to-the-match-on-both-builds) and saved at the first Quidditch match with 155 house points. A [follow-up replay](Docs/HP1_PORT_STATUS.md#first-match-replay-from-the-two-linked-saves) won on both GPUs and reached the next map. The victory lap failed an exact position check, so the match save is still unverified.

The [broom lesson](Docs/HP1_PORT_STATUS.md#broom-lesson-across-both-campaigns-and-twelve-display-cases) produced identical saves across seven render rates, five aspect ratios and both campaign runs. In a [live test under load](Docs/HP1_PORT_STATUS.md#live-flight-and-dungeon-movement-under-load) at 1080p with a 240 FPS cap, the Quadro T1000 averaged 240 FPS in the dungeon and 97 FPS during the Quidditch opening. Flight performance needs more work.

The [Mirror replay](Docs/HP1_PORT_STATUS.md#from-the-mirror-to-the-endgame-folio) checks four falling columns, four reflected hits and ten narration clips. Both files in the office save matched a separate run byte for byte. The [office reload](Docs/HP1_PORT_STATUS.md#office-reload-and-credits) checks a full credits cycle and keeps the save intact.

The [block chamber replay](Docs/HP1_PORT_STATUS.md#quirrell-and-the-third-book) reached the same book twice from the previous save. Both files matched byte for byte. A [linked campaign test](Docs/HP1_PORT_STATUS.md#linking-campaign-checkpoints-to-new-game) now checks every save back to New Game, including the player and data versions.

[The Chess replay](Docs/HP1_PORT_STATUS.md#wizards-chess-and-the-final-chamber) checks all four exchanges, the exit sequence and the new autosave. Two fresh launches loaded the autosave and the first book. The [potion replay](Docs/HP1_PORT_STATUS.md#final-potion-puzzle) verifies all five casts and the second book, which preserved 49 beans, three stars, 217 points and all four ingredients.

<details>
<summary>Port milestones and test results</summary>

The upper bar counts ten equally weighted milestones. The campaign earns its milestone when the full playthrough passes.

### Verified on Linux x86-64

- [x] **Retail data** — The Rust loader and independent reader agreed on all 242 packages from the US PC release.
- [x] **Menu and maps** — The original menu opened the tutorial. All 41 maps presented 240 frames each in the [map sweep](Docs/HP1_PORT_STATUS.md#full-map-qualification-after-collision-changes).
- [x] **Rendering and audio** — The GPU rendered all 30 dual-format textures in both P8 and DXT1. Audio checks covered music, dialogue and ambient effects.
- [x] **Widescreen and input** — Hor+ projection preserved vertical visibility. Menu alignment, mouse clicks and spell trajectories passed at five aspect ratios through 32:9.
- [x] **Gameplay timing** — The 60 Hz simulation reproduced the same 3,060 steps of Quidditch scoring and pursuit at seven fixed render rates from 30 to 240 FPS. [Live movement tests](Docs/HP1_PORT_STATUS.md#live-clock-results) reached 4K on a virtual display.
- [x] **Save and resume** — The player created a tutorial autosave and resumed it in a fresh process.

### Still open

- [ ] **Native bindings** — [Linux TCP and UDP loopback tests](Docs/HP1_PORT_STATUS.md#linux-tcp-and-receive-events) and [UWeb requests](Docs/HP1_PORT_STATUS.md#web-request-bindings-and-class-default-storage) pass. Full loading of all four network packages still stops at `IpDrv.InternetLink.Validate`.
- [ ] **Campaign** — Verify the full route from New Game through the credits.
- [ ] **Original saves** — Check compatibility with saves created by the retail Windows game.
- [ ] **Release build** — Compile HP1 scripts for the shipping player, verify physical high-refresh output and finish HP2 regression testing.

The [historical test index](Docs/HP1_PORT_STATUS.md#named-hp1-tests) covers earlier builds. Later checks include [table collision and the cloak exit](Docs/HP1_PORT_STATUS.md#table-collision-and-cloak-exit) and [Chess](Docs/HP1_PORT_STATUS.md#wizards-chess-and-the-final-chamber). Some checks require private checkpoints. See the [port report](Docs/HP1_PORT_STATUS.md) for failures, hardware limits and reproduction steps.

</details>

### Campaign progress

<details>
<summary>Opening lessons through the lower hall</summary>

| Route | What passed |
| --- | --- |
| [First school climb](Docs/HP1_PORT_STATUS.md#opening-save-and-first-three-climbs) | Start a new game, load the opening save, climb three ledges and regain control after the patrol. This route previously crashed during a script data copy. |
| [First level transition](Docs/HP1_PORT_STATUS.md#first-campaign-transition) | Collect 26 beans, trade for a card, learn Flipendo and travel from `Lev_Tut1` to `Lev_Tut1b`. The game replaces the opening save in slot 0. |
| [Flipendo challenge](Docs/HP1_PORT_STATUS.md#flipendo-challenge-and-broom-school) | Roll the barrel, rotate the bridge, open a secret passage and push two blocks. Reloading through the menu now preserves the stars earned at each book. |
| [Falls and platforms](Docs/HP1_PORT_STATUS.md#flipendo-challenge-and-broom-school) | Fall from the tower and respawn at the second book. On a successful run, ride all six moving platforms and reach the third book. |
| [Entering broom school](Docs/HP1_PORT_STATUS.md#full-flipendo-replay-to-broom-school) | Stun three gnomes, collect a fifth star and leave through the double doors. The game saves in `Lev_Tut2` with ten points. |
| [Flying lesson](Docs/HP1_PORT_STATUS.md#all-82-hoops-from-a-new-game) | Fly through **82 of 82 hoops** in order, pass the timed trial and enter `Lev_Tut3`. The 60 Hz replay checks the referee, the level change and the new save. |
| [Alohomora](Docs/HP1_PORT_STATUS.md#first-lock-and-timing-results) | Trace the spell, miss a target, open a lock and watch both door panels swing open. |
| [Chest and pickup](Docs/HP1_PORT_STATUS.md#pickup-collision-cost) | Open a chest, collect a bean and keep walking. The same 14 checkpoints matched at 30, 60 and 240 Hz. |
| [Save book](Docs/HP1_PORT_STATUS.md#standalone-save-book) | Reach the book, write a checkpoint, load it in a new process and enter the next class. |
| [Wingardium Leviosa](Docs/HP1_PORT_STATUS.md#wingardium-lesson-and-puzzle) | Complete four rounds, lift a block onto its pedestal and open the door. The puzzle passed at five aspect ratios through 32:9. All 23 checkpoints matched at 30, 60 and 240 Hz. |
| [Two lessons on the same slot](Docs/HP1_PORT_STATUS.md#two-lessons-on-the-same-campaign-slot) | Open the locks and mirror, collect the first book, complete four levitation rounds, cross the gate and save at the second book with 85 points. |
| [Third book and courtyard](Docs/HP1_PORT_STATUS.md#third-book-and-the-courtyard-exit) | Clear both grates, levitate the blocks and save again. After a menu reload, ride two platforms, climb the ledge and reach `Lev_Tut3b`. |
| [Lower hall](Docs/HP1_PORT_STATUS.md#lower-hall-and-the-first-grounds-save) | Defeat Peeves, descend the stairs and save at the lower book. After reloading, pick up four firecrackers and land three hits in the duel. The next autosave retains all 95 points. |

</details>

<details>
<summary>School grounds, greenhouses, forest and Fire Seeds</summary>

| Route | What passed |
| --- | --- |
| [Snail gates](Docs/HP1_PORT_STATUS.md#garden-gates-and-same-map-save) | Stun five snails, open three lanes and save again in the passage. Both files matched the earlier run. |
| [Hedge garden](Docs/HP1_PORT_STATUS.md#through-the-hedge-garden) | From the garden book, lift a block onto a plate, open the gate and enter `Lev2_Inc_A`. All 23 checkpoints also passed from New Game. |
| [Incendio](Docs/HP1_PORT_STATUS.md#incendio-from-new-game) | Start from New Game, complete all four tracing rounds, wilt two plants and save with 145 points. |
| [Greenhouse encounters](Docs/HP1_PORT_STATUS.md#three-greenhouse-books) | Stun three gnomes, collect a star, open both locks and defeat two Doxies. All three book saves matched the New Game run byte for byte. |
| [Tree and courtyard](Docs/HP1_PORT_STATUS.md#the-tree-and-the-courtyard) | Jump to the second star and reach the fourth book. Stun four gnomes, set three blocks on pistons and collect the third star on the way out. Both saves matched earlier runs. |
| [Second greenhouse](Docs/HP1_PORT_STATUS.md#five-stars-from-new-game) | Stun two gnomes, time two passes around the large plant and collect the fourth star. Clear six bushes, slide both blocks, climb the shaft and return with the fifth star to the next book. |
| [Fountain](Docs/HP1_PORT_STATUS.md#the-fountain-from-new-game) | Clear the plant maze, collect the sixth star and hit all four paddles. The next autosave holds 155 points. |
| [Broom chase](Docs/HP1_PORT_STATUS.md#the-broom-chase) | Start the chase on the grounds, reload it from the menu and bump the opponent during pursuit. The referee records a win and the game saves in `Lev2_HogFront_3`. |
| [Forest](Docs/HP1_PORT_STATUS.md#first-forest-book-on-the-normal-stack) | Roll the log, hit the crab twice, climb the stumps and reach the first book. The save now keeps 50 live trail actors and omits 2,677 expired ones that caused a stack overflow. |
| [Forest bridges](Docs/HP1_PORT_STATUS.md#second-forest-book-and-fire-seeds-travel) | Fell two trees, defeat three Doxies and reach the second book. Turn the hollow log and enter `Lev2_fire1` with 155 points. |
| [Fire Seeds caves](Docs/HP1_PORT_STATUS.md#first-two-fire-seeds-books) | Cross the pillars, raise the gate and topple a tree to cross the river. Both books produced identical saves on a second run. |
| [Collecting Fire Seeds](Docs/HP1_PORT_STATUS.md#third-and-fourth-fire-seeds-books) | Move three boulders, harvest the first plant and cross behind the waterfall. Clear the upper ledges and the crab passage. The player’s saved inventory rose from 3 to 12 seeds. |
| [Cave exit](Docs/HP1_PORT_STATUS.md#from-the-fifth-cave-book-to-campaign-quidditch) | Save 15 seeds at the fifth book, collect the final six and roll the last boulder. After the hut sequence the game saved in `Lev2_Quid1` with 155 points. |

</details>

<details>
<summary>Quidditch, Lumos, Potions and the troll</summary>

| Route | What passed |
| --- | --- |
| [First campaign match](Docs/HP1_PORT_STATUS.md#winning-the-first-campaign-match) | Load the match, boost into pursuit and catch the Snitch. The referee declared the win. After the victory lap the game saved in `Lev3_Intro` and walking control returned. |
| [Staircase book](Docs/HP1_PORT_STATUS.md#the-book-below-the-spiral-staircase) | Climb the hall stairs and pass the student in the corridor. Two menu replays produced identical saves at the book. |
| [Lumos](Docs/HP1_PORT_STATUS.md#four-lumos-rounds) | Climb the spiral stairs, enter the classroom and trace the crescent four times. All four grades, the transfer to `Lev3_Lumos` and the return of walking control passed. |
| [Lumos platforms](Docs/HP1_PORT_STATUS.md#three-lumos-books) | Light the bridges, catch the ledges, move the block onto the switch and ride the lift. The first two books saved two and four stars. |
| [Peeves and the third book](Docs/HP1_PORT_STATUS.md#losing-and-winning-the-second-peeves-fight) | Lose the fight and recover the previous save automatically. On a winning run, land four hits, leave through the gates and save five stars. |
| [Fourth Lumos book](Docs/HP1_PORT_STATUS.md#fourth-lumos-book-and-dungeon-entrance) | Defeat two Doxies, collect the sixth star on the lower island, raise the bridge and ride the lift back to the book. |
| [Dungeon entrance](Docs/HP1_PORT_STATUS.md#fourth-lumos-book-and-dungeon-entrance) | Jump onto the moving platform and cross to the teacher. The award raised the score from 205 to 225. Both map changes saved in slot 0 and walking resumed in `Lev3_Dungeon`. |
| [Potions classroom](Docs/HP1_PORT_STATUS.md#first-two-dungeon-books) | Pass the cauldron, fall through the trapdoor and reach the first book. The save records a five-point deduction. |
| [First ingredient](Docs/HP1_PORT_STATUS.md#first-two-dungeon-books) | Fill the pit with two blocks, push the third into position and climb to Moly. The second book saves the ingredient and the same 220 points. |
| [Moving and falling stones](Docs/HP1_PORT_STATUS.md#moving-stones-and-dungeon-recovery) | Ride the lifts, take the first star and cross the collapsing platforms. Books three and four preserve Moly, one star and 220 points. |
| [Dungeon recovery](Docs/HP1_PORT_STATUS.md#moving-stones-and-dungeon-recovery) | Take the second star and lose the encounter. The game reloads book four, restores the floor and returns the second star to the map. |
| [Six gnomes](Docs/HP1_PORT_STATUS.md#second-ingredient-and-dungeon-transfer) | Evade the ghost, stun all six gnomes and collect Wiggentree Bark. Both gates open after the last stun. |
| [Second dungeon map](Docs/HP1_PORT_STATUS.md#second-ingredient-and-dungeon-transfer) | Use two blocks to operate three pressure plates. Slot 0 keeps both ingredients across the trip to `Lev3_DungeonB`. |
| [Rotating wall platforms](Docs/HP1_PORT_STATUS.md#first-book-on-the-rotating-wall-platforms) | Jump between three folding platforms and climb to the first book. |
| [Upper wall](Docs/HP1_PORT_STATUS.md#upper-wall-and-third-star) | Light the platforms, collect the third star and raise the cage. Return to the wall and cross three more platforms to the second book. |
| [Third ingredient](Docs/HP1_PORT_STATUS.md#third-ingredient-and-gallery) | Jump from the rim to collect Flobberworm Mucus. Ride the lift, hit the upper switch and cross to book three. |
| [Gallery](Docs/HP1_PORT_STATUS.md#third-ingredient-and-gallery) | Reload after a missed jump, evade the patrol and ride three moving light platforms to book four. |
| [Dittany and the classroom](Docs/HP1_PORT_STATUS.md#dittany-and-the-troll-entrance) | Slip past the patrol, move the block, climb to the last ingredient and return to the teacher. The next map saved all four ingredients. |
| [Start of the chase](Docs/HP1_PORT_STATUS.md#dittany-and-the-troll-entrance) | Climb both staircases and enter `Lev3_Troll`. The player regained control at the roar. |
| [Chase book](Docs/HP1_PORT_STATUS.md#chase-save-book) | Jump nine gaps, steer through the bends and reach the book ahead of the troll. All four ingredients carried over. |
| [Bathroom fight](Docs/HP1_PORT_STATUS.md#bathroom-and-second-campaign-match) | Protect Ron while he levitates the club. After the victory, the game saved 64 beans, three stars and all four ingredients on the broom pawn. |
| [Second campaign match](Docs/HP1_PORT_STATUS.md#bathroom-and-second-campaign-match) | Catch up to the Snitch twice after losing it, make the catch in the third catch window, complete the victory lap and enter `Lev4_Sneak`. [Direct map entry](Docs/HP1_PORT_STATUS.md#second-match-direct-launch) still leaves the broom below the pitch. |

</details>

#### Stealth and the library

| Route | What passed |
| --- | --- |
| [First cloak patrol](Docs/HP1_PORT_STATUS.md#first-cloak-patrol) | Get caught, reload automatically, wait for the patrol and open the first gate. Both attempts matched all 21 checkpoints and both save files. |
| [Second cloak patrol](Docs/HP1_PORT_STATUS.md#second-cloak-book) | Hit both switches, hide in the recess and reach the second book. All 23 checkpoints and both save files matched an independent replay. |
| [Moving bookcase](Docs/HP1_PORT_STATUS.md#bookcase-collision) | The case completes its swing after a spell hit. Climb it, grab two ledges and activate the switch across the room. |
| [Third cloak book](Docs/HP1_PORT_STATUS.md#third-cloak-book) | Hit 14 spell targets, cross the Lumos platforms and open the tower door. All 72 samples and both save files matched a separate replay. |
| [Tower and return](Docs/HP1_PORT_STATUS.md#tower-and-return) | Rotate the bridge, pass both guards and ride the tower lift. The rooftop scene hands control back in `Lev4_Sneak2`. |
| [Fourth cloak book](Docs/HP1_PORT_STATUS.md#fourth-cloak-book) | Climb the second tilted bookcase, wait for the cat to jump and cross the upper shelves. The game saved two more beans and kept all four ingredients. |
| [Fifth cloak book](Docs/HP1_PORT_STATUS.md#fifth-cloak-book) | Follow the ghost across the balcony, visit the mirror and walk through the moving shelves. The new save and all 96 checkpoints matched a second run. |

#### The final chambers

| Route | What passed |
| --- | --- |
| [Cloak exit](Docs/HP1_PORT_STATUS.md#table-collision-and-cloak-exit) | Open both doors, distract the cat, trade for a card and enter Fluffy’s room. |
| [Fluffy](Docs/HP1_PORT_STATUS.md#fluffy-and-devils-snare-entrance) | Load the save book from the title menu, put all three heads to sleep and descend through the trapdoor. |
| [Devil’s Snare](Docs/HP1_PORT_STATUS.md#devils-snare) | Hit each head five times with Incendio and travel to Flying Keys. |
| [Flying Keys](Docs/HP1_PORT_STATUS.md#flying-keys) | Catch the key in flight and save in Wizard’s Chess. |
| [Wizard’s Chess](Docs/HP1_PORT_STATUS.md#wizards-chess-and-the-final-chamber) | Reload the book, clear all eight pieces, enter the final map and save at the top of the stairs. |
| [Final potion puzzle](Docs/HP1_PORT_STATUS.md#final-potion-puzzle) | Follow the bottle through five shuffles, clear the fire and save before the broken walkway. |
| [Quirrell](Docs/HP1_PORT_STATUS.md#quirrell-and-the-third-book) | Jump four gaps, move two blocks under fire, climb to the ledge, collect three frogs and save before the Mirror. |
| [Mirror and ending](Docs/HP1_PORT_STATUS.md#from-the-mirror-to-the-endgame-folio) | Bring down four columns, dodge four tracking spells and reflect four hits. The storybook leads to an autosave in `Snapes_Office`. |
| [Credits](Docs/HP1_PORT_STATUS.md#office-reload-and-credits) | Reload the office, open the credits from the folio, wait for the first heading to reappear and return to the title screen. |

### Rendering and timing

[Workstation checks](Docs/HP1_PORT_STATUS.md#linux-workstation-graphics-checks) verified 120 presented frames on all 41 maps on Intel UHD Graphics and the three-map smoke test on the NVIDIA Quadro T1000. Both used virtual displays. The latest [Intel live gameplay test](Docs/HP1_PORT_STATUS.md#live-gameplay-and-gpu-uploads) kept the simulation clock within 17 ms across eleven cases. The 4K case averaged 21 FPS.

The [local 24.6 MB Linux player](Docs/HP1_PORT_STATUS.md#local-linux-player) presented 120 frames in each of the 41 maps. This experimental build still requires your own game data and Linux libraries. The [movement benchmark](Docs/HP1_PORT_STATUS.md#local-player-frame-pacing) averaged 165 FPS with a 127.6 FPS 1% low at the 165 cap on a virtual 1080p display. The 240 cap averaged 172.7 FPS on this machine.

| Check | What passed |
| --- | --- |
| [Greenhouse lighting](Docs/HP1_PORT_STATUS.md#greenhouse-doors-and-floors) | Textures and lightmaps now appear on the doors and ground at 4:3 and 21:9. |
| [Widescreen flight](Docs/HP1_PORT_STATUS.md#widescreen-broom-trial) | Complete the timed trial at five aspect ratios from 4:3 to 32:9. Gameplay, audio and both save files matched. |
| [Bookcase timing](Docs/HP1_PORT_STATUS.md#bookcase-timing) | Actors, animation, audio and camera matched at 43 common times on the smaller binary at 30, 60 and 240 Hz. |
| [Flight timing](Docs/HP1_PORT_STATUS.md#seven-rates-with-aligned-captures) | The timed trial passed at 30, 60, 90, 120, 144, 165 and 240 Hz. All seven runs matched 21 state samples, 12 image checks and both save files. |
| [Walking and aiming](Docs/HP1_PORT_STATUS.md#walking-and-aiming-after-key-release) | Release the movement key, come to a full stop and aim upward. All 14 checkpoints matched across two maps at 30, 60 and 240 Hz. |
| [Saving in motion](Docs/HP1_PORT_STATUS.md#door-motion-across-a-manual-save) | Save while a door swings open. Both panels now follow the same path after reloading as they do during uninterrupted play. |
| [Quidditch](Docs/HP1_PORT_STATUS.md#widescreen-effects-and-the-second-catch) | In a standalone match, miss the first catch, recover and win 240–70. The same result held at five aspect ratios at 60 Hz and seven render rates at 4:3. |
| [Campaign match timing](Docs/HP1_PORT_STATUS.md#campaign-timing-from-new-game) | Start a new game and replay the first campaign win at seven render rates and five aspect ratios. All 26 gameplay samples, the random trace and both save files matched. |

## Assemble the source tree

Run from this repository with Bash and Git. The script creates a **new** directory, fetches the pinned engine revision without adding an upstream remote, checks and applies [engine.patch](engine.patch), and installs the [new source files](new-files.txt). It refuses to overwrite an existing directory.

```sh
./prepare-engine.sh ../hp1-engine
cd ../hp1-engine
```

To work offline, pass an existing local checkout containing the pinned commit as the second argument to `prepare-engine.sh`. The script reads only committed engine files from it. The resulting working tree contains the port as local changes. Keep the assembled tree separate from this distribution repository.

## Run on Linux x86-64

**Experimental build.** The [local preview](Docs/HP1_PORT_STATUS.md#local-linux-preview) packages the interpreter without game data. The native Arch build requires glibc 2.44. A [separate build](Docs/HP1_PORT_STATUS.md#linux-preview-with-glibc-235) passed startup, menu, save and audio checks with glibc 2.35. The compiled shipping player and v1.0 release are still pending.

Follow `Docs/BUILDING.md` in the assembled tree for toolchain and dependency setup. With your US English PC disc mounted, set `disc` to the folder containing `System`, `Maps` and `Music`. The [data preparation tool](Docs/HP1_PORT_STATUS.md#preparing-the-us-runtime-from-disc) copies and verifies 269 files, including the English settings. It leaves the Windows executable on the disc. Skip the copy step if you already have a prepared tree. Keep game data, manifests and verification artifacts private.

```sh
disc=/path/to/mounted/disc
python3 Build/prepare_hp1_data.py --from-disc "$disc" --root HarryPotter1/Unreal
python3 Build/prepare_hp1_data.py --root HarryPotter1/Unreal --check
cmake --preset linux-x64 -B out/hp1-managed -DHP1_BUILD_REFERENCE_PLAYER=ON
cmake --build out/hp1-managed --target hp1_reference_player
cmake -S . -B out/hp1-managed
ctest --test-dir out/hp1-managed --no-tests=error -R '^hp1_data_admission$'
env -u WAYLAND_DISPLAY out/hp1-managed/hp1-reference/release/hp2_game_rust -datadir="$PWD/HarryPotter1/Unreal" -window
```

For a local archive, run `cmake --build out/hp1-managed --target hp1_linux_preview`. Follow **Build a local HP1 preview** in the assembled tree's `Docs/OPERATIONS.md` to verify and extract it. From the extracted directory you can [install and check your disc files](Docs/HP1_PORT_STATUS.md#per-user-installation-from-the-packaged-launcher) once and then start with `./play`.

```sh
./play --install-data "$disc"
./play --check-data
./play
```

If you already have a prepared tree, run `./play /absolute/path/to/Unreal`. Use a separate `XDG_DATA_HOME` to test with a clean profile. Run `./play --help` for options.


The long campaign tests start from New Game with a private save directory and include the earlier sections. The checkpoint tests use local saves and require the player that created them. See [the tower test](Docs/HP1_PORT_STATUS.md#tower-and-return) and `Docs/OPERATIONS.md` in the assembled tree for setup.

| CTest | Last checkpoint |
| --- | --- |
| `hp1_flipendo` | First two hoops in `Lev_Tut2` |
| `hp1_broom_school` | All 82 hoops and entry into `Lev_Tut3` |
| `hp1_school_books` | Second book in `Lev_Tut3` |
| `hp1_school_exit` | Entry into `Lev_Tut3b` |
| `hp1_lower_hall` | First save in `Lev2_HogFront` |
| `hp1_grounds` | [Book beyond the snail gates](Docs/HP1_PORT_STATUS.md#garden-gates-and-same-map-save) |
| `hp1_greenhouse` | [Entry into the Incendio lesson](Docs/HP1_PORT_STATUS.md#from-new-game-to-the-greenhouse) |
| `hp1_incendio` | [First book in `Lev2_Inc_A`](Docs/HP1_PORT_STATUS.md#incendio-from-new-game) |
| `hp1_herbology` | [Third book in `Lev2_Inc_A`](Docs/HP1_PORT_STATUS.md#all-three-books-from-new-game) |
| `hp1_rain` | [Entry into `Lev2_Inc_B` with three stars](Docs/HP1_PORT_STATUS.md#the-greenhouse-exit-from-new-game) |
| `hp1_vines` | [Second book in `Lev2_Inc_B` with five stars](Docs/HP1_PORT_STATUS.md#five-stars-from-new-game) |
| `hp1_fountain` | [Return to the grounds with 155 points](Docs/HP1_PORT_STATUS.md#the-fountain-from-new-game) |
| `hp1_chase` | [Chase victory and return with 155 points](Docs/HP1_PORT_STATUS.md#broom-chase-from-new-game) |
| `hp1_forest` | [First forest book from New Game](Docs/HP1_PORT_STATUS.md#forest-from-new-game) |
| `hp1_bridges` | [Forest exit from New Game](Docs/HP1_PORT_STATUS.md#forest-exit-from-new-game) |
| `hp1_fire_caves` | [First two Fire Seeds books from New Game](Docs/HP1_PORT_STATUS.md#river-crossing-from-new-game) |
| `hp1_fire_seeds` | [Third and fourth books from New Game](Docs/HP1_PORT_STATUS.md#fire-seed-inventory-from-new-game) |
| `hp1_cave_return` | [Fifth cave book and arrival at campaign Quidditch from New Game](Docs/HP1_PORT_STATUS.md#cave-exit-from-new-game) |
| `hp1_campaign_match` | [First campaign win and travel to `Lev3_Intro` from New Game](Docs/HP1_PORT_STATUS.md#first-campaign-win-from-new-game) |
| `hp1_lumos` | [Staircase book, four grades and travel to the challenge from New Game](Docs/HP1_PORT_STATUS.md#lumos-from-new-game) |
| `hp1_gargoyles` | [Three challenge books, recovery after death and a win against Peeves from New Game](Docs/HP1_PORT_STATUS.md#three-lumos-books-from-new-game) |
| `hp1_lumos_exit` | [Fourth book, challenge award and travel to `Lev3_Dungeon` from New Game](Docs/HP1_PORT_STATUS.md#lumos-exit-from-new-game) |
| `hp1_potions` | [Classroom, first ingredient and two dungeon books from New Game](Docs/HP1_PORT_STATUS.md#potions-from-new-game) |
| `hp1_stones` | [Four dungeon books and recovery after defeat from New Game](Docs/HP1_PORT_STATUS.md#stones-from-new-game) |
| `hp1_bark` | Second ingredient, three pressure plates and travel to `Lev3_DungeonB`, full run interrupted |
| `hp1_wall` | First two books in `Lev3_DungeonB` and the third star, full run interrupted |
| `hp1_gallery` | Third ingredient, recovery from a fall and fourth book in `Lev3_DungeonB`, full run interrupted |
| `hp1_dittany` | Last ingredient, return to the classroom and travel to `Lev3_Troll`, full run interrupted |
| `hp1_troll` | Nine jumps and the chase book, full run interrupted |
| `hp1_second_match` | Bathroom fight, second Quidditch win and first patrol in `Lev4_Sneak`, full run interrupted |
| `hp1_sneak` | First cloak patrol and book from New Game. [Interrupted](Docs/HP1_PORT_STATUS.md#interrupted-stealth-replay) on launch 31 of 64. |
| `hp1_campaign_resume` | [Run one segment](Docs/HP1_PORT_STATUS.md#first-cloak-patrol) from a local checkpoint. Includes the [Chess book](Docs/HP1_PORT_STATUS.md#chess-save-book), three books in the final chamber, the office save and credits. |
| `hp1_campaign_ending` | [Fight through the ending and return to the title](Docs/HP1_PORT_STATUS.md#office-reload-and-credits) from the Mirror book in one launch. |
| `hp1_campaign_chain` | [Follow the campaign from New Game](Docs/HP1_PORT_STATUS.md#linking-campaign-checkpoints-to-new-game) with a verified history of saves. Full qualification is in progress. |
| `hp1_bookshelf` | [Moving bookcase regression](Docs/HP1_PORT_STATUS.md#bookcase-collision) from the second cloak book |
| `hp1_bookshelf_timing` | [The same five casts and two ledge climbs](Docs/HP1_PORT_STATUS.md#bookcase-timing) at 30, 60 and 240 Hz. Requires `HP1_TEST_HIGH_REFRESH=ON`. |
| `hp1_library` | [Second to third cloak book](Docs/HP1_PORT_STATUS.md#third-cloak-book) through the library and tower door |
| `hp1_weights` | Place four blocks and open both doors from the fifth cloak book. |
| `hp1_table_collision` | Cast over the table, break the vase and draw the cat away. |
| `hp1_chess` | [Clear the board and enter the final chamber](Docs/HP1_PORT_STATUS.md#wizards-chess-and-the-final-chamber) from a verified Chess book. |
| `hp1_cloak_exit` | [Trade for the card and save in Fluffy’s room](Docs/HP1_PORT_STATUS.md#table-collision-and-cloak-exit). |

```sh
env -u WAYLAND_DISPLAY ctest --test-dir out/hp1-managed --no-tests=error --output-on-failure -R '^hp1_potions$'
```

After the opening menu, the campaign checks use a 60 Hz offscreen replay. The separate [`hp1_campaign_timing` test](Docs/HP1_PORT_STATUS.md#campaign-timing-contract) needs `-DHP1_TEST_HIGH_REFRESH=ON` on Linux. It [passed from New Game](Docs/HP1_PORT_STATUS.md#campaign-timing-from-new-game) at seven rates and five aspect ratios. The [flight timing investigation](Docs/HP1_PORT_STATUS.md#presentation-between-loading-and-the-first-level-tick) found that extra frames could trigger an early save during travel. The first seven-rate check failed at 90 Hz. With the fix, all seven rates matched the same 21 gameplay checkpoints and the next save. The test measures simulation consistency. Actual frame rates depend on the hardware. A later image check failed at 120 Hz because it counted frames incorrectly. After [aligning the capture times](Docs/HP1_PORT_STATUS.md#seven-rates-with-aligned-captures), all 12 samples passed at each rate against the 60 Hz reference. See `Docs/OPERATIONS.md` in the assembled tree for display settings, GPU tests and live audio. The reference player is opt-in. HP2 retains its own data and default player.

The shared engine is MIT licensed. See [LICENSE](LICENSE). Game content and trademarks belong to their respective owners.
