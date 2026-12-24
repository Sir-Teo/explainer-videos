"""Water for the films of *The Last Ten Minutes*: a harbour's surface that mirrors the sky, the shores and the ships on it.

A picture is made in this order::

    sea = Sea(cam, w, h, sky, water)      # the sky, and what flat water would mirror of it
    sea.mirror(mesh, shade)               # each solid thing, far to near: its reflection
    img = sea.surface()                   # the water, whose waves bend what it mirrors
    sea.draw(img, mesh, shade)            # each solid thing again, far to near, down to the water and no lower

or, for all of it at once, ``scene(cam, w, h, sky, water, [(mesh, shade), ...])``.

The reflection is drawn once, small, through a camera held as far under the water as the real one is above it; every pixel of water
then looks its own way into that picture, turned aside by the slope of the wave it lies on.  Waves too fine to see at a
distance are left out and their roughness kept, so the far water is matt and never flickers.  ``Water.gusts`` are patches of wind: the surface
is darker and rougher under them, which is how sailors see a gust before it arrives.  Everything is in metres; the surface is z = 0.
"""

from __future__ import annotations

from dataclasses import dataclass, field

import numpy as np
from numba import njit, prange

from .render3d import Camera, Mesh, Shade, Sky, _high, _sky, draw_mesh, fbm, smooth, value_noise


@dataclass
class Water:
    """``time`` in seconds; ``wind`` towards which the waves run (degrees from +x) and ``rough``, 0 (glass) to 1.5 (a fresh breeze).
    ``deep``: the colour of the water itself.  ``gusts``: (x, y, radius, strength).  ``foam``: (x, y, radius, strength), white water."""
    time: float = 0.0
    wind: float = 40.0
    rough: float = 0.45
    deep: tuple = (0.030, 0.062, 0.060)
    gusts: list = field(default_factory=list)
    foam: list = field(default_factory=list)
    seed: int = 5


class Mirrored:
    """A camera reflected in the surface z = 0: a point stands in its picture where the point's reflection stands in the real one."""

    def __init__(self, cam: Camera):
        self.eye, self.fov, self._b = (cam.eye[0], cam.eye[1], -cam.eye[2]), cam.fov, cam.basis() * np.array([1.0, 1.0, -1.0])

    def basis(self) -> np.ndarray:
        return self._b


@njit(parallel=True, fastmath=True)
def _air(w, h, eye, basis, scale, sun, zen, hor, glow, light, high, high_z, flip):
    """The sky in every direction of the picture; with ``flip``, below the horizon, the sky that level water shows there."""
    img = np.zeros((h, w, 3), dtype=np.float32)
    for j in prange(h):
        sk = np.zeros(3)
        v = (h / 2 - j - 0.5) / scale
        for i in range(w):
            u = (i + 0.5 - w / 2) / scale
            dx = u * basis[0, 0] + v * basis[1, 0] + basis[2, 0]
            dy = u * basis[0, 1] + v * basis[1, 1] + basis[2, 1]
            dz = u * basis[0, 2] + v * basis[1, 2] + basis[2, 2]
            n = 1 / np.sqrt(dx * dx + dy * dy + dz * dz)
            dx, dy, dz = dx * n, dy * n, dz * n
            if flip:
                dz = abs(dz)
            elif dz < -2e-5:                    # water will lie there
                continue
            _sky(dx, dy, dz, sun, zen, hor, glow, sk)
            if high > 0 and dz > 0:
                _high(dx, dy, dz, sun, glow, light, zen, high, high_z, eye[0], eye[1], scale, sk)
            img[j, i, 0], img[j, i, 1], img[j, i, 2] = sk[0], sk[1], sk[2]
    return img


def _waves(wind: float, rough: float, seed: int, n: int = 22) -> np.ndarray:
    """Wave trains around the wind's direction: (kx, ky, frequency, slope, phase, length, and its direction), long to short."""
    rng = np.random.default_rng(seed)
    out = []
    for q in range(n):
        length = 11.0 * (0.30 / 11.0) ** (q / (n - 1)) * rng.uniform(0.85, 1.15)
        spread = 0.40 + 0.55 * q / n
        a = np.radians(wind) + rng.normal(0, spread)
        k = 2 * np.pi / length
        slope = rough * (0.030 + 0.030 * min(1.0, q / 8))
        out.append((k * np.cos(a), k * np.sin(a), np.sqrt(9.81 * k), slope, rng.uniform(0, 2 * np.pi), length, np.cos(a), np.sin(a)))
    return np.array(out)


