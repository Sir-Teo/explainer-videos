#!/usr/bin/env python
"""What a viewer sees, second by second, without rendering: is the text legible, does the picture move, is there one?

    python tools/watch_audit.py econ26                     # one film: a line per chapter
    python tools/watch_audit.py econ26 psych39 cs1 -j 4    # several
    python tools/watch_audit.py econ26 --scenes Hook Run   # some chapters
    python tools/watch_audit.py econ26 --compare           # the same film with the camera director off, then on

Each scene is run in manim's dry run with silent narration (its ``compute`` must have been run), and after every
animation the frame *as filmed* is measured, camera zoom included:

* ``legible``: share of narrated time in which the words last revealed are at least 28 on manim's font scale once the
  camera's zoom is counted.  On a phone held sideways 28 is a capital 1.6 mm tall, about 16 minutes of arc at 35 cm,
  the usual floor for comfortable reading; 20 is 1.15 mm;
* ``size``: the median of that size over the film;
* ``moving``: share of the time in which something on screen, or the camera, moves;  ``freeze``: the longest single
  stretch in which nothing does, in seconds;
* ``words only``: share of the time in which the frame holds text and nothing else;
* ``late``: pictures that come up more than 0.4 s after the word they belong to, because the animations before them ran
  over (the worst are listed under the scene; shorten a ``run_time`` or move the bookmark);
* ``to ch. 1``: seconds before the second scene of the film starts (the cold open and whatever follows it).

The numbers compare films and versions; they do not say that a film is good.  Watch it.
"""

from __future__ import annotations

import argparse
import concurrent.futures as cf
import importlib
import json
import os
import re
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FLOOR = 28.0
FRAME_W = 128 / 9


def run_scene(module: str, cls: str, out: str) -> None:
    sys.path.insert(0, str(ROOT))
    from manim import config

    config.quality = "low_quality"
    config.dry_run = True
    config.disable_caching = True
    config.frame_rate = 5       # nothing is drawn: enough steps to keep the timing
    config.media_dir = str(Path(out).with_suffix(""))
    sys.path.insert(0, str(ROOT / "tools"))
    from shared_tex import share

    share()         # typeset each line once, not once per audit
    from explainer.director import box, is_tag, is_text

    Scene = getattr(importlib.import_module(module), cls)
    rows: list[list] = []       # [seconds, moving, size of the words last revealed, words only]
    last = {"size": None}

    def sizes(m):
        """Font sizes of the lines of text in ``m`` as they stand (scaled text counts at its scaled size)."""
        if is_text(m):
            fs = getattr(m, "font_size", None)
            b = box(m)
            if fs and b and not is_tag(b):
                yield float(fs), (b[1] - b[0]), str(getattr(m, "tex_string", ""))[:60]
            return
        for s in m.submobjects:
            yield from sizes(s)

    def picture(m):
        if is_text(m):
            return False
        if len(getattr(m, "points", ())) and m.width * m.height > 0.02:
            return True
        return any(picture(s) for s in m.submobjects)

    class Audit(Scene):
        def play(self, *anims, **kw):
            t0 = self.renderer.time
            r = super().play(*anims, **kw)
            dt = self.renderer.time - t0
            if dt <= 0 or getattr(self, "_nested", False):
                return r
            still = all(type(a).__name__ == "Wait" for a in anims)
            new = []
            for a in anims:
                m = getattr(a, "mobject", None)
                if getattr(m, "parked", None):      # a question already read, put away in a corner
                    last["size"] = None
                elif m is not None and "FadeOut" not in type(a).__name__:
                    try:
                        new += list(sizes(m))
                    except Exception:
                        pass
            if new:     # the widest line revealed: a sentence, not its tick marks
                last["size"], _, last["text"] = max(new, key=lambda s: s[1])
            frame = getattr(self.camera, "frame", None)
            zoom = FRAME_W / frame.width if frame is not None else 1.0
            on = [m for m in self.mobjects if m is not frame]
            over = [m for m in on if hasattr(m, "veil")]
            on = over or on         # a picture dimmed under a sentence is not on show
            f = sys._getframe(1)        # the scene's own method (a beat), for --small
            while f and not (f.f_code.co_filename.replace("\\", "/").rsplit("/", 1)[-1].startswith("s")
                             and "/videos/" in f.f_code.co_filename.replace("\\", "/")):
                f = f.f_back
            big = getattr(self, "_big", None)       # said large by the director: that is what is read, until it is filed
            size = min(w.font_size for w in big[0].words) if big and big[0] in self.mobjects else last["size"]
            rows.append([dt, not still, size * zoom if size else None,
                         bool(on) and not any(picture(m) for m in on),
                         f.f_code.co_name if f else "", last["size"], last.get("text", "")])
            return r

        def clear_scene(self, *a, **k):
            r = super().clear_scene(*a, **k)
            last["size"] = None
            return r

    s = Audit()
    s.render()
    Path(out).write_text(json.dumps({"scene": cls, "seconds": s.renderer.time, "rows": rows,
                                     "shots": len(getattr(s, "shots", [])), "late": getattr(s, "_late", [])}))


