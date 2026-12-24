"""A small renderer for the films of *The Last Ten Minutes*: a camera, the ground, the sky, clouds and solid things, in numpy and
numba, a frame of 1080p in a fraction of a second on a laptop.

Everything is in metres.  A film's own frame of reference is its author's choice (the Gimli film puts the runway along +x, its
near end at the origin, z up).  A frame is made in two passes: :func:`backdrop` colours each pixel by where its ray goes (a sky with
the sun in it, a cloud deck, or the ground, which a film paints with a function of position), and :func:`draw_mesh` lays solid things over
it with a depth buffer, twice as fine as the picture, so that edges are smooth.

    cam = Camera(eye=(…), look=(…), fov=35)
    img = backdrop(cam, 1920, 1080, sky, ground)
    draw_mesh(img, cam, mesh, pose, sky)
"""

from __future__ import annotations

from dataclasses import dataclass, field

import numpy as np
from numba import njit, prange

# ------------------------------------------------------------------------------------------------------------ noise


@njit(cache=True, inline="always")
def _hash(i: int, j: int, k: int) -> float:
    h = (i * 374761393 + j * 668265263 + k * 1442695041) & 0xFFFFFFFF
    h = ((h ^ (h >> 13)) * 1274126177) & 0xFFFFFFFF
    return ((h ^ (h >> 16)) & 0xFFFFFF) / 16777215.0


@njit(cache=True)
def value_noise(x: float, y: float, seed: int) -> float:
    i, j = int(np.floor(x)), int(np.floor(y))
    fx, fy = x - i, y - j
    fx, fy = fx * fx * fx * (fx * (6 * fx - 15) + 10), fy * fy * fy * (fy * (6 * fy - 15) + 10)
    a = _hash(i, j, seed) * (1 - fx) + _hash(i + 1, j, seed) * fx
    b = _hash(i, j + 1, seed) * (1 - fx) + _hash(i + 1, j + 1, seed) * fx
    return a * (1 - fy) + b * fy


@njit(cache=True)
def fbm(x: float, y: float, seed: int, octaves: float) -> float:
    """Fractal noise in 0..1; a fractional number of ``octaves`` fades the last one in, so detail never pops."""
    total, amp, norm = 0.0, 0.5, 0.0
    k = 0
    while octaves > 0 and k < 8:
        w = min(1.0, octaves)
        total += amp * (w * value_noise(x, y, seed + k) + (1 - w) * 0.5)
        norm += amp
        x, y = 1.93 * x + 0.61 * y + 7.1, 1.93 * y - 0.61 * x + 3.7
        amp *= 0.5
        octaves -= 1
        k += 1
    return total / norm if norm else 0.5


@njit(cache=True, inline="always")
def smooth(a: float, b: float, x: float) -> float:
    t = min(1.0, max(0.0, (x - a) / (b - a)))
    return t * t * (3 - 2 * t)


# ----------------------------------------------------------------------------------------------------------- camera
@dataclass
class Camera:
    eye: tuple
    look: tuple
    fov: float = 40.0           # degrees, across the width of the frame
    roll: float = 0.0           # degrees, clockwise as the viewer sees the horizon turn the other way

    def basis(self) -> np.ndarray:
        """Rows: right, up, forward."""
        f = np.asarray(self.look, float) - np.asarray(self.eye, float)
        f /= np.linalg.norm(f)
        r = np.cross(f, [0.0, 0.0, 1.0])
        r /= np.linalg.norm(r)
        u = np.cross(r, f)
        a = np.radians(self.roll)
        return np.array([np.cos(a) * r - np.sin(a) * u, np.sin(a) * r + np.cos(a) * u, f])


def project(cam: Camera, p, w: int, h: int):
    """Pixel position and depth of a point (depth below zero is behind the camera)."""
    q = cam.basis() @ (np.asarray(p, float) - np.asarray(cam.eye, float))
    s = (w / 2) / np.tan(np.radians(cam.fov) / 2)
    return w / 2 + s * q[0] / q[2], h / 2 - s * q[1] / q[2], q[2]


# -------------------------------------------------------------------------------------------------------------- sky
@dataclass
class Sky:
    """The light: where the sun is, the colours of the air, and (if ``cloud_top`` is set) a deck of cloud at that height."""
    sun: tuple = (0.9, -0.2, 0.1)
    zenith: tuple = (0.10, 0.20, 0.42)
    horizon: tuple = (0.98, 0.66, 0.42)
    haze: tuple = (0.80, 0.62, 0.55)
    glow: tuple = (1.0, 0.72, 0.40)
    light: tuple = (1.0, 0.80, 0.58)
    shade: tuple = (0.34, 0.38, 0.52)
    cloud_top: float = -1.0     # metres; below zero, no clouds
    cover: float = 0.75         # share of the deck that is cloud
    see: float = 60_000.0       # metres to where the haze has taken most of the colour
    drift: float = 0.0
    high: float = 0.0           # how much thin high cloud there is, 0..1
    high_z: float = 9000.0      # metres above the camera
    params: dict = field(default_factory=dict)

    def arrays(self):
        s = np.asarray(self.sun, float)
        s = s / np.linalg.norm(s)
        return (s, np.asarray(self.zenith, float), np.asarray(self.horizon, float), np.asarray(self.haze, float),
                np.asarray(self.glow, float), np.asarray(self.light, float), np.asarray(self.shade, float))


