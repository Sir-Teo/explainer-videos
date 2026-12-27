"""The solid things of *Mars Climate Orbiter* (1999): the orbiter with its one wing, whole and coming apart, the Delta II rocket that sent it, one of the great
dishes that listened for it, and the rooms where people sat.  Metres.

The orbiter's own axes: its box is about the origin, z along the wing's length, y from the box towards the wing, x the way the dish looks; the main engine is at
-z.  Sizes are the press kit's (a box 2.1 by 1.6 by 2 metres, a wing 5.5 metres long in three panels, a dish of 1.3); the small gear is made up."""

from __future__ import annotations

from functools import lru_cache

import numpy as np

from explainer.lastten.apollo import ball, crumpled, dish, rod, sitting, turned
from explainer.lastten.render3d import Mesh, box, rotation, surface

GOLD, SILVER, WHITE, DARK, GREY, BLACK, BEIGE = (0.62, 0.36, 0.10), (0.62, 0.63, 0.66), (0.84, 0.84, 0.82), (0.05, 0.05, 0.06), (0.35, 0.36, 0.38), (0.018, 0.018, 0.022), (0.60, 0.56, 0.47)


def tiles(o, u, v, nu: int, nv: int, color, gap: float = 0.07, shine: float = 0.6) -> Mesh:
    """A sheet of small flat plates from ``o`` along ``u`` and ``v``; ``color(i, j)`` gives each its colour."""
    o, u, v = (np.asarray(q, float) for q in (o, u, v))
    n = np.cross(u, v)
    n /= np.linalg.norm(n)
    p, c, f = [], [], []
    for i in range(nu):
        for j in range(nv):
            a, b, d, e = (i + gap) / nu, (i + 1 - gap) / nu, (j + gap) / nv, (j + 1 - gap) / nv
            k = len(p)
            p += [o + a * u + d * v, o + b * u + d * v, o + b * u + e * v, o + a * u + e * v]
            c += [color(i, j)] * 4
            f += [[k, k + 1, k + 2], [k, k + 2, k + 3]]
    return Mesh(np.array(p), np.array(f), np.tile(n, (len(p), 1)), np.array(c, float), np.full(len(p), shine))


# ------------------------------------------------------------------------------------------------------------------ the orbiter
def panel(k: int) -> Mesh:
    """One of the wing's three panels (0 at the bottom), where it belongs: blue-black cells on the +x face, dark honeycomb behind."""
    rng = np.random.default_rng(40 + k)
    y0, wide, high = 1.05, 1.95, 1.78
    z0 = -2.75 + k * (high + 0.08)
    cells = 1.55
    out = [box((0.030, wide, high), (0, y0 + wide / 2, z0 + high / 2), (0.055, 0.055, 0.065), 0.25)]
    out.append(tiles((0.018, y0 + 0.05, z0 + 0.05), (0, cells, 0), (0, 0, high - 0.10), 14, 22, lambda i, j: np.array([0.018, 0.030, 0.085]) * rng.uniform(0.7, 1.5), 0.05, 0.85))
    out.append(box((0.012, wide - cells - 0.13, high - 0.08), (0.020, y0 + cells + 0.05 + (wide - cells) / 2, z0 + high / 2), (0.80, 0.80, 0.78), 0.1))      # the white flap that brakes in thin air
    for s in (0.25, 0.75):
        out.append(box((0.05, wide * 0.96, 0.05), (-0.035, y0 + wide / 2, z0 + s * high), (0.13, 0.12, 0.11), 0.2))
    out.append(tiles((-0.018, y0 + wide - 0.1, z0 + 0.08), (0, -(wide - 0.2), 0), (0, 0, high - 0.16), 5, 5, lambda i, j: np.array([0.075, 0.072, 0.075]) * rng.uniform(0.8, 1.25), 0.02, 0.4))
    return Mesh.join(*out)


