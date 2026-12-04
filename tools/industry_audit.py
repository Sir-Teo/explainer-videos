"""Audit *Industry, Built* films beat by beat, without rendering: how full, how graphic and how animated each frame is.

    EXPLAINER_TTS=silent python tools/industry_audit.py industry64            # one part (scenes run in parallel)
    EXPLAINER_TTS=silent python tools/industry_audit.py all -j 8              # every part, then the report
    python tools/industry_audit.py report                                     # rewrite the report from the cache
    python tools/industry_audit.py summary                                    # one row per part, for AUDIT.md
    python tools/industry_audit.py compare renders/audit_baseline             # before against after

Each scene runs in a subprocess with manim's dry run.  At every ``clear_scene`` (the end of a beat) the frame's
mobjects are measured on a 32 x 18 grid, leaving out the bottom strip where sources and estimate tags sit:

* ``fill``: share of the grid's cells that something occupies (text, a drawing, a chart);
* ``graphic``: share of the occupied cells held by something other than text;
* ``motion``: share of the beat's time in which something on screen moves (animations, not waits, not the camera);
* ``camera``: seconds in which only the camera moves (the slow push-in of ``IndustryScene.wait``);
* ``words``: words of narration over the beat, and ``still``: seconds in which nothing moves at all;
* ``reveals``: the animations used, by kind, and ``fade_only``: whether every reveal was a plain fade.

Results are cached in ``renders/audit/<part>/<Scene>.json``; ``report`` writes ``renders/audit/REPORT.md`` with a
score per part and the weakest beats to fix first.
"""

from __future__ import annotations

import argparse
import concurrent.futures as cf
import importlib
import inspect
import json
import os
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "renders" / "audit"
GW, GH = 32, 18
FW, FH = 14.222, 8.0
BOTTOM = -3.35          # below this: sources, estimate tags, the question strip
TEXT_TYPES = ("SingleStringMathTex", "MathTex", "Tex", "Text", "MarkupText", "Paragraph")
MOVING = {"GrowFromEdge", "GrowFromCenter", "GrowFromPoint", "Create", "DrawBorderThenFill", "Write", "Transform",
          "ReplacementTransform", "TransformMatchingShapes", "TransformMatchingTex", "MoveToTarget", "ApplyMethod",
          "Rotate", "Rotating", "Indicate", "Flash", "Circumscribe", "Wiggle", "ShowPassingFlash", "MoveAlongPath",
          "SpinInFromNothing", "Uncreate", "ShrinkToCenter", "GrowArrow", "_MethodAnimation", "AnimationGroup",
          "LaggedStart", "Succession", "UpdateFromAlphaFunc", "UpdateFromFunc", "Homotopy", "FadeTransform",
          "CountUp", "Pop", "Sweep", "Build"}


# --------------------------------------------------------------------------------------------------- one scene
def _is_text(m) -> bool:
    return any(c.__name__ in TEXT_TYPES for c in type(m).__mro__)


def _cells(x0, x1, y0, y1):
    i0 = max(0, int((x0 + FW / 2) / FW * GW))
    i1 = min(GW - 1, int((x1 + FW / 2) / FW * GW))
    j0 = max(0, int((y0 + FH / 2) / FH * GH))
    j1 = min(GH - 1, int((y1 + FH / 2) / FH * GH))
    return {(i, j) for i in range(i0, i1 + 1) for j in range(j0, j1 + 1)}


def _visible(m) -> bool:
    try:
        fo = m.get_fill_opacity() if hasattr(m, "get_fill_opacity") else 1
        so = m.get_stroke_opacity() if hasattr(m, "get_stroke_opacity") else 1
        sw = m.get_stroke_width() if hasattr(m, "get_stroke_width") else 1
        return fo > 0.05 or (so > 0.05 and sw > 0)
    except Exception:
        return True


