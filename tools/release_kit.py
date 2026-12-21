#!/usr/bin/env python
"""The YouTube title, thumbnail and description of every film of the unreleased series.

    python tools/release_kit.py econ26 psych2            # renders/release/<series>/econ26.jpg and econ26.txt
    python tools/release_kit.py economics                # a whole series
    python tools/release_kit.py economics --sheet s.png  # and a contact sheet at the size a phone shows them
    python tools/release_kit.py --check                  # titles, words, pictures and lengths, without drawing

The title, the words and the picture of a film are its row in ``videos/release/<series>.txt``; the description is the
story in the series' course table (``videos/<series>/course/``), then the chapters: with their times if the film has been
built (``renders/<film>_2160p.chapters.txt`` or the narration timings), and without if not.
"""

from __future__ import annotations

import argparse
import os
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
os.environ.setdefault("MANIM_DISABLE_CACHING", "1")

from videos.coursekit import PREFIX, course  # noqa: E402
from videos.release import SERIES, rows  # noqa: E402

NAME = {"economics": "Economics, Built", "psychology": "Psychology, Built", "stats": "Statistics, Built",
        "cs": "Computer Science, Built"}
SHORT = {"economics": "ECONOMICS", "psychology": "PSYCHOLOGY", "stats": "STATISTICS", "cs": "COMPUTER SCIENCE"}
COLOR = {"economics": "#FFD166", "psychology": "#FF8FB1", "stats": "#5AC8FA", "cs": "#4CD98A"}
BACK = {"economics": "#2A2413", "psychology": "#2C1822", "stats": "#12273A", "cs": "#11291E"}
TAGS = {"economics": ["economics", "economics explained", "microeconomics", "macroeconomics"],
        "psychology": ["psychology", "psychology explained", "cognitive science", "neuroscience"],
        "stats": ["statistics", "statistics explained", "probability", "data science"],
        "cs": ["computer science", "computer science explained", "programming", "algorithms"]}
PICTURES = "https://github.com/Sir-Teo/explainer-videos"
OUT = ROOT / "renders" / "release"
FONTS = ("Inter", "Helvetica Neue", "Arial", "Liberation Sans", "DejaVu Sans")


def film(series: str, n: int) -> str:
    return f"{PREFIX.get(series, series)}{n}"


def parse(names) -> list[tuple[str, int]]:
    out = []
    for a in names or SERIES:
        if a in SERIES:
            out += [(a, n) for n in rows(a)]
            continue
        m = re.fullmatch(r"([a-z]+)(\d+)", a)
        s = m and next((s for s in SERIES if PREFIX.get(s, s) == m[1]), None)
        if not s:
            raise SystemExit(f"no such film or series: {a}")
        out.append((s, int(m[2])))
    return out


# ------------------------------------------------------------------------------------------------------------ words
def title(series: str, n: int) -> str:
    return f"{rows(series)[n].title} | {NAME[series]} {n}"


def _plain(s: str) -> str:
    s = re.sub(r"\\(?:text\w\w|emph)\{([^}]*)\}", r"\1", s).replace("``", "\"").replace("''", "\"")
    return re.sub(r"\s+", " ", re.sub(r"\\[ ,;]|\\(?=[%$&#_])|~", lambda m: "" if m[0] == "\\" else " ", s)).strip()


def _paragraphs(story: str, first=2, then=3) -> str:
    """Two sentences, which are what is seen before "more", then paragraphs a phone can hold."""
    said = re.split(r"(?<=[.?!])\s+(?=[A-Z\"'])", _plain(story))
    out, k = [" ".join(said[:first])], first
    while k < len(said):
        out.append(" ".join(said[k:k + then]))
        k += then
    return "\n\n".join(out)


def description(series: str, n: int) -> str:
    c = course(series)
    part = c.parts[n]
    times = ROOT / "renders" / f"{film(series, n)}_2160p.chapters.txt"
    if times.exists():
        chapters = "Chapters\n" + times.read_text().strip()
    else:
        chapters = "In this film\n" + "\n".join(f"- {_plain(t)}" for _, _, t in c.manifest(n)[1])
    return (f"{_plain(part.question)}\n\n{_paragraphs(part.story)}\n\n{chapters}\n\nPart {n} of {len(c.parts)} of {NAME[series]}. Every film stands on its own; "
            "the playlist has them in order.\n\nEvery number on screen is computed or cited; the code is at\n"
            f"{PICTURES}\n\nAnimation: Manim Community Edition. Narration: a synthetic voice.\n")


def problems(series: str) -> list[str]:
    from explainer import thumbs
    from explainer.industry import draw

    got, n_parts, out = rows(series), len(course(series).parts), []
    out += [f"{series} {n}: no row" for n in range(1, n_parts + 1) if n not in got]
    seen: dict = {}
    for r in got.values():
        who = f"{series} {r.n}"
        if len(r.title) > 60:
            out.append(f"{who}: the title is {len(r.title)} characters")
        if len(title(series, r.n)) > 100:
            out.append(f"{who}: with the series' name the title is over YouTube's 100")
        if len(r.words.split("/")) > 4 or max(len(w.strip()) for w in r.words.split("/")) > 14:
            out.append(f"{who}: too many words on the thumbnail: {r.words}")
        if re.sub(r"\W", "", r.words).lower() == re.sub(r"\W", "", r.title).lower():
            out.append(f"{who}: the thumbnail repeats the title")
        if r.picture not in thumbs.PICTURES and not hasattr(draw, r.picture):
            out.append(f"{who}: no picture called {r.picture}")
        for key in (r.title.lower(), (r.words, r.picture)):
            if key in seen:
                out.append(f"{who}: the same as {seen[key]}: {key}")
            seen[key] = who
        size = len(description(series, r.n).encode())
        if size > 5000:
            out.append(f"{who}: the description is {size} bytes, over 5000")
    return out


