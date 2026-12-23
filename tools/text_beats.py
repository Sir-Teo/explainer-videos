#!/usr/bin/env python
"""Which beats of a film are only words?  The list of what to redraw, worst first, read from the scene source.

    python tools/text_beats.py economics               # one line per film, films with the most talk over words first
    python tools/text_beats.py econ26                  # one film: its text-only beats, longest first
    python tools/text_beats.py economics --openings    # the films whose very first beat is only words

A beat is a scene's method with narration in it.  It counts as "only words" when nothing it calls can draw anything but
text: labels, their layout and fades, tags, formulas whose rows are words in ``\\text``, and the part's own helpers that only do that.  A call the tool does not know is given the benefit of the doubt, so the
list is a floor.  Chapter cards, titles and beats under eight seconds are left out.  Seconds are words at 150 a minute.
"""

from __future__ import annotations

import argparse
import ast
import importlib
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

WORDS = {"label", "flush", "wrapped_label", "note", "Tex", "MathTex", "Text", "formula", "heading", "tag", "data_tag", "published_tag",
         "island_tag", "agora_tag", "source_tag", "historical_tag", "simulated_tag", "schematic_tag", "bullets"}
LAYOUT = {"VGroup", "Group", "arrange", "to_edge", "to_corner", "next_to", "move_to", "shift", "scale", "align_to", "copy",
          "set_color", "set_opacity", "set_max_width", "scale_to_fit_width", "scale_to_fit_height", "add", "set", "get_center",
          "get_left", "get_right", "get_top", "get_bottom", "arrange_in_grid", "center", "set_z_index", "animate"}
MOVES = {"play", "wait", "wait_until", "voiceover", "clear_scene", "FadeIn", "FadeOut", "Write", "LaggedStart", "LaggedStartMap",
         "AnimationGroup", "Succession", "Indicate", "Circumscribe", "remaining", "wait_for_cue"}
PLAIN = {"zip", "enumerate", "range", "len", "min", "max", "round", "int", "float", "str", "sum", "abs", "sorted", "list", "tuple",
         "dict", "load", "format", "join", "append", "items", "values", "keys", "index", "replace", "commas", "say_num", "say_pct",
         "dollars", "pct", "money_words", "lower", "upper", "strip", "split", "reversed", "next", "iter", "get", "np", "array"}
KNOWN = WORDS | LAYOUT | MOVES | PLAIN
TYPESET = {"cmath", "MathTex", "ladder", "lad_voiceover", "list_voiceover", "why", "fit_rows", "step", "TransformMatchingTex"}
SKIP = {"title", "card", "part", "chapter", "advice"}


def name(call: ast.Call) -> str:
    f = call.func
    return f.attr if isinstance(f, ast.Attribute) else getattr(f, "id", "?")


def in_words(tex: str) -> bool:
    r"""Is a piece of LaTeX words in the clothes of a formula (``\text{pick}``, ``:``), with no symbol in it?"""
    rest = re.sub(r"\\(text\w*|mathrm)\{(?:[^{}]|\{[^{}]*\})*\}", "", tex)
    return not re.sub(r"\\(to|rightarrow|Rightarrow|Leftrightarrow|quad|qquad|approx|neq?|cdots|[ld]ots)\b|\\[ ,;:!]|[\s:;,.?!+=>|/&-]", "", rest)


def formulas(node) -> tuple[int, int]:
    """How many typeset rows of a beat are words, and how many rows there are."""
    rows = []
    for c in ast.walk(node):
        if isinstance(c, ast.Call) and name(c) in ("cmath", "MathTex"):
            rows.append(c.args)
        elif isinstance(c, ast.Call) and name(c) == "lad_voiceover" and len(c.args) > 1:
            rows += [r.elts for r in getattr(c.args[1], "elts", []) if isinstance(r, ast.Tuple)]
    said = [["".join(x.value for x in ast.walk(a) if isinstance(x, ast.Constant) and isinstance(x.value, str)) for a in r
             if not (isinstance(a, ast.Constant) and not isinstance(a.value, str))] for r in rows]
    said = [r for r in said if any(r)]
    return sum(all(in_words(p) for p in r) for r in said), len(said)


def tellers(video_dir: Path) -> set:
    """The helpers of a part's ``common.py`` that do the talking themselves (``rows_section(self, title, items, narration)``)."""
    f = video_dir / "common.py"
    return {"board_section", "lad_voiceover", "list_voiceover"} | ({x.name for x in ast.parse(f.read_text()).body if isinstance(x, ast.FunctionDef)
            and any(isinstance(y, ast.Call) and name(y) == "voiceover" for y in ast.walk(x))} if f.exists() else set())