@njit(cache=True)
def _sky(dx, dy, dz, sun, zen, hor, glow, out):
    up = max(0.0, dz)
    t = 1 - np.exp(-5.2 * up)
    c = max(0.0, dx * sun[0] + dy * sun[1] + dz * sun[2])
    wide = c ** 5 * 0.34 * (1 - 0.85 * t)
    near = c ** 90 * 0.55
    disc = smooth(0.99985, 0.99994, c)
    for k in range(3):
        base = hor[k] * (1 - t) + zen[k] * t
        out[k] = base + (glow[k] - 0.35 * base) * (wide + near) + disc * (1.3 - 0.25 * k)


@njit(cache=True)
def _high(dx, dy, dz, sun, glow, light, zen, amount, height, ex, ey, scale, sk):
    """Thin high cloud, combed by the wind and lit from the side: laid over the sky's colour ``sk``."""
    t = height / max(dz, 0.012)
    x, y = ex + t * dx, ey + t * dy
    a, b = 0.86 * x + 0.51 * y, -0.51 * x + 0.86 * y
    foot = t / scale / max(dz, 0.05)
    octs = max(1.0, min(6.0, np.log2(max(1.01, 9000 / max(foot, 1.0)))))
    warp = fbm(a / 16000, b / 16000, 71, 3.0) - 0.5
    comb = fbm(a / 15000 + 1.6 * warp, b / 3600 + 2.6 * warp, 72, octs)
    patch = fbm(a / 42000, b / 30000, 73, 3.0)
    k = smooth(0.46, 0.80, comb * 0.62 + patch * 0.50) * amount * smooth(0.012, 0.10, dz)
    if k <= 0:
        return
    c = max(0.0, dx * sun[0] + dy * sun[1] + dz * sun[2])
    warm = 0.35 + 0.65 * c ** 3
    for m in range(3):
        lit = light[m] * (0.62 + 0.30 * comb) * warm + (0.30 * zen[m] + 0.42 * glow[m] * (0.72 if m == 1 else 1.0)) * (1 - warm)
        if sun[2] > 0.3:                                    # by day it is simply white
            lit = 0.92 * light[m] + 0.06 * comb
        sk[m] += (lit - sk[m]) * k * 0.72


@njit(cache=True)
def _deck(x, y, seed, octaves):
    """Height of the cloud tops, 0..1, in lumps about two kilometres across."""
    big = fbm(x / 9000, y / 9000, seed + 50, min(2.0, octaves))
    n = fbm(x / 2600, y / 2600, seed, octaves)
    return 0.42 * big + 0.58 * n


def _no_ground(x, y, d, foot, out):  # pragma: no cover - replaced by a film's own
    out[0] = out[1] = out[2] = 0.2


def make_backdrop(ground):
    """Compile a backdrop for one film's ``ground(x, y, distance, footprint, out)`` (an ``njit`` function that writes the colour of
    the ground at a point; ``footprint`` is how many metres one pixel covers there, so that it can leave out what is too fine)."""

    @njit(parallel=True, fastmath=True)
    def run(w, h, eye, basis, scale, sun, zen, hor, haze, glow, light, shade, cloud, cover, see, drift, high, high_z, seed):
        img = np.empty((h, w, 3), dtype=np.float32)
        for j in prange(h):
            col, sk = np.zeros(3), np.zeros(3)
            v = (h / 2 - j - 0.5) / scale
            for i in range(w):
                u = (i + 0.5 - w / 2) / scale
                dx = u * basis[0, 0] + v * basis[1, 0] + basis[2, 0]
                dy = u * basis[0, 1] + v * basis[1, 1] + basis[2, 1]
                dz = u * basis[0, 2] + v * basis[1, 2] + basis[2, 2]
                n = 1 / np.sqrt(dx * dx + dy * dy + dz * dz)
                dx, dy, dz = dx * n, dy * n, dz * n
                _sky(dx, dy, dz, sun, zen, hor, glow, sk)
                if dz >= -1e-5:
                    if high > 0:
                        _high(dx, dy, dz, sun, glow, light, zen, high, high_z, eye[0], eye[1], scale, sk)
                    img[j, i, 0], img[j, i, 1], img[j, i, 2] = sk[0], sk[1], sk[2]
                    continue
                see_ground = 1.0
                r = g = b = 0.0
                if cloud > 0 and eye[2] > cloud:
                    # the deck: walk down through its lumps until the ray is under their tops
                    thick = min(900.0, 0.55 * (eye[2] - cloud))
                    t0 = (eye[2] - cloud) / -dz
                    foot = t0 * n / scale / max(0.05, -dz) ** 0.5
                    octs = max(1.0, min(6.0, np.log2(max(1.01, 2600 / max(foot, 1.0))) - 0.5))
                    hit, px, py, top = False, 0.0, 0.0, 0.0
                    steps = 14
                    for s in range(steps + 1):
                        z = cloud - thick * s / steps
                        t = (eye[2] - z) / -dz
                        px, py = eye[0] + t * dx + drift, eye[1] + t * dy
                        top = _deck(px, py, seed, octs)
                        if top > 1 - s / steps:
                            hit = True
                            break
                    if hit:
                        e = max(60.0, 1.5 * foot)
                        sx = (_deck(px + e, py, seed, octs) - top) * thick / e
                        sy = (_deck(px, py + e, seed, octs) - top) * thick / e
                        m = 1 / np.sqrt(sx * sx + sy * sy + 1)
                        lam = max(0.0, (-sx * sun[0] - sy * sun[1] + sun[2] + 0.10) * m)
                        lit = min(1.0, 1.5 * lam) * 0.75 + 0.25 * smooth(0.35, 0.75, top)
                        fade = np.exp(-t0 / (see * 1.6))
                        r = (shade[0] * (1 - lit) + light[0] * lit)
                        g = (shade[1] * (1 - lit) + light[1] * lit)
                        b = (shade[2] * (1 - lit) + light[2] * lit)
                        r = r * fade + (0.5 * haze[0] + 0.5 * sk[0]) * (1 - fade)
                        g = g * fade + (0.5 * haze[1] + 0.5 * sk[1]) * (1 - fade)
                        b = b * fade + (0.5 * haze[2] + 0.5 * sk[2]) * (1 - fade)
                        see_ground = 1 - smooth(1 - cover - 0.06, 1 - cover + 0.10, top)
                if see_ground > 0:
                    t = eye[2] / -dz
                    foot = t / scale / max(0.02, -dz) ** 0.5
                    ground(eye[0] + t * dx, eye[1] + t * dy, t, foot, col)
                    fade = np.exp(-(t / see) ** 1.2)
                    r = r * (1 - see_ground) + see_ground * (col[0] * fade + (0.55 * haze[0] + 0.45 * sk[0]) * (1 - fade))
                    g = g * (1 - see_ground) + see_ground * (col[1] * fade + (0.55 * haze[1] + 0.45 * sk[1]) * (1 - fade))
                    b = b * (1 - see_ground) + see_ground * (col[2] * fade + (0.55 * haze[2] + 0.45 * sk[2]) * (1 - fade))
                img[j, i, 0], img[j, i, 1], img[j, i, 2] = r, g, b
        return img

    def backdrop(cam: Camera, w: int, h: int, sky: Sky, seed: int = 3) -> np.ndarray:
        scale = (w / 2) / np.tan(np.radians(cam.fov) / 2)
        sun, zen, hor, haze, glow, light, shade = sky.arrays()
        return run(w, h, np.asarray(cam.eye, float), cam.basis(), scale, sun, zen, hor, haze, glow, light, shade,
                   float(sky.cloud_top), float(sky.cover), float(sky.see), float(sky.drift), float(sky.high), float(sky.high_z), seed)

    return backdrop


