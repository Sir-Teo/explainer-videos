from videos.lastten.mco.common import *


class OneWing(StoryScene):
    def construct(self):
        self.chapter("2", "One wing", "一只翅膀", shot=shots.front)
        self.mark("music:onewing")
        with self.voiceover("Look at it. <bookmark mark='a'/>It has one wing. <bookmark mark='b'/>An older ship, already in orbit round Mars, had two: one on each side.") as vo:
            vo.wait_until("b")
            self.hush(0.22, 0.4)
            a, b = A.craft(2.0).move_to([-3.6 - 0.6, 0.5, 0]), A.craft(2.0, 2).scale(0.82).move_to([3.3, 0.5, 0])
            n1, n2 = T("one wing", "一只翅膀", 44, AMBER, bold=True).move_to([-3.6, -1.6, 0]), T("two wings", "两只翅膀", 44, SOFT, bold=True).move_to([3.3, -1.6, 0])
            self.play(FadeIn(a), FadeIn(n1), run_time=0.4)
            till(self, vo, when(vo, "had two", "有两只") - 0.1)
            self.play(FadeIn(b), FadeIn(n2), run_time=0.4)
        self.wait(1.0)
        self.sweep(run_time=0.4)
        self.film(shots.silver, dissolve=0.9)
        with self.voiceover("Sunlight pushes. Very gently, but it never stops. <bookmark mark='a'/>And with a wing on one side only, it slowly turns the whole ship, like the wind on a weathercock.") as vo:
            pass
        self.wait(0.9)
        self.film(None, dissolve=0.8)
        spin, rate, go = ValueTracker(0.0), [1.0], ValueTracker(0.0)
        with self.voiceover("So there were heavy wheels inside. They took up the turning, and ran faster, and faster. "
                            "<bookmark mark='a'/>About every seventeen hours they had to be slowed down again. <bookmark mark='b'/>And while that was done, small thrusters held the ship still.") as vo:
            at = np.array([-1.3, 0.35, 0])
            s = A.craft(4.6).shift(at)
            s.body.set_opacity(0.35)
            s[-1].set_opacity(0.12)
            wh = always_redraw(lambda: A.wheel(0.88, spin.get_value()).move_to(at + UP * 0.1))
            spin.add_updater(lambda m, dt: m.increment_value(rate[0] * dt))
            self.add(spin)
            self.play(FadeIn(s), run_time=0.5)
            self.play(FadeIn(wh), run_time=0.4)
            till(self, vo, when(vo, "ran faster", "越转越快") - 0.2)
            rate[0] = 5.0
            till(self, vo, when(vo, "ran faster", "越转越快") + 0.7)
            rate[0] = 9.5
            vo.wait_until("a")
            t = T("every 17 hours", "每17小时一次", 50, AMBER, bold=True).move_to([0, -3.1, 0])
            self.play(FadeIn(t), run_time=0.35)
            for r in (7, 5, 3.4, 2.2, 1.2):
                rate[0] = r
                self.wait(0.22)
            vo.wait_until("b")
            for k in range(3):
                g = VGroup(A.puff(1.1).rotate(PI, about_point=ORIGIN).move_to(at + np.array([-2.1, -1.0, 0])), A.puff(1.1).rotate(PI, about_point=ORIGIN).move_to(at + np.array([-2.1, 1.2, 0])))
                self.mark("hit:puff")
                self.play(FadeIn(g), run_time=0.12)
                self.play(FadeOut(g, shift=LEFT * 0.25), run_time=0.45)
                self.wait(0.12)
        self.wait(0.8)
        spin.clear_updaters()
        self.sweep()
        self.film(shots.firing, dissolve=0.8)
        self.mark("hit:puff")
        with self.voiceover("Each time, it took about a teaspoonful of fuel. <bookmark mark='a'/>And each time, the thrusters also moved the whole ship a very little, <bookmark mark='b'/>off its way.") as vo:
            till(self, vo, when(vo, "teaspoonful", "一茶匙") - 0.2)
            sp = shade(VGroup(A.spoon(2.5), T("about 5 grams", "大约5克", 38, INK, bold=True)).arrange(DOWN, buff=0.25).to_corner(DL, buff=0.8), 0.6, 0.6)
            self.play(FadeIn(sp), run_time=0.4)
            self.mark("hit:puff")
        self.wait(1.2)
        self.sweep(run_time=0.4)
        self.film(None, dissolve=0.8)
        with self.voiceover("That was no secret. It only had to be written down each time, and added up. <bookmark mark='a'/>But it came at least ten times as often as the navigators had been expecting. "
                            "<bookmark mark='b'/>There had been a plan to turn the ship over once a day, so that the sunlight would undo its own work. The plan was dropped. <bookmark mark='c'/>What that would mean, nobody told the navigators.") as vo:
            def row(n, y, c):
                return VGroup(*[Line([-5.6 + 11.2 * k / (n - 1 if n > 1 else 1), y - 0.42, 0], [-5.6 + 11.2 * k / (n - 1 if n > 1 else 1), y + 0.42, 0], color=c, stroke_width=9) for k in range(n)])
            n1 = T("small pushes, as expected", "原先估计的小推力", 38, BLUE, bold=True).move_to([-5.7, 2.75, 0], aligned_edge=LEFT)
            r1 = row(5, 1.85, BLUE)
            self.play(FadeIn(n1), run_time=0.4)
            self.play(LaggedStart(*[FadeIn(m) for m in r1], lag_ratio=0.3), run_time=1.2)
            vo.wait_until("a")
            n2 = T("as they came: 10 to 14 times as many", "实际情况：多出十到十四倍", 38, RED, bold=True).move_to([-5.7, 0.55, 0], aligned_edge=LEFT)
            r2 = row(60, -0.35, RED).set_stroke(width=5)
            self.play(FadeIn(n2), run_time=0.3)
            self.play(LaggedStart(*[FadeIn(m) for m in r2], lag_ratio=0.06), run_time=2.0)
            vo.wait_until("b")
            c = A.craft(1.5).move_to([-1.0, -2.45, 0])
            ar = CurvedArrow([1.4, -1.9, 0], [1.4, -3.0, 0], angle=-PI * 0.9, color=SOFT, stroke_width=6)
            self.play(FadeIn(c), run_time=0.3)
            self.play(Rotate(c, PI, about_point=[-1.0, -2.45, 0]), FadeIn(ar), run_time=1.6)
            till(self, vo, when(vo, "The plan was dropped", "这个办法后来取消") - 0.1)
            self.play(Create(Line([-3.0, -3.25, 0], [2.6, -1.65, 0], color=RED, stroke_width=9)), run_time=0.4)
        self.wait(1.4)
        self.mark("music:none")
        self.sweep()
        self.wait(0.3)
