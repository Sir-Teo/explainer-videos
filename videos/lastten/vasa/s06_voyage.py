from manim import RoundedRectangle

from explainer.lastten import ship as V
from explainer.lastten.render3d import project
from videos.lastten.vasa import world as W
from videos.lastten.vasa.common import *
from videos.lastten.vasa.s01_hook import shade, when
from videos.lastten.vasa.s02_thirty import Afloat, Tracks, alive, dusk


# ------------------------------------------------------------------------------------------------------- the people on board
class Aboard(Tracks):
    """Two hundred people, each a head and shoulders: a hundred and fifty who were there, and fifty who perhaps were."""

    ACROSS, PITCH = 20, 0.325

    def __init__(self, at=(-6.35, 1.35)):
        super().__init__(sure=0.0, perhaps=0.0)
        rng = np.random.default_rng(10)
        self.folk = []
        for k in range(200):
            c, r = k % self.ACROSS, k // self.ACROSS
            x, y = at[0] + self.PITCH * c + 0.05 * (r % 2), at[1] - 0.44 * r
            sure = k < 150
            tone = ("#D9CDB4", "#C9BCA2", "#B8AE9A", "#E3D9C4")[rng.integers(4)]
            body = D.smooth_path([(x - 0.125, y - 0.17), (x - 0.10, y - 0.03), (x, y + 0.02), (x + 0.10, y - 0.03), (x + 0.125, y - 0.17)], closed=True)
            head = Circle(0.066).move_to([x, y + 0.10, 0])
            g = VGroup(body, head)
            for m in g:
                m.set_fill(tone, 0).set_stroke(tone, 1.6, 0)
            self.folk.append((g, sure, (c + 0.5 * r + rng.uniform(0, 3)) / 30.0))
            self.add(g)
        self.show()

    def show(self):
        a, b = self.now("sure"), self.now("perhaps")
        for g, sure, late in getattr(self, "folk", ()):
            u = float(np.clip((a if sure else b) * 1.9 - 0.9 * min(1.0, late), 0, 1))
            for m in g:
                m.set_fill(opacity=u * (0.92 if sure else 0.10))
                m.set_stroke(opacity=u * (0.0 if sure else 0.75))
        super().show()


def child(kind: str, skin: int, h: float, way: int, coat: str) -> VGroup:
    """A child: the same clothes, a larger head on narrower shoulders."""
    p = A.person(kind, skin, h, way)
    body = p[1] if kind == "widow" else p[0]
    body.set_fill(coat)
    return p.stretch(0.90, 0)


# ------------------------------------------------------------------------------------------------- a few people to one side
class Leaning(Afloat):
    """The ship cut across below the cliffs, a dozen people on her deck."""

    def __init__(self):
        super().__init__(at=(0.0, -0.55), u=0.5, back=False, swing=0.25)
        n, crew = 11, self.crew
        crew.men = crew.men[:n]
        crew.submobjects = [m for m in crew.submobjects if m in crew.men]
        rest = np.zeros(30 - n)
        crew.slots = {"spread": np.r_[np.linspace(-1.4, 3.9, n), rest], "port": np.r_[np.linspace(-4.25, -1.55, n), rest]}
        y = self.y
        rng = np.random.default_rng(3)
        x = np.linspace(2.2, 7.9, 46)                                              # the cliffs of the south shore, on her starboard side
        top = y + 2.9 * np.clip((x - 2.2) / 1.7, 0, 1) ** 0.6 + 0.16 * np.interp(np.arange(46), np.arange(0, 48, 3), rng.uniform(-1, 1, 16))
        rock = Polygon(*[np.array([a, b, 0]) for a, b in zip(x, top)], [7.9, y - 0.2, 0], [2.2, y - 0.2, 0], fill_color="#1D2836", fill_opacity=1, stroke_color="#33445A", stroke_width=2)
        cracks = VGroup(*[Line([a, b - 0.12, 0], [a + rng.uniform(-0.12, 0.06), max(y, b - rng.uniform(0.7, 2.3)), 0], color="#2B3A4D", stroke_width=2.4) for a, b in zip(x[4::2], top[4::2])])
        self.behind.add(dusk(15.6, y - 0.1, 4.6), rock, cracks)
        self.show()


