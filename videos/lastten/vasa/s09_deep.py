from manim import CapStyleType, Ellipse, ManimColor, interpolate_color

from videos.lastten.vasa.common import *
from videos.lastten.vasa.s02_thirty import Tracks, Trial, alive, count, joined
from videos.lastten.vasa.s07_gust import Hand, Rope, boards, hang, pace, poly, until, when

BLACK_OAK = "#2E2721"


# ------------------------------------------------------------------------------------------------------------------ the shipworm
class Worms(Tracks):
    """Two planks in the water: in the ocean the shipworm bores through one, in the Baltic there is none.  ``eat`` 0 to 1."""

    def __init__(self):
        super().__init__(eat=0.0, left=0.0, right=0.0)
        rng = np.random.default_rng(7)
        self.specks = VGroup()
        self.drift = []
        for k in range(110):                                                          # salt: a great deal of it on the left, very little on the right
            left = k < 92
            x, y = (rng.uniform(-7.2, -0.3) if left else rng.uniform(0.3, 7.2)), rng.uniform(-4, 4)
            d = Dot([x, y, 0], rng.uniform(0.018, 0.042), color="#DCE8EE", fill_opacity=rng.uniform(0.25, 0.65))
            self.specks.add(d)
            self.drift.append((x, y, rng.uniform(0.05, 0.16), rng.uniform(0, 6)))
        self.a, self.b = self.plank(-3.55, 1), self.plank(3.55, 2)
        paths = ([(-6.34, 0.72), (-5.5, 0.66), (-4.6, 0.44), (-3.4, 0.52), (-2.0, 0.60), (-0.95, 0.44)], [(-6.34, -0.04), (-5.6, -0.20), (-4.2, 0.02), (-3.0, -0.18), (-1.9, 0.04), (-0.9, -0.14)],
                 [(-6.34, -0.86), (-5.2, -0.70), (-4.4, -0.94), (-3.1, -0.80), (-1.6, -0.92)], [(-0.74, 0.92), (-1.5, 0.98), (-2.6, 0.98), (-3.9, 0.92), (-4.6, 0.98)], [(-0.74, -0.62), (-1.4, -0.56), (-2.0, -0.60)])
        self.ways = []
        for p in paths:
            m = D.smooth_path(p)
            self.ways.append(np.array([m.point_from_proportion(u) for u in np.linspace(0, 1, 90)]))
        self.holes = [[VMobject(stroke_color=c, stroke_width=w).set_cap_style(CapStyleType.ROUND) for c, w in (("#E4DBC4", 25), ("#17100B", 19))] for _ in self.ways]
        self.worms = [VMobject(stroke_color="#D9B9A6", stroke_width=12).set_cap_style(CapStyleType.ROUND) for _ in self.ways]
        self.heads = [Circle(0.105, fill_color="#F2ECDD", fill_opacity=1, stroke_color="#8D7A62", stroke_width=2.5) for _ in self.ways]
        half = lambda x, c: Rectangle(width=7.2, height=8.2, fill_color=c, fill_opacity=0.60, stroke_width=0).move_to([x, 0, 0])  # noqa: E731
        ground = VGroup(half(-3.6, "#14394C"), half(3.6, "#27443A"), Line([0, -4.1, 0], [0, 4.1, 0], color="#0B0E14", stroke_width=9))
        words = VGroup(T("the ocean", "海洋", 40, INK, bold=True).move_to([-3.55, 2.25, 0]), T("the Baltic", "波罗的海", 40, INK, bold=True).move_to([3.55, 2.25, 0]))
        sub = VGroup(T("shipworm", "船蛆", 34, "#F0C9B4").move_to([-3.55, -2.05, 0]), T("too little salt for it", "水不够咸，活不了", 34, "#CFE3D6").move_to([3.55, -2.05, 0]))
        one = VGroup(self.a, *[q for h in self.holes for q in h], *self.worms, *self.heads, words[0], sub[0])
        two = VGroup(self.b, words[1], sub[1])
        self.add(ground, self.specks, one, two)
        self.show()                                                                   # the worms must be drawn before they can be veiled
        self.veil("left", one, 0.0)
        self.veil("right", two, 0.0)
        self.show()

    def plank(self, x, seed):
        rng = np.random.default_rng(seed)
        g = VGroup(poly([(x - 2.95, -1.18), (x + 2.95, -1.18), (x + 2.95, 1.18), (x - 2.95, 1.18)], "#6B4A30", "#24160D", 3))
        for y in np.linspace(-0.98, 0.98, 11):
            k = rng.uniform(0.03, 0.09)
            g.add(D.smooth_path([(x - 2.9 + 0.725 * i, y + k * np.sin(0.9 * i + seed + 3 * y)) for i in range(9)], stroke_color="#4A3120", stroke_width=2.2))
        return g

    def show(self):
        super().show()
        t = self.t
        for d, (x, y, v, s) in zip(self.specks, self.drift):
            d.move_to([x + 0.10 * np.sin(0.7 * t + s), (y + v * t + 4) % 8 - 4, 0])
        for i, (w, hole, worm, head) in enumerate(zip(self.ways, self.holes, self.worms, self.heads)):
            u = float(np.clip(self.now("eat") * (1.05 - 0.10 * i) + 0.012 * np.sin(3 * t + i), 0.02, 1))
            n = max(3, int(u * 89))
            for m in hole:
                m.points = joined(*w[:n + 1, :2])
            tail = max(0, n - 30)
            q = w[tail:n + 1, :2].copy()
            k = np.arange(len(q))
            q[:, 1] += 0.022 * np.sin(0.55 * k - 5 * t + i)
            worm.points = joined(*q)
            head.move_to([*q[-1], 0])


