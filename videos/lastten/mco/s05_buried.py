from videos.lastten.mco.common import *


def program(*rows) -> VGroup:
    """Some lines of a program."""
    return VGroup(*[T(r, None, 42, "#9FB0C6", mono=True) for r in rows]).arrange(DOWN, buff=0.35, aligned_edge=LEFT).move_to([0, 0.3, 0])


def formula() -> VGroup:
    """A long line of a program; one number in it matters."""
    g = program("F = (A + B*P + C*P*P)", "* 4.45 * (D + E*T)", "* (1 - EXP(-T/K))")
    g.number = g[1][1:5]
    return g


class Buried(StoryScene):
    def construct(self):
        self.chapter("4", "The buried number", "埋在里面的数字")
        self.mark("music:buried")
        with self.voiceover("How does a thing like that get past everybody? The program was not new. It had been written for the older ship. "
                            "<bookmark mark='a'/>And in that one, the right number was there: four point four five. <bookmark mark='b'/>But it stood inside a long formula, without one word to say what it was for.") as vo:
            pg = D.rrect(11.2, 4.6, 0.2, "#101722", "#33415A", 3).move_to([0, 0.3, 0])
            f = formula()
            n = T("(schematic)", "（示意）", 26, SOFT).move_to([4.7, -2.3, 0])
            self.play(FadeIn(pg), FadeIn(n), run_time=0.4)
            self.play(LaggedStart(*[FadeIn(x) for x in f], lag_ratio=0.4), run_time=1.6)
            vo.wait_until("a")
            t = f.number
            self.play(t.animate.set_color(AMBER), run_time=0.4)
            ring = RoundedRectangle(corner_radius=0.15, width=t.width + 0.26, height=t.height + 0.3, stroke_color=AMBER, stroke_width=5).move_to(t)
            self.play(Create(ring), run_time=0.4)
            vo.wait_until("b")
            q = T("What is this for? It does not say.", "这个数是干什么用的？没有写。", 42, SOFT).move_to([0, -3.05, 0])
            self.play(FadeOut(ring), t.animate.set_color("#9FB0C6"), FadeIn(q), run_time=0.8)
        self.wait(1.2)
        self.sweep()
        with self.voiceover("The new ship had a different thruster. So the old formula came out, <bookmark mark='a'/>and a new one went in, from the people who made the thruster. It was in pounds. "
                            "<bookmark mark='b'/>The four point four five had gone out with the old one. <bookmark mark='c'/>Nobody saw it go.") as vo:
            pg = D.rrect(11.2, 4.6, 0.2, "#101722", "#33415A", 3).move_to([0, 0.3, 0])
            f = formula()
            self.play(FadeIn(pg), FadeIn(f), run_time=0.4)
            till(self, vo, when(vo, "came out", "拿了出来") - 0.2)
            self.play(f.animate.shift(DOWN * 7), run_time=0.7)
            vo.wait_until("a")
            g = program("F = (A + B*P + C*P*P)", "* (G + H*T + J*T*T)", "* W / (W + K)").shift(UP * 0.35)
            self.play(FadeIn(g, shift=DOWN * 0.6), run_time=0.5)
            till(self, vo, when(vo, "in pounds", "磅") - 0.1)
            self.play(FadeIn(T("in pounds", "单位：磅", 42, RED, bold=True).move_to([0, -1.45, 0])), run_time=0.3)
            vo.wait_until("b")
            n = T("4.45", None, 84, AMBER, bold=True).move_to([0, -3.05, 0])
            self.play(FadeIn(n), run_time=0.3)
            vo.wait_until("c")
            self.play(FadeOut(n, shift=DOWN * 0.9), run_time=1.0)
        self.wait(1.2)
        self.sweep()
        with self.voiceover("There were tests. Somebody worked out by hand what the answer should be, to compare. <bookmark mark='a'/>And made the same mistake. <bookmark mark='b'/>So the two agreed.") as vo:
            a, b = A.sheet(3.3, 3.9, head=("BY HAND", "手算"), number="10").move_to([-3.0, 0.2, 0]), A.sheet(3.3, 3.9, head=("THE PROGRAM", "程序"), number="10").move_to([3.0, 0.2, 0])
            self.play(FadeIn(b), run_time=0.4)
            till(self, vo, when(vo, "by hand", "用手") - 0.1)
            self.play(FadeIn(a), run_time=0.4)
            vo.wait_until("a")
            p1, p2 = [T("pounds", "磅", 40, RED, bold=True).move_to([x, -1.2, 0]) for x in (-3.0, 3.0)]
            self.mark("hit:wrong")
            self.play(FadeIn(p1), FadeIn(p2), run_time=0.35)
            vo.wait_until("b")
            self.play(FadeIn(T("=", None, 110, GREEN, bold=True).move_to([0, 0.1, 0]), scale=1.3), FadeIn(A.tick(True, 1.0).move_to([0, -2.9, 0])), run_time=0.4)
            self.mark("hit:arrived")
        self.wait(1.4)
        self.sweep()
        with self.voiceover("And they tested whether the file could be sent from Denver to Pasadena.") as vo:
            l, r = A.room("Denver", "丹佛").move_to([-5.0, -0.2, 0]), A.room("Pasadena", "帕萨迪纳", skins=(1, 3)).move_to([5.0, -0.2, 0])
            self.play(FadeIn(l), FadeIn(r), run_time=0.4)
            f = A.sheet(2.0, 2.4, 5, 4).move_to([-2.4, 0.4, 0])
            self.play(FadeIn(f), run_time=0.3)
            till(self, vo, when(vo, "be sent", "传到") - 0.1)
            self.play(f.animate.move_to([2.4, 0.4, 0]), run_time=1.4)
        self.mark("hit:arrived")
        self.wait(0.7)
        with self.voiceover("It could.") as vo:
            self.play(FadeIn(A.tick(True, 1.2).move_to([0, -2.4, 0])), run_time=0.3)
        self.wait(1.8)
        self.mark("music:none")
        self.sweep()
        self.wait(0.3)
