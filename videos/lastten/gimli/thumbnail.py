"""The film's thumbnails for YouTube: python -m videos.lastten.gimli.thumbnail   (renders/gimli_thumb_en.png and _zh.png)

It comes down sideways over the tents: a long lens from the far end of the camp, and three or four words."""

from __future__ import annotations

from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

from explainer.lastten.render3d import Camera, develop
from videos.lastten.gimli import shots

W, H = 1280, 720
WORDS = {"en": (("NO FUEL.", "NO ENGINES."), "Inter", 112), "zh": (("没有油，", "没有动力。"), "Noto Sans CJK SC", 126)}


def picture(when: float = -11.2, w: int = 2 * W, h: int = 2 * H) -> np.ndarray:
    at, _, _ = shots.state(when)
    eye = np.array([1985.0, 13.5, 7.6])
    look = np.array([at[0], at[1] + 0.0, at[2]])
    away = look - eye
    side = np.array([-away[1], away[0], 0]) / np.hypot(away[0], away[1])
    far = np.linalg.norm(away)
    aim = look + side * 0.0148 * far + np.array([0, 0, -0.0075 * far])      # the aircraft right of the middle, high in the frame
    return shots._landing(when, Camera(tuple(eye), tuple(aim), 3.1), w, h)


def _font(name: str, size: int):
    import subprocess
    style = "Black" if name == "Inter" else "Bold"
    path, index = subprocess.run(["fc-match", "-f", "%{file}|%{index}", f"{name}:style={style}"], capture_output=True, text=True, check=True).stdout.split("|")
    return ImageFont.truetype(path, size, index=int(index) & 0xFFFF)


def thumbnail(lang: str, base: Image.Image, top: int = 34, left: tuple[int, int] = (52, 52)) -> Image.Image:
    rows, name, size = WORDS[lang]
    font = _font(name, size)
    im = base.copy()
    ink, back = Image.new("RGBA", im.size), Image.new("L", im.size)
    for draw, fill in ((ImageDraw.Draw(back), 255), (ImageDraw.Draw(ink), None)):
        for k, row in enumerate(rows):
            draw.text((left[k], top + k * size * 1.06), row, font=font, fill=fill or ("#FFFFFF" if k == 0 else "#FFC83D"), stroke_width=0 if fill is None else 10)
    im.paste(Image.new("RGB", im.size, "#0A0D14"), mask=back.filter(ImageFilter.GaussianBlur(13)).point(lambda v: min(215, int(1.7 * v))))
    im.paste(ink, mask=ink)
    return im


if __name__ == "__main__":
    base = Image.fromarray(develop(picture(), exposure=1.12, vignette=0.14, grain=0.0, bloom=0.5)[..., :3]).resize((W, H), Image.LANCZOS)
    Path("renders").mkdir(exist_ok=True)
    for lang in WORDS:
        thumbnail(lang, base).save(f"renders/gimli_thumb_{lang}.png")
        print(f"renders/gimli_thumb_{lang}.png")
