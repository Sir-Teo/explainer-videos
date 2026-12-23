#!/usr/bin/env python
"""Walk through whole films, held frame by held frame, in seconds a scene: does every scene run, and what is wrong in it?

    python tools/walk.py econ26 psych8              # every scene of two films
    python tools/walk.py cs --resume                # a series; films walked since their sources last changed are kept
    python tools/walk.py econ26 --scenes Bank DD    # some scenes
    python tools/walk.py --report cs stats          # what the last walk found, worst first

Each scene is run silently with its animations skipped (their end states are kept), so a film takes a minute or two.
Every frame held for a second or more is drawn small, as filmed (camera zoom included), onto ``renders/walk/<film>.jpg``,
and measured.  What is listed, with the seconds it stays on screen:

* ``crash``: the scene did not run to its end;
* ``clash``: two pieces of text over each other, letter on letter;
* ``under``: letters behind a filled drawing put down after them; ``over``: words that lie half on a drawing;
* ``cut``: text that runs past the edge of the frame;
* ``faint``: text on a filled shape of nearly its own brightness;
* ``struck``: a line or curve drawn through a line of text;
* ``off``: a line, a curve or some dots of a scatter that run out of the chart they are plotted on;
* ``lost``: points of a scatter left out because the axes do not reach them;
* ``low``: a chart whose curves never use half of its height: the axis is wrong for what it shows;
* ``bare``: axes with nothing plotted in them, and no picture waiting there (``explainer/waiting.py``), for ten seconds or more;
* ``brief``: a sentence taken away before it can be read;
* ``empty``: narration over an empty frame;
* ``still``: nothing at all moves for twenty seconds or more.

It sees the ends of animations, not what happens on the way; ``tools/watch_audit.py`` times those.
"""

from __future__ import annotations

import argparse
import atexit
import gc
import hashlib
import importlib
import json
import multiprocessing as mp
import multiprocessing.connection
import os
import re
import signal
import sys
import time
import traceback
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT), str(ROOT / "tools")]
OUT = ROOT / "renders" / "walk"
SERIES = {"cs": "cs", "stats": "stats", "economics": "econ", "psychology": "psych"}
HELD, STILL, FRAME_W, FRAME_H = 1.0, 20.0, 128 / 9, 8.0
WIDE = 320


def films(names) -> list[str]:
    out = []
    for n in names:
        if n in SERIES:
            d = [p.parent.name for p in (ROOT / "videos" / n).glob("*/manifest.py")]
            out += sorted(d, key=lambda f: int(re.search(r"\d+", f)[0]))
        else:
            out.append(n)
    return out