@lru_cache(maxsize=1)
def bus() -> Mesh:
    """The box and what stands on it, without the wing."""
    k = []
    w, d = 0.80, 0.86
    for lo, hi, c, seed in ((-0.62, 0.34, (0.16, 0.15, 0.15), 5), (0.36, 1.05, (0.52, 0.53, 0.56), 9)):     # black blankets below, silver above
        faces = (([d, -w, lo], [d, w, lo], [d, w, hi], [d, -w, hi]), ([-d, w, lo], [-d, -w, lo], [-d, -w, hi], [-d, w, hi]), ([d, w, lo], [-d, w, lo], [-d, w, hi], [d, w, hi]), ([-d, -w, lo], [d, -w, lo], [d, -w, hi], [-d, -w, hi]))
        k += [crumpled(np.array(q), c, seed + j, 0.016, 0.7, 12) for j, q in enumerate(faces)]
    k.append(crumpled(np.array(([-d, -w, 1.05], [d, -w, 1.05], [d, w, 1.05], [-d, w, 1.05])), GOLD, 21, 0.014, 0.8, 11))
    k.append(crumpled(np.array(([-d, w, -0.62], [d, w, -0.62], [d, -w, -0.62], [-d, -w, -0.62])), GOLD, 22, 0.02, 0.8, 11))
    k.append(turned([(-1.05, 0.62), (-0.62, 0.74)], (0.30, 0.30, 0.31), 0.4, 32).moved(rotation(0, 90)))     # the ring it stood on
    for x, y in ((0.55, 0.0), (-0.55, 0.0), (0.0, -0.52)):                                                  # the tops of the tanks, in gold foil
        k.append(ball((x, y, -0.70), 0.40, GOLD, 0.8, 14))
    k.append(turned([(-1.62, 0.33), (-1.50, 0.27), (-1.30, 0.16), (-1.15, 0.075), (-1.05, 0.10)], (0.17, 0.15, 0.14), 0.35, 28).moved(rotation(0, 90)))
    k.append(turned([(-1.16, 0.07), (-1.60, 0.31)], (0.035, 0.03, 0.03), 0.1, 28).moved(rotation(0, 90)))
    for x in (-1, 1):                                                                                       # four clusters of thrusters at the lower corners
        for y in (-1, 1):
            at = np.array([x * (d + 0.10), y * (w + 0.06), -0.72])
            k += [rod(at, (x * (d - 0.06), y * (w - 0.06), -0.38 + dz), 0.022, GREY, 0.3, 6) for dz in (0.0, -0.20)]
            k += [box((0.16, 0.16, 0.18), at, (0.22, 0.22, 0.23), 0.3), rod(at, at + [0, 0, -0.24], 0.055, SILVER, 0.6), rod(at, at + [x * 0.17, 0, 0], 0.028, SILVER, 0.6)]
    # the dish, folded flat against the box
    k += [dish((d + 0.10, -0.10, 0.20), (1, 0, 0), 0.65, (0.72, 0.72, 0.73), 0.24), dish((d + 0.09, -0.10, 0.20), (1, 0, 0), 0.655, (0.40, 0.41, 0.44), 0.24)]
    k += [rod((d + 0.12, -0.10, 0.20), (d + 0.46, -0.10, 0.20), 0.045, WHITE)] + [rod((d + 0.25, -0.10 + 0.60 * np.cos(a), 0.20 + 0.60 * np.sin(a)), (d + 0.45, -0.10, 0.20), 0.010, GREY, 0.2, 5) for a in (0.5, 2.6, 4.7)]
    k += [box((0.30, 0.26, 0.40), (0.45, -0.45, 1.28), (0.70, 0.70, 0.68), 0.3), rod((0.60, -0.45, 1.34), (0.74, -0.45, 1.34), 0.085, BLACK, 0.5, 12)]            # the weather instrument
    k += [box((0.16, 0.20, 0.18), (0.50, 0.30, 1.16), (0.75, 0.62, 0.30), 0.5), rod((0.58, 0.30, 1.16), (0.66, 0.30, 1.16), 0.05, BLACK, 0.5, 12)]                   # the small camera
    k += [box((0.24, 0.24, 0.30), (-0.45, -0.30, 1.21), DARK, 0.3), rod((-0.45, -0.30, 1.36), (-0.45, -0.30, 1.56), 0.10, DARK, 0.3, 14)]                          # the camera that finds stars
    k += [rod((-0.30, 0.45, 1.05), (-0.30, 0.45, 1.62), 0.035, WHITE), rod((-0.30, 0.45, 1.62), (-0.30, 0.45, 1.66), 0.13, WHITE, 0.2, 14)]                         # the lesser antenna
    for z in (-0.30, 0.02, 0.60, 0.86):
        k.append(box((0.05, 1.63, 0.018), (d + 0.01, 0, z), (0.42, 0.40, 0.36), 0.2))
    return Mesh.join(*k)


