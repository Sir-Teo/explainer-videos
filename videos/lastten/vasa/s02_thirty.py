from videos.lastten.vasa.common import *

DECK = 9.99                                             # metres above the keel: the planks the men run on
COATS = ("#7C8A9C", "#A08457", "#8E5B4A", "#6F8570", "#B7A98C", "#5F7E98")
CAPS = ("#4A3426", "#2F2A28", "#7A3B34", "#8A6A3E", "#39465C")


class Tracks(VGroup):
    """A picture driven by one clock.  ``go(name, to, dur, at)`` sends a value to ``to`` from ``at`` seconds from now; ``now(name)`` reads it.
    Subclasses draw themselves in ``show()``.  One updater, so a fade holds the whole picture still instead of letting it jump."""

    def __init__(self, **start):
        super().__init__()
        self.t, self.runs, self.at_first, self.veils = 0.0, {}, start, {}

        def tick(m, dt):
            m.t += dt
            m.show()
        self.add_updater(tick)

    def go(self, name, to, dur=1.0, at=0.0, ease=smooth):
        self.runs.setdefault(name, []).append((self.t + at, max(dur, 1e-3), to, ease))
        return self

    def now(self, name, t=None):
        t, v = self.t if t is None else t, self.at_first.get(name, 0.0)
        for t0, dur, to, ease in self.runs.get(name, ()):
            if t > t0:
                v += (to - v) * ease(min(1.0, (t - t0) / dur))
        return v

    def veil(self, name, group, first=0.0):
        """Let the value ``name`` (0 to 1) be how much of ``group`` can be seen."""
        self.at_first.setdefault(name, first)
        self.veils[name] = [None, [(m, m.get_fill_opacity(), m.get_stroke_opacity()) for m in group.family_members_with_points()]]
        return group

    def show(self):
        for name, box in self.veils.items():
            k = round(float(self.now(name)), 3)
            if k != box[0]:
                box[0] = k
                for m, f, s in box[1]:
                    m.set_fill(opacity=f * k)
                    m.set_stroke(opacity=s * k)


def joined(*p):
    """The points of straight strokes from one place to the next."""
    p = [np.array([x, y, 0.0]) for x, y in p]
    return np.concatenate([[a, a + (b - a) / 3, a + (b - a) * 2 / 3, b] for a, b in zip(p, p[1:])])


class Man(VGroup):
    """One of the thirty, seen from the side as A.runner draws him, who can also stand: ``pose`` sets him without making anything anew."""

    def __init__(self, h: float, coat: str, cap: str, skin: str, shade: float = 0.0):
        super().__init__()
        from manim import CapStyleType, LineJointType, ManimColor, interpolate_color
        tone = lambda c: interpolate_color(ManimColor(c), ManimColor("#0B0E14"), shade)  # noqa: E731
        self.h = h

        def limb(c, w):
            m = VMobject(stroke_color=tone(c), stroke_width=w * h * 2, joint_type=LineJointType.ROUND)
            return m.set_cap_style(CapStyleType.ROUND)
        far = interpolate_color(ManimColor(coat), ManimColor("#0B0E14"), 0.35)
        near = interpolate_color(ManimColor(coat), ManimColor("#0B0E14"), 0.16)
        self.parts = [limb("#34333A", 7.5), limb(far, 5.5), VMobject(fill_color=tone(coat), fill_opacity=1, stroke_color="#14161C", stroke_width=1.6), limb("#5E5A62", 7.5), limb(near, 5.5)]
        self.head = Circle(0.092 * h, fill_color=tone(skin), fill_opacity=1, stroke_color="#14161C", stroke_width=1.2)
        self.cap = Arc(0.088 * h, 0.05, 3.1, fill_color=tone(cap), fill_opacity=1, color=tone(cap), stroke_width=6 * h)
        self.home = self.head.points.copy(), self.cap.points.copy()
        self.add(*self.parts, self.head, self.cap)
        self.submobjects = [*self.parts[:2], self.parts[3], self.parts[2], self.head, self.cap, self.parts[4]]

    def pose(self, at, step: float, go: float, way: int, turn: float, breath: float = 0.0):
        s = np.sin(np.pi * step)
        hip, neck = np.array([0, 0.42 + 0.02 * go * abs(s)]), np.array([0.02 + 0.10 * go, 0.80 + 0.008 * breath])

        def bent(root, swing, long, bend):
            k = root + long * np.array([np.sin(swing), -np.cos(swing)])
            return root, k, k + long * np.array([np.sin(swing - bend), -np.cos(swing - bend)])
        legs = [bent(hip, 0.95 * go * v + 0.10 * w * (1 - go), 0.21, go * (0.55 + 0.75 * max(0, -v))) for v, w in ((-s, -1), (s, 1))]
        arms = [bent(neck - [0, 0.05], 0.95 * go * v + 0.06 * w * (1 - go), 0.17, -1.25 * go - 0.12) for v, w in ((s, 1), (-s, -1))]
        side = np.array([1.0, -0.12 * go])
        coat = [neck + 0.095 * side, hip + 0.105 * side - [0, 0.05], hip - 0.115 * side - [0, 0.05], neck - 0.095 * side, neck + 0.095 * side]
        shapes = [legs[0], arms[0], coat, legs[1], arms[1]]
        c, z = np.cos(turn), np.sin(turn)

        def put(p):
            q = p * [way * self.h, self.h, 1]
            return np.stack([q[..., 0] * c - q[..., 1] * z + at[0], q[..., 0] * z + q[..., 1] * c + at[1], q[..., 2]], -1)
        for m, p in zip(self.parts, shapes):
            m.points = put(joined(*p))
        middle = np.array([neck[0] + 0.035, neck[1] + 0.155, 0]) * [way, 1, 0] * self.h
        for m, p in zip((self.head, self.cap), self.home):
            q = p * [way, 1, 1] + middle
            m.points = np.stack([q[..., 0] * c - q[..., 1] * z + at[0], q[..., 0] * z + q[..., 1] * c + at[1], q[..., 2]], -1)