def spoken(node, tell: set = frozenset()) -> int:
    n = 0
    for c in ast.walk(node):
        if isinstance(c, ast.Call) and name(c) in tell:                 # its narration is the argument that says the most
            texts = ["".join(x.value for x in ast.walk(a) if isinstance(x, ast.Constant) and isinstance(x.value, str))
                     for a in [*c.args, *[k.value for k in c.keywords]] if isinstance(a, (ast.Constant, ast.JoinedStr, ast.BinOp))]
            n += max((len(re.sub(r"<bookmark[^>]*/>", " ", s).split()) for s in texts), default=0)
        if isinstance(c, ast.Call) and name(c) == "voiceover" and c.args:
            s = "".join(x.value for x in ast.walk(c.args[0]) if isinstance(x, ast.Constant) and isinstance(x.value, str))
            n += len(re.sub(r"<bookmark[^>]*/>", " ", s).split())
    return n


def worded(video_dir: Path) -> tuple[set, set]:
    """The helpers of a part's ``common.py`` that can draw nothing but text, and those of them that do set text."""
    f = video_dir / "common.py"
    if not f.exists():
        return set(), set()
    defs = {x.name: {name(y) for y in ast.walk(x) if isinstance(y, ast.Call)} for x in ast.parse(f.read_text()).body
            if isinstance(x, ast.FunctionDef)}
    plain, says = set(), set()
    while True:
        more = {k for k, calls in defs.items() if k not in plain and calls <= KNOWN | plain}
        if not more:
            return plain, says
        plain |= more
        for _ in defs:
            says |= {k for k in plain if defs[k] & (WORDS | says)}


def beats(video_dir: Path):
    """``(file, class, method, line, seconds, only words)`` of every narrated beat, in the film's order."""
    plain, says = worded(video_dir)
    tell = tellers(video_dir)
    mod = ".".join(video_dir.relative_to(ROOT).parts)
    for m, cls, *_ in importlib.import_module(f"{mod}.manifest").SCENES:
        f = video_dir / f"{m}.py"
        for c in ast.parse(f.read_text()).body:
            if not (isinstance(c, ast.ClassDef) and c.name == cls):
                continue
            methods = {x.name: x for x in c.body if isinstance(x, ast.FunctionDef)}
            order = [name(x) for x in ast.walk(methods["construct"]) if isinstance(x, ast.Call)] if "construct" in methods else []
            for k in ["construct", *[o for o in order if o in methods]]:
                x = methods.get(k)
                n = spoken(x, tell) if x is not None else 0
                if not n:
                    continue
                calls = {name(y) for y in ast.walk(x) if isinstance(y, ast.Call)}
                own = {y.name for y in ast.walk(x) if isinstance(y, ast.FunctionDef)}
                wordy, rows = formulas(x)
                known = KNOWN | own | plain | (TYPESET if rows and wordy >= max(2, rows - 1) else set())
                yield f, cls, k, x.lineno, 60 * n / 150, calls <= known and bool(calls & (WORDS | TYPESET | says))


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("what", help="a series (economics) or a film (econ26)")
    ap.add_argument("--openings", action="store_true")
    ap.add_argument("-n", type=int, default=0, help="only the first N lines")
    a = ap.parse_args()
    series = ROOT / "videos" / a.what
    if series.is_dir():
        rows = []
        for m in series.glob("*/manifest.py"):
            bs = [b for b in beats(m.parent) if b[2] not in SKIP]
            if bs:
                w = [b for b in bs if b[5] and b[4] >= 8]
                rows.append((m.parent.name, sum(b[4] for b in w), sum(b[4] for b in bs), len(w), len(bs), bs[0]))
        first = [r for r in rows if r[5][5]]
        total, all_ = sum(r[1] for r in rows), sum(r[2] for r in rows)
        print(f"{a.what}: {len(rows)} films; {sum(r[3] for r in rows)} of {sum(r[4] for r in rows)} beats are only words, "
              f"{100 * total / all_:.0f}% of the talking; {len(first)} films open on words alone")
        if a.openings:
            for r in sorted(first, key=lambda r: -r[5][4]):
                print(f"  {r[5][0].relative_to(ROOT)}:{r[5][3]}  {r[5][2]}, {r[5][4]:.0f}s")
        else:
            for r in sorted(rows, key=lambda r: -r[1])[:a.n or None]:
                print(f"  {r[0]:10} {r[1] / 60:5.1f} min over words alone, of {r[2] / 60:5.1f}   ({r[3]} of {r[4]} beats)")
        return 0
    from explainer.paths import video_dir

    w = [b for b in beats(video_dir(a.what)) if b[5] and b[4] >= 8 and b[2] not in SKIP]
    for b in sorted(w, key=lambda b: -b[4])[:a.n or None]:
        print(f"{Path(b[0]).relative_to(ROOT)}:{b[3]}  {b[1]}.{b[2]}, {b[4]:.0f}s")
    print(f"{len(w)} beats, {sum(b[4] for b in w) / 60:.1f} minutes")
    return 0


if __name__ == "__main__":
    sys.exit(main())
