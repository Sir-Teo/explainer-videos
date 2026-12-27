"""The maps the Earth and the Moon are painted with, fetched on first use, checked, and kept (small enough) in ``.cache/lastten/heavens``.

* the Moon's heights: the Lunar Orbiter Laser Altimeter's grids LDEM_16 and a part of LDEM_64 (NASA / MIT, https://imbrium.mit.edu), in half metres;
* the Moon's colours: the Lunar Reconnaissance Orbiter Camera's mosaic as NASA's Scientific Visualization Studio gives it (the CGI Moon Kit);
* the Earth without clouds: NASA's Blue Marble Next Generation, December.

All three are free to use.  The clouds are invented here.  ``python -m explainer.lastten.heavens_data`` fetches everything and says what there is.
"""

from __future__ import annotations

import hashlib
import io
import urllib.request
from functools import lru_cache
from pathlib import Path

import numpy as np

HOME = Path(__file__).resolve().parents[2] / ".cache" / "lastten" / "heavens"
MIT = "https://imbrium.mit.edu/DATA/LOLA_GDR/CYLINDRICAL/IMG/"
HEIGHTS = (MIT + "LDEM_16.IMG", "a511e40d7a3ea3275945b4da2a1df377133264fab0be94b7434b1cf8907254cb")
COLOURS = ("https://svs.gsfc.nasa.gov/vis/a000000/a004700/a004720/lroc_color_16bit_srgb_4k.tif", "9731fa8af425b6c2f88f277ecca82bf8c603f3743894f64ed7b25c5bfefa22ff")
MARBLE = ("https://assets.science.nasa.gov/content/dam/science/esd/eo/images/bmng/bmng-topography-bathymetry/december/world.topo.bathy.200412.3x5400x2700.jpg", "a9f0088972dee0254610af851c4d6838ca3f2cf79176987e0a5713e2c15ec042")
NEAR_SUM = "3a44da89c359fe846dd7144f182741217d9f433065ff57bcb8ea6343aa736e12"
PART = (5.0, -45.0, 105.0, 175.0)            # the part of the far side that is kept four times as fine: north, south, west, east


def _get(url: str, first: int | None = None, last: int | None = None) -> bytes:
    req = urllib.request.Request(url, headers={"Range": f"bytes={first}-{last}"} if first is not None else {})
    with urllib.request.urlopen(req, timeout=300) as r:
        return r.read()


def _checked(raw: bytes, want: str, name: str) -> bytes:
    got = hashlib.sha256(raw).hexdigest()
    if got != want:
        raise ValueError(f"{name}: not the file this was written with (sha256 {got})")
    return raw


def _near() -> np.ndarray:
    n, s, w, e = PART
    a = int((90 - n) * 64)
    b = int((90 - s) * 64)
    rows = [np.frombuffer(_get(MIT + "LDEM_64.IMG", k * 46080, min(b, k + 800) * 46080 - 1), "<i2").reshape(-1, 23040)[:, int(w * 64): int(e * 64)] for k in range(a, b, 800)]
    return np.concatenate(rows).astype(np.int16)


def _slopes(h: np.ndarray, per: int, north: float) -> np.ndarray:
    """How steeply the ground rises to the east and to the north, in thousandths, from heights in half metres on ``per`` points to a degree."""
    h = h.astype(np.float32) * 0.5
    step = 1737400 * np.pi / 180 / per
    lat = np.radians(north - (np.arange(h.shape[0]) + 0.5) / per)
    east = np.empty_like(h)
    whole = h.shape[1] == 360 * per
    if whole:
        east[:] = (np.roll(h, -1, 1) - np.roll(h, 1, 1)) / 2
    else:
        east[:] = np.gradient(h, axis=1)
    east /= (step * np.maximum(np.cos(lat), 0.05))[:, None]
    up = -np.gradient(h, axis=0) / step
    return np.clip(np.stack([east, up], -1) * 1000, -32000, 32000).astype(np.int16)


def _clouds(w: int = 4096, h: int = 2048) -> np.ndarray:
    """Weather for the Earth: bands, fronts and whirls, as thickness 0..255."""
    from explainer.lastten.heavens import weather
    return weather(w, h)


def build() -> Path:
    from PIL import Image
    Image.MAX_IMAGE_PIXELS = None
    HOME.mkdir(parents=True, exist_ok=True)
    out = HOME / "maps.npz"
    h = np.frombuffer(_checked(_get(HEIGHTS[0]), HEIGHTS[1], "LDEM_16"), "<i2").reshape(2880, 5760).astype(np.int16)
    near = _near()
    _checked(near.tobytes(), NEAR_SUM, "LDEM_64 part")
    col = np.asarray(Image.open(io.BytesIO(_checked(_get(COLOURS[0]), COLOURS[1], "the Moon's colours"))).convert("RGB"))
    bm = np.asarray(Image.open(io.BytesIO(_checked(_get(MARBLE[0]), MARBLE[1], "Blue Marble"))).convert("RGB").resize((4096, 2048), Image.LANCZOS))
    np.savez(out, moon_h=h, moon_s=_slopes(h, 16, 90.0), moon_c=col, near_h=near, near_s=_slopes(near, 64, PART[0]), earth=bm, clouds=_clouds())
    return out


@lru_cache(maxsize=1)
def maps() -> dict:
    p = HOME / "maps.npz"
    if not p.exists():
        build()
    with np.load(p) as z:
        return {k: z[k] for k in z.files}


if __name__ == "__main__":
    for k, v in maps().items():
        print(k, v.shape, v.dtype, v.min(), v.max())
