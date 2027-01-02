from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

import math

from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs20.common import (CTRL, DATA, HEAD, LAM, NO, PART, YES, grid_table, load, mono, words)

BW, BH = 0.42, 0.3


def bins_row(nb, x0, y0, color):
    g = VGroup()
    for b in range(nb):
        g.add(VGroup(Line([x0 + b * (BW + 0.08), y0, 0], [x0 + b * (BW + 0.08) + BW, y0, 0], color=color),
                     mono(str(b), 12, GREY_B).move_to([x0 + b * (BW + 0.08) + BW / 2, y0 - 0.18, 0])))
    return g


class Bins(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.fill()
        self.table()
        self.why()

    def way_in(self):
        with self.voiceover(
            "There are twenty checkouts, and every one has a queue. <bookmark mark='a'/> You could walk up to one "
            "without looking. If everybody does that, some queues get very long. <bookmark mark='b'/> Or you "
            "could glance at just two, and join the shorter. <bookmark mark='c'/> Two out of twenty hardly seems "
            "worth the trouble. It changes everything."
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(picture("cart > ?"), r"which queue do you join?"),
                B.Panel(B.bars([(1,'','','#5AC8FA'),(5,'','','#FF7A7A'),(0.3,'','','#5AC8FA'),(2,'','','#5AC8FA'),(1,'','','#5AC8FA')],2.8,0.8,0.35), r"don't look, and some get long"),
                B.Panel(picture("eye > bars_two"), r"look at two, take the shorter"),
                B.Panel(B.bars([(2,'','','#4CD98A'),(2,'','','#4CD98A'),(1.6,'','','#4CD98A'),(2,'','','#4CD98A'),(2,'','','#4CD98A')],1.4,0.8,0.35), r"one glance changes everything"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(7, r"Balls into bins, \ and the power of two choices", r"How uneven does chance make "
                            r"things?", lit=(1994,), extra=((1994, r"two choices"),), part=PART, said='Chapter seven. Balls into bins, and the power of two choices.')

    def fill(self):
        d = load("bins")
        picks = d["small"]
        nb = 12
        head = label(r"24 balls, \ 12 bins", font_size=34).to_edge(UP, buff=0.35)
        x1, x2, y0 = -6.4, 0.6, -2.2
        row1 = bins_row(nb, x1, y0, DATA)
        row2 = bins_row(nb, x2, y0, YES)
        t1 = label(r"one random bin each", font_size=22, color=DATA).next_to(row1, UP, buff=3.3)
        t2 = label(r"the emptier of two random bins", font_size=22, color=YES).next_to(row2, UP, buff=3.3)
        load1, load2 = [0] * nb, [0] * nb
        with self.voiceover(
            (
            
            "Throw balls into bins at random. How full does the fullest one get? It matters whenever work is "
            "shared out by chance: in a hash table, or among the machines behind a website. <bookmark mark='a'/> "
            "On the left, twenty-four balls each fall into one random bin out of twelve. On the right, each ball "
            "looks at two random bins, and takes the emptier. <bookmark mark='b'/> Both sides use the same random "
            "numbers. The left simply ignores the second one. <bookmark mark='c'/> With one choice, some bins "
            "stay empty and others pile up. With two, it's remarkably even."
        )
        ) as vo:
            self.play(FadeIn(head), FadeIn(row1), FadeIn(row2), FadeIn(t1), FadeIn(t2))
            vo.wait_until("a")
            for a, b in picks:
                b2 = a if load2[a] <= load2[b] else b
                ball1 = Circle(radius=0.13, color=DATA, fill_opacity=0.85, stroke_width=0).move_to(
                    [x1 + a * (BW + 0.08) + BW / 2, y0 + 0.16 + load1[a] * BH, 0])
                ball2 = Circle(radius=0.13, color=YES, fill_opacity=0.85, stroke_width=0).move_to(
                    [x2 + b2 * (BW + 0.08) + BW / 2, y0 + 0.16 + load2[b2] * BH, 0])
                hl = VGroup(*[SurroundingRectangle(row2[c][0], color=HEAD, buff=0.06, stroke_width=1.5)
                              for c in (a, b)])
                load1[a] += 1
                load2[b2] += 1
                self.play(FadeIn(ball1, shift=DOWN * 0.3), FadeIn(hl), FadeIn(ball2, shift=DOWN * 0.3),
                          run_time=0.35)
                self.remove(hl)
            vo.wait_until("b")
            vo.wait_until("c")
            m1 = label(rf"fullest: \ {max(load1)}; \ empty: \ {load1.count(0)}", font_size=22, color=DATA
                       ).next_to(row1, DOWN, buff=0.45)
            m2 = label(rf"fullest: \ {max(load2)}; \ empty: \ {load2.count(0)}", font_size=22, color=YES
                       ).next_to(row2, DOWN, buff=0.45)
            self.play(FadeIn(m1), FadeIn(m2))
        self.wait(0.3)
        self.clear_scene()

    def table(self):
        self.ask(r"$n$ balls, $n$ bins. Each ball picks the emptier of two random bins. \\ The fullest bin holds about...",
                 [r"$\log n / \log\log n$", r"$\log\log n$", r"1"], 1,
                 say="Each ball looks at two random bins and goes into the emptier one. How full is the fullest bin?",
                 reveal="About log log n: two choices instead of one is an exponential improvement.")
        d = load("bins")
        head = label(r"$n$ balls into $n$ bins: \ the fullest bin", font_size=34).to_edge(UP, buff=0.35)
        rows = [[words(r["n"]), str(r["one"]), f"{r['theory_one']:.1f}", str(r["two"]), f"{r['theory_two']:.1f}"]
                for r in d["rows"]]
        tab = grid_table([r"$n$", r"one choice", r"$\ln n / \ln\ln n$", r"two choices", r"$\log_2 \ln n$"], rows,
                         widths=[2.0, 2.0, 2.6, 2.2, 2.4], row_h=0.44, font_size=21, mono_cols=(),
                         colors=[[GREY_A, DATA, DATA, YES, YES]] * len(rows)).next_to(head, DOWN, buff=0.4)
        h1, h2 = d["hist_one"], d["hist_two"]
        top = max(max(h1), max(h2))
        bars = VGroup()
        for k in range(max(len(h1), len(h2))):
            for j, (h, c) in enumerate(((h1, DATA), (h2, YES))):
                v = h[k] if k < len(h) else 0
                hh = 2.0 * v / top
                bars.add(Rectangle(width=0.26, height=max(hh, 0.015), stroke_width=0, fill_color=c, fill_opacity=0.85
                                   ).move_to([-5.6 + k * 0.72 + j * 0.28, -3.1 + hh / 2, 0]))
        names = VGroup(*[mono(str(k), 14, GREY_A).move_to([-5.6 + k * 0.72 + 0.14, -3.3, 0]) for k in range(9)])
        cap = label(r"$n = 10^6$: \ how many bins hold $0, 1, 2, \dots$ balls", font_size=18, color=GREY_A
                    ).next_to(bars, UP, buff=0.15).align_to(bars, LEFT)
        side = VGroup(
            flush('one choice: \\ Poisson(1) approximation, \\ fraction $\\approx e^{-1}/k!$ at load $k$', font_size=20, color=DATA),
            label(rf"{d['hist_one'][-1]} bins hold {len(d['hist_one']) - 1}", font_size=20, color=DATA),
            label(rf"two choices: \ none above {len(d['hist_two']) - 1}; \ only {d['hist_two'][-1]} reach it",
                  font_size=20, color=YES),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.22).move_to(RIGHT * 3.6 + DOWN * 2.4)
        protocol = label("table maxima: 5 one-choice trials; 3 two-choice trials, except 1 at a million", font_size=17, color=GREY_A).next_to(tab, DOWN, buff=0.16)
        with self.voiceover(
            (
            (
            f"Now with n balls and n bins, for n from a thousand to a million. <bookmark mark='a'/> With one choice "
            f'the fullest bin holds about log n over log log n balls; the column beside it is that formula, which is '
            f'right only up to a factor that tends to one very slowly, so the measured loads are higher. <bookmark '
            f"mark='b'/> With two choices the fullest bin holds about log log n over log two, plus a constant. For a "
            f"million balls: ten against four. <bookmark mark='c'/> At a million, the one-choice loads approximately "
            f'follow a Poisson law, a fraction e to the minus one over k factorial of the bins holding k, with '
            f"{d['hist_one'][-1]}"
            f' unlucky bins holding '
            f"{len(d['hist_one']) - 1}"
            f'. With two choices nothing went above '
            f"{len(d['hist_two']) - 1}"
            f'. A tiny change in the rule, an exponential change in the result. This is the power of two choices, '
            f'from Azar, Broder, Karlin and Upfal in 1994.'
        )
        )
        ) as vo:
            self.play(FadeIn(head), FadeIn(VGroup(*tab.cells[0])), FadeIn(tab.rule), FadeIn(protocol))
            self.play(LaggedStart(*[FadeIn(VGroup(*r)) for r in tab.cells[1:]], lag_ratio=0.3))
            vo.wait_until("a")
            self.play(*[Indicate(tab.cells[r][1], color=DATA) for r in range(1, len(rows) + 1)])
            vo.wait_until("b")
            self.play(*[Indicate(tab.cells[r][3], color=YES) for r in range(1, len(rows) + 1)])
            vo.wait_until("c")
            self.play(LaggedStart(*[GrowFromEdge(b, DOWN) for b in bars], lag_ratio=0.05), FadeIn(names),
                      FadeIn(cap))
            self.play(LaggedStart(*[FadeIn(s) for s in side], lag_ratio=0.4))
        self.wait(0.3)
        self.clear_scene()

    def why(self):
        def bins(counts, mark=None):
            # bins with balls in them; those holding at least ``mark`` are lit
            g = VGroup()
            for n in counts:
                lit = mark is not None and n >= mark
                c = HEAD if lit else DATA
                cup = VMobject(stroke_color=c, stroke_width=6).set_points_as_corners([np.array(p) for p in ([-0.5, 1.5, 0], [-0.5, -1.2, 0], [0.5, -1.2, 0], [0.5, 1.5, 0])])
                g.add(VGroup(cup, *[Circle(radius=0.38, stroke_width=0, fill_color=c, fill_opacity=0.9).move_to([0, -0.78 + 0.79 * k, 0]) for k in range(n)]))
            return g.arrange(RIGHT, buff=0.3, aligned_edge=DOWN)
        with self.voiceover(
            (
            "Why? <bookmark mark='a'/> Let beta i be the number of bins holding at least i balls. <bookmark "
            "mark='b'/> A ball lands at height i plus one only if both its bins already hold at least i, <bookmark "
            "mark='c'/> with probability about beta i over n, squared. So each height's fraction is about the square"
            " of the one below. <bookmark mark='d'/> Squaring collapses fast: a quarter, a sixteenth, one in two "
            'hundred and fifty-six, one in sixty-five thousand, below one over n after about log log n steps. '
            "<bookmark mark='e'/> With one choice there is no squaring, only one over k factorial. <bookmark "
            "mark='f'/> With d choices the load is log log n over log d, so most of the gain is in the second "
            "choice. <bookmark mark='g'/> Load balancers use exactly this rule, and cuckoo hashing gives every key "
            'two homes.'
        )
        ) as vo:
            B.storyboard(self, vo, "abcdefg", [
                B.Panel(B.row(bins((1, 3, 1, 2, 1)), label("?", font_size=170, color=HEAD), buff=1.0), r"why do two choices help so much?", HEAD),
                B.Panel(bins((1, 3, 1, 2, 3, 2, 1), 2), r"$\beta_i$: the bins holding at least $i$ balls", WHITE),
                B.Panel(B.row(bins((3, 1, 3), 3), B.arrow(), label(r"both must be high", font_size=64, color=HEAD), buff=0.7), r"to land high, both its bins must be high", WHITE),
                B.Panel(pix.math(r"\frac{\beta_{i+1}}{n} \lesssim \left(\frac{\beta_i}{n}\right)^{2}", YES, 150), r"so each level is the square of the last", YES),
                B.Panel(B.row(*[x for t in (r"\frac14", r"\frac1{16}", r"\frac1{256}", r"\frac1{65536}") for x in (pix.math(t, LAM, 110), B.arrow())][:-1], buff=0.45), r"squaring collapses fast", LAM),
                B.Panel(B.row(B.named(pix.math(r"\frac{1}{k!}", DATA, 130), r"one choice", GREY_A, 48), B.named(pix.math(r"4^{-2^{k}}", YES, 130), r"two choices", GREY_A, 48), buff=2.0), r"with one choice there is no squaring", DATA),
                B.Panel(B.row(B.bars([(4.5, "", r"1", NO), (1.6, "", r"2", YES), (1.2, "", r"3", GREY_B), (1.0, "", r"4", GREY_B)], 1.4, 0.8)), r"most of the gain is the second choice (schematic)", HEAD),
                B.Panel(B.row(D.person(1.9), VGroup(B.arrow(1.6, GREY_C).rotate(0.4), B.arrow(1.6, YES).rotate(-0.4)).arrange(DOWN, buff=0.7), pix.over(D.server_rack(1.5, lit=1.0), D.server_rack(1.5, lit=0.2), buff=0.3), buff=0.6), r"load balancers do just this", GREY_A),
            ])
        self.clear_scene()
