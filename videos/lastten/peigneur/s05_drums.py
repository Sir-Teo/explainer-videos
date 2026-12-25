from videos.lastten.peigneur.common import *


class Drums(StoryScene):
    def construct(self):
        self.mark("music:none")
        self.chapter("4", "Fuel drums", "油桶", shots.station, start=0.0)
        self.mark("mine:on")
        self.play(FadeIn(clock(tr("about 8:10", "约8:10"))), run_time=0.5)
        with self.voiceover("Thirteen hundred feet down, the master electrician, Junius Gaddison, is checking the supplies of wire. <bookmark mark='a'/>There is a banging noise.") as vo:
            nm = shade(T("Junius Gaddison", "朱尼厄斯·加迪森", 36, bold=True).move_to([4.3, -3.0, 0]), 0.4, 0.55)
            till(self, vo, when(vo, "Junius", "朱尼厄斯") - 0.1)
            self.play(FadeIn(nm), run_time=0.5)
            f = self._film                                       # the head turns as the noise begins
            till(self, vo, vo.mark_time("a") - 0.2)
            f.now[1] = max(f.now[1], 5.9)
            self.mark("hit:drums")
        self.wait(1.5)
        self.sweep(run_time=0.3)
        self.film(shots.flood, dissolve=0.8)
        self.mark("rush:on")
        self.mark("music:drums")
        self.wait(0.5)
        self.mark("hit:drums")
        with self.voiceover("It is fuel drums, knocking against each other. They are afloat. <bookmark mark='a'/>A stream of muddy water, more than two feet deep, is coming towards the station.") as vo:
            vo.wait_until("a")
            t = shade(T("more than 2 feet deep", "水深超过60厘米", 40, RED, bold=True).to_corner(DR, buff=0.7), 0.4, 0.55)
            till(self, vo, when(vo, "more than two", "六十多厘米") - 0.1)
            self.play(FadeIn(t), run_time=0.4)
        self.wait(1.2)
        self.mark("rush:off")

        sec = A.section()
        self.film(None, dissolve=0.6)
        self.sweep(run_time=0.4)
        with self.voiceover("Others are working two hundred feet below, on the lowest level. They would never hear a shout. <bookmark mark='a'/>So Gaddison goes to the switch that feeds their lights.") as vo:
            here = Dot([4.35, A.depth(1300) + 0.09, 0], 0.10, color=AMBER)
            rng = np.random.default_rng(5)
            them = VGroup(*[Dot([x, A.depth(1500) + 0.07, 0], 0.055, color=INK) for x in np.sort(rng.uniform(-1.8, 4.4, 38))])
            wet = Rectangle(width=6.3, height=0.10, fill_color=A.MUD, fill_opacity=1, stroke_width=0).move_to([sec.levels[1].left_x, sec.levels[1].y, 0], aligned_edge=DL)
            fr = self.camera.frame
            self.play(FadeIn(sec), FadeIn(here), FadeIn(them), run_time=0.6)
            self.add(wet)
            self.play(fr.animate.set(width=8.6).move_to([2.1, -1.55, 0]), GrowFromEdgeLeft(wet), run_time=1.8)
            g1 = T("Gaddison", "加迪森", 20, "#2B313B", bold=True).move_to([4.05, A.depth(1300) + 0.42, 0])
            self.play(FadeIn(g1), run_time=0.3)
            vo.wait_until("a")
            wire = Line([4.35, A.depth(1300), 0], [4.35, A.depth(1500) + 0.29, 0], color=AMBER, stroke_width=5)
            self.play(Create(wire), run_time=0.8)
        self.wait(0.5)

        self.film(shots.flashes, dissolve=0.5)
        self.play(*[FadeOut(m) for m in (sec, here, them, wet, g1, wire)], run_time=0.4)
        self.level()
        wait_first = 1.0 - self.film_time()
        if wait_first > 0.02:
            self.wait(wait_first)
        for _ in range(3):
            self.mark("hit:switch")
            self.wait(shots.BLINK)
        with self.voiceover("Off and on, three times. <bookmark mark='a'/>Everyone in the mine knows what that means. Get out. <bookmark mark='b'/>They had gone over the plan at a safety meeting, three days before.") as vo:
            vo.wait_until("a")
            till(self, vo, when(vo, "Get out", "马上撤离") - 0.1)
            t = shade(T("GET OUT", "撤离", 96, RED, bold=True).move_to([3.6, 2.4, 0]), 0.6, 0.5)
            self.play(FadeIn(t), run_time=0.25)
            vo.wait_until("b")
            self.play(FadeOut(t), run_time=0.3)
            t = shade(T("Monday 17 November", "11月17日，星期一", 40, bold=True).to_corner(DR, buff=0.8), 0.5, 0.5)
            self.play(FadeIn(t), run_time=0.4)
        self.wait(0.8)
        self.sweep(run_time=0.4)

        self.film(shots.far_rooms, dissolve=0.8)
        with self.voiceover("But four men are working far out, where the signal does not reach them. <bookmark mark='a'/>The maintenance foreman, Randy La Salle, takes a truck, drives into the dark to look for them, "
                            "<bookmark mark='b'/>and finds them.") as vo:
            vo.wait_until("a")
            nm = shade(T("Randy La Salle", "兰迪·拉萨尔", 36, bold=True).move_to([4.9, 3.0, 0]), 0.4, 0.5)
            self.play(FadeIn(nm), run_time=0.5)
            till(self, vo, vo.mark_time("b") - 0.3)
            self._film.now[1] = max(self._film.now[1], 8.0)
        self.wait(max(0.5, 11.2 - self.film_time()))
        self.sweep(run_time=0.3)

        self.film(shots.cage_up, dissolve=0.8)
        self.mark("rush:on")
        with self.voiceover("Gaddison and eight others go up in the cage. They are standing ankle-deep in muddy water.") as vo:
            till(self, vo, vo.duration - 1.0)
            self._film.now[1] = max(self._film.now[1], 7.0)
            self.mark("hit:cage")
        self.wait(2.2)
        self.film(shots.johnson, dissolve=0.8)
        with self.voiceover("Wilfred Johnson, who is in charge of that level, goes the other way, to find out where the water is coming from. <bookmark mark='a'/>The current is too strong.") as vo:
            nm = shade(T("Wilfred Johnson", "威尔弗雷德·约翰逊", 36, bold=True).move_to([4.15, 2.9, 0]), 0.4, 0.5)
            self.play(FadeIn(nm), run_time=0.5)
            vo.wait_until("a")
        self.wait(1.3)
        self.mark("rush:off")

        # the way out: past the flooded level to the one above
        sec = A.section()
        wet = Rectangle(width=7.9, height=0.17, fill_color=A.MUD, fill_opacity=1, stroke_width=0).move_to([sec.levels[1].left_x, sec.levels[1].y, 0], aligned_edge=DL)
        sec.add(wet)
        self.film(None, dissolve=0.6)
        self.sweep(run_time=0.4)
        rng = np.random.default_rng(6)
        them = VGroup(*[Dot([x, A.depth(1500) + 0.07, 0], 0.06, color=AMBER) for x in np.sort(rng.uniform(0.2, 4.4, 42))])
        tags = VGroup(A.feet(1000, 5.85, "约300米", "#2B313B"), A.feet(1300, 5.85, "约400米", "#9E2A22"), A.feet(1500, 5.85, "约460米", "#2B313B"))
        with self.voiceover("Now there is a flooded level between the men at the bottom and the way out. <bookmark mark='a'/>So they go past it, up to the thousand-foot level, and wait there for the cage.") as vo:
            self.play(FadeIn(sec), FadeIn(tags), FadeIn(them), run_time=0.6)
            self.play(Indicate(wet, color=RED, scale_factor=1.03), run_time=1.0)
            vo.wait_until("a")
            goal = [np.array([x, A.depth(1000) + 0.07, 0]) for x in np.linspace(2.1, 4.55, 42)]
            self.play(*[rise(d, g_, k) for k, (d, g_) in enumerate(zip(them, goal))], run_time=max(2.0, vo.duration - vo.elapsed() - 0.2))
        self.wait(0.5)
        self.sweep()

        heads = A.crowd(C.UNDERGROUND).move_to([0, -0.2, 0])
        for h in heads:
            h.set_opacity(0.22)
        first, each = 9, np.array_split(np.arange(9, C.UNDERGROUND), 4)
        with self.voiceover("Between twenty to nine and nine o'clock, the cage makes four trips. <bookmark mark='a'/>Fifty-one people went down that morning. <bookmark mark='b'/>Fifty-one come up.") as vo:
            clk = T("8:40", None, 60, AMBER, bold=True).move_to([0, 2.9, 0])
            self.play(FadeIn(heads), FadeIn(clk), run_time=0.5)
            self.play(*[heads[k].animate.set_opacity(1) for k in range(first)], run_time=0.4)
            span = max(0.35, (vo.mark_time("b") - vo.elapsed() - 0.6) / 4)
            for q, part in enumerate(each):
                self.mark("hit:cage")
                now = T("9:00", None, 60, AMBER, bold=True).move_to(clk)
                self.play(*[heads[int(k)].animate.set_opacity(1) for k in part], *([Transform(clk, now)] if q == 3 else []), run_time=min(0.5, span))
                if span > 0.55:
                    self.wait(span - 0.5)
            vo.wait_until("b")
            n = T(f"{C.UNDERGROUND} / {C.UNDERGROUND}", None, 80, GREEN, bold=True).move_to([0, -3.0, 0])
            self.play(FadeIn(n), run_time=0.4)
        self.mark("music:none")
        self.wait(1.4)
        self.sweep()
        self.mark("mine:off")
        with self.voiceover("Nobody is hurt. <bookmark mark='a'/>Everyone, the investigators wrote, had done exactly what they should have done.") as vo:
            vo.wait_until("a")
            q = lines(*([("", "“井下和地面的所有人，"), ("", "都做到了"), ("", "他们应该做到的一切。”")] if ZH else ["“All persons underground", "and on the surface had performed", "exactly as they should", "have performed.”"]), size=46, buff=0.2).move_to([0, 0.35, 0])
            by = T("the federal report, 1981", "联邦调查报告，1981年", 26, SOFT).next_to(q, DOWN, buff=0.5, aligned_edge=LEFT)
            self.play(LaggedStart(*[FadeIn(x) for x in q], lag_ratio=0.35), run_time=1.8)
            self.play(FadeIn(by), run_time=0.4)
        self.wait(1.6)
        self.sweep()