# ------------------------------------------------------------------------------------------------------ the picture
def _font() -> str:
    import manimpango

    have = set(manimpango.list_fonts())
    return next(f for f in FONTS if f in have)


def draw_thumbnail(series: str, n: int):
    """The thumbnail as a PIL image, 1280 by 720."""
    from manim import BOLD, DOWN, LEFT, Circle, Rectangle, Text, VGroup, config, tempconfig
    from manim.camera.camera import Camera

    from explainer import thumbs
    from explainer.industry import draw

    row, color, font = rows(series)[n], COLOR[series], _font()
    pic = thumbs.PICTURES[row.picture]() if row.picture in thumbs.PICTURES else getattr(draw, row.picture)()
    pic.scale(min(5.5 / pic.width, 5.9 / pic.height)).move_to([4.0, 0.15, 0])
    said = [w.strip() for w in row.words.split("/")]
    lines = VGroup(*[Text(w, font=font, weight=BOLD, font_size=100, color=color if k == len(said) - 1 and len(said) > 1 else "#FFFFFF")
                     for k, w in enumerate(said)])
    cap = Text("H", font=font, weight=BOLD, font_size=100).height
    size = min(7.0 / lines.width, 5.4 / (cap * (1 + 1.42 * (len(said) - 1))), 2.9 / cap / 1.6)
    for k, m in enumerate(lines):       # on their baselines, so a comma or a Q does not push a line about
        m.scale(size)
        low = Text("H" + said[k], font=font, weight=BOLD, font_size=100).scale(size)
        m.shift([-6.75 - m.get_left()[0], -k * 1.42 * cap * size - (low[0].get_bottom()[1] - low.get_center()[1]) - m.get_center()[1], 0])
    top, foot = lines[0].get_top()[1], -(len(said) - 1) * 1.42 * cap * size
    lines.shift([0, 0.1 - (top + foot) / 2, 0])
    glow = Circle(radius=3.75, stroke_width=0, fill_color=BACK[series], fill_opacity=1).move_to([4.0, 0.15, 0])
    tag = Text(f"{SHORT[series]}  {n}", font=font, weight=BOLD, font_size=25, color=color)
    tag.move_to([-6.7, 3.6, 0], aligned_edge=LEFT)
    bar = Rectangle(width=14.3, height=0.16, stroke_width=0, fill_color=color, fill_opacity=1).move_to([0, -4 + 0.08, 0])
    with tempconfig({"pixel_width": 1280, "pixel_height": 720, "background_color": "#0B0E14"}):
        cam = Camera(background_color="#0B0E14", pixel_width=1280, pixel_height=720, frame_width=config.frame_width,
                     frame_height=config.frame_height)
        cam.capture_mobjects([glow, pic, lines, tag, bar])
        img = cam.get_image().convert("RGB")
    return img


def _one(job):
    series, n, folder = job
    import tempfile

    from manim import config, logger

    logger.setLevel("ERROR")
    config.text_dir = f"{tempfile.gettempdir()}/release_kit_{os.getpid()}"     # two processes must not write one glyph file
    folder = Path(folder) / series
    folder.mkdir(parents=True, exist_ok=True)
    name = film(series, n)
    draw_thumbnail(series, n).save(folder / f"{name}.jpg", quality=92)
    (folder / f"{name}.txt").write_text(
        f"TITLE\n{title(series, n)}\n\nDESCRIPTION\n{description(series, n)}\nTAGS\n"
        f"{', '.join([rows(series)[n].title.split('?')[0], *TAGS[series]])}\n\nThumbnail: {name}.jpg\n"
        "Category: Education. Not made for kids. Altered or synthetic content: the narration is a synthetic voice.\n")
    return str(folder / f"{name}.jpg")


def sheet(paths, dst, across=8, w=246):
    """The thumbnails at about the size a phone's home page shows them."""
    from PIL import Image

    h = w * 9 // 16
    img = Image.new("RGB", (across * (w + 8) + 8, -(-len(paths) // across) * (h + 8) + 8), "#0f0f0f")
    for k, q in enumerate(paths):
        img.paste(Image.open(q).resize((w, h), Image.LANCZOS), (8 + (k % across) * (w + 8), 8 + (k // across) * (h + 8)))
    img.save(dst)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("names", nargs="*", help="films or series (default: all four series)")
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--sheet")
    ap.add_argument("--out", default=str(OUT))
    ap.add_argument("-j", type=int, default=3)
    a = ap.parse_args()
    jobs = [(s, n, a.out) for s, n in parse(a.names)]
    bad = [p for s in dict.fromkeys(s for s, _, _ in jobs) for p in problems(s)]
    print("\n".join(bad) or f"{len(jobs)} films: titles, words, pictures and descriptions are fine")
    if a.check or bad:
        return 1 if bad else 0
    from concurrent.futures import ProcessPoolExecutor

    with ProcessPoolExecutor(a.j) as ex:
        paths = list(ex.map(_one, jobs, chunksize=4))
    if a.sheet:
        sheet(paths, a.sheet)
    print(f"{len(paths)} thumbnails and texts in {a.out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