# ------------------------------------------------------------------------------------------------------------ meshes
@dataclass
class Mesh:
    """Triangles with a normal, a colour and a shine at each vertex.  ``lamp`` above zero shines by itself (windows at dusk)."""
    v: np.ndarray
    f: np.ndarray
    n: np.ndarray
    c: np.ndarray
    s: np.ndarray               # how much of the sky and the sun it mirrors, 0..1
    o: np.ndarray | None = None   # the point's own coordinates, for paint that is worked out pixel by pixel
    m: np.ndarray | None = None   # which paint (0: the vertex's colour), one of PAINT's numbers

    def __post_init__(self):
        if self.o is None:
            self.o = np.zeros((len(self.v), 3))
        if self.m is None:
            self.m = np.zeros(len(self.v), dtype=np.int64)

    def painted(self, what: str, own: np.ndarray) -> "Mesh":
        self.o, self.m = np.asarray(own, float), np.full(len(self.v), PAINT[what], dtype=np.int64)
        return self

    @staticmethod
    def join(*ms: "Mesh") -> "Mesh":
        base, fs = 0, []
        for m in ms:
            fs.append(m.f + base)
            base += len(m.v)
        return Mesh(np.concatenate([m.v for m in ms]), np.concatenate(fs), np.concatenate([m.n for m in ms]),
                    np.concatenate([m.c for m in ms]), np.concatenate([m.s for m in ms]),
                    np.concatenate([m.o for m in ms]), np.concatenate([m.m for m in ms]))

    def moved(self, rot=None, at=(0, 0, 0), scale=1.0) -> "Mesh":
        rot = np.eye(3) if rot is None else np.asarray(rot, float)
        return Mesh((self.v * scale) @ rot.T + np.asarray(at, float), self.f, self.n @ rot.T, self.c, self.s, self.o, self.m)


def surface(p: np.ndarray, color, shine: float = 0.15, flip: bool = False) -> Mesh:
    """A mesh from a grid of points ``p[i, j]``, smooth-shaded.  ``color``: one colour, or a function of the points."""
    a, b = p.shape[:2]
    du = np.gradient(p, axis=0)
    dv = np.gradient(p, axis=1)
    if np.allclose(p[:, 0], p[:, -1]):          # a closed ring: no seam in the shading
        dv[:, 0] = dv[:, -1] = 0.5 * (p[:, 1] - p[:, -2])
    n = np.cross(du, dv)
    ln = np.linalg.norm(n, axis=2, keepdims=True)
    n = np.where(ln > 1e-12, n / np.maximum(ln, 1e-12), [1.0, 0.0, 0.0])
    if flip:
        n = -n
    idx = np.arange(a * b).reshape(a, b)
    q = np.stack([idx[:-1, :-1], idx[1:, :-1], idx[1:, 1:], idx[:-1, 1:]], axis=-1).reshape(-1, 4)
    f = np.concatenate([q[:, [0, 1, 2]], q[:, [0, 2, 3]]])
    v = p.reshape(-1, 3).astype(float)
    c = color(v) if callable(color) else np.tile(np.asarray(color, float), (len(v), 1))
    return Mesh(v, f, n.reshape(-1, 3), c, np.full(len(v), float(shine)))


