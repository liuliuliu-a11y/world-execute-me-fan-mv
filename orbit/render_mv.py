"""Render the four editions from the same 60 fps clock."""
import argparse
import os
from pathlib import Path
import shutil
import subprocess
import time

from audio_features import DURATION, prepare

FPS = 60
FRAMES = round(DURATION * FPS)
VERSIONS = ("live", "code", "bilingual", "original")
ROOT = Path(__file__).resolve().parent


def build(version, w, h, aa):
    if version in ("live", "code"):
        if version == "live":
            from live_core import Engine
        else:
            from ions import Engine
        e = Engine(w, h)
        return e, e.draw

    from engine import Engine
    from vocal_overlay import Overlay
    if version == "bilingual":
        from vocal_score import scene
    else:
        from score import scene
    e = Engine(w, h, aa, 3072)
    overlay = Overlay(e.ctx) if version == "bilingual" else None

    def frame(seconds):
        e.begin(seconds)
        scene(e)
        e.render(False)
        if overlay is not None:
            overlay.draw(e.time)
    return e, frame


def encoder(args, target, w, h, first, count):
    cmd = ["ffmpeg", "-nostdin", "-v", "error", "-n",
           "-f", "rawvideo", "-pixel_format", "rgba", "-video_size", f"{w}x{h}",
           "-framerate", str(FPS), "-i", "pipe:0"]
    if args.audio:
        cmd += ["-ss", str(first / FPS), "-i", str(args.audio),
                "-map", "0:v:0", "-map", "1:a:0", "-af", "volume=-3.4dB,apad",
                "-c:a", "aac", "-ar", "44100", "-ac", "2", "-b:a", "256k"]
    else:
        cmd += ["-an"]
    cmd += ["-t", str(count / FPS), "-vf",
            "vflip,scale=out_color_matrix=bt709:in_range=pc:out_range=tv:flags=accurate_rnd+full_chroma_int,format=yuv420p"]
    if args.nvenc:
        cmd += ["-c:v", "h264_nvenc", "-preset", "p6", "-tune", "hq", "-rc", "vbr",
                "-cq", "18", "-b:v", "0", "-spatial-aq", "1", "-rc-lookahead", "24"]
    else:
        cmd += ["-c:v", "libx264", "-preset", "medium", "-crf", "17"]
    return cmd + ["-g", "120", "-color_primaries", "bt709", "-color_trc", "bt709",
                  "-colorspace", "bt709", "-video_track_timescale", "60000",
                  "-movflags", "+faststart", str(target)]


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--version", choices=VERSIONS, default="live")
    p.add_argument("--audio", type=Path, help="your local, time-aligned soundtrack")
    p.add_argument("--start", type=float, default=0.0, help="seconds from start of song")
    duration = p.add_mutually_exclusive_group()
    duration.add_argument("--duration", type=float, default=10.0, help="seconds to render")
    duration.add_argument("--full", action="store_true", help="continue to the final frame")
    p.add_argument("--width", type=int, default=1280, help="16:9 width divisible by 32")
    p.add_argument("--aa", type=float, default=1.5, choices=(1., 1.5, 2.), help="3D supersampling")
    p.add_argument("--nvenc", action="store_true", help="use the NVIDIA H.264 encoder")
    p.add_argument("--out", type=Path, help="new MP4 file, relative to the calling folder")
    args = p.parse_args()
    if shutil.which("ffmpeg") is None:
        p.error("ffmpeg must be on PATH")
    first = round(args.start * FPS)
    count = FRAMES - first if args.full else min(round(args.duration * FPS), FRAMES - first)
    if args.start < 0 or count < 1:
        p.error("Choose a non-empty interval inside the 212.35 second animation")
    w = args.width
    if not 320 <= w <= 3840 or w % 32:
        p.error("Choose a width between 320 and 3840 divisible by 32")
    h = w*9//16
    if args.audio:
        args.audio = args.audio.resolve(strict=True)
    target = args.out.resolve() if args.out else ROOT / "renders" / f"{args.version}-{first}-{first+count}.mp4"
    if target.suffix.lower() != ".mp4" or target.exists():
        p.error(f"Choose a new --out path with .mp4 extension. Current path: {target}")
    target.parent.mkdir(parents=True, exist_ok=True)
    os.chdir(ROOT)
    from get_fonts import CACHE, FONTS
    need_cjk = args.version != "original" and (CACHE/"lyrics.json").is_file()
    if any(not (CACHE/f"{name}.ttf").is_file() for name in FONTS if name != "cjk" or need_cjk):
        p.error("Run python get_fonts.py" + (" --cjk" if need_cjk else "") + " first.")
    prepare(args.audio)
    e, draw = build(args.version, w, h, args.aa)
    print(f"{args.version} | {w}x{h} | {count} frames | {e.ctx.info['GL_RENDERER']}", flush=True)
    partial = target.with_name(f".{target.stem}-{os.getpid()}.partial.mp4")
    proc = subprocess.Popen(encoder(args, partial, w, h, first, count), stdin=subprocess.PIPE)
    start = time.monotonic()
    try:
        for j in range(count):
            draw((first+j+.25)/FPS)
            proc.stdin.write(e.out.read(components=4))
            if (j+1) % 240 == 0:
                print(f"{j+1}/{count} | {(j+1)/(time.monotonic()-start):.1f} fps", flush=True)
    finally:
        try:
            proc.stdin.close()
        finally:
            status = proc.wait()
    if status:
        raise RuntimeError(f"ffmpeg exited with status {status}")
    if target.exists():
        raise FileExistsError(target)
    partial.rename(target)
    print(target)


if __name__ == "__main__":
    main()
