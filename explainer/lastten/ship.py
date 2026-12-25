"""The warship Vasa of 1628 as a mesh, to scale: 69 m with the bowsprit, 47.5 m between perpendiculars, 11.7 m across, 4.8 m deep in
the water, the stern 19.3 m and the main mast 52.5 m above the keel.  Body axes: x forward, y to port, z up; the origin is amidships at
the design waterline.

    ship = launch(vasa(), heel=8, heading=60, at=(120, 40))      # the four sails that were set, ports open, guns run out
    cloth = launch(flags(t, wind=(1, 0.4)), heel=8, heading=60, at=(120, 40))

A point of the hull is found from two numbers: ``x``, its station, and ``q``, the height it would have amidships; decks, wales and rows
of ports are lines of equal ``q``, which sweep up towards bow and stern (``sheer``).  Planks, ornament and canvas are painted pixel by
pixel (paint_ship.py); figures, mouldings, spars and ropes are solid.  ``python -m explainer.lastten.ship`` draws a contact sheet."""

from __future__ import annotations

from functools import lru_cache

import numpy as np
from numba import njit

from .paint_ship import CARVINGS, carving
from .render3d import PAINT, Mesh, _depth_from, rotation, surface
from .render3d import box as _box

TAR, RED, GOLD, PINE = (0.215, 0.130, 0.080), (0.355, 0.066, 0.050), (0.640, 0.455, 0.185), (0.50, 0.375, 0.240)
DECK, ROPE, HEMP, CANVAS = (0.50, 0.405, 0.285), (0.105, 0.080, 0.058), (0.31, 0.245, 0.150), (0.86, 0.80, 0.665)
BRONZE, BLUE, GREEN, SKIN = (0.255, 0.190, 0.100), (0.080, 0.130, 0.245), (0.095, 0.195, 0.115), (0.66, 0.48, 0.38)
OAK, WET, PALE = (0.355, 0.250, 0.150), (0.105, 0.080, 0.058), (0.80, 0.76, 0.66)
TARRED, RUNNING, IRON = (0.120, 0.090, 0.062), (0.235, 0.182, 0.115), (0.050, 0.046, 0.043)
SAILS = ("spritsail", "sprit topsail", "fore course", "fore topsail", "fore topgallant", "main course", "main topsail", "main topgallant",
         "mizzen", "mizzen topsail")
LOWER = [(18.6 - 2.8 * k, 1.35, 0.44, 0.80) for k in range(15)]             # the ports of the lower gun deck: station, sill, half width, height
UPPER = [(17.2 - 2.8 * k, 3.40, 0.41, 0.74) for k in range(14)]
WALES = ((0.42, 0.80, 0.23), (0.98, 1.22, 0.18), (2.40, 2.68, 0.21), (2.92, 3.18, 0.18), (4.46, 4.74, 0.20))
WALE = (0.112, 0.072, 0.048)
CHANNEL = 4.74


# ---------------------------------------------------------------------------------------------------------- the lines
def _ease(a, b, x):
    t = np.clip((x - a) / (b - a), 0, 1)
    return t * t * (3 - 2 * t)


def sheer(x):
    x = np.asarray(x, float)
    return np.where(x > 0, 1.15, 2.0) * (np.abs(x) / 24) ** 2


def lift(x, q):
    """The height of a point of the hull above the water."""
    return q + sheer(x) * _ease(-2.6, 0.4, q)


def _mid(q):
    """Half the breadth amidships."""
    u = np.clip((0.6 - q) / 4.9, 0, 1)
    low = 5.85 * np.maximum(1 - u ** 2.9, 0) ** (1 / 2.3)
    t = np.maximum(q - 0.6, 0)
    return low - 0.047 * np.minimum(t, 5.4) ** 2 - 0.30 * np.maximum(t - 5.4, 0)


def _stem(q):
    u = np.clip((3.2 - q) / 7.6, 0, 1)
    return 13.2 + 10.5 * np.sqrt(np.maximum(1 - u * u, 0)) + 0.13 * np.maximum(q - 3.2, 0)


def _post(q):
    return -23.1 - 0.17 * (q + 4.3) - 0.19 * np.maximum(q - 1.9, 0)


def hull(x, q, side=1.0, out=0.0):
    """The point of the outer planking at station ``x``, strake height ``q``; ``out`` metres outside it."""
    x, q = np.broadcast_arrays(np.asarray(x, float), np.asarray(q, float))
    p = _hull(x, q)
    if np.any(np.asarray(out) != 0):
        p = p + normal(x, q) * np.broadcast_to(np.asarray(out, float), x.shape)[..., None]
    return p * np.array([1.0, side, 1.0])


def _hull(x, q):
    ahead, astern = np.clip((x - 6) / 18, 0, 1) ** 1.7, np.clip((-x - 8) / 16, 0, 1) ** 1.5
    X = x + ahead * (_stem(q) - 24) + astern * (_post(q) + 24)
    m = _mid(q)
    fine = _ease(1.6, -3.6, q)
    e = np.clip((_stem(q) - X) / (11.5 + 7.5 * fine), 0, 1)
    bow = (1 - fine) * np.maximum(1 - (1 - e) ** 2.5, 0) ** 0.66 + fine * (1 - (1 - e) ** 2.0) ** 1.35
    a = np.clip((X - _post(q)) / (21 - 3 * fine), 0, 1)
    end = np.interp(q, [-4.3, -1.6, -0.4, 0.6, 1.5, 3.0, 6.0, 9.0, 11.5, 14], [0.17, 0.17, 0.9, 2.55, 3.45, 3.72, 3.50, 2.95, 2.45, 2.2])
    run = (1 - fine) * (1 - (1 - a) ** 2.1) + fine * (0.35 * a + 0.65 * a * a * (3 - 2 * a)) ** 1.25
    stern = np.minimum(end / np.maximum(m, 0.05), 1.0)
    stern = stern + (1 - stern) * run
    y = np.maximum(m * np.minimum(bow, 1) * stern, 0.16)
    y = np.where(q <= -4.29, 0.16, y)
    return np.stack([X, y, lift(x, q)], -1)


def normal(x, q):
    """Outward, on the port side."""
    x, q = np.broadcast_arrays(np.asarray(x, float), np.asarray(q, float))
    du = _hull(np.minimum(x + 0.05, 24), q) - _hull(np.maximum(x - 0.05, -24), q)
    dv = _hull(x, q + 0.04) - _hull(x, q - 0.04)
    n = np.cross(dv, du)
    n = n / np.maximum(np.linalg.norm(n, axis=-1, keepdims=True), 1e-9)
    return n * np.where(n[..., 1:2] < 0, -1.0, 1.0)


STEPS = (21.6, 12.6, -4.5, -13.2, -19.0)                                      # where the castles begin and end


_g = np.random.default_rng(12)
BROKEN = np.sort(_g.uniform(-24.5, 21.4, 30)), 0.29 * _g.choice([-2, -1, -1, 0, 0, 0, 1, 1, 2, 3], 30) + _g.uniform(-.05, .05, 30)      # where the planks of the wreck end, and how high they stand


def top(x, wreck=False):
    """The height ``q`` of the rail; at a step, that of the part forward of it."""
    x = np.asarray(x, float)
    if wreck:
        return np.where(x > 21.6, 4.75, np.where(x > -9, 5.3, 6.0) + np.maximum(0, 0.05 * (-9 - x)) + BROKEN[1][np.clip(np.searchsorted(BROKEN[0], x) - 1, 0, len(BROKEN[1]) - 1)])
    out = np.where(x >= 21.6, 5.05, np.where(x >= 12.6, 7.25, np.where(x >= -4.5, 6.0, 0)))
    return np.where(x < -4.5, np.where(x >= -13.2, 7.85, np.where(x >= -19.0, 9.55, 11.1)) + 0.075 * (-x - 4.5) - np.where(x < -13.2, 0.45, 0) - np.where(x < -19, 0.45, 0), out)


# --------------------------------------------------------------------------------------------------------- the makers
def grain(m: Mesh) -> Mesh:
    """Lay the grain of wood along the longest side of something unpainted."""
    k = np.argsort(np.ptp(m.v, axis=0))
    return m.painted("spar", np.stack([m.v[:, k[2]], m.v[:, k[1]] + 1.7 * m.v[:, k[0]], 0 * m.v[:, 0]], 1))


def box(size, at, color, shine: float = 0.05) -> Mesh:
    return grain(_box(size, at, color, shine))


@njit(cache=True, fastmath=True)
def _open(v, nn, tri, ways, n):
    """How much of the sky each corner sees, on the face's two sides: the light from each of ``ways`` that gets there over all that would."""
    N = v.shape[0]
    got, full = np.zeros((2, N), np.float32), np.full((2, N), 1e-6, np.float32)
    a, b, c, seen = np.empty(N), np.empty(N), np.empty(N), np.empty((n, n), np.float32)
    for k in range(ways.shape[0]):
        x, y, z = ways[k]
        h = np.sqrt(x * x + y * y)
        rx, ry = y / h, -x / h
        ux, uy, uz = ry * z, -rx * z, rx * y - ry * x
        for i in range(N):
            a[i], b[i], c[i] = rx * v[i, 0] + ry * v[i, 1], ux * v[i, 0] + uy * v[i, 1] + uz * v[i, 2], x * v[i, 0] + y * v[i, 1] + z * v[i, 2]
        a0, b0 = a.min(), b.min()
        res = 0.99 * n / max(a.max() - a0, b.max() - b0)
        for i in range(N):
            a[i], b[i] = (a[i] - a0) * res, (b[i] - b0) * res
        seen[:] = -1e9
        _depth_from(a, b, c, tri, n, seen)
        for i in range(N):
            d = nn[i, 0] * x + nn[i, 1] * y + nn[i, 2] * z
            side = 0 if d > 0 else 1
            w = abs(d) * (1.0 if z > 0 else 0.55)
            m = 0.12 if d > 0 else -0.12
            p = min(n - 1, max(0, int(a[i] + m * res * (rx * nn[i, 0] + ry * nn[i, 1]))))
            q = min(n - 1, max(0, int(b[i] + m * res * (ux * nn[i, 0] + uy * nn[i, 1] + uz * nn[i, 2]))))
            full[side, i] += w
            if seen[q, p] <= c[i] + m * d + 0.05 + 0.7 / res:
                got[side, i] += w
    return got / full


def shaded(m: Mesh, deep=0.62, n=640, count=24) -> Mesh:
    """Darken what little of the sky can see: under the channels and galleries, in the folds of carvings, where a thing stands on a deck.
    Worked out once, for every corner of the mesh, from ``count`` directions round it."""
    k = np.arange(count) + 0.5
    z = 1 - 1.45 * k / count                                                                      # some light also comes up from the water
    a = np.pi * (1 + 5 ** 0.5) * k
    ways = np.stack([np.sqrt(1 - z * z) * np.cos(a), np.sqrt(1 - z * z) * np.sin(a), z], 1)
    k = np.clip(_open(np.ascontiguousarray(m.v, float), np.ascontiguousarray(m.n, float), m.f.astype(np.int64), ways, n).max(0) * 1.12, 0, 1)      # the open side of a face counts
    k = np.where(np.isin(m.m, (PAINT["canvas sail"], PAINT["flag"])), 1.0, 1 - deep * (1 - k) ** 1.2)
    return Mesh(m.v, m.f, m.n, m.c * k[:, None], m.s * k, m.o, m.m)


def quads(p, color, shine=0.06, paint=None, own=None) -> Mesh:
    """Flat four-cornered faces, ``p`` of shape (n, 4, 3)."""
    p = np.asarray(p, float).reshape(-1, 4, 3)
    n = np.cross(p[:, 2] - p[:, 0], p[:, 3] - p[:, 1])
    n = n / np.maximum(np.linalg.norm(n, axis=1, keepdims=True), 1e-9)
    k = np.arange(len(p))[:, None] * 4
    v = p.reshape(-1, 3)
    m = Mesh(v, np.concatenate([k + [0, 1, 2], k + [0, 2, 3]]), np.repeat(n, 4, 0), np.tile(np.asarray(color, float), (len(v), 1)), np.full(len(v), float(shine)))
    return m.painted(paint, v if own is None else np.asarray(own, float).reshape(-1, 3)) if paint else m


def slabs(p, thick, color, shine=0.06, paint=None, own=None, edge=None) -> Mesh:
    """Boards: the faces ``p`` (n, 4, 3), with a back at ``p + thick`` and their four edges."""
    p = np.asarray(p, float).reshape(-1, 4, 3)
    b = p + np.asarray(thick, float).reshape(-1, 1, 3)
    sides = np.concatenate([np.stack([p[:, i], p[:, (i + 1) % 4], b[:, (i + 1) % 4], b[:, i]], 1) for i in range(4)])
    o = p if own is None else np.asarray(own, float).reshape(-1, 4, 3)
    m = Mesh.join(quads(np.concatenate([p, b]), color, shine, paint, np.concatenate([o, o])), quads(sides, edge or color, shine))
    return m if paint else grain(m)


def bar(a, b, up, w, h, color, shine=0.06, paint=None) -> Mesh:
    """A squared timber from ``a`` to ``b``: ``h`` along ``up``, ``w`` across."""
    a, b, up = (np.asarray(k, float) for k in (a, b, up))
    d = (b - a) / np.linalg.norm(b - a)
    s = np.cross(d, up)
    s = s / np.linalg.norm(s) * w / 2
    u = np.cross(s, d)
    u = u / np.linalg.norm(u) * h / 2
    c = [np.stack([k - s - u, k + s - u, k + s + u, k - s + u]) for k in (a, b)]
    f = [[c[0][i], c[1][i], c[1][(i + 1) % 4], c[0][(i + 1) % 4]] for i in range(4)] + [list(c[0]), list(c[1])]
    m = quads(np.array(f), color, shine)
    if paint:
        L = np.linalg.norm(b - a)
        m.painted(paint, np.concatenate([[[0, i * h, 0], [L, i * h, 0], [L, i * h + h, 0], [0, i * h + h, 0]] for i in range(4)] + [np.zeros((8, 3))]))
    return m if paint else grain(m)


def tube(p, r, color, seg=8, shine=0.10, paint=None, extra=0.0, cap=False) -> Mesh:
    """A round thing along the points ``p`` with radii ``r``; ``extra`` goes to the paint as its third number."""
    p = np.asarray(p, float)
    r = np.broadcast_to(np.asarray(r, float), len(p)).copy()
    if cap:
        p, r = np.concatenate([p[:1], p, p[-1:]]), np.concatenate([[1e-3], r, [1e-3]])
    d = np.gradient(p, axis=0)
    if cap:
        d[0], d[-1] = d[1], d[-2]
    d = d / np.maximum(np.linalg.norm(d, axis=1, keepdims=True), 1e-9)
    ref = np.array([0.0, 1.0, 0.0]) if abs(d.mean(0)[1]) < 0.8 * np.linalg.norm(d.mean(0)) else np.array([1.0, 0, 0])
    u = np.cross(d, ref)
    u = u / np.maximum(np.linalg.norm(u, axis=1, keepdims=True), 1e-9)
    w = np.cross(d, u)
    th = np.linspace(0, 2 * np.pi, seg + 1)
    ring = p[:, None] + r[:, None, None] * (np.cos(th)[None, :, None] * u[:, None] + np.sin(th)[None, :, None] * w[:, None])
    m = surface(ring, color, shine)
    radial = (np.cos(th)[None, :, None] * u[:, None] + np.sin(th)[None, :, None] * w[:, None])
    slope = np.gradient(r) / np.maximum(np.gradient(np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(p, axis=0), axis=1))])), 1e-6)
    n = radial - np.clip(slope, -3, 3)[:, None, None] * d[:, None]
    m.n = (n / np.maximum(np.linalg.norm(n, axis=2, keepdims=True), 1e-9)).reshape(-1, 3)
    if paint:
        s = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(p, axis=0), axis=1))])
        m.painted(paint, np.stack([np.repeat(s, seg + 1), np.tile(th, len(p)) * (np.maximum(r, 0.02).repeat(seg + 1) if paint == "gilt" else 1), np.full(len(p) * (seg + 1), extra)], 1))
    return m


def lathe(at, prof, color, seg=16, shine=0.12, paint=None, axis=(0, 0, 1)) -> Mesh:
    """Turned about ``axis`` through ``at``: ``prof`` is (radius, distance along the axis) pairs."""
    z = np.asarray(axis, float) / np.linalg.norm(axis)
    x = np.cross([0.0, 1.0, 0.0] if abs(z[1]) < 0.9 else [1.0, 0, 0], z)
    x /= np.linalg.norm(x)
    y = np.cross(z, x)
    th = np.linspace(0, 2 * np.pi, seg + 1)
    prof = np.asarray(prof, float)
    g = np.asarray(at, float) + prof[:, 1, None, None] * z + prof[:, 0, None, None] * (np.cos(th)[None, :, None] * x + np.sin(th)[None, :, None] * y)
    m = surface(g, color, shine)
    if paint:
        m.painted(paint, np.stack([np.repeat(prof[:, 1], seg + 1), np.tile(th, len(prof)) * (1 if paint == "stave" else np.repeat(np.maximum(prof[:, 0], 0.05), seg + 1)), np.zeros(len(prof) * (seg + 1))], 1))
    return m


def ropes(ab, r, color=ROPE, sag=0.0, seg=3) -> Mesh:
    """Lines between pairs of points, ``ab`` of shape (n, 2, 3): thin prisms, hanging by ``sag`` of their length."""
    ab = np.asarray(ab, float).reshape(-1, 2, 3)
    n, k = len(ab), 7 if sag else 2
    r = np.broadcast_to(np.asarray(r, float), n)
    t = np.linspace(0, 1, k)[None, :, None]
    p = ab[:, :1] * (1 - t) + ab[:, 1:] * t
    d = ab[:, 1] - ab[:, 0]
    L = np.linalg.norm(d, axis=1, keepdims=True)
    p[:, :, 2] -= sag * L * 4 * (t * (1 - t))[..., 0]
    d = d / np.maximum(L, 1e-9)
    u = np.cross(d, np.where(np.abs(d[:, 1:2]) < 0.8, [[0.0, 1, 0]], [[1.0, 0, 0]]))
    u = u / np.linalg.norm(u, axis=1, keepdims=True)
    w = np.cross(d, u)
    th = np.arange(seg) * 2 * np.pi / seg
    ra = np.cos(th)[None, :, None] * u[:, None] + np.sin(th)[None, :, None] * w[:, None]                  # (n, seg, 3)
    v = p[:, :, None] + r[:, None, None, None] * ra[:, None]
    idx = np.arange(n * k * seg).reshape(n, k, seg)
    a, b = idx[:, :-1], idx[:, 1:]
    f = np.stack([a, b, np.roll(b, -1, 2), np.roll(a, -1, 2)], -1).reshape(-1, 4)
    nn = np.repeat(ra[:, None], k, 1).reshape(-1, 3)
    v = v.reshape(-1, 3)
    return Mesh(v, np.concatenate([f[:, [0, 1, 2]], f[:, [0, 2, 3]]]), nn, np.tile(np.asarray(color, float), (len(v), 1)), np.full(len(v), 0.03))


def put(m: Mesh, at, right, up, scale=1.0, out=None) -> Mesh:
    """Stand something modelled in the plane (across, up, out) at ``at``, its face towards ``out``."""
    r, u = np.asarray(right, float), np.asarray(up, float)
    r = r / np.linalg.norm(r)
    o = np.cross(r, u)
    o /= np.linalg.norm(o)
    u = np.cross(o, r)
    if out is not None and o @ np.asarray(out, float) < 0:
        o = -o
    R = np.stack([r, u, o], 1)
    return Mesh((m.v * scale) @ R.T + np.asarray(at, float), m.f, m.n @ R.T, m.c, m.s, m.o, m.m)


