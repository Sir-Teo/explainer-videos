#!/usr/bin/env python
"""How long a video runs: estimated from its narration before rendering, measured after.

    python tools/lecture_length.py ai26                 # per chapter and total; exit 1 if under the floor
    python tools/lecture_length.py ai26 --floor 30      # the floor in minutes (default 30)
    python tools/lecture_length.py music1               # Music, Built: listening counted, and a ceiling of 60
    python tools/lecture_length.py --series ai          # every part of a series, one line each

The estimate counts the words of every ``self.voiceover(...)`` line in the scene source at the series' pace (140
words a minute for the AI series, measured on Part 1; 168 for *Quant, Built*, measured on its rendered Parts 1 and
10, whose CPU voice is faster; 172 for *Music, Built*, measured on its narrated Part 1) and adds the time animations run outside narration (``self.wait`` and the
default 1 s per ``self.play`` outside a voiceover block are ignored: they are small).  Lines built from data
(f-strings) count their literal words plus three per placeholder.  When a render exists, each scene's measured
duration (from its ``.narration.json``) replaces the estimate, unless the scene's source is newer than that render
(a rewritten chapter is estimated again until it is re-rendered).

*Music, Built* has stretches with no narration at all: the listening windows.  A rendered chapter's duration includes
them.  An estimated chapter adds the windows of its last cue sheet (``<Scene>.cues.json``, written by any render, even
a stale one), and a chapter never rendered adds the clips its source names, from the part's clip store.  The series
also has a ceiling (60 minutes): exit 1 above it as well as below the floor.
"""

from __future__ import annotations

import ast
import importlib
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from explainer.paths import VIDEOS, video_dir, video_package  # noqa: E402

WPM = 140
SERIES_WPM = {"quant": 168, "music": 172}  # music: measured on Part 1's narrated build (listening counted apart)
FLOORS = {"cs": 30.0}  # minutes; other series: 30 (Computer Science, Built's watch standard, SYLLABUS 1.2)
CEILINGS = {"music": 60.0, "cs": 60.0}  # minutes; other series: none
CLIP_NAME = re.compile(r'clip\(f?"([a-z_0-9]+\.[a-z_0-9]+)"\)')


def wpm(video: str) -> float:
    return SERIES_WPM.get(video_dir(video).parent.name, WPM)

BOOKMARK = re.compile(r"<bookmark[^>]*/>")
# the watch kit's calls that speak (their keywords) and the silent seconds each adds, as words at 140 a minute
KIT_SPEECH = {"ask": ("say", "reveal"), "predict": ("narration",), "reveal": ("narration",),
              "checkpoint": ("narration", "answers_narration"), "wrong_idea": ("narration", "right_narration"),
              "chapter": ("said",)}
KIT_PAUSE = {"ask": 12, "predict": 10, "checkpoint": 16, "wrong_idea": 5, "chapter": 6, "title": 16}
NARRATING = {"rows_scene": 3, "beat": 1, "lines_beat": 1, "lesson": 3}  # scene helpers that speak a script passed as this positional argument
COMPUTED_SCRIPTS = ("board_beat", "across_beat")  # Industry, Built: beats whose narration is written from the Board


def computed_script(name: str, path: Path, call: ast.Call | None = None, keys=("intro", "close")) -> str:
    """The narration of a beat that writes its own script (``board_beat(self, PART)``, ``across_beat(self)``), with
    the call's plain-string ``keys`` arguments passed through."""
    from explainer.industry import board_scene
    kw = {k.arg: k.value.value for k in (call.keywords if call is not None else ())
          if k.arg in keys and isinstance(k.value, ast.Constant) and isinstance(k.value.value, str)}
    if name == "board_beat":
        return board_scene.board_say(int(re.search(r"industry(\d+)", str(path)).group(1)), **kw)
    return board_scene.across_say(**{k: v for k, v in kw.items() if k == "close"})


