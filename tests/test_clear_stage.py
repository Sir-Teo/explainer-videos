"""A storyboard fills the frame, so nothing drawn for the beat before may still be up when it starts.

Read from the source: every scene's ``construct`` is followed through its own methods, and a storyboard, a board or a
recap that starts after a drawing with no ``clear_scene`` between them is a fault.  Headings and source lines may stay."""

from __future__ import annotations

import ast
import re
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
BOARDS = {"storyboard", "mosaic", "board_section", "meanwhile"}
CLEARS = {"clear_scene", "board_section", "lad_voiceover", "ask", "answer", "checkpoint", "wrong_idea", "chapter", "title", "history", "clear",
          "card"}
STAYS = re.compile(r"self\.(play|add)\((FadeIn\((head|heading|tag|title|src|hd|h|note_?|intro)[^()]*\)(, )?)+(run_time=[\d.]+)?\)"
                   r"|self\.add\((\w*tag.*|heading)\)")


def events(fn, methods, depth=0):
    for n in sorted((n for n in ast.walk(fn) if isinstance(n, ast.Call)), key=lambda n: (n.lineno, n.col_offset)):
        name = n.func.attr if isinstance(n.func, ast.Attribute) else getattr(n.func, "id", "")
        own = isinstance(n.func, ast.Attribute) and isinstance(n.func.value, ast.Name) and n.func.value.id == "self"
        if own and name in methods and name not in CLEARS and depth < 4:
            yield from events(methods[name], methods, depth + 1)
        elif name in BOARDS:
            yield "board", n.lineno
        if name in CLEARS:
            yield "clear", n.lineno
        elif own and name in ("play", "add"):
            src = ast.unparse(n)
            if "FadeOut(" in src and "mobjects" in src:
                yield "clear", n.lineno
            elif not STAYS.fullmatch(src) and not ("FadeOut(" in src and not re.search("FadeIn|Create|Write|Grow", src)):
                yield "draw", n.lineno


def stacked(path: Path):
    for c in ast.parse(path.read_text()).body:
        methods = {f.name: f for f in getattr(c, "body", ()) if isinstance(f, ast.FunctionDef)} if isinstance(c, ast.ClassDef) else {}
        up = None
        for kind, line in events(methods["construct"], methods) if "construct" in methods else ():
            up = line if kind == "draw" else None if kind == "clear" else up
            if kind == "board" and up:
                yield f"{path.relative_to(ROOT)}:{line} {c.name}: the drawing of line {up} is still up"


@pytest.mark.parametrize("series", ["cs", "stats", "economics", "psychology"])
def test_a_storyboard_starts_on_an_empty_stage(series):
    assert not [x for p in sorted((ROOT / "videos" / series).glob("*/s[0-9]*.py")) for x in stacked(p)]
