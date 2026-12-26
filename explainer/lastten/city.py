"""A city of tall buildings, for *The Last Ten Minutes*: thousands of upright boxes, a few solids cut by planes, bars, streets, a river, windows
that are lit or not, and lamps.  Every pixel is a ray, so glass and polished metal show what stands across the street.

    city = City(boxes, solids, bars)                     # once (numpy arrays: see ``box``, ``solid``, ``bar``)
    img, far = render(cam, w, h, sky, city, Look(...))   # one frame of linear RGB, and how far away each pixel is
    lights(img, far, cam, sprites)                       # lamps, cars and sparks laid over it, hidden by what is nearer

Metres, x east, y north, z up, the pavement at z = 0.  ``GRID`` holds where the streets run, so that the ground can be painted.
"""

from __future__ import annotations

from dataclasses import dataclass, field

import numpy as np
from numba import njit, prange

from .brush import _hash, _line, fbm, smooth, value_noise
from .render3d import Camera, Sky, _high, _sky

STONE, GLASS, DARK, RIBBON, PLAIN, CARS, SILVER, GRANITE, CONCRETE, STEEL, TREES, MODEL = range(12)
CELL = 60.0
FAR = 1e8


def box(x0, y0, z0, x1, y1, z1, kind=STONE, seed=0, color=(0.3, 0.28, 0.25), lit=1.0):
    return [x0, y0, z0, x1, y1, z1, kind, seed, *color, lit]


def solid(planes, kind, color, at=None, seed=0, group=0):
    """A convex solid: ``planes`` are (nx, ny, nz, d), inside where n.p <= d.  ``group`` 1 is what ``Look.skin`` can fade away."""
    p = np.zeros((10, 4))
    q = np.asarray(planes, float)
    q = q / np.linalg.norm(q[:, :3], axis=1, keepdims=True)
    p[:len(q)] = q
    return p, len(q), kind, np.asarray(color, float), seed, group


def block(x0, y0, z0, x1, y1, z1, kind, color, more=(), seed=0, group=0):
    return solid([(-1, 0, 0, -x0), (1, 0, 0, x1), (0, -1, 0, -y0), (0, 1, 0, y1), (0, 0, -1, -z0), (0, 0, 1, z1), *more], kind, color, None, seed, group)


def bar(a, b, r, color, glow=0.0):
    return [*a, *b, r, *color, glow]


@dataclass
class Look:
    """``night`` 0..1: how much of the light is lamps; ``lit``: how many windows are; ``skin``: how much of the tower's skin is there (2: all of it, and the frame drawn too, where it stands higher); ``bars``: how much of its
    frame shows; ``model`` 1: everything is white card; ``floors``: for each storey of the tower how brightly it is lit; ``arcs``: (face 0..3 = east, north,
    west, south; metres along it; height; strength) of welding inside the tower's windows."""
    t: float = 0.0
    night: float = 0.0
    lit: float = 0.25
    skin: float = 1.0
    model: float = 0.0
    wind: float = 0.5
    floors: np.ndarray = field(default_factory=lambda: np.zeros(80))
    arcs: np.ndarray = field(default_factory=lambda: np.zeros((0, 4)))
    river: tuple = (760.0, 1240.0)
    streets: float = 1.0           # brightness of the street lamps' pools


class City:
    def __init__(self, boxes, solids=(), bars=(), avenues=(), pitch=79.2):
        self.b = np.asarray(boxes, float).reshape(-1, 12)
        self.sp = np.array([s[0] for s in solids]).reshape(-1, 10, 4)
        self.si = np.array([[s[1], s[2], s[4], s[5]] for s in solids], np.int64).reshape(-1, 4)
        self.sc = np.array([s[3] for s in solids], float).reshape(-1, 3)
        self.bars = np.asarray(bars, float).reshape(-1, 11)
        self.avenues = np.asarray(avenues, float).reshape(-1, 2)            # x of the middle, half the width between the houses
        self.pitch = pitch
        self._index()

    def _index(self):
        b = self.b if len(self.b) else np.zeros((1, 12))
        self.x0, self.y0 = b[:, 0].min() - 1, b[:, 1].min() - 1
        self.nx, self.ny = int((b[:, 3].max() - self.x0) / CELL) + 2, int((b[:, 4].max() - self.y0) / CELL) + 2
        self.start, self.list, self.top = _index(b, self.x0, self.y0, self.nx, self.ny)

    def with_(self, boxes=(), solids=None, bars=None):
        """The same city with more boxes in it (cars, say), or with another tower."""
        c = object.__new__(City)
        c.__dict__.update(self.__dict__)
        if len(boxes):
            c.b = np.concatenate([self.b, np.asarray(boxes, float).reshape(-1, 12)])
            c._index()
        if solids is not None:
            d = City(self.b[:1], solids)
            c.sp, c.si, c.sc = d.sp, d.si, d.sc
        if bars is not None:
            c.bars = np.asarray(bars, float).reshape(-1, 11)
        return c


