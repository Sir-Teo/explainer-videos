from manim import Group, ImageMobject, ManimColor, interpolate_color

from videos.lastten.vasa.common import *
from videos.lastten.vasa.s02_thirty import Afloat, Tracks, after, alive, dusk, in_view, quay, when, whole_view

SILL = 5.84                                             # metres above the keel: the lower edge of the lowest gunports


class Loading(Afloat):
    """The ship taking in stone: ``stones`` (how many lie in her), ``kg`` and ``lower`` follow it."""

    def __init__(self, at=(0.0, -0.35), stones=0.0, back=True, mast=5.0, kg=6.2, lower=0.0):
        self.ready = False
        super().__init__(at, 0.5, stones=112, crew=False, back=back, mast=mast, swing=0.3, stones_in=stones, kg=kg)
        self.at_first["lower"] = lower
        self.pull = A.arrow([0, 0, 0], False, AMBER, 1.45, 0.2)
        self.above.add(self.veil("pull", self.pull))
        self.first_place = VGroup(Circle(0.19, stroke_color=AMBER, stroke_width=3, stroke_opacity=0.85), Line(ORIGIN, UP, stroke_color=AMBER, stroke_width=3, stroke_opacity=0.6))
        self.above.add(self.veil("from", self.first_place))
        self.from_kg = kg
        self.laid = None
        self.ready = True
        self.show()

    def show(self):
        super().show()
        if not self.ready:
            return
        n = self.now("stones_in")
        for i, m in enumerate(self.ship.stones):
            a = min(1.0, max(0.0, n - i))
            if a < 1:
                m.points = m.points + np.array([0, 1.5 * self.ship.u * (1 - a) ** 2, 0])               # let down from the deck above
        if n != self.laid:
            self.laid = n
            for i, m in enumerate(self.ship.stones):
                a = min(1.0, max(0.0, 2.5 * (n - i)))
                m.set_fill(opacity=a).set_stroke(opacity=a)
        w = self.ship.weight()
        self.pull.shift(w - self.pull[2].get_center())
        top = self.ship.place((0.0, self.from_kg))
        self.first_place[0].move_to(top)
        self.first_place[1].put_start_and_end_on(top + DOWN * 0.19, np.array([w[0], min(w[1], top[1] - 0.24), 0]))

    def sill(self, k: int = -1) -> np.ndarray:
        """The outer lower edge of the lowest port on the left (-1) or the right (1)."""
        return self.ship.place((k * (self.ship.half(SILL + 0.27) + 0.04), SILL))


FLOOR, BEAM = -2.45, 2.75                                # the hold as a drawn page: the top of its lowest timber, and the under side of the beam above


def hold_timbers() -> VGroup:
    """The beam overhead and the heavy timber below, from one edge of the frame to the other."""
    g = VGroup(D.solid(Rectangle(width=16.4, height=0.62), A.OAK_LIGHT, 1, A.OAK_DARK, 2).move_to([0, BEAM + 0.31, 0]),
               D.solid(Rectangle(width=16.4, height=2.6), "#3A2618", 1, "#1F130B", 2).move_to([0, FLOOR - 1.3, 0]),
               D.solid(Rectangle(width=16.4, height=0.16), A.OAK, 1, A.OAK_DARK, 1.5).move_to([0, FLOOR - 0.08, 0]))
    rng = np.random.default_rng(8)
    for y in (BEAM + 0.14, BEAM + 0.30, BEAM + 0.47):
        g.add(Line([-8.2, y, 0], [8.2, y + rng.uniform(-0.05, 0.05), 0], color=A.OAK_DARK, stroke_width=1.6, stroke_opacity=0.55))
    for y in (FLOOR - 0.78, FLOOR - 1.38):
        g.add(Line([-8.2, y, 0], [8.2, y, 0], color="#1F130B", stroke_width=3))
    return g