# ------------------------------------------------------------------------------------------------------------------ the corer
class Search(Tracks):
    """A boat, a man, a line, and at the end of it a heavy iron tube that brings up a plug of whatever it strikes.  ``x``: the boat; ``deep`` 0 to 1."""

    TOP, BED = 1.70, -3.05

    def __init__(self):
        super().__init__(x=-5.0, deep=0.12)
        self.back = A.sea(self.TOP + 0.07, 15.6, 7, 0, 0.55)
        x = np.linspace(-7.8, 7.8, 70)
        lump = 0.72 * np.exp(-((x + 1.55) / 2.05) ** 4)
        bed = self.BED + 0.05 * np.sin(2.1 * x) + 0.03 * np.sin(5.3 * x + 1) + lump
        self.floor = poly([*zip(x, bed), (7.8, -5), (-7.8, -5)], "#39433D", "#6C7B70", 3)
        # what the lump is: her side, lying in the mud, hardly to be seen
        self.hull = self.veil("hull", A.hullmark(1.9, "#241B14", sails=False)[:19].set_stroke("#B98552", 2.5).move_to([-1.45, self.BED + 0.16, 0]))
        self.line = VMobject(stroke_color="#E3D5B0", stroke_width=3.5)
        tube = VGroup(poly([(-0.07, -0.55), (0.07, -0.55), (0.07, 0.10), (-0.07, 0.10)], "#8A939E", "#14181E"), poly([(-0.17, 0.05), (0.17, 0.05), (0.13, 0.62), (-0.13, 0.62)], "#6B747F", "#14181E"),
                      *[poly([(s * 0.13, 0.35), (s * 0.34, 0.62), (s * 0.34, 0.86), (s * 0.12, 0.66)], "#6B747F", "#14181E") for s in (-1, 1)], Circle(0.07, stroke_color="#C3CAD3", stroke_width=4).move_to([0, 0.69, 0]))
        tube.scale(1.3, about_point=ORIGIN)
        self.tube, self.t0 = tube, [m.points.copy() for m in tube.family_members_with_points()]
        boat = VGroup(poly([(-1.35, 0.42), (1.25, 0.42), (1.62, 0.56), (1.15, -0.18), (-1.12, -0.18)], "#7D8893", "#14181E", 2.5), Line([-1.33, 0.30, 0], [1.42, 0.38, 0], color="#E6E2D6", stroke_width=5),
                      poly([(-1.52, 0.62), (-1.30, 0.62), (-1.30, -0.05), (-1.46, -0.05)], "#31363D", "#14181E"), poly([(-1.60, 0.86), (-1.22, 0.86), (-1.22, 0.60), (-1.60, 0.60)], "#A3322B", "#14181E"))
        self.boat, self.b0 = boat, [m.points.copy() for m in boat.family_members_with_points()]
        self.man = Hand(1.62, "#3D5670", "#23303F", D.SKIN[0], 0.0, "#3A3F47")
        self.near = A.sea(self.TOP, 15.6, 7, 0, 0.26)
        self.mud = VGroup(*[Circle(0.10, fill_color="#5F6A5E", fill_opacity=0, stroke_width=0) for _ in range(9)])
        gloom = VGroup(*[Rectangle(width=15.6, height=5.4 - 0.45 * k, fill_color="#050B10", fill_opacity=0.05, stroke_width=0).move_to([0, -4.1 + (5.4 - 0.45 * k) / 2, 0]) for k in range(10)])
        self.add(self.back, self.floor, gloom, self.hull, self.line, self.tube, self.man, self.boat, self.man.arm[1][1], self.near, self.mud)
        self.hit = -9.0
        self.show()

    def bottom(self, x):
        return self.BED + 0.72 * float(np.exp(-((x + 1.55) / 2.05) ** 4)) + 0.80

    def show(self):
        super().show()
        t, x = self.t, self.now("x")
        y = self.TOP + 0.16 + 0.05 * np.sin(1.3 * t)
        rock = 0.03 * np.sin(1.1 * t + 1)
        c, s = np.cos(rock), np.sin(rock)
        for m, p in zip(self.boat.family_members_with_points(), self.b0):
            m.points = np.c_[p[:, 0] * c - p[:, 1] * s + x, p[:, 0] * s + p[:, 1] * c + y, p[:, 2]]
        lx = x + 1.30
        d = self.now("deep")
        speed = (self.now("deep", self.t + 0.05) - d) / 0.05
        top, low = y + 0.45, self.bottom(lx)
        ty = top - 1.0 + (low - (top - 1.0)) * d
        for m, p in zip(self.tube.family_members_with_points(), self.t0):
            m.points = p + [lx, ty, 0]
        pull = np.sin(6.0 * t) if speed < -0.02 else 0.25 * np.sin(1.2 * t)
        hands = [(lx - 0.13, y + 0.98 + 0.10 * pull), (lx - 0.08, y + 0.78 - 0.13 * pull)]
        self.man.pose((x + 0.58 - 0.04 * pull, y + 0.62), (x + 0.72 - 0.07 * pull, y + 1.15), [(x + 0.42, y - 0.02), (x + 0.86, y - 0.02)], hands, 1, 0, -0.30)
        self.line.points = joined(hands[0], (lx, y + 0.62), (lx, ty + 0.95))
        for m, p in zip(self.back, A.sea(self.TOP + 0.07, 15.6, 7, 0.8 * t + 2)):
            m.points = p.points
        for m, p in zip(self.near, A.sea(self.TOP, 15.6, 7, t)):
            m.points = p.points
        q = t - self.hit
        for i, m in enumerate(self.mud):                                              # what it stirs up
            a = np.pi * (i + 0.5) / 9
            r = 0.75 * (1 - np.exp(-1.6 * max(q, 0)))
            m.move_to([lx + r * np.cos(a), self.bottom(lx) - 0.72 + 0.6 * r * np.sin(a) + 0.04 * q, 0])
            m.set_fill(opacity=0.45 * np.exp(-0.9 * q) if q > 0 else 0)