def arm() -> Mesh:
    return Mesh.join(rod((0, 0.78, 0.05), (0, 1.12, 0.05), 0.07, (0.40, 0.40, 0.42), 0.4), box((0.16, 0.14, 0.34), (0, 0.86, 0.05), (0.30, 0.30, 0.32), 0.3), rod((0.02, 0.8, 0.55), (0.0, 1.10, 0.25), 0.022, GREY), rod((0.02, 0.8, -0.45), (0.0, 1.10, -0.15), 0.022, GREY))


@lru_cache(maxsize=16)
def wing(turn: int = 0) -> Mesh:
    """The wing on its joint, turned about its own arm by so many degrees."""
    m = Mesh.join(arm(), *[panel(q) for q in range(3)])
    a = np.radians(turn)
    r = np.array([[np.cos(a), 0, np.sin(a)], [0, 1, 0], [-np.sin(a), 0, np.cos(a)]])
    return m.moved(r)


@lru_cache(maxsize=16)
def orbiter(turn: int = 0) -> Mesh:
    return Mesh.join(bus(), wing(turn))


# -------------------------------------------------------------------------------------------------------------------- the rocket
@lru_cache(maxsize=1)
def delta() -> Mesh:
    """A Delta II of the small kind: four solid boosters, 38 metres to the tip, standing at z = 0."""
    teal, white = (0.055, 0.27, 0.27), (0.82, 0.82, 0.80)
    up = rotation(0, 90)

    def lathe(p, c, s=0.15, n=40):
        return turned(p, c, s, n).moved(up)
    k = [lathe([(1.2, 1.22), (3.4, 1.22), (15.2, 1.22), (23.0, 1.22)], teal), lathe([(23.0, 1.22), (26.0, 1.22)], white), lathe([(26.0, 1.22), (26.8, 1.46), (34.2, 1.46), (36.4, 0.95), (37.9, 0.30), (38.2, 0.02)], white, 0.25),
         lathe([(0.0, 0.62), (0.7, 0.42), (1.3, 0.35)], (0.13, 0.12, 0.12), 0.3)]
    for z in (6.0, 10.5, 15.2, 19.8):
        k.append(lathe([(z, 1.228), (z + 0.14, 1.228)], (0.035, 0.15, 0.15)))
    k.append(lathe([(23.0, 1.23), (23.35, 1.23)], (0.75, 0.75, 0.74)))
    for a in (45, 135, 225, 315):
        at = 1.78 * np.array([np.cos(np.radians(a)), np.sin(np.radians(a)), 0])
        k.append(lathe([(0.5, 0.30), (1.3, 0.51), (11.6, 0.51), (12.6, 0.30), (13.0, 0.03)], white).moved(None, at))
        k.append(lathe([(0.0, 0.38), (0.6, 0.22)], (0.15, 0.14, 0.13)).moved(None, at))
    return Mesh.join(*k)


@lru_cache(maxsize=1)
def gantry() -> Mesh:
    """The blue-grey tower beside it, and the table it stands on (the rocket's foot is at z = 0)."""
    c = (0.20, 0.27, 0.33)
    x0, w = -9.0, 3.0
    k = [box((16, 13, 5.0), (0, 0, -3.6), (0.42, 0.42, 0.40)), box((5, 4, 1.0), (0, 0, -0.6), (0.30, 0.30, 0.31))]
    for z in np.arange(0, 45, 5.0):
        k.append(box((2 * w, 2 * w, 0.22), (x0, 0, z), c))
        for y in (-w, w):
            k.append(rod((x0 - w, y, z), (x0 + w, y, z + 5), 0.11, c, 0.1, 5))
        for x in (-w, w):
            k.append(rod((x0 + x, -w, z), (x0 + x, w, z + 5), 0.11, c, 0.1, 5))
    for a in (-1, 1):
        for b in (-1, 1):
            k.append(rod((x0 + a * w, b * w, -4), (x0 + a * w, b * w, 45), 0.20, c, 0.1, 6))
    for z in (13, 25, 33):
        k.append(box((3.6, 1.0, 0.9), (-4.3, 0, z), (0.45, 0.22, 0.10)))
    for x in (-34, 34):
        for y in (-34, 34):
            k.append(rod((x, y, -6), (x * 0.96, y * 0.96, 52), 0.28, (0.40, 0.41, 0.42), 0.1, 6))              # lightning masts
    return Mesh.join(*k)


