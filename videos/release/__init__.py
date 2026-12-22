"""How the unreleased series are presented on YouTube: one row per film in ``<series>.txt``, and the order they go up in
``PLAN.md``.  ``tools/release_kit.py`` turns a row into a thumbnail and the text to paste.

    number | title | words on the thumbnail | picture

* **title**: the one question or fact the film is about, in a viewer's words, 60 characters at most, because that is
  what a phone shows.  The series and part number are added after it.
* **words**: at most four, not a repeat of the title; ``/`` breaks the line.
* **picture**: a drawing in ``explainer/thumbs.py`` or ``explainer/industry/draw.py``.  No two films of a series share
  both words and picture.

``alternates.txt`` holds other titles and thumbnails for the first films, for YouTube's own A/B test, and ``cuts.txt`` the
short stand-alone cuts (``tools/build.py <film> --cut``).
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


def _table(name: str) -> list[list[str]]:
    lines = (HERE / name).read_text().splitlines()
    return [[x.strip() for x in line.split("|")] for line in lines if line.strip() and not line.startswith("#")]


def alternates(film: str) -> list[Row]:
    """The other titles and thumbnails to test for ``film`` ('econ26'), at most two."""
    n = int(film.lstrip("abcdefghijklmnopqrstuvwxyz"))
    return [Row(n, title, words, picture) for f, title, words, picture in _table("alternates.txt") if f == film]


@dataclass(frozen=True)
class Cut:
    film: str
    title: str
    words: str
    scenes: tuple[str, ...]


def cuts() -> dict[str, Cut]:
    return {f: Cut(f, title, words, tuple(scenes.split())) for f, title, words, scenes in _table("cuts.txt")}
