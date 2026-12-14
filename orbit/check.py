"""Verify the timing contract and optionally draw representative frames of all four cuts."""
import argparse
import json
import os
from pathlib import Path
import subprocess
import sys
import numpy as np
from audio_features import DURATION, prepare
from render_mv import ROOT, VERSIONS, build


def check_timeline():
    rows = json.loads(Path("timeline.json").read_text(encoding="utf8"))
    assert len(rows) == 90
    assert [r["i"] for r in rows] == list(range(72)) + list(range(74, 92))
    end = 0.0
    for row in rows:
        words = row["words"]
        assert end <= row["start"] <= words[0] and words == sorted(words)
        assert words[-1] < row["finish"] < row["end"] <= DURATION
        end = row["end"]
    from live_plan import plan
    assert len(plan) == 8
    previous = 0
    for s in plan:
        assert previous <= s.start < s.tap < s.drop < s.end <= DURATION
        previous = s.end
        print(f"{s.slug:10} RUN {round(s.tap*60):5}  CUT {round(s.drop*60):5}")
    print(f"{len(rows)} caption cues, {sum(len(r['words']) for r in rows)} word cues.")


def frames(version):
    from live_plan import plan
    from vocal_lines import lines
    moments = [(x.start+x.end)/2 for x in lines] + [18.36, 140.1, 197.1, 210.7]
    # Exercise both sides of the cut. No source song or lyrics required.
    for s in plan:
        moments.extend((s.tap-.02, s.tap+.02, s.drop-.02, s.drop+.02))
    e, draw = build(version, 640, 360, 1.)
    samples = []
    for t in sorted(moments):
        draw(t)
        pixels = np.frombuffer(e.out.read(components=3), np.uint8)
        samples.append(pixels[::79].astype(float))
    frames = np.stack(samples)
    if np.median(frames.std(axis=1)) < 3 or frames.std(axis=0).mean() < 3:
        raise RuntimeError(f"No visible animation in {version}")
    print(f"{version}: {len(frames)} frames drawn")


if __name__ == "__main__":
    os.chdir(ROOT)
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--draw", action="store_true")
    p.add_argument("--one", choices=VERSIONS, help=argparse.SUPPRESS)
    args = p.parse_args()
    if args.one:
        frames(args.one)
    else:
        prepare()
        check_timeline()
        if args.draw:
            for v in VERSIONS:
                subprocess.run([sys.executable, __file__, "--one", v], check=True)