# ------------------------------------------------------------------------------------------------------- the carvings
def relief(parts, step, paint="carving", shine=0.10, deep=1.0) -> Mesh:
    """A carving in relief: the outside of rounded limbs ``(x0, z0, r0, x1, z1, r1, lift, colour)``, modelled in the plane (across, up)."""
    q = np.array([k[:7] for k in parts], float)
    col = np.array([k[7] for k in parts], float)
    lo = np.minimum(q[:, [0, 1]] - q[:, 2:3], q[:, [3, 4]] - q[:, 5:6]).min(0) - step
    hi = np.maximum(q[:, [0, 1]] + q[:, 2:3], q[:, [3, 4]] + q[:, 5:6]).max(0) + step
    xs, zs = np.arange(lo[0], hi[0] + step, step), np.arange(lo[1], hi[1] + step, step)
    p = np.stack(np.meshgrid(xs, zs, indexing="ij"), -1)
    a, b = q[:, [0, 1]], q[:, [3, 4]]
    ab = b - a
    t = np.clip(((p[:, :, None] - a) * ab).sum(-1) / np.maximum((ab * ab).sum(-1), 1e-9), 0, 1)
    near = a + t[..., None] * ab
    r = q[:, 2] + t * (q[:, 5] - q[:, 2])
    d = np.linalg.norm(p[:, :, None] - near, axis=-1)
    h = np.where(d < r, q[:, 6] + np.sqrt(np.maximum(r * r - d * d, 0)), -1)
    best = h.argmax(-1)
    H = h.max(-1)
    out = H < 0
    close = (d - r).argmin(-1)
    who = np.where(out, close, best)
    i, j = np.indices(who.shape)
    e = p - near[i, j, close]
    snap = near[i, j, close] + e * (r[i, j, close] / np.maximum(d[i, j, close], 1e-9))[..., None]          # the outline runs true, not in steps
    e = snap - p
    p = np.where(out[..., None], p + e * np.minimum(1, 1.45 * step / np.maximum(np.linalg.norm(e, axis=-1, keepdims=True), 1e-9)), p)
    g = np.concatenate([p, np.where(out, 0, deep * H)[..., None]], -1)
    m = surface(g, (1, 1, 1), shine)
    m.c = col[who].reshape(-1, 3)
    ok = ~out.reshape(-1)
    m.f = m.f[ok[m.f].any(1)]
    use = np.unique(m.f)
    back = np.zeros(len(m.v), int)
    back[use] = np.arange(len(use))
    m = Mesh(m.v[use], back[m.f], m.n[use], m.c[use], m.s[use])
    return m.painted(paint, m.v) if paint else m


@lru_cache(maxsize=None)
def _figure(kind: str, seed: int, step: float = 0.038) -> Mesh:
    """A carved figure one unit tall, its feet at the origin (see ``paint_ship.carving``); lions and griffins rear towards +x."""
    kinds = [k for k, (name, _) in enumerate(CARVINGS) if name == kind]
    k = kinds[seed % len(kinds)]
    step = 0.040 if kind == "emperor" else 0.030 if kind == "king" else step
    parts = [q for q in carving(*CARVINGS[k]) if max(q[2], q[5]) > 0.016 or q[2] == q[5] == 0.0125]
    m = relief(parts, step, None, 0.17 if kind in ("lion", "griffin") else 0.07)
    m.c = np.ones_like(m.c)                                                                       # its paint has the colours; this will hold the shade
    return m.painted("carving", np.stack([m.v[:, 0], m.v[:, 1], np.full(len(m.v), float(k))], 1))


def _lion_figurehead() -> Mesh:
    """The lion on the beak: three metres long, springing forward and up, the arms of the house of Vasa, a sheaf, between its forepaws."""
    c, dk, dd = (0.62, 0.445, 0.185), (0.47, 0.31, 0.115), (0.10, 0.055, 0.03)
    def T(p, r, k=c, s=10, fine=1):
        p, r = np.asarray(p, float), np.asarray(r, float)
        if fine > 1:
            u, w = np.arange(len(p)), np.linspace(0, len(p) - 1, (len(p) - 1) * fine + 1)
            from scipy.interpolate import PchipInterpolator
            p, r = PchipInterpolator(u, p)(w), PchipInterpolator(u, r)(w)
        return tube(p, r, k, s, 0.15, "gilt", cap=True)
    m = [T([(-1.25, 0, .05), (-.98, 0, .14), (-.45, 0, .18), (.1, 0, .36), (.6, 0, .64), (.95, 0, .92)], [.18, .35, .30, .34, .44, .30], c, 18, 4)]
    for s in (1, -1):
        m += [T([(-1.17, .15 * s, .17), (-1.13, .16 * s, .16), (-1.0, .18 * s, .12), (-.72, .33 * s, -.16), (-.93, .36 * s, -.44), (-1.05, .36 * s, -.60), (-.72, .37 * s, -.68)], [.04, .16, .24, .21, .115, .085, .10], c, 12, 3),
              T([(.42, .24 * s, .58), (.75, .36 * s, .30), (1.08, .37 * s, .32), (1.35, .31 * s, .46), (1.52, .27 * s, .44)], [.23, .165, .11, .085, .12], c, 10, 3)]
        for at, w in (((1.52, .27 * s, .44), .1), ((-.70, .37 * s, -.68), .09)):                    # claws
            m += [T([np.array(at) + [0, e, 0], np.array(at) + [.10, e * 1.1, -.03], np.array(at) + [.15, e * 1.15, -.09]], [.05, .045, .015], c, 6) for e in (-w * .8, 0, w * .8)]
        m += [T([(1.06, .20 * s, 1.42), (1.01, .26 * s, 1.50), (1.00, .27 * s, 1.56)], [.085, .07, .025], dk, 7), T([(1.325, .115 * s, 1.285), (1.345, .125 * s, 1.285)], [.034, .024], dd, 6),
              T([(1.27, .06 * s, 1.33), (1.36, .15 * s, 1.335), (1.33, .19 * s, 1.29)], [.035, .04, .02], c, 6), T([(1.30, .08 * s, 1.15), (1.46, .075 * s, 1.13), (1.52, .04 * s, 1.14)], [.09, .075, .04], c, 8)]
        for row, (n, rad, far, back) in enumerate(((9, .30, .15, .0), (10, .38, .22, -.16), (10, .42, .30, -.34))):      # the mane: three rows of locks
            for k in range(n):
                a = -1.45 + 3.0 * (k + .5 * (row % 2)) / n
                o = np.array([0, s * np.cos(a), np.sin(a)])
                p = np.array([1.06 + back, 0, 1.12 + .55 * back]) + rad * o
                tip = np.array([-.10 - far, 0, -.05 - .5 * far]) + .10 * o
                m.append(T([p, p + .45 * tip + .07 * o, p + .8 * tip + [0, 0, .05 * (-1) ** k], p + 1.15 * tip], [.085, .092, .065, .015], dk if (k + row) % 3 == 0 else c, 6, 2))
    m += [T([(.80, 0, .90), (1.02, 0, 1.12), (1.20, 0, 1.23), (1.30, 0, 1.24)], [.38, .34, .25, .14], c, 14, 2), T([(1.26, 0, 1.20), (1.44, 0, 1.19), (1.53, 0, 1.17)], [.13, .085, .05], c, 9, 2),
          T([(1.50, 0, 1.205), (1.56, 0, 1.19)], [.055, .035], dd, 7), T([(1.16, 0, 1.02), (1.34, 0, .96), (1.44, 0, .97)], [.14, .09, .04], c, 9, 2), T([(1.22, 0, 1.06), (1.38, 0, 1.045), (1.50, 0, .99)], [.07, .055, .025], (.33, .09, .06), 7),
          T([(-1.2, 0, .15), (-1.52, .05, .35), (-1.52, .1, .72), (-1.28, .12, .98), (-1.05, .1, .92), (-.98, .08, .76)], [.075, .055, .05, .05, .085, .12], c, 8, 4)]
    q, e = np.linspace(0, 1, 13), np.linspace(-1, 1, 9)                                                    # the shield, upright, its foot a blunt point
    half = 0.275 * np.where(q > 0.45, 1.0, np.sqrt(np.clip(1 - (np.maximum(0.45 - q, 0) / 0.45) ** 2.2, 0, 1)))
    y, x = half[:, None] * e, 0.05 * (1 - e ** 2)[None] * np.ones((13, 1))
    z = np.repeat((-.37 + .72 * q)[:, None], 9, 1)
    face, back = np.dstack([x, y, z]) + [1.55, 0, .44], np.dstack([x - .07, y, z]) + [1.55, 0, .44]
    edge = np.concatenate([face[:, 0], face[-1, 1:], face[-2::-1, -1]])
    m += [surface(face, (0.38, 0.235, 0.085), 0.15).painted("gilt", face.reshape(-1, 3)), surface(back, dk, 0.15), T(edge, np.full(len(edge), .036), c, 6)]
    at = lambda y, z, d=.055: (1.55 + d, y, .44 + z)                                                              # a sheaf of corn on it: bound in the middle, wide at head and foot
    for k in (-2, -1, 0, 1, 2):
        m.append(T([at(.050 * k, -.26 + .012 * k * k, .045), at(.016 * k, -.04), at(.060 * k, .19 - .012 * k * k, .045), at(.083 * k, .27 - .025 * k * k, .025)], [.020, .018, .030, .014], c, 6, 2))
    m.append(T([at(-.075, -.04, .06), at(0, -.04, .085), at(.075, -.04, .06)], [.028, .032, .028], c, 7))
    return Mesh.join(*m)


# --------------------------------------------------------------------------------------------------------- the hull
def _stations(wreck=False, least=-24.0, most=24.0, holes=True) -> np.ndarray:
    keep = [-24.0, 24.0, *STEPS, *([] if not holes else [x + s * w for x, _, w, _ in LOWER + UPPER for s in (-1, 1)]), *([] if not wreck else [x + d for x in BROKEN[0] for d in (-.02, .02)])]
    xs = np.unique(np.round([k for k in keep if least <= k <= most] + [least, most], 4))
    out = [xs[0]]
    for b in xs[1:]:
        big = 0.45 if b > 17 or b < -20 else 0.75
        n = max(1, int(np.ceil((b - out[-1]) / big)))
        out += list(np.linspace(out[-1], b, n + 1)[1:])
    return np.array(out)


ROWS = [-4.30, -4.285, -4.24, -4.15, -4.0, -3.7, -3.3, -2.8, -2.2, -1.6, -1.0, -0.5, -0.1, 0.42, 0.8, 1.35, 1.75, 2.15, 2.42, 2.9, 3.40, 3.77, 4.14, 4.46, 4.74]


def _skin(wreck=False, least=-24.0, most=24.0) -> list[Mesh]:
    """The planking, both sides, open where the ports are."""
    xs = _stations(wreck, least, most)
    parts = []
    cuts = [k for k in STEPS if least < k < most] if not wreck else ([21.6] if most > 21.6 else [])
    edges = [least, *sorted(cuts), most]
    for lo, hi in zip(edges[:-1], edges[1:]):
        x = xs[(xs >= lo - 1e-6) & (xs <= hi + 1e-6)]
        inner = np.clip(x, lo + 1e-3, hi - 1e-3)
        tp = top(inner, wreck)
        tp = np.where(x > hi - 1e-6, top(hi - 1e-3, wreck), tp)
        n = max(3, int(np.ceil((tp.max() - 4.74) / 0.7)) + 1)
        q = np.concatenate([np.tile(ROWS, (len(x), 1)), 4.74 + (tp - 4.74)[:, None] * np.linspace(0, 1, n)[1:]], 1)
        X = np.repeat(x[:, None], q.shape[1], 1)
        mid_x, mid_q = 0.5 * (X[1:, 1:] + X[:-1, :-1]), 0.5 * (q[1:, 1:] + q[:-1, :-1])
        hole = np.zeros(mid_x.shape, bool)
        for c, sill, w, h in LOWER + UPPER:
            hole |= (np.abs(mid_x - c) < w) & (mid_q > sill) & (mid_q < sill + h)
        for side in (1, -1):
            p = hull(X, q, side)
            for a, b, what, col in ((0, len(ROWS), "wreck" if wreck else "hull", WET if wreck else TAR), (len(ROWS) - 1, q.shape[1], "wreck" if wreck else "red side", WET if wreck else RED)):
                m = surface(p[:, a:b], col, 0.27 if wreck else (0.10 if what == "hull" else 0.14))
                nn = (normal(X[:, a:b], q[:, a:b]) * [1, side, 1]).reshape(-1, 3)
                m.n = nn
                keep = ~hole[:, a:b - 1].reshape(-1)
                m.f = m.f[np.concatenate([keep, keep])]
                parts.append(m.painted(what, np.stack([X[:, a:b], q[:, a:b], p[:, a:b, 2]], -1).reshape(-1, 3)))
    return parts


def _band(xs, q0, q1, out, color, paint=None, shine=0.1, side=None, base=0.0) -> list[Mesh]:
    """A plank standing ``out`` metres from the side between two heights (numbers, or one for each station)."""
    xs = np.asarray(xs, float)
    q0, q1 = np.broadcast_to(np.asarray(q0, float), xs.shape), np.broadcast_to(np.asarray(q1, float), xs.shape)
    parts = []
    for s in (1, -1) if side is None else (side,):
        a, b, a1, b1 = hull(xs, q0, s, base - 0.02), hull(xs, q1, s, base - 0.02), hull(xs, q0, s, base + out), hull(xs, q1, s, base + out)
        for p, u, v in ((np.stack([a1, b1], 1), q0, q1), (np.stack([a, a1], 1), q0, q0 + 0.05), (np.stack([b, b1], 1), q1, q1 + 0.05)):
            m = surface(p, color, shine)
            if paint == "frieze":
                h = np.maximum(q1 - q0, 0.05) / 2
                m.painted(paint, np.stack([np.repeat(xs / h.mean() / 2, 2), np.tile([-1.0, 1.0] if u is q0 and v is q1 else [1.0, 1.0], len(xs)), np.repeat(h, 2)], 1))
            elif paint:
                m.painted(paint, np.stack([np.repeat(xs, 2), np.stack([u, v], 1).reshape(-1) if paint != "hull" else np.stack([u, v], 1).reshape(-1) + 0.14, p[..., 2].reshape(-1)], 1))
            parts.append(m)
    return parts


def _along(lo, hi, step=0.7):
    return np.linspace(lo, hi, max(2, int(np.ceil((hi - lo) / step)) + 1))


def _keel(wreck=False) -> list[Mesh]:
    """Keel, stem, sternpost and rudder."""
    col, paint = (WET, "wreck") if wreck else (TAR, "hull")
    q = np.linspace(-4.3, 5.1, 30)
    stem = np.stack([_stem(q), 0 * q, lift(24, q)], 1)
    line = np.concatenate([[(-23.2, 0, -4.3)], stem])
    d = np.gradient(line, axis=0)
    d /= np.linalg.norm(d, axis=1, keepdims=True)
    n = np.stack([d[:, 2], 0 * d[:, 0], -d[:, 0]], 1)
    n[0] = [0, 0, -1]
    deep = np.interp(np.arange(len(line)), [0, 2, len(line) - 1], [0.5, 0.5, 0.42])[:, None]
    parts = []
    for s in (0.18, -0.18):
        g = np.stack([line + [0, s, 0] - 0.12 * n, line + [0, s, 0] + deep * n], 1)
        m = surface(g, col, 0.08)
        parts.append(m.painted(paint, np.stack([m.v[:, 0] + m.v[:, 2], m.v[:, 2], m.v[:, 2]], 1)))
    g = np.stack([line + [0, 0.18, 0] + deep * n, line - [0, 0.18, 0] + deep * n], 1)
    m = surface(g, col, 0.08)
    parts.append(m.painted(paint, m.v[:, [0, 1, 2]]))
    zs = np.array([-4.75, 1.0, 3.85])
    xp = np.array([-23.1, -24.05, -24.45])
    for s in (0.17, -0.17):                                                                    # the sternpost, then the rudder hung on it
        for a, b, z in ((xp + 0.3, xp - 0.28, zs), (xp - 0.33, xp - np.array([2.0, 1.15, 0.75]), zs)):
            m = surface(np.stack([np.stack([a, 0 * a + s, z], 1), np.stack([b, 0 * b + s * 0.8, z], 1)], 1), col, 0.08)
            parts.append(m.painted(paint, np.stack([m.v[:, 2], m.v[:, 0], m.v[:, 2]], 1)))
    b = xp - np.array([2.0, 1.15, 0.75])
    m = surface(np.stack([np.stack([b, 0 * b + 0.136, zs], 1), np.stack([b, 0 * b - 0.136, zs], 1)], 1), col, 0.08)
    parts.append(m.painted(paint, m.v[:, [2, 1, 2]]))
    if not wreck:
        for z in (-3.6, -1.7, 0.2, 1.9, 3.3):                                                  # its irons
            x = np.interp(z, zs, xp)
            parts.append(box((1.5, 0.42, 0.10), (x - 0.35, 0, z), (0.06, 0.055, 0.05), 0.15))
    return parts


