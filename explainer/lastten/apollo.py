"""Apollo 13's ships as solid things: Odyssey (the command module), the service module whole and with a wall gone, Aquarius (the lander), the rocket on its pad,
parachutes; and the control room in Houston.

Metres.  The two ships docked lie along x: the nozzle of the service module's engine points to -x, Odyssey's nose and then Aquarius to +x; x = 0 is where the
command and the service module meet.  z is up as Odyssey's crew sit.  Sizes are the real ones to a hand's breadth (the Board's report, NASA's drawings); the
small gear on the walls is made up."""

from __future__ import annotations

from functools import lru_cache

import numpy as np

from explainer.lastten.render3d import Mesh, Sky, box, rotation, surface

SUNLIT = Sky(sun=(0.5, -0.7, 0.5), zenith=(0.004, 0.005, 0.008), horizon=(0.004, 0.005, 0.008), haze=(0, 0, 0), glow=(1.0, 0.97, 0.9), light=(1.75, 1.68, 1.55), shade=(0.030, 0.034, 0.045), see=1e12)
SILVER, WHITE, DARK, GREY, FOIL, AMBER, BLACK = (0.62, 0.64, 0.67), (0.80, 0.80, 0.78), (0.045, 0.047, 0.052), (0.34, 0.35, 0.37), (0.55, 0.36, 0.13), (0.42, 0.25, 0.08), (0.018, 0.018, 0.02)
R = 1.955                                           # half of 12 feet 10 inches
LONG = 4.0                                          # the drum of the service module, without the nozzle


def space(sun, light: float = 1.0, earth: float = 0.0) -> Sky:
    """Sunlight and nothing else; ``earth``: how much blue light a near planet throws back."""
    s = SUNLIT
    return Sky(sun=tuple(sun), zenith=s.zenith, horizon=tuple(np.array(s.horizon) + earth * np.array([0.02, 0.05, 0.10])), haze=s.haze, glow=s.glow, light=tuple(light * np.array(s.light)), shade=tuple(np.array(s.shade) + earth * np.array([0.03, 0.06, 0.12])), see=s.see)


def turned(profile, color, shine=0.2, n: int = 64, a0: float = 0.0, a1: float = 360.0, crease: float = 0.0) -> Mesh:
    """A solid of revolution round x from (x, radius) pairs, with an edge at every pair; angles from y towards z."""
    a = np.radians(np.linspace(a0, a1, n + 1))
    out = []
    for (x0, r0), (x1, r1) in zip(profile[:-1], profile[1:]):
        p = np.stack([np.stack([np.full_like(a, x), r * np.cos(a), r * np.sin(a)], -1) for x, r in ((x0, r0), (x1, r1))])
        out.append(surface(p, color, shine))
    return Mesh.join(*out)


def rod(a, b, r: float, color, shine: float = 0.2, n: int = 8) -> Mesh:
    a, b = np.asarray(a, float), np.asarray(b, float)
    f = (b - a) / np.linalg.norm(b - a)
    u = np.cross(f, [0, 0, 1.0] if abs(f[2]) < 0.9 else [1.0, 0, 0])
    u /= np.linalg.norm(u)
    v = np.cross(f, u)
    q = np.linspace(0, 2 * np.pi, n + 1)
    ring = np.cos(q)[:, None] * u + np.sin(q)[:, None] * v
    return surface(np.stack([a + r * ring, b + r * ring]), color, shine)


def ball(at, r, color, shine: float = 0.3, n: int = 20) -> Mesh:
    a, b = np.meshgrid(np.linspace(0.001, np.pi - 0.001, n), np.linspace(0, 2 * np.pi, 2 * n), indexing="ij")
    p = np.stack([np.sin(a) * np.cos(b), np.sin(a) * np.sin(b), np.cos(a)], -1) * r + np.asarray(at, float)
    return surface(p, color, shine)


def dish(at, way, r: float, color=WHITE, deep: float = 0.28) -> Mesh:
    way = np.asarray(way, float) / np.linalg.norm(way)
    a, b = np.meshgrid(np.linspace(0.02, 1, 7), np.linspace(0, 2 * np.pi, 25), indexing="ij")
    u = np.cross(way, [0, 0, 1.0] if abs(way[2]) < 0.9 else [1.0, 0, 0])
    u /= np.linalg.norm(u)
    v = np.cross(way, u)
    p = np.asarray(at, float) + r * a[..., None] * (np.cos(b)[..., None] * u + np.sin(b)[..., None] * v) + (deep * r * a ** 2)[..., None] * way
    return surface(p, color, 0.1)


def around(m: Mesh, deg: float) -> Mesh:
    """Turn a thing round x."""
    a = np.radians(deg)
    return m.moved(np.array([[1, 0, 0], [0, np.cos(a), -np.sin(a)], [0, np.sin(a), np.cos(a)]]))


