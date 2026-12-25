"""The film's thumbnails for YouTube: python -m videos.lastten.peigneur.thumbnail   (renders/peigneur_thumb_en.png and _zh.png)

The whirlpool, a barge going round in it, and what it did."""

from __future__ import annotations

from pathlib import Path

import numpy as np
from PIL import Image

from explainer.lastten.render3d import Camera, develop
from videos.lastten.gimli import thumbnail as pattern
from videos.lastten.peigneur import shots
from videos.lastten.peigneur import world as W

WIDE, HIGH = pattern.W, pattern.H
WORDS = {"en": (("WHERE DID", "THE LAKE GO?"), "Inter", 112), "zh": (("整个湖，", "去哪儿了？"), "Noto Sans CJK SC", 126)}


def picture(w: int = 2 * WIDE, h: int = 2 * HIGH) -> np.ndarray:
    s, t = 0.95, 9.5
    l = W.land(**shots._phase(s))
    cam = Camera((-250, -330, 132), (22, 46, -4), 47)
    return shots._see(cam, w, h, t, W.sky(10.5), l, shots._swirling(1.0), shots._riders(t, s, l) + [W.rig_at(tilt=0, deck=16, sunk=5, tower=False)], False)


if __name__ == "__main__":
    pattern.WORDS = WORDS
    base = Image.fromarray(develop(picture(), exposure=1.45, vignette=0.12, grain=0.0, bloom=0.5)[..., :3]).resize((WIDE, HIGH), Image.LANCZOS)
    Path("renders").mkdir(exist_ok=True)
    for lang in WORDS:
        pattern.thumbnail(lang, base, 440 if lang == "en" else 410).save(f"renders/peigneur_thumb_{lang}.png")
        print(f"renders/peigneur_thumb_{lang}.png")