def box(size, at, color, shine: float = 0.05) -> Mesh:
    x, y, z = np.asarray(size, float) / 2
    vs, fs, ns = [], [], []
    for axis in range(3):
        for sign in (-1, 1):
            n = np.zeros(3)
            n[axis] = sign
            a, b = [k for k in range(3) if k != axis]
            for ua, ub in ((-1, -1), (1, -1), (1, 1), (-1, 1)):
                p = np.zeros(3)
                p[axis], p[a], p[b] = sign, ua, ub
                vs.append(p * [x, y, z])
                ns.append(n)
            k = len(vs) - 4
            fs += [[k, k + 1, k + 2], [k, k + 2, k + 3]]
    v = np.array(vs) + np.asarray(at, float)
    return Mesh(v, np.array(fs), np.array(ns), np.tile(np.asarray(color, float), (len(v), 1)), np.full(len(v), shine))


def tent(size, at, color) -> Mesh:
    """A ridge tent, its ridge along y."""
    x, y, z = np.asarray(size, float)
    p = np.array([[-x / 2, -y / 2, 0], [x / 2, -y / 2, 0], [0, -y / 2, z], [-x / 2, y / 2, 0], [x / 2, y / 2, 0], [0, y / 2, z]])
    vs, fs, ns = [], [], []
    for tri in ((0, 1, 2), (3, 5, 4), (0, 2, 5), (0, 5, 3), (1, 4, 5), (1, 5, 2)):
        a, b, c = p[list(tri)]
        n = np.cross(b - a, c - a)
        n /= np.linalg.norm(n)
        if n @ ((a + b + c) / 3 - p.mean(0)) < 0:
            n = -n
        fs.append([len(vs), len(vs) + 1, len(vs) + 2])
        vs += [a, b, c]
        ns += [n] * 3
    v = np.array(vs) + np.asarray(at, float)
    return Mesh(v, np.array(fs), np.array(ns), np.tile(np.asarray(color, float), (len(v), 1)), np.full(len(v), 0.02))


def rotation(heading: float = 0.0, pitch: float = 0.0, bank: float = 0.0) -> np.ndarray:
    """Body axes (x forward, y to the left, z up) to the world: heading and pitch and bank in degrees; heading is
    counter-clockwise from +x, pitch nose up, bank right wing down."""
    h, p, b = np.radians([heading, pitch, bank])
    rx = np.array([[1, 0, 0], [0, np.cos(b), -np.sin(b)], [0, np.sin(b), np.cos(b)]])
    ry = np.array([[np.cos(p), 0, -np.sin(p)], [0, 1, 0], [np.sin(p), 0, np.cos(p)]])
    rz = np.array([[np.cos(h), -np.sin(h), 0], [np.sin(h), np.cos(h), 0], [0, 0, 1]])
    return rz @ ry @ rx


PAINT = {"plain": 0, "body": 1, "body lit": 2, "wing": 3, "fan": 4, "canvas": 5, "slide": 6}


@njit(cache=True, inline="always")
def _line(e, half, foot):
    """How much of a pixel ``foot`` wide a painted line of half-width ``half`` covers, ``e`` from its middle."""
    f = max(foot, 1e-4)
    return max(0.0, min(half, e + f / 2) - max(-half, e - f / 2)) / f


@njit(cache=True, inline="always")
def _mix(c, k, r, g, b):
    c[0] += (r - c[0]) * k
    c[1] += (g - c[1]) * k
    c[2] += (b - c[2]) * k