def crumpled(p: np.ndarray, color, seed: int, much: float = 0.03, shine: float = 0.75, cuts: int = 14) -> Mesh:
    """Foil laid over a flat four-cornered face ``p`` (4, 3): many small facets, no two alike."""
    rng = np.random.default_rng(seed)
    p = np.asarray(p, float)
    long = max(np.linalg.norm(p[1] - p[0]), np.linalg.norm(p[2] - p[1]))
    n = max(3, int(cuts * long / 2))
    s, t = np.meshgrid(np.linspace(0, 1, n + 1), np.linspace(0, 1, n + 1), indexing="ij")
    g = ((1 - s) * (1 - t))[..., None] * p[0] + (s * (1 - t))[..., None] * p[1] + (s * t)[..., None] * p[2] + ((1 - s) * t)[..., None] * p[3]
    nrm = np.cross(p[1] - p[0], p[3] - p[0])
    nrm /= np.linalg.norm(nrm)
    d = rng.normal(0, much, (n + 1, n + 1))
    d[0] = d[-1] = d[:, 0] = d[:, -1] = 0
    g = g + d[..., None] * nrm
    v, f, nn, c = [], [], [], []
    base = np.asarray(color, float)
    for i in range(n):
        for j in range(n):
            for q in ((g[i, j], g[i + 1, j], g[i + 1, j + 1]), (g[i, j], g[i + 1, j + 1], g[i, j + 1])):
                m = np.cross(q[1] - q[0], q[2] - q[0])
                m = m / (np.linalg.norm(m) + 1e-9)
                k = len(v)
                v += list(q)
                nn += [m] * 3
                c += [base * rng.uniform(0.75, 1.2)] * 3
                f.append([k, k + 1, k + 2])
    return Mesh(np.array(v), np.array(f), np.array(nn), np.array(c), np.full(len(v), shine))


# --------------------------------------------------------------------------------------------------------------- Odyssey
@lru_cache(maxsize=4)
def capsule(burnt: bool = False, nose: bool = True) -> Mesh:
    """The command module: a cone eleven feet high in strips of silver film, five windows, a hatch, and the probe's collar at its point."""
    skin = (0.17, 0.11, 0.07) if burnt else SILVER
    k = [turned([(0.0, 1.70), (0.10, R), (0.34, R - 0.02)], (0.10, 0.075, 0.055) if burnt else (0.45, 0.42, 0.38), 0.15)]
    x0, r0, x1, r1 = 0.34, R - 0.02, 2.75, 0.62
    k.append(turned([(x0, r0), (x1, r1), (3.02, 0.46), (3.23, 0.44)], skin, 0.12 if burnt else 0.55))
    if burnt:
        k.append(turned([(-0.32, 0.02), (-0.24, 0.9), (0.0, 1.70)], (0.06, 0.045, 0.035), 0.05))
    slope = (r0 - r1) / (x1 - x0)
    lean = np.array([slope, 1.0]) / np.hypot(slope, 1)                      # outwards from the cone: along x, along the radius

    def patch(at_deg, x, wide, high, color, shine, up=0.012, n=6):
        """A curved plate on the cone: ``wide`` degrees round, ``high`` metres along."""
        a = np.radians(np.linspace(at_deg - wide / 2, at_deg + wide / 2, n + 1))
        g = []
        for xx in (x - high / 2, x + high / 2):
            r = r0 - (xx - x0) * slope + up * lean[1]
            g.append(np.stack([np.full_like(a, xx + up * lean[0]), r * np.cos(a), r * np.sin(a)], -1))
        return surface(np.stack(g), color, shine)
    if not burnt:
        for q in range(0, 360, 24):                                       # the seams of the film
            k.append(patch(q, 1.55, 0.5, 2.3, (0.36, 0.37, 0.40), 0.3, 0.004, 1))
    for q, x, wide, high in ((90, 1.30, 15, 0.42), (58, 1.42, 17, 0.34), (122, 1.42, 17, 0.34), (24, 1.05, 11, 0.36), (156, 1.05, 11, 0.36)):
        k.append(patch(q, x, wide + 5, high + 0.12, (0.10, 0.10, 0.11), 0.15, 0.010))
        k.append(patch(q, x, wide, high, (0.012, 0.015, 0.022), 0.95, 0.016))
    k.append(patch(90, 1.22, 34, 0.95, tuple(0.82 * np.array(skin)), 0.35, 0.007))
    for q in (45, 135, 225, 315):                                          # the little thrusters
        k.append(patch(q, 2.45, 9, 0.12, BLACK, 0.1, 0.012))
        k.append(patch(q + 6, 0.55, 3, 0.10, BLACK, 0.1, 0.012))
    if nose:
        k.append(turned([(3.0, 0.40), (3.32, 0.36), (3.34, 0.0)], GREY, 0.3, 32))
    return Mesh.join(*k)


GAP = (62.0, 122.0)                                 # where the missing wall is, in degrees from y towards z: a sixth of the way round


