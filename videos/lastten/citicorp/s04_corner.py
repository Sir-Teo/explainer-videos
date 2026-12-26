from videos.lastten.citicorp.common import *


class Corner(StoryScene):
    def construct(self):
        self.chapter("3", "From the corner", "从墙角来的风", shot=shots.tunnel)
        self.mark("tunnel:on")
        self.film(shots.tunnel, start=0.0, dissolve=0.6)
        with self.voiceover("New York's building code asked about one kind of wind: straight on, against a flat side. The tower had been checked for that. "
                            "<bookmark mark='a'/>But the wind does not have to come from there.") as vo:
            vo.wait_until("a")
        self.wait(max(1.0, 11.4 - self.film_time()))
        self.mark("tunnel:off")
        self.film(None, dissolve=0.8)
        self.mark("music:leverage")

        p = A.Plan(2.6, (-3.6, 0.0))
        p.church.set_opacity(0)
        plan = VGroup(p.outline, p.core, p.middles)
        r = plan.copy().rotate(PI / 4, about_point=p.c).shift(RIGHT * 7.4)
        with self.voiceover("Head on, it pushes against one side. <bookmark mark='a'/>From the corner, it pushes against two at once.") as vo:
            self.play(FadeIn(plan), run_time=0.4)
            g1 = A.gusts(5, 2.2, 1.35).move_to([-6.0, 0, 0])
            self.play(LaggedStart(*[GrowFromCenter(a) for a in g1], lag_ratio=0.1), run_time=0.6)
            self.play(Line(p.c + np.array([-1.3, 1.3, 0]), p.c + np.array([-1.3, -1.3, 0]), color=BLUE, stroke_width=12).animate.shift(LEFT * 0.04), run_time=0.4)
            vo.wait_until("a")
            self.play(FadeIn(r), run_time=0.4)
            g2 = A.gusts(5, 2.2, 1.0).move_to([1.35, 0, 0])
            k = r[0].get_center()
            d = 2.6 / np.sqrt(2)
            self.play(LaggedStart(*[GrowFromCenter(a) for a in g2], lag_ratio=0.1), run_time=0.6)
            self.play(*[Create(Line(k + np.array([-d, 0, 0]), k + np.array([0, s * d, 0]), color=BLUE, stroke_width=12)) for s in (1, -1)], run_time=0.5)
        self.wait(1.0)
        self.sweep(run_time=0.5)

        tw = A.Tower(6.9, (-3.5, -3.45))
        with self.voiceover("LeMessurier followed that push down through the frame, brace by brace. Every tier of the tower has eight of them. "
                            "<bookmark mark='a'/>In four of the eight, the strain went up by forty per cent.") as vo:
            self.play(FadeIn(VGroup(tw.ground, tw.core, tw.legs, tw.skin)), run_time=0.6)
            self.add(tw.frame, tw.skin)
            till(self, vo, 1.4)
            self.play(FadeOut(tw.skin), run_time=0.8)
            self.play(LaggedStart(*[Indicate(b, color=AMBER, scale_factor=1.05) for b in tw.braces[::-1]], lag_ratio=0.35), run_time=2.4)
            vo.wait_until("a")
            self.play(*[b.animate.set_color(RED).set_stroke(width=9) for b in tw.braces], run_time=0.5)
            till(self, vo, when(vo, "forty per cent", "百分之四十") - 0.1)
            n = VGroup(T("+40%", None, 120, RED, bold=True), T("in four braces out of eight", "八根斜撑里的四根", 36, SOFT)).arrange(DOWN, buff=0.3).move_to([3.2, 0.3, 0])
            self.play(FadeIn(n, scale=1.05), run_time=0.5)
        self.wait(1.4)
        self.play(FadeOut(n), run_time=0.4)
        with self.voiceover("It surprised him. It did not frighten him. The braces had been designed to be welded end to end, and a good weld makes two pieces of steel into one. "
                            "<bookmark mark='a'/>They could take forty per cent. <bookmark mark='b'/>Then he remembered a telephone call from a few weeks before.") as vo:
            j = A.joint("weld", 6.2).move_to([3.0, 0.9, 0])
            till(self, vo, when(vo, "designed to be", "焊成") - 0.2)
            self.play(FadeIn(j[:3]), run_time=0.4)
            self.play(LaggedStart(*[FadeIn(q) for q in j[3]], lag_ratio=0.12), run_time=0.9)
            l = T("welded", "焊接", 48, bold=True).next_to(j, DOWN, buff=0.4)
            self.play(FadeIn(l), run_time=0.3)
            vo.wait_until("b")
        self.wait(1.2)
        self.mark("music:none")
        self.sweep()
        self.wait(0.5)
