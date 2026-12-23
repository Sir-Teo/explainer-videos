#!/usr/bin/env python
"""Every storyboard panel of a film as a still, on one sheet, in seconds: what each point looks like before anything is rendered.

    python tools/preview_boards.py econ26 -o econ26.png              # all of the film's storyboards
    python tools/preview_boards.py econ26 --scenes Bagehot,Capital

It runs each beat's method with a scene that plays nothing, draws the panels where the storyboard would put them and marks (red
frame) one that is thin (its picture fills little of the room) or whose words or picture leave the frame."""

from __future__ import annotations

import argparse
import ast
import contextlib
import importlib
import os
import sys
import traceback
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
os.environ.setdefault("EXPLAINER_TTS", "silent")


def stills(job):
    """The panels of one beat; tried again if it breaks, since parallel LaTeX runs can take each other's files."""
    for _ in range(3):
        got = _stills(job)
        if all(im is not None for _, im, _ in got):
            break
    return got


def _stills(job):
    """The panels of one beat: ``[(name, PIL image, complaint)]``."""
    module, cls, method, width = job
    import manim as mn
    import numpy as np
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    from shared_tex import share

    share()
    from PIL import Image

    mn.config.update({"pixel_width": width, "pixel_height": width * 9 // 16, "text_dir": f"/tmp/boards_{os.getpid()}/texts",
                      "background_color": "#0B1014", "verbosity": "ERROR"})
    Path(mn.config.text_dir).mkdir(parents=True, exist_ok=True)
    from explainer import storyboard as B

    got = []

    def take(scene, vo, marks, panels, tag=None, strip=True):
        if len(marks) not in (len(panels), len(panels) - 1):
            raise ValueError(f"{len(panels)} panels for bookmarks {marks!r}")
        now = None
        for k, p in enumerate(panels):
            now = now if p.keep else B.fit(p.picture)
            got.append((now.copy(), B.phrase_of(p.words, p.color or B.HUES[k % len(B.HUES)]).move_to(mn.DOWN * 2.72), tag))
            if p.act:
                p.act(scene, now)

    def tiles(scene, items, cols=4, run_time=0, top=2.65, size=28, **_):
        scene.__class__ = type("Still", (Still,), {})
        real(scene, items, cols, 0.1, top, size)
        got.append((mn.VGroup(*scene.shown), mn.VGroup(), None))

    def cards(scene, vo, items, marks, closing="", at=None):
        scene.__class__ = type("Still", (Still,), {})
        count(scene, vo, items, marks, closing, at)
        got.append((mn.VGroup(*scene.shown), mn.VGroup(), None))

    class Still:
        """A scene that plays nothing."""
        shown: list = []
        mobjects: tuple = ()

        def voiceover(self, *a, **k):
            return contextlib.nullcontext(self)

        def play(self, *a, **k):
            self.shown = [*self.shown, *[x.mobject for x in a if isinstance(x, mn.FadeIn)]]

        def wide(self):
            return contextlib.nullcontext()

        def __getattr__(self, name):
            return lambda *a, **k: None

    real, count = B.mosaic, B.numbers
    B.storyboard, B.mosaic, B.numbers = take, tiles, cards
    out = []
    try:
        C = getattr(importlib.import_module(module), cls)
        s = Still()
        getattr(C, method)(s)
    except Exception:
        return [(f"{cls}.{method}", None, traceback.format_exc(limit=-3))]
    finally:
        B.mosaic, B.numbers = real, count
    for k, (pic, words, tag) in enumerate(got):
        cam = mn.Camera()
        cam.capture_mobjects([m for m in (pic, words, tag) if m is not None and len(m.family_members_with_points())])
        bad = []
        for what, m in (("picture", pic), ("words", words)):
            if m.width and (m.get_right()[0] > 7.12 or m.get_left()[0] < -7.12 or m.get_top()[1] > 4 or m.get_bottom()[1] < -4):
                bad.append(f"{what} out of frame")
        if len(words) and pic.width * pic.height < 3.2:
            bad.append("small picture")
        out.append((f"{cls}.{method} {k + 1}", Image.fromarray(np.asarray(cam.pixel_array)[..., :3].copy()), ", ".join(bad)))
    return out


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("film")
    ap.add_argument("--scenes")
    ap.add_argument("-o", default="boards.png")
    ap.add_argument("-c", type=int, default=6)
    ap.add_argument("-w", type=int, default=320)
    ap.add_argument("-j", type=int, default=3)
    a = ap.parse_args()
    from PIL import Image, ImageDraw

    from explainer.paths import video_dir

    d = video_dir(a.film)
    pkg = ".".join(d.relative_to(ROOT).parts)
    want = set(a.scenes.split(",")) if a.scenes else None
    jobs = []
    for m, cls, *_ in importlib.import_module(f"{pkg}.manifest").SCENES:
        if want and cls not in want:
            continue
        for c in ast.parse((d / f"{m}.py").read_text()).body:
            if isinstance(c, ast.ClassDef) and c.name == cls:
                jobs += [(f"{pkg}.{m}", cls, f.name, a.w) for f in c.body if isinstance(f, ast.FunctionDef)
                         and any(getattr(x, "attr", getattr(x, "id", "")) in ("storyboard", "mosaic", "numbers", "board_section") for x in ast.walk(f))]
    with ProcessPoolExecutor(a.j) as ex:
        by_beat = list(ex.map(stills, jobs))
    with ProcessPoolExecutor(1) as ex:          # what LaTeX collided on, again, alone
        by_beat = [r if all(im is not None for _, im, _ in r) else ex.submit(stills, j).result() for j, r in zip(jobs, by_beat)]
    got = [x for r in by_beat for x in r]
    broken = [g for g in got if g[1] is None]
    for name, _, why in broken:
        print(f"BROKEN {name}\n{why}")
    for name, im, why in got:
        if im is not None and why:
            print(f"{name}: {why}")
    ims = [g for g in got if g[1] is not None]
    if ims:
        w, h = ims[0][1].size
        rows = -(-len(ims) // a.c)
        page = Image.new("RGB", (a.c * (w + 4), rows * (h + 4)), "#555")
        for k, (name, im, why) in enumerate(ims):
            q = ImageDraw.Draw(im)
            q.text((4, 3), name, fill="#F6C453")
            if why:
                q.rectangle((0, 0, w - 1, h - 1), outline="#F25F5C", width=3)
            page.paste(im, (k % a.c * (w + 4), k // a.c * (h + 4)))
        page.save(a.o)
    print(f"{len(jobs)} beats, {len(ims)} panels, {len(broken)} broken: {a.o}")
    return 1 if broken else 0


if __name__ == "__main__":
    sys.exit(main())
