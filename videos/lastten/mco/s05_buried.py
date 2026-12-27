from videos.lastten.mco.common import *


def formula(hot: bool = False) -> VGroup:
    """A long line of a program; one number in it matters."""
    row = lambda *w: VGroup(*[T(x, None, 40, c, mono=True) for x, c in w]).arrange(RIGHT, buff=0.18)
    s = "#9FB0C6"
    return VGroup(row(("F = (A + B*P + C*P*P)", s)), row(("    *", s), ("4.45", RED if hot else s), ("* (D + E*T)", s)), row(("    * (1 - EXP(-T/K))", s))).arrange(DOWN, buff=0.35, aligned_edge=LEFT)


class Buried(StoryScene):
    def construct(self):
        self.chapter("4", "The buried number", "埋在里面的数字")
        self.mark("music:buried")
        with self.voiceover("How does a thing like that get past everybody? The program was not new. It had been written for the older ship. "
                            "<bookmark mark='a'/>And in that one, the right number was there: four point four five. <bookmark mark='b'/>But it stood inside a long formula, without one word to say what it was for.") as vo:
            pg = D.rrect(11.2, 4.6, 0.2, "#101722", "#33415A", 3).move_to([0, 0.3, 0])
            f = formula().move_to([0, 0.3, 0])
            n = T("(schematic)", "（示意）", 26, SOFT).move_to([5.0, -2.35, 0])
            self.play(FadeIn(pg), FadeIn(n), run_time=0.4)
            self.play(LaggedStart(*[FadeIn(x) for x in f], lag_ratio=0.4), run_time=1.6)
            vo.wait_until("a")
            t = f[1][1]
            self.play(t.animate.set_color(AMBER).scale(1.35), run_time=0.4)
            ring = RoundedRectangle(corner_radius=0.15, width=t.width + 0.35, height=t.height + 0.35, stroke_color=AMBER, stroke_width=5).move_to(t)
            self.play(Create(ring), run_time=0.4)
            vo.wait_until("b")
            q = T("What is this for? It does not say.", "这个数是干什么用的？没有写。", 42, SOFT).move_to([0, -3.1, 0])
            self.play(FadeOut(ring), t.animate.set_color("#9FB0C6").scale(1 / 1.35), FadeIn(q), run_time=0.8)
        self.wait(1.2)
        self.sweep()
        with self.voiceover("The new ship had a different thruster. So the old formula came out, <bookmark mark='a'/>and a new one went in, from the people who made the thruster. It was in pounds. "
                            "<bookmark mark='b'/>The four point four five had gone out with the old one. <bookmark mark='c'/>Nobody saw it go.") as vo:
            pg = D.rrect(11.2, 4.6, 0.2, "#101722", "#33415A", 3).move_to([0, 0.3, 0])
            f = formula().move_to([0, 0.3, 0])
            self.play(FadeIn(pg), FadeIn(f), run_time=0.4)
            till(self, vo, when(vo, "came out", "拿了出来") - 0.2)
            self.play(f.animate.shift(DOWN * 7), run_time=0.7)
            vo.wait_until("a")
            g = VGroup(T("F = (A + B*P + C*P*P)", None, 40, "#9FB0C6", mono=True), T("    * (G + H*T + J*T*T)", None, 40, "#9FB0C6", mono=True), T("    * W / (W + K)", None, 40, "#9FB0C6", mono=True)).arrange(DOWN, buff=0.35, aligned_edge=LEFT).move_to([0, 0.3, 0])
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
