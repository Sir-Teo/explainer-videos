"""How the unreleased series are presented on YouTube: one row per film in ``<series>.txt``, and the order they go up in
``PLAN.md``.  ``tools/release_kit.py`` turns a row into a thumbnail and the text to paste.

    number | title | words on the thumbnail | picture

* **title**: the one question or fact the film is about, in a viewer's words, 60 characters at most, because that is
  what a phone shows.  The series and part number are added after it.
* **words**: at most four, not a repeat of the title; ``/`` breaks the line.
* **picture**: a drawing in ``explainer/thumbs.py`` or ``explainer/industry/draw.py``.  No two films of a series share
  both words and picture.
"""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

HERE = Path(__file__).resolve().parent
SERIES = ("economics", "psychology", "stats", "cs")


@dataclass(frozen=True)
class Row:
    n: int
    title: str
    words: str
    picture: str


def rows(series: str) -> dict[int, Row]:
    out = {}
    for line in (HERE / f"{series}.txt").read_text().splitlines():
        if line.strip() and not line.startswith("#"):
            n, title, words, picture = (x.strip() for x in line.split("|"))
            out[int(n)] = Row(int(n), title, words, picture)
    return out
