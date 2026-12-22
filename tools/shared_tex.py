"""One LaTeX cache for tools that run several scenes side by side.

manim typesets a line into ``<media>/Tex/<hash>.svg`` and then sweeps away every other file there.  Two processes doing
that at once delete each other's files, or read an SVG that is half written.  :func:`share` points this process at
``media/TexShared``, leaves other files alone, and lets one process at a time typeset a given line.
"""

from __future__ import annotations

import atexit
import fcntl
import hashlib
import shutil
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def share() -> None:
    from manim import config
    from manim.mobject.text import tex_mobject
    from manim.utils import tex_file_writing

    where = ROOT / "media" / "TexShared"     # not media/Tex: an ordinary manim run sweeps that
    where.mkdir(parents=True, exist_ok=True)
    config.tex_dir = str(where)
    tex_file_writing.delete_nonsvg_files = lambda *a, **k: None
    typeset = tex_file_writing.tex_to_svg_file
    mine = Path(tempfile.mkdtemp(prefix="tex_"))
    atexit.register(shutil.rmtree, mine, ignore_errors=True)

    def locked(expression, environment=None, tex_template=None):
        key = hashlib.sha256(f"{expression}|{environment}".encode()).hexdigest()[:2]
        with open(where / f".lock_{key}", "w") as f:
            fcntl.flock(f, fcntl.LOCK_EX)
            svg = typeset(expression, environment=environment, tex_template=tex_template)
        for ext in (".tex", ".aux", ".log", ".dvi", ".xdv", ".pdf"):
            svg.with_suffix(ext).unlink(missing_ok=True)
        own = mine / svg.name       # manim reads a file through a scratch copy beside it, which must not be shared
        if not own.exists():
            shutil.copyfile(svg, own)
        return own

    tex_mobject.tex_to_svg_file = locked

    # every glyph keeps the SVG path it was drawn from, which nothing reads again; copying it is most of the time a
    # scene of text takes to run
    import svgelements

    svgelements.Path.__deepcopy__ = lambda self, memo: self