@njit(cache=True)
def _paint(what, x, y, up, foot, c):
    """The paint of one point.  ``x``, ``y``, ``up``: its own coordinates (see airliner.py); ``foot``: metres to a pixel there."""
    if what <= 2:
        _mix(c, _line(up + 3.55, 2.5, foot), 0.60, 0.63, 0.68)                      # a grey belly
        _mix(c, _line(up + 0.14, 0.17, foot), 0.74, 0.07, 0.09)                     # the red line, and a thin one under it
        _mix(c, _line(up + 0.44, 0.035, foot), 0.74, 0.07, 0.09)
        for k in range(8):                                                          # where the barrels of the body are joined
            _mix(c, 0.22 * _line(x - (19.4 - 5.6 * k), 0.018, foot), 0.3, 0.32, 0.36)
        _mix(c, 0.35 * _line(x - 22.75, 0.02, foot), 0.3, 0.32, 0.36)
        for d, half, top in ((17.75, 0.53, 1.28), (-0.35, 0.30, 1.05), (-17.3, 0.53, 1.28)):      # doors
            if abs(x - d) < half + 0.2 and -0.85 < up < top + 0.2:
                e = max(abs(x - d) - half, abs(up - (top - 0.72) / 2) - (top + 0.72) / 2)
                _mix(c, 0.75 * _line(e, 0.025, foot), 0.25, 0.27, 0.32)
        if -16.4 < x < 16.8 and abs(x + 0.35) > 0.55:                               # cabin windows
            u = np.mod(x, 0.80) - 0.40
            q = np.sqrt((abs(u) / 0.135) ** 4 + (abs(up - 0.62) / 0.20) ** 4) ** 0.5
            k = 1 - smooth(1 - min(0.9, 2.2 * foot), 1 + min(0.9, 2.2 * foot), q) if foot < 0.4 else 0.17
            if foot >= 0.4:
                k *= _line(up - 0.62, 0.20, foot) * 1.6
            if what == 2:
                g = 0.75 + 0.5 * _hash(int(np.floor(x / 0.80)), 1 if y > 0 else 2, 77)
                _mix(c, k, 1 + 0.75 * g, 1 + 0.52 * g, 1 + 0.16 * g)
            else:
                _mix(c, k, 0.05, 0.06, 0.08)
        ay = abs(y)                                                                 # the windscreen: two panes ahead, two at each side
        if 19.7 < x < 23.0 and up > 0.2:
            low, high = 0.58 + 0.06 * (x - 20.4), 1.30 - 0.12 * (x - 20.4)
            inside = min(up - low, high - up, x - 20.05 - 0.25 * (up - low), 23.0 - x)
            k = smooth(-foot, foot, inside)
            post = max(_line(ay - 0.0, 0.05, foot), _line(x - 20.72 + 0.18 * (up - 1.0), 0.04, foot), _line(x - 21.52 + 0.30 * (up - 0.9), 0.05, foot))
            _mix(c, k * (1 - post), 0.03, 0.04, 0.055)
    elif what == 3:                                                                 # a wing: x is the share of the chord, y metres along it
        chord = 11.2 - 0.55 * min(y, 7.9) - 0.31 * max(0.0, y - 7.9)
        f = foot / max(chord, 1.0)
        _mix(c, 0.8 * _line(x - 0.02, 0.055, f), 0.80, 0.82, 0.85)                  # the bright leading edge
        if y > 2.7:
            _mix(c, 0.5 * _line(x - 0.13, 0.0022, f), 0.22, 0.24, 0.28)
        if 2.7 < y < 22.6:
            _mix(c, 0.65 * _line(x - (0.70 if y < 17.2 else 0.76), 0.0032, f), 0.20, 0.22, 0.26)
            if 4.0 < y < 16.4:
                _mix(c, 0.4 * _line(x - 0.60, 0.002, f), 0.24, 0.26, 0.30)
        if x > 0.60:
            for d in (2.7, 7.4, 9.0, 13.2, 17.2, 22.6):
                _mix(c, 0.55 * _line(y - d, 0.03, foot), 0.20, 0.22, 0.26)
    elif what == 4:                                                                 # a fan: x is the angle, y the distance from its hub
        a = np.mod(x * 24 / (2 * np.pi) + 1.4 * y, 1.0)
        k = 0.12 + 0.30 * a * a
        c[0], c[1], c[2] = k, k * 1.03, k * 1.10
    elif what == 5:                                                                 # canvas: seams, and a door flap (x, y in 0..1)
        _mix(c, 0.35 * max(_line(np.mod(x * 4, 1.0) - 0.5, 0.03, 4 * foot / 3), _line(up - 0.06, 0.03, foot / 2)), 0.12, 0.12, 0.12)
    elif what == 6:                                                                 # an escape slide: ribs across it (x metres along, y across)
        _mix(c, 0.5 * _line(np.mod(x, 0.8) - 0.4, 0.05, foot), 0.30, 0.24, 0.08)


@njit(cache=True, fastmath=True)
def _depth_from(px, py, pz, tri, n, depth):
    """Nearest depth to the light on an ``n`` by ``n`` map."""
    for t in range(tri.shape[0]):
        a, b, c = tri[t, 0], tri[t, 1], tri[t, 2]
        area = (px[b] - px[a]) * (py[c] - py[a]) - (py[b] - py[a]) * (px[c] - px[a])
        if abs(area) < 1e-9:
            continue
        xa, xb = max(0, int(min(px[a], px[b], px[c]))), min(n - 1, int(max(px[a], px[b], px[c])) + 1)
        ya, yb = max(0, int(min(py[a], py[b], py[c]))), min(n - 1, int(max(py[a], py[b], py[c])) + 1)
        for y in range(ya, yb + 1):
            for x in range(xa, xb + 1):
                qx, qy = x + 0.5, y + 0.5
                u = ((px[b] - qx) * (py[c] - qy) - (py[b] - qy) * (px[c] - qx)) / area
                v = ((px[c] - qx) * (py[a] - qy) - (py[c] - qy) * (px[a] - qx)) / area
                if u < 0 or v < 0 or u + v > 1:
                    continue
                z = u * pz[a] + v * pz[b] + (1 - u - v) * pz[c]
                if z > depth[y, x]:
                    depth[y, x] = z


class Shade:
    """What of a mesh stands in the light of the sun, seen from the sun."""

    def __init__(self, mesh: "Mesh", sun: np.ndarray, n: int = 1500):
        f = np.asarray(sun, float) / np.linalg.norm(sun)
        r = np.cross(f, [0.0, 0.0, 1.0])
        r /= np.linalg.norm(r)
        self.basis = np.array([r, np.cross(r, f), f])
        q = mesh.v @ self.basis.T
        lo, hi = q.min(0), q.max(0)
        self.res = n / max(hi[0] - lo[0], hi[1] - lo[1], 1e-6) * 0.99
        self.lo = lo
        self.map = np.full((n, n), -1e9, dtype=np.float32)
        _depth_from((q[:, 0] - lo[0]) * self.res, (q[:, 1] - lo[1]) * self.res, q[:, 2], mesh.f.astype(np.int64), n, self.map)