def _ports(rows, lids, guns, wreck=False, inside=True) -> list[Mesh]:
    """What is at each port: the thickness of the side, the dark behind it, the lid, the gun."""
    parts = []
    frame, dark, lid, inner, own_l, own_o, thick, strap = [], [], [], [], [], [], [], []
    lids_shut, own_s, thick_s = [], [], []
    for x, sill, w, h in rows:
        for side in (1, -1):
            c = hull(np.array([x - w, x + w, x + w, x - w]), np.array([sill, sill, sill + h, sill + h]), side)
            n = normal(x, sill + h / 2) * [1, side, 1]
            for i in range(4):
                a, b = c[i], c[(i + 1) % 4]
                e = hull(np.full(5, x + w if i == 1 else x - w), sill + h * np.linspace(0, 1, 5)[::1 if i == 1 else -1], side) if i % 2 else np.array([a, b])      # the sides follow the swell of the planking
                frame += [[e[j], e[j + 1], b - 0.42 * n, a - 0.42 * n] for j in range(len(e) - 1)]
                dark.append([a - 0.42 * n, b - 0.42 * n, b - 1.7 * n, a - 1.7 * n])
            dark.append(list(c - 1.7 * n))
            up = (c[3] + c[2] - c[0] - c[1])
            H = np.linalg.norm(up) / 2
            up /= np.linalg.norm(up)
            along = (c[1] - c[0]) / (2 * w)
            if lids == "open":
                g = np.random.default_rng(int(1000 * (x + 30) + 7 * side + 100 * sill))
                a = np.radians(121 + g.uniform(-6, 6))
                d = -np.cos(a) * up + np.sin(a) * n
                top_l, top_r = c[3] + 0.09 * n + 0.03 * up, c[2] + 0.09 * n + 0.03 * up
                nn = np.cross(along, d)
                nn = nn / np.linalg.norm(nn)
                nn = nn if nn @ (n * np.cos(a - np.pi / 2) - up * np.sin(a - np.pi / 2)) > 0 else -nn       # the side that was within
                f = [top_l, top_r, top_r + (H + 0.05) * d, top_l + (H + 0.05) * d]
                inner.append(f)
                own_l.append([[-1, 1, w], [1, 1, w], [1, -1, w], [-1, -1, w]])
                lid.append([k - 0.09 * nn for k in f])
                own_o.append([[x - w, sill + h, 9], [x + w, sill + h, 9], [x + w, sill, 9], [x - w, sill, 9]])
                thick.append(-0.09 * nn)
                for k in (0.22, 0.78):
                    p = top_l * (1 - k) + top_r * k - 0.10 * nn
                    strap.append([p - 0.03 * along, p + 0.03 * along, p + 0.03 * along + 0.8 * H * d, p - 0.03 * along + 0.8 * H * d])
                parts.append(ropes([[f[3 - j], hull(x + e * w * 0.45, sill + h + 0.62, side, 0.02)] for j, e in ((0, -1), (1, 1))], 0.013, (0.15, 0.115, 0.075)))
            elif lids == "shut":
                lids_shut.append(c + 0.05 * n)
                own_s.append([[x - w, sill, c[0][2]], [x + w, sill, c[0][2]], [x + w, sill + h, c[2][2]], [x - w, sill + h, c[2][2]]])
                thick_s.append(-0.10 * n)
                for k in (0.22, 0.78):
                    p = c[3] * (1 - k) + c[2] * k + 0.055 * n + 0.10 * up
                    strap.append([p - 0.03 * along, p + 0.03 * along, p + 0.03 * along - 0.75 * H * up, p - 0.03 * along - 0.75 * H * up])
            if guns and lids == "open":
                parts.append(_cannon(hull(x, sill + 0.40 * h, side) - 0.55 * n, [0.35 * n[0], n[1], 0.02], 1.55, seg=12))
    f = np.array(frame)
    parts.append(quads(f, WET if wreck else (0.36, 0.055, 0.04), 0.05))
    d = np.array(dark) if inside else np.zeros((5, 4, 3))
    n = len(d)
    deep = np.where(np.arange(n)[:, None] % 5 == 4, 1.3, [[0, 0, 1.3, 1.3]])
    own = d.copy()
    own[..., 2] = deep
    own[..., 1] = d[..., 2]
    parts.append(quads(d, (0.055, 0.04, 0.03) if wreck else (0.11, 0.07, 0.045), 0.0, "inside", own))
    if inner:
        parts += [quads(inner, RED, 0.12, "lid", own_l), slabs(lid, -0.0 * np.array(thick), TAR, 0.10, "hull", own_o)]
        p = np.array(inner)
        t = np.array(thick)[:, None]
        parts.append(quads(np.concatenate([np.stack([p[:, i], p[:, (i + 1) % 4], p[:, (i + 1) % 4] + t[:, 0], p[:, i] + t[:, 0]], 1) for i in range(4)]), (0.20, 0.10, 0.06)))
    if lids_shut:
        parts.append(slabs(lids_shut, thick_s, TAR, 0.10, "hull", own_s, edge=(0.03, 0.02, 0.015)))
    if strap:
        parts.append(quads(strap, (0.05, 0.045, 0.04), 0.15))
    return parts


def _cannon(at, way, long, full=False, seg=12, size=1.0) -> Mesh:
    """A bronze barrel whose muzzle is ``long`` metres from ``at`` along ``way``; ``full``: the whole gun with its breech."""
    prof = [(0.150, 0.0), (0.145, 0.45), (0.165, 0.46), (0.165, 0.50), (0.143, 0.51), (0.135, 0.80), (0.150, 0.81), (0.150, 0.84), (0.133, 0.85), (0.165, 0.95), (0.185, 0.975), (0.165, 1.0)]
    p = np.array([(r, long * k) for r, k in prof])
    if size != 1:
        m = _cannon((0, 0, 0), way, long, full, seg)
        return Mesh(m.v * size + np.asarray(at, float), m.f, m.n, m.c, m.s, m.o, m.m)
    if full:
        p = np.concatenate([[(0.001, -0.28), (0.06, -0.25), (0.045, -0.18), (0.20, -0.10), (0.225, 0.0), (0.225, 0.05), (0.20, 0.07), (0.185, 0.8), (0.205, 0.82), (0.205, 0.88), (0.175, 0.9)],
                            [(r, 1.0 + (long - 1.0) * k) for r, k in prof]])
    m = lathe(at, p, BRONZE, seg, 0.20, None, way)
    bore = lathe(at, [(0.165, long), (0.092, long + 0.004), (0.084, long - 0.01), (0.078, long - 0.1), (0.001, long - 0.35)], (0.030, 0.024, 0.018), seg, 0.0, None, way)
    bore.c[: 2 * (seg + 1)] = BRONZE
    return Mesh.join(m, bore)


# --------------------------------------------------------------------------------------------------------- the stern
def _transom(y, q, out=0.0):
    """A point of the flat stern, ``y`` metres to port of the middle."""
    y, q = np.broadcast_arrays(np.asarray(y, float), np.asarray(q, float))
    p = np.stack([_post(q), y, lift(-24, q)], -1)
    return p + out * np.array([-0.941, 0.0, -0.339])


T_RIGHT, T_UP, T_OUT = np.array([0.0, -1.0, 0.0]), np.array([-0.339, 0.0, 0.941]), np.array([-0.941, 0.0, -0.339])


def _width(q):
    return _hull(np.full(np.shape(q), -24.0), np.asarray(q, float))[..., 1]


def _stern(wreck=False) -> list[Mesh]:
    parts = []
    hi = 6.6 if wreck else 11.3
    q = np.concatenate([np.linspace(-2.2, 1.9, 9), np.linspace(1.9, hi, 14)[1:]])
    v = np.linspace(-1, 1, 11)
    w = _width(q)
    p = _transom(w[:, None] * v[None], q[:, None])
    if wreck:
        p[-1, :, 2] += [0.2, -0.5, 0.3, -0.7, 0.1, -0.3, 0.5, -0.6, 0.2, -0.4, 0.3]
    for a, b, col, what in ((0, 9, TAR, "hull"), (8, len(q), RED, "red side")):
        m = surface(p[a:b], WET if wreck else col, 0.1)
        parts.append(m.painted("wreck" if wreck else what, np.stack([p[a:b, :, 1], np.repeat(q[a:b, None], 11, 1), p[a:b, :, 2]], -1).reshape(-1, 3)))
    for y in (1.75, -1.75):                                                                 # the two ports for chasers
        c = _transom([y + 0.42, y - 0.42, y - 0.42, y + 0.42], [0.95, 0.95, 1.72, 1.72], 0.03)
        parts.append(quads([c], (0.025, 0.018, 0.013)))
        if not wreck:
            f = [c[3], c[2], c[2] + [-0.72, 0, 0.30], c[3] + [-0.72, 0, 0.30]]
            parts += [quads([f], RED, 0.12, "lid", [[[-1, 1, .4], [1, 1, .4], [1, -1, .4], [-1, -1, .4]]]), quads([np.array(f) + [0.03, 0, 0.07]], TAR)]
    if wreck:
        return parts
    def rail(q, h, out, col=GOLD, paint="gilt", over=0.12):
        w = float(_width(q)) + over
        a = [_transom(w, q, k) for k in (0, out)] + [_transom(-w, q, k) for k in (0, out)]
        u = T_UP * h
        f = [[a[1], a[3], a[3] + u, a[1] + u], [a[0], a[2], a[3], a[1]], [a[0] + u, a[2] + u, a[3] + u, a[1] + u], [a[0], a[1], a[1] + u, a[0] + u], [a[2], a[3], a[3] + u, a[2] + u]]
        own = None
        if paint == "frieze":
            own = np.zeros((5, 4, 3)) + [0, 1, h / 2]
            own[0] = [[0, -1, h / 2], [2 * w / h, -1, h / 2], [2 * w / h, 1, h / 2], [0, 1, h / 2]]
        parts.append(quads(f, col, 0.3 if paint == "gilt" else 0.12, paint, own))
    for q, h, out in ((1.86, .13, .20), (2.02, .06, .13), (3.86, .12, .34), (4.02, .07, .24), (5.62, .11, .26), (6.14, .09, .20), (8.96, .11, .26), (9.42, .08, .18), (11.02, .12, .26)):
        rail(q, h, out)
    rail(5.74, .40, .10, BLUE, "frieze", 0.02)
    rail(9.07, .35, .10, GREEN, "frieze", 0.02)
    rail(11.14, .30, .10, RED, "frieze", 0.02)
    for q0, q1, cols in ((2.10, 3.84, (GREEN, RED, BLUE)), (9.52, 11.0, (BLUE, GREEN, RED)), (4.10, 5.6, (RED, RED, RED))):         # coloured panels behind the figures
        w = float(_width((q0 + q1) / 2)) - 0.05
        e = np.linspace(w, -w, 9)
        for k in range(8):
            c = _transom([e[k], e[k + 1], e[k + 1], e[k]], [q0, q0, q1, q1], 0.03)
            parts.append(quads([c], cols[min(k, 7 - k) % 3], 0.1, "red side"))
            for y in (e[k], e[k + 1]):
                parts.append(quads([_transom([y - .035, y + .035, y + .035, y - .035], [q0, q0, q1, q1], 0.06)], GOLD, 0.3, "gilt"))
    for k, y in enumerate(np.linspace(3.25, -3.25, 8)):                                       # Gideon's warriors
        parts.append(put(_figure("warrior", k), _transom(y, 2.12, 0.10), T_RIGHT, T_UP, 1.68, [-1, 0, 0]))
    for k, y in enumerate(np.linspace(2.85, -2.85, 6)):                                       # the great cabin's windows, a figure between each two
        c = _transom([y + .36, y - .36, y - .36, y + .36], [4.38, 4.38, 5.42, 5.42], 0.07)
        parts.append(quads([c], (0.10, 0.13, 0.15), 0.75, "glass", [[[0, 0, 0], [.72, 0, 0], [.72, 1.04, 0], [0, 1.04, 0]]]))
        for a, b in ((0, 1), (1, 2), (2, 3), (3, 0)):
            parts.append(bar(c[a], c[b], T_UP if a % 2 == 0 else T_RIGHT, 0.12, 0.08, GOLD, 0.3))
    for k, y in enumerate(np.linspace(3.42, -3.42, 7)):
        parts.append(put(_figure("term", 20 + k), _transom(y, 4.10, 0.08), T_RIGHT, T_UP, 1.50, [-1, 0, 0]))
    # the arms of the kingdom, two lions holding them
    s = np.array([(-1, 1), (0, 1.0), (1, 1), (1, 0.45), (1, -0.1), (0.82, -0.55), (0.48, -0.86), (0, -1.0), (-0.48, -0.86), (-0.82, -0.55), (-1, -0.1), (-1, 0.45)], float)
    r = np.linspace(0, 1, 7)[1:]
    g = np.concatenate([[[0.0, 0.0]], (r[:, None, None] * s[None]).reshape(-1, 2)])
    P = _transom(-0.98 * g[:, 0], 7.30 + 1.10 * g[:, 1], 0.12) + (0.26 * (1 - (g ** 2).max(1)))[:, None] * T_OUT
    k = len(s)
    f = [[0, 1 + i, 1 + (i + 1) % k] for i in range(k)]
    for j in range(len(r) - 1):
        for i in range(k):
            a, b, c, d = 1 + j * k + i, 1 + j * k + (i + 1) % k, 1 + (j + 1) * k + (i + 1) % k, 1 + (j + 1) * k + i
            f += [[a, d, c], [a, c, b]]
    n = T_OUT + 0.35 * np.stack([0 * g[:, 0], -g[:, 0], g[:, 1]], 1)
    parts.append(Mesh(P, np.array(f), n / np.linalg.norm(n, axis=1, keepdims=True), np.tile(GOLD, (len(P), 1)), np.full(len(P), 0.2)).painted("arms", np.concatenate([g, np.full((len(g), 1), 0.98)], 1)))
    ring = _transom(-1.03 * s[:, 0], 7.30 + 1.15 * s[:, 1], 0.14)
    parts.append(tube(np.concatenate([ring, ring[:1]]), 0.075, GOLD, 6, 0.35, "gilt"))
    crown = [(x, 8.52 + .10 * abs(x), .10, x, 8.45, .09, 0, GOLD) for x in np.linspace(-.55, .55, 5)] + [(-.6, 8.42, .08, .6, 8.42, .08, .05, GOLD), (-.45, 8.60, .06, 0, 8.86, .06, .03, GOLD), (.45, 8.60, .06, 0, 8.86, .06, .03, GOLD), (0, 8.86, .08, 0, 8.86, .08, .06, GOLD)]
    crown = [(a, b - 8.42, c, d, e - 8.42, *z) for a, b, c, d, e, *z in crown]
    parts.append(put(relief(crown, 0.06, "gilt", 0.35), _transom(0, 8.44, 0.12), T_RIGHT, T_UP, 1.0, [-1, 0, 0]))
    for side in (1, -1):
        parts.append(put(_figure("lion", 0), _transom(1.92 * side, 6.24, 0.14), T_RIGHT * side, T_UP, 2.62, [-1, 0, 0]))
        parts.append(put(_figure("hercules", 40 + side), _transom(3.18 * side, 6.24, 0.10), T_RIGHT, T_UP, 2.35, [-1, 0, 0]))
    for k, y in enumerate(np.linspace(2.45, -2.45, 7)):
        parts.append(put(_figure("cherub" if k % 2 else "warrior", 50 + k), _transom(y, 9.52, 0.08), T_RIGHT, T_UP, 1.42, [-1, 0, 0]))
    # the crest: the king and his griffins on an arched board, scrolls running down from it
    u = np.linspace(-1, 1, 25)
    w = float(_width(11.44)) + 0.05
    arch = 11.44 + 0.05 + 0.86 * (1 - np.abs(u) ** 2.1) ** 0.9
    m = surface(np.stack([_transom(-w * u, 11.40), _transom(-w * u, arch)], 1), RED, 0.12)
    parts.append(m.painted("frieze", np.stack([np.repeat(u * w / 0.45, 2), np.tile([-1.0, 0.9], 25), np.full(50, 0.45)], 1)))
    parts.append(tube(_transom(-w * u, arch, 0.05), 0.085, GOLD, 6, 0.35, "gilt"))
    parts.append(put(_figure("king", 5), _transom(0, 11.40, 0.10), T_RIGHT, T_UP, 1.20, [-1, 0, 0]))
    for side in (1, -1):
        parts.append(put(_figure("griffin", 0), _transom(0.80 * side, 11.36, 0.12), T_RIGHT * side, T_UP, 1.10, [-1, 0, 0]))
        t = np.linspace(0, 4.2 * np.pi, 34)
        c = np.stack([side * (1.75 + 0.30 * np.exp(-t / 9) * np.cos(t)), 11.66 + 0.24 * np.exp(-t / 9) * np.sin(t)], 1)
        parts.append(tube(_transom(c[:, 0], c[:, 1], 0.12), np.linspace(0.075, 0.03, 34), GOLD, 5, 0.35, "gilt"))
        for q, h, kind, sd in ((2.0, 1.75, "warrior", 60), (4.1, 1.5, "term", 62), (6.2, 2.45, "hercules", 64), (9.5, 1.5, "warrior", 66)):      # figures that stand on the corners
            at = _transom(side * (float(_width(q + h / 2)) + 0.06), q, 0.02)
            parts.append(put(_figure(kind, sd + (side > 0)), at, [side * 0.72, -0.72, 0], T_UP, h, [-1, side, 0]))
    # the lantern
    at = _transom(0, 12.15, 0.55)
    parts += [tube([_transom(0, 11.2, 0.1), at + [0.1, 0, -.35], at], 0.06, GOLD, 6, 0.35),
              lathe(at, [(.02, 0), (.30, .10), (.38, .16), (.38, .22), (.30, .24)], GOLD, 8, 0.35, "gilt"),
              lathe(at, [(.29, .24), (.42, 1.10)], (0.30, 0.31, 0.24), 8, 0.8, "glass"), lathe(at, [(.47, 1.08), (.47, 1.16), (.34, 1.34), (.13, 1.48), (.10, 1.62), (.15, 1.70), (.02, 1.86)], GOLD, 8, 0.4, "gilt")]
    for a in np.arange(8) * np.pi / 4:
        d = np.array([-np.sin(a) * 0 + np.cos(a), np.sin(a), 0])
        parts.append(ropes([[at + .30 * d + [0, 0, .24], at + .43 * d + [0, 0, 1.12]]], 0.028, GOLD))
    parts.append(tube([(-27.0, 0.0, 12.4), (-29.1, 0, 21.4)], [0.10, 0.05], PINE, 7, 0.1, "spar"))
    parts.append(lathe((-29.1, 0, 21.4), [(.05, 0), (.12, .06), (.02, .18)], GOLD, 7, 0.4))
    return parts


