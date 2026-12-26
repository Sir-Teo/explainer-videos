"""The film's thumbnails for YouTube: python -m videos.lastten.molasses.thumbnail   (renders/molasses_thumb_en.png and _zh.png)

The tank coming open over the street, and the saying it proved wrong."""

from __future__ import annotations

from pathlib import Path

import numpy as np
from PIL import Image

from explainer.lastten.render3d import Camera, develop
from videos.lastten.gimli import thumbnail as pattern
from videos.lastten.molasses import shots

WIDE, HIGH = pattern.W, pattern.H
WORDS = {"en": (("SLOW AS", "MOLASSES?"), "Inter", 118), "zh": (("比人跑得", "还快的糖蜜"), "Noto Sans CJK SC", 118)}


def picture(w: int = 2 * WIDE, h: int = 2 * HIGH) -> np.ndarray:
    return shots._let_go(Camera((52, -50, 15.5), (-9, -4, 9.0), 50), w, h, 3.0, 0.85)


if __name__ == "__main__":
    pattern.WORDS = WORDS
    base = Image.fromarray(develop(picture(), exposure=1.45, vignette=0.12, grain=0.0, bloom=0.5)[..., :3]).resize((WIDE, HIGH), Image.LANCZOS)
    Path("renders").mkdir(exist_ok=True)
    for lang in WORDS:
        pattern.thumbnail(lang, base, 440 if lang == "en" else 410).save(f"renders/molasses_thumb_{lang}.png")
        print(f"renders/molasses_thumb_{lang}.png")