# --------------------------------------------------------------------------------------------------------------------- the dish
@lru_cache(maxsize=24)
def antenna(up: int = 35) -> Mesh:
    """One of the Deep Space Network's largest dishes, 70 metres across, looking along +x and ``up`` degrees above the ground."""
    w, g = (0.80, 0.80, 0.78), (0.55, 0.56, 0.57)
    R, f = 35.0, 27.0
    r, a = np.meshgrid(np.linspace(0.3, R, 26), np.linspace(0, 2 * np.pi, 73), indexing="ij")
    p = np.stack([r * r / (4 * f), r * np.cos(a), r * np.sin(a)], -1)
    face = surface(p, w, 0.12)
    tone = np.random.default_rng(3).uniform(0.93, 1.03, 26 * 73)[:, None]
    face.c = face.c * tone
    back = surface(p - [0.35, 0, 0], g, 0.1)
    k = [face, back, turned([(12.0, 1.6), (17.5, 3.4), (18.0, 3.4), (18.2, 0.1)], w, 0.2, 24), turned([(24.6, 0.1), (24.9, 3.2), (25.3, 3.8)], w, 0.2, 24)]
    k.append(turned([(0.0, 4.2), (13.0, 2.2)], w, 0.1, 20))
    for q in (45, 135, 225, 315):
        d = np.array([0, np.cos(np.radians(q)), np.sin(np.radians(q))])
        k += [rod([5.0, *(22.0 * d[1:])], [25.0, *(3.4 * d[1:])], 0.42, w, 0.1, 6), rod([3.2, *(18.0 * d[1:])], [18.0, *(3.0 * d[1:])], 0.20, w, 0.1, 6)]
    for q in range(24):                                                     # the ribs behind
        d = np.array([0, np.cos(q * np.pi / 12), np.sin(q * np.pi / 12)])
        for u, v in ((6, 20), (20, 34)):
            k.append(rod(np.array([u * u / (4 * f) - 3.8 - 2.6 * (1 - u / 34), 0, 0]) + u * d, np.array([v * v / (4 * f) - 0.5 - 3.4 * (1 - v / 34), 0, 0]) + v * d, 0.22, g, 0.1, 5))
        k.append(rod(np.array([19 * 19 / (4 * f) - 0.4, 0, 0]) + 19 * d, np.array([-6.0, 0, 0]) + 7 * d, 0.2, g, 0.1, 5))
    for u in (13, 20, 28, 35):
        a = np.linspace(0, 2 * np.pi, 49)
        x = u * u / (4 * f) - 0.6 - 2.6 * (1 - u / 35)
        k.append(surface(np.stack([np.stack([np.full_like(a, x + dx), (u + dr) * np.cos(a), (u + dr) * np.sin(a)], -1) for dx, dr in ((0, 0), (-0.45, 0.2))]), g, 0.1))
    k.append(box((9, 12, 9), (-9.5, 0, 0), g))
    head = Mesh.join(*k).moved(rotation(0, up), (0, 0, 43.0))
    foot = [turned([(0, 13), (10.5, 13)], (0.62, 0.61, 0.58), 0.05, 40).moved(rotation(0, 90)), box((24, 24, 1.6), (0, 0, 11.3), g), box((13, 17, 9), (-5.0, 0, 16.5), w)]
    for s in (-1, 1):
        for x in (-10.5, 9.5):
            foot += [rod((x, 10.5 * s, 12), (-2.5, 8.5 * s, 43), 0.95, w, 0.1, 8)]
        foot += [rod((-10.5, 10.5 * s, 12), (-6, 9.4 * s, 28), 0.5, w, 0.1, 6), rod((-6.6, 9.6 * s, 27), (4.6, 9.6 * s, 26), 0.5, w, 0.1, 6), box((5, 2.6, 5), (-2.5, 9.0 * s, 43), g)]
    foot += [rod((-10.5, -10.5, 12), (-10.5, 10.5, 26), 0.4, w, 0.1, 6), rod((-10.5, 10.5, 12), (-10.5, -10.5, 26), 0.4, w, 0.1, 6), box((9, 6, 4), (22, -16, 2), (0.62, 0.60, 0.55)), box((14, 8, 4.5), (-30, 24, 2.2), (0.60, 0.58, 0.54))]
    return Mesh.join(head, *foot)