@lru_cache(maxsize=8)
def drum(open_: bool = False) -> Mesh:
    """The service module: a drum with radiators, four sets of thrusters, the great nozzle and the four dishes; ``open_``: with its wall gone."""
    x0, x1 = -LONG, -0.02
    k = []
    a0, a1 = (GAP[1], GAP[0] + 360) if open_ else (0.0, 360.0)
    k.append(turned([(x0, R), (x1, R)], SILVER, 0.42, 72, a0, a1))
    k.append(turned([(x0, 0.2), (x0, R)], (0.30, 0.29, 0.28), 0.1, 72))
    k.append(turned([(x1, R), (x1 + 0.01, 0.1)], (0.20, 0.20, 0.21), 0.1, 72))
    for s in ((x0, x0 + 0.09), (-0.80, -0.72), (x1 - 0.06, x1)):
        k.append(turned([(s[0], R + 0.006), (s[1], R + 0.006)], WHITE, 0.15, 72, a0, a1))

    def plate(deg, wide, x, long, color, shine, up=0.012):
        a = np.radians(np.linspace(deg - wide / 2, deg + wide / 2, 9))
        return surface(np.stack([np.stack([np.full_like(a, q), (R + up) * np.cos(a), (R + up) * np.sin(a)], -1) for q in (x - long / 2, x + long / 2)]), color, shine)
    for deg in (0, 180):                                                   # the white radiators
        k.append(plate(deg, 78, -2.55, 2.5, WHITE, 0.12))
        for q in np.linspace(-1.15, 1.15, 9):
            k.append(plate(deg, 78, -2.55 + q, 0.02, (0.62, 0.62, 0.60), 0.1, 0.016))
    for deg in range(20, 380, 45):
        if not (open_ and GAP[0] - 24 < deg % 360 < GAP[1] + 24):
            k.append(plate(deg, 34, -0.42, 0.55, (0.72, 0.72, 0.71), 0.12))
    for deg in range(0, 360, 60):                                          # the seams between its six sectors
        d = deg + GAP[1] % 60
        if not (open_ and GAP[0] + 1 < d % 360 < GAP[1] - 1):
            k.append(plate(d, 0.8, -2.0, 3.9, (0.30, 0.31, 0.33), 0.2))
    for deg in (45, 135, 225, 315):                                       # four thrusters in a cross, four times
        q = [box((0.86, 0.10, 0.52), (-1.10, R + 0.04, 0), (0.70, 0.70, 0.70), 0.2)]
        for d in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            c = np.array([-1.10 + 0.17 * d[0], R + 0.20, 0.17 * d[1]])
            e = c + np.array([0.24 * d[0], 0.05, 0.24 * d[1]])
            q.append(_cone(c, e, 0.03, 0.10, (0.16, 0.15, 0.15)))
        k.append(around(Mesh.join(*q), deg if not (open_ and GAP[0] < deg < GAP[1]) else deg))
    bell = [(-LONG, 0.42), (-LONG - 0.25, 0.36)] + [(-LONG - 0.25 - 2.7 * u, 0.34 + 0.86 * u ** 0.62) for u in np.linspace(0.02, 1, 10)]
    k.append(turned(bell, (0.22, 0.21, 0.21), 0.35, 48))
    k.append(turned([(-LONG - 0.03, 1.15), (-LONG - 0.26, 0.55)], (0.5, 0.32, 0.12), 0.5, 48))
    arm = np.array([-LONG + 0.05, R * np.cos(np.radians(30)), R * np.sin(np.radians(30))])
    end = np.array([-LONG - 0.35, 3.15 * np.cos(np.radians(30)), 3.15 * np.sin(np.radians(30))])
    k.append(rod(arm, end, 0.05, WHITE))
    for a, b in ((1, 1), (1, -1), (-1, 1), (-1, -1)):
        c = end + np.array([0.0, 0.36 * a, 0.36 * b])
        k.append(dish(c, (-1, 0.15, 0.1), 0.38))
        k.append(rod(c, c + np.array([-0.30, 0.04, 0.03]), 0.025, GREY))
    k.append(turned([(-0.03, R * 0.9), (0.02, 1.6)], BLACK, 0.1, 48))
    if open_:
        k.append(_bay())
    return Mesh.join(*k)


def _cone(a, b, r0, r1, color, n=12):
    a, b = np.asarray(a, float), np.asarray(b, float)
    f = (b - a) / np.linalg.norm(b - a)
    u = np.cross(f, [0, 0, 1.0] if abs(f[2]) < 0.9 else [1.0, 0, 0])
    u /= np.linalg.norm(u)
    v = np.cross(f, u)
    q = np.linspace(0, 2 * np.pi, n + 1)
    ring = np.cos(q)[:, None] * u + np.sin(q)[:, None] * v
    return surface(np.stack([a + r0 * ring, b + r1 * ring]), color, 0.3)


