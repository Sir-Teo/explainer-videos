from videos.lastten.gimli.common import *


class Ottawa(StoryScene):
    def construct(self):
        self.mark("music:night")
        self.chapter("4", "The second check", "第二次检查", shots.ottawa)
        self.slate("Ottawa, Ontario", "安大略省 渥太华", "The first stop", "第一站", hold=2.6)
        self.wait(2.4)
        self.hush(0.24)
        f = C.fuel()
        w = D.wing_tank(0.45, 5.6, 1.9).move_to([-3.6, 0.7, 0])
        ask = T("Ottawa, the first stop", "渥太华，第一站", 34, SOFT).move_to([-3.6, 2.6, 0])
        sheet = D.paper(5.6, 4.6).move_to([3.4, 0.1, 0])
        a = D.figures("11430 × 1.78", 40).move_to([1.55, 0.9, 0], aligned_edge=LEFT)
        b = D.figures("= 20345", 40).move_to([1.55, -0.1, 0], aligned_edge=LEFT)
        u = T("kg", "千克", 34, D.PENCIL, bold=True).next_to(b, RIGHT, buff=0.2, aligned_edge=DOWN)
        ok = T("just as expected", "跟预料的一样", 30, "#2F7A4D", bold=True).move_to([1.55, -1.1, 0], aligned_edge=LEFT)
        assert round(f["ottawa_thought"]) == 20345
        self.play(FadeIn(ask), FadeIn(w), FadeIn(sheet), run_time=0.8)
        with self.voiceover("Before Edmonton there is a stop in Ottawa, and Pearson has the fuel measured again. <bookmark mark='a'/>Eleven thousand, four hundred and "
                            "thirty litres. <bookmark mark='b'/>Times one point seven eight, that is just over twenty thousand. "
                            "<bookmark mark='c'/>It is what they expect to see, so no fuel is added.") as vo:
            self.play(w.stick.animate.shift(DOWN * w.drop), run_time=1.4)
            vo.wait_until("a")
            self.mark("hit:pencil")
            self.play(Write(a), run_time=0.9)
            vo.wait_until("b")
            self.play(Write(b), FadeIn(u), run_time=0.9)
            vo.wait_until("c")
            self.play(FadeIn(ok, scale=1.2), run_time=0.4)
        self.film(None, dissolve=0.8)
        self.sweep()

        def check(en, zh, x, color=INK):
            r = D.rrect(4.1, 1.25, 0.16, D.PANEL, color, 3).move_to([x, 1.6, 0])
            return VGroup(r, T(en, zh, 34, color, bold=True).move_to(r))
        one, two = check("Montreal check", "蒙特利尔的检查", -3.3), check("Ottawa check", "渥太华的检查", 3.3)
        core = VGroup(D.rrect(7.4, 1.3, 0.3, "#33270C", AMBER, 4), T("pounds, taken for kilograms", "把磅当成了千克", 36, AMBER, bold=True)).move_to([0, -1.3, 0])
        same = T("the same mistake, twice", "同一个错误，犯了两次", 30, SOFT).next_to(core, DOWN, buff=0.3)
        arms = VGroup(*[Line([k, -0.65, 0], c.get_bottom(), color=AMBER, stroke_width=5) for k, c in ((-1.6, one), (1.6, two))])
        agree = VGroup(Line(one.get_right(), two.get_left(), color=GREEN, stroke_width=4), T("they agree", "互相吻合", 28, GREEN).move_to([0, 2.05, 0]))
        with self.voiceover("<bookmark mark='a'/>Two checks, in two cities, and they agree. That feels like proof. <bookmark mark='b'/>But both of them take pounds for kilograms, "
                            "so they would agree whether it was right or wrong.") as vo:
            self.play(FadeIn(one, shift=RIGHT * 0.2), FadeIn(two, shift=LEFT * 0.2), run_time=0.6)
            self.play(Create(agree[0]), FadeIn(agree[1]), run_time=0.6)
            vo.wait_until("b")
            self.play(FadeIn(core, scale=0.8), Create(arms), FadeIn(same), run_time=0.8)
            self.play(agree.animate.set_color(AMBER), run_time=0.6)
        self.sweep()

        tanks = D.tank_pair(h=4.0, gap=5.4).shift(DOWN * 0.55)
        tanks.thought.set_value(f["ottawa_thought"])
        tanks.true.set_value(f["ottawa_true"])
        tanks.update()
        y = 3.35
        road = Line([-4.8, y, 0], [4.8, y, 0], color=D.EDGE, stroke_width=5)
        ends = VGroup(T("Ottawa", "渥太华", 24, SOFT).next_to(road, LEFT, buff=0.15), T("Edmonton", "埃德蒙顿", 24, SOFT).next_to(road, RIGHT, buff=0.15))
        craft = D.sideview(1.0).move_to([-4.8, y + 0.05, 0])
        self.play(FadeIn(tanks), FadeIn(road), FadeIn(ends), FadeIn(craft), run_time=0.7)
        mid = T("Red Lake", "红湖", 24, INK).move_to([0, y - 0.38, 0])
        burn = f["ottawa_true"]
        with self.voiceover("So Flight one forty-three takes off for Edmonton, and the tanks go down as they should. <bookmark mark='a'/>Over Red Lake, about halfway, "
                            "the figures say that eleven tonnes are left. <bookmark mark='b'/>In the tanks there is nothing.") as vo:
            t = max(2.0, vo.until("a") + 0.2)
            self.play(tanks.true.animate.set_value(0.0), tanks.thought.animate.set_value(f["ottawa_thought"] - burn), craft.animate.move_to([0, y + 0.05, 0]), run_time=t, rate_func=linear)
            self.play(FadeIn(mid), run_time=0.4)
            vo.wait_until("b")
            self.mark("hit:dark")
            empty = tanks[1][0].copy().set_fill(opacity=0).set_stroke(RED, 7)
            self.play(Create(empty), run_time=0.8)
        self.wait(0.6)
        self.sweep()