class Crew(VGroup):
    """Thirty men in two rows on the upper deck.  ``send(where)``: 'port' (the left of the picture), 'starboard', 'middle' or 'spread'."""

    def __init__(self, ship: A.Section):
        super().__init__()
        rng = np.random.default_rng(1628)
        self.ship, self.men, self.orders = ship, [], []
        n, row = np.arange(30), np.arange(30) * 2 % 3                                # three deep: every third man stands in the row behind
        spread = np.linspace(-4.15, 4.15, 30)
        bunch = np.linspace(-1.75, 1.75, 30) + rng.uniform(-0.06, 0.06, 30)
        self.row, self.late, self.pace = row, rng.uniform(0, 0.22, 30), rng.uniform(0.70, 0.86, 30)
        self.slots = {"spread": spread, "port": bunch - 2.52, "starboard": bunch + 2.52, "middle": bunch * 1.8}
        self.look, self.seed = np.where(rng.random(30) < 0.5, 1, -1), rng.uniform(0, 6, 30)
        self.men = [Man(1.72 * ship.u * rng.uniform(0.95, 1.05), COATS[rng.integers(6)], CAPS[rng.integers(5)], D.SKIN[rng.integers(3)], 0.20 * r) for r in row]
        for k in [*n[row == 2], *n[row == 1], *n[row == 0]]:
            self.add(self.men[k])

    def send(self, where, t0, dur):
        self.orders.append((t0, dur, where))

    def walk(self, t):
        """Where every man is, metres from the middle."""
        x = self.slots["spread"].copy()
        for t0, dur, where in self.orders:
            k = np.clip((t - t0 - self.late) / dur, 0, 1)
            x = x + (self.slots[where] - x) * k * k * (3 - 2 * k)
        return x

    def show(self, t):
        x, before = self.walk(t), self.walk(t - 0.05)
        v = (x - before) / 0.05
        gone = np.zeros(30)                                                          # how far each has run, so that the feet keep to the deck
        last = self.slots["spread"]
        for t0, dur, where in self.orders:
            k = np.clip((t - t0 - self.late) / dur, 0, 1)
            gone += np.abs(self.slots[where] - last) * k * k * (3 - 2 * k)
            last = self.slots[where]
        a = np.radians(self.ship.heel)
        for i, m in enumerate(self.men):
            if abs(v[i]) > 0.15:
                self.look[i] = 1 if v[i] > 0 else -1
            at = self.ship.place((x[i], DECK + 0.17 * self.row[i]))
            m.pose(at, gone[i] / self.pace[i] + self.seed[i], float(np.clip(abs(v[i]) / 1.8, 0, 1)), int(self.look[i]), 0.55 * a, np.sin(1.9 * t + self.seed[i]))


