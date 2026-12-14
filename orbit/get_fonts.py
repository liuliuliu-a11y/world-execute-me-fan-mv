"""Download and verify the exact fonts used by the renderer. No system install."""
import argparse
from hashlib import sha256
from pathlib import Path
from urllib.request import urlopen

BASE = "https://raw.githubusercontent.com/google/fonts/main/ofl/"
FONTS = {
    "mono": ("spacemono/SpaceMono-Regular.ttf",
             "95837e182baeeada83368f7748db28357f0a1b75c6b84ff7065b5edf933c8e18"),
    "sans": ("manrope/Manrope%5Bwght%5D.ttf",
             "3ae11c49db0455a3cc33e37d380f20fdb8c7f8b41dc07625c177e3d87a9d6ae6"),
    "serif": ("bodonimoda/BodoniModa-Italic%5Bopsz,wght%5D.ttf",
              "dfff1619f8f6871c6372f8855b67211f9a73b4e93d45aca868cd8f46a48622de"),
    "display": ("anton/Anton-Regular.ttf",
                "a4ba3a92350ebb031da0cb47630ac49eb265082ca1bc0450442f4a83ab947cab"),
    "cjk": ("notosanssc/NotoSansSC%5Bwght%5D.ttf",
            "a3041811a78c361b1de50f953c805e0244951c21c5bd412f7232ef0d899af0da"),
}
CACHE = Path(__file__).resolve().parent / "tmp"


def prepare(cjk=False):
    CACHE.mkdir(exist_ok=True)
    for name, (path, expected) in FONTS.items():
        if name == "cjk" and not cjk:
            continue
        target = CACHE / f"{name}.ttf"
        if target.is_file():
            if sha256(target.read_bytes()).hexdigest() == expected:
                continue
            raise ValueError(f"Check or move the existing file {target} first.")
        print(f"Google Fonts: {path}", flush=True)
        with urlopen(BASE + path, timeout=90) as source:
            contents = source.read()
        if sha256(contents).hexdigest() != expected:
            raise ValueError(f"Unexpected font digest for {path}. Check the upstream revision.")
        target.write_bytes(contents)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cjk", action="store_true", help="include Noto Sans SC for subtitles")
    prepare(parser.parse_args().cjk)