@njit(cache=True, fastmath=True)
def _patches(x, y, t, list_, seed):
    """How strongly the nearest of some soft, ragged patches covers a point."""
    top = 0.0
    for q in range(list_.shape[0]):
        r = list_[q, 2]
        d = np.sqrt((x - list_[q, 0]) ** 2 + (y - list_[q, 1]) ** 2) / max(r, 1e-3)
        if d < 1.6:
            rag = 0.75 * (fbm(x / (0.55 * r) + 0.10 * t, y / (0.55 * r), seed + 9 * q, 4.0) - 0.5)
            top = max(top, list_[q, 3] * (1 - smooth(0.45, 1.15, d + rag)))
    return top


@njit(parallel=True, fastmath=True)
def _water(img, mir, eye, basis, scale, waves, t, sun, zen, hor, glow, light, haze, see, deep, gusts, foam, seed):
    h, w = img.shape[0], img.shape[1]
    mh, mw = mir.shape[0], mir.shape[1]
    q0 = mw / w
    for j in prange(h):
        sk = np.zeros(3)
        v = (h / 2 - j - 0.5) / scale
        for i in range(w):
            u = (i + 0.5 - w / 2) / scale
            dx = u * basis[0, 0] + v * basis[1, 0] + basis[2, 0]
            dy = u * basis[0, 1] + v * basis[1, 1] + basis[2, 1]
            dz = u * basis[0, 2] + v * basis[1, 2] + basis[2, 2]
            n = 1 / np.sqrt(dx * dx + dy * dy + dz * dz)
            dx, dy, dz = dx * n, dy * n, dz * n
            if dz >= -2e-5:
                continue
            d = eye[2] / -dz
            x, y = eye[0] + d * dx, eye[1] + d * dy
            foot = d / scale / max(0.02, -dz) ** 0.65
            wide = fbm(x / 60 + 0.02 * t, y / 60, seed + 31, 2.0)                    # broad lanes of more and less wind
            blow = 0.55 + 0.9 * wide
            if gusts.shape[0]:
                blow += _patches(x, y, t, gusts, seed + 101)
            sx = sy = lost = 0.0
            wx, wy = x + 1.3 * value_noise(x / 7, y / 7, seed + 1), y + 1.3 * value_noise(x / 7 + 40, y / 7, seed + 2)
            for q in range(waves.shape[0]):
                sl = waves[q, 3] * blow
                if waves[q, 5] < 1.6 * foot:
                    lost += sl * sl * 0.5
                    continue
                kx, ky, om, ph = waves[q, 0], waves[q, 1], waves[q, 2], waves[q, 4]
                keep = smooth(1.6, 5.0, waves[q, 5] / max(foot, 1e-3))
                if keep > 0:
                    a = kx * wx + ky * wy - om * t + ph
                    c = np.cos(a)
                    c = c - 0.35 * (2 * c * c - 1)                            # crests a little sharper than troughs
                    sx += keep * sl * c * waves[q, 6]
                    sy += keep * sl * c * waves[q, 7]
                lost += (1 - keep * keep) * sl * sl * 0.5
            m = 1 / np.sqrt(sx * sx + sy * sy + 1)
            nx, ny, nz = -sx * m, -sy * m, m
            dn = dx * nx + dy * ny + dz * nz
            if dn > -0.02:                                                          # the far side of a wave: its crest is what is seen
                dn = -0.02
            rx, ry, rz = dx - 2 * dn * nx, dy - 2 * dn * ny, abs(dz - 2 * dn * nz) + 0.01
            face = min(1.0, -dn + 0.9 * np.sqrt(lost))
            fres = 0.02 + 0.98 * (1 - face) ** 5
            # where that ray would lie in the picture of the reflection
            r = g = b = 0.0
            blur = 1.3 * np.sqrt(lost)
            taps = 3 if blur > 0.004 else 1
            for p in range(taps):
                off = (p - 1) * 0.85 * blur if taps > 1 else 0.0
                ax, ay, az = rx, ry, -(rz + max(-0.8 * rz, off))
                f = ax * basis[2, 0] + ay * basis[2, 1] + az * basis[2, 2]
                got = False
                if f > 0.05:
                    mi = (w / 2 + scale * (ax * basis[0, 0] + ay * basis[0, 1] + az * basis[0, 2]) / f) * q0
                    mj = (h / 2 - scale * (ax * basis[1, 0] + ay * basis[1, 1] + az * basis[1, 2]) / f) * q0
                    # near things are mirrored close under themselves: bend less than for the far sky
                    mi = i * q0 + 0.55 * (mi - i * q0)
                    mj = j * q0 + 0.55 * (mj - j * q0)
                    mi = min(max(mi, 0.0), mw - 1.002)                              # past the edge of the picture: what stands at its edge
                    if 0 <= mi < mw - 1.001 and 0 <= mj < mh - 1.001:
                        a0, b0 = int(mi), int(mj)
                        fa, fb = mi - a0, mj - b0
                        for k in range(3):
                            sk[k] = ((mir[b0, a0, k] * (1 - fa) + mir[b0, a0 + 1, k] * fa) * (1 - fb)
                                     + (mir[b0 + 1, a0, k] * (1 - fa) + mir[b0 + 1, a0 + 1, k] * fa) * fb)
                        got = True
                if not got:
                    _sky(rx, ry, -az, sun, zen, hor, glow, sk)
                r, g, b = r + sk[0] / taps, g + sk[1] / taps, b + sk[2] / taps
            # the sun's glitter: how many of the facets too small to see point it at the eye
            hx, hy, hz = sun[0] - dx, sun[1] - dy, sun[2] - dz
            hn = 1 / np.sqrt(hx * hx + hy * hy + hz * hz)
            hx, hy, hz = hx * hn, hy * hn, hz * hn
            var = lost + 0.0016
            ex, ey = -hx / max(hz, 0.05) - sx, -hy / max(hz, 0.05) - sy
            glint = np.exp(-(ex * ex + ey * ey) / (2 * var)) / (var * 60) * 0.10
            glint = min(glint, 2.2) * smooth(0.0, 0.05, sun[2])
            lit = 0.35 + 0.65 * max(0.0, sun[2])
            back = max(0.0, 0.5 + 2.2 * (sx * dx + sy * dy))                         # light through the backs of the waves
            c0 = deep[0] * lit * (0.75 + 0.5 * back) * 1.5
            c1 = deep[1] * lit * (0.75 + 0.6 * back) * 1.5
            c2 = deep[2] * lit * (0.75 + 0.5 * back) * 1.5
            r = r * fres + c0 * (1 - fres) + glint * light[0]
            g = g * fres + c1 * (1 - fres) + glint * light[1]
            b = b * fres + c2 * (1 - fres) + glint * light[2]
            if foam.shape[0]:
                k = _patches(x, y, t, foam, seed + 401)
                if k > 0:
                    fleck = fbm(x / 0.8 + 0.2 * t, y / 0.8, seed + 77, max(1.0, min(5.0, np.log2(max(1.01, 1.6 / max(foot, 0.01))))))
                    k = min(1.0, k) * smooth(0.62 - 0.45 * min(1.0, k), 0.80 - 0.30 * min(1.0, k), fleck)
                    bright = 0.55 + 0.35 * max(0.0, sun[2])
                    r, g, b = r + (bright * light[0] - r) * k, g + (bright * light[1] - g) * k, b + (bright * light[2] - b) * k
            fade = np.exp(-(d / see) ** 1.2)
            for k, c in ((0, r), (1, g), (2, b)):
                img[j, i, k] = c * fade + haze[k] * (1 - fade)