def _bay() -> Mesh:
    """What the missing wall used to cover: three shelves with the fuel cells, the place of the oxygen tanks, the hydrogen tanks, and torn foil."""
    rng = np.random.default_rng(13)
    mid = np.radians(sum(GAP) / 2)
    out, side = np.array([0, np.cos(mid), np.sin(mid)]), np.array([0, -np.sin(mid), np.cos(mid)])
    P = lambda x, r, s: np.array([x, 0, 0]) + r * out + s * side
    k = []
    half = np.radians((GAP[1] - GAP[0]) / 2)
    for s in (-1, 1):                                                     # the two beams at the sides, and the back
        e = np.cos(half) * out + s * np.sin(half) * side
        k.append(crumpled([[-LONG + 0.03, *(0.55 * e)[1:]], [-0.05, *(0.55 * e)[1:]], [-0.05, *(R * e)[1:]], [-LONG + 0.03, *(R * e)[1:]]], (0.28, 0.27, 0.27), 5 + s, 0.012, 0.35, 8))
    k.append(crumpled([P(-LONG, 0.62, -0.4), P(-0.05, 0.62, -0.4), P(-0.05, 0.62, 0.4), P(-LONG, 0.62, 0.4)], (0.10, 0.09, 0.08), 9, 0.03, 0.4, 14))
    for x in (-0.95, -2.10, -3.10):
        k.append(crumpled([P(x, 0.6, -0.36), P(x, R - 0.06, -0.92), P(x, R - 0.06, 0.92), P(x, 0.6, 0.36)], (0.42, 0.42, 0.42), int(-10 * x), 0.006, 0.3, 6))
        k.append(rod(P(x, R - 0.05, -0.95), P(x, R - 0.05, 0.95), 0.03, (0.5, 0.5, 0.5)))
    for s in (-0.50, 0.0, 0.50):                                          # fuel cells: tall cans
        k.append(_can(P(-0.92, 1.45, s), P(-0.12, 1.45, s), 0.225, (0.66, 0.66, 0.62)))
        k.append(_can(P(-0.14, 1.45, s), P(-0.08, 1.45, s), 0.12, (0.3, 0.3, 0.3)))
    k.append(ball(P(-1.72, 1.30, 0.48), 0.33, (0.70, 0.66, 0.60), 0.5))   # oxygen tank number one, still there
    for q in range(26):                                                   # where number two was: a dark hole and shreds
        a = P(-1.75 + rng.normal(0, 0.28), 1.25 + rng.normal(0, 0.22), -0.40 + rng.normal(0, 0.25))
        d = rng.normal(0, 1, (3, 3)) * 0.13 + 0.16 * out
        tri = np.array([a + d[0], a + d[1], a + d[2], a + 0.5 * (d[0] + d[2])])
        k.append(crumpled(tri[[0, 1, 2, 3]], [(0.62, 0.40, 0.12), (0.7, 0.7, 0.7), (0.05, 0.05, 0.05)][q % 3], 100 + q, 0.02, 0.6, 12))
    for x, s in ((-2.62, 0.0), (-3.58, 0.0)):
        k.append(ball(P(x, 1.28, s), 0.39, (0.66, 0.50, 0.26), 0.55))
    for q in range(16):
        x, s = rng.uniform(-3.6, -0.5), rng.uniform(-0.8, 0.8)
        k.append(rod(P(x, 1.0, s), P(x + rng.normal(0, 0.5), 1.75, s + rng.normal(0, 0.3)), 0.016, (0.55, 0.52, 0.45), 0.3, 5))
    return Mesh.join(*k)


def _can(a, b, r, color):
    f = np.asarray(b) - np.asarray(a)
    side = _cone(a, b, r, r, color, 20)
    top = _cone(b, np.asarray(b) + 0.02 * f, r, 0.01, color, 20)
    bottom = _cone(np.asarray(a), np.asarray(a) - 0.02 * f, r, 0.01, color, 20)
    return Mesh.join(side, top, bottom)


@lru_cache(maxsize=1)
def wall() -> Mesh:
    """The wall that went, about its own middle, lying in the x-y plane, bowed up."""
    half = np.radians((GAP[1] - GAP[0]) / 2)
    a = np.linspace(-half, half, 15)
    x = np.linspace(-LONG / 2, LONG / 2, 12)
    rng = np.random.default_rng(4)
    g = np.stack([np.stack([np.full_like(a, q), R * np.sin(a), R * (np.cos(a) - 0.92)], -1) for q in x])
    g[..., 2] += rng.normal(0, 0.015, g.shape[:2]) + 0.12 * np.sin(x * 1.1 + 0.4)[:, None] * np.sin(3 * a)[None]
    m = surface(g, SILVER, 0.4)
    inner = surface(g - np.array([0, 0, 0.03]), (0.42, 0.33, 0.16), 0.3, flip=True)
    return Mesh.join(m, inner)