def plug() -> VGroup:
    """A plug of black oak, as long as a finger, very large: rings at its end, grain along it, the light on its wet side."""
    end = Ellipse(width=0.62, height=1.36, fill_color="#4A4037", fill_opacity=1, stroke_color="#0D0A08", stroke_width=3).move_to([-1.75, 0, 0])
    far = Ellipse(width=0.62, height=1.36, fill_color=BLACK_OAK, fill_opacity=1, stroke_color="#0D0A08", stroke_width=3).move_to([1.75, 0, 0])
    side = poly([(-1.75, 0.68), (1.75, 0.68), (1.75, -0.68), (-1.75, -0.68)], BLACK_OAK, None)
    rng = np.random.default_rng(3)
    shade_ = VGroup(*[poly([(-1.75, -0.68 + 0.0), (1.75, -0.68), (1.75, -0.68 + h), (-1.75, -0.68 + h)], "#000000", None, o=0.10) for h in (0.20, 0.36, 0.52, 0.68)])
    grain = VGroup(*[D.smooth_path([(-1.60 + 0.42 * i, y + 0.035 * np.sin(1.3 * i + 5 * y)) for i in range(9)], stroke_color=c, stroke_width=w)
                     for y, c, w in zip(np.linspace(-0.56, 0.56, 12), ["#15100C", "#4C4035"] * 6, rng.uniform(1.6, 3.4, 12))])
    gleam = VGroup(*[Line([-1.5 + a, 0.50, 0], [-1.5 + b, 0.50, 0], color="#A79C8B", stroke_width=6, stroke_opacity=0.55) for a, b in ((0, 1.1), (1.35, 1.9), (2.2, 3.0))])
    rims = VGroup(*[Line([-1.75, y, 0], [1.75, y, 0], color="#0D0A08", stroke_width=3) for y in (-0.68, 0.68)])
    rings = VGroup(*[Arc(0.35 + 0.17 * k, -1.0, 2.0, arc_center=[-0.35, -0.9, 0], color="#1C1611", stroke_width=2.4) for k in range(7)])
    rings.rotate(0.9).stretch_to_fit_height(1.0).stretch_to_fit_width(0.40).move_to(end)
    crack = D.smooth_path([(-0.3, -0.18), (0.2, -0.10), (0.7, -0.20), (1.2, -0.13)], stroke_color="#0D0A08", stroke_width=4)
    return VGroup(far, side, shade_, grain, gleam, crack, rims, end, rings)


