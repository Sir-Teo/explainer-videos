"""The film's thumbnails for YouTube: python -m videos.lastten.tacoma.thumbnail   (renders/tacoma_thumb_en.png and _zh.png)

The road, twisted as far as it went."""

from __future__ import annotations

from pathlib import Path

import numpy as np
from PIL import Image

from explainer.lastten.render3d import Camera, develop
from videos.lastten.gimli import thumbnail as pattern
from videos.lastten.tacoma import compute as C, shots, world as W

WIDE, HIGH = pattern.W, pattern.H
WORDS = {"en": (("WHY DID IT", "TWIST?"), "Inter", 118), "zh": (("桥为什么", "会扭？"), "Noto Sans CJK SC", 126)}


def picture(w: int = 2 * WIDE, h: int = 2 * HIGH):
    m = lambda x: (np.zeros_like(np.asarray(x, float)), C.twist(x, 1.25, 42))
    return shots.light(W.view(Camera((400, -60, 58), (188, 0, 48), 37), w, h, 404, m, extra=[W.ride(W.OLD, shots.motor_car(shots.BLACK), shots.CAR, 1.6, m, 166)]))


if __name__ == "__main__":
    pattern.WORDS = WORDS
    base = Image.fromarray(develop(picture(), exposure=1.2, vignette=0.12, grain=0.0, bloom=0.4)[..., :3]).resize((WIDE, HIGH), Image.LANCZOS)
    Path("renders").mkdir(exist_ok=True)
    for lang in WORDS:
        pattern.thumbnail(lang, base, 440 if lang == "en" else 390, (52, 52)).save(f"renders/tacoma_thumb_{lang}.png")
        print(f"renders/tacoma_thumb_{lang}.png")