def castle(y: float, tone="#1F2F43", dark="#192739") -> VGroup:
    """The royal castle far behind, no more than a shape in the haze: a round keep, long roofs (an impression, not a plan)."""
    g = VGroup()

    def block(x0, x1, h, roof=0.0, c=tone):
        g.add(Polygon([x0, y - 0.2, 0], [x1, y - 0.2, 0], [x1, y + h, 0], [x1 - roof * 0.8, y + h + roof, 0], [x0 + roof * 0.8, y + h + roof, 0], [x0, y + h, 0], fill_color=c, fill_opacity=1, stroke_width=0))

    def spire(x, w, h, up, c=tone):
        g.add(Polygon([x - w, y, 0], [x + w, y, 0], [x + w, y + h, 0], [x + 0.35 * w, y + h + 0.45 * up, 0], [x, y + h + up, 0], [x - 0.35 * w, y + h + 0.45 * up, 0], [x - w, y + h, 0], fill_color=c, fill_opacity=1, stroke_width=0))
    for x0, x1, h, r in ((-7.8, -6.2, 0.5, 0.25), (6.0, 7.8, 0.55, 0.25), (4.9, 6.1, 0.35, 0.22)):
        block(x0, x1, h, r, dark)
    block(-6.6, 5.2, 0.95, 0.35)
    block(-2.6, 1.8, 1.15, 0.45, dark)
    spire(-3.6, 0.62, 2.1, 1.35)                                                     # the keep
    spire(-6.3, 0.34, 1.5, 0.9)
    spire(3.4, 0.36, 1.7, 1.0)
    spire(5.1, 0.28, 1.3, 0.8)
    return g


def dusk(w: float, y: float, h: float, bright: float = 0.0) -> Rectangle:
    """The light over the water: strongest at its line, and gone at the top of the frame.  ``bright`` (0 to 1) lifts it towards day."""
    r = Rectangle(width=w, height=h, stroke_width=0).move_to([0, y + h / 2, 0])
    r.set_sheen_direction(UP)
    if bright:
        return r.set_fill(color=["#6C90AB", "#4C708F", "#36577A"], opacity=[0.62 + 0.20 * bright, 0.30 + 0.25 * bright, 0.12 * bright])
    return r.set_fill(color=["#38546F", "#304A66", "#26405C"], opacity=[0.62, 0.30, 0.0])


class Afloat(Tracks):
    """The ship cut across, in water that moves.  ``heel`` (degrees, over to the left), ``lower`` (metres deeper), ``kg`` (the weight above the keel)."""

    def __init__(self, at=(0.0, -0.35), u=0.5, stones=60, mast=5.0, crew=True, back=True, kg=6.0, w=15.6, depth=4.6, swing=0.35, **first):
        super().__init__(heel=0.0, lower=0.0, kg=kg, **first)
        self.y, self.w, self.deep, self.swing = at[1], w, depth, swing
        self.ship = A.Section(at, u, kg=kg, stones=stones, mast=mast)
        self.far, self.near = A.sea(at[1] + 0.09, w, depth, 0, 1.0), A.sea(at[1], w, depth, 0, 0.60)
        self.far[0].set_fill("#12303F")
        self.far[1].set_stroke("#8FC7DC", 2, 0.35)
        gloom = VGroup(*[Rectangle(width=w, height=depth - d, fill_color="#06121A", fill_opacity=0.16, stroke_width=0).move_to([0, at[1] - d - (depth - d) / 2, 0]) for d in np.arange(0.9, depth - 0.3, 0.42)])
        self.crew = Crew(self.ship) if crew else VGroup()
        self.behind, self.beside, self.above = VGroup(), VGroup(), VGroup()                 # what a scene puts behind the ship, in the water next to her, and before it
        if back:                                                                        # the last light along the shore, and the castle against it
            self.behind.add(dusk(w, at[1] - 0.1, 4.6, 1.0))
            self.behind.add(castle(at[1]))
        self.add(self.behind, self.far, gloom.copy(), self.ship, self.crew, self.beside, self.near, self.above)
        self.show()

    def rock(self, t):
        return self.swing * np.sin(0.9 * t) * 0.6 + self.swing * 0.4 * np.sin(1.43 * t + 1)

    def show(self):
        t = self.t
        self.ship.kg = self.now("kg")
        self.ship.pose(self.now("heel") + self.rock(t), self.now("lower"))
        if len(self.crew):
            self.crew.show(t)
        for m, y, s in ((self.far, self.y + 0.09, 0.8 * t + 2), (self.near, self.y, t)):
            new = A.sea(y, self.w, self.deep, s)
            m[0].points, m[1].points = new[0].points, new[1].points
        super().show()


