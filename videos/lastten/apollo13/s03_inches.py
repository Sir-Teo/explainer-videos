from videos.lastten.apollo13.common import *


class Inches(StoryScene):
    def construct(self):
        self.chapter("2", "Two inches", "五厘米")
        self.mark("music:bench")
        lift = ValueTracker(0.0)
        base = VGroup(Rectangle(width=14.4, height=1.0, fill_color="#1A212D", fill_opacity=1, stroke_width=0).move_to([0, -3.1, 0]), Line([-7.2, -2.6, 0], [7.2, -2.6, 0], color="#46536A", stroke_width=4),
                      Rectangle(width=0.5, height=1.1, fill_color="#46536A", fill_opacity=1, stroke_width=0).move_to([-3.9, -2.1, 0]), Rectangle(width=0.5, height=1.1, fill_color="#46536A", fill_opacity=1, stroke_width=0).move_to([3.1, -2.1, 0]))
        sh = always_redraw(lambda: A.shelf(lift.get_value()).shift([0, -1.4, 0]))
        with self.voiceover("The tank that went wrong had nearly flown before. <bookmark mark='a'/>In October nineteen sixty-eight it was in the ship being built for Apollo 10, and it had to come out again, to be altered.") as vo:
            self.play(FadeIn(base), FadeIn(sh), run_time=0.6)
            till(self, vo, when(vo, "The tank that", "出事的") + 0.6)
            ring = Circle(1.5, color=RED, stroke_width=7).move_to([1.55, 0.10, 0])
            self.play(Create(ring), run_time=0.6)
            vo.wait_until("a")
            d = T("October 1968", "1968年10月", 50, SOFT, bold=True).to_corner(UL, buff=0.6)
            self.play(FadeIn(d), FadeOut(ring), run_time=0.5)
        self.wait(0.6)
        rope = always_redraw(lambda: VGroup(Line([2.6, 4.2, 0], [2.6, -1.02 + 0.90 * lift.get_value(), 0], color="#D9DEE5", stroke_width=6), Arc(0.2, -PI * 0.9, PI * 1.3, color="#D9DEE5", stroke_width=8).move_to([2.6, -1.0 + 0.90 * lift.get_value(), 0])))
        with self.voiceover("Both tanks sat on one shelf, and a crane took hold of it. <bookmark mark='a'/>But somebody had left one bolt in. "
                            "<bookmark mark='b'/>The front of the shelf rose two inches, the lifting gear broke, <bookmark mark='c'/>and it fell back.") as vo:
            till(self, vo, when(vo, "a crane", "吊车") - 0.2)
            self.play(GrowFromEdge(rope, UP), run_time=0.7)
            vo.wait_until("a")
            bolt = VGroup(Rectangle(width=0.18, height=0.95, fill_color=RED, fill_opacity=1, stroke_width=0), Rectangle(width=0.55, height=0.22, fill_color=RED, fill_opacity=1, stroke_width=0).move_to([0, 0.50, 0])).move_to([-3.55, -1.42, 0])
            bl = T("one bolt", "一颗螺栓", 44, RED, bold=True).move_to([-5.45, -0.35, 0])
            self.play(FadeIn(bolt), FadeIn(bl), Create(line := Line([-4.9, -0.65, 0], [-3.85, -1.1, 0], color=RED, stroke_width=4)), run_time=0.5)
            vo.wait_until("b")
            self.play(lift.animate.set_value(0.62), run_time=1.3)
            n = T("2 inches", "5厘米", 48, INK, bold=True).move_to([5.35, -1.3, 0])
            self.play(FadeIn(n), run_time=0.3)
            till(self, vo, when(vo, "gear broke", "断了") - 0.05)
            rope.clear_updaters()
            self.mark("hit:shelf")
            self.play(rope.animate.shift(UP * 1.4), lift.animate(rate_func=rate_functions.ease_in_quad).set_value(0.0), run_time=0.28)
            self.play(lift.animate(rate_func=there_and_back).set_value(0.07), run_time=0.22)
        self.wait(1.4)
        with self.voiceover("They looked it over, and they tested it, and found nothing wrong. <bookmark mark='a'/>So the shelf was put into the next ship that needed one. That was Apollo 13.") as vo:
            self.play(FadeOut(VGroup(rope, bolt, bl, line, n, d)), run_time=0.4)
            ok = VGroup(*[T("OK", "合格", 60, GREEN, bold=True).move_to([x, 2.35, 0]) for x in (-2.0, 1.55)])
            till(self, vo, when(vo, "found nothing", "没有发现") - 0.1)
            self.play(LaggedStart(*[FadeIn(q, scale=1.3) for q in ok], lag_ratio=0.4), run_time=0.6)
            vo.wait_until("a")
            till(self, vo, when(vo, "That was", "就是阿波罗") - 0.1)
            m = T("APOLLO 13", "阿波罗13号", 58, AMBER, bold=True).to_corner(UR, buff=0.6)
            self.play(FadeIn(m), run_time=0.4)
        self.wait(1.0)
        self.sweep()
        with self.voiceover("What they could not see was inside. There is a short tube, for filling the tank and for emptying it, and on this one it had always fitted loosely. "
                            "<bookmark mark='a'/>Now, it had probably been knocked aside.") as vo:
            k = ValueTracker(0.0)
            b = always_redraw(lambda: A.tank(0.0, crooked=k.get_value()).move_to([-1.2, -0.3, 0]))
            self.play(FadeIn(b), run_time=0.5)
            till(self, vo, when(vo, "short tube", "短管") - 0.1)
            ring = Circle(0.72, color=AMBER, stroke_width=7).move_to([-1.62, 1.12, 0])
            wd = T("the filling tube", "加注管", 48, AMBER, bold=True).move_to([1.9, 1.9, 0], aligned_edge=LEFT)
            self.play(Create(ring), FadeIn(wd), run_time=0.6)
            vo.wait_until("a")
            self.play(k.animate.set_value(1.0), ring.animate.set_color(RED), wd.animate.set_color(RED), run_time=0.35)
        self.wait(1.8)
        self.mark("music:none")
        self.sweep()
