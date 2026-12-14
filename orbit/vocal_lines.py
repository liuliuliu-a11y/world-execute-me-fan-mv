"""Shared timed captions. Only cue positions are distributed with the animation."""
from pathlib import Path
import re, json, math, bisect
from dataclasses import dataclass
from functools import lru_cache
import numpy as np
from PIL import Image, ImageFont, ImageDraw, ImageFilter
from engine import uniforms
import moderngl as gl


@dataclass
class Phrase:
    i: int
    en: str
    cn: str
    words: list
    start: float
    end: float
    finish: float


def cjk_font():
    return "tmp/cjk.ttf"


def score():
    timeline = json.loads(Path("timeline.json").read_text(encoding="utf8"))
    path = Path("tmp/lyrics.json")
    captions = json.loads(path.read_text(encoding="utf-8-sig")) if path.exists() else {}
    known = {str(item["i"]) for item in timeline}
    if not isinstance(captions, dict) or captions.keys() - known:
        raise ValueError("Expected a JSON object keyed by cue IDs present in timeline.json")
    result = []
    for cue in timeline:
        key = str(cue["i"])
        en, cn = "", ""
        if key in captions:
            en = captions[key]["en"].strip()
            cn = captions[key]["cn"].strip()
            if not en or not cn or max(len(en), len(cn)) > 200 or "\n" in en + cn:
                raise ValueError(f"Cue {key}: supply one short line in each language")
            if len(en.split()) != len(cue["words"]):
                raise ValueError(f"Cue {key}: expected {len(cue['words'])} English words")
        result.append(Phrase(en=en, cn=cn, **cue))
    return result


lines = score()
indices = [p.start for p in lines]


def current(t):
    k = bisect.bisect_right(indices, t) - 1
    return None if k < 0 or t >= lines[k].end else lines[k]


def tc(t):
    m = round(1000*t)
    return f"{m//3600000:02}:{m//60000%60:02}:{m//1000%60:02},{m%1000:03}"


def make_srt(path):
    active = [q for q in lines if q.en and q.cn]
    if not active:
        raise ValueError("Provide your own tmp/lyrics.json first")
    text = "".join(f"{j}\n{tc(q.start)} --> {tc(q.end)}\n{q.en}\n{q.cn}\n\n"
                   for j, q in enumerate(active, 1))
    path.write_text(text, encoding="utf-8-sig")


if __name__ == "__main__":
    make_srt(Path("tmp/captions.srt"))
