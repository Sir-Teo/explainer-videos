"""The film's thumbnails for YouTube: python -m videos.lastten.tacoma.thumbnail   (renders/tacoma_thumb_en.png and _zh.png)

The road, twisted as far as it went."""

from __future__ import annotations

from pathlib import Path

from PIL import Image

from explainer.lastten.render3d import develop
from videos.lastten.gimli import thumbnail as pattern
from videos.lastten.tacoma import shots

WIDE, HIGH = pattern.W, pattern.H
WORDS = {"en": (("WHY DID IT", "TWIST?"), "Inter", 118), "zh": (("桥为什么", "会扭？"), "Noto Sans CJK SC", 126)}


def picture(w: int = 2 * WIDE, h: int = 2 * HIGH):
    return shots.ribbon(4.0, w, h)


if __name__ == "__main__":
    pattern.WORDS = WORDS
    base = Image.fromarray(develop(picture(), exposure=1.45, vignette=0.12, grain=0.0, bloom=0.4)[..., :3]).resize((WIDE, HIGH), Image.LANCZOS)
    Path("renders").mkdir(exist_ok=True)
    for lang in WORDS:
        pattern.thumbnail(lang, base, 440 if lang == "en" else 390, (52, 52)).save(f"renders/tacoma_thumb_{lang}.png")
        print(f"renders/tacoma_thumb_{lang}.png")