class Bay(Tracks):
    """A corner of the hold, from a post out to the edge of the frame, and stone packed into it up to the beam, one at a time."""

    def __init__(self, x0=1.55, x1=8.0):
        super().__init__(n=0.0)
        low, top = FLOOR, BEAM
        self.add(D.solid(Rectangle(width=x1 - x0, height=top - low), "#15100D").move_to([(x0 + x1) / 2, (top + low) / 2, 0]))
        for y in np.arange(low + 0.35, top, 0.55):                                      # the planks behind
            self.add(Line([x0, y, 0], [x1, y, 0], color="#2C1D13", stroke_width=4))
        rng = np.random.default_rng(12)
        y, r, stones = low + 0.36, 0, []
        while y < top - 0.16:
            x = x0 + 0.36 + (0.31 if r % 2 else 0.0)
            while x < x1 - 0.2:
                s = A.stone(rng.uniform(0.34, 0.41), int(rng.integers(1000)))
                stones.append(s.move_to([x + rng.uniform(-0.03, 0.03), y + rng.uniform(-0.03, 0.03), 0]))
                x += 0.68
            y, r = y + 0.565, r + 1
        self.rest = [(s, [m.points.copy() for m in s]) for s in stones]
        self.add(*stones)
        self.add(D.solid(Polygon([x0 - 0.24, low, 0], [x0 + 0.24, low, 0], [x0 + 0.24, top, 0], [x0 - 0.24, top, 0]), A.OAK, 1, A.OAK_DARK, 2),
                 *[D.solid(Polygon([x0 + 0.24 * a, top - 0.95, 0], [x0 + 1.1 * a, top, 0], [x0 + 0.24 * a, top, 0]), A.OAK, 1, A.OAK_DARK, 2) for a in (-1, 1)],
                 *[Line([x0 + d, low, 0], [x0 + d + 0.02, top, 0], color=A.OAK_DARK, stroke_width=1.5, stroke_opacity=0.5) for d in (-0.1, 0.08)])
        self.total = len(self.rest)
        self.seen, self.base = [None] * self.total, int(0.55 * self.total)
        self.show()

    def show(self):
        if not hasattr(self, "seen"):
            return
        n = self.now("n")
        for i, (s, home) in enumerate(self.rest):
            a = 1.0 if i < self.base else min(1.0, max(0.0, (n - i) / 1.6))
            if a == self.seen[i]:
                continue
            self.seen[i] = a
            k = 1 - (1 - a) ** 3
            for j, (m, p) in enumerate(zip(s, home)):
                m.points = p + np.array([-0.55 * (1 - k), 0.35 * (1 - k), 0])
                m.set_fill(opacity=(1.0, 0.10)[j] * min(1, 2 * a))
                m.set_stroke(opacity=min(1, 2 * a) * (1 - j))


def light(w: float, h: float, strong: float = 1.0) -> ImageMobject:
    """A pool of lamplight."""
    n = 360
    yy, xx = np.mgrid[-1:1:n * 1j, -1:1:n * 1j]
    r = np.hypot(xx, yy)
    k = np.clip(1 - r, 0, 1)
    px = np.zeros((n, n, 4), np.uint8)
    px[..., :3] = (255, 190, 100)
    px[..., 3] = np.clip(255 * strong * (0.55 * k ** 2.6 + 0.10 * k) + np.random.default_rng(5).uniform(-0.5, 0.5, (n, n)), 0, 255) * (r < 1)
    return ImageMobject(px).stretch_to_fit_width(w).stretch_to_fit_height(h)


def lamp_of(h: float) -> Group:
    """The lantern, with a light that fades out evenly (a picture, because many thin rings would shift its colour)."""
    glow = light(6.2 * h / 1.2, 6.2 * h / 1.2)
    lamp = A.lantern(h)
    body = VGroup(lamp[1], lamp[2])
    g = Group(glow.move_to(body[0][0]), body)
    g.glow, g.body = glow, body
    return g


def sway(g, seed=0.0, deg=2.2, pivot=None):
    """A lantern hanging by its ring, or from ``pivot``: it swings a little, and its light is never quite the same."""
    g.life, g.was = seed, 0.0

    def tick(m, dt):
        m.life += dt
        t = m.life
        a = np.radians(deg) * np.sin(1.35 * t)
        about = m.glow.get_center() + UP * 1.6 if pivot is None else np.array(pivot, float)
        m.body.rotate(a - m.was, about_point=about)
        if pivot is not None:
            d = m.glow.get_center() - about
            c, z = np.cos(a - m.was), np.sin(a - m.was)
            m.glow.move_to(about + np.array([c * d[0] - z * d[1], z * d[0] + c * d[1], 0]))
        m.was = a
        m.glow.set_opacity(0.90 + 0.06 * np.sin(5.1 * t) * np.sin(2.3 * t) + 0.04 * np.sin(8.7 * t))
    g.add_updater(tick)
    return g