def _gallery(side) -> list[Mesh]:
    """A quarter gallery of two storeys, hung on the side of the sterncastle."""
    parts = []
    for lo, hi, q0, q1, far, seed in ((-24.0, -16.2, 4.25, 5.95, 1.02, 100), (-24.0, -18.6, 7.05, 8.70, 0.88, 120)):
        xs = np.concatenate([_along(lo, hi - 1.2, 0.6), hi - 1.2 + 1.2 * np.sin(np.linspace(0, np.pi / 2, 6)[1:])])
        off = far * np.where(xs > hi - 1.2, np.sqrt(np.maximum(1 - ((xs - hi + 1.2) / 1.2) ** 2, 0)), 1)
        off = np.maximum(off, 0.02)
        base = hull(xs, np.full(len(xs), (q0 + q1) / 2), side)
        n = normal(xs, np.full(len(xs), (q0 + q1) / 2)) * [1, side, 0]
        n /= np.linalg.norm(n, axis=1, keepdims=True)
        def at(k, q):                                                                             # the wall stands upright; k is the share of its full width
            p = base + (off * k)[:, None] * n
            return np.stack([p[:, 0], p[:, 1], lift(xs, np.full(len(xs), float(q)))], 1)
        s = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(base + off[:, None] * n, axis=0), axis=1))])
        def ring(k0, qa, k1, qb, col, paint=None, shine=0.12):
            m = surface(np.stack([at(k0, qa), at(k1, qb)], 1), col, shine)
            if paint == "frieze":
                h = abs(qb - qa) / 2
                m.painted(paint, np.stack([np.repeat(s / h / 2, 2), np.tile([-1.0, 1.0], len(s)), np.full(2 * len(s), h)], 1))
            elif paint:
                m.painted(paint, np.stack([np.repeat(s, 2), np.tile([0.0, float(np.hypot(qb - qa, (k1 - k0) * far))], len(s)), np.zeros(2 * len(s))], 1))
            parts.append(m)
        ring(0.0, q0 - 0.78, 0.45, q0 - 0.50, BLUE if seed == 100 else GREEN, "red side")
        ring(0.45, q0 - 0.50, 1.0, q0 - 0.12, RED, "red side")
        for a, b, k in ((q0 - 0.12, q0 + 0.02, 1.12), (q1 - 0.06, q1 + 0.10, 1.16), (q0 - 0.54, q0 - 0.46, 0.54)):
            ring(k, a, k, b, GOLD, "gilt", 0.3)
            ring(k - 0.2, a, k, a, GOLD, "gilt", 0.3)
            ring(k - 0.2, b, k, b, GOLD, "gilt", 0.3)
            parts.append(quads([[at(k - 0.2, a)[0], at(k, a)[0], at(k, b)[0], at(k - 0.2, b)[0]]], GOLD, 0.1))      # their after ends
        ring(1.0, q0, 1.0, q0 + 0.42, BLUE if seed == 100 else RED, "frieze")
        ring(1.0, q0 + 0.42, 1.0, q1, RED, "red side")
        ring(1.14, q1 + 0.10, 0.45, q1 + 0.55, (0.33, 0.070, 0.050), "shingle")
        ring(0.45, q1 + 0.55, 0.0, q1 + 0.85, (0.33, 0.070, 0.050), "shingle")
        prof = [(0.0, q0 - 0.78), (0.45, q0 - 0.50), (1.0, q0 - 0.12), (1.0, q1), (0.45, q1 + 0.55), (0.0, q1 + 0.85)]      # its after end, boarded up
        e = np.array([at(k, q)[0] for k, q in prof] + [at(0.0, q)[0] for _, q in prof])
        parts.append(quads([[e[i], e[i + 1], e[i + 7], e[i + 6]] for i in range(5)], RED, .1, "red side", [[[e[k][1], e[k][2], e[k][2]] for k in (i, i + 1, i + 7, i + 6)] for i in range(5)]))
        wall, up = at(1.0, q0), np.array([0, 0, 1.0])
        L = s[-4]
        count = int(L / 1.15)
        for k in range(count + 1):
            d = 0.12 + (L - 0.24) * k / count
            p = np.array([np.interp(d, s, wall[:, j]) for j in range(3)])
            q = np.array([np.interp(d + 0.1, s, wall[:, j]) for j in range(3)])
            t = (q - p) / np.linalg.norm(q - p)
            nn = np.cross(t, up) if np.cross(t, up)[1] * side > 0 else -np.cross(t, up)
            if min(abs(np.interp(d, s, xs) - x) for x in ((-17.5, -23.5) if seed == 100 else (-19.7, -23.5))) > .85:               # not behind a turret
                parts.append(put(_figure("term" if k % 2 else "warrior", seed + k + 40 * (side > 0)), p + 0.03 * nn, t if np.cross(t, up)[1] * side > 0 else -t, up, q1 - q0 - 0.05, nn))
            parts.append(put(_figure("lion", 0, 0.09), p - [0, 0, 0.60] - 0.10 * nn, t, up + 0.5 * nn, 0.50, nn))                      # the corbels under the floor
            if k < count:
                m = p + t * L / count / 2 + [0, 0, 0.50] + 0.03 * nn
                w, h = 0.26, q1 - q0 - 0.72
                c = np.array([m - w * t, m + w * t, m + w * t + h * up, m - w * t + h * up])
                parts.append(quads([c], (0.10, 0.13, 0.15), 0.75, "glass", [[[0, 0, 0], [2 * w, 0, 0], [2 * w, h, 0], [0, h, 0]]]))
                for a, b in ((0, 1), (1, 2), (2, 3), (3, 0)):
                    parts.append(bar(c[a], c[b], nn, 0.07, 0.10, GOLD, 0.3))
        for x, r, z0, z1 in (((-17.5, .50, q0 - .1, q1 + .30), (-23.5, .50, q0 - .1, q1 + .30)) if seed == 100 else ((-19.7, .44, q0 - .1, q1 + .35), (-23.5, .44, q0 - .1, q1 + .35))):      # turrets with onion caps
            k = np.interp(x, xs, np.arange(len(xs)))
            c = np.array([np.interp(k, np.arange(len(xs)), (base + (off * 0.86)[:, None] * n)[:, j]) for j in range(3)])
            zz, zt = float(lift(x, z0)), float(lift(x, z1))
            c = np.array([c[0], c[1], 0.0])
            parts += [lathe(c, [(.04, zz - .72), (.10, zz - .66), (.08, zz - .58), (r * .7, zz - .34), (r * .8, zz - .26), (r * 1.1, zz - .06), (r * 1.1, zz + .06)], GOLD, 12, 0.3, "gilt"), lathe(c, [(r, zz + .06), (r, zt - .1)], RED, 12, 0.12, "red side"),
                      lathe(c, [(r * 1.16, zt - .1), (r * 1.16, zt + .04), (r * 1.0, zt + .10)], GOLD, 12, 0.3, "gilt"),
                      lathe(c, [(r * 1.12, zt + .08), (r * 1.02, zt + .22), (r * .92, zt + .42), (r * .70, zt + .62), (r * .36, zt + .80), (r * .17, zt + 1.0), (.045, zt + 1.35)], (0.33, 0.070, 0.050), 12, 0.15, "shingle"),
                      lathe(c, [(.04, zt + 1.32), (.10, zt + 1.42), (.02, zt + 1.62)], GOLD, 8, 0.4)]
            tall = min(zt - zz - .52, 1.35)
            parts.append(lathe(c, [(r * 1.02, zt - .34 - tall), (r * 1.10, zt - .30 - tall), (r * 1.10, zt - .22 - tall), (r * 1.02, zt - .18 - tall)], GOLD, 12, 0.3, "gilt"))
            for k, a in enumerate((-1.25, 0, 1.25)):                                                # three to a turret, standing clear of one another
                o = np.array([0.0, side, 0.0]) * np.cos(a) + np.array([1.0, 0, 0]) * np.sin(a)
                parts.append(put(_figure("term", seed + k + 3 * (x < -21) + 2 * (side > 0)), c + r * 0.99 * o + [0, 0, zt - .18 - tall], np.cross(up, o), up, tall, o))
    return parts


# ------------------------------------------------------------------------------------------------- rails, decks, beakhead
def _sides() -> list[Mesh]:
    """Wales, mouldings, the painted bands and figures of the upperworks."""
    parts = []
    xs = _stations(holes=False)
    for a, b, out in WALES:
        parts += _band(xs, a, b, out, WALE, "hull", 0.10)
    parts += _band(xs[xs < 21.7], 4.74, 4.84, 0.16, GOLD, "gilt", 0.3)
    tops = [(-24.0, -19.0), (-19.0, -13.2), (-13.2, -4.5), (-4.5, 12.6), (12.6, 21.6)]
    for k, (lo, hi) in enumerate(tops):
        x = _along(lo, hi, 0.6)
        t = top(np.clip(x, lo + 1e-3, hi - 1e-3))
        waist = k == 3
        parts += _band(x, t - 0.02, t + 0.10, 0.10, TAR if waist else (0.30, 0.058, 0.043), "red side", 0.12)
        for s in (1, -1):                                                                         # the cap of the rail, laid flat
            a, b = hull(x, t + 0.10, s, 0.14), hull(x, t + 0.10, s, -0.24)
            m = surface(np.stack([a, b], 1), (0.42, 0.30, 0.19), 0.08)
            parts.append(m.painted("deck", np.stack([m.v[:, 0], m.v[:, 1], m.v[:, 2]], 1)))
        parts += _band(x, t - 0.36, t - 0.28, 0.07, GOLD, "gilt", 0.3)
        if not waist:
            parts += _band(x, t - 0.88, t - 0.42, 0.03, (BLUE, GREEN, BLUE, RED, GREEN)[k], "frieze", 0.12)
            parts += _band(x, t - 1.0, t - 0.92, 0.07, GOLD, "gilt", 0.3)
        else:
            parts += _band(x, t - 0.90, t - 0.82, 0.06, GOLD, "gilt", 0.3)
        if k in (1, 2):                                                                            # figures along the quarterdeck and the poop
            n = int((hi - lo) / 0.95)
            for j in range(n):
                c = lo + (hi - lo) * (j + 0.5) / n
                q0 = 5.0 if k == 2 else 6.9
                h = float(top(c)) - 1.02 - q0
                if k == 1 and c < -15.2:
                    continue
                for s in (1, -1):
                    p, r = hull(c, q0, s, 0.03), hull(c + 0.2, q0, s, 0.03) - hull(c - 0.2, q0, s, 0.03)
                    parts.append(put(_figure("term" if j % 2 else "warrior", 200 + 13 * j + (s > 0)), p, r * s * -1, hull(c, q0 + 1, s) - hull(c, q0, s), min(h, 1.75), [0, s, 0]))
        x0 = lo
        if k:                                                                                       # a scroll where the rail steps down
            for s in (1, -1):
                hi_q, lo_q = float(top(x0 - 1e-3)), float(top(x0 + 1e-3))
                if hi_q > lo_q:
                    a = np.linspace(0, 1, 10)
                    parts.append(tube(hull(x0 + 1.5 * a, lo_q + 0.12 + (hi_q - lo_q) * (1 - a) ** 2.2, s, -0.04), np.linspace(0.11, 0.07, 10), GOLD, 6, 0.35, "gilt"))
                    parts.append(put(_figure("lion", 0, 0.06), hull(x0 + 0.45, lo_q + 0.12, s, 0.0), [1, 0, 0], [0, 0, 1], 1.0, [0, s, 0]))
    for s in (1, -1):
        hi_q, lo_q = 7.25, 6.0
        a = np.linspace(0, 1, 10)
        parts.append(tube(hull(12.6 - 1.4 * a, lo_q + 0.12 + (hi_q - lo_q) * (1 - a) ** 2.2, s, -0.04), np.linspace(0.11, 0.07, 10), GOLD, 6, 0.35, "gilt"))
    return parts


DECKS = ((-4.5, 12.6, 4.62), (12.6, 21.6, 6.22), (-13.2, -4.5, 6.65), (-19.0, -13.2, 8.35), (-24.0, -19.0, 9.95))


def _decks(wreck=False) -> list[Mesh]:
    """The decks that lie open to the sky, the inside of the bulwarks, the fronts of the castles, what stands on deck."""
    parts = []
    col, paint = (WET, "wreck") if wreck else (DECK, "deck")
    for lo, hi, q in (((-22.5, 21.6, 4.62),) if wreck else DECKS):
        x = _along(lo, hi, 1.0)
        w = _hull(x, np.full(len(x), q))[:, 1] - 0.22
        v = np.linspace(-1, 1, 7)
        p = np.stack([np.repeat(_hull(x, np.full(len(x), q))[:, :1], 7, 1), w[:, None] * v, lift(x, np.full(len(x), q))[:, None] + 0.12 * (1 - v ** 2)], -1)
        m = surface(p, col, 0.08)
        parts.append(m.painted(paint, m.v if not wreck else m.v[:, [0, 1, 2]]))
        for s in (1, -1):                                                                          # the bulwark's inner face, with its timbers
            t = top(np.clip(x, lo + 1e-3, hi - 1e-3), wreck)
            m = surface(np.stack([hull(x, np.full(len(x), q), s, -0.22), hull(x, t + 0.08, s, -0.22)], 1), WET if wreck else (0.33, 0.080, 0.058), 0.08)
            parts.append(m.painted("wreck" if wreck else "red side", np.stack([m.v[:, 0], m.v[:, 2], m.v[:, 2]], 1)))
            for c in np.arange(lo + 0.5, hi - 0.2, 1.1):
                a, b = hull(c, q, s, -0.29), hull(c, float(top(c, wreck)) + 0.05, s, -0.29)
                parts.append(bar(a, b, [1, 0, 0], 0.16, 0.20, WET if wreck else OAK))
    deck = lambda x, q=4.62: float(lift(x, q)) + 0.12  # noqa: E731
    def hatch(x, y, lx, ly, q):
        z = deck(x, q)
        parts.append(box((lx + 0.3, ly + 0.3, 0.30), (x, y, z + 0.08), WET if wreck else OAK))
        m = quads([[(x - lx / 2, y - ly / 2, z + 0.24), (x + lx / 2, y - ly / 2, z + 0.24), (x + lx / 2, y + ly / 2, z + 0.24), (x - lx / 2, y + ly / 2, z + 0.24)]], (0.02, 0.015, 0.012) if wreck else (0.42, 0.33, 0.22), 0.05)
        parts.append(m if wreck else m.painted("grating", m.v))
    for h in ((9.8, 0, 2.4, 2.2, 4.62), (6.0, 0, 2.6, 2.4, 4.62), (2.2, 0, 2.4, 2.2, 4.62)):
        hatch(*h)
    if wreck:
        return parts
    hatch(-9.0, 0, 2.6, 1.8, 6.65)
    hatch(17.8, 0, 1.6, 1.4, 6.22)
    for x, qa, qb, face in ((12.6, 4.62, 6.22, -1), (-4.5, 4.62, 6.65, 1), (-13.2, 6.65, 8.35, 1), (-19.0, 8.35, 9.95, 1), (21.6, 4.75, 6.22, 1)):      # the fronts of the castles
        w = float(_hull(np.array(x), np.array((qa + qb) / 2))[1]) - 0.15
        za, zb = float(lift(x, qa)), float(lift(x, qb)) + 0.12
        X = float(_hull(np.array(x), np.array((qa + qb) / 2))[0]) + 0.05 * face
        parts.append(quads([[(X, -w, za), (X, w, za), (X, w, zb), (X, -w, zb)]], RED, 0.1, "red side", [[[-w, za, za], [w, za, za], [w, zb, zb], [-w, zb, zb]]]))
        parts.append(_box((0.34, 2 * w, 0.16), (X, 0, zb + 0.02), GOLD, 0.2))
        gate = 0.9 if x == 21.6 else 1.0 if w < 3.6 else 1.75
        doors = (gate, -gate)
        for y in doors:
            c = np.array([(X + 0.03 * face, y - .38, za + .05), (X + 0.03 * face, y + .38, za + .05), (X + 0.03 * face, y + .38, zb - .30), (X + 0.03 * face, y - .38, zb - .30)])
            parts.append(quads([c], (0.10, 0.055, 0.03), 0.05, "deck", c[:, [2, 1, 0]][None]))
            parts += [bar(c[a], c[b], [1, 0, 0], 0.12, 0.12, GOLD, 0.3) for a, b in ((1, 2), (2, 3), (3, 0))]
        for k, y in enumerate((0, 1.65, -1.65, w - 0.32, 0.32 - w) if x == 21.6 else (0, 2.55, -2.55, 0.85, -0.85) if w > 3.6 else (0,)):      # clear of the doors and the ladders
            parts.append(put(_figure("term", 300 + 7 * k + int(x)), (X + 0.04 * face, y, za + 0.1), [0, 1.0 * face, 0], [0, 0, 1], min(zb - za - 0.2, 1.6), [face, 0, 0]))
        if x not in (21.6,):                                                                        # a rail with turned posts over the break, a ladder at each side
            ys = np.linspace(-w + .1, w - .1, 15)
            x1 = X - 0.17 * face
            parts += [box((0.12, 2 * w, 0.09), (x1, 0, zb + 1.0), OAK)] + [lathe((x1, y, zb), [(.04, 0), (.07, .2), (.035, .5), (.06, .8), (.04, .98)], GOLD, 6, 0.3) for y in ys]
            for y in (w - 0.72, -w + 0.72) if x != 12.6 else ():
                a, b = np.array([X + 1.5 * face, y, za + 0.1]), np.array([X + 0.05 * face, y, zb])
                for d in (.36, -.36):
                    parts.append(bar(a + [0, d, 0], b + [0, d, 0], [0, 0, 1], 0.07, 0.22, OAK))
                parts += [box((0.24, 0.70, 0.04), a + (b - a) * k, DECK) for k in np.linspace(0.12, 0.92, 7)]
    # bitts, capstan, pumps, coils of rope, the small guns of the upper deck
    for x, q in ((14.8, 6.22), (0.2, 4.62), (11.6, 4.62)):
        z = deck(x, q)
        parts += [box((0.28, 0.28, 1.1), (x, y, z + 0.5), OAK) for y in (0.8, -0.8)] + [box((0.24, 2.3, 0.24), (x, 0, z + 0.8), OAK)]
    z = deck(-7.0, 6.65)
    parts.append(lathe((-6.2, 0, z), [(.45, 0), (.42, .25), (.26, .35), (.24, .9), (.42, .98), (.42, 1.25), (.05, 1.27)], OAK, 12))
    g = np.random.default_rng(4)
    for x, q in ((10.9, 4.62), (6.3, 4.62), (5.2, 4.62), (1.6, 4.62), (-2.6, 4.62), (14.2, 6.22), (17.0, 6.22), (-5.9, 6.65), (-9.1, 6.65), (-14.6, 8.35), (-17.6, 8.35)):      # coils of rope, on pins and on the deck under them
        w = float(_hull(np.array(x), np.array(q + .7))[1])
        for s in (1, -1):
            if g.random() < 0.55:
                t = np.linspace(0, 6 * np.pi, 36)
                rr = 0.16 + 0.22 * t / t[-1] + 0.02 * np.sin(2.3 * t)
                parts.append(tube(np.stack([x + rr * np.cos(t), s * (w - .95) + rr * np.sin(t), np.full(36, deck(x, q) + 0.02) + .03 * (t > 4 * np.pi)], 1), 0.034, (.30, .235, .145), 4, 0.02))
            y, z = s * (w - .40), deck(x, q) + 1.0
            if float(top(x)) - q > 1.1:
                parts.append(box((1.5, .14, .07), (x, y, z), OAK))                                    # a rack of pins with the falls hung on them
                for e in (-.55, -.2, .2, .55):
                    parts.append(tube([(x + e, y - .02 * s, z - .16), (x + e, y - .02 * s, z + .17)], .022, OAK, 4))
                    t = np.linspace(0, 2 * np.pi, 11)
                    long = g.uniform(.24, .42)
                    parts.append(tube(np.stack([x + e + .09 * np.sin(t), np.full(11, y - .09 * s), z - long + .06 + (long - .02) * np.cos(t)], 1), .040, (.30, .235, .145), 4, .02))
    for x, q in ((8.2, 4.62), (3.6, 4.62), (-1.2, 4.62), (-7.4, 6.65), (-10.9, 6.65)):
        for s in (1, -1):
            y, z = s * float(_hull(np.array(x), np.array(q + 0.62))[1]), deck(x, q) - 0.05
            parts.append(_carriage((x, y - 1.05 * s, z), s, z + 0.66, 0.68))
            p = [hull(x + a, q + b, s, 0.080) for a, b in ((-.27, .36), (.27, .36), (.27, .90), (-.27, .90))]
            parts += [quads([p], (0.02, 0.015, 0.012), 0.0)] + [bar(p[k], p[(k + 1) % 4], [0, s, 0], 0.07, 0.07, (0.33, 0.063, 0.045)) for k in range(4)]
    return parts