def measure(mobjects) -> dict:
    """Occupied cells of the frame, split into text and graphics."""
    import numpy as np
    text, graphic = set(), set()
    n_text, min_size, chars = 0, 99.0, 0

    def walk(m):
        nonlocal n_text, min_size, chars
        if _is_text(m):
            if m.get_center()[1] < BOTTOM:
                return
            if not _visible(m.family_members_with_points()[0] if m.family_members_with_points() else m):
                return
            c = _cells(m.get_left()[0], m.get_right()[0], m.get_bottom()[1], m.get_top()[1])
            text.update(c)
            n_text += 1
            try:
                fs = getattr(m, "font_size", None)
            except ZeroDivisionError:  # an empty string has no height to measure
                fs = None
            if fs:
                min_size = min(min_size, float(fs))
            s = getattr(m, "tex_string", "") or ""
            chars += len(re.sub(r"\\[a-z]+|[{}\\]", "", s))
            return
        for s in m.submobjects:
            walk(s)
        # a shape with children (a bar carrying its label) is counted as well as its children; a group has no points
        pts = m.get_points() if hasattr(m, "get_points") else []
        if len(pts) == 0 or not _visible(m):
            return
        if m.get_center()[1] < BOTTOM and m.height < 0.4:
            return
        try:
            filled = m.get_fill_opacity() > 0.05
        except AttributeError:  # a ValueTracker or other point-holding helper, not drawn
            return
        if filled:
            graphic.update(_cells(m.get_left()[0], m.get_right()[0], m.get_bottom()[1], m.get_top()[1]))
        else:
            for p in np.asarray(pts)[:: max(1, len(pts) // 40)]:
                graphic.update(_cells(p[0], p[0], p[1], p[1]))

    for m in mobjects:
        walk(m)
    occupied = text | graphic
    return dict(fill=len(occupied) / (GW * GH), graphic=(len(graphic) / len(occupied)) if occupied else 0.0,
                text_items=n_text, min_font=None if min_size == 99.0 else min_size, chars=chars,
                left=len({c for c in occupied if c[0] < GW // 2}) / (GW * GH / 2),
                right=len({c for c in occupied if c[0] >= GW // 2}) / (GW * GH / 2))


def run_scene(module: str, cls: str, out: Path, slot: str = "0") -> None:
    """Run one scene in this process (manim dry run) and write its beats to ``out``."""
    sys.path.insert(0, str(ROOT))
    from manim import config
    config.quality = "low_quality"
    config.dry_run = True
    config.disable_caching = True
    config.media_dir = str(OUT / f"media{slot}")
    Scene = getattr(importlib.import_module(module), cls)
    beats: list[dict] = []
    cur = dict(words=0, still=0.0, moving=0.0, camera=0.0, start=0.0, reveals={}, said=[])

    def caller():
        found = "?"
        for fr in inspect.stack()[2:]:
            if fr.filename.endswith(".py") and "/videos/industry/" in fr.filename and fr.function != "construct":
                stem = Path(fr.filename).stem
                if re.match(r"s\d", stem):
                    return f"{stem}.{fr.function}"
                if found == "?":
                    found = f"{stem}.{fr.function}"
        return found

    class Audit(Scene):
        def voiceover(self, text, *a, **k):
            clean = re.sub(r"<[^>]+>", " ", text)
            cur["words"] += len(clean.split())
            cur["said"].append(clean.strip()[:160])
            return super().voiceover(text, *a, **k)

        def play(self, *anims, **kw):
            t0 = self.renderer.time
            names = []
            for a in anims:
                n = type(a).__name__
                names.append(n)
                if n in ("AnimationGroup", "LaggedStart", "Succession"):
                    names.extend(type(x).__name__ for x in getattr(a, "animations", []))
            frame = getattr(self.camera, "frame", None)
            camera_only = frame is not None and all(getattr(a, "mobject", None) is frame for a in anims)
            r = super().play(*anims, **kw)
            dt = self.renderer.time - t0
            if names and all(n == "Wait" for n in names):
                cur["still"] += dt
            elif camera_only:  # the camera's slow push-in: the frame moves, nothing in it does
                cur["camera"] += dt
            else:
                cur["moving"] += dt
                for n in names:
                    cur["reveals"][n] = cur["reveals"].get(n, 0) + 1
            return r

        def clear_scene(self, *a, **k):
            m = measure(self.mobjects)
            total = max(1e-6, self.renderer.time - cur["start"])
            rev = cur["reveals"]
            fades = sum(v for n, v in rev.items() if n in ("FadeIn", "FadeOut"))
            moving = sum(v for n, v in rev.items() if n in MOVING)
            beats.append(dict(where=caller(), words=cur["words"], seconds=round(total, 2),
                              motion=round(cur["moving"] / total, 3), still=round(cur["still"], 2),
                              camera=round(cur["camera"], 2), reveals=rev,
                              fade_only=moving == 0 and fades > 0, said=" / ".join(cur["said"])[:300], **m))
            r = super().clear_scene(*a, **k)
            cur.update(words=0, still=0.0, moving=0.0, camera=0.0, start=self.renderer.time, reveals={}, said=[])
            return r

    Audit().render()
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(dict(module=module, scene=cls, beats=beats), indent=1))


# ----------------------------------------------------------------------------------------------------- driving
def scenes_of(part: str):
    sys.path.insert(0, str(ROOT))
    from explainer.paths import video_package
    pkg = video_package(part)
    man = importlib.import_module(f"{pkg}.manifest")
    return [(f"{pkg}.{m}", c) for m, c, *_ in man.SCENES]


def audit_part(part: str, jobs: int = 6) -> list[str]:
    import queue
    todo = [(m, c, OUT / part / f"{c}.json") for m, c in scenes_of(part)]
    fails = []
    slots = queue.Queue()
    for k in range(jobs):
        slots.put(f"_{part}_{k}")       # a media folder per part and worker: audits of different parts run side by side

    def one(t):
        m, c, out = t
        slot = slots.get()
        try:
            p = subprocess.run([sys.executable, __file__, "_scene", m, c, str(out), slot], cwd=ROOT, capture_output=True,
                               text=True, env={**os.environ, "EXPLAINER_TTS": "silent"}, timeout=1800)
        finally:
            slots.put(slot)
        return c, p.returncode, p.stderr[-600:]

    with cf.ThreadPoolExecutor(jobs) as ex:
        for c, rc, err in ex.map(one, todo):
            if rc:
                fails.append(f"{part}.{c}: {err.strip().splitlines()[-1] if err.strip() else rc}")
    return fails


def load(part: str) -> list[dict]:
    out = []
    for m, c in scenes_of(part):
        f = OUT / part / f"{c}.json"
        if f.exists():
            d = json.loads(f.read_text())
            for b in d["beats"]:
                b["scene"] = c
                out.append(b)
    return out


def score(beats: list[dict]) -> dict:
    """A part's numbers; content beats leave out chapter cards and title cards (beats with no measured content)."""
    content = [b for b in beats if b["words"] >= 25 and not b["where"].endswith(".card")]
    if not content:
        return {}
    n = len(content)
    mean = lambda k: sum(b[k] for b in content) / n  # noqa: E731
    sparse = [b for b in content if b["fill"] < 0.20]
    textual = [b for b in content if b["graphic"] < 0.25]
    fades = [b for b in content if b["fade_only"]]
    words = sum(b["words"] for b in content)
    still = sum(b["still"] for b in content)
    camera = sum(b.get("camera", 0.0) for b in content)
    total = sum(b["seconds"] for b in content)
    return dict(beats=n, fill=mean("fill"), graphic=mean("graphic"), motion=sum(b["motion"] * b["seconds"] for b in content) / total,
                sparse=len(sparse) / n, textual=len(textual) / n, fade_only=len(fades) / n, words=words,
                still_share=still / total, camera_share=camera / total,
                small_text=sum(1 for b in content if (b["min_font"] or 99) < 14) / n)


def report(parts: list[str]) -> str:
    rows, worst = [], []
    for p in parts:
        b = load(p)
        s = score(b)
        if not s:
            continue
        # a single index: fuller, more graphic, more moving frames score higher (0-100)
        idx = 100 * (0.35 * min(1, s["fill"] / 0.45) + 0.35 * s["graphic"] + 0.30 * min(1, s["motion"] / 0.35))
        rows.append((p, s, idx))
        for x in b:
            if x["words"] >= 25:
                bad = (0.20 - x["fill"]) * 2 + (0.25 - x["graphic"]) + (0.15 - x["motion"])
                worst.append((bad, p, x))
    rows.sort(key=lambda r: int(r[0].replace("industry", "")))
    lines = ["# Industry, Built: frame audit", "",
             "Every beat measured at its last frame (32 x 18 grid, bottom source strip left out). `fill`: share of the "
             "frame occupied; `graphic`: share of the occupied frame that is not text; `motion`: share of the beat's time "
             "in which something moves; `sparse`: beats under 20% fill; `textual`: beats under 25% graphic; `fade only`: "
             "beats whose every reveal is a plain fade; `camera`: share of the time in which only the camera moves (the slow "
             "push-in); `still`: share of the time in which nothing moves at all.", "",
             "| Part | beats | fill | graphic | motion | sparse | textual | fade only | camera | still | index |",
             "|---|---|---|---|---|---|---|---|---|---|---|"]
    for p, s, idx in rows:
        lines.append(f"| {p} | {s['beats']} | {100 * s['fill']:.0f}% | {100 * s['graphic']:.0f}% | {100 * s['motion']:.0f}% | "
                     f"{100 * s['sparse']:.0f}% | {100 * s['textual']:.0f}% | {100 * s['fade_only']:.0f}% | "
                     f"{100 * s['camera_share']:.0f}% | {100 * s['still_share']:.0f}% | {idx:.0f} |")
    if rows:
        allb = [x for p, *_ in rows for x in load(p)]
        t = score(allb)
        lines += ["", f"All parts: {t['beats']} content beats; fill {100 * t['fill']:.0f}%, graphic {100 * t['graphic']:.0f}%, "
                  f"motion {100 * t['motion']:.0f}%, sparse {100 * t['sparse']:.0f}%, textual {100 * t['textual']:.0f}%, "
                  f"fade only {100 * t['fade_only']:.0f}%, camera only {100 * t['camera_share']:.0f}%, "
                  f"still {100 * t['still_share']:.0f}%."]
    worst.sort(key=lambda w: -w[0])
    lines += ["", "## The weakest beats", "", "| Part | where | fill | graphic | motion | words | it says |", "|---|---|---|---|---|---|---|"]
    for bad, p, x in worst[:120]:
        lines.append(f"| {p} | `{x['where']}` | {100 * x['fill']:.0f}% | {100 * x['graphic']:.0f}% | {100 * x['motion']:.0f}% | "
                     f"{x['words']} | {x['said'][:90].replace('|', '/')} |")
    return "\n".join(lines) + "\n"


def compare(before_dir: Path) -> str:
    """A table of every part audited both before (``before_dir``) and now, with the totals."""
    global OUT
    now_dir = OUT
    rows, tb, ta = [], [], []
    for p in all_parts():
        OUT = before_dir
        b = load(p)
        OUT = now_dir
        a = load(p)
        if not b or not a:
            continue
        sb, sa = score(b), score(a)
        tb += b
        ta += a
        rows.append((p, sb, sa))
    OUT = now_dir
    keys = ("fill", "graphic", "motion", "sparse", "textual", "fade_only", "camera_share", "still_share")
    head = ["frame filled", "graphic share", "time something moves", "sparse beats", "text-only beats", "fade-only beats",
            "only the camera moves", "nothing moves"]
    lines = ["| Part | " + " | ".join(head) + " |", "|---|" + "---|" * len(head)]
    for p, sb, sa in rows:
        lines.append(f"| {p.replace('industry', '')} | " + " | ".join(f"{100 * sb[k]:.0f}% → {100 * sa[k]:.0f}%" for k in keys) + " |")
    if rows:
        sb, sa = score(tb), score(ta)
        lines.append("| **all** | " + " | ".join(f"**{100 * sb[k]:.0f}% → {100 * sa[k]:.0f}%**" for k in keys) + " |")
    return "\n".join(lines) + "\n"


def summary() -> str:
    """Every part audited now, one row each, with the totals: the table in videos/industry/AUDIT.md."""
    keys = ("fill", "graphic", "motion", "sparse", "textual", "camera_share", "still_share")
    head = ["frame filled", "graphic share", "time something moves", "sparse beats", "text-only beats",
            "only the camera moves", "nothing moves"]
    lines = ["| Part | beats | " + " | ".join(head) + " |", "|---|---|" + "---|" * len(head)]
    allb = []
    for p in all_parts():
        b = load(p)
        s = score(b) if b else {}
        if not s:
            continue
        allb += b
        lines.append(f"| {p.replace('industry', '')} | {s['beats']} | " + " | ".join(f"{100 * s[k]:.0f}%" for k in keys) + " |")
    if allb:
        t = score(allb)
        lines.append(f"| **all** | **{t['beats']}** | " + " | ".join(f"**{100 * t[k]:.0f}%**" for k in keys) + " |")
    return "\n".join(lines) + "\n"


def all_parts() -> list[str]:
    return [f"industry{n}" for n in range(1, 65) if (ROOT / "videos" / "industry" / f"industry{n}" / "manifest.py").exists()]


def main(argv=None):
    if argv and argv[0] == "_scene":
        run_scene(argv[1], argv[2], Path(argv[3]), argv[4] if len(argv) > 4 else "0")
        return
    if argv and argv[0] == "compare":
        print(compare(Path(argv[1])))
        return
    if argv and argv[0] == "summary":
        print(summary())
        return
    ap = argparse.ArgumentParser()
    ap.add_argument("what", help="industryN, a comma list, 'all', or 'report'")
    ap.add_argument("-j", type=int, default=6)
    a = ap.parse_args(argv)
    if a.what == "report":
        parts = all_parts()
    else:
        parts = all_parts() if a.what == "all" else a.what.split(",")
        for p in parts:
            fails = audit_part(p, a.j)
            print(p, "ok" if not fails else f"{len(fails)} failed", flush=True)
            for f in fails:
                print("  ", f)
    text = report(parts if a.what != "report" else all_parts())
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "REPORT.md").write_text(text)
    print(text if len(parts) <= 3 else f"report: {OUT / 'REPORT.md'}")


if __name__ == "__main__":
    main(sys.argv[1:])