@njit(cache=True, fastmath=True)
def _raster(px, py, pz, tri, nx, ny, nz, wx, wy, wz, cr, cg, cb, sh, eye, sun, light, shade, zen, hor, glow,
            x0, y0, bw, bh, rgb, depth, own, mat, scale, smap, sbasis, slo, sres):
    sk, cc = np.zeros(3), np.zeros(3)
    n = smap.shape[0]
    for t in range(tri.shape[0]):
        a, b, c = tri[t, 0], tri[t, 1], tri[t, 2]
        if pz[a] < 0.3 or pz[b] < 0.3 or pz[c] < 0.3:
            continue
        ax, ay, bx, by, cx, cy = px[a] - x0, py[a] - y0, px[b] - x0, py[b] - y0, px[c] - x0, py[c] - y0
        area = (bx - ax) * (cy - ay) - (by - ay) * (cx - ax)
        if abs(area) < 1e-9:
            continue
        xa, xb = max(0, int(min(ax, bx, cx))), min(bw - 1, int(max(ax, bx, cx)) + 1)
        ya, yb = max(0, int(min(ay, by, cy))), min(bh - 1, int(max(ay, by, cy)) + 1)
        ia, ib, ic = 1 / pz[a], 1 / pz[b], 1 / pz[c]
        for y in range(ya, yb + 1):
            for x in range(xa, xb + 1):
                qx, qy = x + 0.5, y + 0.5
                u = ((bx - qx) * (cy - qy) - (by - qy) * (cx - qx)) / area
                v = ((cx - qx) * (ay - qy) - (cy - qy) * (ax - qx)) / area
                w = 1 - u - v
                if u < 0 or v < 0 or w < 0:
                    continue
                inv = u * ia + v * ib + w * ic
                if inv <= depth[y, x]:
                    continue
                depth[y, x] = inv
                u, v, w = u * ia / inv, v * ib / inv, w * ic / inv
                n0 = u * nx[a] + v * nx[b] + w * nx[c]
                n1 = u * ny[a] + v * ny[b] + w * ny[c]
                n2 = u * nz[a] + v * nz[b] + w * nz[c]
                ln = np.sqrt(n0 * n0 + n1 * n1 + n2 * n2) + 1e-9
                n0, n1, n2 = n0 / ln, n1 / ln, n2 / ln
                p0, p1, p2 = u * wx[a] + v * wx[b] + w * wx[c], u * wy[a] + v * wy[b] + w * wy[c], u * wz[a] + v * wz[b] + w * wz[c]
                e0, e1, e2 = eye[0] - p0, eye[1] - p1, eye[2] - p2
                le = np.sqrt(e0 * e0 + e1 * e1 + e2 * e2) + 1e-9
                e0, e1, e2 = e0 / le, e1 / le, e2 / le
                facing = n0 * e0 + n1 * e1 + n2 * e2
                if facing < 0:
                    n0, n1, n2, facing = -n0, -n1, -n2, -facing
                lam = max(0.0, n0 * sun[0] + n1 * sun[1] + n2 * sun[2])
                if n > 1 and lam > 0:                       # is something between this point and the sun?
                    q0, q1, q2 = p0 + 0.05 * n0, p1 + 0.05 * n1, p2 + 0.05 * n2
                    sx = (sbasis[0, 0] * q0 + sbasis[0, 1] * q1 + sbasis[0, 2] * q2 - slo[0]) * sres - 0.5
                    sy = (sbasis[1, 0] * q0 + sbasis[1, 1] * q1 + sbasis[1, 2] * q2 - slo[1]) * sres - 0.5
                    sz = sbasis[2, 0] * q0 + sbasis[2, 1] * q1 + sbasis[2, 2] * q2 + 0.10 + 1.5 / sres
                    ix, iy = int(np.floor(sx)), int(np.floor(sy))
                    fx, fy, open_ = sx - ix, sy - iy, 0.0
                    for jj in range(2):
                        for ii in range(2):
                            gx, gy = min(n - 1, max(0, ix + ii)), min(n - 1, max(0, iy + jj))
                            if smap[gy, gx] <= sz:
                                open_ += (fx if ii else 1 - fx) * (fy if jj else 1 - fy)
                    lam *= open_
                sky = 0.5 + 0.5 * n2
                r0, r1, r2 = 2 * facing * n0 - e0, 2 * facing * n1 - e1, 2 * facing * n2 - e2
                _sky(r0, r1, r2, sun, zen, hor, glow, sk)
                fres = sh[a] * (0.25 + 0.75 * (1 - facing) ** 3)
                spec = max(0.0, r0 * sun[0] + r1 * sun[1] + r2 * sun[2]) ** 40 * sh[a] * 1.2 * min(1.0, 8 * lam)
                cc[0] = u * cr[a] + v * cr[b] + w * cr[c]
                cc[1] = u * cg[a] + v * cg[b] + w * cg[c]
                cc[2] = u * cb[a] + v * cb[b] + w * cb[c]
                if mat[a] > 0:
                    _paint(mat[a], u * own[a, 0] + v * own[b, 0] + w * own[c, 0], u * own[a, 1] + v * own[b, 1] + w * own[c, 1],
                           u * own[a, 2] + v * own[b, 2] + w * own[c, 2], 1.6 / (inv * scale), cc)
                cc0, cc1, cc2 = cc[0], cc[1], cc[2]
                am0 = shade[0] * (0.55 + 0.45 * sky) + 0.12 * hor[0] * (1 - sky)
                am1 = shade[1] * (0.55 + 0.45 * sky) + 0.12 * hor[1] * (1 - sky)
                am2 = shade[2] * (0.55 + 0.45 * sky) + 0.12 * hor[2] * (1 - sky)
                lamp0, lamp1, lamp2 = max(0.0, cc0 - 1), max(0.0, cc1 - 1), max(0.0, cc2 - 1)
                rgb[y, x, 0] = cc0 * (am0 + 1.05 * lam * light[0]) * (1 - fres) + fres * sk[0] + spec * light[0] + lamp0
                rgb[y, x, 1] = cc1 * (am1 + 1.05 * lam * light[1]) * (1 - fres) + fres * sk[1] + spec * light[1] + lamp1
                rgb[y, x, 2] = cc2 * (am2 + 1.05 * lam * light[2]) * (1 - fres) + fres * sk[2] + spec * light[2] + lamp2


