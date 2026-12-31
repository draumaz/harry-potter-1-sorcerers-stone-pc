> [!IMPORTANT]
> **This repository is archived.** Please use [artemnikonov/hpengine](https://github.com/artemnikonov/hpengine) instead.

# Harry Potter and the Sorcerer's Stone for Linux

Play the full 2001 PC campaign on Linux, from New Game through the credits. This unofficial port runs natively with Vulkan and supports widescreen and ultrawide displays. No Wine or Proton required.

> **You need your own US English PC disc.** Game files are not included. This preview is distributed as source. If you already have an extracted player, [skip to installation](#install-and-play).

## What you need

- **To play** — x86-64 Linux, a Vulkan-capable GPU and driver, X11 or Xwayland with `libxkbcommon-x11`, GTK 3, libudev, PulseAudio and ALSA.
- **To install** — Python 3.10 or newer. Once the game files are installed, you can play offline without Python.
- **To build** — Git, Rust 1.99 or newer with Cargo, CMake 3.24 or newer, Clang, Make, `pkg-config` and GNU `readelf`. See the [Linux dependency lists for Arch, Debian, Ubuntu and Fedora](https://github.com/cefege/harry-potter-2-chamber-of-secrets-pc/blob/1f8aa95d0a8dde62eb58de628815d3a07df80428/Docs/BUILDING.md#system).

## Build the player

You’ll need an internet connection for the first build. Start in an empty directory.

```sh
git clone https://github.com/draumaz/harry-potter-1-sorcerers-stone-pc.git hp1
cd hp1
./prepare-engine.sh ../hp1-engine
cd ../hp1-engine
cargo fetch --locked --target x86_64-unknown-linux-gnu
cmake --preset linux-x64 -B out/hp1-build -DHP1_BUILD_REFERENCE_PLAYER=ON
cmake --build out/hp1-build --target hp1_linux_preview
tar -xzf out/hp1-build/hp1-preview/hp1-linux-x86_64-preview-*.tar.gz
cd hp1-linux-x86_64-preview
sha256sum -c --quiet SHA256SUMS
```

The last command is silent on success. If it reports an error, stop and extract the archive again in a fresh directory.

## Install and play

Mount the disc. From the extracted player directory, replace `/path/to/disc` with the folder containing `System`, `Maps` and `Music`.

```sh
./play --install-data "/path/to/disc"
./play --check-data
```

Once the check confirms **269 files**, you can unmount the disc. Run **`./play`** from this directory whenever you want to play. For windowed mode, use `./play -window`.

## Performance and display

The game defaults to borderless fullscreen at your desktop resolution. In **Options**, choose an **FPS cap** of 30, 60, 120, 144 or Uncapped. Turn on **Show FPS** for the built-in counter. The simulation runs at 60 Hz, so higher frame rates won’t speed up gameplay.

In Quidditch, a Quadro T1000 Max-Q laptop GPU averaged about **200 FPS at 1080p** and **155 FPS at 4K** on a virtual display with the frame cap off. Performance varies by scene and hardware.

For a one-session limit, run `HP1_FPS_CAP=60 ./play`. The padlock in Options means the launcher controls the limit. Your saved preference returns on the next normal launch.

## Menus and subtitles

Menus and dialogue use scalable text out of the box. For **Cinzel** headings and **Source Sans 3** dialogue, run `python3 Build/install_hp1_fonts.py` once from the cloned HP1 repository. It downloads the two open fonts and their licenses. Restart the game to use them.

The game uses your disc artwork by default. See [customizing the menus](Docs/HP1_PORT_STATUS.md#menus-and-subtitles) for optional local images. To use the original menus and lettering, run `HP1_STOCK_MENUS=1 HP1_BITMAP_TEXT=1 ./play`.

## Saves and upgrades

Your files live in `~/.local/share/harry-potter-1/` or `$XDG_DATA_HOME/harry-potter-1/` if you set an absolute data home. Saves are in `User/Save/`. Start a new game or use saves from this port. Original Windows saves are unverified.

**Before upgrading**, back up the entire `User/` folder. Extract the new player separately and run `./play --check-data`. If it passes, run `./play` to reuse your existing game files and saves.

## Help and credits

[Report a problem](https://github.com/draumaz/harry-potter-1-sorcerers-stone-pc/issues) with your Linux distribution, GPU, driver and steps to reproduce. Keep game files and saves private. See the [technical report](Docs/HP1_PORT_STATUS.md) for benchmarks, known issues and test results.

Built on [cefege's Rust implementation of Unreal Engine 1](https://github.com/cefege/harry-potter-2-chamber-of-secrets-pc/tree/1f8aa95d0a8dde62eb58de628815d3a07df80428). The engine and port code use the [MIT license](LICENSE). The original game and trademarks belong to their respective owners.
