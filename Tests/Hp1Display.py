"""US HP1 projection, input and native presentation checks."""
import hashlib
import json
import math
import os
from pathlib import Path
import re
import statistics
import subprocess
import sys
import tempfile

from InputScriptSmoke import compile_replay, parse_fixture, validate_launch_safe_frames


def timings(log, warmup=60):
    """Use successive callback starts for cadence, excluding first-frame setup."""
    text = log.read_text(errors="replace")
    records = [dict(re.findall(r"(\w+)=([^ ]+)", line))
               for line in text.splitlines() if line.startswith("<HP2_NATIVE_PACING> ")]
    stats = records[warmup:]
    starts = [int(r["callback_start_ns"]) for r in stats]
    times = [(b - a) / 1e6 for a, b in zip(starts, starts[1:])]
    if len(times) < 100 or min(times) <= 0:
        raise RuntimeError(f"Incomplete cadence data in {log}")
    work = [(int(r["tick_end_ns"]) - int(r["callback_start_ns"])) / 1e6 for r in stats]
    gpu = [float(ms) for n, ms in re.findall(r"<HP2_GPU> frame=(\d+) span_ms=([\d.]+)", text)
           if int(n) >= warmup]
    slowest = sorted(times, reverse=True)[:math.ceil(len(times) / 100)]
    return {
        "intervals": len(times),
        "warmup_frames": warmup,
        "targets": sorted({float(r["target_fps"]) for r in stats}),
        "fps": 1000 / statistics.mean(times),
        "one_percent_low_fps": 1000 / statistics.mean(slowest),
        "median_frame_ms": statistics.median(times),
        "p99_frame_ms": sorted(times)[math.ceil(len(times) * .99) - 1],
        "frame_stdev_ms": statistics.pstdev(times),
        "median_tick_ms": statistics.median(work),
        "median_gpu_span_ms": statistics.median(gpu) if gpu else None,
        "gpu_samples": len(gpu),
        "presentation": sorted(set(re.findall(r"requested=(\w+) configured=Some\((\w+)\)", text))),
        "adapter": re.search(r"WgpuDrv: selected adapter (.*)", text)[1],
    }


ASPECTS = [(960, 720), (1280, 720), (1152, 720), (1680, 720), (2560, 720)]