def narration_words(path: Path, cls: str) -> int:
    words = 0
    for node in ast.walk(ast.parse(path.read_text())):
        if not (isinstance(node, ast.ClassDef) and node.name == cls):
            continue
        held = {}                                   # scripts kept in a local variable, then spoken by name
        for fn in ast.walk(node):
            if isinstance(fn, ast.FunctionDef):
                for a in ast.walk(fn):
                    if (isinstance(a, ast.Assign) and len(a.targets) == 1 and isinstance(a.targets[0], ast.Name)
                            and isinstance(a.value, (ast.Constant, ast.JoinedStr, ast.BinOp))):
                        held.setdefault((fn.name, a.targets[0].id), []).append(a.value)
        counted = set()
        for fn in [n for n in ast.walk(node) if isinstance(n, ast.FunctionDef)]:
            for call in ast.walk(fn):
                if not isinstance(call, ast.Call):
                    continue
                arg = (call.args[0] if isinstance(call.func, ast.Attribute) and call.func.attr.endswith("voiceover") and call.args
                       else call.args[NARRATING[call.func.id]] if isinstance(call.func, ast.Name) and call.func.id in NARRATING
                       and len(call.args) > NARRATING[call.func.id] else None)
                key = (fn.name, getattr(arg, "id", None))
                if isinstance(arg, ast.Name) and key in held and key not in counted:
                    counted.add(key)
                    for v in held[key]:
                        for sub in ast.walk(v):
                            if isinstance(sub, ast.Constant) and isinstance(sub.value, str):
                                words += len(BOOKMARK.sub(" ", sub.value).split())
                            elif isinstance(sub, ast.FormattedValue):
                                words += 3
        for call in ast.walk(node):
            if not isinstance(call, ast.Call):
                continue
            if isinstance(call.func, ast.Attribute) and call.func.attr in KIT_SPEECH:
                # the watch kit (explainer/cs/watch.py): its narration is in keywords, and countdowns are silent time
                for k in call.keywords:
                    if k.arg in KIT_SPEECH[call.func.attr]:
                        for sub in ast.walk(k.value):
                            if isinstance(sub, ast.Constant) and isinstance(sub.value, str):
                                words += len(BOOKMARK.sub(" ", sub.value).split())
                            elif isinstance(sub, ast.FormattedValue):
                                words += 3
                words += KIT_PAUSE.get(call.func.attr, 0)
                continue
            if isinstance(call.func, ast.Name) and call.func.id in COMPUTED_SCRIPTS:
                words += len(BOOKMARK.sub(" ", computed_script(call.func.id, path, call)).split())
                continue
            if isinstance(call.func, ast.Attribute) and (call.func.attr == "voiceover" or call.func.attr.endswith("_voiceover")) and call.args:
                arg = call.args[0]
            elif isinstance(call.func, ast.Name) and call.func.id in NARRATING and len(call.args) > NARRATING[call.func.id]:
                arg = call.args[NARRATING[call.func.id]]       # a part's helper that narrates a script it is given
            else:
                continue
            for sub in ast.walk(arg):
                if isinstance(sub, ast.Constant) and isinstance(sub.value, str):
                    words += len(BOOKMARK.sub(" ", sub.value).split())
                elif isinstance(sub, ast.FormattedValue):
                    words += 3
        words += section_words(node)
    return words


def section_words(node) -> int:
    """Narration a scene passes through its part's section helpers (Psychology, Built): ``rows_section`` and
    ``chips_section`` take it as their ``narration`` argument, and ``card_section(self, n, title, ...)`` speaks
    "Chapter n. Title"."""
    words = 0
    for call in ast.walk(node):
        if not isinstance(call, ast.Call):
            continue
        name = call.func.attr if isinstance(call.func, ast.Attribute) else getattr(call.func, "id", "")
        if not name.endswith("_section"):
            continue
        if name == "card_section":
            title = call.args[2] if len(call.args) > 2 else None
            words += 2 + (len(title.value.split()) if isinstance(title, ast.Constant) and isinstance(title.value, str)
                          else 3)
            continue
        arg = next((k.value for k in call.keywords if k.arg == "narration"), call.args[3] if len(call.args) > 3 else None)
        for sub in ast.walk(arg) if arg is not None else ():
            if isinstance(sub, ast.Constant) and isinstance(sub.value, str):
                words += len(BOOKMARK.sub(" ", sub.value).split())
            elif isinstance(sub, ast.FormattedValue):
                words += 3
    return words