def _beak() -> list[Mesh]:
    """The beakhead: the knee under it, its grating, the rails with their emperors, the lion."""
    parts = []
    t = np.linspace(0, 1, 26)
    low = np.stack([_stem(0.9) + 0.35 + 8.0 * t ** 0.9, 0 * t, 1.6 + 1.5 * t + 3.3 * t ** 2.6], 1)
    q = np.array([-1.6, -0.9, -0.2])                                                               # its foot runs into the cutwater without a step
    from scipy.interpolate import PchipInterpolator
    foot = np.concatenate([np.stack([_stem(q) + [.40, .47, .75], 0 * q, lift(24, q)], 1), low[8:]])
    foot = PchipInterpolator(np.concatenate([[0, .07, .15], t[8:]]), foot)(t)
    high = np.stack([23.9 + 8.9 * t, 0 * t, 4.55 + 0.35 * t + 1.75 * t ** 2.2], 1)
    half = (0.20 - 0.07 * t)[:, None] * [0, 1, 0]
    for s in (1, -1):
        rows = np.stack([foot + s * half] + [low * (1 - k) + high * k + s * half for k in (.44, .44, .92, 1)], 1)
        m = surface(rows[:, :2], TAR, 0.1)
        parts.append(m.painted("hull", np.stack([m.v[:, 0], m.v[:, 2], m.v[:, 2]], 1)))
        m = surface(rows[:, 2:4], RED, 0.15)
        parts.append(m.painted("frieze", np.stack([np.repeat(8.9 * t / 1.0, 2), np.tile([-1.0, 1.0], 26), np.full(52, 0.55)], 1)))
        parts += [tube(rows[:, 1] + [0, s * .02, 0], 0.06, GOLD, 5, 0.35, "gilt"), tube(rows[:, 4], 0.09, GOLD, 5, 0.35, "gilt")]
    m = surface(np.stack([foot + half, foot - half], 1), TAR, 0.1)
    parts.append(m.painted("hull", m.v))
    u = np.linspace(0, 1, 9)
    wide = 2.15 * (1 - u) ** 0.8 + 0.28
    fl = np.stack([23.0 + 8.6 * u, wide, 4.85 + 0.45 * u + 0.75 * u ** 2], 1)
    m = surface(np.stack([fl, fl * [1, -1, 1]], 1), (0.42, 0.33, 0.22), 0.05)
    parts.append(m.painted("grating", m.v))
    n = 40
    u = np.linspace(0, 1, n)
    for s in (1, -1):
        def run(z0, bend, end, lift_):
            y = (2.52 * (1 - u) ** 0.85 + 0.17) * s
            return np.stack([22.9 + 9.5 * u, y * (1 + 0.05 * lift_), z0 + bend * u + end * u ** 2.4], 1)
        a, b = run(4.35, 0.10, 1.85, 0), run(5.75, -0.15, 1.40, 1)
        for p, r in ((a, .085), (b, .10), (run(4.05, 0.10, 2.10, 0), .05), (a * .14 + b * .86, .04)):
            parts.append(tube(p, r, GOLD, 6, 0.35, "gilt"))
        m = surface(np.stack([a - [0, .06 * s, 0], b - [0, .06 * s, 0]], 1), RED, 0.12)
        parts.append(m.painted("red side", np.stack([m.v[:, 0], m.v[:, 2], m.v[:, 2]], 1)))
        for k in range(20):                                                                        # Tiberius to Septimius Severus
            j = (k + 0.5) / 20
            p = np.array([np.interp(j, u, a[:, i]) for i in range(3)])
            q = np.array([np.interp(j, u, b[:, i]) for i in range(3)])
            d = np.array([np.interp(j + .02, u, a[:, i]) for i in range(3)]) - p
            parts.append(put(_figure("emperor", 3 * k + (s > 0), 0.040), p + [0, .03 * s, .03], d * -s, q - p, np.linalg.norm(q - p) * 0.98, [0, s, 0]))
        p = hull(np.array([21.7, 22.6, 23.4, 24.0]), np.full(4, 5.05), s)
    parts.append(_lion_figurehead().moved(rotation(0, 13, 0), (32.15, 0, 7.15), 1.12))
    for s in (1, -1):                                                                              # the scroll the lion springs from
        t = np.linspace(0, 3.6 * np.pi, 30)
        c = np.stack([32.55 + .42 * np.exp(-t / 8) * np.cos(t), np.full(30, .13 * s), 6.62 + .42 * np.exp(-t / 8) * np.sin(t)], 1)
        parts.append(tube(c, np.linspace(.10, .05, 30), GOLD, 6, .3, "gilt"))
    parts.append(slabs([[(31.4, -.12, 6.05), (32.6, -.12, 6.35), (32.75, -.12, 6.95), (31.4, -.12, 6.95)]], [[0, .24, 0]], RED, .1))
    x = _along(21.6, 24.0, 0.3)                                                                    # the round of the bow is decked over
    p = hull(x, np.full(len(x), 5.05))
    m = surface(np.stack([p, p * [1, -1, 1]], 1), DECK, 0.05)
    parts.append(m.painted("deck", m.v))
    for s in (1, -1):                                                                               # an anchor at each bow, its cable to the hawse
        at = hull(17.6, 5.2, s, 0.45)
        cat = hull(20.6, 5.9, s, 0.0)
        out = normal(20.6, 5.9) * [1, s, 0.0]
        parts += [bar(cat - 0.8 * out, cat + 1.9 * out + [0, 0, .35], [0, 0, 1], .26, .28, (.24, .15, .09), .06, "hull"), ropes([[cat + 1.85 * out + [0, 0, .2], at + [2.6, 0.25 * s, 0.0]]], 0.03, HEMP)]
        ring, crown = at + [2.6, .25 * s, 0], at + [-1.4, 0, 1.15]
        d = (crown - ring) / np.linalg.norm(crown - ring)
        iron = IRON
        parts += [tube([ring, crown], [.075, .10], iron, 6, 0.06), tube([ring + .5 * d + [0, 0, k] for k in (-1.55, -.5, .5, 1.55)], [.10, .16, .16, .10], (.20, .13, .08), 7, .05, "spar", .9, cap=True)]
        e = np.linspace(-1, 1, 9)
        side = np.cross(d, [0, s, 0])
        arm = crown + 1.15 * e[:, None] * side - 0.62 * (e ** 2)[:, None] * d
        parts.append(tube(arm, .085 - .03 * np.abs(e), iron, 6, 0.06))
        for k in (0, -1):
            parts.append(box((.36, .12, .36), arm[k], iron, 0.06))
        n = normal(22.6, 2.75) * [1, s, 0]
        n /= np.linalg.norm(n)
        h = hull(22.6, 2.75, s, 0.03)
        a, b = h + .55 * n + [-.35, 0, .02], ring + [.05, .12 * s, -.10]                          # the cable: out of the hawse, up along the bow to the ring
        t = np.linspace(0, 1, 9)[1:, None]
        run = a + (b - a) * t + np.array([0, 0, -1.6]) * (t * (1 - t)) + .5 * n * (t * (1 - t))
        parts.append(tube(PchipInterpolator(np.arange(12), np.concatenate([[h - .3 * n, h + .12 * n, h + .36 * n + [-.08, 0, 0], a], run]))(np.linspace(0, 11, 34)), .068, (.17, .13, .085), 7, .03))
        parts.append(lathe(h, [(.24, -.02), (.24, .04), (.13, .05)], (0.06, .05, .045), 9, axis=normal(22.6, 2.75) * [1, s, 1]))
    return parts


# ------------------------------------------------------------------------------------------------------------ the rig
MASTS = {   # foot x, rake (m aft per m), lower mast from, to, its radii; the top's height and radius; topmast to, radius; crosstrees; topgallant to, truck
    "fore": dict(x=16.4, rake=0.0, foot=-2.0, head=24.9, r=(0.36, 0.25), top=22.2, wide=1.85, topmast=36.6, tr=(0.20, 0.12), trees=35.0, gallant=40.9, truck=42.2),
    "main": dict(x=-1.4, rake=0.030, foot=-3.7, head=29.3, r=(0.43, 0.29), top=26.2, wide=2.15, topmast=42.2, tr=(0.23, 0.14), trees=40.4, gallant=46.3, truck=47.7),
    "mizzen": dict(x=-15.4, rake=0.055, foot=1.0, head=22.6, r=(0.28, 0.19), top=20.4, wide=1.35, topmast=33.0, tr=(0.14, 0.08), trees=None, gallant=None, truck=34.6)}
SHROUDS = {"fore": (8, 0.5, 5.2), "main": (10, 0.6, 6.4), "mizzen": (6, 0.4, 3.6)}              # how many a side, from where to where aft of the mast
STEEVE = np.array([np.cos(np.radians(25.5)), 0.0, np.sin(np.radians(25.5))])
HEEL_OF_SPRIT = np.array([19.6, 0.55, 6.9])
YARDS = {   # length, height of the yard with its sail set, and furled
    "fore course": ("fore", 21.5, 20.6, 20.6), "fore topsail": ("fore", 12.0, 33.7, 25.9), "fore topgallant": ("fore", 5.8, 39.4, 37.4),
    "main course": ("main", 26.0, 24.5, 24.5), "main topsail": ("main", 14.0, 39.1, 30.4), "main topgallant": ("main", 6.8, 44.9, 42.9),
    "mizzen topsail": ("mizzen", 7.4, 31.3, 23.8), "crossjack": ("mizzen", 13.0, 19.2, 19.2)}


def _on(mast, z):
    m = MASTS[mast]
    return np.array([m["x"] - m["rake"] * (z - 4.0), 0.0, z])


def _sprit(d):
    return HEEL_OF_SPRIT + [0, -0.55 * min(1.0, d / 14), 0] + d * STEEVE


def _spar(mid, way, length, r, seg=9) -> Mesh:
    """A yard: thick in the middle, tapering to its arms."""
    t = np.linspace(-1, 1, 9)
    way = np.asarray(way, float) / np.linalg.norm(way)
    return tube(np.asarray(mid, float) + (t * length / 2)[:, None] * way, r * (1 - 0.55 * np.abs(t) ** 1.6), PINE, seg, 0.10, "spar", cap=True)


def _sheet(p, color, own, paint="canvas sail") -> Mesh:
    """Cloth: two faces a finger apart, so that ``launch`` can let the sun through to the one that is turned away from it."""
    a = surface(p, color, 0.02).painted(paint, own.reshape(-1, 3))
    b = Mesh(a.v - 0.012 * a.n, a.f, -a.n, a.c, a.s, a.o, a.m)
    return Mesh.join(Mesh(a.v + 0.012 * a.n, a.f, a.n, a.c, a.s, a.o, a.m), b)


def _furled(mid, way, length, r, seed) -> Mesh:
    """A sail rolled up along its yard and tied every metre or so."""
    n = max(24, int(length / 0.22))
    t = np.linspace(-0.94, 0.94, n)
    s = t * length / 2
    tie = np.abs(np.cos(np.pi * s / 1.15)) ** 0.5
    g = np.random.default_rng(seed)
    fat = r * (1 - 0.45 * np.abs(t) ** 2) * (0.66 + 0.34 * tie) * (1 + 0.10 * np.interp(np.arange(n), np.arange(0, n, 5), g.normal(0, 1, len(np.arange(0, n, 5)))))
    way = np.asarray(way, float) / np.linalg.norm(way)
    p = np.asarray(mid, float) + s[:, None] * way + np.outer(-0.12 - 0.55 * fat, [0, 0, 1])
    m = tube(p, fat, (0.74, 0.68, 0.55), 9, 0.03, "canvas sail", seed)
    m.o[:, 0], m.o[:, 1] = m.o[:, 1] * 3, m.o[:, 0].copy()
    ties = [tube(np.array([p[k] + (fat[k] + .03) * np.array([np.cos(a) * way[1], -np.cos(a) * way[0], np.sin(a)]) + [0, 0, .06] for a in np.linspace(0, 2 * np.pi, 8)]), 0.022, HEMP, 3)
            for k in range(3, n - 2, max(3, int(1.15 / (0.94 * length / (n - 1))))) ]
    return Mesh.join(m, *ties)


def _sail(tl, tr, bl, br, ahead, belly, seed, roach=0.5, n=26, m=22, tie=True) -> Mesh:
    """A square sail between its four corners, blown towards ``ahead``; slack, it hangs in folds."""
    tl, tr, bl, br, ahead = (np.asarray(k, float) for k in (tl, tr, bl, br, ahead))
    u, v = np.meshgrid(np.linspace(0, 1, n), np.linspace(0, 1, m), indexing="ij")
    U, V = u[..., None], v[..., None]
    g = np.random.default_rng(seed)
    wide = np.linalg.norm(br - bl)
    tall = np.linalg.norm(bl - tl)
    p = (tl * (1 - U) + tr * U) * (1 - V) + (bl * (1 - U) + br * U) * V
    p = p + V ** 2 * (4 * U * (1 - U)) * np.array([0, 0, 1.0]) * roach * (0.7 + 0.3 * belly) - V ** 2 * (4 * U * (1 - U)) * np.array([0, 0, 1.0]) * 0.8 * (1 - belly)
    side = (4 * u * (1 - u)) ** 0.62
    full = np.sin(np.pi * np.clip(v, 0, 1) ** 0.86) ** 0.85 * 0.88 + 0.12 * v
    deep = (0.42 + 0.58 * belly) * 0.165 * min(wide, 1.3 * tall) * side * full                    # even slack it lies over the mast and shrouds, not in them
    a, b, c = g.uniform(0, 6, 3)
    fold = (0.20 * (1 - belly) + 0.035) * np.sin(2 * np.pi * u * wide / 1.9 + a + 1.2 * np.sin(3 * v + b)) * (0.35 + 0.65 * v) * np.minimum(1, 6 * v)
    r0, r1 = np.hypot(u, 1 - v), np.hypot(1 - u, 1 - v)                                      # creases that run up from the clews
    crease = 0.05 * belly * (np.sin(17 * np.arctan2(u, 1 - v + 1e-6)) * np.exp(-r0 * 3.2) + np.sin(17 * np.arctan2(1 - u, 1 - v + 1e-6)) * np.exp(-r1 * 3.2)) * np.minimum(1, 8 * np.minimum(u, 1 - u))
    pull = -0.06 * belly * np.maximum(0, 1 - 5 * v) * np.abs(np.sin(np.pi * u * wide / 0.62)) * 0.5
    p = p + (deep + fold + crease + pull)[..., None] * ahead / np.linalg.norm(ahead)
    s = _sheet(p, CANVAS, np.stack([(u - 0.5) * wide, v * tall, np.full(u.shape, float(seed))], -1))
    edge = np.concatenate([p[0], p[1:, -1], p[-1, ::-1][1:]])
    out = [s, tube(edge, 0.035, HEMP, 4, 0.03)]
    if tie:
        k = np.linspace(0, n - 1, int(np.linalg.norm(tr - tl) / 0.6)).astype(int)
        out.append(ropes([[p[i, 0] - [0, 0, 0.02], p[i, 0] + [0, 0, 0.42]] for i in k], 0.018, HEMP))
    return Mesh.join(*out)