# ------------------------------------------------------------------------------------------------------------------ the map
U, X0, Y0 = 0.0105, 960.0, -800.0                       # units to a metre; the metre of the harbour that lies in the middle of the frame at the end


def P(x, y) -> np.ndarray:
    return np.array([(x - X0) * U, (y - Y0) * U, 0.0])


BLOW = np.array([np.cos(np.radians(shots.WIND)), np.sin(np.radians(shots.WIND))])
SEA_, LAND_, FACE, SHORE = "#17445A", "#4A4C38", "#77705F", "#C9BD9F"
GAP = (925.0, 1105.0)


def _cliff_high(x):
    return np.asarray(W._cliff_top(np.asarray(x, float)), float)


class Harbour(Tracks):
    """The harbour from above, on the shots' own coordinates.  Clocks: ``way`` (how far she has come, a share of the route) and ``gap`` (0: only
    the lee behind the cliffs is seen; 1: the wind comes through where they end)."""

    def __init__(self, frame, way: float):
        super().__init__(way=way, gap=0.0)
        self.frame = frame
        rng = np.random.default_rng(1628)
        land = W.soder_land()
        p, u = land.p, land.u
        k = np.argsort(p[:, 0])
        p, u = p[k], u[k]
        keep = (p[:, 0] > -700) & (p[:, 0] < 2300)
        p, u = p[keep][::3], u[keep][::3]
        self.sx, self.sy = p[:, 0], p[:, 1]
        high = _cliff_high(p[:, 0])
        steep = np.clip((high - 9) / 11, 0, 1)

        def blob(q, fill, o=1.0, line=None, w=0.0):
            return Polygon(*[P(*a) for a in q], fill_color=fill, fill_opacity=o, stroke_color=line or fill, stroke_width=w)
        self.add(Rectangle(width=34, height=12, fill_color=SEA_, fill_opacity=1, stroke_width=0))
        isles = [getattr(W, n)().p for n in ("beckholmen", "kastellholmen", "lustholmen", "djurgarden")]
        back = np.array([[p[-1, 0], -1800], [p[0, 0], -1800]])
        south = np.r_[p, back]
        for w_, o in ((46, 0.10), (28, 0.12), (13, 0.16)):                          # shallow water along the shores
            for q in (south, *isles):
                self.add(Polygon(*[P(*a) for a in q], stroke_color="#4E93A6", stroke_width=w_, stroke_opacity=o))
        for far, o in ((3.1, 0.13), (2.3, 0.16), (1.5, 0.22)):                       # the shadow of the cliffs on the water: the higher they are, the longer
            self.add(blob(np.r_[p, (p + np.outer(high * steep * far, [0.42, 0.91]))[::-1]], "#04121C", o))
        self.wet = VGroup(*[VMobject(stroke_color="#9FD0DE", stroke_width=1.6, stroke_opacity=0) for _ in range(90)])
        self.wets = [(rng.uniform(-420, 1720), rng.uniform(-1080, -400), rng.uniform(0, 6)) for _ in self.wet]
        self.add(self.wet)
        self.add(blob(south, LAND_, 1, SHORE, 2.0))
        for deep, o in ((95, 0.13), (150, 0.13), (215, 0.13), (290, 0.13)):              # darker inland, so that the edge stands out
            self.add(blob(np.r_[p - [0, deep], back], "#1F2A22", o))
        for q in isles:
            self.add(blob(q, LAND_, 1, SHORE, 2.0))
            c = q.mean(0)
            self.add(blob(c + (q - c) * 0.80, "#565A40", 0.6))
        brow = p + u * (high * steep * 1.25)[:, None]
        self.add(blob(np.r_[p, brow[::-1]], FACE, 1))
        light, dark, rim = VMobject(stroke_color="#D8CDB2", stroke_width=2.0, stroke_opacity=0.80), VMobject(stroke_color="#2A2720", stroke_width=2.6, stroke_opacity=0.75), VMobject(stroke_color="#EDE3C8", stroke_width=3.2)
        for m, share, off in ((dark, (0.55, 1.0), 0), (light, (0.35, 0.85), 1)):
            for i in range(off, len(p), 2):
                if steep[i] < 0.12:
                    continue
                a, b = brow[i], brow[i] + (p[i] - brow[i]) * rng.uniform(*share)
                m.start_new_path(P(*a))
                m.add_line_to(P(*b))
        for i, (a, b) in enumerate(zip(brow, brow[1:])):                              # the edge of the cliffs
            if steep[i] > 0.25 and steep[min(i + 1, len(steep) - 1)] > 0.25:
                rim.start_new_path(P(*a))
                rim.add_line_to(P(*b))
        self.add(dark, light, rim)
        wood = VGroup()
        for _ in range(330):
            x = rng.uniform(-420, 1720)
            y = np.interp(x, self.sx, self.sy) - rng.uniform(62, 330)
            wood.add(Circle(rng.uniform(0.035, 0.085), fill_color=("#2F3A26", "#38442B", "#2A3322")[rng.integers(3)], fill_opacity=0.9, stroke_width=0).move_to(P(x, y)))
        for q in isles[:2]:
            c = q.mean(0)
            for _ in range(26):
                x, y = c + (q[rng.integers(len(q))] - c) * rng.uniform(0.2, 0.75)
                wood.add(Circle(rng.uniform(0.03, 0.07), fill_color="#2F3A26", fill_opacity=0.9, stroke_width=0).move_to(P(x, y)))
        town = VGroup()
        for _ in range(70):
            x = rng.uniform(-420, 860)
            y = np.interp(x, self.sx, self.sy) - rng.uniform(58, 120)
            town.add(Rectangle(width=0.11, height=0.07, fill_color="#8A4A3A" if rng.random() < 0.4 else "#8E8570", fill_opacity=1, stroke_width=0).rotate(rng.uniform(-0.5, 0.5)).move_to(P(x, y)))
        self.add(wood, town)
        # the wind: long soft strokes, and those that will come through the gap
        self.air = []
        lanes = np.linspace(-520, 1640, 74)
        for i in range(100):
            gap = i >= 74
            m = VMobject(fill_color="#FFFFFF" if gap else A.LINEN, fill_opacity=0, stroke_width=0)
            foot = np.linspace(GAP[0] + 14, GAP[1] - 20, 26)[i - 74] if gap else lanes[i] + rng.uniform(-8, 8)
            self.air.append((m, gap, foot, (0.618 * i + rng.uniform(0, 0.12)) % 1.0, rng.uniform(0.92, 1.08), rng.uniform(-1, 1)))
            self.add(m)
        self.track = VMobject(stroke_color=A.LINEN, stroke_width=5)
        self.under = VMobject(stroke_color="#0B1A24", stroke_width=10, stroke_opacity=0.5)
        self.path = np.array([P(*W.route(s)[:2]) for s in np.linspace(0.20, 1, 321)])
        self.hull = VGroup(*self._hull())
        self.home = [(m, m.points.copy()) for m in self.hull.family_members_with_points()]
        self.add(self.under, self.track, self.hull)
        self.north = VGroup(Polygon([0, 0.52, 0], [-0.17, -0.30, 0], [0, -0.16, 0], fill_color=INK, fill_opacity=1, stroke_width=0),
                            Polygon([0, 0.52, 0], [0.17, -0.30, 0], [0, -0.16, 0], fill_color="#8C99A6", fill_opacity=1, stroke_width=0), T("N", "北", 30, INK, bold=True).move_to([0, -0.62, 0]))
        self.add(self.north)
        self.show()

    def _hull(self):
        """She from above, a little larger than to scale: the bow to the right."""
        side = D.smooth_path([(-0.52, 0.10), (-0.20, 0.155), (0.22, 0.14), (0.47, 0.03), (0.52, 0.0), (0.47, -0.03), (0.22, -0.14), (-0.20, -0.155), (-0.52, -0.10)], closed=True)
        yield side.copy().set_fill("#04121C", 0.55).set_stroke(width=0).shift([0.05, 0.07, 0])
        yield side.set_fill(A.OAK, 1).set_stroke("#F3E4C4", 2.5, 1)
        yield Line([0.46, 0, 0], [0.70, 0, 0], color="#F3E4C4", stroke_width=3)
        for x, w in ((-0.02, 0.44), (0.27, 0.36)):                                    # the two topsails, from above, braced to the wind
            yield D.smooth_path([(x - 0.05, w / 2), (x + 0.07, w / 4), (x + 0.10, 0), (x + 0.07, -w / 4), (x - 0.05, -w / 2), (x + 0.015, 0)], closed=True).set_fill(A.LINEN, 1).set_stroke("#6B5A40", 1.2, 1)
        yield Line([-0.40, 0.03, 0], [-0.20, -0.02, 0], color=A.LINEN, stroke_width=5)

    def foot(self, x, y):
        """Where the wind that is at (x, y) crossed the shore."""
        q = x
        for _ in range(3):
            q = x - (y - np.interp(q, self.sx, self.sy)) * BLOW[0] / BLOW[1]
        return q

    def seen(self, x, y, gap: bool) -> float:
        """How much wind there is at a place: strong over the land, none in the lee of the cliffs, a little further out."""
        q = self.foot(x, y)
        d = (y - np.interp(q, self.sx, self.sy)) / BLOW[1]
        if gap:
            g = self.now("gap")
            reach = -330 + 640 * g
            return g * 0.95 * shots.ease(-330, -230, d) * (1 - shots.ease(reach - 90, reach, d))
        if d <= -20:
            return 0.70
        h = float(_cliff_high(q))
        if h < 16:
            return 0.70 * (1 - shots.ease(-20, 10, d))
        lee = 6.5 * h
        return 0.70 * (1 - shots.ease(-20, 22, d)) + 0.30 * shots.ease(lee, 1.7 * lee, d)

    def show(self):
        t = self.t
        if not hasattr(self, "north"):
            return super().show()
        fx = self.frame.get_center()[0]
        self.north.move_to(self.frame.get_corner(UL) + np.array([0.80, -1.05, 0]))
        for m, gap, foot, late, pace, bend in self.air:
            y0 = float(np.interp(foot, self.sx, self.sy))
            along = ((0.115 * pace * t + late) % 1.0) * 1000 - 420                      # metres past the shore, along the wind
            long = 120 if gap else 165
            s = np.linspace(-0.5, 0.5, 9) * long + along
            wide = (foot - sum(GAP) / 2) * np.clip(s, 0, None) / 420 * 0.9 if gap else 0
            x = foot + BLOW[0] * s + wide * BLOW[1] + 3.0 * bend * np.sin(s / 40 + t)
            y = y0 + BLOW[1] * s - wide * BLOW[0]
            mid = P(x[5], y[5])
            if abs(mid[0] - fx) > 8.6:
                m.set_fill(opacity=0)
                continue
            q = np.array([P(a, b) for a, b in zip(x, y)])                               # a stroke that begins as a hair and ends in a point
            n = np.gradient(q, axis=0)
            n = np.stack([-n[:, 1], n[:, 0], 0 * n[:, 0]], 1) / np.linalg.norm(n, axis=1)[:, None]
            fat = np.array([0.0, 0.12, 0.25, 0.4, 0.55, 0.7, 0.85, 1.0, 0.0])[:, None] * (0.040 if gap else 0.026)
            m.set_points_smoothly([*(q + n * fat), *(q - n * fat)[-2::-1]])
            m.set_fill(opacity=float(self.seen(x[5], y[5], gap)))
        for m, (x, y, late) in zip(self.wet, self.wets):                               # ripples where there is wind on the water, none in the lee
            q = P(x, y)
            on = y > np.interp(x, self.sx, self.sy) + 12
            k = max(self.seen(x, y, False), self.seen(x, y, True) if GAP[0] - 60 < self.foot(x, y) < GAP[1] + 60 else 0) if on and abs(q[0] - fx) < 8 else 0
            w = 0.13
            up = 0.02 * np.sin(1.4 * t + late)
            m.set_points_smoothly([q + [-w, 0, 0], q + [-w / 2, 0.035 + up, 0], q, q + [w / 2, 0.035 - up, 0], q + [w, 0, 0]])
            m.set_stroke(opacity=float(min(1.0, 1.7 * k) * (0.55 + 0.45 * np.sin(1.1 * t + 2 * late))) if k > 0.02 else 0)
        s = self.now("way")
        n = max(2, int(np.ceil((s - 0.20) / 0.80 * 320)))
        x, y, head = W.route(s)
        here = P(x, y)
        for m in (self.track, self.under):
            m.set_points_as_corners([*self.path[:n], here])
        a = np.radians(head) + 0.02 * np.sin(0.9 * t)
        turn = np.array([[np.cos(a), -np.sin(a), 0], [np.sin(a), np.cos(a), 0], [0, 0, 1]])
        for m, q in self.home:
            m.points = q @ turn.T + here
        super().show()


