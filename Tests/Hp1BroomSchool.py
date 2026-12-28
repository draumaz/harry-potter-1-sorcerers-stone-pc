"""Play through broom school using only the original title menu and retail bindings."""

import json
import sys
from pathlib import Path

from Hp1Campaign import checkpoints
from Hp1Display import RATES, image
from Hp1Flipendo import from_menu, through_challenge


def flight_controls():
    # Each number is a key press at a 60 Hz input frame. A suffix such as
    # +14 holds that key for fourteen frames in total. Rows may overlap
    # so the player can climb, turn and accelerate independently.
    presses = {
        "Left": """
            4030+5 4066 4121 4134+11 4190 4210 4276 4281+35 4337 4370+10 4402 4451 4463+39 4523
            4552+20 4576 4623+29 4671 4783 4803 4809+4 4863 4899 4907+36 4982 5016 5024+60 5199 5281
            5300 5304+14 5322 5390 5401+18 5433 5482 5492+42 5543 5589 5650 5678 5683+59 5808 5904
            5928 6009+5 6039 6118 6133+32 6230 6245+34 6304 6341 6347+28 6379 6487 6589 6623 6632+20
            6683 6746 6760+44 6894 6901+33 6948 7003 7010+5 7019 7102 7211 7252 7262+40 7303 7365+21
            7407 7424+36 7489 7553 7566 7698 7822 7855 7862+40 7935 7980 7991+54 8077 8112 8119+26
            8187 8215 8342 8383 8471 8489 8661+29 8735 8867 8887 8967 8991 9118 9134 9193 9280 9354
            9454 9559 9583 9587+3 9607 9634 9636+7 9650 9692+10 9791+17 9809 9866+12 9879 10012
            10030 10032+56 10131 10175 10186+28 10322 10426 10445 10447+7 10570 10605 10614+45 10688
            10737 10749+19 10769 10875 10886+34 10981 10998+16 11095 11116 11188 11203+14 11251
            11261+65 11415 11421+30 11472 11522 11628 11651 11736 11747+59 11807 11833 11917+42
            11970 12002+6 12075 12095+53 12200 12221 12304 12400 12482 12504 12554 12576
        """,
        "Right": """
            4106 4129 4202 4212+25 4253 4362 4438 4458 4545 4699 4708+15 4742 4797 4888 4906 5006
            5023 5195 5205+16 5244 5294 5376 5397 5471 5488 5583 5594+6 5605 5669 5800 5813+7 5865
            5920 5934+5 6098 6127 6238 6334 6475 6494 6496+4 6539 6613 6630 6729 6754 6898 6996 7009
            7085 7110 7116 7158 7240 7259 7417 7536 7561 7687 7705 7708+5 7781 7845 7967 7987 8103
            8118 8207 8219+10 8250 8371 8390 8393+5 8401 8482 8492+16 8522 8562+99 8726 8736+14 8880
            8890+3 8921 8983 8995+3 9096 9128 9136+16 9158 9196+36 9263 9289+26 9320 9348 9362+34
            9419 9461 9465+4 9575 9625 9683 9987 10023 10161 10182 10330 10336+20 10358 10438 10595
            10611 10723 10744 10881 10990 11109 11119+13 11134 11196 11254 11329 11332+7 11406 11511
            11528 11531+12 11565 11643 11655+2 11740 11836 11845+19 11867 12000 12083 12214 12224+8
            12286 12312 12317+5 12392 12407+6 12450 12497 12509+4 12569
        """,
        "Up": """
            4049+18 6027+22 6132+42 6242+38 6362+16 7015+21 7570+21 7712+62 7866+7 8397+43 8496+37
            8665+2 8740+23 9293+23 9366+41 9469+17 9591+15 9795 10036+17 10340+14 10451+21 11123+9
            11207+2 11337+7 11425+14 11535+47 11659+29 11751+34 11849+23 12228+28 12321+23 12411+10
        """,
        "Down": """
            6570+14 6755+19 6905+17 7268+26 7368+16 7428+44 7995+20 8123+32 8223+42 8566+8 8894+41
            8999+48 9140+2 9640+5 9697+2 9870+11 10190+7 10618+28 10753+57 11002+45 11265+2 11921+23
            12006+24 12095+59 12513
        """,
        "A": """
            4148+39 4411+24 4581+39 4756+24 4821+39 4945+34 5110+82 5254+24 5325+48 5436+32 5546+34
            5608+39 5758+39 5946+60 6308+23 6512+24 6543+24 7121+34 7169+39 7311+51 7499+34 7785+34
            7908+24 7940+24 8050+24 8444+24 8536+23 8699+24 8940+24 9166+24 9427+24 9716+72 9824+39
            10094+34 10134+24 10217+102 10368+55 10661+24 10696+24 10923+55 11146+39 11224+24
            11484+24 11880+34 11973+24 12038+34 12163+34 12350+39 12455+24 12527+24
        """,
    }
    keys = {}
    for key, row in presses.items():
        for entry in row.split():
            start, _, count = entry.partition("+")
            start = int(start)
            end = start + int(count or 1)
            for frame in range(start, end):
                keys.setdefault(frame, set()).add(key)
            keys.setdefault(end, set())
    return keys


