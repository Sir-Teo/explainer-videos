from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

import numpy as np

from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs19.common import (BG, CODE, COST, CTRL, DATA, FUNC, HEAD, LAM, NO, PART, YES, grid_table, load,
                                   mono, words)

OMEGA = [(1969, 2.8074, r"Strassen"), (1978, 2.796, r"Pan"), (1979, 2.780, r"Bini et al."),
         (1981, 2.522, r"Sch\"onhage"), (1982, 2.496, r"Coppersmith, \ Winograd"), (1986, 2.479, r"Strassen"),
         (1990, 2.3755, r"Coppersmith, \ Winograd"), (2010, 2.3737, r"Stothers"),
         (2012, 2.3729, r"Vassilevska Williams"), (2014, 2.37286, r"Le Gall"),
         (2020, 2.37286, r"Alman, \ Vassilevska Williams"), (2023, 2.37187, r"Duan, \ Wu, \ Zhou"),
         (2024, 2.371339, r"Alman et al."), (2026, 2.371177, r"Dupont et al.")]


class Strassen(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.seven()
        self.counts()
        self.omega()
        self.practice()

    def way_in(self):
        with self.voiceover(
            "A factory needs eight expensive castings. Mixing the metal costs next to nothing. <bookmark "
            "mark='a'/> Then somebody shows that with some clever mixing, seven castings will do. <bookmark "
            "mark='b'/> One in eight saved. Nice, but no revolution. <bookmark mark='c'/> Except that every "
            "casting is made in a smaller factory, which used to need eight of its own."
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(picture("factory > gear*8"), r"eight expensive castings"),
                B.Panel(picture("factory > gear*7"), r"mix first, and seven will do"),
                B.Panel(picture("coin*7 + !coin"), r"one in eight saved"),
                B.Panel(picture("factory > factory*7 > ?"), r"and again inside each one"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(4, r"Seven products instead of eight", r"Is matrix multiplication really $n^3$?", lit=(1969,), extra=((1969, r"Strassen"), (1990, r"Coppersmith and Winograd")), part=PART, said="Chapter four. Seven products instead of eight.")

    def seven(self):
        def block2(color, name):
            g = VGroup(*[Square(1.1, stroke_width=4, stroke_color=color, fill_color=color, fill_opacity=0.12 + 0.1 * ((i + j) % 2)).move_to([1.1 * j, -1.1 * i, 0]) for i in range(2) for j in range(2)])
            return VGroup(g, MathTex(name, font_size=90, color=color).move_to(g))
        with self.voiceover(
            "Nine years later Volker Strassen did the same to matrices, in a paper titled Gaussian elimination is "
            "not optimal. <bookmark mark='a'/> Split each matrix into four blocks. The product needs eight block "
            "products, two for each block of the answer. <bookmark mark='b'/> Strassen found seven products of "
            "sums and differences of blocks, coloured here, from which all four answer blocks follow by addition "
            "alone. <bookmark mark='c'/> They work because blocks need not commute: no step ever swaps the order of "
            "a product, so the identities hold for blocks, and the method recurses. <bookmark mark='d'/> Seven "
            "half-size products and some additions give n to the log of seven, about n to the two point eight "
            "one, against n cubed."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.row(B.named(label(r"Strassen", font_size=90, color=HEAD), r"1969", GREY_A, 56), pix.math(r"n^3\,?", NO, 150), buff=1.2), r"``Gaussian elimination is not optimal''", HEAD),
                B.Panel(B.row(block2(DATA, "A"), pix.math(r"\times", WHITE, 90), block2(LAM, "B"), pix.math("=", WHITE, 90), pix.math(r"8", NO, 200), buff=0.5), r"four blocks each: eight products", NO),
                B.Panel(B.row(*[pix.box(rf"$M_{k + 1}$", c, 56, w=1.35, h=1.35) for k, c in enumerate([DATA, YES, HEAD, LAM, CTRL, NO, FUNC])], buff=0.2), r"seven will do, and some additions", HEAD),
                B.Panel(B.row(pix.math(r"AB", DATA, 150), pix.math(r"\neq", NO, 130), pix.math(r"BA", LAM, 150), buff=0.7), r"no product is ever swapped, so blocks work too", GREY_A),
                B.Panel(B.row(pix.math(r"n^3", GREY_B, 150), B.arrow(), pix.math(r"n^{\log_2 7} \approx n^{2.81}", YES, 140), buff=0.7), r"and again inside each block", YES),
            ])
        self.clear_scene()

    def counts(self):
        self.ask(r"Seven block products instead of eight. \\ The exponent of matrix multiplication becomes...",
                 [r"3", r"$\log_2 7 \approx 2.81$", r"2"], 1,
                 say="Seven block products instead of eight, at every level. What exponent does that give?",
                 reveal="Log base two of seven, about two point eight one.")
        d = load("strassen")
        head = label(r"Counting the operations", font_size=34).to_edge(UP, buff=0.3)
        rows = [[words(r["n"]), f"{r['naive_mults']:,}", f"{r['strassen_mults']:,}", f"{r['naive_adds']:,}",
                 f"{r['strassen_adds']:,}"] for r in d["counts"] if r["n"] in (2, 4, 16, 64, 256, 1024)]
        tab = grid_table([r"$n$", r"products, \ $n^3$", r"products, \ $7^{\lg n}$", r"additions, \ usual",
                          r"additions, \ Strassen"], rows, widths=[1.4, 2.8, 2.8, 2.8, 2.8], row_h=0.46, font_size=19,
                         colors=[[WHITE, NO, YES, GREY_A, LAM]] * len(rows)).next_to(head, DOWN, buff=0.5)
        last = d["counts"][-1]
        pts = VGroup(
            label(rf"at $n = 1024$: \ {last['naive_mults'] / last['strassen_mults']:.1f}$\times$ fewer products, \ "
                  rf"but {last['strassen_adds'] / last['naive_adds']:.1f}$\times$ more additions", font_size=22,
                  color=HEAD),
            label('quadratic work at each node; summed over the tree: $\\Theta(n^{\\lg 7})$',
                  font_size=21, color=GREY_A),
        ).arrange(DOWN, buff=0.2).to_edge(DOWN, buff=0.6)
        with self.voiceover(
            
            "Count everything, down to single numbers. <bookmark mark='a'/> Each ordinary step does eight "
            "products and four additions of blocks. Strassen's does seven products and eighteen additions or "
            "subtractions. <bookmark mark='b'/> The extra additions don't spoil it. Over the whole tree they grow "
            "at the same rate as the products. In practice, we stop splitting at blocks of two hundred and "
            "fifty-six."
        ) as vo:
            self.play(FadeIn(head), FadeIn(tab))
            vo.wait_until("a")
            self.play(FadeIn(pts[0]))
            vo.wait_until("b")
            self.play(FadeIn(pts[1]))
        self.wait(0.3)
        self.clear_scene()

    def omega(self):
        head = label(r"The exponent $\omega$", font_size=34).to_edge(UP, buff=0.3)
        ax = Axes(x_range=[1965, 2028, 10], y_range=[2.0, 3.05, 0.2], x_length=8.2, y_length=4.6,
                  axis_config={"color": GREY_D, "include_numbers": False}).to_edge(LEFT, buff=0.9).shift(DOWN * 0.3)
        xt = VGroup(*[label(str(y), font_size=15, color=GREY_B).next_to(ax.c2p(y, 2.0), DOWN, buff=0.1)
                      for y in (1970, 1990, 2010)])
        yt = VGroup(*[label(f"{v:.1f}", font_size=15, color=GREY_B).next_to(ax.c2p(1965, v), LEFT, buff=0.1)
                      for v in (2.0, 2.4, 2.8)])
        three = DashedLine(ax.c2p(1965, 3.0), ax.c2p(2028, 3.0), color=NO, stroke_width=1.5)
        two = DashedLine(ax.c2p(1965, 2.0), ax.c2p(2028, 2.0), color=YES, stroke_width=1.5)
        steps = [(1965, 3.0)] + [(y, v) for y, v, _ in OMEGA] + [(2028, OMEGA[-1][1])]
        pts = []
        for (y0, v0), (y1, v1) in zip(steps, steps[1:]):
            pts += [ax.c2p(y0, v0), ax.c2p(y1, v0)]
        pts.append(ax.c2p(2028, OMEGA[-1][1]))
        line = VMobject(color=HEAD, stroke_width=3).set_points_as_corners(pts)
        dots = VGroup(*[Dot(ax.c2p(y, v), radius=0.05, color=HEAD) for y, v, _ in OMEGA])
        side = VGroup(
            label(r"$\omega$: \ the smallest exponent with $n^{\omega + \epsilon}$ multiplication", font_size=20,
                  color=GREY_A),
            label(r"1969: \ 2.807 \ (Strassen)", font_size=20, color=GREY_A),
            label(r"1990: \ 2.376 \ (Coppersmith and Winograd)", font_size=20, color=GREY_A),
            label('selected bounds: 2024 $<2.371339$; Aug 2026 $<2.371177$', font_size=20,
                  color=HEAD),
            label(r"the lower bound: \ only $\omega \ge 2$", font_size=21, color=YES),
            label('asymptotic bounds; our benchmark does not establish their crossover',
                  font_size=20, color=NO),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.22).to_edge(RIGHT, buff=0.35)
        if side.width > 5.2:
            side.scale_to_fit_width(5.2).to_edge(RIGHT, buff=0.35)
        with self.voiceover(
            
            "People call the best possible exponent omega. It says how the work grows, and nothing about seconds. "
            "<bookmark mark='a'/> It's the lowest power of n you can get as close to as you like. <bookmark "
            "mark='b'/> Strassen brought it down to log base two of seven, about two point eight one. <bookmark "
            "mark='c'/> In 1990 came Coppersmith and Winograd. <bookmark mark='d'/> In 2024, Josh Alman and "
            "colleagues pushed it lower still. In August 2026, Dupont and colleagues claimed a little less: two "
            "point three seven one one seven seven. <bookmark mark='e'/> It can't go below two, because just "
            "writing down the answer takes n squared steps. <bookmark mark='f'/> And the newest methods come with "
            "enormous constants. Nothing we measured here says when they'd start to pay."
        ) as vo:
            self.play(FadeIn(head), Create(ax), FadeIn(xt), FadeIn(yt), Create(three), Create(two))
            vo.wait_until("a")
            self.play(FadeIn(side[0]))
            vo.wait_until("b")
            self.play(Create(line),FadeIn(dots),FadeIn(side[1]),run_time=vo.until("c",minimum=.1))
            vo.wait_until("c")
            self.play(FadeIn(side[2]))
            vo.wait_until("d")
            self.play(FadeIn(side[3]))
            vo.wait_until("e")
            self.play(FadeIn(side[4]))
            vo.wait_until("f")
            self.play(FadeIn(side[5]))
        self.wait(0.3)
        self.clear_scene()

    def practice(self):
        d = load("strassen")
        head = label(r"Strassen in practice", font_size=34).to_edge(UP, buff=0.3)
        rows = [[words(r["n"]), f"{r['numpy_s'] * 1000:.0f} ms" if r["numpy_s"] < 1 else f"{r['numpy_s']:.2f} s",
                 f"{r['strassen_s'] * 1000:.0f} ms" if r["strassen_s"] < 1 else f"{r['strassen_s']:.2f} s"]
                for r in d["timed"]]
        tab = grid_table([r"$n$", r"numpy's product \ (BLAS)", r"Strassen over numpy"], rows,
                         widths=[1.8, 3.8, 3.8], row_h=0.5, font_size=21,
                         colors=[[WHITE, YES, NO]] * len(rows)).next_to(head, DOWN, buff=0.5)
        pts = VGroup(
            label('fixed inputs; every trial checked; actual BLAS backend and thread configuration recorded', font_size=20, color=GREY_A),
            label(rf"Strassen/reference disagreement: {d['err_strassen']:.2e}; NumPy/reference: {d['err_numpy']:.2e}", font_size=20, color=NO),
            label('extended-precision reference is approximate; disagreement is not certified true error', font_size=20,
                  color=HEAD),
            label(r"2022: \ AlphaTensor searched for schemes, \ found 47 products for $4 \times 4$ mod 2 \ "
                  r"(Strassen: \ 49) \ (\textit{AI, Built}, \ Part 26)", font_size=20, color=LAM),
        ).arrange(DOWN, buff=0.2).to_edge(DOWN, buff=0.4)
        with self.voiceover(
            
            "Does it pay on a real machine? <bookmark mark='a'/> Our Strassen hands its small blocks to NumPy, "
            "which is very well tuned. These are the times on this machine, with every answer checked. <bookmark "
            "mark='b'/> It also loses a little accuracy. We compared both with a more precise calculation, and "
            "that one is rounded too, so these are differences, and not exact errors. <bookmark mark='c'/> Where "
            "you stop splitting matters, and so do the numbers themselves and the library underneath. <bookmark "
            "mark='d'/> In 2022, AlphaTensor found a way to multiply four-by-four matrices with forty-seven "
            "products. It works only in arithmetic modulo two."
        ) as vo:
            self.play(FadeIn(head), FadeIn(tab))
            for mk, p in zip("abcd", pts):
                vo.wait_until(mk)
                self.play(FadeIn(p))
        self.wait(0.3)
        self.clear_scene()
