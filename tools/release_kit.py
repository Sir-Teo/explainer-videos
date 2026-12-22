#!/usr/bin/env python
"""The YouTube title, thumbnail and description of every film of the unreleased series.

    python tools/release_kit.py econ26 psych2            # renders/release/<series>/econ26.jpg and econ26.txt
    python tools/release_kit.py economics                # a whole series
    python tools/release_kit.py economics --sheet s.png  # and a contact sheet at the size a phone shows them
    python tools/release_kit.py --cuts                   # the short stand-alone cuts (videos/release/cuts.txt)
    python tools/release_kit.py --check                  # titles, words, pictures and lengths, without drawing

The title, the words and the picture of a film are its row in ``videos/release/<series>.txt``; the description is the
story in the series' course table (``videos/<series>/course/``), then the chapters: with their times if the film has been
built (``renders/<film>_2160p.chapters.txt`` or the narration timings), and without if not.  A film with rows in ``videos/release/alternates.txt`` also gets those titles and thumbnails (``econ26_b.jpg``), for
YouTube's own A/B test, which takes up to three and keeps the one that holds the most watch time.
"""

from __future__ import annotations

import argparse
import os
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT), str(ROOT / "tools")]
os.environ.setdefault("MANIM_DISABLE_CACHING", "1")

from explainer.endscreen import GROUND, NAME, thumbnail  # noqa: E402
from videos.coursekit import PREFIX, course  # noqa: E402
from videos.release import SERIES, Row, alternates, cuts, rows  # noqa: E402

TAGS = {"economics": ["economics", "economics explained", "microeconomics", "macroeconomics"],
        "psychology": ["psychology", "psychology explained", "cognitive science", "neuroscience"],
        "stats": ["statistics", "statistics explained", "probability", "data science"],
        "cs": ["computer science", "computer science explained", "programming", "algorithms"]}
PICTURES = "https://github.com/Sir-Teo/explainer-videos"
OUT = ROOT / "renders" / "release"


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


def opening(series: str, n: int, words: int = 70) -> str:
    """The film's own first sentences: its hook, up to the first number that is only known when the film is built."""
    import lecture_text

    module, cls, name = course(series).manifest(n)[1][0]
    folder = next(ROOT.glob(f"videos/*/{film(series, n)}"))
    text = " ".join(p.text for p in lecture_text.chapter_text(folder / f"{module}.py", cls, name))
    said, out = re.split(r"(?<=[.?!])\s+(?=[A-Z\"'])", text), []
    for x in said:
        if lecture_text.GAP_OPEN in x or (out and len(" ".join([*out, x]).split()) > words):
            break
        out.append(x)
    return _plain(" ".join(out)) if len(" ".join(out).split()) >= 12 else ""


def chapter_list(text: str) -> str:
    """The chapters as YouTube will take them (support.google.com/youtube/answer/9884579): the first at 0:00, at least
    three, each 10 seconds or longer.  A shorter one is joined to the one before it."""
    kept: list[tuple[int, str]] = []
    for line in text.strip().splitlines():
        at, name = line.split(" ", 1)
        t = sum(int(x) * 60 ** k for k, x in enumerate(reversed(at.split(":"))))
        if not kept or t - kept[-1][0] >= 10:
            kept.append((t if kept else 0, name))
    if len(kept) < 3:
        return ""
    return "Chapters\n" + "\n".join(
        (f"{t // 3600}:{t // 60 % 60:02d}:{t % 60:02d}" if t >= 3600 else f"{t // 60}:{t % 60:02d}") + f" {name}"
        for t, name in kept)