def _rig(sails, belly, brace, thick) -> list[Mesh]:
    parts, L, thin, blocks = [], [], [], []           # solid things; lines (a, b, radius); ratlines; pulleys
    line = lambda a, b, r=0.022: L.append((np.asarray(a, float), np.asarray(b, float), r))  # noqa: E731
    turn = np.radians(brace)
    way, ahead = np.array([-np.sin(turn), np.cos(turn), 0.0]), np.array([np.cos(turn), np.sin(turn), 0.0])      # to the port yardarm; the way the wind blows the sail
    for name, m in MASTS.items():
        z = np.array([m["foot"], 5, 0.5 * m["top"], m["top"], m["head"]])
        parts.append(tube([_on(name, k) for k in z], np.interp(z, [5, m["head"]], m["r"]), PINE, 14, 0.12, "spar", 1.9))
        fwd = np.array([m["r"][1] + m["tr"][0], 0, 0])
        z = np.linspace(m["top"] - 0.5, m["topmast"] if m["gallant"] else m["truck"] - 0.1, 5)
        parts.append(tube([_on(name, k) + fwd for k in z], np.linspace(*m["tr"], 5), PINE, 10, 0.12, "spar"))
        tips = fwd
        if m["gallant"]:
            tips = fwd + [m["tr"][1] + .09, 0, 0]
            parts.append(tube([_on(name, k) + tips for k in (m["trees"] - 0.4, m["gallant"], m["truck"] - 0.05)], [0.095, 0.06, 0.04], PINE, 8, 0.12, "spar"))
            c = _on(name, m["trees"]) + fwd
            parts.append(lathe(c, [(.10, -.30), (.42, .0), (.80, .12), (.86, .50), (.80, .50), (.74, .14), (.05, .13)], (0.40, 0.27, 0.16), 14, 0.08, "deck"))
        parts.append(lathe(_on(name, m["truck"] - 0.08) + tips, [(.04, 0), (.13, .05), (.13, .11), (.01, .2)], GOLD, 8, 0.4))
        w = m["wide"]                                                                                                          # the top, a round basket
        c = _on(name, m["top"])
        parts.append(lathe(c, [(.34, -.62), (.75, -.40), (w * .80, -.08), (w * .84, .0), (w, .92), (w * 1.02, 1.0), (w * .96, 1.0), (w * .93, .92), (w * .79, .06), (.2, .05)], (0.42, 0.28, 0.165), 28, 0.08, "deck"))
        parts.append(lathe(c, [(w * 1.03, .84), (w * 1.05, .88), (w * 1.05, 1.02), (w * .95, 1.02)], RED, 28, 0.1))
        parts += [bar(c + [-w * .85, y, -.16], c + [w * .85, y, -.16], [0, 0, 1], .16, .22, OAK) for y in (.42, -.42)] + [bar(c + [x, -w * .85, -.10], c + [x, w * .85, -.10], [0, 0, 1], .16, .20, OAK) for x in (.55, -.45)]
        parts.append(box((1.1 * (m["r"][1] + m["tr"][0]) * 2, 2.6 * m["r"][1], .34), _on(name, m["head"] - 0.2) + fwd / 2, OAK))             # the cap
        # shrouds with their deadeyes on the channels, ratlines, the topmast's shrouds from the rim of the top
        count, a, b = SHROUDS[name]
        q = CHANNEL + (0.0 if name != "mizzen" else 2.15)
        xs = m["x"] - np.linspace(a, b, count)
        for s in (1, -1):
            x = _along(xs[-1] - 0.45, xs[0] + 0.45, 0.8)
            inner, outer = hull(x, np.full(len(x), q), s, 0.0), hull(x, np.full(len(x), q), s, 0.0)
            deep = 0.95 if name != "mizzen" else 0.75
            outer = outer + np.array([0, deep * s, 0.04])
            for dz in (0, -.13):
                g = surface(np.stack([inner, outer], 1) + [0, 0, dz], TAR, 0.08)
                parts.append(g.painted("hull", np.stack([g.v[:, 0], g.v[:, 1], g.v[:, 2]], 1)))
            parts.append(surface(np.stack([outer, outer - [0, 0, .13]], 1), (0.20, .11, .06), 0.08))
            top_at = _on(name, m["top"] - 0.35)
            feet = []
            for x in xs:
                f = hull(x, q, s) + [0, (deep - .08) * s, 0.0]
                h = top_at + [0.10, 0.30 * s, 0]
                d = (h - f) / np.linalg.norm(h - f)
                for k in (0.22, 0.98):
                    parts.append(lathe(f + k * d - [0, .055 * s, 0], [(.001, 0), (.10, .0), (.135, .035), (.135, .075), (.10, .11), (.001, .11)], (0.085, .06, .042), 8, 0.08, axis=(0, s, 0.0)))
                for e in (-.07, 0, .07):
                    line(f + .30 * d + [e, 0, 0], f + .90 * d + [e, 0, 0], .012)
                line(f + 1.0 * d, h, 0.032)
                line(f + [0, 0, .2], hull(x, 3.18 if name != "mizzen" else 5.2, s, .10), .03)
                feet.append((f + 1.0 * d, h))
            feet = np.array(feet)
            for z in np.arange(feet[:, 0, 2].max() + 0.35, m["top"] - 2.2, 0.42):
                k = (z - feet[:, 0, 2]) / (feet[:, 1, 2] - feet[:, 0, 2])
                pts = feet[:, 0] * (1 - k)[:, None] + feet[:, 1] * k[:, None]
                mid = len(pts) // 2
                thin += [(pts[0], pts[mid]), (pts[mid], pts[-1])]
            z = m["top"] - 2.0                                                                                              # futtock shrouds, up and out to the rim
            k = (z - feet[:, 0, 2]) / (feet[:, 1, 2] - feet[:, 0, 2])
            cat = feet[:, 0] * (1 - k)[:, None] + feet[:, 1] * k[:, None]
            up_z = (m["trees"] or m["topmast"] - 2.2) - 0.3
            tm = []
            nn = count - 3
            for i in range(nn):
                ang = np.radians(np.linspace(58, 132, nn)[i])
                rim = c + [w * np.cos(ang), s * w * np.sin(ang), .55]
                line(cat[min(i + 1, count - 1)], rim - [0, 0, .35], .026)
                h = _on(name, up_z) + fwd + [0, .15 * s, 0]
                d = (h - rim) / np.linalg.norm(h - rim)
                for kk in (.15, .62):
                    parts.append(lathe(rim + kk * d - [0, .04 * s, 0], [(.001, 0), (.09, .02), (.09, .06), (.001, .08)], (0.085, .06, .042), 6, 0.05, axis=(0, s, 0)))
                line(rim, rim + .6 * d, .03)
                line(rim + .6 * d, h, .024)
                tm.append((rim + .6 * d, h))
            tm = np.array(tm)
            for z in np.arange(tm[:, 0, 2].max() + 0.4, up_z - 0.9, 0.42):
                k = (z - tm[:, 0, 2]) / (tm[:, 1, 2] - tm[:, 0, 2])
                pts = tm[:, 0] * (1 - k)[:, None] + tm[:, 1] * k[:, None]
                mid = len(pts) // 2
                thin += [(pts[0], pts[mid]), (pts[mid], pts[-1])]
            if m["gallant"]:
                for a in (75, 105, 130):
                    rim = _on(name, m["trees"] + .4) + fwd + [.84 * np.cos(np.radians(a)), .84 * s * np.sin(np.radians(a)), 0]
                    line(rim, _on(name, m["gallant"] - .9) + tips, .016)
            back = xs[-1] - 1.0                                                                                              # backstays
            line(hull(back, q, s, .3), _on(name, up_z + .1) + fwd, .026)
    # the bowsprit with its own little mast
    end = _sprit(24.0)
    parts.append(tube([_sprit(k) for k in (0, 6, 12, 18, 24)], [.36, .35, .31, .25, .18], PINE, 12, 0.12, "spar", 1.9))
    foot = _sprit(23.2)
    parts.append(tube([foot + [0, 0, -.3], foot + [0, 0, 3.5], foot + [0, 0, 7.2]], [.13, .11, .045], PINE, 8, 0.12, "spar"))
    parts.append(lathe(foot + [0, 0, .55], [(.16, -.5), (.40, -.3), (.95, .0), (1.05, .62), (.98, .62), (.88, .06), (.1, .05)], (0.42, 0.28, 0.165), 18, 0.08, "deck"))
    parts.append(bar(foot + [0, 0, -.5], foot + [0, 0, .6], [1, 0, 0], .30, .34, OAK))
    for s in (1, -1):
        for a in (70, 100, 130):
            line(foot + [1.0 * np.cos(np.radians(a)), 1.0 * s * np.sin(np.radians(a)), 1.1], foot + [0, 0, 5.2], .016)
    for d in (8.2, 9.0):                                                                                                    # the gammoning that lashes it to the beak
        for y in (.33, -.33):
            line(_sprit(d) + [0, y, 0], (27.4 + (d - 8.2) * .5, y * .5, 5.1), .05)
    P = lambda mast, z: _on(mast, z)  # noqa: E731
    stays = [(P("main", 26.6), (18.6, 0.75, 7.4), .055), (P("fore", 22.6), _sprit(13.0), .050), (P("mizzen", 20.8), P("main", 5.6) - [0.6, 0, 0], .036),
             (P("main", 40.2) + [.5, 0, 0], P("fore", 23.6), .036), (P("fore", 34.8) + [.45, 0, 0], _sprit(21.5), .032), (P("mizzen", 32.0) + [.3, 0, 0], P("main", 27.4), .024),
             (P("main", 45.4) + [.8, 0, 0], P("fore", 35.4), .020), (P("fore", 40.0) + [.7, 0, 0], foot + [0, 0, 5.6], .018), (foot + [0, 0, 5.4], P("fore", 23.0), .018)]
    for a, b, r in stays:
        a, b = np.asarray(a, float), np.asarray(b, float)
        line(a, b, r)
        if r > .045:                                                                                                         # crowfeet and hearts
            parts.append(tube([b * .93 + a * .07, b * .905 + a * .095], .11, (0.085, .06, .042), 7, 0.05, cap=True))
    # the yards, each with its sail set or furled
    arms, leech = {}, {}
    for k, (name, (mast, length, zs, zf)) in enumerate(YARDS.items()):
        on = name in sails
        m = MASTS[mast]
        z = zs if on else zf
        course = name.endswith("course") or name == "crossjack"
        stand = m["r"][1] + 0.30 if course else m["r"][1] + 2 * m["tr"][0] + 0.16
        mid = P(mast, z) + ahead * stand
        r = 0.0125 * length + 0.02 if course else 0.013 * length + 0.01
        parts.append(_spar(mid, way, length, r))
        arms[name] = (mid, length, on)
        for s in (1, -1):
            tip = mid + s * way * length * 0.485
            cap = P(mast, m["head"] if course else (m["topmast"] if m["trees"] else m["truck"] - 1.2))
            if name.endswith("gallant"):
                cap = P(mast, m["gallant"]) + [.5, 0, 0]
            line(tip, cap + [.2, 0, 0], .018)
            if name == "main topgallant" or name == "fore topgallant" or mast == "mizzen":
                aft = {"main topgallant": P("mizzen", 32.0), "fore topgallant": P("main", 41.0)}.get(name, P("main", 24.0))
            else:
                aft = {"main course": np.array([-22.5, 3.4 * s, 12.0]), "main topsail": P("mizzen", 21.0), "fore course": P("main", 21.0), "fore topsail": P("main", 27.0)}[name]
            line(tip, aft, .017)
    lean = {"fore": P("fore", 20), "main": P("main", 20)}
    for k, (name, (mast, length, zs, zf)) in enumerate(YARDS.items()):
        mid, length, on = arms[name]
        if name == "crossjack":
            continue
        if not on:
            parts.append(_furled(mid + ahead * 0.05, way, length, 0.030 * length ** 0.75 + 0.10, 11 + k))
            continue
        head = 0.455 * length
        drop = np.array([0, 0, -0.30])
        if name.endswith("course"):
            half = 0.43 * length
            z = 8.6 if mast == "fore" else 7.6
            low = P(mast, 0) * [1, 0, 0] + [0.2, 0, z]
            tl, tr = mid + way * head + drop, mid - way * head + drop
            low = low + ahead * (1.2 + 1.3 * (1 - belly))
            bl, br = low + way * half * .97, low - way * half * .97
            for c, s in ((bl, 1), (br, -1)):
                line(c, hull({"fore": 21.0, "main": 11.5}[mast], 5.2, s, .1) if s < 0 else hull({"fore": 5.0, "main": -8.5}[mast], 5.6, s, .1), .032)
                line(c, (tl if s > 0 else tr) * .35 + mid * .65, .014)
        else:
            under = {"fore topsail": "fore course", "main topsail": "main course", "fore topgallant": "fore topsail", "main topgallant": "main topsail", "mizzen topsail": "crossjack"}[name]
            m2, l2, _ = arms[under]
            tl, tr = mid + way * head + drop, mid - way * head + drop
            foot2 = 0.44 * l2
            bl, br = m2 + way * foot2 + [0, 0, .55] + ahead * .12, m2 - way * foot2 + [0, 0, .55] + ahead * .12
            for c, s in ((bl, 1), (br, -1)):
                line(c, m2 + s * way * l2 * .475, .030)
        up = .9 if name.endswith("course") else MASTS[mast]["top"] + 1.35 - bl[2] if name.endswith("topsail") else .7                # a topsail's foot is cut to clear the top
        leech[name] = tr, br
        s = _sail(tl, tr, bl, br, ahead + [0, 0, .10 * belly], belly, 11 + k, roach=up)
        parts.append(s)
    for name, (mid, length, on) in arms.items():                                                   # what holds the yards: pulleys at their ends, a parrel round the mast, ties from above
        m = MASTS[YARDS[name][0]]
        course = name.endswith("course") or name == "crossjack"
        for s in (1, -1):
            tip = mid + s * way * length * 0.485
            blocks += [(tip + [0, 0, -.16], .085 if course else .065), (tip + [0, 0, .13], .06)]
            if on:
                blocks.append((mid + s * way * length * (.475 if course else .42) + [0, 0, -.30], .075))
        rm = m["r"][1] + .03 if course else m["tr"][0] + .02
        core = mid - ahead * (.30 + m["r"][1]) if course else P(YARDS[name][0], mid[2]) + [m["r"][1] + m["tr"][0] + (.2 if name.endswith("gallant") else 0), 0, 0]
        a = np.linspace(0, 2 * np.pi, 13)
        for z in (-.09, .05, .19):
            parts.append(tube(np.stack([core[0] + (rm + .06) * np.cos(a), core[1] + (rm + .06) * np.sin(a), np.full(13, mid[2] + z)], 1), .055 if course else .035, TARRED, 4, .05))
        up = m["top"] - .7 if course else (m["trees"] or m["topmast"] - 2.4) - .2 if not name.endswith("gallant") else m["gallant"] - .5
        if up > mid[2] + .6:
            hang = P(YARDS[name][0], up) + (ahead * m["r"][1] if course else [m["r"][1] + m["tr"][0], 0, 0])
            for e in (.32, -.32) if course else (.0,):
                line(mid + way * e, hang + way * e * .6, .034 if course else .026)
                blocks.append((mid + way * e + [0, 0, .32], .12 if course else .08))
    for name, to in (("fore topsail", _sprit(22.0)), ("main topsail", P("fore", 24.6)), ("fore course", _sprit(9.5)), ("main course", P("fore", 9.0))):      # bowlines hold the weather edge of a sail to the wind
        if name in sails:
            a, b = leech[name]
            e = a + .56 * (b - a)
            knot = e * .84 + np.asarray(to) * .16
            line(knot, np.asarray(to) + [0, -.2, 0], .015)
            for k in (.42, .56, .70):
                line(knot, a + k * (b - a), .010)
    for name, at, w, d in (("spritsail", _sprit(15.5) - [0, 0, .75], 16.5, .22), ("sprit topsail", None, 8.0, .11)):
        on = name in sails
        mid = at if at is not None else foot + [.35, 0, 4.6 if on else 2.3]
        across = np.array([-.18, .984, 0]) if at is not None else way
        parts.append(_spar(mid, across, w, d))
        for s in (1, -1):
            line(mid + s * across * w * .48, _sprit(22.5) if at is not None else foot + [0, 0, 6.4], .016)
            line(mid + s * across * w * .48, P("fore", 21.8) if at is not None else _sprit(16), .014)
        if not on:
            parts.append(_furled(mid, across, w, .33 if at is not None else .2, 31))
        else:
            ah = np.array([.9, .4, .1])
            if at is not None:
                lo = mid + [-.8, 0, -7.6]
                parts.append(_sail(mid + across * w * .45 - [0, 0, .25], mid - across * w * .45 - [0, 0, .25], lo + across * w * .43 + [.8, 0, 0], lo - across * w * .43 + [.8, 0, 0], ah, belly * .8, 33, .5))
            else:
                m2 = _sprit(15.5) - [0, 0, .75]
                a2 = np.array([-.18, .984, 0])
                parts.append(_sail(mid + across * w * .45 - [0, 0, .2], mid - across * w * .45 - [0, 0, .2], m2 + a2 * 16.5 * .38 + [.6, 0, .4], m2 - a2 * 16.5 * .38 + [.6, 0, .4], ah, belly * .8, 34, 3.4))
    # the mizzen: a three-cornered sail on a long slanting yard
    sling = P("mizzen", 16.2) + [0, -.45, 0]
    slant = np.array([-.70, -.06, .71])
    slant /= np.linalg.norm(slant)
    tack, peak = sling - 10.2 * slant, sling + 13.8 * slant
    t = np.linspace(0, 1, 9)
    parts.append(tube(tack + t[:, None] * (peak - tack), .23 * (1 - .55 * np.abs(2 * t - 1) ** 1.7), PINE, 9, 0.1, "spar", cap=True))
    line(peak, P("mizzen", 31.0), .018)
    line(peak - 5 * slant, P("mizzen", 31.0), .018)
    line(tack, hull(-6.0, 7.8, -1), .022)
    if "mizzen" in sails:
        n, m = 26, 16
        clew = np.array([-26.0, 1.3, 13.6])
        a, b = np.meshgrid(np.linspace(0, 1, n), np.linspace(0, 1, m), indexing="ij")
        head = tack + .5 * slant + a[..., None] * (peak - tack - 1.2 * slant) - [0, 0, .28]
        p = head * (1 - b[..., None] ** 1.0) + clew * b[..., None]
        p[..., 2] += .9 * b * (1 - b) * 4 * (np.maximum(0, 1 - 3 * a)) * .5
        deep = belly * 1.75 * (np.sin(np.pi * a) ** .8) * np.sin(np.pi * b ** .8) ** .9 + .05 * np.sin(9 * a + 5 * b) * (1 - b) * np.minimum(1, 6 * b) + (1 - belly) * .16 * np.sin(24 * a) * b * (1 - b) * 4
        p = p + deep[..., None] * np.array([.25, .95, .1])
        parts.append(_sheet(p, CANVAS, np.stack([(p[..., 0] * .80 + p[..., 2] * .6), -(p[..., 2] * .8 - p[..., 0] * .6), np.full(a.shape, 9.0)], -1)))
        parts += [tube(np.concatenate([p[0], p[-1, ::-1]]), .032, HEMP, 4, .03), ropes([[p[i, 0], p[i, 0] + [0, 0, .5]] for i in np.linspace(0, n - 1, 34).astype(int)], .017, HEMP)]
        line(clew, _transom(0, 11.0, -.2), .026)
        line(clew, _transom(1.3, 11.1, -.1), .022)
    else:
        parts.append(_furled((tack + peak) / 2, slant, np.linalg.norm(peak - tack) * .97, .30, 29))
    for at, r in blocks:
        parts.append(tube([at + np.array([0, 0, -1.25 * r]), at + np.array([0, 0, -.6 * r]), at + np.array([0, 0, .6 * r]), at + np.array([0, 0, 1.25 * r])], [.45 * r, r, r, .45 * r], (.20, .135, .08), 6, .05, cap=True))
    ab = np.array([(a, b) for a, b, _ in L])
    r = np.array([k for _, _, k in L])
    far = np.linalg.norm(ab[:, 0] - ab[:, 1], axis=1) >= 26
    tarred = r >= .0235                                                                             # shrouds and stays are tarred black-brown; what runs through pulleys is bare hemp
    for a, sag in ((~far, 0), (far, .008)):
        for b, col in ((tarred, TARRED), (~tarred, RUNNING)):
            if (a & b).any():
                parts.append(ropes(ab[a & b], np.maximum(r[a & b] * thick, .010), col, sag, 4))
    parts.append(ropes(np.array(thin), .0125 * thick, (0.165, 0.125, 0.082)))
    return parts


# ------------------------------------------------------------------------------------------------------- the whole ship
@lru_cache(maxsize=12)
def vasa(sails=("fore topsail", "main topsail", "mizzen", "fore course"), belly=1.0, ports="open", guns=True, state="new", brace=28.0, ropes_=1.0) -> Mesh:
    """The ship in her body axes.  ``sails``: which of ``SAILS`` are set (the rest are furled on their yards), filled by ``belly`` from 0,
    hanging slack, to 1, full, towards the bow and to port.  ``ports``: 'open' or 'shut'.  ``state``: 'new'; 'raised', the wreck as
    the divers found it; 'floated', the wreck of April and May 1961, new hatches in all her ports.
    ``brace``: how many degrees the yards are swung for a wind from starboard.  ``ropes_``: thickens the rigging for far shots."""
    if state in ("raised", "floated"):
        return _raised(state == "floated")
    parts = _skin() + _sides() + _stern() + _gallery(1) + _gallery(-1) + _keel() + _ports(LOWER + UPPER, ports, guns) + _beak() + _decks()
    return shaded(Mesh.join(*parts, *_rig(set(sails), float(belly), brace, ropes_)))


def _raised(plugged=False) -> Mesh:
    g = np.random.default_rng(8)
    parts = _skin(True) + _stern(True) + _keel(True) + _ports(LOWER + UPPER, "gone", False, True) + _decks(True)
    xs = _stations(holes=False)
    for a, b, out in WALES:
        parts += _band(xs, a, b, out, WET, "wreck", 0.18)
    for side in (1, -1):                                                                          # timbers that stand up where the castles were
        for x in np.arange(-23.4, 20.5, 0.62):
            if g.random() < (0.85 if x < -8 else 0.45):
                q = float(top(x, True))
                h = g.uniform(0.1, 0.7) + (1.9 * g.random() ** 2 if x < -10 else 0)
                a, b = hull(x, q - 0.6, side, -0.12), hull(x, q + h, side, -0.12)
                parts.append(bar(a, b + [g.normal(0, .13), g.normal(0, .10), 0], [1, 0, 0], g.uniform(.14, .22), g.uniform(.18, .27), WET, 0.15, "wreck"))
        for x, *_ in LOWER[::4]:
            parts.append(ropes([[hull(x + 1.4, 2.3, side, .02), hull(x + 1.5, .9, side, .05)]], .012, (0.14, 0.12, .10)))
    for y in np.linspace(-3.0, 3.0, 9):
        h = g.uniform(6.3, 8.2)
        parts.append(bar(_transom(y, 5.6, -.15), _transom(y + g.normal(0, .08), h, -.15), [0, 1, 0], .22, .24, WET, .15, "wreck"))
    if plugged:                                                                                    # plain new boards in her ports, so that she floats
        for x, sill, w, h in LOWER + UPPER:
            for side in (1, -1):
                c = hull(np.array([x - w + .03, x + w - .03, x + w - .03, x - w + .03]), np.array([sill + .03, sill + .03, sill + h - .03, sill + h - .03]), side)
                n = normal(x, sill + h / 2) * [1, side, 1]
                parts.append(slabs([c - .04 * n], [-.10 * n], (0.30, 0.235, 0.160)))
    for name, z in (("fore", 6.6), ("main", 7.3), ("mizzen", 7.4)):
        m = MASTS[name]
        parts.append(tube([_on(name, m["foot"]), _on(name, z), _on(name, z + .25)], [m["r"][0], m["r"][0] * .95, m["r"][0] * .4], WET, 12, 0.15, "wreck", cap=True))
    for k in range(46):                                                                            # loose timbers and planks on the deck, clay between them
        x = g.uniform(-20, 19)
        w = float(_hull(np.array(x), np.array(4.62))[1]) - .8
        y, a, L = g.uniform(-w, w), g.normal(0, .5) + (np.pi / 2 if g.random() < .3 else 0), g.uniform(.8, 3.2)
        c, d = np.array([x, y, float(lift(x, 4.62)) + .16 + g.uniform(0, .12)]), np.array([np.cos(a), np.sin(a), g.normal(0, .04)]) * L / 2
        if abs((c + d)[1]) < w + .3 and abs((c - d)[1]) < w + .3:
            parts.append(bar(c - d, c + d, [0, 0, 1], g.uniform(.12, .30), g.uniform(.06, .2), WET, .15, "wreck"))
    return shaded(Mesh.join(*parts))


# ------------------------------------------------------------------------------------------------- the ship cut open
@lru_cache(maxsize=None)
def _stone(seed) -> Mesh:
    g = np.random.default_rng(seed)
    th, ph = np.linspace(0, 2 * np.pi, 8), np.linspace(0, np.pi, 6)
    r = 1 + g.normal(0, .075, (6, 7))
    r = np.concatenate([r, r[:, :1]], 1)
    r[0], r[-1] = r[0].mean(), r[-1].mean()
    p = np.stack([r * np.sin(ph)[:, None] * np.cos(th), .8 * r * np.sin(ph)[:, None] * np.sin(th), .68 * r * np.cos(ph)[:, None]], -1)
    k = g.uniform(.24, .46)
    m = surface(p, (k * 1.10, k, k * .84), .04)
    return m.painted("ballast", m.v * .2 + g.uniform(0, 9, 3))