def dark(p):
    """The same person before the light finds them."""
    q = p.copy()
    q.clear_updaters()
    for m in q.family_members_with_points():
        for get, put in ((m.get_fill_color, m.set_fill), (m.get_stroke_color, m.set_stroke)):
            put(interpolate_color(ManimColor(get()), ManimColor("#0E131C"), 0.86), family=False)
    return q


class Threads(Tracks):
    """What each of the four knew goes up towards the crown, and none of it arrives."""

    def __init__(self, xs, crown_at):
        super().__init__(reach=0.0, fade=0.0)
        self.ends = [(np.array([x, 1.88]), np.array(crown_at, float)) for x in xs]
        self.lines_ = [VGroup(*[VMobject(stroke_color=BLUE, stroke_width=5) for _ in range(12)]) for _ in xs]
        self.add(*self.lines_)
        self.show()

    def show(self):
        super().show()
        for i, ((a, b), g) in enumerate(zip(self.ends, self.lines_)):
            d = b - a
            long = np.hypot(*d)
            u = d / long
            stop = (long - 0.95) * (0.60 + 0.05 * np.sin(2.1 * i)) * smooth(float(np.clip(self.now("reach") * 1.25 - 0.08 * i, 0, 1)))
            for k, m in enumerate(g):
                p, q = 0.24 * k, min(0.24 * k + 0.13, stop)
                m.points = joined(a + u * p, a + u * q) if q > p else np.zeros((0, 3))
                m.set_stroke(opacity=(1 - (p / max(stop, 0.1)) ** 2 * 0.9) * (0.80 + 0.20 * np.sin(3 * self.t - 0.8 * k)) * (1 - self.now("fade")))