def measured(video: str, module: str, cls: str) -> float | None:
    metas = sorted((ROOT / "media" / video / "videos" / module).glob(f"*/{cls}.narration.json"),
                   key=lambda p: p.stat().st_mtime)
    if not metas:
        return None
    src = video_dir(video) / f"{module}.py"
    if src.exists() and src.stat().st_mtime > metas[-1].stat().st_mtime:
        return None  # the chapter changed since it was rendered
    try:
        return float(json.loads(metas[-1].read_text())["duration"])
    except (KeyError, ValueError):
        return None


def listening(video: str, module: str, cls: str) -> tuple[float, bool]:
    """Seconds of listening windows in a scene, and whether a cue sheet said so (otherwise the clip store did)."""
    sheets = sorted((ROOT / "media" / video / "videos" / module).glob(f"*/{cls}.cues.json"),
                    key=lambda p: p.stat().st_mtime)
    if sheets:
        cues = json.loads(sheets[-1].read_text())["cues"]
        return sum(c["duration"] for c in cues if c.get("window") and not c.get("underscore")), True
    store = ROOT / ".cache" / video / "audio"
    total = 0.0
    for name in set(CLIP_NAME.findall((video_dir(video) / f"{module}.py").read_text())):
        meta = store / f"{name}.json"
        if meta.exists():
            total += float(json.loads(meta.read_text()).get("duration", 0.0))
    return total, False


def report(video: str, verbose=True) -> float:
    manifest = importlib.import_module(f"{video_package(video)}.manifest")
    total = heard_all = 0.0
    rows = []
    for module, cls, chapter in manifest.SCENES:
        src = video_dir(video) / f"{module}.py"
        if not src.exists():  # a chapter still to be written
            rows.append((chapter + "  (not written yet)", 0, 0.0, False))
            continue
        w = narration_words(src, cls)
        m = measured(video, module, cls)
        heard, _ = listening(video, module, cls)
        secs = m if m is not None else 60 * w / wpm(video) + heard
        total += secs
        heard_all += heard
        rows.append((chapter, w, secs, m is not None, heard))
    if verbose:
        for chapter, w, secs, real, heard in rows:
            ear = f"  {heard:4.0f} s listening" if heard_all else ""
            print(f"  {secs / 60:5.1f} min {'(rendered)' if real else '(estimate)':11s} {w:5d} words{ear}  {chapter}")
        ear = f"  ({heard_all / 60:.1f} min of it listening)" if heard_all else ""
        print(f"  {total / 60:5.1f} min total  {video}{ear}")
    return total / 60


def main():
    args = sys.argv[1:]
    floor = None  # per series: the AI series' minimum is 30 minutes, this series' 50
    if "--floor" in args:
        i = args.index("--floor")
        floor = float(args[i + 1])
        del args[i:i + 2]
    if "--series" in args:
        series = args[args.index("--series") + 1]
        videos = sorted((p.parent.name for p in (VIDEOS / series).glob("*/manifest.py")),
                        key=lambda n: int(re.sub(r"\D", "", n) or 0))
        short = 0
        for v in videos:
            mins = report(v, verbose=False)
            f = floor if floor is not None else FLOORS.get(series, 30.0)
            top = CEILINGS.get(series, float("inf"))
            flag = "  < floor" if mins < f else "  > ceiling" if mins > top else ""
            short += not f <= mins <= top
            print(f"{v:10s} {mins:5.1f} min{flag}")
        sys.exit(1 if short else 0)
    mins = report(args[0])
    series = video_dir(args[0]).parent.name
    f = floor if floor is not None else FLOORS.get(series, 30.0)
    top = CEILINGS.get(series, float("inf"))
    if mins > top:
        print(f"  over the series' ceiling of {top:.0f} minutes")
    sys.exit(0 if f <= mins <= top else 1)


if __name__ == "__main__":
    main()