def GrowFromEdgeLeft(m):
    """A stretch of water that runs in from the left."""
    from manim import UpdateFromAlphaFunc
    w, left, y = m.width, m.get_left()[0], m.get_center()[1]
    return UpdateFromAlphaFunc(m, lambda q, a: q.stretch_to_fit_width(max(1e-3, w * a)).move_to([left, y, 0], aligned_edge=LEFT), rate_func=linear)


def rise(dot, goal, k):
    """A mark goes along its gallery to the shaft, up past the flooded level, and out into the one above."""
    from manim import UpdateFromAlphaFunc
    a = dot.get_center()
    pts = [a, np.array([A.SHAFT_X, a[1], 0]), np.array([A.SHAFT_X, goal[1], 0]), goal]
    seg = np.array([np.linalg.norm(q - p) for p, q in zip(pts, pts[1:])])
    cum = np.r_[0, np.cumsum(seg)]
    lag = 0.45 * (1 - k / 42)

    def go(m, u):
        v = min(1.0, max(0.0, (u - lag) / 0.55)) * cum[-1]
        i = min(2, int(np.searchsorted(cum, v, side="right")) - 1)
        m.move_to(pts[i] + (pts[i + 1] - pts[i]) * ((v - cum[i]) / max(seg[i], 1e-6)))
    return UpdateFromAlphaFunc(dot, go, rate_func=linear)