PLANK = 0.46                                            # a plank of the enlarged side, in the frame; about 0.3 m of the ship


class Side(VGroup):
    """A piece of her side, enlarged, standing in the same water: it goes down as that side of her goes down, plank by plank."""

    def __init__(self, k: int, x: float, y: float, w: float = 2.2):
        super().__init__()
        self.k, self.y, self.sunk = k, y, 0.0
        self.wood = A.planks(9, w, PLANK)
        self.wood.shift(np.array([x, y - 4 * PLANK, 0]) - self.wood.get_bottom())
        self.marks = VGroup(*[Rectangle(width=w, height=PLANK * 0.95, fill_color=RED, fill_opacity=0.62, stroke_color="#FF8A80", stroke_width=2).move_to([x, y + PLANK * (i + 0.5), 0]) for i in range(3)])
        self.home = [(m, m.points.copy()) for m in [*self.wood.family_members_with_points(), *self.marks]]

    def show(self, heel: float, seen: float):
        """``heel`` towards the left of the picture; ``seen``: how much of the piece is there at all."""
        self.sunk = -self.k * 5.85 * np.sin(np.radians(heel)) / 0.305                      # planks gone under
        for m, p in self.home:
            m.points = p - [0, PLANK * self.sunk + 6.4 * (1 - seen), 0]
        for i, m in enumerate(self.marks):
            a = float(np.clip((self.sunk - i - 0.55) / 0.4, 0, 1)) * seen
            m.set_fill(opacity=0.62 * a)
            m.set_stroke(opacity=a)


class Trial(Afloat):
    """The thirty men's trial: the ship, the crew, and a piece of each of her sides."""

    def __init__(self):
        self.sides = []
        super().__init__(sides=0.0)
        self.sides = [Side(-1, -5.25, self.y), Side(1, 5.25, self.y)]
        for s in self.sides:
            self.beside.add(s.wood)
            self.above.add(s.marks)
        u, x = self.ship.u, 5.85 * self.ship.u
        lens = VGroup(*[Rectangle(width=0.34, height=0.86, stroke_color=INK, stroke_width=2.5).move_to([k * x, self.y, 0]) for k in (-1, 1)],
                      *[Line([k * (x + 0.17), self.y + s * 0.43, 0], [k * 4.12, self.y + (1.0 if s > 0 else -0.62), 0], stroke_color=INK, stroke_width=1.6, stroke_opacity=0.55) for k in (-1, 1) for s in (-1, 1)])
        self.above.add(self.veil("lens", lens))
        gusts = VGroup(*[VMobject(stroke_color=A.LINEN, stroke_width=6, stroke_opacity=0) for _ in range(7)])
        self.gusts = [(m, *q) for m, q in zip(gusts, ((3.25, 3.4, 0.0, 1), (2.75, 2.6, 1.1, -1), (3.0, 2.8, 2.3, 1), (2.1, 3.0, 0.5, 1), (1.55, 2.4, 1.8, -1), (2.45, 2.2, 3.0, -1), (1.2, 2.0, 2.7, 1)))]
        self.behind.add(gusts)
        self.at_first["wind"] = 0.0
        self.show()

    def show(self):
        super().show()
        for s in self.sides:
            s.show(self.ship.heel, self.now("sides"))
        if self.sides and hasattr(self, "gusts"):
            f = self.now("wind")
            for m, y, long, late, bow in self.gusts:                                 # long soft strokes of air, from the right to the left
                q = ((0.27 * self.t + 0.31 * late) % 1.0)
                x = 8.5 - 18 * q
                s = np.linspace(0, 1, 9)
                m.set_points_smoothly([np.array([x + long * a, y + 0.07 * bow * np.sin(3.6 * a + self.t), 0]) for a in s])
                m.set_stroke(opacity=0.62 * f)

    def run(self, where, dur, heel, at=0.0, swing=1.25, wait=0.30):
        """All of them to one side; she follows, a little later, towards the side they reach."""
        self.crew.send(where, self.t + at, dur)
        self.go("heel", heel, swing, at + wait * dur + 0.1)