@njit(cache=True)
def _index(b, x0, y0, nx, ny):
    n = np.zeros(nx * ny + 1, np.int64)
    top = np.zeros(nx * ny)
    for w in range(2):
        if w:
            s = np.zeros(nx * ny + 1, np.int64)
            for i in range(nx * ny):
                s[i + 1] = s[i] + n[i]
            out, at = np.zeros(max(1, s[-1]), np.int64), s.copy()
        for k in range(b.shape[0]):
            for j in range(max(0, int((b[k, 1] - y0) / CELL)), min(ny - 1, int((b[k, 4] - y0) / CELL)) + 1):
                for i in range(max(0, int((b[k, 0] - x0) / CELL)), min(nx - 1, int((b[k, 3] - x0) / CELL)) + 1):
                    c = j * nx + i
                    if w:
                        out[at[c]] = k
                        at[c] += 1
                    else:
                        n[c] += 1
                        top[c] = max(top[c], b[k, 5])
    return s, out, top


# ------------------------------------------------------------------------------------------------------------------- where a ray ends
@njit(cache=True, fastmath=True)
def _boxes(o, d, tmax, b, start, lst, top, x0, y0, nx, ny):
    """The nearest box: its distance, number and which side (0..5: -x +x -y +y -z +z)."""
    best, who, side = tmax, -1, 0
    ix = 1 / d[0] if abs(d[0]) > 1e-9 else 1e9
    iy = 1 / d[1] if abs(d[1]) > 1e-9 else 1e9
    iz = 1 / d[2] if abs(d[2]) > 1e-9 else 1e9
    # into the grid
    t0, t1 = 0.0, tmax
    for q in range(2):
        lo, n = (x0, nx) if q == 0 else (y0, ny)
        inv = ix if q == 0 else iy
        a, c = (lo - o[q]) * inv, (lo + n * CELL - o[q]) * inv
        t0, t1 = max(t0, min(a, c)), min(t1, max(a, c))
    if t0 >= t1:
        return best, who, side
    p0, p1 = o[0] + (t0 + 1e-6) * d[0], o[1] + (t0 + 1e-6) * d[1]
    i, j = min(nx - 1, max(0, int((p0 - x0) / CELL))), min(ny - 1, max(0, int((p1 - y0) / CELL)))
    si, sj = (1 if d[0] > 0 else -1), (1 if d[1] > 0 else -1)
    tx, ty = (x0 + (i + (si > 0)) * CELL - o[0]) * ix, (y0 + (j + (sj > 0)) * CELL - o[1]) * iy
    dx, dy = abs(CELL * ix), abs(CELL * iy)
    t = t0
    while t < best and t < t1:
        out = min(tx, ty)
        c = j * nx + i
        if min(o[2] + t * d[2], o[2] + out * d[2]) < top[c]:
            for m in range(start[c], start[c + 1]):
                k = lst[m]
                a, e = (b[k, 0] - o[0]) * ix, (b[k, 3] - o[0]) * ix
                n0, f0, s0 = (a, e, 0) if a < e else (e, a, 1)
                a, e = (b[k, 1] - o[1]) * iy, (b[k, 4] - o[1]) * iy
                n1, f1, s1 = (a, e, 2) if a < e else (e, a, 3)
                a, e = (b[k, 2] - o[2]) * iz, (b[k, 5] - o[2]) * iz
                n2, f2, s2 = (a, e, 4) if a < e else (e, a, 5)
                nn, s = n0, s0
                if n1 > nn:
                    nn, s = n1, s1
                if n2 > nn:
                    nn, s = n2, s2
                if nn < min(f0, f1, f2) and 1e-4 < nn < best:
                    best, who, side = nn, k, s
        t = out
        if tx < ty:
            i += si
            tx += dx
        else:
            j += sj
            ty += dy
        if i < 0 or j < 0 or i >= nx or j >= ny:
            break
    return best, who, side


@njit(cache=True, fastmath=True)
def _solids(o, d, tmax, sp, si, skip):
    best, who, face = tmax, -1, 0
    for k in range(sp.shape[0]):
        if skip == 1 and si[k, 3] == 1:
            continue
        a, e, f = 0.0, best, -1
        for q in range(si[k, 0]):
            p = sp[k, q]
            v = p[0] * d[0] + p[1] * d[1] + p[2] * d[2]
            u = p[3] - (p[0] * o[0] + p[1] * o[1] + p[2] * o[2])
            if abs(v) < 1e-9:
                if u < 0:
                    e = -1.0
                    break
            elif v < 0:
                if u / v > a:
                    a, f = u / v, q
            else:
                e = min(e, u / v)
            if a >= e:
                break
        if a < e and f >= 0 and a > 1e-4:
            best, who, face = a, k, f
    return best, who, face