# --------------------------------------------------------------------------------------------------------------- Aquarius
@lru_cache(maxsize=2)
def lander(legs: bool = True) -> Mesh:
    """The lunar module, its roof (where Odyssey docks) at x = 0 and its feet towards +x; about seven metres long."""
    k = []
    grey, pale, dark = (0.40, 0.41, 0.43), (0.66, 0.66, 0.66), (0.055, 0.055, 0.06)
    P = lambda x, y, z: (x, y, z)

    def prism(x0, x1, p0, p1, color, seed, much=0.004, shine=0.35, foil=False):
        """A body between two outlines, face by face."""
        n = len(p0)
        for q in range(n):
            a, b = q, (q + 1) % n
            col = color[q % len(color)] if isinstance(color, list) else color
            k.append(crumpled([P(x0, *p0[a]), P(x1, *p1[a]), P(x1, *p1[b]), P(x0, *p0[b])], col, seed + q, 0.020 if foil else much, 0.85 if foil else shine, 30 if foil else 9))
        for x, p in ((x0, p0), (x1, p1)):
            c = np.mean(p, 0)
            for q in range(n):
                a, b = p[q], p[(q + 1) % n]
                k.append(crumpled([P(x, *c), P(x, *a), P(x, *(0.5 * (np.array(a) + b))), P(x, *b)], color[0] if isinstance(color, list) else color, seed + 40 + q, much, shine, 4))
    # the ascent stage: a drum for two, its front turned to +z, tanks on both sides, a box behind
    k.append(turned([(0.0, 0.42), (0.42, 0.42), (0.44, 0.85)], pale, 0.25, 28))
    oct_ = lambda r, sy=1.0, sz=1.0, oy=0, oz=0: [(sy * r * np.cos(a) + oy, sz * r * np.sin(a) + oz) for a in np.radians(np.arange(22.5, 360, 45))]
    prism(0.50, 2.55, oct_(1.18, 1.0, 1.1, 0, 0.35), oct_(1.22, 1.0, 1.15, 0, 0.35), [grey, pale, grey, dark, pale, grey, dark, grey], 11)
    prism(0.75, 2.35, [(-1.95, -0.45), (-1.95, 0.5), (-1.1, 0.95), (-1.1, -0.75)], [(-1.95, -0.6), (-1.95, 0.6), (-1.1, 1.0), (-1.1, -0.9)], [pale, dark, grey, pale], 31)
    prism(0.75, 2.35, [(1.1, -0.75), (1.1, 0.95), (2.05, 0.5), (2.05, -0.45)], [(1.1, -0.9), (1.1, 1.0), (2.05, 0.6), (2.05, -0.6)], [pale, grey, dark, pale], 51)
    prism(0.70, 2.30, [(-0.85, -1.75), (-0.85, -0.7), (0.85, -0.7), (0.85, -1.75)], [(-0.95, -1.85), (-0.95, -0.7), (0.95, -0.7), (0.95, -1.85)], [grey, pale, dark, pale], 71)
    for s in (-1, 1):                                                     # the two slanted windows
        t = np.array([[0.95, s * 0.28, 1.66], [1.28, s * 0.98, 1.44], [1.62, s * 0.36, 1.70]])
        v = np.concatenate([t, t])
        nrm = np.array([0.0, 0.2 * s, 1.0]) / np.hypot(0.2, 1)
        k.append(Mesh(t + 0.05 * nrm, np.array([[0, 1, 2]]), np.tile(nrm, (3, 1)), np.tile((0.02, 0.025, 0.035), (3, 1)), np.full(3, 0.95)))
        del v
        k.append(rod(t[0] + 0.05 * nrm, t[1] + 0.05 * nrm, 0.025, dark))
        k.append(rod(t[1] + 0.05 * nrm, t[2] + 0.05 * nrm, 0.025, dark))
        k.append(rod(t[2] + 0.05 * nrm, t[0] + 0.05 * nrm, 0.025, dark))
    k.append(box((0.80, 0.80, 0.05), (2.10, 0, 1.63), (0.50, 0.50, 0.50), 0.2))  # the front door
    k.append(dish((0.35, 1.0, -0.9), (-0.9, 0.35, -0.2), 0.36))
    k.append(rod((0.5, 0.95, -0.9), (0.35, 1.0, -0.9), 0.03, grey))
    k.append(dish((0.42, 0, 1.15), (-0.5, 0, 1), 0.32, (0.7, 0.7, 0.7)))
    for y in (-1.55, 1.55):                                               # thrusters on their outriggers
        for z in (-1.35, 1.45):
            c = np.array([1.35, y, z])
            k.append(rod((1.35, 0.7 * y, 0.55 * z), c, 0.035, grey))
            k.append(box((0.22, 0.22, 0.22), tuple(c), pale, 0.2))
            for d in ((1, 0, 0), (-1, 0, 0), (0, np.sign(y), 0), (0, 0, np.sign(z))):
                d = np.array(d, float)
                k.append(_cone(c + 0.10 * d, c + 0.32 * d, 0.03, 0.075, (0.2, 0.19, 0.19)))
    # the descent stage: eight sides, wrapped in foil
    o = [(2.12 * np.cos(a) / np.cos(np.radians(22.5)) * 1.0, 2.12 * np.sin(a) / np.cos(np.radians(22.5))) for a in np.radians(np.arange(22.5, 360, 45))]
    prism(2.85, 4.45, o, o, [FOIL, (0.60, 0.41, 0.17), (0.09, 0.085, 0.08), AMBER, FOIL, (0.58, 0.39, 0.15), (0.09, 0.085, 0.08), AMBER], 91, foil=True)
    k.append(turned([(4.45, 0.45), (4.75, 0.42)] + [(4.75 + 0.95 * u, 0.42 + 0.36 * u ** 0.7) for u in (0.25, 0.5, 0.75, 1.0)], (0.25, 0.24, 0.24), 0.3, 32))
    if legs:                                                              # out, as they had to be to use the engine
        for a in (0, 90, 180, 270):
            c, s = np.cos(np.radians(a)), np.sin(np.radians(a))
            Q = lambda x, r, t: np.array([x, r * c - t * s, r * s + t * c])
            foot = Q(6.75, 4.55, 0)
            k.append(rod(Q(3.0, 2.25, 0), foot, 0.075, FOIL, 0.7, 10))
            for t in (-0.85, 0.85):
                k.append(rod(Q(4.35, 2.05, t), Q(5.35, 3.55, 0), 0.05, (0.5, 0.5, 0.5), 0.4))
                k.append(rod(Q(2.95, 2.05, t), Q(3.75, 2.75, 0), 0.04, (0.5, 0.5, 0.5), 0.4))
            k.append(turned([(6.72, 0.05), (6.85, 0.47), (6.80, 0.0)], (0.60, 0.40, 0.14), 0.5, 24).moved(None, (0, foot[1], foot[2])))
    return Mesh.join(*k)