def gild(g, late: float, over: float = 0.35):
    """Turn a name and its line amber, ``late`` seconds from now."""
    from manim import ManimColor, interpolate_color
    life, own = [-late], [m for m in (g[0], g[1], g[2][1]) for m in m.family_members_with_points()]

    def upd(_, dt):
        life[0] += dt
        if 0 < life[0] < over + 0.2:
            c = interpolate_color(ManimColor(INK), ManimColor(AMBER), min(1.0, life[0] / over))
            for m in own:
                m.set_color(c)
    g.add_updater(upd)


def dark_edge(m, w: float = 7):
    """The same words with a dark edge behind them, for a busy ground."""
    return VGroup(m.copy().set_stroke("#0B1118", w, 0.85), m)


# ------------------------------------------------------------------------------------------------------------------ the scene
class Voyage(StoryScene):
    def till(self, vo, t: float):
        dt = t - vo.elapsed()
        if dt > 1 / 60:
            self.wait(dt)

    def on_ship(self, p, heel: float, view) -> np.ndarray:
        """Where a point of the ship (metres: forward, to port, above the water) stands in the frame, in a shot seen by ``view``."""
        at, cam = view
        q = V.launch(shots._dot(p), heel=heel, heading=at[2], at=at[:2]).v[0]
        x, y, _ = project(cam, q, 1920, 1080)
        return np.array([(x / 1920 - 0.5) * 14.2222, (0.5 - y / 1080) * 8, 0])

    def sail_view(self):
        t = self.film_time()
        return shots.sails_lean(t), shots.sails_view(t)

    def named_sail(self, p, off, en, zh, side):
        """A sail's name beside it, held to it by a line while the picture moves."""
        word = shade(T(en, zh, 34, bold=True), 0.35, 0.42)
        line = Line(ORIGIN, RIGHT, color=INK, stroke_width=3)
        dot = Dot(ORIGIN, 0.07, color=INK)

        def put(*_):
            q = self.on_ship(p, *self.sail_view())
            word.shift(q + np.array([*off, 0]) - word[1].get_edge_center(-side))
            line.put_start_and_end_on(q, q + np.array([*off, 0]) - 0.14 * side)
            dot.move_to(q)
        g = VGroup(line, dot, word)
        put()
        g.add_updater(put)
        return g

    def lever(self, p):
        """The long arm from the water to a sail, held to the ship."""
        back, front = Line(ORIGIN, UP, color="#1A1206", stroke_width=13, stroke_opacity=0.6), Line(ORIGIN, UP, color=AMBER, stroke_width=7)
        ends = VGroup(Dot(ORIGIN, 0.12, color=AMBER), Dot(ORIGIN, 0.12, color=AMBER))
        g = VGroup(back, front, ends)
        g.grown = 0.02

        def put(m, dt=0.0):
            m.grown = min(1.0, m.grown + dt / 0.75)
            k = m.grown * m.grown * (3 - 2 * m.grown)
            a, b = self.on_ship((p[0] - 0.03 * p[2], 0, 0.3), *self.sail_view()), self.on_ship(p, *self.sail_view())
            for q in (back, front):
                q.put_start_and_end_on(a, a + (b - a) * k)
            ends[0].move_to(a)
            ends[1].move_to(a + (b - a) * k)
        put(g)
        g.add_updater(put)
        return g

    def construct(self):
        self.mark("music:voyage")
        self.mark("water:on")
        self.mark("crowd:on")
        self.chapter("4", "After evensong", "晚祷之后", shot=shots.casting_off)
        self.aboard()
        self.along_the_shore()
        self.sails()
        self.first_gust()
        self.ahead()

    # v1 [S1 S2 S25 S26] she leaves the quay; then who is on board
    def aboard(self):
        self.slate("10 August 1628", "1628年8月10日", "between 3 and 4 in the afternoon", "下午3点到4点之间", hold=6.0)
        self.wait(0.3)
        with self.voiceover("The tenth of August again, between three and four in the afternoon. The air is calm, with small gusts from the south-south-west. "
                            "<bookmark mark='a'/>There are a hundred and fifty people on board, perhaps two hundred. Some are wives and children, who want to come along for the "
                            "first part of the way.") as vo:
            self.till(vo, vo.mark_time("a") - 0.45)
            self.hush(0.26, speed=0.6)
            self.mark("crowd:off")
            folk = Aboard()
            self.add(folk)
            many = T("150", None, 104, bold=True).move_to([-6.45, 2.62, 0], aligned_edge=LEFT)
            perhaps = T("– 200?", None, 104, SOFT, bold=True).next_to(many, RIGHT, buff=0.32)
            vo.wait_until("a")
            folk.go("sure", 1.0, 1.4)
            self.till(vo, when(vo, "a hundred and", "一百五十"))
            self.play(FadeIn(many, shift=UP * 0.12), run_time=0.5)
            self.till(vo, when(vo, "perhaps two", "也许两百"))
            folk.go("perhaps", 1.0, 1.1)
            self.play(FadeIn(perhaps, shift=UP * 0.12), run_time=0.5)
            man, wife = A.person("sailor", 2, 3.0, 1).move_to([1.95, 0.72, 0]), A.person("widow", 0, 2.9, -1).move_to([4.75, 0.62, 0])
            wife[1].set_fill("#4A3A56")
            girl, boy = child("widow", 1, 2.15, 1, "#7A4038"), child("sailor", 0, 2.0, -1, "#54683F")
            girl.move_to([3.45, -1.02, 0])
            boy.move_to([5.75, -1.12, 0])
            family = VGroup(man, wife, girl, boy)
            words = T("wives and children", "妻子和孩子", 40, bold=True).move_to([3.85, -2.85, 0])
            self.till(vo, when(vo, "Some are wives", "有些是船员") - 0.1)
            self.play(LaggedStart(*[FadeIn(m, shift=UP * 0.18) for m in (*family, words)], lag_ratio=0.22), run_time=1.4)
            for k, m in enumerate(family):
                alive(m, 0.9 * k + 0.3)
            self.till(vo, when(vo, "first part of", "走最初") - 0.25)               # back to the ship, which has left the quay
            f = self._film
            f.now[2], f.goal, f.soft_goal = 1.0, 1.0, 0.0
            self.sweep(run_time=0.6)
            self.till(vo, vo.duration - 0.1)

    # v2 [S5 S9 S10] no sails, a rope ahead; she leans a little and comes back; people to one side, and the ship after them
    def along_the_shore(self):
        peak = 7.35 if ZH else 5.75                                                # when she lies furthest over, by the words of the line
        self.film(shots.towed, dissolve=0.8)
        self.mark("rig:on")
        self.wait(0.6)
        with self.voiceover("At first she is hauled along the shore on ropes. <bookmark mark='a'/>Before a single sail is set, she leans a little. An officer, Erik Jönsson, runs "
                            "down to see if anything is wrong with the guns. Nothing is, and she comes upright. <bookmark mark='b'/>When some people went together to one side, a "
                            "lieutenant remembered, the ship leaned after them.") as vo:
            cut = vo.mark_time("a") - 0.15
            self.till(vo, cut)
            self.film(shots.hauled, start=7.6 - (peak - cut), dissolve=0.4)
            self.till(vo, peak - 1.3)
            self.mark("hit:timber")
            self.till(vo, when(vo, "An officer, Erik", "军官埃里克") - 0.15)
            self.film(shots.guns_below, dissolve=0.4)
            man = A.person("officer", 0, 3.7, -1).move_to([4.35, 0.45, 0])
            name = shade(T("Erik Jönsson", "埃里克·延松", 40, bold=True).move_to([4.35, -2.15, 0]), 0.35, 0.5)
            self.mark("hit:feet")
            self.play(FadeIn(man, shift=LEFT * 0.5), run_time=0.6)
            alive(man, 1.7, breath=0.045)
            self.play(FadeIn(name), run_time=0.4)
            self.till(vo, when(vo, "Nothing is, and", "没有问题") - 0.2)
            cut, upright = vo.elapsed(), 16.3 if ZH else 13.3                          # she is upright 15.5 seconds into the shot
            self.film(shots.hauled, start=15.5 - (upright - cut), dissolve=0.4)
            self.play(FadeOut(man), FadeOut(name), run_time=0.35)
            self.till(vo, vo.mark_time("b") - 0.25)
            self.film(None, dissolve=0.5)
            ship = Leaning()
            small = T("(schematic)", "（示意图）", 20, SOFT).to_corner(DR, buff=0.5)
            self.play(FadeIn(ship), FadeIn(small), run_time=0.6)
            go = when(vo, "people went together", "几个人一起")
            self.till(vo, go)
            ship.crew.send("port", ship.t + 0.1, 1.9 if not ZH else 2.2)
            self.till(vo, when(vo, "the ship leaned", "船就跟着") - 0.35)
            self.mark("hit:timber")
            ship.go("heel", 6.5, 2.2)
            self.till(vo, vo.duration - 0.1)
        self.wait(0.7)

    # v3 [S6 S8] four sails, each with its name; the long lever; the salute
    def sails(self):
        self.film(shots.sails_set, start=0.0, speed=1.3 if not ZH else 1.0, dissolve=0.7)
        self.sweep(run_time=0.6)
        starts = shots.SAIL_STARTS
        tops = [((16.4, 0.0, 29.5), (-1.55, 0.55), "fore topsail", "前桅上帆", LEFT), ((-2.3, 0.0, 34.5), (1.45, 0.75), "main topsail", "主桅上帆", RIGHT),
                ((-19.5, 0.0, 14.5), (1.55, 2.6), "mizzen", "后桅帆", RIGHT), ((16.4, 0.0, 14.0), (-1.55, 0.05), "fore course", "前桅下帆", LEFT)]
        shown = VGroup()

        def due(k, extra=0.35):
            """Name a sail once it has begun to open."""
            dt = (starts[k] + extra - self.film_time()) / self._film.now[2]
            if dt > 1 / 60:
                self.wait(dt)
            g = self.named_sail(*tops[k])
            shown.add(g)
            self.play(FadeIn(g), run_time=0.4)
        due(0)
        self.wait(0.5)
        with self.voiceover("Then the sails. Four of them, two high up on the masts, where the wind has the longest lever. <bookmark mark='a'/>And she fires her salute.") as vo:
            due(1)
            for g in shown:                                                       # "two high up": the two topsails' names turn the colour of the lever
                gild(g, when(vo, "two high up", "两面高高") - vo.elapsed())
            due(2)
            due(3)
            self.till(vo, when(vo, "where the wind", "风在那里") + (0.45 if ZH else 0.3))
            arms = [self.lever(tops[k][0]) for k in (0, 1)]
            self.add(*arms)
            for g in shown[:3]:
                g.clear_updaters()
            self.play(*[FadeOut(g) for g in shown[:3]], run_time=0.3)
            far = shade(T("the longest lever", "最长的力臂", 42, AMBER, bold=True), 0.8, 0.45).move_to([-4.15, 2.85, 0])
            self.till(vo, when(vo, "has the longest", "最容易") + 0.15)
            shown[3].clear_updaters()
            self.play(FadeIn(far), FadeOut(shown[3]), run_time=0.45)
            vo.wait_until("a")
            t0 = 0.1
            self.film(shots.salute, start=t0, dissolve=0.3)
            for g in arms:
                g.clear_updaters()
            self.play(*[FadeOut(g) for g in (*arms, far)], run_time=0.2)
            self.till(vo, vo.mark_time("a") + 0.6 - t0)
            self.mark("hit:gun")
            self.till(vo, vo.mark_time("a") + 2.0 - t0)
        dt = 2.0 - self.film_time()
        if dt > 1 / 60:
            self.wait(dt)
        self.mark("hit:gun")
        self.wait(2.3)

    # v4 [S11 S13 S14] the small gust; the open ports
    def first_gust(self):
        lead, peak = 0.35, (4.75 if ZH else 4.6)
        self.film(shots.under_sail, start=7.0 - (lead + 0.4 + peak), dissolve=0.7)
        self.wait(lead + 0.4)
        with self.voiceover("She is slow to answer the rudder. A small gust comes, and she throws herself over, and comes back up. <bookmark mark='a'/>Her gunports are open.") as vo:
            self.till(vo, peak - 2.5)
            self.mark("hit:gust")
            self.till(vo, peak - 0.6)
            self.mark("hit:timber")
            vo.wait_until("a")
            self.film(shots.open_ports, dissolve=0.45)
            self.till(vo, vo.duration - 0.1)
        self.wait(1.7)

    # v5 [H34] the harbour from above: the lee of the cliffs, and the gap ahead
    def ahead(self):
        fr = self.camera.frame
        fr.set(width=config.frame_width).move_to(P(255, Y0))
        chart = Harbour(fr, 0.585)
        veil = Rectangle(width=40, height=20, fill_color="#0B0E14", fill_opacity=1, stroke_width=0).move_to(fr)
        self.film(None, dissolve=0)
        self._film.now = None
        small = T("(schematic)", "（示意图）", 20, "#D5D9E0")
        small.add_updater(lambda m: m.move_to(fr.get_corner(DR) + np.array([-0.5, 0.42, 0]), aligned_edge=RIGHT))
        self.add(chart, small, veil)
        self.play(FadeOut(veil), run_time=0.6)
        south = dark_edge(T("cliffs of the south shore", "南岸峭壁", 40, "#F3E9D0", bold=True)).move_to(P(370, -1045))
        her = dark_edge(T("the Vasa", "瓦萨号", 34, INK, bold=True))
        her.add_updater(lambda m: m.move_to(P(*W.route(chart.now("way"))[:2]) + UP * 0.52))
        with self.voiceover("So far the cliffs of the south shore have been beside her, on the side the wind comes from. <bookmark mark='a'/>Ahead, there is a gap in them, at a "
                            "bay called Tegelviken.") as vo:
            chart.go("way", 0.672, vo.duration + 2.0, 0, linear)
            self.play(FadeIn(her), run_time=0.4)
            self.till(vo, when(vo, "the south shore", "南岸的"))
            self.play(FadeIn(south), run_time=0.5)
            wind = dark_edge(T("wind", "风", 40, "#FFFFFF", bold=True)).move_to(P(-160, -1045))
            lee = T("sheltered", "避风", 32, "#A9D4E4", bold=True).rotate(-0.115).move_to(P(345, -795))
            due = {"wind": 3.7 if ZH else when(vo, "on the side", ""), "lee": when(vo, "beside her", "从那一边") - (0.0 if ZH else 0.1)}
            for what in sorted(due, key=due.get):
                self.till(vo, due[what])
                self.play(FadeIn(wind, shift=UP * 0.3 + RIGHT * 0.12) if what == "wind" else FadeIn(lee), run_time=0.5)
            self.till(vo, vo.mark_time("a") - 0.2)
            bay = dark_edge(T("Tegelviken", "泰格尔湾", 52, AMBER, bold=True)).move_to(P(1378, -975))
            isle = dark_edge(T("Beckholmen", "贝克霍尔姆岛", 30, "#F3E9D0", bold=True)).move_to(P(1385, -590))
            self.add(isle)
            chart.go("gap", 1.0, 2.6, 0.7 if not ZH else 1.3)
            self.play(fr.animate(run_time=2.2).move_to(P(X0, Y0)), FadeOut(VGroup(wind, south, lee), run_time=0.45))
            self.till(vo, when(vo, "called Tegelviken", "泰格尔湾"))
            self.mark("hit:gust")
            self.play(FadeIn(bay), run_time=0.6)
            self.till(vo, vo.duration - 0.1)
        self.wait(2.8)
        her.clear_updaters()
        self.mark("rig:off")
        self.mark("water:off")
        self.film(None, dissolve=0.01)
        self.sweep(run_time=0.8)
        self.wait(0.15)
