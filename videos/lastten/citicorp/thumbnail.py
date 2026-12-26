"""The film's thumbnails for YouTube: python -m videos.lastten.citicorp.thumbnail   (renders/citicorp_thumb_en.png and _zh.png)

The tower at night with the welders' light in it, and what the public was told."""

from __future__ import annotations

from pathlib import Path

from PIL import Image

from explainer.lastten.render3d import Camera, develop
from videos.lastten.citicorp import shots
from videos.lastten.gimli import thumbnail as pattern

WIDE, HIGH = pattern.W, pattern.H
WORDS = {"en": (("“THERE IS", "NO DANGER”"), "Inter", 118), "zh": (("“没有", "危险”"), "Noto Sans CJK SC", 126)}


def picture(w: int = 2 * WIDE, h: int = 2 * HIGH):
    return shots._town(Camera((-175, -330, 95), (-62, 0, 168), 47), w, h, 5.0, "night", arcs=60, seed=9)


if __name__ == "__main__":
    pattern.WORDS = WORDS
    base = Image.fromarray(develop(picture(), exposure=1.5, vignette=0.12, grain=0.0, bloom=0.6)[..., :3]).resize((WIDE, HIGH), Image.LANCZOS)
    Path("renders").mkdir(exist_ok=True)
    for lang in WORDS:
        pattern.thumbnail(lang, base, 440 if lang == "en" else 390, (52, 52) if lang == "en" else (-10, 116)).save(f"renders/citicorp_thumb_{lang}.png")
        print(f"renders/citicorp_thumb_{lang}.png")