NOSE = 3.26                                         # where Aquarius's roof meets Odyssey's nose


@lru_cache(maxsize=4)
def stack(open_: bool = False, lem: bool = True) -> Mesh:
    k = [capsule(), drum(open_)]
    if lem:
        k.append(around(lander(), 60).moved(None, (NOSE, 0, 0)))
    return Mesh.join(*k)


# --------------------------------------------------------------------------------------------------------------- parachutes
def canopy(at, way, r: float = 12.7, swell: float = 1.0, seed: int = 0, t: float = 0.0) -> Mesh:
    """One of the main parachutes: a dome of orange and white rings and gores, 25 metres across, its lines running to ``at``."""
    way = np.asarray(way, float) / np.linalg.norm(way)
    u = np.cross(way, [0.3, 1, 0])
    u /= np.linalg.norm(u)
    v = np.cross(way, u)
    r = r * swell
    at = np.asarray(at, float)
    top = at + way * 46
    n = 48
    a = np.linspace(0, 2 * np.pi, 4 * n + 1)
    k = []
    rings = np.linspace(0.06, 1.0, 13)
    puffed = 1 + 0.035 * np.abs(np.sin(n / 2 * a)) - 0.02
    breath = 1 + 0.02 * np.sin(1.3 * t + seed)
    grid = []
    for q in rings:
        rr = r * breath * np.sin(q * 1.72) / np.sin(1.72) if q * 1.72 < np.pi / 2 else r * breath * (1 / np.sin(1.72)) * np.sin(q * 1.72)
        z = 0.62 * r * (np.cos(q * 1.72) - np.cos(1.72)) / (1 - np.cos(1.72)) * 1.35
        grid.append(top + way * z + (rr * puffed)[:, None] * (np.cos(a)[:, None] * u + np.sin(a)[:, None] * v))
    grid = np.array(grid)
    for j in range(len(rings) - 1):
        orange = j in (1, 2, 5, 6, 9)
        for g in range(0, 4 * n, 8):
            col = (0.86, 0.20, 0.03) if (orange != (g % 16 == 0 and j > 6)) else (0.86, 0.84, 0.80)
            k.append(surface(grid[j: j + 2, g: g + 9], col, 0.05))
    for g in range(0, 4 * n, 8):
        k.append(rod(grid[-1, g], at + way * 7, 0.03, (0.75, 0.74, 0.72), 0.05, 4))
    k.append(rod(at + way * 7, at, 0.06, (0.7, 0.7, 0.68), 0.05, 5))
    return Mesh.join(*k)


# ------------------------------------------------------------------------------------------------------------------ the rocket
@lru_cache(maxsize=2)
def saturn() -> Mesh:
    """Saturn V, standing up along z from z = 0; 110 metres."""
    up = np.array([[0, 0, -1.0], [0, 1, 0], [1, 0, 0]])                  # x to z
    W, B = (0.84, 0.84, 0.82), (0.03, 0.03, 0.035)
    k = [turned([(0, 5.05), (42, 5.05)], W, 0.1, 48), turned([(42, 5.05), (47, 5.05)], B, 0.1, 48), turned([(47, 5.05), (69, 5.05)], W, 0.1, 48), turned([(69, 5.05), (74.5, 3.33)], W, 0.1, 48),
         turned([(74.5, 3.33), (87, 3.33)], W, 0.1, 48), turned([(87, 3.33), (87.9, 3.33)], B, 0.1, 48), turned([(87.9, 3.33), (96, 1.97)], W, 0.1, 40), turned([(96, 1.97), (100, 1.97)], SILVER, 0.4, 40), turned([(100, 1.97), (103.2, 0.4)], W, 0.1, 32),
         turned([(103.2, 0.35), (110, 0.33), (110.6, 0.02)], W, 0.1, 16)]
    for z0, z1, r in ((2, 14, 5.09), (24, 34, 5.09), (60, 68, 5.09)):    # the black quarters
        for a in (0, 180) if z0 != 24 else (90, 270):
            k.append(turned([(z0, r), (z1, r)], B, 0.1, 12, a, a + 90))
    for a in (45, 135, 225, 315):
        c, s = np.cos(np.radians(a)), np.sin(np.radians(a))
        k.append(turned([(-1, 2.0), (4, 2.0), (9, 0.4)], W, 0.1, 16).moved(None, (0, 4.4 * c, 4.4 * s)))
        k.append(turned([(-5.5, 1.85), (-1.5, 1.0)], (0.2, 0.19, 0.18), 0.2, 20).moved(None, (0, 3.6 * c, 3.6 * s)))
        k.append(box((6, 5.4 if abs(c) > 2 else 0.4, 0.4), (3, 7.5 * c, 7.5 * s), W))
    k.append(turned([(-5.5, 1.85), (-1.5, 1.0)], (0.2, 0.19, 0.18), 0.2, 20))
    return Mesh.join(*k).moved(up)