def play(binary, root, level, size, ticks, *, replay=None, capture=(), rate=0,
         vsync=False, live=False, dt=None, checkpoints=(), timeline=False, deterministic=False,
         menu_art=None):
    width, height = size
    work = Path(tempfile.mkdtemp(prefix=f"{level}-{width}x{height}-{rate}-",
                                 dir=os.environ["HP2_ARTIFACT_DIR"]))
    print(work, flush=True)
    home = work / "Home"
    data = home / ".local/share"
    user = (home / "Library/Application Support/Harry Potter 1/User"
            if sys.platform == "darwin" else data / "harry-potter-1/User")
    user.mkdir(parents=True)
    if menu_art:
        folder = user / "MenuArt"
        folder.mkdir()
        for name, payload in menu_art.items():
            (folder / name).write_bytes(payload)
    default = (root / "System/Default.ini").read_bytes()
    section = b"[Engine.GameEngine]"
    if default.count(section) != 1:
        raise ValueError("Expected one game engine section")
    default = default.replace(section, section + f"\r\nFrameRateLimit={rate}".encode())
    display = (f"\r\n[SDLDrv.SDLClient]\r\nWindowedViewportX={width}\r\nWindowedViewportY={height}"
               f"\r\n[WgpuDrv.WgpuRenderDevice]\r\nUseVSync={vsync}\r\n")
    (user / "HP.ini").write_bytes(default + display.encode())
    (user / "User.ini").write_bytes((root / "System/DefUser.ini").read_bytes())
    env = dict(os.environ, HOME=str(home), XDG_DATA_HOME=str(data), TMPDIR=str(work),
               HP2_ARTIFACT_DIR=str(work), HP2_CRASH_LOG_DIR=str(work / "Logs"))
    if live:
        env.pop("HP2_BACKGROUND", None)
        env.update(HP2_NATIVE_PACING="1", HP2_FRAME_TIMING="1", HP2_GPU_TIMING="1")
    else:
        env["HP2_BACKGROUND"] = "1"
    if deterministic:
        env["HP2_DETERMINISTIC_VERIFICATION"] = "1"
    if live and timeline and dt is None:
        env["HP1_CLOCK_TRACE"] = "1"
    if capture:
        env.update(HP2_CAPTURE_FRAMES=str(work / "capture"),
                   HP2_CAPTURE_FRAME_INDICES=",".join(map(str, capture)))
    if checkpoints:
        manifest = work / "points.json"
        points = [{"id": f"tick:{n}", "position": "tick", "tick": n} for n in checkpoints]
        manifest.write_text(json.dumps({"version": 1, "checkpoints": points}))
        env.update(HP2_FIDELITY_CHECKPOINTS=str(manifest), HP2_FIDELITY_REPORT=str(work / "flight.json"))
    command = [str(binary)]
    if replay:
        tick, frames = parse_fixture(replay)
        validate_launch_safe_frames(frames)
        (user / "wide.rep").write_bytes(compile_replay(f"{level}.unr", tick, frames))
        command.append("-REPLAY=wide")
    else:
        command.append(level)
    command += [f"-datadir={root}", "-window", f"-testticks={ticks}", "-log"]
    if not deterministic:
        command.append("-nosound")
    if timeline:
        command.append("-hp1-timeline")
    if dt:
        command.append(f"-fixed-dt={dt}")
    if live and timeline and dt is None and os.environ.get("HP1_TEST_GAMESCOPE") == "1":
        # Give the test its own focused Xwayland display, including when the
        # physical desktop is smaller than the requested client area.
        command = ["gamescope", "--backend", "headless", "-w", str(width), "-h", str(height),
                   "-W", str(width), "-H", str(height), "-r", "240", "--force-windows-fullscreen",
                   "--", "env", "-u", "WAYLAND_DISPLAY", "DISABLE_GAMESCOPE_WSI=1", *command]
    log = work / "player.log"
    with log.open("wb") as stream:
        result = subprocess.run(command, cwd=work, env=env, stdout=stream,
                                stderr=subprocess.STDOUT, timeout=300)
    text = log.read_text(errors="replace")
    if (result.returncode or "<HP1_SCRIPT_BACKEND> data-hp1 reference-interpreter" not in text
            or re.search("History:|execUndefined|no Rust binding|unrecognized core native", text, re.I)):
        raise RuntimeError(f"Player failed, see {log}")
    # Below 60 Hz the engine also executes script-bearing offscreen passes.
    # Every requested live frame must still be presented.
    if live and timeline and dt is None:
        clock = live_clock(text, ticks, work)
        extra = sum(max(0, round((b - a) * 60) - 1) for a, b in zip(clock, clock[1:]))
    else:
        extra = max(0, int(ticks * dt * 60 + 1e-6) - ticks) if timeline else 0
    offscreen = extra + (0 if live else ticks)
    tally = f"presented={ticks if live else 0} occluded={offscreen} outdated=0 other_failure=0"
    if f"WgpuDrv: frames {tally}" not in text:
        raise RuntimeError(f"Missing {tally} in {log}")
    match = re.search(r"SetSceneNode first call: is_ortho=false fx=(\d+) fy=(\d+) effective_fov=([\d.]+)", text)
    if not match or (int(match[1]), int(match[2])) != size:
        raise RuntimeError(f"Unexpected scene dimensions in {log}")
    # At an authored 90 degrees, tan(hfov/2) is one on the original frame.
    focal = width / (2 * math.tan(math.radians(float(match[3])) / 2))
    if not math.isclose(focal, height * 2 / 3, rel_tol=1e-5):
        raise RuntimeError(f"Vertical field of view changed at {size} in {log}")
    return work, text


def image(work, tick):
    from PIL import Image
    with Image.open(work / "capture" / f"frame_{tick:06}.png") as source:
        return source.convert("RGB")


