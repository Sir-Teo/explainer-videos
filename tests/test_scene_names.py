"""A scene's own methods and attributes must not take a name the camera director uses (one hides the other)."""

from __future__ import annotations

import ast
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SHARED = {"_entrance", "construct", "setup", "play", "wait", "voiceover", "POINT", "DIRECT", "SPOTLIGHT"}


def names(cls: ast.ClassDef) -> set[str]:
    out = {f.name for f in cls.body if isinstance(f, ast.FunctionDef)}
    for x in ast.walk(cls):
        if isinstance(x, ast.Attribute) and isinstance(x.ctx, ast.Store) and getattr(x.value, "id", "") == "self":
            out.add(x.attr)
    return out


def test_no_scene_hides_the_director():
    tree = ast.parse((ROOT / "explainer/director.py").read_text())
    ours = names(next(c for c in tree.body if isinstance(c, ast.ClassDef) and c.name == "Directed"))
    ours = {n for n in ours if n.startswith("_") and not n.startswith("__")}
    clash = []
    for series in ("cs", "stats", "economics", "psychology"):
        files = [*(ROOT / "videos" / series).glob("*/*.py"), *(ROOT / "explainer" / series).glob("*.py")]
        for path in files:
            for cls in ast.walk(ast.parse(path.read_text())):
                if isinstance(cls, ast.ClassDef) and any("Scene" in ast.unparse(b) for b in cls.bases):
                    clash += [f"{path.relative_to(ROOT)}: {cls.name}.{n}" for n in sorted(names(cls) & ours - SHARED)]
    assert not clash, "\n".join(clash)
