import math
from functools import lru_cache

from manim import AnimationGroup, CubicBezier, Ellipse, config, interpolate_color

from explainer import zh_text
from explainer.lastten.brush import fbm
from videos.lastten.vasa.common import *
from videos.lastten.vasa.s07_gust import when

NIGHT = "#0C0908"               # what a person or a thing is before the light finds it
TOP = -2.30                     # the far edge of the table, where everybody stands
HAND, NOTE = ("Z003", "P052") if not ZH else ("AR PL KaitiM GB", "AR PL KaitiM GB")


# ------------------------------------------------------------------------------------------------ the hall, painted behind the drawing
@lru_cache(4)
def _wall(w: int, h: int):
    """The bare hall in half the detail: how much light each place gives back, the evening in its windows, and where it stands."""
    w, h = max(w // 2, 2), max(h // 2, 2)
    x, y = np.meshgrid(np.linspace(-7.11, 7.11, w), np.linspace(4, -4, h))
    n = lambda k, s: np.vectorize(fbm, otypes=[float])(x * k + 50, y * k + 50, s, 4.0)
    rough = n(0.9, 3) * 0.6 + n(5.0, 9) * 0.4
    rough = (rough - rough.min()) / np.ptp(rough)
    row = np.floor((y + 4) / 0.62)
    dy, dx = np.abs((y + 4) / 0.62 - row - 0.5), np.abs(((x + 0.71 * (row % 2)) / 1.42) % 1 - 0.5)
    joint = np.clip(np.maximum((dy - 0.47) / 0.03, (dx - 0.485) / 0.015), 0, 1)
    wall = np.stack([0.34 * np.ones_like(x), 0.30 * np.ones_like(x), 0.26 * np.ones_like(x)], -1) * (0.62 + 0.55 * rough - 0.22 * joint)[..., None]
    grain = n(1.0, 5) * 0.5 + 0.5 * np.sin(26 * x + 5 * n(0.7, 1))
    stile = np.abs(((x + 0.95) / 1.9) % 1 - 0.5) * 1.9               # 0 in the middle of a panel, 0.95 at a post
    panel = (0.72 + 0.10 * grain) * np.where(stile > 0.78, 1.15, np.where(stile > 0.72, 0.45, 0.85))
    rail = np.where(np.abs(y + 0.55) < 0.10, 1.5, 1.0) * np.where(np.abs(y + 0.68) < 0.03, 0.35, 1.0)
    oak = np.stack([0.30 * panel, 0.215 * panel, 0.15 * panel], -1) * rail[..., None]
    back = np.where((y < -0.45)[..., None], oak, wall)
    beams = np.clip((y - 3.25) / 0.06, 0, 1) * (0.55 + 0.45 * (np.abs((x / 2.4) % 1 - 0.5) < 0.17))
    back = back * (1 - beams[..., None]) + beams[..., None] * np.array([0.13, 0.08, 0.05])
    glass = np.zeros_like(x)
    for c in (-6.05, 6.05):
        u, top = np.abs(x - c), 1.85 + 0.62 * np.sqrt(np.clip(1 - (np.abs(x - c) / 0.62) ** 2, 0, 1))
        hole = (u < 0.62) & (y > 0.10) & (y < top)
        reveal = (u < 0.80) & (y > -0.04) & (y < 1.85 + 0.80 * np.sqrt(np.clip(1 - (u / 0.80) ** 2, 0, 1))) & ~hole
        back[reveal] *= 0.42
        back[hole] *= 0.05
        lead = (np.abs(((x - c) / 0.31 + (y / 0.44)) % 1 - 0.5) > 0.44) | (np.abs(((x - c) / 0.31 - (y / 0.44)) % 1 - 0.5) > 0.44) | (u < 0.035)
        glass = np.where(hole & ~lead, 0.45 + 0.35 * np.clip((y - 0.1) / 2.4, 0, 1), glass)
    return back.astype(np.float32), glass.astype(np.float32), x.astype(np.float32), y.astype(np.float32)


def hall(t, w, h, lx=-3.0, wide=2.7):
    """A dark room of the castle at evening, with one light in it, at ``lx``; the light is a flame, so it is never quite still."""
    back, glass, x, y = _wall(w, h)
    f = 1 + 0.045 * math.sin(2.3 * t) + 0.035 * math.sin(5.1 * t + 1) + 0.02 * math.sin(11.3 * t + 2)
    d2 = ((x - lx - 0.05 * math.sin(0.9 * t)) / wide) ** 2 + ((y - 0.35) / (wide * 0.92)) ** 2
    lit = f * (1.05 * np.exp(-1.15 * d2) + 0.42 * np.exp(-0.17 * d2))
    img = back * (lit[..., None] * np.array([1.0, 0.66, 0.38], np.float32) + np.array([0.050, 0.058, 0.080], np.float32))
    img = img + glass[..., None] * np.array([0.036, 0.070, 0.125], np.float32)
    big = np.empty((h, w, 3), np.float32)
    from PIL import Image
    for c in range(3):
        big[..., c] = np.asarray(Image.fromarray(img[..., c].astype(np.float32)).resize((w, h), Image.BICUBIC))
    return np.maximum(big, 0)


# ------------------------------------------------------------------------------------------------------------------ light on people
def shade(m, k: float, night: str = NIGHT):
    """Take ``k`` of the light off a drawing (1: a dark shape)."""
    for s in m.family_members_with_points():
        if np.max(s.get_fill_opacities()) > 0:
            s.set_fill(interpolate_color(D.ManimColor(s.get_fill_color()), D.ManimColor(night), k), family=False)
        if s.get_stroke_width() > 0:
            s.set_stroke(interpolate_color(D.ManimColor(s.get_stroke_color()), D.ManimColor(night), k), family=False)
    return m


def live(p, seed: int = 0):
    """A person breathes, blinks and now and then looks aside."""
    rng = np.random.default_rng(seed)
    looks = [(a, rng.choice([-1, 1]) * rng.uniform(0.5, 1.0)) for a in np.cumsum(rng.uniform(1.6, 3.2, 40))]
    p.life, p.off, p.lid, u = float(rng.uniform(0, 2)), np.zeros(2), 1.0, p.height / 3.0

    def upd(m, dt):
        m.life += dt
        t = m.life
        breath = 0.022 * u * math.sin(2 * math.pi * t / 3.7)
        aside, lid = 0.0, 1.0
        for a, s in looks:
            if a < t < a + 1.1:
                aside = 0.036 * u * s * min(1.0, (t - a) / 0.15, (a + 1.1 - t) / 0.15)
            if abs(t - a - 1.2) < 0.10:
                lid = 0.15
        m.shift(UP * (breath - m.off[0]))
        m.eyes.shift(RIGHT * (aside - m.off[1]))
        if lid != m.lid:
            m.eyes.stretch(lid / m.lid, 1)
        m.off, m.lid = np.array([breath, aside]), lid
    p.add_updater(upd)
    return p


def stand(kind, x, h=4.4, facing=1, skin=0, seed=0):
    """Somebody behind the table: the bottom of the drawing goes behind its edge."""
    p = grave(A.person(kind, skin, h, facing))
    p.shift([x, TOP - 0.12 + 1.5 * h / 3.0, 0])
    return live(p, seed)


def behind(kind, x, h):
    """One of the Council, seen from behind, close to us: only a dark shape with the light on its edge."""
    parts = [D.smooth_path([(-1.12, -1.6), (-1.02, -0.74), (-0.62, -0.40), (-0.24, -0.22), (0.24, -0.22), (0.62, -0.40), (1.02, -0.74), (1.12, -1.6)]),
             Rectangle(width=0.46, height=0.5).move_to([0, -0.08, 0]), Ellipse(width=0.92, height=1.12).move_to([0, 0.56, 0])]
    if kind == "hat":
        parts += [D.smooth_path([(-0.47, 0.80), (-0.56, 0.35), (-0.50, -0.10), (0, -0.20), (0.50, -0.10), (0.56, 0.35), (0.47, 0.80), (0, 1.12)], closed=True),
                  D.smooth_path([(-0.42, 0.90), (-0.36, 1.32), (0, 1.40), (0.36, 1.32), (0.42, 0.90)]), Ellipse(width=1.76, height=0.22).move_to([0, 0.95, 0])]
    elif kind == "bonnet":
        parts.append(Ellipse(width=1.24, height=0.50).move_to([0, 1.02, 0]))
    else:
        parts.append(D.smooth_path([(-0.47, 0.70), (-0.38, 1.10), (0, 1.20), (0.38, 1.10), (0.47, 0.70)]))
    edge = VGroup(*[m.copy().set_fill("#7A4E2A", 1).set_stroke("#7A4E2A", 7) for m in parts])
    face = VGroup(*[m.set_fill("#0B0807", 1).set_stroke("#0B0807", 1) for m in parts])
    return VGroup(edge, face).scale(h / 3.0, about_point=ORIGIN).shift([x, -4.0 + 0.36 * h, 0])


def grave(p):
    """Nobody smiles in this room: the corners of the mouth, and of a moustache, go down."""
    face = next(m for m in p if p.eyes in m.submobjects)
    face[3].stretch(-0.5, 1)
    if len(face) == 8 and isinstance(face[5], VGroup):      # head, ear, nose, mouth, tuft, moustache, eyes, brows
        face[5].stretch(-0.75, 1)
    elif len(face) == 8:                                    # ... beard and the mouth drawn over it
        face[5].stretch(-0.5, 1)
    return p


def label(en, zh, x, sub=None, y=TOP - 0.40, size=30):
    """A name on the table, under its portrait."""
    g = VGroup(T(en, zh, size, INK))
    if sub:
        g.add(T(*sub, 27, "#C9B79A"))
    return g.arrange(DOWN, buff=0.13).move_to([x, y, 0], aligned_edge=UP)


def table(lx=-3.0):
    """The long table, seen from the side where the commissioners sit: its far edge at ``TOP``, wider than the frame."""
    top = Polygon([-9, TOP, 0], [9, TOP, 0], [9, -4.6, 0], [-9, -4.6, 0], stroke_width=0).set_fill(["#1A100B", "#33200F"], 1)
    top.set_sheen_direction(UP)
    edge = Line([-9, TOP, 0], [9, TOP, 0], color="#7A5230", stroke_width=5)
    boards = VGroup(*[Line([-9, y, 0], [9, y, 0], color="#0E0806", stroke_width=2.5) for y in (-2.76, -3.42)])
    glow = VGroup(*[Ellipse(width=2.4 + 0.95 * k, height=0.50 + 0.20 * k, fill_color="#FFB45E", fill_opacity=0.030, stroke_width=0).move_to([lx, -3.05, 0]) for k in range(9)])
    under = Rectangle(width=18, height=0.55, stroke_width=0).move_to([0, TOP + 0.275, 0]).set_fill(["#000000", "#000000"], [0.55, 0.0])
    under.set_sheen_direction(UP)
    g = VGroup(under, top, glow, boards, edge)
    g.set_z_index(5)
    return g


def candle(x, y, h=1.0):
    """A candle in its stick; the flame moves."""
    stick = VGroup(D.solid(Ellipse(width=0.62, height=0.16), "#8A6A34").move_to([0, 0, 0]), D.solid(Rectangle(width=0.10, height=0.28), "#8A6A34").move_to([0, 0.14, 0]),
                   D.solid(Ellipse(width=0.34, height=0.10), "#B08A46").move_to([0, 0.29, 0]), D.solid(Rectangle(width=0.17, height=0.62), "#E8DCBF").move_to([0, 0.61, 0]))
    halo = VGroup(*[Circle(r, fill_color="#FFC060", fill_opacity=0.045, stroke_width=0) for r in np.linspace(0.10, 1.25, 13)]).move_to([0, 1.06, 0])
    flame = D.solid(D.smooth_path([(0, 0.92), (0.075, 1.02), (0, 1.26), (-0.075, 1.02)], closed=True), "#FFF0C2")
    g = VGroup(halo, stick, flame).scale(h, about_point=ORIGIN).shift([x, y, 0])
    base = flame.points - flame.get_bottom()
    g.age = 0.7 * abs(x)

    def upd(m, dt):
        m.age += dt
        t = m.age
        s = 1 + 0.10 * math.sin(7.1 * t) + 0.06 * math.sin(12.7 * t + 1)
        lean = 0.10 * math.sin(2.3 * t) + 0.05 * math.sin(5.9 * t)
        flame.points = np.c_[base[:, 0] + lean * base[:, 1], base[:, 1] * s, base[:, 2]] + stick[3].get_top()
    g.add_updater(upd)
    g.set_z_index(7)
    return g


# ------------------------------------------------------------------------------------------------------------- the things pointed to
def pool(x, y, w, t=0.0, depth=0.75, k=1.0, flat=False):
    """A strip of water that ends softly on both sides; ``flat``: with a level bottom, for one that goes down behind the table."""
    xs = np.linspace(-w / 2, w / 2, 50)
    ys = 0.04 * np.sin(2.1 * xs + 1.2 * t) + 0.022 * np.sin(4.7 * xs - 1.9 * t)
    top = [np.array([x + a, y + b, 0]) for a, b in zip(xs, ys)]
    body = VMobject(stroke_width=0).set_points_as_corners([*top, *[np.array([x + a, y - depth * (1 if flat else 1 - abs(2 * a / w) ** 3.2), 0]) for a in xs[::-1]]])
    body.set_fill([A.SEA] * 9, [0.0, *[0.74 * k] * 7, 0.0]) if flat else body.set_fill([A.SEA] * 5, [0.0, 0.70 * k, 0.74 * k, 0.70 * k, 0.0])
    body.set_sheen_direction(RIGHT)
    line = VMobject().set_points_as_corners(top)
    line.set_stroke([A.SEA_LINE] * 5, 3, [0.0, 0.9 * k, k, 0.9 * k, 0.0]).set_sheen_direction(RIGHT)
    return VGroup(body, line)


def water(x, y, w, depth=0.75, z=3, flat=False):
    clock = ValueTracker(0.0)
    clock.add_updater(lambda m, dt: m.increment_value(dt))
    g = pool(x, y, w, 0, depth, 0.0, flat).set_z_index(z)
    g.age = 0.0

    def upd(m, dt):                             # it comes up by itself, because it is drawn anew on every frame
        m.age += dt
        m.become(pool(x, y, w, clock.get_value(), depth, smooth(min(1.0, m.age / 0.7)), flat).set_z_index(z))
    g.add_updater(upd)
    g.clock = clock
    return g


class Astern(VGroup):
    """The whole ship from astern: the hull cut across, and over it the masts and yards she could not carry (schematic).
    ``sails``: her topsail set, as on the day."""

    def __init__(self, at, u=0.12, tall=40.0, sails=False):
        super().__init__()
        self.ship = A.Section(at, u, mast=0)
        s = self.ship
        rig = VGroup(s._poly([(-0.42, 9.8), (0.42, 9.8), (0.13, tall), (-0.13, tall)], A.OAK, A.OAK_DARK, 1))
        if sails:
            foot = [(-11.6 + 23.2 * k / 16, 18.0 + 1.5 * math.sin(math.pi * k / 16)) for k in range(17)]
            rig.add_to_back(s._poly([(-8.4, 0.67 * tall), *foot, (8.4, 0.67 * tall)], "#DCD3BF", "#A79D86", 1.5))
        for z, half, roll in ((0.42, 13.0, 1.25), (0.67, 9.0, 1.05), (0.87, 4.6, 0.75)):
            z *= tall
            rig.add(s._poly([(-half, z), (half, z), (half, z + 0.42), (-half, z + 0.42)], "#6B4A2C", None, 0))
            if sails and half == 9.0:
                continue
            sail = [(-half * 0.93 + 2 * half * 0.93 * k / 16, z - roll * (0.75 + 0.35 * abs(math.sin(k * 1.35)))) for k in range(17)]
            rig.add(s._poly([(-half * 0.93, z), *sail, (half * 0.93, z)], A.LINEN, "#B9B09C", 1))
        for k in (-1, 1):
            rig.add(*[Line(s._pt((k * 5.0, 10.4)), s._pt((k * 0.3, tall * q)), color="#9A8462", stroke_width=1.6) for q in (0.62, 0.84)])
        s.home.update({m: m.points.copy() for m in rig.family_members_with_points()})
        self.rig = rig
        self.add(rig, s)

    def pose(self, heel, lower=0.0):
        self.ship.pose(heel, lower)
        return self


def lashed_gun():
    """A gun from the side, on its carriage, tied to the ship's side."""
    bronze, dark, wood = "#B08A3E", "#6E5424", "#6E4426"
    side = VGroup(*[D.solid(Rectangle(width=0.62, height=0.95), c, 1, "#24160D", 2).move_to([2.95, y, 0]) for y, c in ((1.55, A.OAK), (0.58, "#7E512E"), (-0.39, A.OAK), (-1.05, "#7E512E"))])
    side[3].stretch_to_fit_height(0.36).move_to([2.95, -1.05, 0])
    port = D.solid(Rectangle(width=0.66, height=0.98), "#1B2A38").move_to([2.95, 0.42, 0])
    deck = D.solid(Rectangle(width=6.1, height=0.20), A.OAK_LIGHT, 1, A.OAK_DARK, 1.5).move_to([0.22, -1.33, 0])
    barrel = D.solid(Polygon([-2.05, 0.18, 0], [-1.95, 0.02, 0], [2.75, 0.17, 0], [2.92, 0.10, 0], [2.92, 0.66, 0], [2.75, 0.59, 0], [-1.95, 0.76, 0], [-2.05, 0.60, 0]), bronze, 1, dark, 2)
    knob = D.solid(Circle(0.14), bronze, 1, dark, 2).move_to([-2.20, 0.39, 0])
    rings = VGroup(*[Line([x, 0.02 + 0.03 * (x + 2), 0], [x, 0.76 - 0.03 * (x + 2), 0], color=dark, stroke_width=5) for x in (-1.75, -0.55, 0.75, 2.1)])
    shine = Line([-1.85, 0.62, 0], [2.6, 0.50, 0], color="#E4C478", stroke_width=5, stroke_opacity=0.55)
    cheek = D.solid(Polygon([-2.10, -0.96, 0], [1.02, -0.96, 0], [1.02, 0.16, 0], [0.06, 0.16, 0], [0.06, -0.10, 0], [-0.62, -0.10, 0], [-0.62, -0.32, 0], [-1.30, -0.32, 0], [-1.30, -0.54, 0], [-2.10, -0.54, 0]), wood, 1, "#24140B", 2.5)
    bolts = VGroup(*[Dot([x, y, 0], 0.045, color="#24140B") for x, y in ((0.72, -0.12), (0.36, -0.12), (-0.28, -0.36), (-0.96, -0.56))])
    wheels = VGroup(*[VGroup(D.solid(Circle(0.27), "#8A5A34", 1, "#24160D", 3), *[Line([k, -0.24, 0], [k, 0.24, 0], color="#4A2E1A", stroke_width=2) for k in (-0.10, 0.10)],
                             D.solid(Rectangle(width=0.15, height=0.15), "#3A2416")).move_to([x, -0.96, 0]) for x in (-1.62, 0.55)])
    ring = lambda x, y: Circle(0.10, color="#4B5058", stroke_width=5).move_to([x, y, 0])
    rope = lambda *p, w=8: VGroup(D.smooth_path(p, stroke_color="#6E5A38", stroke_width=w + 3), D.smooth_path(p, stroke_color="#CDB583", stroke_width=w))
    breech = rope((2.62, -0.30), (0.9, -0.34), (-1.2, 0.02), (-2.02, 0.34), (-1.86, 0.72))
    tackle = VGroup(rope((2.62, -0.62), (0.2, -0.66), w=5), rope((2.62, -0.80), (0.2, -0.76), w=5))
    lash = rope((-0.30, -0.42), (-0.16, 0.30), (-0.30, 0.74), w=7)
    lash2 = rope((-0.10, -0.42), (0.04, 0.30), (-0.10, 0.74), w=7)
    g = VGroup(side, port, deck, barrel, shine, rings, knob, cheek, bolts, wheels, ring(2.62, -0.30), ring(2.62, -0.70), breech, tackle, lash, lash2)
    g.ropes = VGroup(breech, tackle)
    return g


def tankard(h=1.0):
    """A pewter tankard standing on its mouth: empty."""
    body = D.solid(Polygon([-0.36, 0, 0], [0.36, 0, 0], [0.28, 0.92, 0], [-0.28, 0.92, 0]), "#7F8894", 1, "#343A44", 2)
    lip, foot = D.solid(D.rrect(0.80, 0.10, 0.04), "#9AA3AF", 1, "#343A44", 1.5).move_to([0, 0.05, 0]), D.solid(D.rrect(0.66, 0.10, 0.04), "#9AA3AF", 1, "#343A44", 1.5).move_to([0, 0.92, 0])
    band = Line([-0.33, 0.36, 0], [0.33, 0.36, 0], color="#4C545F", stroke_width=3)
    shine = D.solid(Polygon([-0.24, 0.12, 0], [-0.13, 0.12, 0], [-0.11, 0.85, 0], [-0.19, 0.85, 0]), "#C6CDD6", 0.55)
    handle = CubicBezier([0.33, 0.20, 0], [0.78, 0.20, 0], [0.70, 0.86, 0], [0.29, 0.76, 0], color="#7F8894", stroke_width=9 * h)
    return VGroup(handle, body, band, shine, lip, foot).scale(h, about_point=ORIGIN)


def pennant(t, at=(4.7, 2.75), long=4.7):
    """A long flag at a masthead in almost no wind: it hangs, and its end stirs."""
    u = np.linspace(0, 1, 46)
    a = np.radians(-85 + 7 * math.sin(0.7 * t) * u + 12 * u ** 1.4 + (8 + 5 * math.sin(0.5 * t + 1)) * u * np.sin(5.2 * u - 1.6 * t))
    step = long / 45
    x, y = at[0] - np.r_[0, np.cumsum(step * np.cos(a[1:]))], at[1] + np.r_[0, np.cumsum(step * np.sin(a[1:]))]
    nx, ny = np.gradient(-y), np.gradient(x)
    n = np.hypot(nx, ny)
    nx, ny = nx / n, ny / n
    wide = 0.42 * (1 - 0.45 * u)
    strip = lambda lo, hi, c: D.solid(VMobject().set_points_as_corners([*[np.array([p + q * r * lo, s + v * r * lo, 0]) for p, q, r, s, v in zip(x, nx, wide, y, ny)],
                                      *[np.array([p + q * r * hi, s + v * r * hi, 0]) for p, q, r, s, v in zip(x[::-1], nx[::-1], wide[::-1], y[::-1], ny[::-1])],
                                      [x[0] + nx[0] * wide[0] * lo, y[0] + ny[0] * wide[0] * lo, 0]]), c, 1)
    return VGroup(strip(-1, 1, "#35608C"), strip(-0.26, 0.26, "#D2A844"))


def plan(w=5.0, sheet=True):
    """The measurements, as chapter 2 drew them: how long and how broad, and no drawing of the ship, because there was none."""
    k, ink = w * 0.45, A.INKBROWN

    def ruled(y, half, en, zh):
        line = VGroup(Line([-half, y, 0], [half, y, 0]), *[Line([x, y - 0.14, 0], [x, y + 0.14, 0]) for x in (-half, half)]).set_stroke(ink, 5)
        return VGroup(line, T(en, zh, 34, ink).move_to([0, y + 0.40, 0]))
    g = VGroup()
    g.long, g.broad = ruled(-0.36 * k - 0.10, k, "the keel", "龙骨"), ruled(0.20 * k + 0.02, 0.29 * k, "the breadth", "船宽")
    if sheet:
        paper = A.page(w + 0.5, 0.95 * k * 1.55, fold=False)
        paper.remove(paper[2])                              # the stain would lie on the measurements
        g.add(paper)
    return g.add(g.long, g.broad)


def rule_out(m, **kw):
    """A measurement goes onto the page: the line is drawn, and its name comes with it."""
    return AnimationGroup(Create(m[0]), FadeIn(m[1]), **kw)


def chair(h=3.6):
    """A tall chair of the time with nobody in it, and an admiral's hat on its seat rail."""
    wood, hide = "#6B4426", "#5A2420"
    posts = VGroup(*[D.solid(Rectangle(width=0.17, height=3.3), wood, 1, "#20120A", 2).move_to([k * 0.95, 0.15, 0]) for k in (-1, 1)])
    knobs = VGroup(*[D.solid(Circle(0.14), "#8A5A34", 1, "#20120A", 2).move_to([k * 0.95, 1.90, 0]) for k in (-1, 1)])
    back = D.solid(Rectangle(width=1.76, height=1.95), hide, 1, "#20120A", 2).move_to([0, 0.68, 0])
    rail = VGroup(*[D.solid(Rectangle(width=1.80, height=0.17), wood, 1, "#20120A", 2).move_to([0, y, 0]) for y in (1.70, -0.36)])
    nails = VGroup(*[Dot([x, y, 0], 0.035, color="#C9A24A") for y in (1.54, -0.18) for x in np.linspace(-0.78, 0.78, 11)], *[Dot([k * 0.78, y, 0], 0.035, color="#C9A24A") for k in (-1, 1) for y in np.linspace(0.02, 1.34, 8)])
    g = VGroup(posts, back, rail, knobs, nails).scale(h / 3.6, about_point=ORIGIN)
    return g


def admirals_hat(s=1.0):
    tone = "#15171E"
    crown = D.solid(D.line_to(D.smooth_path([(-0.40, 0.92), (-0.36, 1.32), (0, 1.40), (0.36, 1.32), (0.40, 0.92)]), [-0.40, 0.92, 0]), tone, 1, "#5A6172", 2)
    brim = D.solid(D.smooth_path([(-0.86, 0.98), (-0.45, 0.86), (0, 0.83), (0.45, 0.86), (0.86, 1.02), (0.45, 0.99), (0, 0.97), (-0.45, 0.98)], closed=True), tone, 1, "#5A6172", 2)
    band = D.solid(Rectangle(width=0.80, height=0.09), "#C9A23A").move_to([0, 1.02, 0])
    q = D.solid(D.smooth_path([(-0.30, 1.02), (-0.55, 1.30), (-0.95, 1.30), (-1.12, 1.02), (-0.92, 1.08), (-0.62, 1.02)], closed=True), "#E8E3D6")
    rib = CubicBezier([-0.32, 1.04, 0], [-0.55, 1.24, 0], [-0.90, 1.26, 0], [-1.08, 1.06, 0], color="#B9B2A0", stroke_width=2.4)
    return VGroup(crown, band, brim, q, rib).scale(s)


# --------------------------------------------------------------------------------------------------------------------- the written page
def hand(s, size, color, font=None, italic=False):
    with zh_text.verbatim():
        return Text(s, font=font or HAND, font_size=size, color=color, slant="ITALIC" if italic else "NORMAL")


def put(s, size, color, x, y, font=None, italic=False):
    """A line of handwriting that starts at ``x`` and stands on ``y``."""
    t = hand("H" + s, size, color, font, italic)
    first, *rest = t.submobjects
    t.shift(UP * (y - first.get_bottom()[1]))
    t.remove(first)
    return t.shift(RIGHT * (x - t.get_left()[0]))


class Pen:
    """A quill whose nib is where the writing is."""

    def __init__(self, h=1.7):
        self.q = A.quill(h).set_z_index(9)
        self.q[0].set_fill("#D8D0BE").set_stroke("#6B5B45", 2)
        self.q[1].set_stroke("#6B5B45")
        self.nib = self.q[1].get_start() - self.q.get_center()

    def at(self, p):
        self.q.move_to(np.array([p[0], p[1], 0.0]) - self.nib)
        return self


def writing(rows, pen=None):
    """An animation that writes rows of letters one after another, the pen going with them."""
    letters, ends = [], []
    for r in rows:
        for c in (r.submobjects or [r]):
            letters.append(c)
            ends.append((c.get_right()[0], r.get_bottom()[1] + 0.25 * r.height))
    group = VGroup(*rows)
    for c in letters:
        c.set_opacity(0)

    def step(m, a):
        n = a * len(letters)
        for i, c in enumerate(letters):
            c.set_opacity(float(np.clip(n - i, 0, 1)))
        if pen:
            i = min(int(n), len(letters) - 1)
            x, y = ends[i]
            pen.at((x, y + 0.07 * math.sin(2.1 * n)))
    return UpdateFromAlphaFunc(group, step, rate_func=linear)


def drawn(path, pen=None):
    """The same for a line of script or a stroke that is one path."""
    full = path.copy()

    def step(m, a):
        m.pointwise_become_partial(full, 0, max(a, 1e-3))
        if pen:
            pen.at(m.points[-1])
    return UpdateFromAlphaFunc(path, step, rate_func=linear)


class Inquest(StoryScene):
    # ------------------------------------------------------------------------------------------------------------ small stage directions
    def till(self, vo, mark, lead=0.0, zh=None):
        """Wait for a mark or a few words of the line; ``zh``: the words to wait for in Chinese, where the sentence runs in another order."""
        dt = (when(vo, mark, zh) if zh and ZH else vo.mark_time(mark)) - lead - vo.elapsed()
        if dt > 1 / 60:
            self.wait(dt)

    def enter(self, *people, shift=LEFT * 0.35, run_time=0.75, also=()):
        """Out of the dark: first a shape, then the light on it."""
        full = [p.copy() for p in people]
        for p in people:
            shade(p, 0.94)
            p.shift(shift)
        self.play(*[FadeIn(p) for p in people], run_time=0.22)
        self.play(*[Transform(p, f) for p, f in zip(people, full)], *also, run_time=run_time, rate_func=rate_functions.ease_out_sine)

    def leave(self, *things, also=(), run_time=0.45):
        """The light goes off people first, and only then do they go: a half-transparent face would show the head under the hat."""
        for m in things:
            m.clear_updaters()
        people = [m for m in things if hasattr(m, "eyes")]
        self.play(*[Transform(p, shade(p.copy(), 0.97)) for p in people], *[FadeOut(m) for m in things if m not in people], *also, run_time=run_time)
        if people:
            self.play(*[FadeOut(p) for p in people], run_time=0.2)

    def away(self, *keep):
        """The end of a page: everybody and everything but ``keep`` goes into the dark."""
        still = {self._film, self.camera.frame, *keep}
        self.leave(*[m for m in self.mobjects if m not in still and m.family_members_with_points()])
        self.sweep(*keep, run_time=0.05)

    def cut(self, shot, **kw):
        """Dissolve to a shot without a jump of the camera; returns the animation that brings the camera back to its place."""
        fr = self.camera.frame
        w, c = fr.width, fr.get_center().copy()
        self.film(shot, **kw)
        fr.set(width=w).move_to(c)
        return fr.animate.set(width=config.frame_width).move_to(ORIGIN)

    def dimmed(self, p, k):
        return Transform(p, shade(p.copy(), k))

    def construct(self):
        self.mark("music:inquest")
        self.chapter("6", "God must know", "上帝一定知道", shot=shots.castle_dusk)
        self.wait(1.5)
        self.captain()
        self.witnesses()
        self.builders()
        self.words()
        self.manuscript()
        self.crowned()

    def captain(self):
        self.film(hall, dissolve=1.0, lx=-3.4)
        tab, light = table(-3.4), candle(-0.42, -2.95, 1.15)
        council = VGroup(*[behind(k, x, h) for k, x, h in (("cap", 1.55, 3.0), ("hat", 3.95, 3.3), ("bonnet", 6.30, 3.0))]).set_z_index(8)
        self.play(FadeIn(tab), FadeIn(light), FadeIn(council), run_time=0.7)
        self.creep(0.0013)
        man = stand("captain", -3.7, 4.5, 1, 0, 2)
        # q1 [Q3 Q4 Q5 Q6] captain before the Council
        with self.voiceover("The next day the captain, Söfring Hansson, stood before the Council. <bookmark mark='a'/>If a single gun had been loose, he said, they could hack him "
                            "into a thousand pieces. <bookmark mark='b'/>He swore that the whole crew had been sober. <bookmark mark='c'/>The fault was in the ship. She was too "
                            "unsteady to carry her own masts.") as vo:
            self.enter(man, run_time=1.1)
            name = label("Captain Söfring Hansson", "船长 瑟夫林·汉松", -3.7).set_z_index(8)
            self.till(vo, "Söfring Hansson")
            day = T("11 August 1628", "1628年8月11日", 40, INK).move_to([3.6, 1.75, 0])
            self.play(FadeIn(name), FadeIn(day), run_time=0.6)
            vo.wait_until("a")
            gun = self.rocking(lashed_gun().scale(0.98).move_to([3.35, 1.60, 0]))
            self.play(FadeIn(gun, shift=LEFT * 0.2, run_time=0.8), FadeOut(day, run_time=0.35), council.animate(run_time=0.8).shift(DOWN * 3.2))
            self.remove(council)
            said = lines(("“… into a", "“……剁成"), ("thousand pieces.”", "一千块。”"), size=48, buff=0.16).move_to([3.35, -1.28, 0])
            self.till(vo, "they could hack him", 0.1)
            self.play(FadeIn(said), run_time=0.9)
            vo.wait_until("b")
            cups = VGroup(*[tankard(1.30).move_to([1.00 + 1.55 * k, -2.70, 0], aligned_edge=DOWN) for k in range(4)]).set_z_index(7)
            sober = T("“Sober.”", "“没有人喝醉。”", 56, INK).move_to([3.2, 0.55, 0])
            gun.clear_updaters()
            self.play(FadeOut(gun), FadeOut(said), run_time=0.35)
            self.play(LaggedStart(*[FadeIn(c, shift=DOWN * 0.18) for c in cups], lag_ratio=0.25), run_time=0.9)
            self.wait(max(0.02, min(vo.mark_time("sober") - 0.35, vo.mark_time("c") - 2.0) - vo.elapsed()))
            self.play(FadeIn(sober), run_time=0.5)
            self.till(vo, "c", 0.35)
            self.play(FadeOut(cups), FadeOut(sober), run_time=0.35)
            ship, sea = self.astern((4.72, -1.15), sway=8.0)
            self.add(sea)
            self.play(FadeIn(ship), run_time=0.7)
            vo.wait_until("c")
            crank = lines(("“Nothing but", "“毛病就一条："), ("crankness.”", "不稳。”"), size=44, buff=0.16).move_to([0.85 if not ZH else 0.70, 0.85, 0])
            if not ZH:
                crank.add(T("(crank: unsteady)", None, 30, SOFT).next_to(crank, DOWN, buff=0.34, aligned_edge=LEFT).shift(RIGHT * 0.17))
            small = T("(schematic)", "（示意图）", 22, SOFT).move_to([4.72, -2.04, 0]).set_z_index(6)
            self.till(vo, "She was too unsteady", 0.2)
            self.play(FadeIn(crank), FadeIn(small), run_time=0.7)
        self.wait(0.3)
        self.tab, self.light = tab, light
        self.away(tab, light)

    def rocking(self, g, by=1.3):
        """A piece of the ship's side in a swell: it leans a little one way and the other, and what is tied stays tied."""
        g.age, g.turned, mid = 0.0, 0.0, g.get_center().copy()

        def upd(m, dt):
            m.age += dt
            a = by * min(1.0, m.age / 1.2) * math.sin(1.5 * m.age)
            m.rotate(math.radians(a - m.turned), about_point=mid)
            m.turned = a
        return g.add_updater(upd)

    def astern(self, at, sway=0.0, u=0.118, sails=False, wide=4.3):
        ship = Astern(at, u, sails=sails)
        ship.pose(0)
        ship.age = 0.0

        def upd(m, dt):
            m.age += dt
            m.pose(round(sway * min(1.0, m.age / 1.5) * math.sin(1.25 * m.age) + 0.4 * sway / 8 * math.sin(2.9 * m.age), 1))
        if sway:
            ship.add_updater(upd)
        sea = water(at[0] - 0.15, at[1], wide, 0.68)
        self.add(sea.clock)
        return ship, sea

    def witnesses(self):
        # q2 [Q12 Q17 Q24 Q20 Q35] witness by witness; an empty chair for the admiral
        home = self.cut(hall, dissolve=0.7, lx=0.0, wide=4.6)
        tab = table(0.0).shift(UP * 0.35)
        kinds = ["partner", "old", "lawyer", "officer", "partner", "old", "lawyer", "officer", "partner", "old", "officer", "lawyer", "old", "partner", "officer", "lawyer", "old"]
        cloth = ["#2B2A31", "#3B2B26", "#27313F", "#3A3431", "#2E3A34", "#40302F", "#24242C"]
        bench = VGroup()
        for k, kind in enumerate(kinds):
            p = grave(A.person("officer" if kind == "old" else kind, (k * 3 + 1) % 4, 1.85 if k != 8 else 2.05, 1 if k < 8 else -1))
            if kind == "old":                                                                  # grey, but not in the dead shipwright's bonnet
                for m in p.family_members_with_points():
                    if m.get_fill_opacity() > 0 and m.get_fill_color().to_hex().upper() == "#4A3222":
                        m.set_fill("#C9C5BC", family=False)
            p[1 if kind == "partner" else 0].set_fill(cloth[(k * 3) % 7])                      # nobody here is one of the witnesses
            bench.add(p.move_to([(k - 8) * 0.765, TOP + 0.28, 0], aligned_edge=DOWN).set_z_index(2 - 0.1 * abs(k - 8)))
        lit = [shade(p.copy(), 0.10 + 0.045 * abs(k - 8)) for k, p in enumerate(bench)]
        for p in bench:
            shade(p, 0.97)
        lights = VGroup(*[candle(x, TOP - 0.62, 0.90) for x in (-4.21, 0.0, 4.21)])
        self.add(bench)
        self.play(FadeIn(bench), FadeOut(self.tab), FadeOut(self.light), FadeIn(tab), FadeIn(lights), home, run_time=0.6)
        self.creep(0.004)
        with self.voiceover("In September, seventeen commissioners sat in the castle. <bookmark mark='a'/>The lieutenant said he would never have thought a ship could capsize in "
                            "such light weather. <bookmark mark='b'/>The master said she was narrow in the bottom, and had no belly. <bookmark mark='c'/>He also told them about "
                            "the thirty men. <bookmark mark='d'/>The admiral was abroad, and he was never questioned.") as vo:
            day = T("5 September 1628", "1628年9月5日", 40, INK).move_to([0, 2.62, 0])
            count = T("17 commissioners", "十七位委员", 64, bold=True).move_to([0, 1.62, 0])
            order = sorted(range(17), key=lambda k: abs(k - 8))
            self.play(FadeIn(day), LaggedStart(*[Transform(bench[k], lit[k]) for k in order], lag_ratio=0.09), run_time=1.0)
            for k, p in enumerate(bench):
                live(p, 40 + k)
            self.play(FadeIn(count), run_time=0.6)
            self.till(vo, "a", 0.95)
            home = self.cut(hall, dissolve=0.6, lx=-3.4)
            old, tab, light = VGroup(day, count, lights, tab), table(-3.4), candle(-0.42, -2.95, 1.15)
            self.leave(*bench, also=[FadeOut(old), FadeIn(tab), FadeIn(light), home], run_time=0.5)
            self.remove(bench)
            man = stand("lieutenant", -3.7, 4.5, 1, 1, 5)
            flag = self.flag()
            self.enter(man, run_time=0.6, also=[FadeIn(flag)])
            self.add(flag.clock)                                                        # it stirs only once it is there: drawn anew, it would not fade in
            flag.cloth.add_updater(lambda m: m.become(pennant(flag.clock.get_value(), (4.46, 2.95))))
            vo.wait_until("a")
            self.creep(0.0013)
            name = label("Lieutenant Petter Gierdsson", "上尉 彼得·耶尔德松", -3.7).set_z_index(8)
            self.play(FadeIn(name), run_time=0.5)
            calm = lines(("“… in such", "“……这么小的风，"), ("light weather.”", "也能把船吹翻。”"), size=46, buff=0.16).move_to([0.55, 0.45, 0])
            self.till(vo, "in such light weather", 0.15, "这么小")
            self.play(FadeIn(calm), run_time=0.8)
            self.till(vo, "b", 0.45)
            self.leave(man, name, calm, flag)
            man = stand("master", -3.7, 4.5, 1, 0, 9)
            ship = A.Section((3.45, 0.38), 0.33, stones=60).pose(0)
            sea = water(3.45, 0.38, 6.3, 2.05)
            self.add(sea.clock, sea)
            small = T("(schematic)", "（示意图）", 22, SOFT).move_to([3.45, 3.42, 0])
            self.enter(man, run_time=0.6, also=[FadeIn(ship), FadeIn(small)])
            vo.wait_until("b")
            name = label("The master, Jöran Matsson", "航海长 约兰·马特松", -3.7).set_z_index(8)
            pts = [p for p in C.section() if p[1] < 4.6]
            pts.sort(key=lambda p: p[0])
            low = VMobject(stroke_color=RED, stroke_width=9).set_points_as_corners([ship.place(p) for p in pts]).set_z_index(4)
            narrow, none = T("narrow in the bottom,", "底下太窄，", 32 if not ZH else 38, RED, bold=True), T("no belly", "没有肚子", 32 if not ZH else 38, INK, bold=True)
            VGroup(narrow, none).arrange(RIGHT, buff=0.22 if not ZH else 0.10, aligned_edge=UP).move_to([3.45, -1.86, 0]).set_z_index(4)
            self.play(FadeIn(name), run_time=0.4)
            self.till(vo, "narrow in the bottom", 0.15)
            self.play(Create(low), FadeIn(narrow), run_time=0.8)
            self.wait(max(0.02, min(vo.mark_time("and had no belly") - 0.1, vo.mark_time("c") - 1.9) - vo.elapsed()))
            full = D.smooth_path([(-6.1, 6.0), (-6.45, 3.6), (-5.4, 1.4), (-2.6, 0.25), (0, 0.0), (2.6, 0.25), (5.4, 1.4), (6.45, 3.6), (6.1, 6.0)])
            full.points = np.array([ship.place(p) for p in full.points])
            belly = DashedVMobject(full.set_stroke(INK, 4), num_dashes=34).set_z_index(4)
            self.play(FadeIn(belly), FadeIn(none), run_time=0.5)
            self.till(vo, "c", 0.35)
            for m in (ship, sea):
                m.clear_updaters()
            self.play(FadeOut(VGroup(ship, sea, low, narrow, none, small, belly)), run_time=0.35)
            # the side of the ship again, enlarged, as in the test itself: plank after plank goes under, and turns red
            PL, line = 0.50, -0.55
            side = A.planks(8, 3.7, PL).move_to([2.70, line - 3 * PL, 0], aligned_edge=DOWN)
            reds = VGroup(*[Rectangle(width=3.7, height=PL * 0.95, fill_color=RED, fill_opacity=0.62, stroke_color="#FF9C94", stroke_width=2).move_to(side[3 + k][0]) for k in range(3)]).set_z_index(4).set_opacity(0)
            tide = water(2.90, line, 7.4, 1.95, flat=True)
            self.add(tide.clock, tide)
            thirty = T("30 men", "三十个人", 50, bold=True).move_to([2.70, 2.78, 0])
            planked = [T(w, "块船板", 32, RED, bold=True).move_to([5.72, -1.86, 0]).set_z_index(4) for w in ("plank", "planks")]
            count = [T(str(n), None, 84, RED, bold=True).move_to([5.72, -1.08, 0]).set_z_index(4) for n in (1, 2, 3)]
            self.add(reds)
            self.play(FadeIn(side), FadeIn(thirty), run_time=0.45)
            vo.wait_until("c")
            step = max(0.42, min(0.8, (vo.mark_time("d") - vo.elapsed() - 0.75) / 3))
            late = lambda a: smooth(max(0.0, (a - 0.38) / 0.62))                       # one figure is gone before the next comes up  # noqa: E731
            for k in range(3):
                extra = [FadeIn(count[0]), FadeIn(planked[0])] if k == 0 else [FadeOut(count[k - 1], run_time=0.15), FadeIn(count[k], run_time=0.4, rate_func=late)]
                if k == 1:
                    extra += [FadeOut(planked[0], run_time=0.15), FadeIn(planked[1], run_time=0.4, rate_func=late)]
                sunk = reds.copy().shift(DOWN * PL)
                sunk[k].set_fill(opacity=0.62).set_stroke(opacity=1)
                self.play(side.animate(run_time=step).shift(DOWN * PL), Transform(reds, sunk, run_time=step), *extra)     # (a run_time given to play would replace theirs)
            self.till(vo, "d", 0.45)
            self.leave(man, name, side, reds, tide, thirty, count[2], planked[1])
            seat = chair(3.75).move_to([-3.55, TOP - 0.25, 0], aligned_edge=DOWN)
            hat = admirals_hat(1.30).move_to([-3.62, 0, 0]).set_z_index(8)
            hat.move_to([-3.62, TOP - 0.36, 0], aligned_edge=DOWN)
            self.enter(seat, shift=ORIGIN, run_time=0.6, also=[FadeIn(hat)])
            vo.wait_until("d")
            who = T("Admiral Klas Fleming", "海军上将 克拉斯·弗莱明", 44 if not ZH else 40, bold=True).move_to([3.0, 0.95, 0])
            away = T("abroad", "在国外", 40, SOFT).next_to(who, DOWN, buff=0.40)
            never = T("never questioned", "始终无人讯问", 46, RED, bold=True).next_to(away, DOWN, buff=0.40)
            self.play(FadeIn(who), run_time=0.6)
            self.till(vo, "abroad")
            self.play(FadeIn(away), run_time=0.5)
            self.till(vo, "never questioned", 0.2)
            self.play(FadeIn(never), run_time=0.6)
        self.wait(0.6)
        self.tab, self.light = tab, light
        self.away(tab, light)

    def flag(self):
        clock = ValueTracker(0.0)
        clock.add_updater(lambda m, dt: m.increment_value(dt))
        pole = VGroup(Line([4.55, TOP, 0], [4.55, 3.25, 0], color=A.OAK, stroke_width=13), Line([4.51, TOP, 0], [4.51, 3.25, 0], color=A.OAK_LIGHT, stroke_width=3), Circle(0.13, fill_color="#C9A23A", fill_opacity=1, stroke_width=0).move_to([4.55, 3.33, 0]))
        cloth = pennant(0, (4.46, 2.95))
        g = VGroup(pole, cloth)
        g.cloth, g.clock = cloth, clock
        return g

    def builders(self):
        # q3 [Q26 Q28 Q29] Jacobsson, de Groote, the prosecutor
        home = self.cut(hall, dissolve=0.6, lx=-3.3, wide=3.3)
        tab, light = self.tab, self.light
        one = stand("builder", -4.95, 3.7, 1, 1, 12)
        two = stand("partner", -1.25, 3.7, 1, 2, 13)
        law = stand("lawyer", 5.22, 3.7, -1, 0, 14)
        sheet = plan(6.3).move_to([2.75, -0.08, 0])
        new = candle(1.02, -3.42, 0.85)
        self.play(home, FadeOut(light), FadeIn(new), run_time=0.5)
        light = new
        with self.voiceover("The shipwright, Hein Jacobsson, said he had followed the measurements he was given, and the king's command. <bookmark mark='a'/>The dead builder's "
                            "partner, Arendt de Groote, said that no shipwright would find fault with her. <bookmark mark='b'/>Then why, asked the prosecutor, did she capsize?") as vo:
            paper = sheet[0]
            self.enter(one, run_time=0.7)
            self.creep(0.0013)
            n1 = label("Hein Jacobsson", "海因·雅各布松", -4.95, ("shipwright", "造船师")).set_z_index(8)
            self.play(FadeIn(n1), run_time=0.6)
            self.till(vo, "he had followed", 0.35)
            self.play(FadeIn(paper, shift=UP * 0.15), run_time=0.6)
            self.till(vo, "the measurements", 0.15)
            self.play(rule_out(sheet.long), run_time=0.7)
            self.play(rule_out(sheet.broad), run_time=0.5)
            king = A.crown(1.25).move_to([2.75, 2.85, 0])
            self.till(vo, "the king's command", 0.15)
            self.play(FadeIn(king, shift=DOWN * 0.15), run_time=0.7)
            self.till(vo, "a", 0.3)
            ship, sea = self.astern((2.75, -1.15), sway=1.2, u=0.085, sails=True, wide=3.3)
            ship.set_z_index(-1)
            self.play(FadeOut(VGroup(sheet, king)), run_time=0.3)
            self.add(sea)
            self.enter(two, shift=RIGHT * 0.3, run_time=0.7, also=[self.dimmed(one, 0.45), FadeIn(ship)])
            n2 = label("Arendt de Groote", "阿伦特·德赫罗特", -1.25, ("builder's partner", "造船师的合伙人")).set_z_index(8)
            self.play(FadeIn(n2), run_time=0.5)
            good = T("no fault", "挑不出毛病", 50 if not ZH else 44, BLUE, bold=True).move_to([5.20 if not ZH else 5.02, 1.72, 0])
            small = T("(schematic)", "（示意图）", 22, SOFT).move_to([2.75, -2.04, 0]).set_z_index(6)
            self.till(vo, "no shipwright would", 0.0, "都挑不出")
            self.play(FadeIn(good), FadeIn(small), run_time=0.6)
            self.till(vo, "b", 0.5)
            self.play(FadeOut(good), run_time=0.3)
            why = T("“What is the reason it capsized?”", "“那么，船为什么会翻？”", 48, INK, bold=True).move_to([0, 3.10, 0])
            self.enter(law, shift=RIGHT * 0.35, run_time=0.6)
            vo.wait_until("b")
            n3 = label("the prosecutor", "检察官", 5.22).set_z_index(8)
            ship.clear_updaters()
            start = ship.ship.heel
            self.mark("hit:timber")
            over = UpdateFromAlphaFunc(ship, lambda m, a: m.pose(round(start + (45 - start) * a ** 2, 1), 1.5 * a ** 3), rate_func=linear, run_time=2.0)
            self.play(FadeIn(n3, run_time=0.6), FadeIn(why, run_time=0.9), FadeOut(small, run_time=0.8), over)
            self.wait(0.5)
            sea.clear_updaters()
            self.play(FadeOut(ship), FadeOut(sea), run_time=0.8)
        self.mark("music:none")
        self.gone = (one, two, law, n1, n2, n3, why, tab, light)
        self.wait(1.0)

    def words(self):
        one, two, law, n1, n2, n3, why, tab, light = self.gone
        # q4 [Q29 Q30] the words; then the measurements passed up to a crown
        with self.voiceover("They answered that they did not know. <bookmark mark='a'/>“God must know.” <bookmark mark='b'/>And de Groote said that he had told the king how long "
                            "and how wide she was. The king had been satisfied, and wanted it so.") as vo:
            for m in (one, two, law):
                m.clear_updaters()
            low = [p.copy() for p in (one, two)]
            for p in low:
                p.eyes.shift(DOWN * 0.055 + LEFT * 0.03).stretch(0.6, 1)
            shade(low[1], 0.12)
            self.play(Transform(one, low[0]), Transform(two, low[1]), self.dimmed(law, 0.72), FadeOut(VGroup(why, n3)), run_time=1.0)
            self.till(vo, "a", 0.70)
            self.dim(0.07, 0.6)
            self.play(*[Transform(p, shade(p.copy(), 1.0, "#050302")) for p in (one, two, law)], FadeOut(VGroup(n1, n2, tab)), FadeOut(light), run_time=0.55)
            self.remove(one, two, law)
            god = T("“God must know.”", "“上帝一定知道。”", 96, INK, bold=False).move_to([0, 0.15, 0])
            self.creep(0.006)
            self.play(FadeIn(god), run_time=0.6)
            vo.wait_until("a")
            vo.wait_until("b")
            self.till(vo, "had told the king", 0.15)
            self.film(hall, dissolve=1.0, lx=-3.9, wide=2.3)
            tab, light = table(-3.9), candle(-1.75, -3.10, 1.10)
            man = stand("partner", -4.6, 4.2, 1, 2, 21)
            self.play(FadeOut(god), FadeIn(tab), FadeIn(light), run_time=0.45)
            sheet = plan(5.2, sheet=False)
            sheet.set_color(AMBER).move_to([1.90, -0.30, 0])
            self.enter(man, run_time=0.45)
            self.till(vo, "how long and", 0.1)
            self.play(rule_out(sheet.long), run_time=0.6)
            self.till(vo, "how wide", 0.05)
            self.play(rule_out(sheet.broad), run_time=0.45)
            king = A.crown(2.0).move_to([3.0, 2.25, 0])
            glow = VGroup(*[Circle(r, fill_color="#FFC765", fill_opacity=0.030, stroke_width=0) for r in np.linspace(0.6, 2.4, 10)]).move_to(king)
            self.till(vo, "The king had been satisfied", 0.55)
            self.play(FadeIn(glow), FadeIn(king), sheet.animate.move_to([3.0, 0.0, 0]), run_time=1.1)
            so = T("“… and wanted to have it so.”", "“要的就是这样的船。”", 38 if not ZH else 50, AMBER).move_to([3.15, -1.68, 0])
            self.till(vo, "wanted it so", 0.25)
            self.play(FadeIn(so), run_time=0.7)
        self.wait(0.7)
        self.away()

    def manuscript(self):
        # q5 [Q31] the page: a line struck out, a margin note
        self.hush(0.42, shot=hall, lx=0.0, wide=4.0)
        self.mark("music:inquest")
        full = A.page(12.7, 14.2, fold=False).move_to([0, -3.35, 0])          # its top edge at 3.75; the lower half is out of sight
        full.add(full.sheet.copy().set_stroke(width=0).set_fill(["#1E0F04", "#1E0F04"], [0.62, 0.0]).set_sheen_direction(UP))
        rule = Line([-2.52, 3.55, 0], [-2.52, -10.2, 0], color="#B79F70", stroke_width=2, stroke_opacity=0.6)
        ink = A.INKBROWN
        left, wide = -2.22, 7.95
        old = VGroup(*[A.script(wide * (1 if k < 1 else 0.86), 40 + k, 0.085, ink) for k in range(2)])
        for k, r in enumerate(old):
            r.move_to([left, 3.12 - 0.62 * k, 0], aligned_edge=LEFT)
        said = (["虽然国王陛下想要这样，", "可是他们更懂行，", "本该告诉国王陛下，", "可能会发生什么。"] if ZH else
                ["Even though His Royal Majesty", "wanted it so, they, who understood", "the matter better,", "should have informed His Royal Majesty", "of what could happen."])
        size = 52 if ZH else 39.5
        rows = [put(s, size, ink, left, (1.42 if ZH else 1.62) - (0.92 if ZH else 0.77) * k) for k, s in enumerate(said)]
        after = VGroup(*[A.script(wide * f, 60 + k, 0.085, ink) for k, f in enumerate((1.0, 0.97, 1.0, 0.36))])
        for k, r in enumerate(after):
            r.move_to([left, -2.02 - 0.62 * k, 0], aligned_edge=LEFT)
        note = T("Drawn from Fred Hocker's translation. Not a facsimile.", "依据弗雷德·霍克的译文绘制，并非原件影印。", 25, "#E9DCC0")
        plate = D.rrect(note.width + 0.4, 0.52, 0.08, "#0B0E14", None, 0, 0.78)
        note = VGroup(plate, note).move_to([0, -3.38, 0]).set_z_index(8)
        pen = Pen()
        for k in (0, 1):
            pen.at(rows[0][0].get_left())
        self.play(FadeIn(VGroup(full, rule, old), shift=UP * 0.2), FadeIn(pen.q), run_time=0.7)
        with self.voiceover("The prosecutor said that even though the king wanted it so, the men who understood these things better should have told him what could happen. "
                            "<bookmark mark='a'/>On the page, the end of that sentence has been struck out. <bookmark mark='b'/>In the margin, in another hand, it says that they "
                            "should have told the king correctly.") as vo:
            marks = ["even though", "the men who understood", "should have told him", "what could happen", "a"]
            if not ZH:
                marks[1:2] = ["wanted it so", "understood these things"]
            self.play(FadeIn(note), run_time=0.5)
            for k, r in enumerate(rows):
                self.till(vo, marks[k], 0.35)
                room = vo.mark_time(marks[k + 1]) - vo.elapsed() - 0.40
                self.play(writing([r], pen), run_time=float(np.clip(room, 0.7, 2.0)))
            self.play(pen.q.animate.shift(RIGHT * 0.9 + DOWN * 1.15), run_time=0.3)              # off the words, so that they can be read
            vo.wait_until("a")
            strokes = []
            for r in rows[-2:]:
                y, x0, x1 = r.get_center()[1] - 0.02, r.get_left()[0] - 0.10, r.get_right()[0] + 0.12
                xs = np.linspace(x0, x1, 9)
                strokes.append(D.smooth_path([(x, y + 0.045 * math.sin(2.2 * i + y)) for i, x in enumerate(xs)], stroke_color="#1E130B", stroke_width=5))
            self.till(vo, "the end of that sentence", 0.35)
            self.mark("hit:quill")
            for s, r in zip(strokes, rows[-2:]):
                s.set_z_index(3)
                self.play(drawn(s, pen), r.animate.set_color("#6A5338"), run_time=1.0)
            self.play(pen.q.animate.shift(RIGHT * 0.9 + DOWN * 1.15), run_time=0.5)
            words = ["造船之事，", "既然交托给他们，", "他们就该把情况", "正确地告诉", "国王陛下。"] if ZH else ["they, to whom", "the building", "was entrusted,", "should have told", "His Royal Majesty", "correctly"]
            other = VGroup(*[put(s, 31, "#24344F", -6.02, 1.00 - (0.64 if ZH else 0.57) * k, NOTE, True) for k, s in enumerate(words)])
            other.rotate(0.035)
            self.till(vo, "b", 0.45)
            second = Pen(1.5)
            second.q[0].set_fill("#6F7788").set_stroke("#343B4A", 2)
            second.at(other[0].get_left())
            self.play(FadeOut(pen.q), FadeIn(second.q), run_time=0.4)
            vo.wait_until("b")
            self.mark("hit:quill")
            self.play(writing(list(other), second), run_time=max(1.5, min(6.0, vo.remaining() - 0.8)))
            self.play(FadeOut(second.q, shift=DOWN * 0.7 + RIGHT * 0.5), run_time=0.5)
        self.wait(1.0)
        # q6 [Q33 Q35] the text stops; empty page
        pen = Pen()
        pen.at(after[0].get_left())
        cam = self.camera.frame
        with self.voiceover("Soon after that, the record breaks off. <bookmark mark='a'/>No verdict is known, and nobody was punished. <bookmark mark='b'/>The king had approved "
                            "her size himself, and to convict the builders, the museum says, might have blackened his name too.") as vo:
            self.play(FadeOut(note), FadeIn(pen.q), cam.animate.set(width=28.4).move_to([0, -3.35, 0]), run_time=0.9)
            stop = vo.mark_time("breaks off") + 0.25
            for k, r in enumerate(after):
                self.play(drawn(r, pen), run_time=max(0.2, (stop - vo.elapsed()) / (4 - k)))
            self.play(FadeOut(pen.q, shift=RIGHT * 1.6 + DOWN * 1.2), run_time=0.8)
            vo.wait_until("a")
            none = lines(("No verdict known.", "判决：无从知道。"), ("Nobody punished.", "没有人受罚。"), size=86, bold=True, buff=0.75).move_to([12.75, -3.2, 0])
            none[1].set_color(RED)
            self.play(cam.animate.move_to([5.6, -3.35, 0]), FadeIn(none[0]), run_time=0.8)
            self.till(vo, "nobody was punished", 0.1)
            self.play(FadeIn(none[1]), run_time=0.6)
            self.till(vo, "b", 0.55)
            self.sweep(run_time=0.5)
            self.level()
            self.finish(vo)

    def finish(self, vo):
        self.film(hall, dissolve=0.7, lx=0.0, wide=2.9)
        tab, light = table(0.0), candle(0.0, -3.42, 0.85)
        sheet = plan(4.9).move_to([0, -0.50, 0])
        king = A.crown(2.1).move_to([0, 2.32, 0])
        glow = VGroup(*[Circle(r, fill_color="#FFC765", fill_opacity=0.030, stroke_width=0) for r in np.linspace(0.6, 2.6, 10)]).move_to(king)
        self.play(FadeIn(tab), FadeIn(light), FadeIn(sheet, shift=UP * 0.1), FadeIn(glow), FadeIn(king), run_time=0.7)
        vo.wait_until("b")
        self.creep(0.004)
        one, two = stand("builder", -4.95, 3.7, 1, 1, 31), stand("partner", 4.95, 3.7, -1, 2, 32)
        self.till(vo, "to convict the builders", 0.45)
        self.enter(one, two, shift=ORIGIN, run_time=0.6)
        self.till(vo, "might have blackened", 0.1)
        for p in (one, two, light):
            p.clear_updaters()
        self.dim(0.02, 2.4)
        dark = [Transform(m, shade(m.copy(), k), run_time=2.2) for m, k in ((king, 0.86), (one, 1.0), (two, 1.0), (sheet, 0.95))]
        self.play(FadeOut(light, run_time=0.8), FadeOut(tab, run_time=2.2), FadeOut(glow, run_time=2.2), *dark)

    def crowned(self):
        self.mark("music:none")
        self.film(None, dissolve=1.2)
        self.sweep(run_time=0.9)
        self.wait(0.6)
