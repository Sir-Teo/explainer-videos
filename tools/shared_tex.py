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
    _quick_copies()
    _keep_parsed(where, mine)
    config.text_dir = str(mine / "text")       # ``Text`` has the same scratch copy, and Pango draws it again in no time


def _quick_copies() -> None:
    """Copy a mobject without asking ``deepcopy`` about each number and flag it carries (every animation copies)."""
    import copy
    from enum import Enum

    import numpy as np
    from manim import ManimColor, Mobject

    plain = {int, float, bool, str, type(None), ManimColor}

    def quick(self, memo):
        new = object.__new__(type(self))
        memo[id(self)] = new
        for k, v in self.__dict__.items():
            t = type(v)
            if t in plain or isinstance(v, Enum):
                pass
            elif t is np.ndarray and v.dtype != object:
                v = memo.setdefault(id(v), v.copy())
            elif t is list and not v:
                v = []
            else:
                v = copy.deepcopy(v, memo)
            setattr(new, k, v)
        new.original_id = str(id(self))
        return new

    Mobject.__deepcopy__ = quick


def _keep_parsed(where: Path, mine: Path) -> None:
    """Keep the outlines read from a typeset line beside its SVG: reading them is the other slow step."""
    import os
    import pickle
    import zlib

    from manim.mobject.svg.svg_mobject import SVGMobject

    read = SVGMobject.generate_mobject

    def generate(self):
        name = Path(str(self.file_name))
        if name.parent != mine:
            return read(self)
        style = repr((sorted(self.svg_default.items()), sorted(self.path_string_config.items())))
        kept = where / f"{name.stem}_{hashlib.sha256(style.encode()).hexdigest()[:10]}.pkl"
        try:
            mobs, groups = pickle.loads(zlib.decompress(kept.read_bytes()))
        except (OSError, EOFError, zlib.error, pickle.UnpicklingError):
            read(self)
            mobs, groups = self.submobjects, self.id_to_vgroup_dict
            for m in mobs:
                m.path_obj = None
            tmp = mine / kept.name
            tmp.write_bytes(zlib.compress(pickle.dumps((mobs, groups), protocol=5), 1))
            shutil.copyfile(tmp, f"{kept}.{os.getpid()}")
            os.replace(f"{kept}.{os.getpid()}", kept)
            return self
        self.add(*mobs)
        self.id_to_vgroup_dict = groups
        return self

    SVGMobject.generate_mobject = generate