@lru_cache(maxsize=4)
def half(x0=0.0) -> Mesh:
    """The hull cut across at station ``x0`` (keep it between -3 and 5) and its after part kept: look into it from forward."""
    back = -20.0
    shell = _skin(least=-24.0, most=float(x0))
    parts = shell + _stern() + _gallery(1) + _gallery(-1) + _keel_part(x0) + _ports([k for k in LOWER + UPPER if k[0] < x0 - .6], "open", False, inside=False)
    deep = lambda x: .34 + .72 * np.exp(-np.maximum(0, x0 - x) / 8.0)  # noqa: E731
    dim = lambda m: _dimmed(m, deep)  # noqa: E731
    xs = _along(-24.0, x0, .7)
    for a, b, out in WALES:
        parts += _band(xs, a, b, out, WALE, "hull", 0.10)
    q = np.array([-4.30, -4.28, -4.2, -4.0, -3.7, -3.2, -2.6, -2.0, -1.4, -.8, -.2, .5, 1.2, 1.9, 2.7, 3.4, 4.1, 4.74, 5.4, 6.0])
    wall = lambda q: np.interp(q, [-4.3, -3.4, .6, 4.7, 6.0], [.50, .56, .50, .40, .26])  # noqa: E731
    o, inn = hull(np.full(len(q), x0), q), hull(np.full(len(q), x0), q, 1, -wall(q))
    inn[:, 0] = x0
    o[:, 0] = x0
    inn[:, 1] = np.maximum(inn[:, 1], 0.0)
    inn[0], o[0] = (x0, 0, -4.3 + .5), (x0, 0, -4.3)
    s = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(o, axis=0), axis=1))])
    for side in (1, -1):                                                                           # the sawn edge: outer planks, timbers, inner planks
        for k0, k1, col in ((0, .24, (.46, .32, .19)), (.24, .76, (.56, .41, .25)), (.76, 1, (.46, .32, .19))):
            a, b = o + k0 * (inn - o), o + k1 * (inn - o)
            m = surface(np.stack([a, b], 1) * [1, side, 1], col, .04)
            parts.append(m.painted("end grain", np.stack([np.repeat(s, 2), np.stack([k0 * wall(q), k1 * wall(q)], 1).reshape(-1), 0 * np.repeat(s, 2)], 1)))
            parts.append(tube((b if k1 < 1 else a) * [1, side, 1] + [.005, 0, 0], .012, (.10, .06, .035), 3))
        X = np.repeat(_along(back, x0, .8)[:, None], len(q), 1)                                     # the inner planking
        Q = np.repeat(q[None], len(X), 0)
        p = hull(X, Q, side, -wall(Q))
        p[:, 0] = np.stack([X[:, 0], 0 * X[:, 0], lift(X[:, 0], np.full(len(X), -3.8))], 1)
        m = surface(p, OAK, .05)
        parts.append(dim(m.painted("deck", np.stack([p[..., 0], np.repeat(s[None], len(X), 0), p[..., 2]], -1).reshape(-1, 3))))
    parts += [box((.10, .40, .46), (x0 - .04, 0, -4.55), (.52, .37, .22)), dim(box((x0 + 22, .46, .42), ((x0 - 22) / 2, 0, -3.62), OAK))]
    holds = {"hold": -3.8, "orlop": -1.45, "lower": .62, "upper": 2.68, "weather": 4.62}
    for name in ("orlop", "lower", "upper", "weather"):
        q = holds[name]
        xs = _along(back, x0, .8)
        w = np.maximum(_hull(xs, np.full(len(xs), q))[:, 1] - wall(q), .2)
        v = np.linspace(-1, 1, 9)
        for dz, col in ((0, DECK), (-.10, OAK)):
            p = np.stack([np.repeat(xs[:, None], 9, 1), w[:, None] * v, (lift(xs, np.full(len(xs), q)) + dz)[:, None] + .12 * (1 - v ** 2)], -1)
            m = surface(p, col, .06)
            parts.append(dim(m.painted("deck", m.v)))
        a, b = p[-1] + [.01, 0, .10], p[-1] + [.01, 0, 0]
        m = surface(np.stack([a, b], 1), (.58, .43, .27), .04)
        parts.append(m.painted("end grain", np.stack([m.v[:, 1], m.v[:, 2] - m.v[0, 2] - .05, 0 * m.v[:, 0]], 1)))
        for x in np.arange(x0 - .16, back, -1.9):                                                   # beams, their knees, a row of pillars
            i = np.interp(x, xs, w)
            z = float(lift(x, q))
            y = np.linspace(-1, 1, 9)
            pts = np.stack([0 * y + x, i * y, z - .25 + .12 * (1 - y ** 2)], 1)
            fr = quads([[pts[k] + [.14, 0, -.15], pts[k + 1] + [.14, 0, -.15], pts[k + 1] + [.14, 0, .15], pts[k] + [.14, 0, .15]] for k in range(8)], (.50, .36, .22) if x > x0 - .3 else OAK, .05)
            bt = quads([[pts[k] + [.14, 0, -.15], pts[k + 1] + [.14, 0, -.15], pts[k + 1] + [-.14, 0, -.15], pts[k] + [-.14, 0, -.15]] for k in range(8)], OAK, .05)
            parts += [dim(grain(fr)), dim(grain(bt))]
            under = {"orlop": "hold", "lower": "orlop", "upper": "lower", "weather": "upper"}[name]
            low = float(lift(x, holds[under])) + .1
            for s in (1, -1):
                if i > 1.2:
                    k = np.array([[i - .02, z - .10], [i - .02, z - 1.05], [i - .22, z - .95], [i - .34, z - .55], [i - .95, z - .36], [i - 1.05, z - .12]])
                    for d in (.12, -.12):
                        parts.append(dim(quads([[(x + d, s * k[a][0], k[a][1]) for a in (0, 1, 2, 3)], [(x + d, s * k[a][0], k[a][1]) for a in (0, 3, 4, 5)]], (.44, .31, .19), .05)))
                    parts.append(dim(quads([[(x + .12, s * k[a][0], k[a][1]), (x - .12, s * k[a][0], k[a][1]), (x - .12, s * k[a + 1][0], k[a + 1][1]), (x + .12, s * k[a + 1][0], k[a + 1][1])] for a in (1, 2, 3, 4)], OAK, .05)))
            if name != "weather" and int(round((x0 - x) / 1.9)) % 2 == 0:
                parts.append(dim(box((.22, .22, z - .3 - low), (x, 0, (z - .3 + low) / 2), OAK)))
    b = hull(np.full(12, back), np.linspace(-3.6, 4.6, 12), 1, -.5)                                     # a bulkhead closes the after end
    parts.append(quads([[b[i], b[i + 1], b[i + 1] * [1, -1, 1], b[i] * [1, -1, 1]] for i in range(11)], (.17, .12, .075), .02, "deck", [[[b[k][2], v * b[k][1], 0] for k, v in ((i, 1), (i + 1, 1), (i + 1, -1), (i, -1))] for i in range(11)]))
    # stone ballast in the hold, barrels over it and on the orlop, guns on both gun decks
    g = np.random.default_rng(2)
    bed = lambda x, y: float(lift(x, -3.62)) + .42 * np.exp(-((y / 2.8) ** 2)) + .10 * np.sin(1.9 * x)  # noqa: E731
    stones = []
    for x in np.arange(x0 - .12, x0 - 13, -.27):
        lim = max(0.3, min(3.9, float(np.interp(x, [-20, -8, 0, 5], [1.0, 3.1, 3.75, 3.8]))))
        for y in np.arange(-lim, lim, .27):
            r = g.uniform(.13, .23)
            stones.append(dim(_stone(int(g.integers(14))).moved(rotation(g.uniform(0, 360), g.uniform(-40, 40), g.uniform(-40, 40)), (x + g.uniform(-.1, .02), y + g.uniform(-.09, .09), bed(x, y) + g.uniform(-.05, .08)), r)))
    xs = _along(back, x0 - .1, 1.0)
    y = np.linspace(-1, 1, 13)
    lim = np.interp(xs, [-20, -8, 0, 5], [1.0, 3.1, 3.8, 3.9])
    p = np.stack([np.repeat(xs[:, None], 13, 1), lim[:, None] * y, np.array([[bed(a, b * l) - .06 for b in y] for a, l in zip(xs, lim)])], -1)
    parts += [dim(surface(p, (.10, .095, .085), .02).painted("ballast", p.reshape(-1, 3)))] + stones
    cask = lambda at, axis, L=.95, r=.34: dim(lathe(at, [(.001, 0), (.8 * r, 0), (.82 * r, .02), (.95 * r, .25 * L), (r, .5 * L), (.95 * r, .75 * L), (.82 * r, .98 * L), (.8 * r, L), (.001, L)], (.44, .30, .17), 14, .06, "stave", axis))  # noqa: E731
    for k, x in enumerate(np.arange(x0 - 1.5, x0 - 11, -1.12)):
        for s in (1, -1):
            for j, y in enumerate((1.55, 2.27)):
                parts.append(cask((x - .5, y * s, bed(x, y) + .43), (1, 0, 0)))
            parts.append(cask((x - .45, 1.91 * s, bed(x, 1.9) + 1.02), (1, 0, 0)))
            if k % 2 == 0:
                z = float(lift(x, -1.45)) + .12
                parts += [cask((x, 2.6 * s, z), (0, 0, 1), .8, .3), cask((x - .7, 3.0 * s, z), (0, 0, 1), .8, .3), dim(tube(np.stack([x + .5 * np.cos(t := np.linspace(0, 10 * np.pi, 70)), .9 * s + .5 * np.sin(t), z + .05 + .016 * t], 1), .06, HEMP, 5))]
    for rows, q in ((LOWER, .62), (UPPER, 2.68)):
        for x, sill, w, h in rows:
            if not back < x < x0 - .55:
                continue
            for s in (1, -1):
                y1 = float(_hull(np.array(x), np.array(sill))[1])
                z = float(lift(x, q)) + .10
                parts.append(dim(_carriage((x, s * (y1 - 1.75), z), s, float(lift(x, sill)) + .36 * h)))
    parts += _decks_aft(x0)
    m = MASTS["main"]
    if x0 > m["x"] + .6:
        parts.append(tube([_on("main", -3.4), _on("main", 5), _on("main", 11.5)], [m["r"][0]] * 3, PINE, 14, .1, "spar", 1.9, cap=True))
    return shaded(Mesh.join(*parts), .55)


def _dimmed(m: Mesh, f) -> Mesh:
    """Darker the farther in it lies: the renderer knows no indoors."""
    return Mesh(m.v, m.f, m.n, m.c * f(m.v[:, 0])[:, None], m.s * .4, m.o, m.m)


def _carriage(at, s, height, k=1.0) -> Mesh:
    """A gun on its four-wheeled carriage, run out through the port on side ``s``; ``k``: its size against a 24-pounder, ``height`` that of its bore."""
    x, y, z = at
    oak, elm, h = (.265, .180, .108), (.225, .150, .092), (height - z) / k
    out = [_cannon((x, y - .75 * s * k, height), (0, s, .0), 3.0, True, 12, k)]
    P = lambda d, a, b: (x + d * k, y + s * a * k, z + b * k)  # noqa: E731
    for d in (.29, -.29):                                                                        # the cheeks: stepped behind, hollowed for the trunnion
        r = np.linspace(np.pi, 2 * np.pi, 5)
        edge = [(-1.05, .24), (.80, .24), (.80, h - .02), (.42, h + .04)] + [(.30 + .10 * np.cos(-t), h + .03 - .10 * abs(np.sin(t))) for t in r[::-1]] + [(.12, h + .02), (.10, h - .13), (-.22, h - .15), (-.24, h - .28), (-.56, h - .30), (-.58, h - .43), (-1.05, h - .45)]
        c = np.array([P(d - .05, a, b) for a, b in edge])
        f = [[c[0], c[1], c[1], c[1]]]
        low = [np.array(P(d - .05, a, .24)) for a, _ in edge]
        f = [[low[q], low[q + 1], c[q + 1], c[q]] for q in range(1, len(c) - 1)]
        for q in (0, .10 * k):
            out.append(grain(quads(np.array(f) + [q, 0, 0], oak, .05)))
        out.append(quads([[c[q], c[q + 1], c[q + 1] + [.10 * k, 0, 0], c[q] + [.10 * k, 0, 0]] for q in range(1, len(c) - 1)] + [[c[0], c[-1], c[-1] + [.10 * k, 0, 0], c[0] + [.10 * k, 0, 0]]], oak, .05))
        for e in (.52, -.78):
            w = 1.55 * d - (.055 if d > 0 else .055)
            out += [lathe(P(w, e, .21), [(.001, 0), (.05 * k, 0), (.19 * k, 0), (.21 * k, .015 * k), (.21 * k, .10 * k), (.19 * k, .11 * k), (.001, .11 * k)], elm, 14, .05, axis=(1, 0, 0)), lathe(P(1.55 * d + (.09 if d > 0 else -.09), e, .21), [(.045 * k, -.03 * k), (.045 * k, .03 * k), (.001, .03 * k)], IRON, 6, .1, axis=(np.sign(d), 0, 0))]
        for a in (.62, -.35):
            out.append(tube([P(d * 1.22, a, .30), P(d * 1.22, a, h - .10 if a > 0 else h - .34)], .018 * k, IRON, 4, .1))
    out += [box((1.02 * k, .15 * k, .15 * k), P(0, e, .21), oak) for e in (.52, -.78)]
    out += [box((.50 * k, 1.70 * k, .06 * k), P(0, -.12, .30), oak), tube([P(-.36, .30, h), P(.36, .30, h)], .055 * k, BRONZE, 7, .15), tube([P(-.2, -.70, h - .26), P(.2, -.70, h - .26)], .07 * k, elm, 6)]
    for d in (.36, -.36):                                                                         # the breeching, slack, to a ring in the side
        t = np.linspace(0, 1, 7)
        a, b = np.array(P(.12 * np.sign(d), -.98, h - .06)), np.array(P(2.0 * d, 1.05, h - .18))
        out.append(tube(a + t[:, None] * (b - a) - np.array([0, 0, 1.0]) * (.30 * k * 4 * t * (1 - t))[:, None] + np.array([1.0, 0, 0]) * (np.sign(d) * .20 * k * np.sin(np.pi * t))[:, None], .030 * k, (.27, .21, .13), 5, .02))
    return Mesh.join(*out)


def _keel_part(x0) -> list[Mesh]:
    out = []
    for m in _keel():
        keep = m.v[:, 0] <= x0 + 1e-6
        if keep.any() and not keep.all():
            m.v = np.where((m.v[:, 0] > x0)[:, None], np.array([1, 0, 0]) * x0 + m.v * [0, 1, 0] + [0, 0, -4.3], m.v)
            low = m.v[:, 2] > -4.35
            m.v[(m.v[:, 0] >= x0 - 1e-6) & ~low & keep] += 0
            m.f = m.f[keep[m.f].any(1)]
        if keep.any():
            out.append(m)
    return out + [quads([[(x0 + .01, -.18, -4.8), (x0 + .01, .18, -4.8), (x0 + .01, .18, -4.3), (x0 + .01, -.18, -4.3)]], (.52, .37, .22), .04, "end grain"),
                  quads([[(-22.9, s, -4.8), (x0, s, -4.8), (x0, s, -4.18), (-22.9, s, -4.18)] for s in (.18, -.18)], TAR, .08, "hull")]


def _decks_aft(x0) -> list[Mesh]:
    """Rails, decks and castle fronts abaft the cut."""
    out = []
    for m in _sides() + _decks():
        inside = m.v[:, 0] <= x0 + 1e-6
        if inside.all():
            out.append(m)
        elif inside.any():
            m.f = m.f[inside[m.f].all(1)]
            if len(m.f):
                out.append(m)
    return out


# ------------------------------------------------------------------------------------------------- flags, boats, the sea
def _pennant(root, length, half_w, wind, t, strength, seed, staff) -> Mesh:
    """A flag of three tongues, streaming along ``wind`` from a staff."""
    d = np.array([wind[0], wind[1], 0.0])
    d /= max(np.linalg.norm(d), 1e-6)
    side = np.array([-d[1], d[0], 0.0])
    d3 = lambda u, v, k, lane, tip: _cloth(np.asarray(root, float), d, side, np.asarray(staff, float), u, v, k, lane, tip, length, half_w, t, strength, seed)  # noqa: E731
    split = 0.56
    u, v = np.meshgrid(np.linspace(0, split, 16), np.linspace(-1, 1, 10), indexing="ij")
    parts = [d3(u, v, 0 * u, 0, 1.0)]
    for lane in (-1, 0, 1):
        u, e = np.meshgrid(np.linspace(0, 1, 13), np.linspace(-1 / 3, 1 / 3, 4), indexing="ij")
        tip = 1.0 if lane else 0.90
        parts.append(d3(split + (tip - split) * u, lane * 2 / 3 + e * (1 - 0.97 * u ** 1.15) + 0.0 * u, u, lane, tip))
    return Mesh.join(*parts)


def _cloth(root, d, side, staff, u, v, k, lane, tip, length, half_w, t, strength, seed) -> Mesh:
    X = u * length
    phase = 2 * np.pi * (X / (0.62 * length + 0.6) - t * (0.75 + 0.35 * strength)) + seed
    amp = (0.03 + 0.10 * u) * (0.35 + 0.65 * strength) * length * 0.72
    wave = (amp * np.sin(phase + 0.6 * v) + 0.32 * amp * np.sin(2.3 * phase + 1.7 * v + 1.3) + 0.03 * length * k * np.sin(1.7 * phase + 2.1 * lane)) * np.minimum(1, 5 * u)
    a = (0.12 + 0.95 * (1 - strength)) * u ** 0.8
    p = root + (X * np.cos(a))[..., None] * d + wave[..., None] * side + staff * (v * half_w)[..., None]
    p[..., 2] -= X * np.sin(a) * 0.8 + 0.022 * length * np.sin(phase * 0.8 + v + 1.5 * lane * k) * u
    return _sheet(p, (0.060, 0.150, 0.330), np.stack([X, v, np.full(u.shape, half_w)], -1), "flag")


def flags(t, wind=(1.0, 0.0), strength=1.0) -> Mesh:
    """The flags at the trucks, the jack and the ensign at time ``t``; ``wind``: where it blows to (body axes), ``strength`` 0 to 1."""
    up = np.array([0, 0, 1.0])
    out = [_pennant((-29.0, 0, 19.4), 6.6, 1.75, wind, t, strength, 0.0, (-.22, 0, .975)), _pennant(_sprit(23.2) + [0, 0, 6.3], 2.7, .75, wind, t, strength, 2.0, up)]
    for k, (name, size) in enumerate((("fore", 3.9), ("main", 5.0), ("mizzen", 3.3))):
        m = MASTS[name]
        at = _on(name, m["truck"] - 0.05 - size * .27) + [m["r"][1] + m["tr"][0] + (m["tr"][1] + .09 if m["gallant"] else 0), 0, 0]
        out.append(_pennant(at, size, size * .26, wind, t, strength, 3.1 * k + 1, up))
    return Mesh.join(*out)