def letter(seed: int, w: float = 1.75) -> VGroup:
    """A letter folded shut and sealed, lying on a table."""
    h = 0.62 * w
    rng = np.random.default_rng(seed)
    body = A.page(w, h, fold=False)
    body.remove(body[2])
    flap = VGroup(Line([-w / 2 + 0.03, h / 2 - 0.05, 0], [0, -0.04 * h, 0], color="#B7A37A", stroke_width=2), Line([w / 2 - 0.03, h / 2 - 0.05, 0], [0, -0.04 * h, 0], color="#B7A37A", stroke_width=2))
    wax = VGroup(D.solid(D.smooth_path([(0.21 * r * np.cos(a), 0.21 * r * np.sin(a)) for a, r in zip(np.linspace(0, 2 * np.pi, 10)[:-1], rng.uniform(0.88, 1.12, 9))], closed=True), "#9C2A24"),
                 A.crown(0.20, "#D9695E")).move_to([0, -0.04 * h, 0])
    return VGroup(*body, flap, wax)


def laid(g, turn: float = 0.0, flat: float = 0.62):
    """Something flat, as it is seen lying on a table in front of us."""
    return g.rotate(turn).apply_matrix([[1, 0.0], [0, flat]], about_point=g.get_center())


def table(y: float) -> VGroup:
    top = D.solid(Polygon([-7.8, y, 0], [7.8, y, 0], [9.6, -4.6, 0], [-9.6, -4.6, 0]), "#5A3A23")
    g = VGroup(top)
    for k in (-0.62, -0.25, 0.14, 0.5, 0.82):
        g.add(Line([7.0 * k, y, 0], [9.6 * k, -4.6, 0], color="#3E2717", stroke_width=2.5))
    g.add(Line([-7.8, y, 0], [7.8, y, 0], color=A.OAK_LIGHT, stroke_width=5))
    return g


def window(x: float, y: float) -> VGroup:
    """Small panes in lead, and the evening behind them."""
    g = VGroup(D.solid(Rectangle(width=2.35, height=3.2), "#2A2018", 1, "#17110C", 3))
    for i in range(4):
        for j in range(5):
            g.add(D.solid(Rectangle(width=0.44, height=0.50), ("#23405A", "#274862", "#1F3A52")[(i * 2 + j * 3) % 3]).move_to([-0.76 + 0.507 * i, -1.16 + 0.58 * j, 0]))
    return g.move_to([x, y, 0])


class Memory(Afloat):
    """What the admiral has seen: the thirty at her rail, and the ship leaning after them, small, in a frame of its own."""

    def __init__(self, at, w=4.1):
        super().__init__(at, 0.245, stones=60, mast=0.6, crew=True, back=False, w=w, depth=1.52, swing=0.3)
        card = D.rrect(w + 0.06, 3.55, 0.02, "#101C2B", "#6C7787", 2.5)
        card.move_to([at[0], at[1] - 1.54, 0], aligned_edge=DOWN)
        self.place_x = at[0]
        self.behind.add(card)
        self.show()

    def show(self):
        super().show()
        for m in (self.far, self.near):
            for q in m:
                q.points = q.points + [getattr(self, "place_x", 0.0), 0, 0]


