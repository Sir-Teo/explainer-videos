"""What a yearly refresh of *Industry, Built* has to redo (SYLLABUS §1.3).

    python tools/industry_refresh.py                 # every part: its dated chapters and its stale Register rows
    python tools/industry_refresh.py industry28      # one part, with the scene classes to re-render
    python tools/industry_refresh.py --check         # exit 1 if a part has no DATED tuple or names a scene it lacks

Each part's ``manifest.py`` lists, after ``SCENES``, the chapters whose argument rests on the last two years' figures
or events (the landscape, Called it?, a chapter built on a current event) as ``DATED``; the rest are durable.  A
refresh updates the Register rows and the Filing Room extracts, then re-renders the dated scenes only
(``python tools/build.py industryN --only <classes>``, which still stitches the whole film), and re-records the
lecture notes (``python tools/lecture_text.py industryN --record``).  A refresh that changes a durable chapter's
argument is a new edition of the part, and its README says so.
"""

from __future__ import annotations

import argparse
import importlib
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))


def parts() -> list[int]:
    return sorted(int(p.parent.name[len("industry"):])
                  for p in (ROOT / "videos" / "industry").glob("industry[0-9]*/manifest.py"))


def dated(n: int) -> tuple[list, tuple | None]:
    """(the part's scenes, its DATED tuple or None)."""
    m = importlib.import_module(f"videos.industry.industry{n}.manifest")
    return list(m.SCENES), getattr(m, "DATED", None)


def problems(n: int) -> list[str]:
    scenes, d = dated(n)
    if d is None:
        return [f"industry{n}: no DATED tuple in manifest.py"]
    mods = {s[0] for s in scenes}
    return [f"industry{n}: DATED names {x!r}, which is not in SCENES" for x in d if x not in mods]


def stale_rows(n: int) -> list:
    from explainer.industry import register
    return [r for r in register.rows(n) if r.stale()]


def report(n: int, verbose: bool) -> str:
    scenes, d = dated(n)
    d = d or ()
    classes = [s[1] for s in scenes if s[0] in d]
    stale = stale_rows(n)
    line = f"industry{n}: {len(d)} of {len(scenes)} scenes dated ({', '.join(classes) or 'none'}); {len(stale)} stale rows"
    if verbose:
        line += f"\n  python tools/build.py industry{n} --only {' '.join(classes)}"
        for r in stale:
            line += f"\n  stale: {r.key} (checked {r.checked}): {r.source}"
    return line


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("video", nargs="?")
    ap.add_argument("--check", action="store_true")
    a = ap.parse_args()
    todo = parts()
    if a.video:
        if not re.fullmatch(r"industry\d+", a.video):
            ap.error("name a part, e.g. industry28")
        todo = [int(a.video[len("industry"):])]
    if a.check:
        bad = [p for n in todo for p in problems(n)]
        for p in bad:
            print(p)
        print("ALL OK" if not bad else f"{len(bad)} problems")
        return 1 if bad else 0
    for n in todo:
        print(report(n, verbose=bool(a.video)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
