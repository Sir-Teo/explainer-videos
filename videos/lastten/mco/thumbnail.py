"""The film's thumbnails for YouTube: python -m videos.lastten.mco.thumbnail   (renders/mco_thumb_en.png and _zh.png)

The ship in air it was never meant to meet."""

from __future__ import annotations

from pathlib import Path

from PIL import Image

from explainer.lastten.render3d import develop
from videos.lastten.gimli import thumbnail as pattern
from videos.lastten.mco import shots

WIDE, HIGH = pattern.W, pattern.H
WORDS = {"en": (("THE NUMBER", "WAS RIGHT."), "Inter", 104), "zh": (("数字没错", "单位错了"), "Noto Sans CJK SC", 132)}


if __name__ == "__main__":
    pattern.WORDS = WORDS
    base = Image.fromarray(develop(shots.torn(3.2, 2 * WIDE, 2 * HIGH), exposure=1.45, vignette=0.10, grain=0.0, bloom=0.5)[..., :3]).resize((WIDE, HIGH), Image.LANCZOS)
    Path("renders").mkdir(exist_ok=True)
    for lang in WORDS:
        pattern.thumbnail(lang, base, 34, (52, 52)).save(f"renders/mco_thumb_{lang}.png")
        print(f"renders/mco_thumb_{lang}.png")