def description(series: str, n: int) -> str:
    c = course(series)
    part = c.parts[n]
    times = ROOT / "renders" / f"{film(series, n)}_2160p.chapters.txt"
    chapters = chapter_list(times.read_text()) if times.exists() else ""
    if not chapters:
        chapters = "In this film\n" + "\n".join(f"- {_plain(t)}" for _, _, t in c.manifest(n)[1])
    hook = opening(series, n)
    return (f"{_plain(part.question)}\n\n{hook}{chr(10) * 2 if hook else ''}{_paragraphs(part.story)}\n\n{chapters}\n\nPart {n} of {len(c.parts)} of {NAME[series]}. Every film stands on its own; "
            "the playlist has them in order.\n\nEvery number on screen is computed or cited; the code is at\n"
            f"{PICTURES}\n\nAnimation: Manim Community Edition. Narration: a synthetic voice.\n")


def cut_description(series: str, n: int) -> str:
    """A cut says what it tells, and sends the viewer to the film it was taken from."""
    c = course(series)
    part, name = c.parts[n], film(series, n)
    times = ROOT / "renders" / f"{name}_cut_2160p.chapters.txt"
    chapters = chapter_list(times.read_text()) if times.exists() else ""
    return (f"{opening(series, n) or _plain(part.question)}\n\nThe whole film, with the evidence and the rest of the story: "
            f"{title(series, n)}\n[paste the film's link here]\n\n{chapters}{chr(10) * 2 if chapters else ''}"
            f"Every number on screen is computed or cited; the code is at\n{PICTURES}\n\n"
            "Animation: Manim Community Edition. Narration: a synthetic voice.\n")


def _row_problems(who: str, r: Row) -> list[str]:
    from explainer import thumbs
    from explainer.industry import draw

    out = []
    if len(r.title) > 60:
        out.append(f"{who}: the title is {len(r.title)} characters")
    if len(r.words.split("/")) > 4 or max(len(w.strip()) for w in r.words.split("/")) > 14:
        out.append(f"{who}: too many words on the thumbnail: {r.words}")
    if re.sub(r"\W", "", r.words).lower() == re.sub(r"\W", "", r.title).lower():
        out.append(f"{who}: the thumbnail repeats the title")
    if r.picture not in thumbs.PICTURES and not hasattr(draw, r.picture):
        out.append(f"{who}: no picture called {r.picture}")
    return out


def extra_problems() -> list[str]:
    """What is wrong with the alternatives to test and with the short cuts."""
    from videos.release import _table

    out = []
    for name in dict.fromkeys(f for f, *_ in _table("alternates.txt")):
        (series, n), = parse([name])
        own, others = rows(series)[n], alternates(name)
        if len(others) > 2:
            out.append(f"{name}: YouTube tests three versions at most, the film's own among them")
        for r in others:
            out += _row_problems(f"{name}, alternative", r)
            if r.title == own.title or (r.words, r.picture) == (own.words, own.picture):
                out.append(f"{name}: an alternative repeats the film's own title or thumbnail")
    for name, cut in cuts().items():
        (series, n), = parse([name])
        out += _row_problems(f"{name}, cut", Row(n, cut.title, cut.words, rows(series)[n].picture))
        have = [cls for _, cls, _ in course(series).manifest(n)[1]]
        out += [f"{name}, cut: no scene {cls}" for cls in cut.scenes if cls not in have]
        if cut.title == rows(series)[n].title or cut.scenes[0] != have[0]:
            out.append(f"{name}, cut: it needs its own title, and to start with the hook")
    return out


def problems(series: str) -> list[str]:
    got, n_parts, out = rows(series), len(course(series).parts), []
    out += [f"{series} {n}: no row" for n in range(1, n_parts + 1) if n not in got]
    seen: dict = {}
    for r in got.values():
        who = f"{series} {r.n}"
        out += _row_problems(who, r)
        if len(title(series, r.n)) > 100:
            out.append(f"{who}: with the series' name the title is over YouTube's 100")
        for key in (r.title.lower(), (r.words, r.picture)):
            if key in seen:
                out.append(f"{who}: the same as {seen[key]}: {key}")
            seen[key] = who
        size = len(description(series, r.n).encode())
        if size > 5000:
            out.append(f"{who}: the description is {size} bytes, over 5000")
    return out