class Sea:
    """One frame of water with things on it (see the module's text for the order of the calls)."""

    def __init__(self, cam: Camera, w: int, h: int, sky: Sky, water: Water, half: int = 2):
        self.cam, self.w, self.h, self.sky, self.water = cam, w, h, sky, water
        self.under = Mirrored(cam)
        self.a = sky.arrays()
        self.scale = (w / 2) / np.tan(np.radians(cam.fov) / 2)
        sun, zen, hor, haze, glow, light, shade = self.a
        eye, b = np.asarray(cam.eye, float), cam.basis()
        self.img = _air(w, h, eye, b, self.scale, sun, zen, hor, glow, light, float(sky.high), float(sky.high_z), False)
        self.mir = _air(w // half, h // half, eye, b, self.scale / half, sun, zen, hor, glow, light, float(sky.high), float(sky.high_z), True)

    def mirror(self, mesh: Mesh, shade: Shade | None = None) -> None:
        draw_mesh(self.mir, self.under, mesh, self.sky, ss=1, shade=shade, floor=0.0)

    def surface(self) -> np.ndarray:
        sun, zen, hor, haze, glow, light, shade = self.a
        q = self.water
        lists = [np.array(x, float).reshape(-1, 4) for x in (q.gusts, q.foam)]
        _water(self.img, self.mir, np.asarray(self.cam.eye, float), self.cam.basis(), self.scale, _waves(q.wind, q.rough, q.seed), float(q.time), sun, zen, hor,
               glow, light, haze, float(self.sky.see), np.asarray(q.deep, float), lists[0], lists[1], q.seed)
        return self.img

    def draw(self, img: np.ndarray, mesh: Mesh, shade: Shade | None = None, **kw) -> None:
        draw_mesh(img, self.cam, mesh, self.sky, shade=shade, floor=kw.pop("floor", 0.0), **kw)


def scene(cam: Camera, w: int, h: int, sky: Sky, water: Water, things) -> np.ndarray:
    """The whole picture: ``things`` are meshes or (mesh, shade) pairs, far to near."""
    sea = Sea(cam, w, h, sky, water)
    pairs = [q if isinstance(q, tuple) else (q, None) for q in things]
    for m, s in pairs:
        sea.mirror(m, s)
    img = sea.surface()
    for m, s in pairs:
        sea.draw(img, m, s)
    return img