def alive(g, seed: float = 0.0, breath: float = 0.018):
    """A portrait that breathes, glances aside now and then, and blinks."""
    g.life, g.was = seed * 7.3, np.zeros(2)
    tall = [e.height for e in g.eyes]

    def tick(m, dt):
        m.life += dt
        t = m.life
        s = m.height / 3.0
        now = np.array([0.040 * s * np.tanh(4 * np.sin(0.62 * t + seed)), breath * s * np.sin(1.7 * t)])
        m.shift(UP * (now[1] - m.was[1]))
        m.eyes.shift(RIGHT * (now[0] - m.was[0]))
        m.was = now
        shut = 1 - 0.88 * np.exp(-(((t + seed) % 3.7 - 1.8) / 0.07) ** 2)
        for e, h in zip(m.eyes, tall):
            e.stretch_to_fit_height(max(h * shut, 1e-3))
    g.add_updater(tick)
    return g


def when(vo, en: str, zh: str) -> float:
    """Seconds into the line at which a few of its words are said, in the language being filmed."""
    if not ZH:
        return vo.mark_time(en)
    said, n = "", []
    for w in vo.utt.words:
        bare = "".join(c for c in w.text if c.isalnum())
        said += bare
        n += [w.start] * len(bare)
    return n[said.index(zh)]


def in_view(scene, g, y: float = 0.1):
    """Set ``g`` in the frame as it stands now, wherever the camera has moved to, as it would stand in the whole frame."""
    f = scene.camera.frame
    k = f.width / config.frame_width
    return g.move_to(f.get_center() + UP * y * k).scale(k)


def after(t):
    """For words that come up in the place of a picture: they wait until most of it has gone."""
    return smooth(max(0.0, (t - 0.38) / 0.62))


def whole_view(scene, *g):
    """Put the camera back to the whole frame between two pictures, with what is on the screen set so that nobody sees it move."""
    f = scene.camera.frame
    k, c = config.frame_width / f.width, f.get_center().copy()
    for m in g:
        m.scale(k, about_point=c).shift(-c)
    scene.level()


def raised_hand(s: float = 1.0) -> VGroup:
    """An open hand held up, with a lace cuff and a blue sleeve."""
    skin, dark = D.SKIN[0], D.SKIN[1]
    from manim import RoundedRectangle
    fingers = VGroup(*[RoundedRectangle(corner_radius=0.052, width=0.112, height=h, fill_color=skin, fill_opacity=1, stroke_color=dark, stroke_width=1.6 * s).move_to([x, 0.22 + h / 2, 0]).rotate(-0.55 * x, about_point=[x, 0.2, 0])
                       for x, h in ((-0.18, 0.40), (-0.062, 0.47), (0.058, 0.45), (0.174, 0.36))])
    palm = D.solid(D.smooth_path([(-0.24, 0.30), (-0.23, 0.02), (-0.13, -0.18), (0.13, -0.18), (0.23, 0.02), (0.24, 0.30)], closed=True), skin)
    thumb = RoundedRectangle(corner_radius=0.055, width=0.12, height=0.38, fill_color=skin, fill_opacity=1, stroke_color=dark, stroke_width=1.6 * s).rotate(0.75).move_to([-0.31, 0.13, 0])
    sleeve = D.solid(Polygon([-0.20, -0.30, 0], [0.20, -0.30, 0], [0.34, -1.9, 0], [-0.30, -1.9, 0]), "#26324F", 1, "#0B0E14", 1.5 * s)
    cuff = D.solid(D.smooth_path([(-0.27, -0.14), (-0.12, -0.10), (0, -0.14), (0.12, -0.10), (0.27, -0.14), (0.25, -0.42), (0, -0.46), (-0.25, -0.42)], closed=True), A.LINEN)
    return VGroup(sleeve, thumb, fingers, palm, cuff).scale(s, about_point=ORIGIN)