# ------------------------------------------------------------------------------------------------------ the picture
def draw_thumbnail(series: str, n: int, row: Row | None = None):
    """The thumbnail as a PIL image, 1280 by 720."""
    from manim import config, tempconfig
    from manim.camera.camera import Camera

    with tempconfig({"pixel_width": 1280, "pixel_height": 720, "background_color": GROUND}):
        cam = Camera(background_color=GROUND, pixel_width=1280, pixel_height=720, frame_width=config.frame_width,
                     frame_height=config.frame_height)
        cam.capture_mobjects([thumbnail(series, n, row=row)])
        img = cam.get_image().convert("RGB")
    return img


DISCLOSURE = """Category: Education. Not made for kids. Language: English (auto-dubbing translates from it).
Altered or synthetic content: No, on our reading of the rule: YouTube asks for the label on realistic content that could be taken for a real person,
place or event, and names animation as exempt (support.google.com/youtube/answer/14328491); the description says that
the voice is synthetic."""


def _one(job):
    series, n, folder, cut = job
    import tempfile

    from manim import config, logger

    logger.setLevel("ERROR")
    config.text_dir = f"{tempfile.gettempdir()}/release_kit_{os.getpid()}"     # two processes must not write one glyph file
    folder = Path(folder) / series
    folder.mkdir(parents=True, exist_ok=True)
    name = film(series, n)
    if cut:
        c = cuts()[name]
        draw_thumbnail(series, n, Row(n, c.title, c.words, rows(series)[n].picture)).save(folder / f"{name}_cut.jpg",
                                                                                          quality=92)
        (folder / f"{name}_cut.txt").write_text(
            f"TITLE\n{c.title}\n\nDESCRIPTION\n{cut_description(series, n)}\nTAGS\n{', '.join(TAGS[series])}\n\n"
            f"Thumbnail: {name}_cut.jpg\nEnd screen, over the last 12 seconds: {title(series, n)} on the large picture, "
            f"Part 1 on the small one, subscribe at the lower right.\n{DISCLOSURE}\n")
        return str(folder / f"{name}_cut.jpg")
    draw_thumbnail(series, n).save(folder / f"{name}.jpg", quality=92)
    others = ""
    for k, r in zip("bc", alternates(name)):
        draw_thumbnail(series, n, r).save(folder / f"{name}_{k}.jpg", quality=92)
        others += f"{r.title} | {NAME[series]} {n}   with {name}_{k}.jpg\n"
    if others:
        others = f"\nTEST AGAINST (Test & compare: all three at once, up to two weeks, decided by watch time)\n{others}"
    (folder / f"{name}.txt").write_text(
        f"TITLE\n{title(series, n)}\n\nDESCRIPTION\n{description(series, n)}\nTAGS\n"
        f"{', '.join([rows(series)[n].title.split('?')[0], *TAGS[series]])}\n\nThumbnail: {name}.jpg\n"
        f"End screen, over the last 12 seconds: the next part on the large picture (or, if it is not up yet, the series' "
        f"playlist), Part 1 on the small one, subscribe at the lower right.\n{DISCLOSURE}\n{others}")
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
    ap.add_argument("--cuts", action="store_true", help="the short cuts in videos/release/cuts.txt instead of films")
    ap.add_argument("--sheet")
    ap.add_argument("--out", default=str(OUT))
    ap.add_argument("-j", type=int, default=3)
    a = ap.parse_args()
    names = [x for x in (a.names or cuts()) if x in cuts()] if a.cuts else a.names
    if a.cuts and not names:
        raise SystemExit("no such cut; they are the rows of videos/release/cuts.txt")
    jobs = [(s, n, a.out, a.cuts) for s, n in parse(names)]
    bad = extra_problems() + [p for s in dict.fromkeys(j[0] for j in jobs) for p in problems(s)]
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