def summary(scenes: list[dict]) -> dict:
    rows = [r for s in scenes for r in s["rows"]]
    total = sum(r[0] for r in rows) or 1.0
    sized = sorted((r[2], r[0]) for r in rows if r[2])
    st = sum(t for _, t in sized) or 1.0
    run, median = 0.0, 0.0
    for z, t in sized:
        run += t
        if run >= st / 2:
            median = z
            break
    freeze = 0.0
    for s in scenes:
        run = 0.0
        for dt, moving, *_ in s["rows"]:
            run = 0.0 if moving else run + dt
            freeze = max(freeze, run)
    return {"seconds": sum(s["seconds"] for s in scenes), "legible": sum(t for z, t in sized if z >= FLOOR - 0.05) / st,
            "size": median, "moving": sum(r[0] for r in rows if r[1]) / total, "freeze": freeze,
            "words": sum(r[0] for r in rows if r[3]) / total, "late": sum(len(s.get("late", ())) for s in scenes)}


def audit(video: str, jobs: int, only=None, director: bool = True) -> tuple[list[dict], list[str]]:
    sys.path.insert(0, str(ROOT))
    from explainer.paths import video_package

    pkg = video_package(video)
    todo = [(f"{pkg}.{m}", c) for m, c, *_ in importlib.import_module(f"{pkg}.manifest").SCENES
            if not only or c in only]
    env = {**os.environ, "EXPLAINER_TTS": "silent", "PYTHONWARNINGS": "ignore",
           "EXPLAINER_DIRECTOR": "1" if director else "0"}
    with tempfile.TemporaryDirectory() as tmp:
        def one(k):
            m, c = todo[k]
            out = Path(tmp) / f"{k}.json"
            p = subprocess.run([sys.executable, __file__, "_scene", m, c, str(out)], cwd=ROOT, env=env,
                               capture_output=True, text=True)
            if p.returncode or not out.exists():
                said = [x.strip(" │") for x in (p.stderr + p.stdout).splitlines() if x.strip()]
                why = [x for x in said if re.match(r"(\w+\.)*\w*(Error|Exception|Interrupt)\b", x)] or said
                return None, f"{video}.{c} (exit {p.returncode}): {why[-1] if why else ''}"
            return json.loads(out.read_text()), None

        with cf.ThreadPoolExecutor(jobs) as ex:
            got = list(ex.map(one, range(len(todo))))
    return [g for g, _ in got if g], [e for _, e in got if e]


HEAD = f"{'':28}{'min':>6}{'legible':>9}{'size':>6}{'moving':>8}{'freeze':>8}{'words only':>12}{'late':>6}"


def line(name: str, s: dict) -> str:
    return (f"{name:28}{s['seconds'] / 60:6.1f}{100 * s['legible']:8.0f}%{s['size']:6.0f}{100 * s['moving']:7.0f}%"
            f"{s['freeze']:7.0f}s{100 * s['words']:11.0f}%{s['late']:6}")


def main() -> int:
    if sys.argv[1:2] == ["_scene"]:
        run_scene(*sys.argv[2:5])
        return 0
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("videos", nargs="+")
    ap.add_argument("--scenes", nargs="*")
    ap.add_argument("--compare", action="store_true", help="the director off, then on")
    ap.add_argument("--small", type=int, default=0, metavar="N",
                    help="also list the N beats that hold too-small words longest: seconds, size as filmed, the words")
    ap.add_argument("-j", type=int, default=4)
    a = ap.parse_args()
    failed = []
    print(HEAD)
    for v in a.videos:
        for on in ((False, True) if a.compare else (True,)):
            scenes, errs = audit(v, a.j, a.scenes, on)
            failed += errs
            if not scenes:
                continue
            if not a.compare:
                for s in scenes:
                    print(line("  " + s["scene"], summary([s])))
                    for x in sorted(s.get("late", ()), key=lambda x: -x["late"])[:3]:
                        print(f"      {x['late']:.1f}s late at '{x['mark']}': {x['line']} ...")
            if a.small and on:
                held: dict = {}
                for sc in scenes:
                    for r in sc["rows"]:
                        if r[2] and r[2] < FLOOR - 0.05:
                            h = held.setdefault((sc["scene"], r[4]), [0.0, r[2], r[5], r[6]])
                            h[0] += r[0]
                for (sc, beat), (sec, z, fs, words) in sorted(held.items(), key=lambda kv: -kv[1][0])[:a.small]:
                    print(f"    {sec:5.0f}s  {z:4.0f} filmed ({fs:.0f} set)  {sc}.{beat}: {words}")
            tag = v + (" (director)" if on else " (wide)") if a.compare else v
            print(line(tag, summary(scenes)) + ("" if a.scenes else f"   to ch. 1: {scenes[0]['seconds']:.0f}s"))
    for e in failed:
        print("failed:", e)
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
