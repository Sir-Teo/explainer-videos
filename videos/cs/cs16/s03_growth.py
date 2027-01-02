from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

import math

import numpy as np

from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs16.common import (CODE, COST, CTRL, DATA, FUNC, HEAD, LAM, NO, PART, YES, grid_table, load, mono)

FN_COLOR = {"lg n": YES, "n": DATA, "n lg n": FUNC, "n^2": CTRL, "n^3": NO, "2^n": COST}
FN_TEX = {"lg n": r"\lg n", "n": r"n", "n lg n": r"n \lg n", "n^2": r"n^2", "n^3": r"n^3", "2^n": r"2^n"}


def _sci(n):
    if n<10**6:return f"{n:,}"
    exponent=len(str(n))-1
    quantum=10**max(0,exponent-2)
    rounded=((n+quantum//2)//quantum)*quantum
    prefix=r"\approx " if rounded!=n else ""
    return rf"${prefix}{rounded/10**exponent:.2f}\times10^{{{exponent}}}$"


class Growth(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.notation()
        self.ladder()
        self.stirling()

    def way_in(self):
        with self.voiceover(
            "You may choose your pocket money for a month. Ten pounds every day. <bookmark mark='a'/> Or one "
            "penny today, two tomorrow, then four, then eight, always twice as much. <bookmark mark='b'/> After a "
            "week you have little more than a pound. <bookmark mark='c'/> On day thirty alone, you'd get more "
            "than five million pounds. How can you see such a thing coming?"
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(B.row(B.say_(r'10', '#FFD166', 130), B.say_(r'10', '#FFD166', 130), B.say_(r'10', '#FFD166', 130), buff=0.9), r"ten pounds, every day"),
                B.Panel(pix.cells(('1', '2', '4', '8', '16'), side=1.3, size=58), r"or a penny, doubling"),
                B.Panel(B.say_(r'1 + 2 + ... + 64 = 127', '#5AC8FA', 90), r"a week: little more than a pound"),
                B.Panel(picture("coins_up"), r"day thirty: five million"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(2, r"Orders of growth", r"What survives when constants are ignored?", lit=(1894,), extra=((1894, r"Bachmann's $O$"),), part=PART, said="Chapter two. Orders of growth.")

    def notation(self):
        def big_o():
            import math
            f = lambda x: 0.5 + 0.34 * x + 0.28 * math.sin(3 * x)
            ax = VGroup(Line(ORIGIN, RIGHT * 7, stroke_width=4, color=GREY_B), Line(ORIGIN, UP * 3.9, stroke_width=4, color=GREY_B))
            g = lambda x: 0.56 * x
            c = VGroup(FunctionGraph(f, x_range=[0, 6.9], stroke_width=8, color=DATA), FunctionGraph(g, x_range=[0, 6.9], stroke_width=8, color=YES))
            n0 = max(k / 100 for k in range(690) if f(k / 100) > g(k / 100))
            return VGroup(ax, c, DashedLine([n0, 0, 0], [n0, 3.3, 0], color=HEAD, stroke_width=5), MathTex("n_0", font_size=64, color=HEAD).move_to([n0, -0.35, 0]),
                          MathTex(r"c\,g", font_size=64, color=YES).move_to([7.4, g(6.9), 0]), MathTex("f", font_size=64, color=DATA).move_to([7.4, f(6.9) - 0.15, 0]))
        with self.voiceover(
            (
            
            
            "We need a way to say how fast something grows, and leave the small print out. <bookmark mark='a'/> "
            "Big O is a ceiling: from some size on, the cost stays below this curve times some fixed number. "
            "<bookmark mark='b'/> Omega is a floor. Theta means both, so the two grow alike. Little o means it "
            "falls hopelessly behind. <bookmark mark='c'/> So three n squared plus a hundred n plus seven is "
            "simply Theta of n squared. What's left is the shape of the curve."
        )
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(B.plot((lambda x: 0.05 + 0.9 * x ** 2, DATA), (lambda x: 0.05 + 0.55 * x, LAM), w=7, h=3.2), r"compare costs as $n$ grows", HEAD),
                B.Panel(big_o(), r"$f = O(g)$: under $c\,g$ from some $n_0$ on", DATA),
                B.Panel(B.row(*[B.named(pix.math(t, c, 150), w, GREY_A, 50) for t, c, w in ((r"O", DATA, r"at most"), (r"\Omega", LAM, r"at least"), (r"\Theta", YES, r"both"), (r"o", CTRL, r"far below"))], buff=1.5), r"four comparisons of growth", LAM),
                B.Panel(pix.math((("3", GREY_D), ("n^2", YES), ("+ 100n + 7", GREY_D), ("\\;=\\;", WHITE), ("\\Theta(n^2)", YES)), 130), r"constants and small terms drop away", YES),
            ])
        self.clear_scene()

    def ladder(self):
        self.wrong_idea(r"Faster hardware fixes a slow algorithm",
                        r"A better algorithm can beat decades of hardware",
                        narration="When a program is slow, the natural fix is a faster computer.",
                        right_narration="For small problems, maybe. But growth rates compound: a better algorithm can beat "
                                        "decades of hardware, and the ledger is about to show it.")
        self.clear_scene()
        self.ask(r"A computer 1000 times faster, an $n^2$ algorithm. \\ In the same time, $n$ can grow by...",
                 [r"$1000\times$", r"about $32\times$", r"$10\times$"], 1,
                 say="Buy a computer a thousand times faster. With an n squared algorithm, how much bigger a problem can you "
                     "solve in the same time?",
                 reveal="About thirty-two times: the square root of a thousand.")
        d=load("growth")
        head=label(r"Growth rates, and an explicit step budget",font_size=34).to_edge(UP,buff=0.3)
        ax=Axes(x_range=[0,10,2],y_range=[0,30,10],x_length=5.1,y_length=3.8,
                axis_config={"color":GREY_D,"include_numbers":False}).move_to(LEFT*3.5+UP*0.2)
        xt=VGroup(*[MathTex(rf"10^{{{v}}}",font_size=17,color=GREY_B).next_to(ax.c2p(v,0),DOWN,buff=0.1) for v in (0,3,6,9)])
        yt=VGroup(*[MathTex(rf"10^{{{v}}}",font_size=17,color=GREY_B).next_to(ax.c2p(0,v),LEFT,buff=0.1) for v in (0,10,20,30)])
        xl=label(r"input size $n$ (log scale)",font_size=18,color=GREY_B).next_to(xt,DOWN,buff=0.12)
        yl=label(r"abstract steps (log scale)",font_size=18,color=GREY_B).next_to(ax,UP,buff=0.15).align_to(ax,LEFT)
        functions={"lg n":lambda n:math.log10(math.log2(n)),"n":lambda n:math.log10(n),
                   "n lg n":lambda n:math.log10(n*math.log2(n)),"n^2":lambda n:2*math.log10(n),
                   "n^3":lambda n:3*math.log10(n),"2^n":lambda n:n*math.log10(2)}
        curves=VGroup();tags=VGroup()
        for name,f in functions.items():
            points=[]
            for n in np.geomspace(2,2**30,180):
                x,y=math.log10(n),f(n)
                if y>30:
                    if name=="2^n":points.append(ax.c2p(math.log10(30/math.log10(2)),30))
                    break
                points.append(ax.c2p(x,y))
            curves.add(VMobject(color=FN_COLOR[name],stroke_width=3).set_points_as_corners(points))
            tags.add(MathTex(FN_TEX[name],font_size=24,color=FN_COLOR[name]))
        tags.arrange_in_grid(rows=2,cols=3,buff=(0.55,0.2)).next_to(xl,DOWN,buff=0.25)
        names=("n","n lg n","n^2","n^3","2^n")
        rows=[[rf"${FN_TEX[name]}$",*[_sci(d["budget"][name][unit]) for unit in ("second","day","year")]] for name in names]
        tab=grid_table([r"steps",r"1 second",r"1 day",r"1 year"],rows,widths=[1.3,1.7,1.8,1.8],row_h=0.54,font_size=18,mono_cols=(),colors=[[FN_COLOR[n],WHITE,WHITE,WHITE] for n in names])
        title=label(r"maximum integer $n$, assuming 1 ns per step",font_size=20,color=GREY_A)
        cap=label(r"$\approx$ marks display rounding; no machine overhead modeled",font_size=17,color=GREY_B)
        right=VGroup(title,tab,cap).arrange(DOWN,buff=0.22).to_edge(RIGHT,buff=0.32).shift(UP*0.2)
        note=label(r"$1000\times$ speed: $n^2$ permits about $32\times$ more items; $2^n$ about 10 more",font_size=21,color=HEAD).to_edge(DOWN,buff=0.35)
        with self.voiceover(
            "Here are the usual suspects. On these axes, both sides grow by tens, so most of them look like "
            "straight lines. Two to the n bends upwards. <bookmark mark='a'/> Say each step takes a billionth of "
            "a second. The table shows how much you can do in one second, and then in longer. <bookmark "
            "mark='b'/> With two to the n, even a whole year gets you only to fifty-four. <bookmark mark='c'/> "
            "And now buy a machine a thousand times faster. With n squared, you can handle about thirty-two times "
            "as much. With two to the n, about ten more.") as vo:
            self.play(FadeIn(head),Create(ax),FadeIn(xt),FadeIn(yt),FadeIn(xl),FadeIn(yl))
            self.play(LaggedStart(*[Create(c) for c in curves],lag_ratio=0.08),FadeIn(tags),run_time=1.4)
            vo.wait_until("a")
            self.play(FadeIn(right))
            vo.wait_until("b")
            self.play(Indicate(VGroup(*tab.cells[-1]),color=COST))
            vo.wait_until("c")
            self.play(FadeIn(note))
        self.wait(0.3);self.clear_scene()

    def stirling(self):
        d = load("growth")
        head = label(r"Stirling's formula", font_size=34).to_edge(UP, buff=0.3)
        f = MathTex(r"\ln n! \;=\; n \ln n - n + \tfrac12 \ln(2\pi n) + O(1/n)", font_size=40).next_to(head, DOWN,
                                                                                                    buff=0.5)
        rows = [[str(r["n"]), f"{r['ln_fact']:.4f}", f"{r['stirling']:.4f}", f"{100 * r['rel_err']:.4f}\\%"]
                for r in d["stirling"] if r["n"] >= 2]
        tab = grid_table([r"$n$", r"$\ln n!$", r"Stirling", r"error"], rows, widths=[1.4, 2.6, 2.6, 2.2],
                         row_h=0.44, font_size=19).next_to(f, DOWN, buff=0.4)
        pts = VGroup(
            label(r"so $\log_2 n! = n \log_2 n - n \log_2 e + O(\log n)$: \ we need it in chapter 6", font_size=21,
                  color=YES),
            label(r"Stirling \ (1730) \ and de Moivre; \ the sum $\sum \ln k$ is nearly the integral $\int \ln x\,dx$",
                  font_size=20, color=GREY_B),
        ).arrange(DOWN, buff=0.14).to_edge(DOWN, buff=0.4)
        with self.voiceover(
            "One formula appears again and again when we count arrangements. <bookmark mark='a'/> Stirling's "
            "formula says the logarithm of n factorial is n log n minus n, plus a half log of two pi n, plus a "
            "term that vanishes. <bookmark mark='b'/> It is astonishingly accurate. At n equals ten the error is "
            "about one part in two thousand; at a thousand, about one part in a hundred million. <bookmark mark='c'/> In base two it reads: "
            "log of n factorial is n log n minus about one point four four n. Chapter six turns that into the "
            "limit on every comparison sort."
        ) as vo:
            self.play(FadeIn(head))
            vo.wait_until("a")
            self.play(Write(f))
            vo.wait_until("b")
            self.play(FadeIn(tab))
            vo.wait_until("c")
            self.play(FadeIn(pts))
        self.wait(0.3)
        self.clear_scene()
