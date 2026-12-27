from videos.lastten.mco.common import *


class Found(StoryScene):
    def construct(self):
        self.chapter("11", "Four point four five", "四点四五")
        with self.voiceover("Four days after the night, the navigators asked the engineers in Denver about the small pushes. <bookmark mark='a'/>Two days after that, they had it. "
                            "<bookmark mark='b'/>The two columns of numbers were the same, line for line, <bookmark mark='c'/>if you multiplied one of them by four point four five.") as vo:
            l, r = A.room("Denver", "丹佛").move_to([-5.2, 0.6, 0]), A.room("Pasadena", "帕萨迪纳", skins=(1, 3)).move_to([5.2, 0.6, 0])
            self.play(FadeIn(l), FadeIn(r), run_time=0.4)
            till(self, vo, when(vo, "asked the engineers", "去问丹佛") - 0.1)
            q = T("?", None, 130, AMBER, bold=True).move_to([0, 0.6, 0])
            self.play(FadeIn(q, shift=LEFT * 0.5), run_time=0.4)
            vo.wait_until("b")
            self.play(FadeOut(q), run_time=0.2)
            v = (10.0, 7.2, 12.6, 9.1)
            a = VGroup(*[T(f"{x:.1f}", None, 52, BLUE, bold=True).move_to([-2.0, 2.3 - 0.95 * k, 0]) for k, x in enumerate(v)])
            b = VGroup(*[T(f"{x * C.POUND:.1f}", None, 52, RED, bold=True).move_to([2.2, 2.3 - 0.95 * k, 0]) for k, x in enumerate(v)])
            hd = VGroup(T("the file", "文件", 32, SOFT).move_to([-2.0, 3.15, 0]), T("the ship", "飞船", 32, SOFT).move_to([2.2, 3.15, 0]), T("(example)", "（举例）", 26, SOFT).move_to([0, -3.5, 0]))
            self.play(FadeIn(hd), LaggedStart(*[FadeIn(VGroup(x, y)) for x, y in zip(a, b)], lag_ratio=0.3), run_time=1.2)
            vo.wait_until("c")
            till(self, vo, when(vo, "four point four five", "四点四五") - 0.2)
            n = T("× 4.45", None, 92, AMBER, bold=True).move_to([0.1, -2.35, 0])
            self.mark("music:together")
            self.play(FadeIn(n, scale=1.2), a.animate.set_color(GREEN), b.animate.set_color(GREEN), run_time=0.5)
        self.wait(2.4)
        self.sweep()
        self.film(shots.pasadena, dissolve=0.8, start=6.0)
        with self.voiceover("“People sometimes make errors,” said NASA's head of science, Edward Weiler. <bookmark mark='a'/>“The problem here was not the error.” It was that nothing had caught it.") as vo:
            a = said(self, "“People sometimes make errors.”", "“人有时候会犯错。”")
            vo.wait_until("a")
            self.play(FadeOut(a), run_time=0.2)
            said(self, "“The problem here was not the error.”", "“这一次，问题不在于这个错。”", AMBER)
        self.wait(1.5)
        self.sweep(run_time=0.4)
        self.film(None, dissolve=0.8)
        self.mark("music:chances")
        with self.voiceover("A test that was compared with the same mistake. <bookmark mark='a'/>The right answer, sent home by the ship, that nobody read. <bookmark mark='b'/>A form that stayed empty. "
                            "<bookmark mark='c'/>A road that always came out too low. <bookmark mark='d'/>A fifth correction. <bookmark mark='e'/>Any one of them would have been enough.") as vo:
            eq = VGroup(A.sheet(2.0, 2.4, head=("", ""), number="10").scale(0.62), T("=", None, 60, INK, bold=True), A.sheet(2.0, 2.4, head=("", ""), number="10").scale(0.62)).arrange(RIGHT, buff=0.15)
            ship = VGroup(A.craft(1.0), T("44.5", None, 44, GREEN, bold=True)).arrange(DOWN, buff=0.15)
            form = VGroup(D.paper(1.7, 2.0), *[Line([-0.55, 0.5 - 0.36 * k, 0], [0.55, 0.5 - 0.36 * k, 0], color="#8C93A3", stroke_width=4) for k in range(4)])
            cc = np.array([0, -0.75, 0])
            low = VGroup(A.planet(0.85).move_to(cc), A.ways(cc, 0.85, 0.75, 1.6, BLUE, 5), A.ways(cc, 0.85, 0.22, 1.6, RED, 5))
            five = VGroup(*[Circle(0.2).set_fill(GREEN if k < 4 else "#0B0E14", 1).set_stroke(GREEN if k < 4 else RED, 5) for k in range(5)]).arrange(RIGHT, buff=0.14)
            names = (("the test", "测试"), ("the ship's own sum", "飞船自己的答案"), ("the form", "表格"), ("the low road", "偏低的路线"), ("the fifth correction", "第五次修正"))
            spots = ((-4.7, 1.65), (0, 1.65), (4.7, 1.65), (-2.4, -1.75), (2.4, -1.75))
            cards = VGroup()
            for pic, (en, zh), (x, y) in zip((eq, ship, form, low, five), names, spots):
                bx = D.rrect(4.3, 3.1, 0.18, "#141B28", "#2F3B50", 3).move_to([x, y, 0])
                if pic.width > 3.6 or pic.height > 1.9:
                    pic.scale(min(3.6 / pic.width, 1.9 / pic.height))
                cards.add(VGroup(bx, pic.move_to([x, y + 0.32, 0]), T(en, zh, 28 if not ZH else 34, INK, bold=True).move_to([x, y - 1.15, 0])))
            for q, m in zip((None, "a", "b", "c", "d"), cards):
                if q:
                    vo.wait_until(q)
                self.play(FadeIn(m, shift=UP * 0.15), run_time=0.4)
            vo.wait_until("e")
            self.play(*[c[0].animate.set_stroke(AMBER, 6) for c in cards], run_time=0.5)
        self.wait(2.0)
        self.mark("music:none")
        self.sweep()
        self.wait(0.4)