class Stone(StoryScene):
    def construct(self):
        self.mark("music:none")
        self.mark("rig:on")
        self.chapter("3", "God grant", "愿上帝保佑", shots.hold)
        self.wait(1.6)
        # g1 [H11 Q19 H10] inside the hold, a lantern, Matsson
        self.film(None, dissolve=0.8)
        self.level()
        self._pushing = False
        ship = Loading(stones=8, lower=-0.40)
        ship.at_first["pull"] = 1.0
        ship.show()
        self.play(FadeIn(ship), run_time=0.8)
        tons = VGroup(T("120", None, 130, INK, bold=True), T("tons of stone", "吨石头", 36, INK, bold=True)).arrange(DOWN, buff=0.22, aligned_edge=LEFT).move_to([0, 2.0, 0]).align_to([-6.62, 0, 0], LEFT)
        what = T("her weight", "船的重心", 34, AMBER, bold=True).move_to([4.75, 1.25, 0])
        note = T("(schematic)", "（示意图）", 22, SOFT).move_to([6.0, -3.55, 0])
        with self.voiceover("Stone in the bottom of a ship brings that point of weight lower. A hundred and twenty tons of it went into the Vasa. <bookmark mark='a'/>The crew did "
                            "not believe that so much would fit. So her master, Jöran Matsson, went down with a light and packed it in himself.") as vo:
            a, end = vo.mark_time("a"), vo.duration
            ship.go("stones_in", 104, 0.86 * a, 0.1, linear).go("kg", 5.3, 0.62 * a, 0.16 * a).go("lower", 0.0, 0.75 * a, 0.12 * a).go("from", 1.0, 0.8, 0.25 * a)
            line = Line([0.3, 0.9, 0], [3.4, 1.2, 0], color=AMBER, stroke_width=2.5, stroke_opacity=0.7)
            line.add_updater(lambda m: m.put_start_and_end_on(ship.ship.weight() + RIGHT * 0.22 + UP * 0.03, what.get_left() + LEFT * 0.12))
            self.play(FadeIn(what), FadeIn(line), FadeIn(note), run_time=0.6)
            self.wait(max(0.05, when(vo, "A hundred and twenty", "装进了一百") - 0.15 - vo.elapsed()))
            self.play(FadeIn(tons, shift=UP * 0.15), run_time=0.5)
            self.wait(max(0.05, vo.until("a") - 0.75))
            line.clear_updaters()
            self.hush(0.80, shot=shots.hold, start=4.0)
            timbers, bay = hold_timbers(), Bay()
            bay.go("n", bay.base, 0.02)
            bay.t += 0.1
            bay.show()
            self.sweep(run_time=0.7, extra=[FadeIn(timbers), FadeIn(bay)])
            self._pushing = False
            crew = VGroup(A.person("sailor", 3, 3.2, 1), A.person("sailor", 1, 3.4, 1), A.person("sailor", 2, 3.2, 1))
            crew[1][0].set_fill("#6F8570")                                                  # another coat, so that no two of them look like twins
            for p, x in zip(crew, (-5.75, -3.2, -0.65)):
                p.move_to([x, FLOOR, 0], aligned_edge=DOWN)
            vo.wait_until("a")
            self.play(LaggedStart(*[FadeIn(p, shift=UP * 0.15) for p in crew], lag_ratio=0.25), run_time=0.8)
            for k, p in enumerate(crew):
                alive(p, 1 + k, 0.012)
            self.wait(max(0.05, when(vo, "So her master", "于是航海长") - 0.1 - vo.elapsed()))
            man = A.person("master", 0, 4.6, 1).move_to([-4.3, FLOOR, 0], aligned_edge=DOWN)
            name = T("Jöran Matsson", "约兰·马特松", 36, INK, bold=True).move_to([-4.3, FLOOR - 0.47, 0])
            rank = T("the ship's master", "航海长", 28, "#D8CDBB").move_to([-4.3, FLOOR - 1.08, 0])
            hook = [-0.75, BEAM, 0]
            lamp = lamp_of(1.5).move_to([-0.75, 0.55, 0])
            rope = Line(hook, lamp.body.get_top() + DOWN * 0.03, color="#C8B48E", stroke_width=4)
            lamp.body.add(rope)
            for p in crew:
                p.clear_updaters()
            self.play(FadeOut(crew), run_time=0.35)
            self.play(FadeIn(man, shift=DOWN * 0.3), FadeIn(name), FadeIn(rank), run_time=0.5)
            alive(man, 2, 0.012)
            self.wait(max(0.05, when(vo, "with a light", "提着灯") - 0.25 - vo.elapsed()))
            self.play(FadeIn(lamp), run_time=0.5)
            sway(lamp, pivot=hook)
            pack = when(vo, "and packed it", "亲手把石头")
            bay.go("n", bay.total + 2, max(1.0, end - pack) + 1.0, max(0.02, pack - vo.elapsed()), linear)
        self.wait(1.3)
        self.film(None, dissolve=0.8)
        self.sweep(run_time=0.7)

        # g2 [Q23 H8] admiral and master; the ship settles as stones go in, the weight goes down, and the lowest ports come nearer to the water
        self.mark("rig:off")
        self.mark("music:reckoning")
        self.level()
        ship = Loading((2.95, -0.35), stones=62, kg=6.0, lower=-0.34)
        ship.behind[1].shift(RIGHT * 8.2)                                               # the castle stands clear of the two men
        wall = quay(-8.2, -3.05, 0.75, -5.0)
        ship.beside.add(wall)
        man = A.person("master", 0, 2.5, 1).move_to([-5.88, 0.75, 0], aligned_edge=DOWN)
        adm = A.person("admiral", 0, 2.6, -1).move_to([-3.95, 0.75, 0], aligned_edge=DOWN)
        much = D.bubble("Too much.", "太多了。", 2.85, -1, A.LINEN, size=44).move_to([-1.42, 2.8, 0])
        note = T("(schematic)", "（示意图）", 22, SOFT).move_to([6.0, -3.55, 0])
        self.play(FadeIn(ship), FadeIn(VGroup(adm, man)), FadeIn(note), run_time=0.8)
        alive(adm, 0.4)
        alive(man, 2.2)
        water = ship.y

        def gap():
            """From the water to the sill of the lowest port on the left: a bracket just outside the hull."""
            s = ship.sill()
            x, y = s[0] - 0.42, max(s[1], water + 0.02)
            c = interpolate_color(ManimColor(RED), ManimColor(AMBER), float(np.clip((s[1] - water - 0.50) / 0.12, 0, 1)))
            return VGroup(Line([x, water, 0], [x, y, 0], color=c, stroke_width=5), Line([x - 0.1, y, 0], [s[0] + 0.02, y, 0], color=c, stroke_width=4), Line([x - 0.1, water, 0], [s[0], water, 0], color=c, stroke_width=4))
        with self.voiceover("The admiral, Matsson said later, told him it was too much. The gunports would come too close to the water. <bookmark mark='a'/>The lowest were only "
                            "about a metre above it. Every stone brought her weight lower, and her gunports with it.") as vo:
            a, end = vo.mark_time("a"), vo.duration
            ship.go("stones_in", 84, 0.9 * a, 0.1, linear)
            self.wait(max(0.05, when(vo, "it was too much", "装得太多了") - 0.1 - vo.elapsed()))
            self.play(FadeIn(much, shift=UP * 0.1), run_time=0.4)
            self.wait(max(0.05, when(vo, "The gunports would", "炮门会离") - vo.elapsed()))
            ports = VGroup(*[Circle(0.42, stroke_color=INK, stroke_width=3.5) for _ in range(2)])
            ports.add_updater(lambda m: [c.move_to(ship.sill(k) + UP * 0.21) for k, c in zip((-1, 1), m)])
            self.play(Create(ports), run_time=0.6)
            self.wait(max(0.05, vo.until("a") - 0.75))
            view = self.camera.frame
            self.play(view.animate.set(width=9.4).move_to([1.75, -0.2, 0]), FadeOut(ports), FadeOut(much), run_time=1.1)
            br = always_redraw(gap)
            about = VGroup(*[T(*w, 30, AMBER, bold=True) for w in ((("about", ""), ("1 metre", "")) if not ZH else (("", "约1米"),))]).arrange(DOWN, buff=0.12, aligned_edge=RIGHT)
            about.next_to(np.array([ship.sill()[0] - 0.55, water + 0.16, 0]), LEFT, buff=0.12, aligned_edge=DOWN)
            self.play(FadeIn(br), FadeIn(about), run_time=0.45)
            turn = when(vo, "Every stone brought", "每加一块石头") - 0.1
            first = ship.sill()[1]
            self.wait(max(0.05, turn - vo.elapsed()))
            left = end - turn
            ship.go("pull", 1.0, 0.5).go("from", 1.0, 0.6, 0.35 * left)
            ship.go("stones_in", 113, left + 0.6, 0.0, linear).go("kg", 5.3, 0.75 * left, 0.1 * left).go("lower", 0.08, 0.80 * left, 0.25 * left)
            was = DashedLine([ship.sill()[0] - 1.05, first, 0], [ship.sill()[0] - 0.02, first, 0], color=AMBER, stroke_width=3, dash_length=0.07, stroke_opacity=0.8)
            self.play(FadeOut(about), FadeIn(was), run_time=0.5)
        self.wait(0.5)
        ship.go("heel", 9.8, 2.2)                                                       # now a small lean is enough
        self.wait(1.5)
        self.mark("hit:timber")
        self.wait(1.5)
        ship.go("heel", 0.0, 1.8)
        self.wait(0.7)
        # g3 [Q23] words on screen
        self.play(view.animate(run_time=1.3).set(width=6.2).move_to([-4.35, 1.95, 0]), FadeOut(was, run_time=0.4))         # to the two men on the quay
        said = VGroup(*[T(*r, 60, INK) for r in ((("“God grant that it will", ""), ("still stand upright", ""), ("on the keel.”", "")) if not ZH else (("", "“愿上帝保佑，它还能"), ("", "端端正正地立在龙骨上。”")))]).arrange(DOWN, buff=0.32)
        by = T("Jöran Matsson, by his own account", "约兰·马特松，据他自己所说", 28, SOFT)
        words = VGroup(said, by).arrange(DOWN, buff=0.7)
        self.mark("music:none")
        with self.voiceover("Matsson answered: <bookmark mark='a'/>“God grant that it will still stand upright on the keel.”") as vo:
            near = max(0.6, vo.until("a") - 0.3)
            self.play(view.animate.set(width=5.2).move_to([-5.0, 2.05, 0]), run_time=near)
            in_view(self, words)
            gone = [m for m in self.mobjects if m not in (self._film, view, words)]
            for m in gone:
                m.clear_updaters()
            self.play(*[FadeOut(m, run_time=0.5) for m in gone], FadeIn(said, run_time=1.0, rate_func=after))                 # (a run_time given to play itself would replace these)
            self.creep(0.004)
            self.play(FadeIn(by), run_time=0.6)
        self.wait(1.5)
        whole_view(self, words)
        self.sweep(run_time=0.7)
        self._creep = 0.0
        self.level()
        # g4 [Q23] the good ships he had built before
        adm = A.person("admiral", 0, 5.0, 1).move_to([-4.35, -4.05, 0], aligned_edge=DOWN)
        self._pushing = False
        calm = Fleet()
        self.play(FadeIn(calm), FadeIn(adm, shift=RIGHT * 0.2), run_time=0.8)
        alive(adm, 0.9)
        with self.voiceover("The admiral told him not to worry. The shipwright had built good ships before.") as vo:
            for k in range(3):
                calm.go(f"ship{k}", 1.0, 1.0, (0.05, max(0.1, when(vo, "The shipwright", "造这艘船") - 0.3), 0.25 * vo.duration)[k])
        self.wait(1.2)
        self.sweep(run_time=0.7)
        # g5 [B29 Q20 S37] the king's letters arrive on the admiral's table; nothing goes back
        self.mark("music:letters")
        y = -1.15
        desk, pool = table(y), light(10.5, 3.4, 0.55).move_to([1.4, -2.55, 0])
        pane = window(-5.0, 1.5)
        adm = A.person("admiral", 0, 3.6, -1).move_to([-1.35, y, 0], aligned_edge=DOWN)
        blank = A.page(2.9, 2.6, fold=False)
        blank.remove(blank[2])
        sheet = laid(blank, -0.06, 0.66).move_to([2.15, -2.75, 0])
        pen = A.quill(1.5).rotate(-1.15).move_to([4.55, -2.62, 0])
        pot = VGroup(D.solid(D.smooth_path([(-0.30, 0), (-0.34, -0.36), (0, -0.44), (0.34, -0.36), (0.30, 0)], closed=True), "#2B2F38", 1, "#0B0E14", 2), D.solid(Circle(0.24).stretch(0.38, 1), "#0B0E14", 1, "#596273", 2)).move_to([4.6, -1.75, 0])
        lamp = lamp_of(1.0).move_to([5.75, -0.95, 0])
        late = VGroup(T("a year late", "晚了一年", 56, AMBER, bold=True)).move_to([3.7, 1.9, 0])
        self.play(FadeIn(Group(pane, adm, desk, pool, sheet, pen, pot, lamp)), run_time=0.8)
        alive(adm, 3.3)
        sway(lamp, 1.0, 0.0)
        where = [(-4.35, -1.95, 0.16), (-2.5, -2.22, -0.12), (-4.0, -2.92, -0.05), (-1.95, -3.18, 0.14)]
        with self.voiceover("She was already a year late, and the king had written to the admiral several times, urging him to get her away. <bookmark mark='a'/>The admiral had "
                            "seen what thirty men could do to her. He did not, the museum says, tell the king.") as vo:
            a, end = vo.mark_time("a"), vo.duration
            self.wait(0.12 * a)
            self.play(FadeIn(late, shift=UP * 0.12), run_time=0.5)
            for k, (x, yy, r) in enumerate(where):
                self.wait(max(0.02, (0.34 + 0.155 * k) * a - vo.elapsed()))
                L = laid(letter(k + 3), r).move_to([x, yy, 0])
                self.play(FadeIn(L, shift=RIGHT * 2.6 + UP * 0.2), rate_func=rate_functions.ease_out_cubic, run_time=0.6)
            self.wait(max(0.02, a - 0.45 - vo.elapsed()))
            seen = Memory((3.55, 1.50))
            self.play(FadeOut(late), run_time=0.35)
            vo.wait_until("a")
            seen.crew.send("starboard", -9.0, 0.1)
            seen.show()
            self.play(FadeIn(seen), run_time=0.5)
            seen.crew.send("port", seen.t + 0.1, 1.5)
            seen.go("heel", 9.0, 1.4, 0.6)
            self.wait(max(0.05, a + 0.47 * (end - a) - vo.elapsed()))
            seen.clear_updaters()
            dark = Rectangle(width=16, height=10, fill_color="#05070B", fill_opacity=1, stroke_width=0).set_fill(opacity=0)
            self.add(dark, sheet, pen)                                                   # the light goes from everything but the page nobody writes on
            self.play(FadeOut(seen), dark.animate.set_fill(opacity=0.30), run_time=0.7)
            self.play(self.camera.frame.animate.set(width=12.5).move_to([0.25, -0.60, 0]), dark.animate.set_fill(opacity=0.62), run_time=max(1.5, vo.remaining() + 1.2))
        self.creep(0.006)
        self.wait(1.8)
        self._creep = 0.0
        self._pushing = True
        self.sweep(run_time=1.0)
        self.wait(0.2)