@lru_cache(maxsize=2)
def tower() -> Mesh:
    """The red gantry beside it, on the launcher's grey table."""
    red = (0.62, 0.10, 0.045)
    k = [box((49, 41, 7.6), (8, 0, -9.8), (0.40, 0.41, 0.42)), box((40, 34, 11), (8, 0, -19), (0.36, 0.36, 0.36))]
    x0, w = 21.0, 6.1
    for z in np.arange(-6, 114, 6.0):
        for a, b in (((-1, -1), (1, -1)), ((1, -1), (1, 1)), ((1, 1), (-1, 1)), ((-1, 1), (-1, -1))):
            p, q = np.array([x0 + w * a[0], w * a[1], z]), np.array([x0 + w * b[0], w * b[1], z])
            k.append(rod(p, q, 0.28, red, 0.1, 5))
            k.append(rod(p, q + [0, 0, 6], 0.18, red, 0.1, 4))
        k.append(box((2 * w, 2 * w, 0.18), (x0, 0, z), (0.36, 0.10, 0.06)))
    for a in (-1, 1):
        for b in (-1, 1):
            k.append(rod((x0 + a * w, b * w, -6), (x0 + a * w, b * w, 114), 0.42, red, 0.1, 6))
    k.append(box((5, 5, 118), (x0 + 1, 0, 54), (0.30, 0.09, 0.05)))
    for z in (10, 30, 45, 58, 68, 78, 88, 97):                           # the arms that reach over to the rocket
        k.append(box((x0 - w - 5 if z < 70 else x0 - w - 3.3, 2.2, 2.4), ((x0 - w + (5 if z < 70 else 3.3)) / 2, 0, z), (0.50, 0.11, 0.06)))
    k.append(box((26, 1.6, 1.6), (x0 - 4, 0, 118), red))
    k.append(box((3, 3, 7), (x0, 0, 117), red))
    return Mesh.join(*k)


# ------------------------------------------------------------------------------------------------------------------ Houston
def sitting(seed: int = 0, lean: float = 0.0, look: float = 0.0, up: bool = False) -> Mesh:
    """A flight controller seen from behind, facing +x: a white shirt, short hair, a headset.  ``up``: on his feet."""
    rng = np.random.default_rng(seed)
    shirt = np.array([(0.80, 0.80, 0.78), (0.76, 0.78, 0.82), (0.80, 0.77, 0.70), (0.62, 0.68, 0.76)][int(rng.integers(4))])
    skin, hair = np.array((0.50, 0.33, 0.25)) * rng.uniform(0.8, 1.05), np.array([(0.05, 0.035, 0.025), (0.10, 0.065, 0.04), (0.17, 0.11, 0.06), (0.22, 0.21, 0.20)][int(rng.integers(4))])
    legs = np.array([(0.06, 0.06, 0.075), (0.12, 0.11, 0.10), (0.045, 0.05, 0.07)][int(rng.integers(3))])
    z = 0.92 if up else 0.48
    k = [_body([(0, 0.15, 0.19), (0.18, 0.145, 0.18), (0.40, 0.15, 0.215), (0.52, 0.12, 0.22), (0.58, 0.07, 0.10)], shirt)]
    k.append(_body([(0.55, 0.055, 0.055), (0.66, 0.05, 0.05)], skin))
    head = Mesh.join(ball((0.015, 0, 0.77), 0.098, skin, 0.1, 12), ball((-0.012, 0, 0.795), 0.105, hair, 0.1, 12), rod((0.0, -0.115, 0.77), (0.0, -0.095, 0.77), 0.035, (0.03, 0.03, 0.03)), rod((0, 0.095, 0.77), (0, 0.115, 0.77), 0.035, (0.03, 0.03, 0.03)))
    k.append(head.moved(rotation(look)))
    for s in (-1, 1):
        elbow, hand = np.array((0.16, 0.30 * s, 0.26)), np.array((0.46, 0.17 * s, 0.27 + 0.03 * rng.random()))
        k += [rod((0, 0.215 * s, 0.50), elbow, 0.055, shirt, 0.05, 8), rod(elbow, hand, 0.042, skin if rng.random() < 0.4 else shirt, 0.05, 8), ball(hand, 0.045, skin, 0.1, 6), ball((0, 0.21 * s, 0.50), 0.065, shirt, 0.05, 8)]
    top = Mesh.join(*k).moved(rotation(0, -np.degrees(lean)), (0, 0, z))
    if up:
        low = [rod((0, 0.09 * s, 0.95), (0.01, 0.10 * s, 0.05), 0.085, legs, 0.05, 8) for s in (-1, 1)]
    else:
        low = [rod((0, 0.10 * s, 0.50), (0.42, 0.11 * s, 0.50), 0.085, legs, 0.05, 8) for s in (-1, 1)] + [rod((0.42, 0.11 * s, 0.50), (0.42, 0.11 * s, 0.05), 0.06, legs, 0.05, 8) for s in (-1, 1)]
        low += [box((0.46, 0.46, 0.07), (0.02, 0, 0.43), (0.10, 0.10, 0.11)), box((0.06, 0.42, 0.34), (-0.23, 0, 0.72), (0.10, 0.10, 0.11)), rod((0, 0, 0.05), (0, 0, 0.42), 0.04, (0.3, 0.3, 0.3))]
    return Mesh.join(top, *low)


