"""The strip of dates on a chapter card lights years, never the name of something else (a scene would not render)."""

from __future__ import annotations

import ast
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2] / "videos" / "economics"


def test_lit_is_years():
    wrong = []
    for path in sorted(ROOT.glob("econ*/s*.py")):
        for call in ast.walk(ast.parse(path.read_text())):
            if not (isinstance(call, ast.Call) and getattr(call.func, "id", "") in ("card", "chapter")):
                continue
            for k in call.keywords:
                if k.arg == "lit":
                    v = k.value
                    years = v.keys if isinstance(v, ast.Dict) else getattr(v, "elts", [])
                    wrong += [f"{path.parent.name}/{path.name}:{call.lineno}" for y in years
                              if not (isinstance(y, ast.Constant) and isinstance(y.value, int))]
    assert not wrong, wrong