@njit(cache=True, fastmath=True)
def _bars(o, d, tmax, bars, n):
    best, who = tmax, -1
    a, e = 0.0, tmax                                                                  # all of them stand in one upright box
    for q in range(2):
        if abs(d[q]) < 1e-9:
            if abs(o[q]) > 27:
                return best, who
            continue
        u, v = (-27 - o[q]) / d[q], (27 - o[q]) / d[q]
        a, e = max(a, min(u, v)), min(e, max(u, v))
    if a >= e or min(o[2] + a * d[2], o[2] + min(e, 4000.0) * d[2]) > 290:
        return best, who
    for k in range(bars.shape[0]):
        r = bars[k, 6]
        ax, ay, az = bars[k, 3] - bars[k, 0], bars[k, 4] - bars[k, 1], bars[k, 5] - bars[k, 2]
        ox, oy, oz = o[0] - bars[k, 0], o[1] - bars[k, 1], o[2] - bars[k, 2]
        aa, ad, ao = ax * ax + ay * ay + az * az, ax * d[0] + ay * d[1] + az * d[2], ax * ox + ay * oy + az * oz
        od, oo = ox * d[0] + oy * d[1] + oz * d[2], ox * ox + oy * oy + oz * oz
        a, b, c = aa - ad * ad, aa * od - ao * ad, aa * oo - ao * ao - r * r * aa
        h = b * b - a * c
        if h < 0 or a < 1e-12:
            continue
        t = (-b - np.sqrt(h)) / a
        y = ao + t * ad
        if 0 < y < aa and 1e-4 < t < best:
            best, who = t, k
            for q in range(3):
                n[q] = (o[q] + t * d[q] - bars[k, q] - bars[k, 3 + q] * y / aa + bars[k, q] * y / aa) / r
    return best, who


# --------------------------------------------------------------------------------------------------------------------- the paint
@njit(cache=True, fastmath=True)
def _lamp(i, j, seed, lit):
    """How bright one room is, and what colour its lamps are."""
    a = _hash(i, j, seed)
    if a > lit:
        return 0.0, 0.0
    return 0.35 + 0.9 * _hash(i, j, seed + 7) ** 2, _hash(i, j, seed + 3)