def _body(rings, color) -> Mesh:
    """A trunk from (height, half its depth, half its width) rings."""
    a = np.linspace(0, 2 * np.pi, 17)
    p = np.stack([np.stack([d * np.cos(a), w * np.sin(a), np.full_like(a, z)], -1) for z, d, w in rings])
    return surface(p, color, 0.04)


def console(seed: int = 0, alarm: float = 0.0) -> Mesh:
    """One place at the desks, facing whoever sits at -x: a slanting face with two screens, rows of lights, a shelf to lean on."""
    rng = np.random.default_rng(1000 + seed)
    case, face = (0.25, 0.29, 0.27), (0.17, 0.20, 0.19)
    k = [box((0.62, 1.52, 0.74), (0.36, 0, 0.37), case), box((0.36, 1.52, 0.035), (-0.02, 0, 0.75), (0.36, 0.38, 0.36))]
    lean = rotation(0, 14)
    front = [box((0.42, 1.50, 0.56), (0.10, 0, 0.28), face)]
    for y in (-0.38, 0.38):
        front.append(box((0.03, 0.50, 0.38), (-0.115, y, 0.28), (0.06, 0.065, 0.07)))
        u, v = np.meshgrid(np.linspace(0, 1, 25), np.linspace(0, 1, 31), indexing="ij")
        p = np.stack([np.full_like(u, -0.134), y + 0.21 * (0.5 - v) * 2, 0.28 + 0.155 * (0.5 - u) * 2], -1)
        rows = rng.random((25, 31)) * ((np.arange(25) % 3) != 0)[:, None] * (np.arange(31) < rng.integers(12, 31, 25)[:, None])
        glow = (0.32 + 0.9 * (rows > 0.45))[..., None] * np.array([0.72, 0.92, 1.0])
        m = surface(p, (0, 0, 0), 0.05)
        m.c[:] = 1 + 0.65 * glow.reshape(-1, 3)
        front.append(m)
    for q in range(26):
        on = rng.random() < 0.35
        c = [(1.7, 1.4, 0.7), (0.9, 1.6, 1.0), (1.8, 0.5, 0.4)][int(rng.integers(3))] if on else (0.10, 0.10, 0.10)
        if alarm and rng.random() < alarm:
            c = (2.2, 0.35, 0.25)
        front.append(box((0.02, 0.036, 0.022), (-0.122, -0.62 + 0.05 * q, 0.515 if q % 2 else 0.035), c))
    k.append(Mesh.join(*front).moved(lean, (0.16, 0, 0.77)))
    return Mesh.join(*k)


@lru_cache(maxsize=2)
def control(alarm: float = 0.0) -> Mesh:
    """The room, without its wall screens: four rows of desks, each row a step lower towards the front."""
    k = []
    for row in range(4):
        z, x = -0.42 * row, 3.4 * row
        k.append(box((3.4, 17.0, 0.30), (x + 0.2, 0, z - 0.15), (0.13, 0.125, 0.12)))
        for q in range(9 if row != 1 else 9):
            y = (q - 4) * 1.55
            if abs(y) > 6.8:
                continue
            k.append(console(10 * row + q, alarm if row in (1, 2) else alarm * 0.4).moved(None, (x + 0.62, y, z)))
    k.append(box((9, 22, 0.3), (15.5, 0, -1.83), (0.12, 0.115, 0.11)))
    for y in (-8.9, 8.9):
        k.append(box((20, 0.2, 7), (7, y, 1.4), (0.27, 0.27, 0.25)))
    k.append(box((0.3, 18, 1.5), (16.6, 0, -1.0), (0.20, 0.21, 0.20)))
    k.append(box((0.3, 18, 1.2), (16.6, 0, 3.75), (0.17, 0.17, 0.165)))
    k.append(box((26, 18, 0.2), (6, 0, 4.35), (0.20, 0.20, 0.19)))
    for x in (0.5, 4, 7.5, 11):
        for y in (-5.4, -1.8, 1.8, 5.4):
            k.append(box((0.5, 1.4, 0.05), (x, y, 4.23), (1.55, 1.5, 1.35)))
    return Mesh.join(*k)


def wallscreen(y0, y1, z0, z1, picture: np.ndarray, x: float = 16.42) -> Mesh:
    """A glowing picture (rows, columns, 3) on the front wall; ``y0`` is its left edge as the desks see it."""
    h, w = picture.shape[:2]
    u, v = np.meshgrid(np.linspace(z1, z0, h), np.linspace(y0, y1, w), indexing="ij")
    m = surface(np.stack([np.full_like(u, x), v, u], -1), (0, 0, 0), 0.0)
    m.c[:] = 1 + picture.reshape(-1, 3)
    return m
