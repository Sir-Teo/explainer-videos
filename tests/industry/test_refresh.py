"""Every part marks its dated chapters (SYLLABUS §1.3), so a yearly refresh knows what to re-render."""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools"))

import industry_refresh as ir  # noqa: E402


def test_every_part_marks_its_dated_chapters():
    bad = [p for n in ir.parts() for p in ir.problems(n)]
    assert not bad, "\n".join(bad)


def test_every_landscape_and_called_it_is_dated():
    """The landscape and Called it? rest on the last two years' figures in every part that has them."""
    for n in ir.parts():
        scenes, d = ir.dated(n)
        for mod, *_ in scenes if d is not None else ():
            if mod.endswith(("_landscape", "_called")):
                assert mod in d, f"industry{n}: {mod} is not in DATED"