# ------------------------------------------------------------------------------------------------------- one frame
def look(scene, view) -> list[tuple]:
    """Faults in the frame as it stands: (kind, what, more)."""
    import numpy as np
    from manim import Axes, Dot, ValueTracker, VMobject
    from matplotlib.path import Path as Path2

    from explainer.director import box, is_text
    from explainer.legible import ground, luminance, shade

    x0, x1, y0, y1 = view
    texts, shapes, charts, clouds, order = [], [], [], [], 0
    layers = sorted(scene.mobjects, key=lambda m: getattr(m, "z_index", 0))

    def walk(m):
        nonlocal order
        order += 1
        if is_text(m):
            glyphs = [g for g in m.family_members_with_points() if g.get_fill_opacity() > 0.35 or g.get_stroke_opacity() * (g.get_stroke_width() > 0) > 0.35]
            b = np.array([box(g) for g in glyphs]) if glyphs else np.zeros((0, 4))
            if len(b):
                said = str(getattr(m, "tex_string", "") or getattr(m, "text", ""))[:70]
                texts.append((order, m, b, (b[:, 0].min(), b[:, 1].max(), b[:, 2].min(), b[:, 3].max()), said, glyphs))
            return
        if isinstance(m, ValueTracker):
            return
        if isinstance(m, VMobject) and len(m.points):
            fill = m.get_fill_opacity()
            line = m.get_stroke_opacity() if m.get_stroke_width() > 0.4 else 0
            if fill > 0.05 or line > 0.3:
                shapes.append((order, m, box(m), fill, line))
        if isinstance(m, Axes) and len(m.submobjects) >= 2:
            a, b = box(m[0]), box(m[1])
            if a is not None and b is not None:
                charts.append((order, (min(a[0], b[0]), max(a[1], b[1]), min(a[2], b[2]), max(a[3], b[3]))))
        elif len(m.submobjects) >= 5 and all(isinstance(d, Dot) for d in m.submobjects):
            clouds.append(np.array([d.get_center()[:2] for d in m.submobjects if d.get_fill_opacity() > 0.3]))
        for s in sorted(m.submobjects, key=lambda s: getattr(s, "z_index", 0)):
            walk(s)

    for m in layers:
        if m is not getattr(scene.camera, "frame", None):
            walk(m)
    out = []

    def covered(b, after):      # by something opaque drawn later
        return any(o > after and f > 0.8 and s[0] <= b[0] and s[1] >= b[1] and s[2] <= b[2] and s[3] >= b[3]
                   for o, _, s, f, _ in shapes)

    texts = [t for t in texts if not covered(t[3], t[0])]
    on = [t for t in texts if t[3][1] > x0 and t[3][0] < x1 and t[3][3] > y0 and t[3][2] < y1]
    home = x1 - x0 > FRAME_W - 0.05
    for o, m, g, b, said, glyphs in on:
        over = max(x0 - b[0], b[1] - x1, y0 - b[2], b[3] - y1)
        if over > 0.04:
            inside = (min(b[1], x1) - max(b[0], x0)) / max(b[1] - b[0], 1e-6)
            if home or 0.15 < inside < 0.97:
                out.append(("cut", said, round(float(over), 2)))
        under = ground(o, b, [(n, x, xb) for n, x, xb, f, _ in shapes if f > 0.6])
        if glyphs and getattr(m, "background_rectangle", None) is None:
            ink = glyphs[len(glyphs) // 2]
            back = shade(under) if under is not None else 0.006
            a, c = luminance(ink.get_fill_color()) * ink.get_fill_opacity() + back * (1 - ink.get_fill_opacity()), back
            ratio = (max(a, c) + 0.05) / (min(a, c) + 0.05)
            if ratio < 1.7 and ink.get_fill_opacity() > 0.6 and len(glyphs) > 2:
                out.append(("faint", said, round(float(ratio), 1)))
    for i, (o1, m, g, b, said, _) in enumerate(on):
        area = ((g[:, 1] - g[:, 0]) * (g[:, 3] - g[:, 2])).sum()
        for o2, m2, h, c, said2, _ in on[i + 1:]:
            if b[1] <= c[0] or c[1] <= b[0] or b[3] <= c[2] or c[3] <= b[2]:
                continue
            both = max(b[0], c[0]), min(b[1], c[1]), max(b[2], c[2]), min(b[3], c[3])
            if any(min(o1, o2) < o < max(o1, o2) and f > 0.6 and s[0] <= both[0] and s[1] >= both[1]
                   and s[2] <= both[2] and s[3] >= both[3] for o, _, s, f, _ in shapes):
                continue        # a card laid over the first of them
            w = np.minimum(g[:, None, 1], h[None, :, 1]) - np.maximum(g[:, None, 0], h[None, :, 0])
            t = np.minimum(g[:, None, 3], h[None, :, 3]) - np.maximum(g[:, None, 2], h[None, :, 2])
            hit = (np.clip(w, 0, None) * np.clip(t, 0, None)).sum()
            least = min(area, ((h[:, 1] - h[:, 0]) * (h[:, 3] - h[:, 2])).sum())
            if hit > 0.06 * least and least > 0:
                out.append(("clash", f"{said} // {said2}", round(float(hit / least), 2)))
    veil = max([o for o, _, s, fill, _ in shapes if fill > 0.5 and s[1] - s[0] > 0.9 * (x1 - x0)], default=0)
    for ot, _, g, b, said, _ in on:
        if ot < veil:
            continue            # dimmed, on purpose
        mid = np.c_[(g[:, 0] + g[:, 1]) / 2, (g[:, 2] + g[:, 3]) / 2]
        hid, half = np.zeros(len(g), bool), np.zeros(len(g), bool)
        card = max([o for o, _, s, fill, _ in shapes if o < ot and fill > 0.6       # the pill or card it is set on
                    and s[0] <= b[0] and s[1] >= b[1] and s[2] <= b[2] and s[3] >= b[3]], default=0)
        for o, m, s, fill, _ in shapes:
            if fill > 0.6 and s[0] < b[1] and s[1] > b[0] and s[2] < b[3] and s[3] > b[2]:
                on_it = Path2(m.points[:, :2]).contains_points(mid)
                if o > ot:
                    hid |= on_it
                elif o > max(veil, card) and not (s[0] <= b[0] and s[1] >= b[1] and s[2] <= b[2] and s[3] >= b[3]):
                    half |= on_it       # a word that runs off the drawing it lies on
        if hid.sum() >= 2 and hid.mean() > 0.08:
            out.append(("under", said, int(hid.sum())))
        elif half.sum() >= 3 and 0.06 < half.mean() < 0.85:
            out.append(("over", said, int(half.sum())))
    for o, m, s, fill, line in shapes:
        if line <= 0.3 or fill > 0.3:
            continue
        pts = None
        for ot, _, g, b, said, glyphs in on:
            if o < ot and glyphs and glyphs[0].get_stroke_width(background=True) > 0:
                continue        # it has a halo
            if o > ot and m.get_num_curves() <= 2 and min(s[1], b[1]) - max(s[0], b[0]) > 0.7 * (b[1] - b[0]) and s[1] - s[0] < 1.5 * (b[1] - b[0]):
                continue        # crossed out, on purpose
            if s[1] <= b[0] or b[1] <= s[0] or s[3] <= b[2] or b[3] <= s[2] or b[1] - b[0] < 0.5:
                continue
            if any(so > min(o, ot) and so < max(o, ot) and sf > 0.6 and sb[0] <= b[0] and sb[1] >= b[1] for so, _, sb, sf, _ in shapes):
                continue
            if pts is None:
                n = m.get_num_curves()
                if n > 400:
                    break
                q = m.points.reshape(-1, 4, 3)
                u = np.linspace(0, 1, max(4, int(160 / max(n, 1))))[:, None, None]
                pts = ((1 - u) ** 3 * q[:, 0] + 3 * u * (1 - u) ** 2 * q[:, 1] + 3 * u ** 2 * (1 - u) * q[:, 2] + u ** 3 * q[:, 3]).reshape(-1, 3)
            my = 0.22 * (b[3] - b[2])
            hits = ((pts[:, None, 0] > g[None, :, 0]) & (pts[:, None, 0] < g[None, :, 1]) &
                    (pts[:, None, 1] > np.maximum(g[None, :, 2], b[2] + my)) & (pts[:, None, 1] < np.minimum(g[None, :, 3], b[3] - my))).any(0).sum()
            if hits >= max(2, 0.12 * len(g)):
                out.append(("struck", said, int(hits)))
    for a0, a1, b0, b1 in {c for _, c in charts}:
        def beyond(p):          # how far outside the chart each point lies
            return np.max([a0 - p[:, 0], p[:, 0] - a1, b0 - p[:, 1], p[:, 1] - b1], axis=0)

        for o, m, s, fill, line in shapes:
            if line <= 0.3 or fill > 0.3 or s[1] - s[0] < 0.15 or s[3] - s[2] < 0.15 or type(m).__name__.endswith("Rectangle"):
                continue        # nothing, a filled shape, or a level or upright line: a reference, a leader, an axis
            if s[1] <= a0 or s[0] >= a1 or s[3] <= b0 or s[2] >= b1 or (s[0] < a0 and s[1] > a1 and s[2] < b0 and s[3] > b1):
                continue
            q = m.points[:len(m.points) // 4 * 4].reshape(-1, 4, 3)
            d = beyond(np.concatenate([(1 - u) * q[:, 0] + u * q[:, 3] for u in (0, 0.2, 0.4, 0.6, 0.8, 1)]))
            if (d <= 0.02).mean() > 0.3 and d.max() > 0.3:
                out.append(("off", type(m).__name__, round(float(d.max()), 2)))
        for c in clouds:
            if len(c) >= 5:
                d = beyond(c)
                if (d <= 0.02).mean() > 0.6 and d.max() > 0.15:
                    out.append(("off", f"{int((d > 0.15).sum())} of {len(c)} dots", round(float(d.max()), 2)))
    return out


def filled(scene) -> dict:
    """{chart: (lowest, highest)} for what is drawn in each chart, as shares of its height: a chart whose curves keep to
    the bottom half has the wrong axis.  ``None`` for one with nothing in it yet."""
    from manim import Axes, VMobject

    from explainer.director import box, is_text
    from explainer.waiting import _straight

    charts, marks = {}, []

    def walk(m):
        if is_text(m) or getattr(m, "guest", False):        # a picture that waits in an empty chart is not its curve
            return
        if type(m).__name__ in ("DashedLine", "DashedVMobject") and _straight(m):
            return
        if isinstance(m, Axes) and len(m.submobjects) >= 2:
            a, b = box(m[0]), box(m[1])
            if a is None or b is None:
                return
            c = tuple(round(float(v), 2) for v in (min(a[0], b[0]), max(a[1], b[1]), min(a[2], b[2]), max(a[3], b[3])))
            if c[1] - c[0] > 2 and c[3] - c[2] > 1.2:
                charts[c] = None
            return
        if isinstance(m, VMobject) and len(m.points) and (m.get_fill_opacity() > 0.15 or (m.get_stroke_opacity() > 0.3 and m.get_stroke_width() > 1)):
            marks.append(box(m))
        for x in m.submobjects:
            walk(x)

    for m in scene.mobjects:
        if m is not getattr(scene.camera, "frame", None):
            walk(m)
    for c in charts:
        a0, a1, b0, b1 = c
        on = [s for s in marks if s[0] > a0 - 0.2 and s[1] < a1 + 0.2 and s[2] > b0 - 0.2 and s[3] < b1 + 0.2 and s[0] < a1 and s[2] < b1]
        if on:
            charts[c] = (min(s[2] for s in on) - b0) / (b1 - b0), (max(s[3] for s in on) - b0) / (b1 - b0)
    return charts


# ------------------------------------------------------------------------------------------------------- one scene
def scene_job(job):
    film, module, cls, limit = job
    t0 = time.time()
    gc.freeze()         # a scene copies a great many small objects: collect seldom, and never what was loaded before it
    gc.set_threshold(200_000, 20, 50)
    signal.signal(signal.SIGALRM, lambda *_: (_ for _ in ()).throw(TimeoutError(f"over {limit} s")))
    signal.alarm(limit)
    got = {"film": film, "scene": cls, "faults": [], "frames": [], "seconds": 0.0}
    os.environ["EXPLAINER_VIDEO"] = film
    try:
        _walk(film, module, cls, got)
    except BaseException as e:       # noqa: BLE001  a scene may raise anything, SystemExit too
        tb = [f for f in traceback.extract_tb(e.__traceback__) if "/videos/" in f.filename or "/explainer/" in f.filename]
        at = f"{Path(tb[-1].filename).name}:{tb[-1].lineno}" if tb else ""
        mine = next((f"{Path(f.filename).name}:{f.lineno}" for f in reversed(tb) if "/videos/" in f.filename), "")
        got["faults"].append(["crash", f"{type(e).__name__}: {str(e)[:200]}", at, mine, 0])
    signal.alarm(0)
    atexit._run_exitfuncs()      # a forked worker leaves without them: its TeX folder would stay behind
    got["took"] = round(time.time() - t0, 1)
    return got


def _clips(film: str) -> None:
    """A film's own ``compute`` writes the sound its intermission plays.  Where that has not been run, do that item
    alone when the scene asks for the clip."""
    if not film.startswith("econ"):
        return
    import inspect

    from explainer.music.monochord.audio import ClipStore
    from explainer.paths import video_package

    load = ClipStore.load

    def find(self, name):
        if not self.has(name):
            items = importlib.import_module(f"{video_package(self.part)}.compute").ITEMS
            for make in items.values():
                if f'.save("{name}"' in inspect.getsource(make):
                    make()
                    break
        return load(self, name)

    ClipStore.load = find


def _count_dots(module, got):
    """A ``scatter(ax, x, y, ...)`` that leaves out what the axes do not reach says so in the report."""
    import inspect

    import numpy as np

    mod = sys.modules[module]
    draw = getattr(mod, "scatter", None)
    if not inspect.isfunction(draw) or list(inspect.signature(draw).parameters)[:1] != ["ax"]:
        return

    def scatter(ax, x, y, *a, **k):
        g = draw(ax, x, y, *a, **k)
        given = int((np.isfinite(np.asarray(x, float)) & np.isfinite(np.asarray(y, float))).sum())
        if 0 < len(g) < given:
            f = sys._getframe(1)
            got["faults"].append(["lost", f"{given - len(g)} of {given} points", 0, f"{Path(f.f_code.co_filename).name}:{f.f_lineno}", 0])
        return g

    mod.scatter = scatter


def _walk(film, module, cls, got):
    import numpy as np
    from manim import config
    from shared_tex import share

    share()
    _clips(film)
    config.pixel_width, config.pixel_height, config.frame_rate = 640, 360, 5
    Scene = getattr(importlib.import_module(module), cls)
    _count_dots(module, got)
    shots = OUT / "frames" / film
    shots.mkdir(parents=True, exist_ok=True)
    seen: dict = {}
    charts: dict = {}
    words: dict = {}
    bare: dict = {}
    state = {"still": 0.0, "last": None, "n": 0, "depth": 0, "beat": 0, "bare": []}

    def finger(scene):
        frame = getattr(scene.camera, "frame", None)
        h = hashlib.md5()
        for m in scene.mobjects:
            for x in m.get_family():
                if len(getattr(x, "points", ())):
                    h.update(np.round(x.points[::3], 2).tobytes())
                    if hasattr(x, "fill_rgbas"):
                        h.update(np.round(x.fill_rgbas, 2).tobytes())
        h.update(b"" if frame is None else np.round([frame.width, *frame.get_center()], 2).tobytes())
        return h.hexdigest()

    class Walk(Scene):
        def play(self, *anims, **kw):
            t = self.renderer.time
            state["depth"] += 1
            try:
                r = super().play(*anims, **kw)
            finally:
                state["depth"] -= 1
            dt = self.renderer.time - t
            if state["depth"] or dt <= 0:
                return r
            waits = all(type(a).__name__ == "Wait" for a in anims)
            self._walk_words()
            if state["bare"] and not waits:         # is one of them filled now?
                now = filled(self)
                state["bare"] = [b for b in state["bare"] if now.get(b[2], 0) is None]
            for b in state["bare"] if not getattr(self, "_guest", None) else ():
                b[0] += dt
            if not waits:
                state["still"] = 0.0
                return r
            alive = any(x.has_time_based_updater() for x in self.get_mobject_family_members())
            state["still"] = 0.0 if alive else state["still"] + dt
            if state["still"] >= STILL and state["still"] - dt < STILL:
                got["faults"].append(["still", "", 0, self._walk_where(), STILL])
            if state["still"] >= STILL:
                [f for f in got["faults"] if f[0] == "still"][-1][4] = round(state["still"], 1)
            if dt >= HELD:
                self._walk_held(t, dt)
            return r

        def _file(self, *a, **k):       # the director puts large words away, or breathes, below this class
            if getattr(self, "_big", None):
                state["still"] = 0.0
            return super()._file(*a, **k)

        def _murmur(self, *a, **k):
            anim = super()._murmur(*a, **k)
            if anim is not None:
                state["still"] = 0.0
            return anim

        def _walk_words(self):          # when each sentence on the screen came
            from explainer.director import is_text

            now = self.renderer.time

            def walk(m):
                if is_text(m):
                    said = str(getattr(m, "tex_string", "") or getattr(m, "text", ""))
                    if len(said.split()) >= 5 and any(g.get_fill_opacity() > 0.05 for g in m.family_members_with_points()[:3]):
                        words.setdefault(said, now)     # dimmed while it is said large, it still counts
                    return
                for x in m.submobjects:
                    walk(x)

            for m in [*self.mobjects, *((getattr(self, "_big", None) or (0, []))[1])]:      # or said large in its stead
                walk(m)

        def clear_scene(self, *a, **k):
            self._walk_words()
            for said, since in words.items():
                n, up = len(said.split()), max(self.renderer.time, getattr(self, "_read_by", 0.0)) - since    # the director waits
                if up < min(2.0, 0.5 + 0.15 * n) - 0.2:
                    got["faults"].append(["brief", said[:70], n, self._walk_where(), round(up, 1)])
            words.clear()
            state["bare"] = []
            r = super().clear_scene(*a, **k)
            state["beat"] += 1
            return r

        def _walk_where(self):
            f = sys._getframe(2)
            while f and "/videos/" not in f.f_code.co_filename.replace("\\", "/"):
                f = f.f_back
            return f"{Path(f.f_code.co_filename).name}:{f.f_lineno}" if f else ""

        def _walk_held(self, t, dt):
            frame = getattr(self.camera, "frame", None)
            if frame is None:
                view = (-FRAME_W / 2, FRAME_W / 2, -4, 4)
            else:
                (cx, cy, _), w, h = frame.get_center(), frame.width, frame.height
                view = (cx - w / 2, cx + w / 2, cy - h / 2, cy + h / 2)
            key = finger(self)
            if key == state["last"]:
                return
            state["last"] = key
            state["bare"] = []
            for c, used in filled(self).items():
                if used is None:
                    state["bare"].append(bare.setdefault((state["beat"], c), [0.0, self._walk_where(), c]))
                    continue
                lo, hi = used
                old = charts.setdefault((state["beat"], c), [lo, hi, self._walk_where(), 0.0])
                old[0], old[1], old[3] = min(old[0], lo), max(old[1], hi), old[3] + dt
            try:
                faults = look(self, view)
            except Exception as e:      # the measure's fault, not the film's
                faults = [("measure", f"{type(e).__name__}: {e} {traceback.extract_tb(e.__traceback__)[-1].lineno}"[:120], 0)]
            on = [m for m in self.mobjects if m is not frame and type(m).__name__ != "ValueTracker" and any(
                len(getattr(x, "points", ())) or type(x).__name__ == "ImageMobject" for x in m.get_family())]
            if not on and dt >= 2.0:
                faults.append(("empty", "", 0))
            for kind, what, more in faults:
                at = seen.get((kind, what))
                if at:
                    at[4] = round(at[4] + dt, 1)
                else:
                    seen[kind, what] = row = [kind, what, more, self._walk_where(), round(dt, 1)]
                    got["faults"].append(row)
            self.renderer.update_frame(self)
            name = shots / f"{cls}_{state['n']:03}.png"
            from PIL import Image
            Image.fromarray(self.renderer.get_frame()[:, :, :3]).save(name)
            state["n"] += 1
            f = sys._getframe(1)
            while f and f.f_code.co_name != "storyboard":
                f = f.f_back
            got["frames"].append([name.name, round(t, 1), round(dt, 1), sorted({k for k, *_ in faults}), f is not None,
                                  state["beat"]])

    Walk.__module__, Walk.__name__ = Scene.__module__, cls
    s = Walk(skip_animations=True)       # the scene picks its own camera (a moving one, mostly)
    renderer = s.renderer
    drawn = renderer.update_frame
    renderer.save_static_frame_data = lambda *a, **k: None
    renderer.render = lambda *a, **k: None
    quiet = {"on": True}

    def update_frame(*a, **k):
        if not quiet["on"]:
            return drawn(*a, **k)

    renderer.update_frame = update_frame
    held = s._walk_held

    def with_ink(*a):
        quiet["on"] = False
        try:
            held(*a)
        finally:
            quiet["on"] = True

    s._walk_held = with_ink
    s.setup()
    s.construct()
    got["seconds"] = round(renderer.time, 1)
    got["headlines"] = [[x["time"], x["headline"]] for x in getattr(s, "shots", ()) if "headline" in x]    # headings
    # that stood alone, and the picture each got (``explainer/headline.py``)
    got["guests"] = [[x["time"], x["guest"]] for x in getattr(s, "shots", ()) if "guest" in x]      # pictures in empty charts
    for up, where, _ in bare.values():
        if up > 10:
            got["faults"].append(["bare", "a chart with nothing in it", 0, where, round(up, 1)])
    for lo, hi, where, held_for in charts.values():
        if hi < 0.5 or hi - max(lo, 0) < 0.3:       # half the chart or more is never used
            got["faults"].append(["low", f"{100 * max(lo, 0):.0f}-{100 * hi:.0f}% of the height", round(float(hi - lo), 2), where, round(held_for, 1)])


def _child(job, to) -> None:
    to.send(scene_job(job))
    to.close()
    os._exit(0)


def workers(jobs, n: int, most: int):
    """``(job, what scene_job found)`` for each job as it ends, each in a process of its own, ``n`` at a time.  One that
    is killed (the memory ran out) is tried once more when nothing else is running."""
    ctx = mp.get_context("fork")
    waiting, alone, on = list(jobs), [], {}
    while waiting or alone or on:
        while waiting and len(on) < n or (alone and not on and not waiting):
            job, again = (waiting.pop(0), False) if waiting else (alone.pop(0), True)
            here, there = ctx.Pipe(duplex=False)
            p = ctx.Process(target=_child, args=(job, there))
            p.start()
            there.close()
            on[here] = (p, job, again, time.time())
            if again:
                break
        for here in mp.connection.wait(list(on), timeout=5):
            p, job, again, _ = on.pop(here)
            try:
                got = here.recv()
            except EOFError:
                got = None
            p.join()
            if got is None and not again:
                alone.append(job)
                continue
            yield job, got or {"film": job[0], "scene": job[2], "frames": [], "seconds": 0.0, "took": 0.0,
                               "faults": [["crash", f"killed (exit {p.exitcode}): out of memory?", "", "", 0]]}
        for p, _, _, since in on.values():
            if time.time() - since > most + 60:     # stuck where the alarm does not reach
                p.kill()


# -------------------------------------------------------------------------------------------------------- the films
def key_of(film: str) -> str:
    from explainer.paths import video_dir

    h = hashlib.md5()
    for f in sorted(Path(video_dir(film)).glob("*.py")):
        h.update(f.read_bytes())
    return h.hexdigest()


def sheet(film: str, scenes: list[dict], cols: int = 10) -> None:
    from PIL import Image, ImageDraw

    cells = [(s["scene"], i, f) for s in scenes for i, f in enumerate(s["frames"])]
    if not cells:
        return
    w, h = WIDE, WIDE * 9 // 16
    rows = -(-len(cells) // cols)
    out = Image.new("RGB", (cols * (w + 4), rows * (h + 4)), "#3A3F4B")
    d = ImageDraw.Draw(out)
    for k, (cls, i, (name, _, _, bad, *_)) in enumerate(cells):
        x, y = (k % cols) * (w + 4), (k // cols) * (h + 4)
        p = OUT / "frames" / film / name
        if p.exists():
            out.paste(Image.open(p).resize((w, h)), (x, y))
        d.text((x + 3, y + 2), (cls if i == 0 else "") + f" {name[-7:-4]}", fill="#FFD166" if i == 0 else "#667")
        if bad:
            d.rectangle([x, y, x + w, y + h], outline="#FF4040", width=3)
    out.save(OUT / f"{film}.jpg", quality=82)


def report(names, kinds=None, limit=40) -> None:
    order = {"crash": 0, "measure": 0.5, "empty": 1, "clash": 2, "under": 2.5, "over": 2.6, "cut": 3, "faint": 4, "struck": 5, "off": 5.5, "lost": 5.6, "low": 5.7, "brief": 5.8, "bare": 5.9, "still": 6}
    rows, n = [], {}
    for film in films(names):
        p = OUT / f"{film}.json"
        if not p.exists():
            print(f"{film}: not walked")
            continue
        for s in json.loads(p.read_text())["scenes"]:
            for kind, what, more, at, secs in s["faults"]:
                n[kind] = n.get(kind, 0) + 1
                if not kinds or kind in kinds:
                    rows.append((order[kind], -secs, f"{kind:6} {film + '.' + s['scene']:24} {at:24} {secs:5.0f}s {more!s:>5}  {what}"))
    print("  ".join(f"{k} {v}" for k, v in sorted(n.items(), key=lambda kv: order[kv[0]])))
    for *_, r in sorted(rows)[:limit]:
        print(r[:230])


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("films", nargs="+")
    ap.add_argument("--scenes", nargs="*")
    ap.add_argument("--resume", action="store_true")
    ap.add_argument("--report", action="store_true")
    ap.add_argument("--kinds", nargs="*")
    ap.add_argument("-n", type=int, default=40)
    ap.add_argument("-j", type=int, default=4)
    ap.add_argument("--timeout", type=int, default=600)
    args = ap.parse_args()
    if args.report:
        report(args.films, args.kinds, args.n)
        return 0
    os.environ.update(EXPLAINER_TTS="silent", OMP_NUM_THREADS="1", OPENBLAS_NUM_THREADS="1", PYTHONWARNINGS="ignore")
    OUT.mkdir(parents=True, exist_ok=True)
    import manim  # noqa: F401  loaded once; every scene is a fork of this process
    from manim import config, logger
    from explainer.paths import video_package

    for shared in ("scipy.stats", "scipy.optimize", "explainer.director", "explainer.storyboard", "explainer.alive",
                   "explainer.chapter_art", "explainer.endscreen", *(f"explainer.{n}" for n in SERIES)):
        importlib.import_module(shared)
    logger.setLevel("ERROR")
    config.dry_run, config.disable_caching, config.progress_bar = True, True, "none"
    names = films(args.films)
    keys = {f: key_of(f) for f in names}
    if args.resume:
        names = [f for f in names if not (OUT / f"{f}.json").exists()
                 or json.loads((OUT / f"{f}.json").read_text())["key"] != keys[f]]
    todo = {f: [(f, f"{video_package(f)}.{m}", c, args.timeout) for m, c, *_ in importlib.import_module(f"{video_package(f)}.manifest").SCENES
                if not args.scenes or c in args.scenes] for f in names}
    crashed = 0
    done: dict = {f: {} for f in names}
    for job, got in workers([j for f in names for j in todo[f]], args.j, args.timeout):
        f = job[0]
        done[f][job[2]] = got
        if len(done[f]) < len(todo[f]):
            continue
        scenes = [done[f][j[2]] for j in todo[f]]       # a film is reported as soon as it is done
        record = OUT / f"{f}.json"
        if not args.scenes:
            record.write_text(json.dumps({"key": keys[f], "scenes": scenes}))
        elif record.exists():       # the scenes walked again take the place of what was found in them before
            old = json.loads(record.read_text())
            old["scenes"] = [done[f].get(s["scene"], s) for s in old["scenes"]]
            record.write_text(json.dumps(old))
        sheet(f, scenes)
        n: dict = {}
        for s in scenes:
            for k, *_ in s["faults"]:
                n[k] = n.get(k, 0) + 1
        crashed += n.get("crash", 0)
        print(f"{f:10} {len(scenes):3} scenes {sum(s['seconds'] for s in scenes) / 60:5.1f} min  work {sum(s['took'] for s in scenes):5.0f} s  "
              + "  ".join(f"{k} {v}" for k, v in sorted(n.items())), flush=True)
        if args.scenes:
            for s in scenes:
                for x in s["faults"]:
                    seen = next((fr[0] for fr in s["frames"] if x[0] in fr[3]), "")
                    print("   ", s["scene"], *x, seen)
    return 1 if crashed else 0


if __name__ == "__main__":
    raise SystemExit(main())