def broom_school(binary, root, files):
    # Observe every next-to-hit state in order. The last hoop must be
    # disappearing when the referee passes the player, before time expires.
    order = [*range(82, 93), 104, 114, *range(105, 114), *range(120, 125),
             *range(115, 120), 125, *range(127, 154), 160, 154, 155, 161,
             *range(156, 160), *range(162, 176)]
    steps = [3970, 4030, 4130, 4226, 4290, 4386, 4482, 4546, 4642, 4706, 4834,
             4930, 5026, 5154, 5218, 5314, 5410, 5500, 5602, 5698, 5826, 5954,
             6018, 6146, 6242, 6370, 6498, 6658, 6786, 6914, 7010, 7138, 7266,
             7394, 7458, 7586, 7714, 7874, 8002, 8130, 8226, 8400, 8514, 8578,
             8674, 8738, 8898, 9026, 9154, 9218, 9314, 9378, 9474, 9602, 9634,
             9698, 9794, 9890, 10050, 10210, 10370, 10498, 10626, 10770, 10914,
             11010, 11138, 11234, 11266, 11330, 11426, 11538, 11650, 11746,
             11874, 11938, 12034, 12130, 12226, 12322, 12418, 12514]
    hoops = dict(zip(steps, order, strict=True))
    handoff = {2250: ("GameIntro", "CutIdleing"), 12599: ("GamePass", "PlayerWalking"),
               12670: ("GamePass", "CutAnimating"), 13050: ("GameExit", "CutIdleing"),
               13535: ("GameExit", "CutIdleing")}
    arrival = {13858: "CutMovingTo", 14021: "PlayerWalking", 14599: "PlayerWalking"}
    work, saved, samples = from_menu(
        binary, root, files, "idle 12500\n", sorted({*steps, *handoff, *arrival}),
        (2250, 4030, 5500, 7458, 8400, 10498, 11538, 12130, 12514, 12599, 12670,
         13050, 13858, 14021),
        14600, (), (1, 0, 30, -1), keys=flight_controls(), map_metadata=b"\x09LEV_TUT3\0",
        progress_frames=6, pawn="BroomHarry save0.BroomHarry0")
    for tick, actors in samples.items():
        if tick in arrival:
            if (any(key.startswith("save0.") for key in actors)
                    or actors["Lev_Tut3.Harry1"]["state"] != arrival[tick]):
                raise RuntimeError(f"Unexpected arrival from flight at {tick} in {work}")
            continue
        expected = handoff.get(tick, ("GameTrial", "PlayerWalking"))
        if (actors["save0.BroomPracticeReferee0"]["state"],
                actors["save0.BroomHarry0"]["state"]) != expected:
            raise RuntimeError(f"Unexpected flight or referee state at {tick} in {work}")
        active = [name for name, actor in actors.items() if actor["state"] == "HoopNextToHit"]
        hoop = 82 if tick == 2250 else hoops.get(tick)
        if active != ([] if hoop is None else [f"save0.BroomHoopStage{hoop}"]):
            raise RuntimeError(f"Unexpected active hoops {active} at {tick} in {work}")
        if tick >= 12599:
            last = "HoopDisappearing" if tick == 12599 else "HoopInvisible"
            if actors["save0.BroomHoopStage175"]["state"] != last:
                raise RuntimeError(f"Last hoop did not clear at {tick} in {work}")
    return saved


def check_flight_images(reference, work, width, rate, steps, indices):
    from PIL import ImageChops, ImageStat
    errors = {}
    for step, index in zip(steps, indices, strict=True):
        frame = image(work, index)
        if frame.size != (width, 480) or not frame.getbbox():
            raise RuntimeError(f"Empty or mis-sized flight capture at step {step} in {work}")
        expected = reference.setdefault(step, frame)
        error = max(ImageStat.Stat(ImageChops.difference(frame, expected)).mean)
        if error > 1.0:
            raise RuntimeError(f"Flight channel error {error:.4f} at step {step}, {rate} Hz in {work}")
        errors[step] = error
    return errors