class Deep(StoryScene):
    def construct(self):
        # d1 [A4 A16] under water, dark, the hull; a bell
        self.mark("music:deep")
        self.mark("under:on")
        self.chapter("7", "Upright on the keel", "立在龙骨上", shots.wreck, start=1.2, bright=1.15, bell=True)
        self.slate("Off Beckholmen", "贝克霍尔姆岛附近", "1663–1665", None if not ZH else "1663–1665年", hold=4.2)
        with self.voiceover("In the sixteen sixties, divers working from a bell brought up almost all of her guns. <bookmark mark='a'/>The ship stayed where she was, thirty-two "
                            "metres down. The worm that eats wooden ships cannot live in the brackish water of the Baltic.") as vo:
            until(self, vo, when(vo, "bell", "潜水钟") + 0.6)
            self.mark("hit:bubbles")
            vo.wait_until("a")
            far = VGroup(Line([6.45, 4.0, 0], [6.45, -3.15, 0], color=INK, stroke_width=4), Line([6.25, -3.15, 0], [6.65, -3.15, 0], color=INK, stroke_width=4))
            deep = T("32 m", "32米", 54, INK, bold=True).next_to(far, LEFT, buff=0.3).set_y(-2.35)
            until(self, vo, when(vo, "thirty-two", "三十二") - 0.8)
            self.play(Create(far[0], rate_func=linear), run_time=0.8)
            self.play(FadeIn(far[1]), FadeIn(deep), run_time=0.3)
            until(self, vo, when(vo, "The worm", "专蛀") - 0.75)
            worm = Worms()
            self.hush(0.25)
            self.play(FadeOut(far), FadeOut(deep), FadeIn(worm), run_time=0.6)
            left = vo.duration - vo.elapsed()
            first, second = 0.0, when(vo, "cannot", "在波罗的海")
            first, second = (max(0.0, q - vo.elapsed() - 0.3) for q in (first, second))
            worm.go("left", 1.0, 0.6, first).go("eat", 1.0, max(2.5, left + 1.4 - first), first + 0.1, linear).go("right", 1.0, 0.7, second)
        self.wait(1.5)

        # d2 [A18 A20 A22] corer; a diver's lamp, openings by touch
        self.film(None, dissolve=0.8)
        self.mark("music:none")
        self.mark("under:off")
        self.sweep(run_time=0.6)
        self._pushing = False
        look = Search()
        self.mark("water:on")
        self.play(FadeIn(look), run_time=0.7)
        with self.voiceover("In August nineteen fifty-six an engineer, Anders Franzén, who had been searching the harbour for two years, pulled up a plug of black oak. "
                            "<bookmark mark='a'/>Ten days later a diver, Per Edvin Fälting, went down. It was almost completely dark. With his hands he found a wooden wall, and in "
                            "it a row of square openings. <bookmark mark='b'/>He climbed. There was a second row.") as vo:
            day = T("25 August 1956", "1956年8月25日", 40, INK, bold=True)
            who = T("Anders Franzén", "安德斯·弗兰岑", 32, "#D5D9E0")
            VGroup(day, who).arrange(DOWN, buff=0.18, aligned_edge=LEFT).move_to([6.5, 3.5, 0], aligned_edge=UR)
            pulled = when(vo, "pulled", "取样器带")
            look.go("deep", 1.0, 0.30 * pulled, 0.0, rate_functions.ease_in_quad).go("deep", 0.15, 0.26 * pulled, 0.33 * pulled)      # once for nothing
            look.go("x", -2.9, 0.46 * pulled, 0.22 * pulled)
            look.go("deep", 1.0, 0.24 * pulled, 0.70 * pulled, rate_functions.ease_in_quad)
            self.play(FadeIn(day), run_time=0.5)
            until(self, vo, when(vo, "Anders", "安德斯"))
            self.play(FadeIn(who), run_time=0.4)
            until(self, vo, 0.94 * pulled)
            look.hit = look.t
            self.mark("hit:timber")
            until(self, vo, pulled)
            look.go("deep", 0.10, 1.6).go("hull", 1.0, 0.9, 0.15)
            black = when(vo, "a plug", "一小块")
            until(self, vo, black - 0.2)
            glass = Circle(1.70, fill_color="#0D1A24", fill_opacity=0.97, stroke_color="#C9B483", stroke_width=7).move_to([3.75, -0.45, 0])
            piece = plug().scale(0.72).move_to(glass).rotate(0.16)
            rays = VGroup(*[Line(ORIGIN, RIGHT, color="#C9B483", stroke_width=2.5) for _ in range(2)])                # out of the tube, and enlarged

            def point_at(m):
                a = look.tube.get_bottom()
                d = glass.get_center() - a
                far, turn = np.hypot(*d[:2]), np.arctan2(d[1], d[0])
                for r, k in zip(m, (1, -1)):
                    u = turn + k * np.arccos(1.70 / far)                                 # where a line from the tube only touches the rim
                    r.put_start_and_end_on(a, glass.get_center() - 1.70 * np.array([np.cos(u), np.sin(u), 0]))
            rays.add_updater(point_at)
            point_at(rays)
            named = T("a plug of oak, enlarged", "一小块橡木，放大", 33 if not ZH else 38, AMBER, bold=True).move_to([3.75, -2.53, 0])
            self.play(FadeIn(rays), FadeIn(glass), FadeIn(piece), run_time=0.7)
            piece.add_updater(lambda m, dt: m.rotate(-0.030 * dt).shift(UP * 0.015 * dt))
            self.play(FadeIn(named), run_time=0.35)
            vo.wait_until("a")
            # the diver
            wall, row, b = when(vo, "found", "摸到"), when(vo, "square", "方方的"), vo.mark_time("b")
            self.mark("water:off")
            self.mark("under:on")
            now = vo.elapsed()
            self.film(shots.diver, start=max(-3.0, 5.9 - (wall - now)), dissolve=0.7, bright=1.3)
            self.sweep(run_time=0.6)
            until(self, vo, when(vo, "Per", "佩尔"))
            self.slate("Per Edvin Fälting", "佩尔·埃德温·费尔廷", "4 September 1956", "1956年9月4日", hold=3.0)
            until(self, vo, wall)
            pace(self, 8.7, row - wall)
            until(self, vo, row)
            pace(self, 10.1, b - row, 0.6)
            vo.wait_until("b")
            self.mark("hit:bubbles")
            pace(self, 12.3, when(vo, "second", "还有一排") + 0.3 - b, 0.8, 1.5)
            until(self, vo, vo.duration - 0.3)
            self._film.now[2] = 0.8
        self.wait(1.7)

        # d3 [A31 A32] the hull breaks the surface
        self.film(shots.raised, start=0.0, dissolve=1.0, bright=1.12)
        self.mark("under:off")
        self.mark("water:on")
        self.wait(0.5)
        self.slate("24 April 1961", "1961年4月24日", hold=2.9)
        self.wait(1.1)
        self.mark("music:raised")
        self.wait(1.6)
        with self.voiceover("On the twenty-fourth of April, nineteen sixty-one, she came up. <bookmark mark='a'/>Ten days later, pumped out, she was towed to a dock and let go, "
                            "and she floated in. <bookmark mark='b'/>Upright, on her keel.") as vo:
            vo.wait_until("a")
            self.film(shots.docked, start=0.5, speed=1.0, dissolve=1.0, bright=1.3)
            self.wait(0.6)
            self.slate("4 May 1961", "1961年5月4日", hold=3.4)
            vo.wait_until("b")
        self.wait(3.2)

        # d4 [A35 A37 A36] quiet; a ladder in the dark
        self.mark("music:none")
        self.mark("water:off")
        self.film(None, dissolve=1.0)
        self.sweep(run_time=0.4)
        self.wait(0.9)
        foot = 9.2 if not ZH else 12.8                                                 # the second of the line at which its foot is named
        self.film(shots.ladder, start=0.0, speed=11.0 / (1.4 + foot), dissolve=1.8, bright=0.95)
        self.wait(1.4)
        with self.voiceover("In her, and in the mud where she had lain, were the remains of at least fifteen people. <bookmark mark='a'/>One of them, a woman the museum calls "
                            "Gertrud, was found at the foot of a ladder.") as vo:
            some = T("at least fifteen people", "至少十五个人", 48, INK).move_to([-6.5, -3.2, 0], aligned_edge=LEFT)
            until(self, vo, when(vo, "at least", "至少"))
            self.play(FadeIn(some), run_time=0.8)
            until(self, vo, vo.mark_time("a") + 0.2)
            self.play(FadeOut(some), run_time=0.6)
            until(self, vo, when(vo, "Gertrud,", "格特鲁德"))
            her = T("Gertrud", "格特鲁德", 60, INK).move_to([-6.5, -3.1, 0], aligned_edge=LEFT)
            self.play(FadeIn(her), run_time=1.0)
        self.wait(2.4)
        self.film(None, dissolve=1.2)
        self.sweep(run_time=1.0)
        self.wait(0.6)

        # d5 [B16 Q20 Q23 Q21 S37] four faces return, one by one, then the crown with nothing reaching it
        xs = (-4.95, -1.65, 1.65, 4.95)
        base = -1.0
        people = [A.person(k, s, 3.0, f).shift([x, base + 1.5, 0]) for k, s, f, x in (("builder", 1, 1, xs[0]), ("captain", 0, 1, xs[1]), ("master", 0, -1, xs[2]), ("admiral", 0, -1, xs[3]))]
        floor = Line([-7.4, base, 0], [7.4, base, 0], color="#8A6A45", stroke_width=6)
        names = (("Hein Jacobsson", "海因·雅各布松"), ("Söfring Hansson", "瑟夫林·汉松"), ("Jöran Matsson", "约兰·马特松"), ("Klas Fleming", "克拉斯·弗莱明"))
        said = ((("made her wider", "把船造宽了"),), (("called her", "说过它不稳"), ("unsteady", "")), (("asked God", "求过上帝"),), (("stopped the test", "叫停了试验"), ("wished the king", "盼国王在国内"), ("were home", "")))
        cards = []
        for x, n, rows in zip(xs, names, said):
            name = T(*n, 27, "#C3C9D3").move_to([x, base - 0.45, 0])
            text = VGroup(*[T(*r, 30 if not ZH else 34, INK, bold=True) for r in rows if not ZH or r[1]]).arrange(DOWN, buff=0.13).move_to([x, base - 0.90, 0], aligned_edge=UP)
            if not ZH:
                name.shift(UP * (base - 0.55 - name[0].get_bottom()[1]))                  # all four on one line, whatever hangs below it
            if len(rows) > 2:
                text[1:].shift(DOWN * 0.10)                                           # the second thing he did stands by itself
            elif len(text) > 1:
                text[1:].shift(DOWN * 0.07)                                           # nothing hangs below its first line
            cards.append(VGroup(name, text))
        shades = VGroup(*[dark(p) for p in people])
        self.mark("music:inquest")
        self._pushing = True
        self.play(Create(floor), run_time=1.0)
        with self.voiceover("So how many people knew that she might fall? <bookmark mark='a'/>The builder had made her wider. <bookmark mark='b'/>The captain had reported that she "
                            "was unsteady, and the master had asked God to keep her upright. <bookmark mark='c'/>The admiral had stopped the test, and wished that the king were "
                            "home. <bookmark mark='d'/>And as far as the record shows, nobody told the king.") as vo:
            until(self, vo, 0.3)
            self.play(LaggedStart(*[FadeIn(p) for p in shades], lag_ratio=0.6), run_time=vo.mark_time("a") - 0.6)      # how many people?
            vo.wait_until("a")
            deed = [when(vo, "made", "造宽"), when(vo, "unsteady,", "不稳"), when(vo, "asked", "求过"), when(vo, "stopped", "叫停")]
            seen = [vo.mark_time("a"), vo.mark_time("b"), when(vo, "and the master", "航海长"), vo.mark_time("c")]
            for i, p in enumerate(people):
                until(self, vo, seen[i] - 0.05)
                self.play(FadeIn(p), FadeIn(cards[i][0]), run_time=0.55)
                alive(p, i)
                until(self, vo, deed[i] - 0.1)
                self.play(FadeIn(cards[i][1][:1] if i == 3 else cards[i][1], shift=UP * 0.08), run_time=0.35)
            until(self, vo, when(vo, "wished", "要是"))
            self.play(FadeIn(cards[3][1][1:], shift=UP * 0.08), run_time=0.35)
            vo.wait_until("d")
            at = np.array([0.0, 3.05, 0.0])
            king = A.crown(1.05).move_to(at)
            glow = VGroup(*[Circle(0.5 + 0.13 * k, fill_color="#FFC765", fill_opacity=0.022, stroke_width=0).move_to(at) for k in range(10)])
            up = Threads(xs, (0.0, 3.0))
            self.add(up)
            nobody = when(vo, "nobody", "没有人")
            self.play(FadeIn(glow), FadeIn(king, shift=DOWN * 0.1), run_time=0.8)
            up.go("reach", 1.0, max(1.2, nobody - vo.elapsed() + 0.2))
            until(self, vo, vo.duration - 0.1)
        self.wait(1.0)
        up.go("fade", 1.0, 1.4)
        self.wait(2.0)
        self.mark("music:none")
        self.sweep(run_time=0.9)
        self.wait(0.3)

        # d6 [Q20] the thirty men, the planks; end on three
        self._pushing = False
        ship = Trial()
        ship.at_first["sides"], ship.at_first["lens"], ship.at_first["heel"] = 1.0, 1.0, -0.8 if not ZH else 0.0
        if not ZH:
            ship.crew.send("starboard", -9.0, 0.5)                                    # in Chinese the line is longer, and they cross twice
        ship.show()
        note = VGroup(T("her side, enlarged", "船舷，放大", 28, INK), T("(schematic)", "（示意图）", 22, SOFT)).arrange(RIGHT, buff=0.18).move_to([0, -3.4, 0])
        self.play(FadeIn(ship), FadeIn(note), run_time=1.2)
        ship.t += 1.2                                                                 # its copies have moved on by that much
        with self.voiceover("And thirty men had felt her lean under their feet. <bookmark mark='a'/>One plank. <bookmark mark='b'/>Two planks. <bookmark mark='c'/>Three.") as vo:
            m = [vo.mark_time(k) for k in "abc"]
            go = max(0.2, m[0] - 2.7)
            if go > 2.5:
                ship.run("starboard", 2.0, -1.6, swing=1.8, wait=0.2)
            until(self, vo, go)
            self.mark("hit:feet")
            ship.run("port", m[0] - 0.2 - go, 0.6, swing=m[0] - 0.5 - go, wait=0.1)
            was = VGroup()
            for n, at in enumerate(m, 1):
                until(self, vo, at - 0.30)
                ship.go("heel", 3.0 * n + 0.15, 0.55)
                until(self, vo, at - 0.02)
                new = count(n, -1, "plank" if n == 1 else "planks", "块船板")
                self.remove(was)
                self.add(new)
                was = new
        self.wait(4.2)
        self.sweep(ship, run_time=1.2)
        self.sweep(run_time=1.6)
        self.wait(1.4)

        # the end card
        self.mark("music:names")
        name = T("THE LAST TEN MINUTES", "最后十分钟", 62 if not ZH else 76, bold=True)
        rule = Line(LEFT * 1.4, RIGHT * 1.4, color=RED, stroke_width=4)
        nxt = T("Next: Lake Peigneur, 1980", "下一集：佩尼尔湖，1980年", 34, AMBER)
        src = lines(("Sources: the inquest of 1628, translated by Fred Hocker; the Vasa Museum, Stockholm;", "资料来源：1628年审讯记录（弗雷德·霍克英译）；斯德哥尔摩瓦萨博物馆；"),
                    ("the captain’s questioning, 11 August 1628, and the Council’s letter to the king,", "1628年8月11日对船长的讯问，以及王国枢密院8月12日致国王的信"),
                    ("12 August 1628 (both in our own translation).", "（后两种为自译）。"),
                    ("Pictures are reconstructions. Every sound was computed.", "画面均为复原。所有声音均由程序合成。"), size=22, color=SOFT, buff=0.16, align=ORIGIN)
        g = VGroup(name, rule, nxt).arrange(DOWN, buff=0.5).move_to([0, 0.7, 0])
        src.move_to([0, -2.62, 0])
        self.play(FadeIn(g), FadeIn(src), run_time=1.0)
        self.wait(7.0)
        self.sweep(run_time=1.2)
        self.wait(1.0)