def compare_rendering(binary, root, previous):
    """Compare a renderer change with a separate build on the same adapter."""
    from PIL import Image

    builds = [hashlib.sha256(p.read_bytes()).hexdigest() for p in (previous, binary)]
    if builds[0] == builds[1]:
        raise ValueError("Rendering comparison needs two distinct players")
    output = Path(os.environ["HP2_ARTIFACT_DIR"]) / "render-compare.json"
    results = []
    for level, action, width in (("Quid_HuffleA", "A", 960), ("Quid_HuffleA", "A", 1680),
                                 ("Lev3_DungeonB", "Up", 1280)):
        ticks = [2, 30, 58, 90, 121, 145, 193, 224, 257, 300]
        frames = [t - 1 for t in ticks]
        runs = []
        for player in (previous, binary):
            work, text = play(player, root, level, (width, 720), ticks[-1],
                              replay=f"tick 0.016666667\nidle 25\nhold {action} 180\nidle 300\n",
                              dt=1/60, capture=frames, checkpoints=ticks, timeline=True,
                              deterministic=True)
            adapter = re.search(r"WgpuDrv: selected adapter (.*)", text)[1]
            points = json.loads((work / "flight.json").read_bytes())["checkpoints"]
            if [p["tick"] for p in points] != ticks:
                raise RuntimeError(f"Incomplete rendering samples in {work}")
            digests = []
            for n in frames:
                with Image.open(work / "capture" / f"frame_{n:06}.png") as frame:
                    if frame.size != (width, 720) or not frame.convert("RGB").getbbox():
                        raise RuntimeError(f"Invalid frame {n} in {work}")
                    digests.append(hashlib.sha256(frame.convert("RGBA").tobytes()).hexdigest())
            if len(set(digests)) < 2:
                raise RuntimeError(f"No frame changes in {work}")
            runs.append((work, adapter, points, digests))
        first, second = runs
        if first[1] != second[1]:
            raise RuntimeError(f"Adapter changed between {first[0]} and {second[0]}")
        for i, tick in enumerate(ticks):
            if first[2][i] != second[2][i] or first[3][i] != second[3][i]:
                raise RuntimeError(f"Rendering or state changed at {tick} in {first[0]} and {second[0]}")
        results.append(dict(level=level, size=[width, 720], builds=builds, adapter=first[1],
                            directories=[r[0].name for r in runs], ticks=ticks, rgba_sha256=first[3]))
        output.write_text(json.dumps(results, indent=2) + "\n")


def projection(binary, root):
    from PIL import ImageChops, ImageStat
    reference = None
    for size in ASPECTS + [(1920, 1080), (2560, 1440), (3840, 2160)]:
        work, _ = play(binary, root, "Lev3_DungeonB", size, 90, capture=[89], dt=0.05)
        frame = image(work, 89)
        if frame.size != size or not frame.getbbox():
            raise RuntimeError(f"Incorrect output surface in {work}")
        if size[1] == 720:
            # Compare stationary geometry, excluding the torch and left HUD.
            center = size[0] // 2
            scene = frame.crop((center - 250, 0, center + 250, 720))
            if reference is None:
                reference = scene
            error = ImageStat.Stat(ImageChops.difference(reference, scene)).mean
            if max(error) > 1.0:
                raise RuntimeError(f"Center geometry changed at {size} in {work}: {error}")


def menu(binary, root, click):
    from PIL import ImageChops, ImageStat
    reference = None
    for width, height in ASPECTS:
        # 640x480 UWindow reference space with centered horizontal gutters.
        left = (width - 960) // 2
        action = f"mouse {left + 497} 591\nidle 2\npress LeftMouse\n" if click else ""
        script = f"tick 0.05\nidle 320\n{action}idle 100\n"
        work, text = play(binary, root, "startup", (width, height), 400 if click else 320,
                          replay=script, capture=[399 if click else 315])
        expected = "FEOptionsPage" if click else "FEMainPage"
        if f"ChangePage Transient.{expected}" not in text:
            raise RuntimeError(f"Missed {expected} at {width} in {work}")
        frame = image(work, 399 if click else 315)
        if frame.size != (width, height):
            raise RuntimeError(f"Incorrect viewport in {work}")
        # Exclude the diagnostic replay counter along the bottom edge.
        content = frame.crop((left, 0, left + 960, 672))
        if not content.getbbox():
            raise RuntimeError(f"Empty UI in {work}")
        if reference is None:
            reference = content
        else:
            error = ImageStat.Stat(ImageChops.difference(reference, content)).mean
            print(width, error, flush=True)
            if max(error) > 1.0:
                raise RuntimeError(f"UI differs from the equal-height 4:3 viewport in {work}")