def _person(at, coat, seed=0, pose="sit", face=0.0, hands=None) -> Mesh:
    """A man of the time, small in the picture: a felt hat, a doublet with a collar, breeches, stockings.  ``face``: degrees from +x."""
    from scipy.interpolate import PchipInterpolator
    g = np.random.default_rng(seed)
    hose, hat = [(0.17, 0.13, 0.10), (0.27, 0.235, 0.185), (0.11, 0.125, 0.15)][g.integers(3)], [(0.075, 0.062, 0.052), (0.20, 0.150, 0.10), (0.16, 0.115, 0.08), (0.24, 0.205, 0.155), (0.21, 0.085, 0.06), (0.12, 0.135, 0.15)][g.integers(6)]
    hair, stocking = [(0.17, 0.105, 0.06), (0.32, 0.215, 0.105), (0.10, 0.07, 0.05), (0.24, 0.20, 0.16)][g.integers(4)], (0.42, 0.38, 0.31)
    def T(p, r, c, s=8, n=2):
        p, r = np.asarray(p, float), np.asarray(r, float)
        u, w = np.arange(len(p)), np.linspace(0, len(p) - 1, (len(p) - 1) * n + 1)
        return tube(PchipInterpolator(u, p)(w), PchipInterpolator(u, r)(w), c, s, .02, cap=True)
    up = 0.0 if pose == "sit" else 0.86
    m = [T([(-.02, 0, up - .04), (-.02, 0, up + .06), (.0, 0, up + .22), (.015, 0, up + .40), (.02, 0, up + .50), (.03, 0, up + .56)], [.15, .165, .150, .175, .135, .07], coat, 10)]
    if pose == "sit":
        m += [T([(-.02, .09 * s, .04), (.20, .12 * s, .10), (.40, .13 * s, .07), (.44, .13 * s, .05)], [.105, .118, .092, .060], hose) for s in (1, -1)]
        m += [T([(.43, .12 * s, .06), (.46, .12 * s, -.16), (.44, .12 * s, -.33), (.58, .125 * s, -.37)], [.060, .056, .040, .042], stocking, 6) for s in (1, -1)]
    else:
        m += [T([(-.01, .08 * s, up), (.02 * s, .105 * s, up - .22), (.02 * s, .11 * s, up - .38), (.02 * s, .11 * s, up - .43)], [.125, .130, .100, .060], hose) for s in (1, -1)]
        m += [T([(.02 * s, .11 * s, up - .42), (.015 * s - .02, .115 * s, up - .62), (-.02, .12 * s, .06), (.12, .13 * s, .035)], [.058, .058, .042, .045], stocking, 6) for s in (1, -1)]
    z = up + .72
    m += [T([(.03, 0, up + .50), (.04, 0, z - .07)], [.055, .050], SKIN, 7), lathe((.03, 0, up + .535), [(.05, .045), (.085, .030), (.125, -.005), (.05, -.008)], (0.47, 0.435, 0.36), 9),
          T([(.055, 0, z - .11), (.055, 0, z - .05), (.045, 0, z + .03), (.035, 0, z + .10)], [.045, .078, .093, .065], SKIN, 9), T([(.145, 0, z - .005), (.158, 0, z - .03)], [.016, .020], SKIN, 5),
          T([(-.03, 0, z - .11), (-.02, 0, z - .02), (.0, 0, z + .06)], [.055, .090, .092], hair, 8)]
    if g.random() < .6:
        m.append(T([(.105, 0, z - .075), (.105, 0, z - .135)], [.050, .022], hair, 6))
    kind = g.random()
    if kind < .45:                                                                                # a knitted cap, rolled at the edge
        m.append(lathe((.028, 0, z + .035), [(.098, -.015), (.113, .0), (.113, .025), (.103, .04), (.098, .075), (.070, .115), (.030, .135), (.001, .137)], hat, 11, .01, axis=(-.16, .06 * g.normal(), 1)))
    elif kind < .92:                                                                              # a soft felt hat: a low crown, a wide brim that has lost its shape
        brim, a = g.uniform(.20, .26), g.uniform(0, 6)
        h = lathe((.03, 0, z + .050), [(.09, -.005), (brim * .6, -.012), (brim, -.018), (brim * 1.01, -.008), (brim * .6, .004), (.106, .012), (.100, .055), (.086, .095), (.050, .108), (.001, .104)], hat, 14, .01, axis=(.10, .07 * g.normal(), 1))
        d = np.hypot(h.v[:, 0] - .03, h.v[:, 1])
        h.v[:, 2] += np.maximum(0, d - .11) * (.38 * np.sin(2 * np.arctan2(h.v[:, 1], h.v[:, 0]) + a) + .16 * np.sin(3 * np.arctan2(h.v[:, 1], h.v[:, 0]) + 2 * a))
        m.append(h)
    sh = up + .42
    hands = [(.40, .20, sh - .16), (.40, -.20, sh - .16)] if hands is None else hands
    for s, h in zip((1, -1), hands):
        a, h = np.array([.02, .175 * s, sh]), np.asarray(h, float)
        d = h - a
        el = .5 * (a + h) + np.array([-.03, .06 * s, -.5 * np.sqrt(max(.0, .60 ** 2 - d @ d))])
        m += [T([a, .5 * (a + el), el, .5 * (el + h), h], [.068, .068, .056, .052, .040], coat, 7, 1), T([h, h + .09 * (h - el) / np.linalg.norm(h - el)], [.040, .036], SKIN, 6, 1)]
    return Mesh.join(*m).moved(rotation(face), at)


COATS = [(0.23, 0.17, 0.12), (0.145, 0.170, 0.215), (0.34, 0.295, 0.225), (0.24, 0.10, 0.075), (0.165, 0.19, 0.14), (0.40, 0.375, 0.32)]


@lru_cache(maxsize=64)
def boat(rowers=6, kind="longboat", stroke=0.0) -> Mesh:
    """An open boat, its origin on its waterline, bow to +x.  ``kind``: 'longboat' (11 m, ``rowers`` at the oars, a man at the helm; ``stroke``
    from 0 to 1 is one pull) or 'sail', a small cargo boat of the skerries under a sprit sail, two men in her."""
    big = kind != "sail"
    L, B, D = (11.0, 2.7, 0.62) if big else (9.2, 2.9, 0.85)
    x = np.linspace(-1, 1, 33)
    k = np.linspace(0, 1, 9)
    fore, aft = np.clip((1 - x) / 1.0, 0, 1), np.clip((x + 1) / .9, 0, 1)
    wide = B / 2 * (1 - (1 - np.minimum(fore, 1)) ** 2.4) ** .8 * ((.46 if big else .12) + (.54 if big else .88) * (1 - (1 - aft) ** 2.2))
    rail = D + .45 * np.maximum(x, 0) ** 2.2 + .30 * np.maximum(-x, 0) ** 2.2
    keel = -.42 + .55 * np.maximum(x - .55, 0) ** 1.6 / .45 ** 1.6 + .18 * np.maximum(-x - .6, 0)
    wood, inner = ((0.235, 0.160, 0.100), (0.33, 0.250, 0.165)) if big else ((0.25, 0.165, 0.10), (0.42, 0.31, 0.20))
    parts = []
    def shell(s, inset):
        y = np.maximum(wide - inset, .015)[:, None] * np.sin(np.pi / 2 * k ** .72)[None] ** .9
        z = keel[:, None] + inset + (rail - keel - inset)[:, None] * (1 - np.cos(np.pi / 2 * k ** .95))[None]
        rake = np.where(x > .5, (x - .5) / .5, 0)[:, None] * .75 * k[None] ** .7
        return np.stack([np.repeat((x * (L / 2 - .5))[:, None], 9, 1) + rake, s * y, z], -1)
    g = np.linspace(0, 1.75, 9)
    for s in (1, -1):
        for inset, col in ((0.0, wood), (.05, inner)):
            p = shell(s, inset)
            m = surface(p, col, .07)
            parts.append(m.painted("clinker", np.stack([p[..., 0], np.repeat(g[None], 33, 0), p[..., 2]], -1).reshape(-1, 3)))
        r = shell(s, .02)[:, -1]
        parts.append(tube(r + [0, 0, .02], .05, (0.40, 0.27, 0.16) if big else (0.36, 0.08, 0.05), 6, .06))
        for j in range(3, 31, 3):
            rib = shell(s, .085)[j]
            parts.append(tube(rib, .028, inner, 4))
    if big:
        a = shell(1, 0)[0]
        parts.append(quads([[a[j], a[j + 1], a[j + 1] * [1, -1, 1], a[j] * [1, -1, 1]] for j in range(8)], wood, .06))
    line = np.concatenate([[(-L / 2 + .45, 0, rail[0] + .1)], np.stack([x * (L / 2 - .5), 0 * x, keel - .05], 1), shell(1, 0)[-1][1:] * [1, 0, 1] + [.04, 0, 0], [shell(1, 0)[-1][-1] * [1, 0, 1] + [.12, 0, .22]]])
    parts.append(tube(line, .055, wood, 6))
    fl = np.stack([np.stack([x[3:-4] * (L / 2 - .5), s * (wide[3:-4] * .84 - .06), 0 * x[3:-4] + .04], 1) for s in (1, -1)], 1)
    m = surface(fl, inner, .05)
    parts.append(m.painted("deck", m.v))
    at = lambda q: (float(np.interp(q, x * (L / 2 - .5), wide)), float(np.interp(q, x * (L / 2 - .5), rail)))  # noqa: E731
    if big:
        pairs = max(1, (rowers + 1) // 2)
        seats = np.linspace(2.9, -2.3, max(pairs, 2))[:pairs] if pairs > 1 else np.array([.3])
        ph = 2 * np.pi * (stroke % 1.0)
        reach, dip = np.cos(ph), np.sin(ph)                                                       # 1: hands far aft (blade forward); dip below zero: blade out of the water
        for j, q in enumerate(seats):
            w, z = at(q)
            parts.append(box((.26, 2 * w - .34, .05), (q, 0, .47), inner))
            for s in (1, -1):
                if 2 * j + (s < 0) >= rowers:
                    continue
                y = s * (w * .46)
                w2, z2 = at(q - .58)
                lock = np.array([q - .58, s * w2, z2 + .10])
                yaw = np.radians(21 * reach)
                d = np.array([np.sin(yaw), s * np.cos(yaw), 0])
                d[2] = (-.20 if dip > 0 else -.20) - .11 * dip
                d /= np.linalg.norm(d)
                a, b = lock - 1.12 * d, lock + 3.5 * d
                a[1] = a[1] if a[1] * s > .12 else s * .12
                parts += [tube([a, lock, b - .7 * d], [.026, .036, .028], (0.58, 0.44, 0.28), 6), tube([b - .7 * d, b - .45 * d, b], [.028, .075, .07], (0.58, 0.44, 0.28), 4, cap=True)]
                lean = .20 + .36 * reach
                shift = lambda z: np.clip((z - .12) / .48, 0, .95) * lean * .9                            # the back swings from the hips  # noqa: E731
                body = np.array([q + .02, y, .54])
                R = rotation(180, -0, 0)
                h = (a + .12 * d - body) @ R
                h[0] -= shift(h[2])
                man = _person((0, 0, 0), COATS[(3 * j + (s > 0)) % 6], 7 * j + s + 3, "sit", 0, [h + [0, .07, 0], h - [0, .07, 0]])
                bend = Mesh(man.v + shift(man.v[:, 2])[:, None] * [1, 0, 0], man.f, man.n, man.c, man.s)
                parts.append(bend.moved(R, body))
        parts.append(box((.5, 1.4, .05), (-4.1, 0, .46), inner))
        parts.append(_person((-4.1, .1, .58), (0.29, 0.09, 0.07), 91, "sit", 0, [(-.3, .15, .35), (.35, -.2, .15)]))
        parts += [tube([(-4.35, .2, .88), (-5.2, .02, 1.12)], .03, wood, 6), slabs([[(-5.22, -.02, 1.05), (-5.25, -.02, -.45), (-5.72, -.02, -.45), (-5.42, -.02, 1.05)]], [[0, .05, 0]], wood)]
        return shaded(Mesh.join(*parts), n=420)
    mast = np.array([1.35, 0, 0])
    parts += [tube([mast + [0, 0, -.2], mast + [0, 0, 3], mast + [0, 0, 7.0]], [.10, .09, .05], PINE, 8, .1, "spar"), box((.3, 2.5, .07), (1.35, 0, .72), inner)]
    throat, tack, peak, clew = mast + [-.12, .02, 5.7], mast + [-.12, .02, 1.45], np.array([-2.9, .75, 7.7]), np.array([-3.6, .95, 1.75])
    u, v = np.meshgrid(np.linspace(0, 1, 16), np.linspace(0, 1, 14), indexing="ij")
    U, V = u[..., None], v[..., None]
    p = (throat * (1 - U) + peak * U) * (1 - V) + (tack * (1 - U) + clew * U) * V
    p = p + (.62 * np.sin(np.pi * u ** .8) * np.sin(np.pi * v ** .9) ** .8 + .03 * np.sin(14 * u + 4 * v) * u)[..., None] * np.array([.2, .97, 0])
    parts.append(_sheet(p, (0.50, 0.31, 0.20), np.stack([4.9 * u, 5 * v, 0 * u + 60], -1)))
    parts += [tube([mast + [-.1, -.08, 1.9], peak + [0, -.05, .05]], [.05, .035], PINE, 6, .1, "spar"), tube(np.concatenate([p[0], p[1:, -1], p[-1, ::-1]]), .02, HEMP, 3)]
    parts.append(ropes([[mast + [0, 0, 6.6], (4.35, 0, 1.2)], [mast + [0, 0, 6.6], (.6, 1.35, .9)], [mast + [0, 0, 6.6], (.6, -1.35, .9)], [clew, (-3.6, .5, .95)], [peak, (-4.1, .1, 1.0)]], .016))
    parts.append(tube([(-4.3, .05, 1.15), (-3.3, .25, 1.12)], .035, wood, 6))
    parts.append(slabs([[(-4.30, -.03, 1.15), (-4.35, -.03, -.5), (-4.9, -.03, -.5), (-4.55, -.03, 1.15)]], [[0, .06, 0]], wood))
    parts += [_person((-3.2, -.35, .42), COATS[1], 5, "sit", 10, [(-.05, .45, .52), (.35, -.15, .2)]), _person((2.35, .3, .06), COATS[2], 9, "stand", 200)]
    for q, y in ((.4, .45), (-.35, -.35), (-.3, .5), (.45, -.45), (-1.2, .15)):
        parts.append(lathe((q, y, -.1), [(.001, 0), (.24, 0), (.29, .2), (.31, .4), (.29, .6), (.24, .8), (.001, .8)], (.46, .33, .19), 12, .05, "stave"))
    return shaded(Mesh.join(*parts), n=420)


@lru_cache(maxsize=16)
def crew(count=44, seed=1) -> Mesh:
    """People on the open decks, in the ship's body axes, to be launched as she is: they give her scale."""
    g = np.random.default_rng(seed)
    out, spots = [], []
    while len(out) < count:
        lo, hi, q = DECKS[g.choice(5, p=[.44, .10, .24, .14, .08])]
        x = g.uniform(lo + .8, hi - .8)
        w = float(_hull(np.array(x), np.array(q))[1]) - .75
        y = g.uniform(-w, w) if g.random() < .5 else (1 if g.random() < .5 else -1) * w * g.uniform(.80, 1)
        if any(np.hypot(x - a, y - b) < .75 for a, b in spots) or (q == 4.62 and abs(y) < 1.4 and x > -.5) or np.hypot(x + 1.4, y) < .9 or np.hypot(x + 15.4, y) < .7:
            continue
        spots.append((x, y))
        z = float(lift(x, q)) + .12 * (1 - (y / (w + .5)) ** 2)
        out.append(_person((float(_hull(np.array(x), np.array(q))[0]), y, z), COATS[g.integers(6)], int(g.integers(1 << 20)), "stand", g.uniform(0, 360), None if g.random() < .5 else [(.05, .30, .95), (.08, -.28, .93)]))
    return shaded(Mesh.join(*out), .45)


def launch(mesh, heel=0.0, trim=0.0, heading=0.0, at=(0, 0), sink=0.0, eye=None, sun=None) -> Mesh:
    """Put a ship, her flags or a boat into the world: ``heel`` in degrees to port, ``trim`` in degrees bow down, ``heading`` in degrees
    counter-clockwise from +x, ``sink`` metres deeper.  She turns about a point on the centre line a little above the water.  Given the
    camera's ``eye``, her faces are put in order, nearest first: the same picture in three quarters of the time.  Given the ``sun`` (as in
    ``Sky``), sails and flags glow where it shines on their other side."""
    pivot = np.array([0.0, 0.0, 0.5])
    R = rotation(heading, -trim, -heel)
    m = mesh.moved(R, np.array([at[0], at[1], -sink]) + pivot - R @ pivot)
    if sun is not None:
        s = np.asarray(sun, float) / np.linalg.norm(sun)
        cloth = np.isin(m.m, (PAINT["canvas sail"], PAINT["flag"]))
        thin = cloth & (m.s < 0.025)                                                                # a furled sail lets nothing through
        k = np.maximum(0, -(m.n @ s)) * thin
        white = m.c + ([1.0, 0.98, 0.93] - m.c) * np.minimum(1, k / 0.15)[:, None] + k[:, None] * [0.44, 0.405, 0.36]
        m.c = np.where((m.m == PAINT["flag"])[:, None], m.c * (1 + 0.9 * k)[:, None], np.where((m.c[:, 1] > 0.7)[:, None], white, m.c * (1 + 0.8 * k)[:, None]))
    if eye is not None:
        d = m.v[m.f[:, 0]] - np.asarray(eye, float)
        m.f = m.f[np.argsort((d * d).sum(1))]
    return m


def sheet(path="renders/ship_sheet.jpg", w=960, h=540) -> None:
    """The contact sheet: the ship from every side."""
    from dataclasses import replace
    from pathlib import Path

    from PIL import Image

    from .render3d import Camera, Shade, Sky, develop
    from .sea import Water, scene
    sky = Sky(sun=(-0.35, -0.62, 0.55), zenith=(0.16, 0.34, 0.62), horizon=(0.72, 0.82, 0.90), haze=(0.70, 0.79, 0.86), glow=(1, 0.95, 0.85), light=(1.0, 0.95, 0.86), shade=(0.42, 0.50, 0.62), see=16000, high=0.7)
    new, wave = vasa(), flags(1.3, (0.8, 0.5))
    views = [("broadside", [new, wave], Camera((4, -92, 9), (4, 0, 19.5), 48)), ("bow quarter", [new, wave], Camera((62, -44, 7), (6, 0, 17), 50)),
             ("stern quarter near", [new, wave], Camera((-46, -17, 8), (-22, 0, 9.5), 48)), ("stern quarter far", [new, wave], Camera((-88, -52, 16), (0, 0, 18), 38)),
             ("from low at the water", [new, wave], Camera((22, -21, 1.3), (2, 0, 12), 74)), ("heeled 25 degrees", [launch(k, heel=25) for k in (new, wave)], Camera((20, 33, 3.0), (-3, 4, 3.5), 58)),
             ("cut open", [half()], Camera((17, -5, 3.5), (0, 0, 1.6), 52)), ("raised", [vasa(state="raised")], Camera((36, -40, 9), (0, 0, 1.5), 50))]
    out = Image.new("RGB", (2 * w, 4 * h))
    for k, (_, things, cam) in enumerate(views):
        shade = Shade(Mesh.join(*things), sky.sun, 2200)
        img = scene(cam, w, h, sky, Water(2.0, rough=0.45), [(launch(m, eye=cam.eye, sun=sky.sun), shade) for m in things]) if k != 6 else _dry(cam, w, h, replace(sky, sun=(0.75, -0.35, 0.55)), things[0])
        out.paste(Image.fromarray(develop(img, bloom=0.3)[..., :3]), ((k % 2) * w, (k // 2) * h))
    Path(path).parent.mkdir(exist_ok=True)
    out.save(path, quality=92)


def _dry(cam, w, h, sky, mesh):
    from .render3d import Shade, draw_mesh
    img = np.tile(np.linspace(0.30, 0.10, h, dtype=np.float32)[:, None, None], (1, w, 3)) * np.array([0.8, 0.95, 1.1], np.float32)
    draw_mesh(img, cam, mesh, sky, shade=Shade(mesh, sky.sun, 2200))
    return img


if __name__ == "__main__":
    sheet()
