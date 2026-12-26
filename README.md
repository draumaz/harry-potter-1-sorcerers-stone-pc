# Harry Potter 1 PC • experimental Rust port

This repository contains the HP1 porting changes for [cefege’s shared Rust engine](https://github.com/cefege/harry-potter-2-chamber-of-secrets-pc/tree/1f8aa95d0a8dde62eb58de628815d3a07df80428). The engine reads user-supplied US retail PC data. No game assets, executables, disc images, saved games, upstream history, or generated script catalogs are distributed here.

The Linux reference player boots the original menu and has presented frames on all 41 maps. It uses the interpreter, a 60 Hz simulation timeline, Hor+ projection, and configurable rendering limits. The compiled HP1 script catalog, full native binding, original Windows save compatibility and complete campaign remain open. See [port status](Docs/HP1_PORT_STATUS.md) for test results, failures and hardware limits.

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