def quay(x0: float, x1: float, top: float, low: float) -> VGroup:
    """A wall of large stones, up to a level ledge."""
    rng = np.random.default_rng(3)
    g, h, y, r = VGroup(D.solid(Rectangle(width=x1 - x0, height=top - low), "#23272E").move_to([(x0 + x1) / 2, (top + low) / 2, 0])), 0.40, top - 0.16, 0
    while y > low:
        x = x0 - (0.5 if r % 2 else 0.0)
        while x < x1:
            w = rng.uniform(0.75, 1.15)
            a, b = max(x, x0), min(x + w, x1)
            if b - a > 0.12:
                g.add(D.rrect(b - a - 0.04, h - 0.04, 0.05, ("#3A4049", "#343A43", "#41474F")[rng.integers(3)], "#23272E", 1).move_to([(a + b) / 2, y - h / 2, 0]))
            x += w
        y, r = y - h, r + 1
    g.add(D.rrect(x1 - x0 + 0.16, 0.17, 0.03, "#565D67", "#23272E", 1).move_to([(x0 + x1) / 2, top - 0.08, 0]))
    return g


def count(n: int, k: int, en: str, zh: str, color=RED, y: float = 2.55) -> VGroup:
    """A large number and what it counts, at the left (-1) or the right (1) edge of the frame."""
    a, b = T(str(n), None, 120, color, bold=True), T(en, zh, 40, INK, bold=True)
    b.next_to(a, RIGHT, buff=0.22).align_to(a, DOWN)
    if not ZH and "p" in en:                                                        # the tail of the p hangs below the line the figure stands on
        b.shift(DOWN * (b.height - T("l", None, 40, bold=True).height))
    g = VGroup(a, b).move_to([0, y, 0])
    return g.align_to([6.62 * k, 0, 0], RIGHT * k)