def options_labels(frame):
    """Require intact purple menu labels inside their authored 640 by 480 fields."""
    width, height = frame.size
    scale = min(width / 640, height / 480)
    left, top = (width - 640 * scale) / 2, (height - 480 * scale) / 2
    pixels = frame.load()
    # A comparison across equal-height viewports alone misses the same clipped
    # labels on both displays. Check the text extent on each page independently.
    fields = (
        ("Texture Detail", 40, 156, 144, 191, 45, 82),
        ("Sound Volume", 40, 382, 144, 411, 50, 85),
        ("Invert Broom Control", 339, 415, 494, 442, 74, 131),
    )
    for name, x0, y0, x1, y1, min_width, max_width in fields:
        points = []
        for y in range(round(top + y0 * scale), round(top + y1 * scale)):
            for x in range(round(left + x0 * scale), round(left + x1 * scale)):
                r, g, b = pixels[x, y]
                if g < 70 and r > g + 30 and b > g + 30:
                    points.append((x, y))
        if not points:
            raise RuntimeError(f"Missing {name} at {frame.size}")
        xs, ys = zip(*points)
        w, h = (max(xs) - min(xs) + 1) / scale, (max(ys) - min(ys) + 1) / scale
        if not (min_width <= w <= max_width and 6 <= h <= 13):
            raise RuntimeError(f"Unexpected {name} extent {w:g} by {h:g} at {frame.size}")


def fps_menu(binary, root):
    # Click the newly exposed left edge of Options, then step down, up
    # and down again. A temporary profile makes persistence observable.
    script = ("tick 0.05\nidle 320\nmouse 510 591\nidle 2\npress LeftMouse\nidle 27\n"
              "mouse 481 97\nidle 3\npress LeftMouse\nidle 25\n"
              "mouse 535 97\nidle 3\npress LeftMouse\nidle 25\n"
              "mouse 481 97\nidle 3\npress LeftMouse\nidle 35\n")
    work, text = play(binary, root, "startup", (1280, 720), 440, replay=script, rate=60,
                      capture=[315, 374, 402, 432], dt=0.05, deterministic=True)
    if (text.count("ChangePage Transient.FEOptionsPage") != 1
            or re.findall(r"^HP1: saved frame limit (\d+) FPS$", text, re.M) != ["30", "60", "30"]):
        raise RuntimeError(f"FPS cap controls did not step in both directions in {work}")
    ini, = (work / "Home").rglob("HP.ini")
    if re.findall(r"^FrameRateLimit=(.*)$", ini.read_text(encoding="latin1"), re.M) != ["30"]:
        raise RuntimeError(f"The final FPS limit did not persist in {ini}")
    # The digits occupy the center of the control. Capture at rest after
    # each change, far from the pointer, arrows and diagnostic counters.
    digits = [image(work, n).crop((511, 85, 552, 109)).tobytes() for n in (374, 402, 432)]
    if digits[0] != digits[2] or digits[0] == digits[1]:
        raise RuntimeError(f"The displayed FPS value did not follow the setting in {work}")
    for n in (315, 432):
        frame = image(work, n)
        if not all(frame.crop((x, 0, x + 144, 660)).getbbox() for x in (0, 1136)):
            raise RuntimeError(f"Missing widescreen artwork at frame {n} in {work}")

    # Exercise the private override path with synthetic pixels only. A bad
    # title should fall back independently of a good Options background.
    from io import BytesIO
    from PIL import Image
    paper = BytesIO()
    Image.new("RGB", (640, 360), (0, 255, 0)).save(paper, format="BMP")
    # Use plain synthetic cards to exercise the real splash order and the
    # entire viewport. The timeout and the subsequent clicks are unchanged.
    cards = {}
    for name, color in [("ea.png", (255, 0, 0)), ("wb.png", (0, 0, 255))]:
        buf = BytesIO()
        Image.new("RGBA", (640, 360), (*color, 255)).save(buf, format="PNG")
        cards[name] = buf.getvalue()
    toggle = ("tick 0.05\nidle 320\nmouse 510 591\nidle 2\npress LeftMouse\nidle 27\n"
              "mouse 938 97\nidle 3\npress LeftMouse\nidle 31\npress LeftMouse\n"
              "idle 31\npress LeftMouse\nidle 35\n")
    art, log = play(binary, root, "startup", (1280, 720), 448, replay=toggle, rate=60,
                    capture=[30, 171, 315, 345, 375, 408, 440], dt=0.05, deterministic=True,
                    menu_art={**cards, "title.bmp": b"BM", "options.bmp": paper.getvalue()})
    for tick, color in [(30, (255, 0, 0)), (171, (0, 0, 255))]:
        frame = image(art, tick)
        if any(frame.getpixel(xy) != color for xy in ((1, 1), (640, 360), (1278, 670))):
            raise RuntimeError(f"Opening image missing or out of order at {tick} in {art}")
    if image(art, 315).crop((0, 0, 1280, 640)).tobytes() != image(work, 315).crop((0, 0, 1280, 640)).tobytes():
        raise RuntimeError(f"Malformed artwork changed the title in {art}")
    options = image(art, 345)
    if (options.getpixel((60, 50)) != (0, 255, 0)
            or any(options.getpixel(p) == (0, 255, 0) for p in [(543, 140), (798, 144), (431, 375)])):
        raise RuntimeError(f"Missing paper, value fields or slider track in {art}")
    if re.findall(r"^HP1: saved FPS counter (\w+)$", log, re.M) != ["true", "false", "true"]:
        raise RuntimeError(f"FPS counter didn't respond to all three clicks in {art}")
    ini, = (art / "Home").rglob("HP.ini")
    if re.findall(r"^ShowFPS=(.*)$", ini.read_text(encoding="latin1"), re.M) != ["True"]:
        raise RuntimeError(f"FPS counter didn't persist in {ini}")
    region = (1216, 6, 1280, 41)
    off = options.crop(region).tobytes()
    for tick, visible in [(375, True), (408, False), (440, True)]:
        if (image(art, tick).crop(region).tobytes() != off) != visible:
            raise RuntimeError(f"FPS counter visibility mismatch at frame {tick} in {art}")