@njit(cache=True, fastmath=True)
def _wall(kind, u, z, high, seed, foot, lit, c, em):
    """The front of a house at ``u`` metres along, ``z`` up.  Changes the colour ``c``, adds to ``em`` what shines out; returns how much of the pixel is glass."""
    if kind == STONE:
        fw, fh, ww, wh = 2.7 + 0.8 * _hash(seed, 1, 5), 3.5, 0.24, 0.29
    elif kind == GLASS:
        fw, fh, ww, wh = 1.55, 3.75, 0.45, 0.33
    elif kind == DARK:
        fw, fh, ww, wh = 1.7, 3.7, 0.40, 0.38
    else:
        fw, fh, ww, wh = 6.0, 3.7, 0.5, 0.27
    i, j = int(np.floor(u / fw)), int(np.floor(z / fh))
    ground = z < 5.2
    if ground:
        j, wh = -1, 0.40
    k = smooth(0.45, 1.3, foot / fh)
    a = _line((u / fw - i - 0.5) * fw, ww * fw, foot) if ww < 0.5 else 1.0
    b = _line((z / fh - j - 0.5) * fh, wh * fh, foot) if not ground else _line(z - 2.6, 1.9, foot)
    if z > high - 1.6:
        b = 0.0
    g = (1 - k) * a * b + k * 4 * min(ww, 0.5) * wh * (z < high - 1.6)
    if kind != RIBBON and kind != STONE:                                           # fins between the panes
        m = _line((u / fw - np.floor(u / fw + 0.5)) * fw, 0.05, foot)
        for q in range(3):
            c[q] *= 1 + 0.5 * m
    band = _line((z / fh - np.floor(z / fh + 0.5)) * fh, 0.09, foot)
    for q in range(3):
        c[q] *= (1 - 0.30 * band) * (0.90 + 0.2 * value_noise(u / 9, z / 13, seed))
    if g <= 0 or lit <= 0:
        return g
    if k < 1:
        rooms = 2 if kind == GLASS or kind == DARK else 1
        whole = 0.55 if _hash(j, 11, seed) < 0.10 * lit * 4 else 0.0               # the cleaners have a floor to themselves
        v, h = _lamp(i // rooms, j, seed, min(0.95, lit + whole))
        if ground:
            v, h = (0.9 if _hash(i // 4, 5, seed) < 0.55 else 0.12), _hash(i // 4, 6, seed)
        v *= (1 - k) * a * b * (0.65 + 0.5 * smooth(0.0, 1.0, z / fh - j))
        em[0] += v * (1.05 - 0.22 * h)
        em[1] += v * (0.80 + 0.13 * h)
        em[2] += v * (0.46 + 0.44 * h)
    if k > 0:                                                                       # from far off, a few rooms together
        s = 2.0 ** np.floor(np.log2(max(foot / fh, 1.0)))
        p, q_ = int(np.floor(u / (fh * s))), int(np.floor(z / (fh * s)))
        h = _hash(p, q_, seed + 21)
        v = k * g * lit * (0.25 + 5.2 * h ** 6)
        h = _hash(p, q_, seed + 22)
        em[0] += v * (1.05 - 0.22 * h)
        em[1] += v * (0.80 + 0.13 * h)
        em[2] += v * (0.46 + 0.44 * h)
    return g


STOREY, FOOT_, HALF = 3.93, 34.8, 23.9


@njit(cache=True, fastmath=True)
def _silver(face, u, z, foot, floors, arcs, night, c, em):
    """The tower's skin: bright aluminium banded with glass that mirrors.  Returns how much of the pixel is glass."""
    seams = _line((u / 1.52 - np.floor(u / 1.52 + 0.5)) * 1.52, 0.02, foot) + _line((z / 1.96 - np.floor(z / 1.96 + 0.5)) * 1.96, 0.02, foot)
    for q in range(3):
        c[q] *= (1 - 0.35 * min(1.0, seams)) * (0.94 + 0.12 * _hash(int(np.floor(u / 1.52)) + 40, int(np.floor(z / 1.96)), 3) * (1 - smooth(0.3, 1.5, foot)))
    f = (z - FOOT_ - 5.2) / STOREY
    j = int(np.floor(f))
    if j < 0 or z > 233.5:                                                           # the skirt and the crown are blank
        return 0.0
    g = _line((f - j - 0.56) * STOREY, 0.24 * STOREY, foot)
    if g <= 0:
        return 0.0
    if night > 0:
        fl = floors[min(j, floors.shape[0] - 1)]
        i = int(np.floor(u / 4.56)) + 20
        h = _hash(i, j, 77 + face)
        v = fl * (0.45 + 0.75 * h) if fl > 0.3 else (0.8 * _hash(i, j, 90 + face) if h < fl else 0.0)
        v *= night * g * 0.85
        em[0] += v
        em[1] += v * 0.86
        em[2] += v * 0.62
        for k in range(arcs.shape[0]):
            if int(arcs[k, 0]) == face:
                du, dz = u - arcs[k, 1], z - arcs[k, 2]
                near = arcs[k, 3] * (2.6 * np.exp(-(du * du / 5.0 + dz * dz / 3.0)) + 0.55 * np.exp(-(du * du / 90.0 + dz * dz / 12.0))) * g
                em[0] += 0.72 * near
                em[1] += 0.88 * near
                em[2] += 1.20 * near
    return g


@njit(cache=True, fastmath=True)
def _street(x, y, foot, ave, pitch, night, pools, c, em):
    """Pavement, asphalt, lines and the pools under the lamps."""
    s = (y / pitch - np.floor(y / pitch)) * pitch - pitch / 2                        # metres from the middle of the nearest cross street
    da, wa = 1e9, 10.0
    for k in range(ave.shape[0]):
        e = abs(x - ave[k, 0])
        if e < da:
            da, wa, ax = e, ave[k, 1], x - ave[k, 0]
    road_s, road_a = abs(s) < 5.2, da < wa - 4.2
    n = fbm(x / 7, y / 7, 5, 3.0) - 0.5
    g = 0.062 + 0.035 * n
    warm = 1.0
    if not road_s and not road_a:
        g = (0.20 + 0.05 * n) * (1 - 0.3 * min(1.0, _line((x / 1.5 - np.floor(x / 1.5 + 0.5)) * 1.5, 0.02, foot) + _line((y / 1.5 - np.floor(y / 1.5 + 0.5)) * 1.5, 0.02, foot)))
        warm = 0.95
    elif road_a and not road_s:
        q = (ax + wa) / 3.4
        dash = (y / 9 - np.floor(y / 9)) < 0.35
        if dash:
            g += 0.45 * _line((q - np.floor(q + 0.5)) * 3.4, 0.07, foot)
        if 6.2 < abs(s) < 9.4:                                                       # a crossing
            g += 0.4 * _line((x / 1.3 - np.floor(x / 1.3 + 0.5)) * 1.3, 0.3, foot)
    elif road_s and not road_a and wa - 4.0 < da < wa - 0.5:
        g += 0.4 * _line((y / 1.3 - np.floor(y / 1.3 + 0.5)) * 1.3, 0.3, foot)
    c[0], c[1], c[2] = g, g * 0.99, g * 0.97 * warm
    if night > 0:
        p = 0.0
        if da < wa + 6:
            r = y / 32.0 - np.floor(y / 32.0 + 0.5)
            q = da - (wa - 4.6)
            p = np.exp(-((r * 32) ** 2 + q * q) / 150.0)
        r, q = x / 38.0 - np.floor(x / 38.0 + 0.5), abs(s) - 5.6
        p += 0.8 * np.exp(-((r * 38) ** 2 + q * q) / 110.0)
        v = night * pools * (0.10 + 0.9 * min(1.3, p)) * g * 3.4
        em[0] += v * 1.0
        em[1] += v * 0.66
        em[2] += v * 0.30


@njit(cache=True, fastmath=True)
def _paint(o, d, t, what, who, side, bn, foot, city_b, sp, si, sc, bars, ave, pitch, L, floors, arcs, sun, light, dark, zen, hor, P, n, c, em):
    """Colour, normal and own light of what a ray has met.  Returns (glass, polish): how strongly it mirrors, by angle and always."""
    x, y, z = o[0] + t * d[0], o[1] + t * d[1], o[2] + t * d[2]
    P[0], P[1], P[2] = x, y, z
    night, lit, model = L[1], L[2], L[4]
    glass = polish = 0.0
    n[:] = 0.0
    em[:] = 0.0
    if what == 0:                                                                    # the ground
        n[2] = 1.0
        if model > 0:                                                                # a turntable of white card in a dark floor
            r = np.sqrt(x * x + y * y)
            c[:] = 0.52 if r < 268 else (0.02 if r < 271 else 0.10 + 0.04 * fbm(x / 9, y / 9, 3, 3.0))
            if r < 268 and ((abs((y / pitch - np.floor(y / pitch)) * pitch - pitch / 2) < 5.2)):
                c[:] = 0.40
            for k in range(ave.shape[0]):
                if r < 268 and abs(x - ave[k, 0]) < ave[k, 1] - 4.2:
                    c[:] = 0.40
            return 0.0, 0.0
        _street(x, y, foot, ave, pitch, night, L[8], c, em)
        return 0.0, 0.0
    if what == 3:
        c[0], c[1], c[2] = bars[who, 7], bars[who, 8], bars[who, 9]
        n[0], n[1], n[2] = bn
        for q in range(3):
            em[q] = c[q] * bars[who, 10]
        return 0.0, 0.05
    if what == 1:
        k = city_b[who]
        kind, seed = int(k[6]), int(k[7])
        c[0], c[1], c[2] = k[8], k[9], k[10]
        n[side // 2] = 1.0 if side % 2 else -1.0
        u = (y if side < 2 else x) - k[1 if side < 2 else 0]
        zz, high = z - k[2] * (kind == CARS), k[5]
        lit = lit * k[11]
    else:
        kind, seed = si[who, 1], si[who, 2]
        c[0], c[1], c[2] = sc[who]
        for q in range(3):
            n[q] = sp[who, side, q]
        u = (x if abs(n[1]) > abs(n[0]) else y)
        zz, high = z, 1e9
    if model > 0 and kind != STEEL:
        w = 0.60 if what == 1 else 0.90
        for q in range(3):
            c[q] = c[q] * (1 - model) + w * model
        return 0.0, 0.0
    if kind == CARS:
        if 0.75 < zz < 1.25 and side < 4:
            c[0] = c[1] = c[2] = 0.03
            return 0.7, 0.0
        return 0.0, 0.06
    if abs(n[2]) > 0.9:
        if kind == SILVER:                                                           # square panels under the tower
            s = min(1.0, _line((x / 1.52 - np.floor(x / 1.52 + 0.5)) * 1.52, 0.025, foot) + _line((y / 1.52 - np.floor(y / 1.52 + 0.5)) * 1.52, 0.025, foot))
            for q in range(3):
                c[q] *= 0.75 * (1 - 0.4 * s)
            return 0.0, 0.20
        if kind == TREES:
            v = 0.5 + 0.9 * fbm(x / 3.0, y / 3.0, 9, 4.0)
            c[0] *= v
            c[1] *= v
            c[2] *= v
            return 0.0, 0.0
        g = 0.10 + 0.09 * _hash(seed, 3, 1) + 0.05 * (fbm(x / 5, y / 5, seed, 3.0) - 0.5)
        if kind < PLAIN:
            c[0], c[1], c[2] = g, g * 0.98, g * 0.95
        return 0.0, 0.0
    if kind == SILVER:
        f = (0 if n[0] > 0 else 2) if abs(n[0]) > 0.5 else (1 if n[1] > 0 else 3)
        if n[2] > 0.3:                                                               # the slope at the top: long louvres
            s = _line((z / 1.4 - np.floor(z / 1.4 + 0.5)) * 1.4, 0.12, foot)
            for q in range(3):
                c[q] *= 0.92 - 0.3 * s
            return 0.0, 0.25
        glass = _silver(f, u, zz, foot, floors, arcs, night, c, em) if si[who, 3] == 1 else 0.0
        if si[who, 3] != 1:
            s = min(1.0, _line((u / 1.8 - np.floor(u / 1.8 + 0.5)) * 1.8, 0.03, foot) + _line((z / 3.6 - np.floor(z / 3.6 + 0.5)) * 3.6, 0.03, foot))
            for q in range(3):
                c[q] *= 1 - 0.35 * s
        for q in range(3):
            c[q] = c[q] * (1 - glass) + glass * (0.030, 0.036, 0.042)[q]
        return glass, 0.26 * (1 - glass)
    if kind == GRANITE:
        s = min(1.0, _line((u / 1.5 - np.floor(u / 1.5 + 0.5)) * 1.5, 0.02, foot) + _line((z / 0.75 - np.floor(z / 0.75 + 0.5)) * 0.75, 0.02, foot))
        v = (1 - 0.25 * s) * (0.92 + 0.16 * fbm(u * 2, z * 2, 4, 3.0))
        for q in range(3):
            c[q] *= v
        return 0.0, 0.03
    if kind <= RIBBON:
        glass = _wall(kind, u, zz, high, seed, foot, lit * night, c, em)
        g = 0.035 if kind != DARK else 0.02
        for q in range(3):
            c[q] = c[q] * (1 - glass) + glass * g * (0.9 + 0.1 * q)
        return glass, 0.0
    if kind == TREES:
        v = 0.45 + 0.9 * fbm(u / 2.5, z / 2.5, 9, 4.0)
        for q in range(3):
            c[q] *= v
    if kind == CONCRETE:
        s = _line((z / 1.2 - np.floor(z / 1.2 + 0.5)) * 1.2, 0.02, foot)
        for q in range(3):
            c[q] *= (1 - 0.2 * s) * (0.9 + 0.2 * fbm(u, z, 6, 3.0))
    return glass, polish


@njit(cache=True, fastmath=True)
def _hit(o, d, tmax, G, b, start, lst, top, sp, si, bars, skip, bn):
    """What a ray meets: distance, what (0 ground, 1 box, 2 solid, 3 bar, 4 river, -1 sky), which one, which side."""
    x0, y0, nx, ny = G[0], G[1], int(G[2]), int(G[3])
    t, what, who, side = tmax, -1, -1, 0
    if d[2] < -1e-7:
        g = -o[2] / d[2]
        if 0 < g < t:
            t, what = g, 0
            x = o[0] + g * d[0]
            if G[4] < x < G[5]:
                what = 4
    a, k, s = _solids(o, d, t, sp, si, skip)
    if k >= 0:
        t, what, who, side = a, 2, k, s
    if skip and bars.shape[0]:
        a, k = _bars(o, d, t, bars, bn)
        if k >= 0:
            t, what, who, side = a, 3, k, 0
    a, k, s = _boxes(o, d, t, b, start, lst, top, x0, y0, nx, ny)
    if k >= 0:
        t, what, who, side = a, 1, k, s
    return t, what, who, side


@njit(cache=True, fastmath=True)
def _air(d, e, sun, zen, hor, glow, light, high, high_z, out):
    _sky(d[0], d[1], d[2], sun, zen, hor, glow, out)
    if high > 0 and d[2] > 0:
        _high(d[0], d[1], d[2], sun, glow, light, zen, high, high_z, e[0], e[1], 900.0, out)


@njit(cache=True, fastmath=True)
def _look(o, d, px, G, b, start, lst, top, sp, si, sc, bars, ave, pitch, L, floors, arcs, sun, zen, hor, haze, glow, light, dark, high, high_z, see, skip, depth, out, W):
    """The light that comes back along a ray.  ``depth`` 0: from the eye; 1: from a mirror.  ``W`` is scratch; if what was met mirrors what stands
    opposite, W[8] and W[9] say from where and which way to look for it and W[10, 0] how much of it to add (``_see`` does).  Returns distance and a number
    for what was met."""
    W[10, 0] = 0.0
    P, n, c, em, bn, r, m = W[0], W[1], W[2], W[3], W[4], W[5], W[6]
    t, what, who, side = _hit(o, d, FAR, G, b, start, lst, top, sp, si, bars, skip, bn)
    if what < 0:
        _air(d, o, sun, zen, hor, glow, light, high, high_z, out)
        return t, 0
    ident = what * 1000003 + who * 7 + side + 1
    fade = 1 - np.exp(-(t / see) ** 1.25)
    air = W[7]
    air[:] = haze
    if fade > 0.3:                                                                     # so far off, the ground takes the colour of the sky over it
        r[0], r[1], r[2] = d[0], d[1], 0.0
        _sky(r[0], r[1], r[2], sun, zen, hor, glow, m)
        g = smooth(0.3, 0.97, fade)
        for q in range(3):
            air[q] += (m[q] - air[q]) * g
    if what == 4:                                                                      # the river: a dark mirror that is never still
        x, y = o[0] + t * d[0], o[1] + t * d[1]
        foot = max(0.4, px * t / max(0.03, -d[2]))
        out[:] = 0.0
        k = 3 if depth == 0 else 1
        for q in range(k):
            s = 7.0 * (q + 1) / k + foot * 0.6
            a = 0.10 * L[5] / (1 + foot / 60)
            r[0] = d[0] + a * (value_noise(x / s + 0.2 * L[0], y / s, 31 + q) - 0.5)
            r[1] = d[1] + a * (value_noise(x / s, y / s + 0.25 * L[0], 41 + q) - 0.5)
            r[2] = max(0.004, -d[2] + 2.4 * a * (value_noise(x / s - 0.2 * L[0], y / s + 0.1 * L[0], 51 + q) - 0.35))
            v = 1 / np.sqrt(r[0] ** 2 + r[1] ** 2 + r[2] ** 2)
            r *= v
            P[0], P[1], P[2] = x, y, 0.01
            mirror = depth == 0 and q == 0
            if not mirror:
                _air(r, o, sun, zen, hor, glow, light, high, high_z, m)
            f = 0.06 + 0.94 * (1 - r[2]) ** 5
            if mirror:
                W[8, :], W[9, :], W[10, 0] = P, r, f / k * (1 - fade)
                continue
            for w in range(3):
                out[w] += m[w] * f / k
        for w in range(3):
            out[w] = (out[w] + 0.10 * zen[w]) * (1 - fade) + air[w] * fade
        return t, ident
    foot = px * t
    # paint sees a slanted wall coarser than it is wide
    glass, polish = _paint(o, d, t, what, who, side, bn, foot * 1.0, b, sp, si, sc, bars, ave, pitch, L, floors, arcs, sun, light, dark, zen, hor, P, n, c, em)
    v = d[0] * n[0] + d[1] * n[1] + d[2] * n[2]
    if v > 0:
        n *= -1.0
        v = -v
    s = max(0.0, n[0] * sun[0] + n[1] * sun[1] + n[2] * sun[2])
    if s > 0 and light[0] > 0.02:
        for q in range(3):
            r[q] = P[q] + n[q] * 0.02
        a, w_, _1, _2 = _hit(r, sun, 3000.0, G, b, start, lst, top, sp, si, bars, skip, bn)
        if w_ > 0 and w_ != 4:
            s = 0.0
    open_ = 0.50 + 0.50 * smooth(-10.0, 80.0, P[2]) if L[4] <= 0 else 0.80 + 0.2 * smooth(0.0, 60.0, P[2])
    if what == 0 and L[4] <= 0:
        open_ = 0.6
    up = 0.62 + 0.38 * n[2]
    if n[2] < -0.5:
        open_ *= 0.55
    for q in range(3):
        out[q] = c[q] * (s * light[q] + dark[q] * open_ * up) + em[q]
    if L[1] > 0 and what != 0 and L[4] <= 0:                                           # the street's lamps from below
        g = L[1] * L[8] * 0.42 * np.exp(-max(0.0, P[2]) / 15.0) * (1 if n[2] < 0.5 else 0.2)
        out[0] += c[0] * g
        out[1] += c[1] * g * 0.68
        out[2] += c[2] * g * 0.36
    if glass > 0.01 or polish > 0.01:
        f = glass * (0.10 + 0.90 * (1 + v) ** 5) * (2.2 if what == 2 else 1.0) + polish * (0.75 + 0.25 * (1 + v) ** 3)
        f = min(0.92, f)
        for q in range(3):
            r[q] = d[q] - 2 * v * n[q]
        if what == 2:                                                                    # panels are never quite flat
            i, j = np.floor((P[0] + P[1]) / 3.04), np.floor(P[2] / STOREY)
            r[2] += 0.012 * (_hash(int(i), int(j), 8) - 0.5)
        if r[2] < 0.6 and depth == 0:
            for q in range(3):
                W[8, q], W[9, q] = P[q] + 0.02 * n[q], r[q]
            W[10, 0] = f * (1 - fade)
            m[:] = 0.0
        else:
            if r[2] < 0.02:
                r[2] = 0.02
            _air(r, P, sun, zen, hor, glow, light, high, high_z, m)
            if P[2] < 60 and depth == 1:
                m *= 0.5
        for q in range(3):
            out[q] = out[q] * (1 - 0.8 * f * (what == 2)) + m[q] * f
    for q in range(3):
        out[q] = out[q] * (1 - fade) + air[q] * fade
    return t, ident


@njit(cache=True, fastmath=True)
def _see(o, d, px, G, b, start, lst, top, sp, si, sc, bars, ave, pitch, L, floors, arcs, sun, zen, hor, haze, glow, light, dark, high, high_z, see, skip, out, W):
    """The light along a ray from the eye, with what stands in the first mirror it meets."""
    t, ident = _look(o, d, px, G, b, start, lst, top, sp, si, sc, bars, ave, pitch, L, floors, arcs, sun, zen, hor, haze, glow, light, dark, high, high_z, see, skip, 0, out, W)
    f = W[10, 0]
    if f > 0.002:
        o2, d2, m = W[11], W[12], W[13]
        o2[:], d2[:] = W[8], W[9]
        _look(o2, d2, px * 2.5, G, b, start, lst, top, sp, si, sc, bars, ave, pitch, L, floors, arcs, sun, zen, hor, haze, glow, light, dark, high, high_z, see, skip, 1, m, W)
        for q in range(3):
            out[q] += m[q] * f
    return t, ident


@njit(cache=True, parallel=True, fastmath=True)
def _render(img, far, w, h, eye, basis, sx, G, b, start, lst, top, sp, si, sc, bars, ave, pitch, L, floors, arcs, sun, zen, hor, haze, glow, light, dark, high, high_z, see, fine):
    px = 1.0 / sx
    ids = np.zeros((h, w), np.int64)
    skin = L[3]
    for pass_ in range(2):
        for j in prange(h):
            W, d, a, q_ = np.zeros((16, 3)), np.zeros(3), np.zeros(3), np.zeros(3)
            for i in range(w):
                n = 1
                if pass_:
                    e = ids[j, i]
                    edge = False
                    for dj, di in ((-1, 0), (1, 0), (0, -1), (0, 1)):
                        jj, ii = min(h - 1, max(0, j + dj)), min(w - 1, max(0, i + di))
                        if ids[jj, ii] != e:
                            edge = True
                    if not edge:
                        continue
                    n = fine
                s0 = s1 = s2 = 0.0
                for k in range(n):
                    fx, fy = (0.5, 0.5) if not pass_ else ((k + 0.5) / n, ((k * 5 + 2) % n + 0.5) / n)
                    u, v = (i + fx - w / 2) / sx, (h / 2 - j - fy) / sx
                    m = 0.0
                    for q in range(3):
                        d[q] = basis[2, q] + u * basis[0, q] + v * basis[1, q]
                        m += d[q] * d[q]
                    d /= np.sqrt(m)
                    if skin >= 1:
                        t, e = _see(eye, d, px, G, b, start, lst, top, sp, si, sc, bars, ave, pitch, L, floors, arcs, sun, zen, hor, haze, glow, light, dark, high, high_z, see, 0 if skin < 2 else 2, a, W)
                    else:
                        t, e = _see(eye, d, px, G, b, start, lst, top, sp, si, sc, bars, ave, pitch, L, floors, arcs, sun, zen, hor, haze, glow, light, dark, high, high_z, see, 1, a, W)
                        if skin > 0:
                            tt, ee = _see(eye, d, px, G, b, start, lst, top, sp, si, sc, bars, ave, pitch, L, floors, arcs, sun, zen, hor, haze, glow, light, dark, high, high_z, see, 0, q_, W)
                            a[:] = a * (1 - skin) + q_ * skin
                            e = e * 31 + ee
                    s0 += min(a[0], 6.0)
                    s1 += min(a[1], 6.0)
                    s2 += min(a[2], 6.0)
                    if not pass_:
                        ids[j, i] = e
                        far[j, i] = t
                img[j, i, 0], img[j, i, 1], img[j, i, 2] = s0 / n, s1 / n, s2 / n


def render(cam: Camera, w: int, h: int, sky: Sky, city: City, look: Look, fine: int = 6):
    img, far = np.zeros((h, w, 3), np.float32), np.zeros((h, w), np.float32)
    su, zen, hor, haze, glow, li, dark = sky.arrays()
    L = np.array([look.t, look.night, look.lit, look.skin, look.model, look.wind, 0, 0, look.streets], float)
    G = np.array([city.x0, city.y0, city.nx, city.ny, *look.river], float)
    _render(img, far, w, h, np.asarray(cam.eye, float), cam.basis(), (w / 2) / np.tan(np.radians(cam.fov) / 2), G, city.b, city.start, city.list, city.top, city.sp, city.si, city.sc, city.bars,
            city.avenues, float(city.pitch), L, np.asarray(look.floors, float), np.asarray(look.arcs, float).reshape(-1, 4), su, zen, hor, haze, glow, li, dark, float(sky.high), float(sky.high_z), float(sky.see), fine)
    return img, far


@njit(cache=True, fastmath=True)
def _sprites(img, far, eye, basis, sx, s, see):
    h, w = far.shape
    for k in range(s.shape[0]):
        x, y, z = s[k, 0] - eye[0], s[k, 1] - eye[1], s[k, 2] - eye[2]
        d = basis[2, 0] * x + basis[2, 1] * y + basis[2, 2] * z
        if d < 0.5:
            continue
        u = w / 2 + sx * (basis[0, 0] * x + basis[0, 1] * y + basis[0, 2] * z) / d
        v = h / 2 - sx * (basis[1, 0] * x + basis[1, 1] * y + basis[1, 2] * z) / d
        r = sx * s[k, 6] / d
        a = 1.0
        if r < 0.75:                                                                   # smaller than a pixel: as much light, spread over one
            a, r = (r / 0.75) ** 2, 0.75
        a *= np.exp(-(d / see) ** 1.25)
        R = 3 * r
        if u < -R or u > w + R or v < -R or v > h + R or R > 900:
            continue
        for j in range(max(0, int(v - R)), min(h - 1, int(v + R)) + 1):
            for i in range(max(0, int(u - R)), min(w - 1, int(u + R)) + 1):
                if far[j, i] < d - 0.8:
                    continue
                q = ((i + 0.5 - u) ** 2 + (j + 0.5 - v) ** 2) / (r * r)
                g = a * (np.exp(-1.6 * q) + 0.03 * np.exp(-0.32 * q)) if q < 9 else 0.0
                for c in range(3):
                    img[j, i, c] += s[k, 3 + c] * g


def lights(img, far, cam: Camera, sprites, see: float = 9000.0):
    """``sprites``: (x, y, z, red, green, blue, radius in metres)."""
    s = np.asarray(sprites, float).reshape(-1, 7)
    if len(s):
        h, w = far.shape
        _sprites(img, far, np.asarray(cam.eye, float), cam.basis(), (w / 2) / np.tan(np.radians(cam.fov) / 2), s, see)
    return img