class Thirty(StoryScene):
    def construct(self):
        # t1 [Q20 H23 H11] ship at the quay under the castle, men on deck
        self.film(shots.castle_quay, dissolve=1.0, people=True)
        self.mark("water:on")
        self.slate("Stockholm, below the royal castle", "斯德哥尔摩，王宫脚下", "Earlier that year", "那年早些时候", hold=4.4)
        self.wait(0.7)
        cap = alive(A.person("captain", 0, 5.1, 1), 1).move_to([-3.45, 0.55, 0])
        who = T("Captain Söfring Hansson", "船长 瑟夫林·汉松", 36, INK, bold=True).next_to(cap, DOWN, buff=0.28)
        says = D.bubble("", "", 6.7 if not ZH else 5.0, -1, A.LINEN, rows=[("Not steady enough.", "还是不稳。")], size=56 if not ZH else 62).move_to([2.75 if not ZH else 2.0, 1.75, 0])
        with self.voiceover("Some time before that Sunday, the Vasa lies at the quay below the royal castle, with stone in her hold to steady her. <bookmark mark='a'/>Her captain "
                            "has reported that she is not steady enough.") as vo:
            vo.wait_until("a")
            self.hush(0.34)
            self.play(FadeIn(cap, shift=RIGHT * 0.25), FadeIn(who), run_time=0.6)
            self.wait(max(0.1, when(vo, "that she is not", "它还是不稳") - 0.1 - vo.elapsed()))
            self.play(FadeIn(says, shift=UP * 0.12), run_time=0.45)
        self.wait(0.35)
        self.film(None, dissolve=0.9)
        self.sweep(run_time=0.5)

        # t2 [Q20] drawn: the ship from astern, men in a row, running
        self.mark("music:running")
        sea = Trial()
        thirty = count(30, -1, "men", "个人", INK)
        view = self.camera.frame
        view.set(width=7.4).move_to([0, 1.78, 0])                                    # first the men, close; then the whole ship
        self._pushing = False                                                       # the water and the ship move here, and the frame is full to its edges
        self.play(FadeIn(sea), run_time=0.8)
        with self.voiceover("So thirty men are standing on her deck, and now they run. <bookmark mark='a'/>All together, from one side of the ship to the other, and back again. If "
                            "thirty men can tip her, what will the wind do?") as vo:
            a, end = vo.mark_time("a"), vo.duration
            self.play(view.animate.set(width=7.0).move_to([0, 1.86, 0]), rate_func=linear, run_time=max(0.6, a - 3.0))
            self.play(view.animate.set(width=config.frame_width).move_to(ORIGIN), run_time=1.5)
            self.add(thirty.set_opacity(0))
            self.play(thirty.animate(run_time=0.4).set_opacity(1), run_time=0.4) if a - vo.elapsed() > 2.0 else self.play(FadeIn(thirty.set_opacity(1)), run_time=0.15)
            self.wait(max(0.02, a - 1.25 - vo.elapsed()))
            sea.run("starboard", 1.25, -1.6)
            vo.wait_until("a")
            span = end - a
            self.mark("hit:feet")
            sea.run("port", 0.27 * span, 2.0, at=0.03 * span, swing=0.24 * span)
            sea.run("starboard", 0.22 * span, -2.4, at=0.35 * span, swing=0.22 * span)
            wind = when(vo, "what will the wind", "那风来了")
            self.wait(max(0.05, wind - 0.9 - vo.elapsed()))
            sea.go("wind", 1.0, 0.9, 0.1)
            sea.go("heel", 2.6, 1.8, 0.7)
            self.play(FadeOut(thirty), run_time=0.6)
            self.wait(max(0.02, wind - vo.elapsed()))
            self.mark("hit:gust")
        # t3 [Q20] she leans TOWARDS the men; one, two, three planks go under the water line (schematic)
        note = VGroup(T("her sides, enlarged", "船舷，放大", 28, INK), T("(schematic)", "（示意图）", 22, SOFT)).arrange(RIGHT, buff=0.18).move_to([0, -3.4, 0])
        sea.go("wind", 0.0, 0.8).go("sides", 1.0, 1.2).go("lens", 1.0, 0.7, 0.7)
        sea.go("heel", 0.0, 1.2)
        self.play(FadeIn(note), run_time=0.7)
        self.wait(1.0)
        was = VGroup()
        with self.voiceover("The first time, she heels by one plank. <bookmark mark='a'/>The second time, two planks. <bookmark mark='b'/>The third time, three.") as vo:
            at = [0.0, vo.mark_time("a"), vo.mark_time("b"), vo.duration]
            for n, (t0, t1) in enumerate(zip(at, at[1:]), 1):
                k, go = (1 if n % 2 else -1), t0 - (0.45 if n > 1 else 0.0)
                self.wait(max(0.02, go - vo.elapsed()))
                if n != 2:
                    self.mark("hit:feet")
                word = t0 + (0.56 if n == 1 else 0.50) * (t1 - t0)                              # when the number is said
                long = word + 0.28 - go
                sea.run("port" if k > 0 else "starboard", 0.86 * long, 3.0 * n * k, swing=0.72 * long, wait=0.24)
                if n > 1:
                    vo.wait_until("ab"[n - 2])
                    self.play(FadeOut(was), run_time=0.25)
                self.wait(max(0.02, word - 0.05 - vo.elapsed()))
                was = count(n, -k, "plank" if n == 1 else "planks", "块船板")
                if n == 3:
                    self.mark("hit:timber")
                self.play(FadeIn(was, shift=DOWN * 0.15), run_time=0.35)
        self.wait(1.5)
        # t4 [Q20 Q22 S37] the admiral raises his hand
        wall = sea.veil("quay", quay(4.05, 8.2, 0.95, -5.0))
        hand = raised_hand(0.86).move_to([4.38, 0.95, 0], aligned_edge=DOWN)
        reach = UP * (hand.height + 0.08) + LEFT * 0.22
        sea.beside.add(hand.shift(-reach).set_opacity(0), wall)                    # his arm waits behind the wall, and comes up from there
        sea.show()
        adm = A.person("admiral", 0, 2.55, -1)
        adm.move_to([5.55, 0.95, 0], aligned_edge=DOWN)
        name = T("Klas Fleming", "克拉斯·弗莱明", 28, INK, bold=True).move_to([5.46, 0.53, 0])
        rank = T("admiral", "海军上将", 26, "#C9CED8").move_to([5.46, 0.07, 0])
        sea.go("sides", 0.0, 0.9).go("lens", 0.0, 0.3).go("quay", 1.0, 0.9, 0.45)
        small = T("(schematic)", "（示意图）", 22, SOFT).move_to([0, -3.55, 0])
        self.play(FadeOut(was), FadeOut(note), FadeIn(small), run_time=0.45)
        ghost = A.Section((0, sea.y), sea.ship.u, guns=False, mast=5.0)
        edge = VGroup(ghost.mast, ghost.hull[0]).set_fill(A.OAK_LIGHT, 0.0).set_stroke(INK, 3, 0.0)
        with self.voiceover("An admiral is watching, Klas Fleming, and he tells them to stop. <bookmark mark='a'/>If they had gone on, the ship's master said later, she would have "
                            "capsized right there, at the quay.") as vo:
            a = vo.mark_time("a")
            sea.go("heel", 6.0, 1.4)
            self.play(FadeIn(adm, shift=LEFT * 0.2), run_time=0.6)
            alive(adm, 2)
            self.play(FadeIn(name), FadeIn(rank), run_time=0.45)
            self.wait(max(0.05, 0.42 * a - vo.elapsed()))
            sea.crew.send("middle", sea.t, 0.44 * a)                                      # they turn to run again
            sea.go("heel", 0.6, 2.6, 0.3)
            self.wait(max(0.05, 0.74 * a - vo.elapsed()))
            self.mark("music:none")
            hand.set_opacity(1)
            self.play(hand.animate(rate_func=rate_functions.ease_out_cubic).shift(reach), run_time=0.45)
            hand.add_updater(lambda m, dt: m.shift(UP * 0.02 * dt * np.cos(1.7 * sea.t)))
            vo.wait_until("a")
            over = ValueTracker(1.0)
            seen = ValueTracker(0.0)
            edge.add_updater(lambda m: [ghost.pose(over.get_value()), m.set_fill(opacity=0.20 * seen.get_value()).set_stroke(opacity=0.9 * seen.get_value())])
            self.add(edge)
            self.play(seen.animate.set_value(1.0), run_time=0.5)
            self.play(over.animate(rate_func=rate_functions.ease_in_out_sine).set_value(82), run_time=max(1.5, 0.90 * (vo.duration - a) - 0.5))
            rest = sea.t
            over.add_updater(lambda m: m.set_value(82 + 1.1 * np.sin(1.1 * (sea.t - rest))))
            self.add(over)
            self.wait(max(0.05, vo.remaining() - 0.35))
        self.wait(0.5)
        # t5 [Q21] the words on screen
        said = VGroup(*[T(*r, 62, INK) for r in (("“If only His Royal Majesty", "“要是国王陛下"), ("were home.”", "在国内就好了。”"))]).arrange(DOWN, buff=0.32)
        by = T("Klas Fleming, as the ship's master told it", "克拉斯·弗莱明，据航海长回忆", 28, SOFT)
        words = VGroup(said, by).arrange(DOWN, buff=0.7)
        with self.voiceover("And the master remembered what the admiral said then. <bookmark mark='a'/>“If only His Royal Majesty were home.”") as vo:
            hand.clear_updaters()
            edge.clear_updaters()
            near = max(1.0, vo.until("a") - 0.55)                                       # in on the man who says it, where he stands
            # (a run_time given to play itself would replace those of its parts)
            self.play(view.animate(rate_func=smooth, run_time=near).set(width=6.6).move_to([4.35, 1.62, 0]), FadeOut(edge, run_time=0.7),
                      hand.animate(run_time=0.7).shift(-reach))                                   # the arm goes back down behind the wall
            hand.set_opacity(0)                                                         # and is not seen through it when everything fades
            in_view(self, words)
            gone = [m for m in self.mobjects if m not in (self._film, view, words)]
            for m in gone:
                m.clear_updaters()
            self.play(*[FadeOut(m, run_time=0.5) for m in gone], FadeIn(said, run_time=1.0, rate_func=after))
            self._pushing = True
            self.creep(0.004)
            self.play(FadeIn(by), run_time=0.6)
        self.wait(1.4)
        # t6 [Q21 S34 S37] empty deck
        whole_view(self, words)
        self.film(shots.castle_quay, start=9.0, dissolve=1.0, bright=0.5, people=False)
        self.sweep(run_time=0.6)
        self.creep(0.004)
        with self.voiceover("But the king was away at his war. <bookmark mark='a'/>And the Vasa sailed.") as vo:
            vo.wait_until("a")
            self.dim(0.28, 2.2)
        self.wait(1.0)
        self.mark("water:off")
        self.film(None, dissolve=0.9)
        self.sweep(run_time=0.9)
        self.wait(0.2)