def options_scale(binary, root):
    # 960 pixels high selects the retail 2x faces. Test both a 4:3 canvas
    # and a wider desktop, then check fractional and higher scale factors.
    for width, height in ((1280, 960), (1920, 960), (1920, 1080), (2560, 1440), (3840, 2160)):
        scale = height / 720
        x, y = round(width / 2 + 17 * scale), round(591 * scale)
        script = f"tick 0.05\nidle 320\nmouse {x} {y}\nidle 2\npress LeftMouse\nidle 100\n"
        work, text = play(binary, root, "startup", (width, height), 400, replay=script, capture=[399])
        if "ChangePage Transient.FEOptionsPage" not in text:
            raise RuntimeError(f"Missed the Options page in {work}")
        frame = image(work, 399)
        if frame.size != (width, height):
            raise RuntimeError(f"Incorrect viewport in {work}")
        options_labels(frame)
        print(f"Options labels fit at {width}x{height}", flush=True)


RATES = (30, 60, 90, 120, 144, 165, 240)


def independence(binary, root):
    reference = None
    # Replay events are read after each simulation tick. Fidelity uses the
    # one-based render count after the last step for that frame.
    script = "tick 0.016666667\nidle 60\nhold Up 60\nidle 66\n"
    for rate in (60, 30, 90, 120, 144, 165, 240):
        indices = [n * rate for n in (1, 2, 3)]
        work, _ = play(binary, root, "Lev3_DungeonB", (960, 720), rate * 3 + 1,
                       replay=script, dt=1/rate, timeline=True, checkpoints=indices)
        points = json.loads((work / "flight.json").read_bytes())["checkpoints"]
        if [p["tick"] for p in points] != indices:
            raise RuntimeError(f"Missing simulation checkpoints in {work}")
        players = []
        for point in points:
            player, = [a for a in point["actors"]["value"] if a["class"] == "HarryPotter.Harry"]
            players.append(player)
        if players[0]["location"] == players[1]["location"]:
            raise RuntimeError(f"Forward input did not move the player in {work}")
        if reference is None:
            reference = players
        if players != reference:
            raise RuntimeError(f"Player diverged at {rate} Hz in {work}: {players} vs {reference}")


