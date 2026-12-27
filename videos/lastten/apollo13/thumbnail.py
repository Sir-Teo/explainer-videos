"""The film's thumbnails for YouTube: python -m videos.lastten.apollo13.thumbnail   (renders/apollo13_thumb_en.png and _zh.png)

The side of the ship as it goes."""

from __future__ import annotations

from pathlib import Path

from PIL import Image

from explainer.lastten.render3d import develop
from videos.lastten.apollo13 import shots
from videos.lastten.gimli import thumbnail as pattern

WIDE, HIGH = pattern.W, pattern.H
WORDS = {"en": (("HALF A SHIP.", "NOW GET HOME."), "Inter", 98), "zh": (("只剩半艘船", "怎么回家？"), "Noto Sans CJK SC", 122)}


if __name__ == "__main__":
    pattern.WORDS = WORDS
    base = Image.fromarray(develop(shots.bang(2.95, 2 * WIDE, 2 * HIGH), exposure=1.12, vignette=0.12, grain=0.0, bloom=0.4)[..., :3]).resize((WIDE, HIGH), Image.LANCZOS)
    Path("renders").mkdir(exist_ok=True)
    for lang in WORDS:
        pattern.thumbnail(lang, base, 34, (52, 52)).save(f"renders/apollo13_thumb_{lang}.png")
        print(f"renders/apollo13_thumb_{lang}.png")