class Fleet(Tracks):
    """Three sound ships on quiet water, each upright: what the admiral had in mind."""

    def __init__(self, y=-0.85):
        super().__init__(ship0=0.0, ship1=0.0, ship2=0.0)
        self.y = y
        self.glow = dusk(15.6, y - 0.1, 5.0, 1.0)
        self.far, self.near = A.sea(y, 15.6, 3.8, 0, 1.0), A.sea(y - 0.5, 15.6, 3.2, 0, 0.55)
        self.far[0].set_fill("#163B50")
        self.far[1].set_stroke("#8FC7DC", 2, 0.5)
        self.near[1].set_stroke(opacity=0.45)
        self.ships, self.spots = [], ((-1.15, 0.78, 0.0, 0.0), (2.25, 1.55, 1.3, -0.50), (5.45, 0.70, 2.1, 0.0))
        self.add(self.glow, self.far)
        for k, (x, s, _, dy) in enumerate(self.spots):
            m = A.hullmark(s, A.OAK)
            m.move_to([x, y - 0.12 + dy, 0], aligned_edge=DOWN)
            g = VGroup(m)
            self.ships.append((g, [(q, q.points.copy()) for q in g.family_members_with_points()]))
            self.add(self.veil(f"ship{k}", g))
        self.add(self.near)
        self.show()

    def show(self):
        t = self.t
        for m, y, s in ((self.far, self.y, 0.7 * t), (self.near, self.y - 0.5, t + 2)):
            new = A.sea(y, 15.6, 3.8 if m is self.far else 3.2, s)
            m[0].points, m[1].points = new[0].points, new[1].points
        for (g, home), (x, s, late, dy), k in zip(getattr(self, "ships", []), self.spots, range(3)):
            a = np.radians(0.8 * np.sin(0.8 * t + late))
            c = np.array([x, self.y + dy, 0])
            m = np.array([[np.cos(a), -np.sin(a), 0], [np.sin(a), np.cos(a), 0], [0, 0, 1]])
            move = np.array([0.03 * t - 0.6 * (1 - self.now(f"ship{k}")), 0.025 * np.sin(1.1 * t + late), 0])
            for q, p in home:
                q.points = (p - c) @ m.T + c + move
        super().show()