def jump_timing(binary, root):
    reference = None
    script = "tick 0.016666667\nidle 60\npress RightMouse\nidle 110\nhold Down 240\nidle 60\n"
    for rate in RATES:
        # Every tested render rate has an integral number of frames per third.
        indices = [n * rate // 3 for n in (3, 4, 6, 12, 15, 18, 20)]
        work, _ = play(binary, root, "Lev3_DungeonB", (1280, 720), 7 * rate,
                       replay=script, dt=1/rate, timeline=True, checkpoints=indices)
        points = json.loads((work / "flight.json").read_bytes())["checkpoints"]
        if [p["tick"] for p in points] != indices:
            raise RuntimeError(f"Missing jump observations in {work}")
        players = []
        for point in points:
            player, = [a for a in point["actors"]["value"] if a["class"] == "HarryPotter.Harry"]
            players.append(player)
        start, up, landed, moving, falling, stopped, held = players
        if not (up["location"][2] > start["location"][2] == landed["location"][2]
                and up["velocity"][2] > 0 and landed["velocity"][2] == 0
                and moving["velocity"][1] < 0 and falling["velocity"][2] < 0
                and stopped["location"][2] < landed["location"][2]
                and stopped["location"][1:] == held["location"][1:]
                and stopped["velocity"][1:] == held["velocity"][1:] == [0, 0]):
            raise RuntimeError(f"Missing jump, landing, drop or blocking contact in {work}")
        if reference is None:
            reference = players
        if players != reference:
            raise RuntimeError(f"Jump or collision diverged at {rate} Hz in {work}")


def gameplay_timing(binary, root):
    cases = [
        ("Lev3_DungeonB", "harry0", "LeftMouse", "playeraiming"),
        ("Lev_Tut2", "BroomHarry0", "A", "Boost"),
        ("Quid_HuffleA", "BroomHarry0", "A", "FlyingOnPath"),
        ("Lev3_Lumos", "Harry3", "LeftMouse", "CutMovingTo"),
    ]
    for level, pawn, key, expected in cases:
        reference = None
        script = f"tick 0.016666667\nidle 60\nhold {key} 120\nidle 66\n"
        for rate in (60, 30, 240):
            indices = [n * rate for n in (1, 2, 3, 4)]
            work, _ = play(binary, root, level, (1280, 720), 4 * rate + 1, replay=script,
                           dt=1/rate, timeline=True, checkpoints=indices)
            points = json.loads((work / "flight.json").read_bytes())["checkpoints"]
            if [p["tick"] for p in points] != indices:
                raise RuntimeError(f"Missing {level} observations in {work}")
            states = []
            for point in points:
                actor, = [a for a in point["actors"]["value"] if a["id"] == f"{level}.{pawn}"]
                animation, = [a for a in point["animation"]["value"] if a["id"] == actor["id"]]
                states.append((actor, animation))
            if not any(expected in (a["state"], b["sequence"]) for a, b in states):
                raise RuntimeError(f"Missing {expected} in {work}")
            if reference is None:
                reference = states
            if states != reference:
                raise RuntimeError(f"{level} motion or animation diverged at {rate} Hz in {work}")


def live_clock(text, ticks, work):
    samples = re.findall(r"^<HP1_CLOCK> tick=(\d+) wall=([\d.]+) level=([\d.]+) fixed_delta=0$", text, re.M)
    if [int(n) for n, _, _ in samples] != list(range(ticks)):
        raise RuntimeError(f"Missing real-time level samples in {work}")
    clock = [float(level) for _, _, level in samples]
    for a, b in zip(clock, clock[1:]):
        steps = (b - a) * 60
        if not 0 <= round(steps) <= 8 or abs(steps - round(steps)) > 1e-4:
            raise RuntimeError(f"Unexpected level time step {steps} in {work}")
    return clock


def realtime_gameplay(binary, root, *, quidditch=False):
    # Keep the same callback and level-clock checks on the ground and in
    # flight. The Quidditch opening gives us a continuously moving camera.
    level, pawn, action = "Lev3_DungeonB", "HarryPotter.Harry", "hold Up 60"
    report = "realtime.json"
    if quidditch:
        level, pawn, action = "Quid_HuffleA", "HarryPotter.BroomHarry", "hold A 240"
        report = "realtime-quidditch.json"
    output = Path(os.environ["HP2_ARTIFACT_DIR"]) / report
    samples = []
    cases = [((1920, 1080), rate, False) for rate in (*RATES, 0)]
    cases += [((1920, 1080), 0, True), ((2560, 1440), 0, False), ((3840, 2160), 0, False)]
    if quidditch:
        cases.append(((2520, 1080), 0, False))
    for size, rate, vsync in cases:
        ticks = max(240, 3 * (rate or 240))
        # Fidelity captures after the tick. The last capture must follow the
        # last sampled callback start, outside every measured interval.
        work, text = play(binary, root, level, size, ticks, rate=rate,
                          replay=f"tick 0.016666667\nidle 25\n{action}\nidle 3600\n",
                          checkpoints=(2, ticks), vsync=vsync, live=True, timeline=True)
        points = json.loads((work / "flight.json").read_bytes())["checkpoints"]
        if [p["tick"] for p in points] != [2, ticks]:
            raise RuntimeError(f"Missing movement checkpoints in {work}")
        locations = []
        for point in points:
            player, = [a for a in point["actors"]["value"] if a["class"] == pawn]
            if quidditch:
                if player["id"] != f"{level}.BroomHarry0" or player["state"] != "FlyingOnPath":
                    raise RuntimeError(f"Missing opening flight in {work}")
                animation, = [a for a in point["animation"]["value"] if a["id"] == player["id"]]
                if animation["sequence"] in ("", "None"):
                    raise RuntimeError(f"Missing flight animation in {work}")
            locations.append(player["location"])
        if locations[0] == locations[1]:
            raise RuntimeError(f"No movement in {work}")
        result = timings(work / "player.log")
        mode = "Fifo" if vsync else "Immediate"
        if result["targets"] != [rate] or result["presentation"] != [(mode, mode)]:
            raise RuntimeError(f"Unexpected pacing configuration in {work}")
        warmup = result["warmup_frames"]
        clock = live_clock(text, ticks, work)[warmup:]
        starts = [int(t) for t in re.findall(r"^<HP2_NATIVE_PACING> .*?callback_start_ns=(\d+)", text, re.M)]
        if len(starts) != ticks:
            raise RuntimeError(f"Missing callbacks in {work}")
        # Delta is sampled just before each callback. Quantization to the
        # simulation grid contributes less than one step between endpoints.
        wall = [(t - starts[warmup]) / 1e9 for t in starts[warmup:]]
        drift = max(abs(t - (level - clock[0])) for t, level in zip(wall, clock))
        samples.append(dict(size=size, limit=rate, vsync=vsync, directory=work.name,
                            seconds=wall[-1], game_seconds=clock[-1] - clock[0],
                            max_drift_ms=drift * 1000, **result))
        output.write_text(json.dumps(samples, indent=2) + "\n")
        if wall[-1] < 1 or drift > 2 / 60:
            raise RuntimeError(f"Level clock drift or short sample in {work}: {samples[-1]}")


def high_refresh(binary, root):
    output = Path(os.environ["HP2_ARTIFACT_DIR"]) / "cadence.json"
    samples = []
    for rate, vsync in [(r, False) for r in (*RATES, 0)] + [(0, True)]:
        work, _ = play(binary, root, "Lev3_DungeonB", (1280, 720), 240,
                       dt=1/(rate or 240), rate=rate, vsync=vsync, live=True, timeline=True)
        result = timings(work / "player.log")
        samples.append(dict(limit=rate, vsync=vsync, directory=work.name, **result))
        output.write_text(json.dumps(samples, indent=2) + "\n")
        if result["targets"] != [rate]:
            raise RuntimeError(f"Expected {rate} FPS cap in {work}, got {result['targets']}")
        expected = "Fifo" if vsync else "Immediate"
        if result["presentation"] != [(expected, expected)]:
            raise RuntimeError(f"Expected {expected} in {work}, got {result['presentation']}")


if __name__ == "__main__":
    binary, root = map(Path, sys.argv[1:3])
    mode = sys.argv[3]
    if mode == "widescreen_projection":
        projection(binary, root)
    elif mode == "render_compare":
        compare_rendering(binary, root, Path(sys.argv[4]))
    elif mode == "frame_independence":
        independence(binary, root)
    elif mode == "jump_timing":
        jump_timing(binary, root)
    elif mode == "gameplay_timing":
        gameplay_timing(binary, root)
    elif mode == "realtime_gameplay":
        realtime_gameplay(binary, root)
    elif mode == "realtime_quidditch":
        realtime_gameplay(binary, root, quidditch=True)
    elif mode == "high_refresh":
        high_refresh(binary, root)
    elif mode == "options_scale":
        options_scale(binary, root)
    elif mode == "fps_menu":
        fps_menu(binary, root)
    elif mode in ("ui_alignment", "mouse_accuracy"):
        menu(binary, root, mode == "mouse_accuracy")
    else:
        raise ValueError(mode)