def compare_flights(binary, root, files, cases, report):
    # Compare only whole simulation boundaries at every tested rate. The
    # input timeline stays at 60 Hz, even for 30 Hz catch-up and 165 Hz.
    steps = [2260, 3000, 3960, 4000, 4560, 5180, 5600, 6500, 7820, 8800, 10000, 11200,
             11660, 12260, 12560, 12660, 13060, 13560, 13900, 14060, 14520]
    captures = (2260, 3960, 4000, 5600, 7820, 10000, 11660, 12260, 12560, 12660, 13560, 14060)
    reference = None
    results = []
    images = {}
    compare_images = len({width for width, _ in cases}) == 1
    for width, rate in cases:
        if any(step * rate % 60 for step in steps):
            raise ValueError(f"Flight checkpoints must land on whole frames at {rate} Hz")
        ticks = [step * rate // 60 for step in steps]
        # Fidelity counts completed ticks, FrameCapture numbers blits from
        # zero. The slot load replaces a normal blit except at 30 Hz, when
        # it occurs on the intermediate simulation step with no client blit.
        slot_blits = int(rate == 30)
        indices = [step * rate // 60 - 1 + slot_blits for step in captures]
        work, saved, actors = from_menu(
            binary, root, files, "idle 12600\n", ticks, indices,
            14600 * rate // 60, (), (1, 0, 30, -1), keys=flight_controls(),
            map_metadata=b"\x09LEV_TUT3\0", pawn="BroomHarry save0.BroomHarry0",
            progress_frames=6, rate=rate, trace_rng=True, width=width)
        for step, phase in ((2260, "GameIntro"), (4000, "GameTrial"), (12560, "GameTrial"),
                            (12660, "GamePass"), (13560, "GameExit")):
            if actors[step * rate // 60]["save0.BroomPracticeReferee0"]["state"] != phase:
                raise RuntimeError(f"Expected {phase} at step {step} in {work}")
        if actors[ticks[-1]]["Lev_Tut3.Harry1"]["state"] != "PlayerWalking":
            raise RuntimeError(f"Control did not return after the lesson in {work}")
        rng = json.loads((work / "rng.json").read_bytes())
        if not rng["enabled"] or len(rng["outputs"]) != 400 or rng["call_count"] <= 400:
            raise RuntimeError(f"Missing broom RNG trace in {work}")
        stream = rng["seed"], rng["call_count"], rng["outputs"]
        records = checkpoints(work, ticks)
        if reference is None:
            reference = records, stream, saved
        else:
            original, rng_60, slot_60 = reference
            for step, left, right in zip(steps, original, records, strict=True):
                for field in ("actors", "audio", "animation", "camera"):
                    if left[field] != right[field]:
                        raise RuntimeError(f"{field} diverged at step {step}, {width}x480 at {rate} Hz in {work}")
            if stream != rng_60 or saved != slot_60:
                raise RuntimeError(f"Random trace or saved slot diverged at {width}x480, {rate} Hz in {work}")
        row = dict(rate=rate, width=width, directory=work.name, checkpoints=len(steps),
                   rng_calls=rng["call_count"], simulation_steps=14600,
                   capture_indices=dict(zip(captures, indices, strict=True)))
        if compare_images:
            row["channel_errors"] = check_flight_images(images, work, width, rate, captures, indices)
        results.append(row)
        (work.parent / report).write_text(json.dumps(results, indent=2) + "\n")


def compare_lesson(binary, root, files, mode):
    if mode == "--timing":
        cases = [(640, 60), *((640, r) for r in RATES if r != 60)]
        compare_flights(binary, root, files, cases, "broom-timing.json")
    elif mode == "--aspect":
        cases = [(w, 60) for w in (640, 1120, 854, 768, 1706)]
        compare_flights(binary, root, files, cases, "broom-aspect.json")
    else:
        raise ValueError(f"Unknown comparison {mode}")


if __name__ == "__main__":
    binary, root = map(Path, sys.argv[1:3])
    if sys.argv[3:] in (["--timing"], ["--aspect"]):
        compare_lesson(binary, root, through_challenge(binary, root), sys.argv[3])
    elif len(sys.argv) == 3:
        broom_school(binary, root, through_challenge(binary, root))
    else:
        raise SystemExit("Expected a player, data root and optional --timing or --aspect")