def draw_mesh(img: np.ndarray, cam: Camera, mesh: Mesh, sky: Sky, ss: int = 2, fog: bool = True, alpha: float = 1.0,
              shade: "Shade | None" = None) -> None:
    """Lay ``mesh`` (in world coordinates) over ``img`` in place; nearer parts of it hide farther ones.  Draw meshes from
    far to near."""
    h, w = img.shape[:2]
    basis, eye = cam.basis(), np.asarray(cam.eye, float)
    q = (mesh.v - eye) @ basis.T
    s = ss * (w / 2) / np.tan(np.radians(cam.fov) / 2)
    z = np.maximum(q[:, 2], 1e-3)
    px, py = ss * w / 2 + s * q[:, 0] / z, ss * h / 2 - s * q[:, 1] / z
    ok = q[:, 2] > 0.3
    if not ok.any():
        return
    x0 = int(max(0, np.floor(px[ok].min() / ss))) * ss
    y0 = int(max(0, np.floor(py[ok].min() / ss))) * ss
    x1 = int(min(w, np.ceil(px[ok].max() / ss) + 1)) * ss
    y1 = int(min(h, np.ceil(py[ok].max() / ss) + 1)) * ss
    if x1 <= x0 or y1 <= y0:
        return
    bw, bh = x1 - x0, y1 - y0
    rgb, depth = np.zeros((bh, bw, 3), dtype=np.float32), np.zeros((bh, bw), dtype=np.float32)
    sun, zen, hor, haze, glow, light, dark = sky.arrays()
    dead = np.zeros((1, 1), dtype=np.float32)
    _raster(px, py, q[:, 2], mesh.f.astype(np.int64), *mesh.n.T.copy(), *mesh.v.T.copy(), *mesh.c.T.copy(), mesh.s, eye, sun,
            light, dark, zen, hor, glow, x0, y0, bw, bh, rgb, depth, mesh.o, mesh.m, s,
            shade.map if shade else dead, shade.basis if shade else np.eye(3), shade.lo if shade else np.zeros(3), shade.res if shade else 1.0)
    _lay(img, rgb, depth, x0 // ss, y0 // ss, ss, float(sky.see) if fog else 1e12, haze, alpha)


@njit(cache=True, fastmath=True)
def _lay(img, rgb, depth, x0, y0, ss, see, haze, alpha):
    """Shrink a drawn patch to the picture's own size and lay it over the picture, thinned by the haze."""
    share = alpha / (ss * ss)
    for j in range(depth.shape[0] // ss):
        for i in range(depth.shape[1] // ss):
            n, r, g, b = 0, 0.0, 0.0, 0.0
            for q in range(ss):
                for p in range(ss):
                    d = depth[j * ss + q, i * ss + p]
                    if d > 0:
                        keep = np.exp(-(1 / (d * see)) ** 1.2) if 1 / d > 0.004 * see else 1.0
                        c = rgb[j * ss + q, i * ss + p]
                        r += c[0] * keep + haze[0] * (1 - keep)
                        g += c[1] * keep + haze[1] * (1 - keep)
                        b += c[2] * keep + haze[2] * (1 - keep)
                        n += 1
            if n:
                o, rest = img[y0 + j, x0 + i], 1 - n * share
                o[0], o[1], o[2] = o[0] * rest + r * share, o[1] * rest + g * share, o[2] * rest + b * share


@njit(cache=True, fastmath=True)
def _mask(px, py, pz, dark, tri, x0, y0, bw, bh, out):
    for t in range(tri.shape[0]):
        a, b, c = tri[t, 0], tri[t, 1], tri[t, 2]
        if pz[a] < 0.3 or pz[b] < 0.3 or pz[c] < 0.3:
            continue
        ax, ay, bx, by, cx, cy = px[a] - x0, py[a] - y0, px[b] - x0, py[b] - y0, px[c] - x0, py[c] - y0
        area = (bx - ax) * (cy - ay) - (by - ay) * (cx - ax)
        if abs(area) < 1e-9:
            continue
        for y in range(max(0, int(min(ay, by, cy))), min(bh - 1, int(max(ay, by, cy)) + 1) + 1):
            for x in range(max(0, int(min(ax, bx, cx))), min(bw - 1, int(max(ax, bx, cx)) + 1) + 1):
                qx, qy = x + 0.5, y + 0.5
                u = ((bx - qx) * (cy - qy) - (by - qy) * (cx - qx)) / area
                v = ((cx - qx) * (ay - qy) - (cy - qy) * (ax - qx)) / area
                if u < 0 or v < 0 or u + v > 1:
                    continue
                k = u * dark[a] + v * dark[b] + (1 - u - v) * dark[c]
                if k > out[y, x]:
                    out[y, x] = k


def cast(img: np.ndarray, cam: Camera, mesh: Mesh, sky: Sky, dark: float = 0.55, soft: float = 30.0, ss: int = 2) -> None:
    """The shadow ``mesh`` throws on level ground: deepest under what is low, fading over ``soft`` metres of height."""
    h, w = img.shape[:2]
    sun = np.asarray(sky.sun, float) / np.linalg.norm(sky.sun)
    high = np.maximum(mesh.v[:, 2], 0)
    v = mesh.v - (high / max(sun[2], 0.03))[:, None] * sun
    v[:, 2] = 0.02
    q = (v - np.asarray(cam.eye, float)) @ cam.basis().T
    s = ss * (w / 2) / np.tan(np.radians(cam.fov) / 2)
    z = np.maximum(q[:, 2], 1e-3)
    px, py = ss * w / 2 + s * q[:, 0] / z, ss * h / 2 - s * q[:, 1] / z
    ok = q[:, 2] > 0.3
    if not ok.any():
        return
    x0, y0 = int(max(0, np.floor(px[ok].min() / ss))) * ss, int(max(0, np.floor(py[ok].min() / ss))) * ss
    x1, y1 = int(min(w, np.ceil(px[ok].max() / ss) + 1)) * ss, int(min(h, np.ceil(py[ok].max() / ss) + 1)) * ss
    if x1 <= x0 or y1 <= y0:
        return
    m = np.zeros((y1 - y0, x1 - x0), dtype=np.float32)
    _mask(px, py, q[:, 2], dark / (1 + high / soft), mesh.f.astype(np.int64), x0, y0, x1 - x0, y1 - y0, m)
    _dim(img, m, x0 // ss, y0 // ss, ss)


@njit(cache=True, fastmath=True)
def _dim(img, m, x0, y0, ss):
    """Darken a picture by a mask drawn ``ss`` times finer, the blue least: what is in the shade still sees the sky."""
    for j in range(m.shape[0] // ss):
        for i in range(m.shape[1] // ss):
            k = 0.0
            for q in range(ss):
                for p in range(ss):
                    k += m[j * ss + q, i * ss + p]
            if k > 0:
                k /= ss * ss
                o = img[y0 + j, x0 + i]
                o[0] *= 1 - k
                o[1] *= 1 - 0.94 * k
                o[2] *= 1 - 0.80 * k


def puff(img: np.ndarray, cam: Camera, at, radius: float, color, alpha: float) -> None:
    """A soft round patch at a point (smoke, dust, a lamp's glow), ``radius`` in metres."""
    h, w = img.shape[:2]
    x, y, z = project(cam, at, w, h)
    if z <= 0.5:
        return
    r = radius * (w / 2) / np.tan(np.radians(cam.fov) / 2) / z
    x0, x1, y0, y1 = int(max(0, x - r)), int(min(w, x + r + 1)), int(max(0, y - r)), int(min(h, y + r + 1))
    if x1 <= x0 or y1 <= y0:
        return
    yy, xx = np.mgrid[y0:y1, x0:x1]
    d = np.sqrt((xx + 0.5 - x) ** 2 + (yy + 0.5 - y) ** 2) / max(r, 0.5)
    a = (alpha * np.clip(1 - d, 0, 1) ** 1.5)[..., None]
    img[y0:y1, x0:x1] = img[y0:y1, x0:x1] * (1 - a) + np.asarray(color, np.float32) * a


def _bloom(x: np.ndarray) -> np.ndarray:
    """Light that spills from the brightest parts of the picture, as it does in a lens."""
    from PIL import Image
    from scipy.ndimage import gaussian_filter
    h, w = x.shape[:2]
    k = max(1, h // 135)
    small = x[: h // k * k, : w // k * k].reshape(h // k, k, w // k, k, 3).mean(axis=(1, 3))
    hot = np.clip(small - 0.95, 0, 1.2)
    out = np.empty_like(x)
    for c in range(3):
        a = (gaussian_filter(hot[..., c], 3) * 0.6 + gaussian_filter(hot[..., c], 14) * 1.2).astype(np.float32)
        out[..., c] = np.asarray(Image.fromarray(a).resize((w, h), Image.BICUBIC))
    return np.maximum(out, 0)


def develop_linear(img: np.ndarray, exposure: float = 1.0, vignette: float = 0.22, fade: float = 1.0, bloom: float = 0.0) -> np.ndarray:
    """Film-like tone: a soft shoulder, darker corners, a little more colour.  Returns display values from 0 to 1."""
    h, w = img.shape[:2]
    x = np.maximum(img * exposure, 0)
    if bloom:
        x = x + bloom * _bloom(x)
    x = x * (1 + x / 3.2) / (1 + 0.72 * x)
    grey = x @ np.array([0.30, 0.56, 0.14], dtype=np.float32)
    x = np.maximum(grey[..., None] + 1.28 * (x - grey[..., None]), 0)
    yy, xx = np.ogrid[-1:1:h * 1j, -1:1:w * 1j]
    return (x * (1 - vignette * np.clip(xx * xx + yy * yy - 0.35, 0, None))[..., None].astype(np.float32) * fade).astype(np.float32)


def develop(img: np.ndarray, exposure: float = 1.0, vignette: float = 0.22, fade: float = 1.0, grain: float = 0.006,
            seed: int = 0, bloom: float = 0.0) -> np.ndarray:
    """:func:`develop_linear` with a little grain (which also keeps skies from banding), as RGBA bytes."""
    h, w = img.shape[:2]
    x = develop_linear(img, exposure, vignette, fade, bloom)
    if grain:
        rng = np.random.default_rng(seed)
        x = x + (rng.standard_normal((h, w, 1), dtype=np.float32) * grain) * min(1.0, 0.2 + fade)
    out = np.empty((h, w, 4), dtype=np.uint8)
    out[..., :3] = np.clip(x * 255, 0, 255)
    out[..., 3] = 255
    return out
