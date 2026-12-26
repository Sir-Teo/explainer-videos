from videos.lastten.tacoma.common import *


class Wind(StoryScene):
    def construct(self):
        self.chapter("8", "A wind it was built for", "它本该顶得住的风")
        self.mark("music:eddies")
        with self.voiceover("Three engineers were asked to find out why. They reported that the bridge had been well built, of good steel. <bookmark mark='a'/>A steady wind of a hundred miles an hour would not have broken it, just as Moisseiff had said. "
                            "<bookmark mark='b'/>But nobody had asked what the wind would do to a bridge that moved.") as vo:
            s = A.section("plate", 6.4).move_to([0.8, 0.3, 0])
            self.play(FadeIn(s), run_time=0.6)
            vo.wait_until("a")
            ar = VGroup(*[Arrow([-6.4, y, 0], [-2.9, y, 0], color=BLUE, stroke_width=11, buff=0) for y in (0.95, 0.25, -0.45)])
            al = T("100 mph: it holds", "时速160公里：撑得住", 40, BLUE, bold=True).move_to([0, 2.7, 0])
            self.play(LaggedStart(*[GrowFromEdge(q, LEFT) for q in ar], lag_ratio=0.15), FadeIn(al), run_time=0.8)
            vo.wait_until("b")
            al2 = T("and if it moves?", "可是，如果它动起来呢？", 44, RED, bold=True).move_to([0, -2.6, 0])
            t = [0.0]
            s.add_updater(lambda m, dt: (m.rotate(0.42 * (np.sin(2 * PI * 0.2 * (t[0] + dt)) - np.sin(2 * PI * 0.2 * t[0])), about_point=[0.8, 0.3, 0]), t.__setitem__(0, t[0] + dt)))
            self.play(FadeIn(al2), run_time=0.5)
        self.wait(1.8)
        self.sweep()

        with self.voiceover("You may have heard that it was resonance: that the wind came in puffs, in time with the bridge, <bookmark mark='a'/>as you push a child on a swing.") as vo:
            t = [0.0]
            sw = always_redraw(lambda: A.swing(0.62 * np.sin(2 * PI * 0.36 * t[0]), 4.9).shift(DOWN * 2.7))
            sw.add_updater(lambda _, dt: t.__setitem__(0, t[0] + dt), index=0)
            self.play(FadeIn(sw), run_time=0.5)
        self.wait(1.2)
        self.sweep()
        self.film(shots.smoke_still, dissolve=0.9)
        with self.voiceover("But the times do not fit. When a wind like that blows past a deck standing still, eddies come off it <bookmark mark='a'/>about once a second. <bookmark mark='b'/>The bridge was turning once in five.") as vo:
            till(self, vo, 1.4)
            k = T("A simplified computer model of the wind.", "风的简化计算机模拟。", 24, "#D5D9E0").to_corner(DR, buff=0.5)
            passing(self, shade(k, 0.3, 0.5), 4.0)
            vo.wait_until("a")
            w = 9.0
            e = VGroup(A.beats(1, 10, w, BLUE, 0.13), T("eddies", "旋涡", 32, BLUE, bold=True)).arrange(LEFT, buff=0.5)
            b = VGroup(A.beats(5, 10, w, RED, 0.22), T("the bridge", "大桥", 32, RED, bold=True)).arrange(LEFT, buff=0.5)
            e[0].move_to([1.0, -2.45, 0]), b[0].move_to([1.0, -3.1, 0])
            for q in (e, b):
                q[1].next_to(q[0], LEFT, buff=0.45)
            pl = shade(VGroup(e, b), 0.35, 0.6)
            self.play(FadeIn(pl[0]), FadeIn(e), run_time=0.4)
            vo.wait_until("b")
            self.play(FadeIn(b), run_time=0.4)
        self.wait(1.4)
        self.sweep(run_time=0.4)
        self.film(shots.smoke_turning, dissolve=1.0)
        with self.voiceover("It did not need a rhythm from outside. It was making its own. <bookmark mark='a'/>Each time the deck tilts, the wind trips over the raised edge, and rolls up into one great eddy. "
                            "<bookmark mark='b'/>The eddy drifts across the road, sucking at it as it goes. "
                            "<bookmark mark='c'/>And by the time it gets to the other side, the deck is already turning that way, <bookmark mark='d'/>and it pulls it further.") as vo:
            pass
        self.wait(0.8)
        with self.voiceover("In a light wind, that takes away more than it gives. <bookmark mark='a'/>In a strong wind, every turn feeds the next. <bookmark mark='b'/>The wind does not have to be in time with anything. It only has to keep blowing.") as vo:
            vo.wait_until("a")
            n = stamp(self, "every turn feeds the next", "每转一次，都在给下一次加力", 54, DL)
        self.wait(2.4)
        self.sweep(run_time=0.4)
        self.film(None, dissolve=0.9)
        with self.voiceover("A stiff, heavy bridge would have soaked it up. This one had nothing to soak it up with. <bookmark mark='a'/>Sooner or later, the report said, it would have come down anyway, <bookmark mark='b'/>in a wind far short of a hundred.") as vo:
            base = Line([-5.6, -1.0, 0], [5.6, -1.0, 0], color="#8B95A5", stroke_width=5)
            full, marks, fell = (160, (0, 40, 80, 120, 160), 68) if ZH else (100, (0, 25, 50, 75, 100), 42)
            px = lambda v: -5.6 + 11.2 * v / full
            ticks = VGroup(*[VGroup(Line([px(v), -1.12, 0], [px(v), -0.88, 0], color="#8B95A5", stroke_width=4), T(str(v), None, 34, SOFT).move_to([px(v), -1.55, 0])) for v in marks])
            un = T("wind, miles an hour", "风速，公里每小时", 32, SOFT).move_to([0, -2.3, 0])
            self.play(Create(base), FadeIn(ticks), FadeIn(un), run_time=0.7)
            f = VGroup(Line([px(full), -0.88, 0], [px(full), 1.2, 0], color=BLUE, stroke_width=7), T("built for 100", "设计：160", 40, BLUE, bold=True).move_to([px(full) - 0.7, 1.6, 0]))
            g = VGroup(Line([px(fell), -0.88, 0], [px(fell), 1.2, 0], color=RED, stroke_width=7), T("fell in 42", "倒塌：68", 48, RED, bold=True).move_to([px(fell), 1.65, 0]))
            self.play(FadeIn(f), run_time=0.5)
            vo.wait_until("b")
            self.play(FadeIn(g), run_time=0.5)
        self.wait(1.5)
        self.sweep()
        with self.voiceover("And it was not even new. An engineer went through the old papers, and found that wind had wrecked one hanging bridge after another, <bookmark mark='a'/>a hundred years before. "
                            "<bookmark mark='b'/>These difficulties, he wrote, “were not new. <bookmark mark='c'/>They had simply been forgotten.”") as vo:
            rows = VGroup(*[VGroup(T(y, None, 46, AMBER, bold=True), T(en, zh, 44, INK)).arrange(RIGHT, buff=0.5) for y, en, zh in (("1833", "Brighton, England", "英国，布赖顿"), ("1836", "Brighton again", "还是布赖顿"), ("1854", "Wheeling Bridge, Ohio River", "美国俄亥俄河，惠灵大桥"), ("1889", "Niagara–Clifton Bridge", "尼亚加拉－克利夫顿大桥"))]).arrange(DOWN, buff=0.34, aligned_edge=LEFT).move_to([0, 1.0, 0])
            pages, k = VGroup(), 0
            end = when(vo, "one hanging", "一座又一座") - 0.8
            while vo.elapsed() < end - 0.5:
                p = A.old_page(k).rotate(0.16 * np.sin(2.4 * k + 0.6)).move_to([0.34 * np.sin(1.7 * k), 0.12 * np.cos(2.1 * k), 0])
                pages.add(p)
                self.play(FadeIn(p, shift=LEFT * 1.4 + DOWN * 0.3), run_time=0.45)
                self.wait(0.35)
                k += 1
            self.play(FadeOut(pages), run_time=0.45)
            till(self, vo, when(vo, "one hanging", "一座又一座") - 0.3)
            self.play(LaggedStart(*[FadeIn(r, shift=RIGHT * 0.15) for r in rows], lag_ratio=0.5), run_time=2.2)
            vo.wait_until("c")
            q = T("“…they had simply been forgotten.”", "“……只是被忘记了。”", 54, RED, bold=True).move_to([0, -2.4, 0])
            self.play(FadeIn(q), run_time=0.5)
        self.wait(2.0)
        self.mark("music:none")
        self.sweep()
