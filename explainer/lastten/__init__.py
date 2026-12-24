"""*The Last Ten Minutes*: true stories of a disaster or a near miss, rebuilt from the record.  The plan is
``videos/lastten/README.md``.  ``render3d`` draws the moving pictures, ``airliner`` a 767, ``kit`` is what every scene starts
from, ``draw`` the hand-drawn pictures and ``score`` the sound."""


def _compiled_apart() -> None:
    """Keep what numba compiles in a folder named after the sources of the pictures.

    Numba looks only at the file a function stands in to see whether its compiled copy is old.  The rasteriser in ``render3d`` has the paints of
    ``brush``, ``paint_ship`` and ``paint_town`` built into it, tables and all: after an edit to one of those the old copy went on being used, and
    drew grass in the wrong colours or read past the end of a table.  (``NUMBA_CACHE_DIR`` still says where the folders are.)"""
    import hashlib
    import os
    from pathlib import Path

    from numba.core import config
    here = Path(__file__).parent
    of = hashlib.sha1(b"".join((here / f"{m}.py").read_bytes() for m in ("brush", "paint_ship", "paint_town", "render3d", "sea"))).hexdigest()[:12]
    root = Path(os.environ.get("NUMBA_CACHE_DIR") or here.parents[1] / ".cache" / "numba")
    if root.name != of:
        os.environ["NUMBA_CACHE_DIR"] = config.CACHE_DIR = str(root / of)


_compiled_apart()