# ---------------------------------------------------------------------------------------------------------------------- the rooms
def monitor(picture: np.ndarray, big: float = 1.0) -> Mesh:
    """A deep beige monitor of the nineties on a desk (its foot at the origin), its glass towards -x; ``picture`` glows."""
    w, h = 0.44 * big, 0.36 * big
    z = 0.09 + h / 2
    k = [box((0.05, w, h), (0, 0, z), BEIGE, 0.1), box((0.30, w * 0.80, h * 0.78), (0.17, 0, z), tuple(0.9 * np.array(BEIGE)), 0.05), box((0.24, 0.26, 0.05), (0.08, 0, 0.03), tuple(0.85 * np.array(BEIGE)), 0.05), rod((0.08, 0, 0.04), (0.08, 0, 0.12), 0.05, BEIGE)]
    a, b = picture.shape[:2]
    u, v = np.meshgrid(np.linspace(0.42, -0.42, a), np.linspace(0.43, -0.43, b), indexing="ij")
    bulge = 0.010 * (1 - (2 * u) ** 2) * (1 - (2 * v) ** 2)
    m = surface(np.stack([-0.027 - bulge, w * v, z + h * u], -1), (0, 0, 0), 0.10)
    m.c[:] = 1 + picture.reshape(-1, 3)
    k.append(m)
    return Mesh.join(*k)


