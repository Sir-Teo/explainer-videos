"""Every chapter of Computer Science, Built opens on a story told in pictures: a ``way_in`` played right after its card."""
import ast
import re
from pathlib import Path

import pytest

CS = Path(__file__).resolve().parents[1] / "videos" / "cs"
# Chapters that already open on a true story of their own, told in pictures.
# chapters whose first beat already is a true story in pictures
OWN_STORY: set[str] = {
    "cs2.Graphs", "cs3.History", "cs3.Transistors", "cs6.History", "cs13.History", "cs33.Wild", "cs42.History", "cs61.Pebble",
}


def chapters():
    for f in sorted(CS.glob("cs*/s*.py")):
        src = f.read_text()
        for c in ast.parse(src).body:
            if isinstance(c, ast.ClassDef) and "self.chapter(" in (ast.get_source_segment(src, c) or ""):
                yield pytest.param(f"{f.parent.name}.{c.name}", c, src, id=f"{f.parent.name}.{c.name}")


@pytest.mark.parametrize("name, node, src", chapters())
def test_a_chapter_opens_on_a_story(name, node, src):
    if name in OWN_STORY:
        return
    way = [m for m in node.body if isinstance(m, ast.FunctionDef) and m.name == "way_in"]
    assert way, f"{name} goes from its card straight into the lesson"
    text = " ".join(x.value for x in ast.walk(way[0]) if isinstance(x, ast.Constant) and isinstance(x.value, str))
    assert not re.search(r"\b(Part|Chapter) \d+|in this (chapter|part)", text), f"{name}: a way in is a story, not a list"
    assert "self.way_in()" in src
