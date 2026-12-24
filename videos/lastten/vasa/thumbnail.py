"""The film's thumbnails for YouTube: python -m videos.lastten.vasa.thumbnail   (renders/vasa_thumb_en.png and _zh.png)

She goes over, her carved stern towards us, and how long she had sailed."""

from __future__ import annotations

from pathlib import Path

import numpy as np
from PIL import Image

from explainer.lastten.render3d import Camera, develop
from videos.lastten.gimli import thumbnail as pattern
from videos.lastten.vasa import shots
from videos.lastten.vasa import world as W

WIDE, HIGH = pattern.W, pattern.H
WORDS = {"en": (("SAILED", "20 MINUTES."), "Inter", 112), "zh": (("只航行了", "二十分钟。"), "Noto Sans CJK SC", 126)}


def picture(w: int = 2 * WIDE, h: int = 2 * HIGH) -> np.ndarray:
    s, at = W.sky(16.9), W.route(0.985)
    eye = (at[0] - 66, at[1] + 20, 7.0)
    cam = Camera(eye, (at[0] - 4, at[1] + 20, 14.5), 50)
    return shots._view(cam, w, h, 3.0, s, shots._ship(cam, s, 3.0, at, 38, -1, 0.8, mesh=shots._filled(1.0), flags=0.8, rock=0), foam=shots._boil(at, 0.8), rough=0.4)


if __name__ == "__main__":
    pattern.WORDS = WORDS
    base = Image.fromarray(develop(picture(), exposure=1.12, vignette=0.14, grain=0.0, bloom=0.5)[..., :3]).resize((WIDE, HIGH), Image.LANCZOS)
    Path("renders").mkdir(exist_ok=True)
    for lang in WORDS:
        pattern.thumbnail(lang, base, 448 if lang == "en" else 410).save(f"renders/vasa_thumb_{lang}.png")
        print(f"renders/vasa_thumb_{lang}.png")