def glow(kind: str, seed: int = 0, bad: float = 0.0) -> np.ndarray:
    """What a screen shows: ``dots`` (points round a line, as tracking data look), ``list`` (columns of figures), ``globe`` (a planet and a path), ``code``."""
    rng = np.random.default_rng(seed)
    h, w = 66, 80
    y, x = np.mgrid[0:h, 0:w]
    p = np.zeros((h, w, 3)) + (0.03, 0.04, 0.06)
    if kind == "dots":
        p[(y % 12 == 5) | (x % 14 == 6)] = (0.07, 0.10, 0.12)
        p[h // 2] = (0.25, 0.32, 0.35)
        for k in range(150):
            q = rng.random()
            b = h / 2 + rng.normal(0, 3.2) - bad * 24 * q ** 2
            i, j = int(np.clip(b, 1, h - 2)), int(4 + q * (w - 9))
            p[i, j] = (0.4, 1.4, 0.6) if bad < 0.3 or q < 0.6 else (1.6, 0.5, 0.35)
    elif kind in ("list", "code"):
        c = np.array((0.75, 0.95, 1.1) if kind == "list" else (0.4, 1.2, 0.5))
        for r in range(3, h - 3, 4):
            j = 4 + (0 if kind == "list" else 4 * int(rng.integers(0, 4)))
            while j < w - 8:
                n = int(rng.integers(3, 9))
                if rng.random() < (0.9 if kind == "list" else 0.75):
                    p[r: r + 2, j: j + n] = c * rng.uniform(0.45, 0.95, (1, min(n, w - j), 1))
                j += n + 2
                if kind == "code" and rng.random() < 0.18:
                    break
    else:
        d = np.hypot(y - h * 0.62, x - w * 0.5)
        p[d < 19] = (0.75, 0.30, 0.12)
        p[(d < 19) & (x > w * 0.5 + 6)] = (0.22, 0.08, 0.04)
        q = np.abs(np.hypot(y - h * 0.62, x - w * 0.5) - 24 - 0.012 * (x - w * 0.5) ** 2) < 0.9
        p[q & (y < h * 0.6)] = (1.1, 1.1, 0.9)
    return p


def desk(seed: int = 0, kinds=("dots", "list"), bad: float = 0.0, big: float = 1.0) -> Mesh:
    """A table with two screens, a keyboard and paper, for somebody at -x."""
    rng = np.random.default_rng(700 + seed)
    top = (0.34, 0.27, 0.20)
    k = [box((0.80, 1.60, 0.04), (0.40, 0, 0.73), top, 0.15), box((0.05, 1.56, 0.70), (0.76, 0, 0.36), (0.23, 0.22, 0.21)), box((0.76, 0.04, 0.71), (0.40, -0.77, 0.355), (0.23, 0.22, 0.21)), box((0.76, 0.04, 0.71), (0.40, 0.77, 0.355), (0.23, 0.22, 0.21))]
    for q, kind in enumerate(kinds):
        y = 0.0 if len(kinds) == 1 else (0.30 if q == 0 else -0.30)
        k.append(monitor(glow(kind, 10 * seed + q, bad), big).moved(rotation(-9 * np.sign(y)), (0.44, y, 0.75)))
    k += [box((0.16, 0.42, 0.022), (0.13, 0.05, 0.765), BEIGE, 0.05), tiles((0.065, -0.14, 0.7775), (0.13, 0, 0), (0, 0.38, 0), 4, 14, lambda i, j: np.array((0.72, 0.69, 0.60)), 0.1, 0.05)]
    for q in range(3):
        k.append(box((0.21, 0.29, 0.004 + 0.012 * rng.random()), (0.18 + 0.1 * rng.random(), -0.52 + 0.06 * q, 0.755 + 0.006 * q), (0.86, 0.85, 0.80)).moved(rotation(float(rng.uniform(-4, 4)))))
    c = np.array((0.16 + 0.1 * rng.random(), 0.56, 0.75))
    k += [rod(c, c + [0, 0, 0.095], 0.040, [(0.75, 0.75, 0.72), (0.12, 0.22, 0.45), (0.55, 0.12, 0.10)][int(rng.integers(3))], 0.3, 14)]
    return Mesh.join(*k)


@lru_cache(maxsize=4)
def office(bad: float = 0.0, rows: int = 3, across: int = 4) -> Mesh:
    """A plain room of desks with screens, all facing a wall with one large picture on it."""
    k = [box((14, 11, 0.1), (4.0, 0, -0.05), (0.10, 0.105, 0.12)), box((0.15, 11, 3.2), (9.6, 0, 1.6), (0.33, 0.32, 0.30))]
    for s in (-1, 1):
        k.append(box((14, 0.15, 3.2), (4.0, 5.4 * s, 1.6), (0.31, 0.30, 0.28)))
    k.append(box((14, 11, 0.1), (4.0, 0, 3.15), (0.34, 0.34, 0.33)))
    for x in (0.4, 3.2, 6.0, 8.2):
        for y in (-3.3, 0, 3.3):
            k.append(box((0.6, 1.2, 0.03), (x, y, 3.09), (1.25, 1.24, 1.15)))
    kinds = (("dots", "list"), ("list", "globe"), ("list", "code"), ("dots", "globe"))
    for r in range(rows):
        for q in range(across):
            k.append(desk(10 * r + q, kinds[(r + q) % 4], bad).moved(None, (2.6 * r + 0.35, (q - (across - 1) / 2) * 2.15, 0)))
    return Mesh.join(*k)


def picture(y0, y1, z0, z1, p: np.ndarray, x: float) -> Mesh:
    h, w = p.shape[:2]
    u, v = np.meshgrid(np.linspace(z1, z0, h), np.linspace(y0, y1, w), indexing="ij")
    m = surface(np.stack([np.full_like(u, x), v, u], -1), (0, 0, 0), 0.0)
    m.c[:] = 1 + p.reshape(-1, 3)
    return m


@lru_cache(maxsize=32)
def person(seed: int, lean: float = 0.1, look: float = 0.0, up: bool = False) -> Mesh:
    """Somebody at a desk, in the clothes of 1999: the figures of the control room in Houston, without the headsets' ties and white shirts."""
    m = sitting(seed, lean, look, up)
    rng = np.random.default_rng(seed)
    shirt = np.array([(0.16, 0.24, 0.42), (0.45, 0.16, 0.14), (0.20, 0.33, 0.24), (0.66, 0.66, 0.62), (0.40, 0.34, 0.24), (0.28, 0.27, 0.34)][int(rng.integers(6))])
    was = m.c
    white = (was.min(1) > 0.55) & (np.ptp(was, 1) < 0.20)
    return Mesh(m.v, m.f, m.n, np.where(white[:, None], shirt, was), m.s, m.o, m.m)
