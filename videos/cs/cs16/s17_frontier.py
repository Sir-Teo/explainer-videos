from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

import numpy as np

from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs16.common import (CODE, COST, CTRL, DATA, FUNC, HEAD, LAM, NO, PART, YES, grid_table, load, mono,
                                   words)


class Frontier(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.smoothed()
        self.integers()
        self.finegrained()
        self.open()

    def way_in(self):
        with self.voiceover(
            "In 1954 Roger Bannister ran a mile in under four minutes. People had wondered whether anybody ever "
            "could. <bookmark mark='a'/> Since then the record has fallen again and again. <bookmark mark='b'/> "
            "There must be a limit, but no one can say where. <bookmark mark='c'/> For sorting, we found one. "
            "Where else can we do that, and where are we still guessing?"
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(B.row(D.sneaker(2.6), B.say_(r'$< 4$ min', '#FFD166', 110), buff=0.7), r"1954: under four minutes"),
                B.Panel(picture("trophy*3"), r"the record keeps falling"),
                B.Panel(B.row(B.pic('floor_line', 2.6), B.say_(r'?', '#FFFFFF', 150), buff=0.6), r"there is a limit, but where?"),
                B.Panel(B.row(B.say_(r'$n \log n$', '#4CD98A', 130), B.pic('seal', 2.0), buff=0.7), r"sorting: limit found"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(16, r"Frontier: \ beyond the worst case", r"What does an algorithm really cost?", lit=(2001,), extra=((2001, r"Spielman and Teng: \ smoothed analysis"),), part=PART, said="Chapter sixteen. Frontier: beyond the worst case.")

    def smoothed(self):
        self.ask(r"Add a little random noise to a worst-case input. \\ Does the worst case survive?", [r"yes",
                 r"usually not"], 1,
                 say="Take a worst-case input and add a little random noise. Does it stay a worst case?",
                 reveal="Usually not. That's smoothed analysis, and it explains why some exponential-worst-case algorithms "
                        "work in practice.")
        d = load("frontier")
        head = label(r"Smoothed analysis: \ a little noise", font_size=34).to_edge(UP, buff=0.3)
        rows = [r for r in d["rows"] if r["sigma"] > 0]
        ax = Axes(x_range=[-4.2, 0.2, 1], y_range=[4, 6.5, 0.5], x_length=6.0, y_length=3.8,
                  axis_config={"color": GREY_D, "include_numbers": False}).to_edge(LEFT, buff=0.8).shift(DOWN * 0.3)
        ax.y_axis.set_opacity(0)
        left_axis=Line(ax.c2p(-4.2,4),ax.c2p(-4.2,6.5),color=GREY_D,stroke_width=2)
        yt=VGroup(*[MathTex(rf"10^{{{v}}}",font_size=16,color=GREY_B).next_to(ax.c2p(-4.2,v),LEFT,buff=0.1) for v in (4,5,6)])
        pts = [ax.c2p(np.log10(r["sigma"]), np.log10(r["cmp"])) for r in rows]
        line = VMobject(color=YES, stroke_width=3).set_points_as_corners(pts)
        dots = VGroup(*[Dot(p, radius=0.06, color=YES) for p in pts])
        worst = DashedLine(ax.c2p(-4.2, np.log10(d["worst"])), ax.c2p(0.2, np.log10(d["worst"])), color=NO,
                           stroke_width=2)
        avg = DashedLine(ax.c2p(-4.2, np.log10(d["average"])), ax.c2p(0.2, np.log10(d["average"])), color=DATA,
                         stroke_width=2)
        wl = label(r"worst case: \ sorted input", font_size=17, color=NO).next_to(worst, UP, buff=0.05).align_to(
            worst, LEFT)
        al = label(r"average: \ random input", font_size=17, color=DATA).next_to(avg, DOWN, buff=0.05).align_to(
            avg, LEFT)
        xt = VGroup(*[label(t, font_size=15, color=GREY_B).next_to(ax.c2p(v, 4), DOWN, buff=0.1)
                      for v, t in ((-4, r"$10^{-4}$"), (-3, r"$10^{-3}$"), (-2, r"$10^{-2}$"), (-1, r"$10^{-1}$"),
                                   (0, r"1"))])
        xl = label(r"noise added to each sorted key, \ $\sigma$", font_size=17, color=GREY_B).next_to(xt, DOWN,
                                                                                                    buff=0.1)
        yl = label(rf"comparisons, \ first-element pivot, \ $n = {words(d['n'])}$, \ log scale", font_size=17,
                   color=GREY_B).next_to(ax, UP, buff=0.1).align_to(ax, LEFT)
        def two(a, b, size, col):
            return VGroup(label(a, font_size=size, color=col), label(b, font_size=size, color=col)).arrange(
                DOWN, aligned_edge=LEFT, buff=0.07)
        side = VGroup(
            two(r"sorted keys plus independent Gaussian noise", r"10 trials per noise level; one input family", 21, GREY_A),
            two(r"\textbf{smoothed analysis} \ (Spielman and Teng, \ 2001):", r"worst input, then expected perturbation cost",
                21, YES),
            two(r"a landmark application: simplex", r"within its theorem's perturbation model", 21,
                GREY_A),
            label(r"G\"odel Prize, \ 2008", font_size=19, color=GREY_B),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.25)
        if side.width > 5.6:
            side.scale_to_fit_width(5.6)
        side.to_edge(RIGHT, buff=0.4)
        with self.voiceover(
            (
            
            "The worst case can be awful, and yet we hardly ever meet it. Why? <bookmark mark='a'/> Take the "
            "worst list for a simple quicksort, which is a sorted one. Now jog every number a little, at random. "
            "<bookmark mark='b'/> With very little shaking, it's still bad. With a bit more, the trouble melts "
            "away, down to what a shuffled list would cost. That's for this one kind of list. <bookmark "
            "mark='c'/> Daniel Spielman and Shang-Hua Teng turned the idea into a theory. They let an enemy "
            "choose the input, and then shake it. If the average is good whatever the enemy chose, the bad cases "
            "are needles, and real life seldom hits them. They first used it to explain why a famous method "
            "called simplex is so quick."
        )
        ) as vo:
            self.play(FadeIn(head), Create(ax),Create(left_axis),FadeIn(yt), FadeIn(xt), FadeIn(xl), FadeIn(yl))
            vo.wait_until("a")
            self.play(Create(worst), FadeIn(wl), Create(avg), FadeIn(al), FadeIn(side[0]))
            vo.wait_until("b")
            self.play(Create(line), FadeIn(dots), run_time=2)
            vo.wait_until("c")
            self.play(FadeIn(side[1:]))
        self.wait(0.3)
        self.clear_scene()

    def integers(self):
        head=label(r"Selected historical integer-sorting bounds",font_size=33).to_edge(UP,buff=0.3)
        rows=[
            [r"comparison model",r"$\Theta(n\log n)$",r"distinct keys; worst case"],
            [r"van Emde Boas (1975)",r"$O(n\log\log U)$",r"universe below $U$; structure/space assumptions"],
            [r"fusion trees (1990)",r"$O(n\log n/\log\log n)$",r"word operations beyond comparisons"],
            [r"Andersson et al. (1995)",r"$O(n\log\log n)$",r"deterministic; arbitrary $w\ge\log n$"],
            [r"Andersson et al. (1995)",r"$O(n)$ expected",r"randomized; $w\ge(\log n)^{2+\varepsilon}$"],
            [r"Han and Thorup (2002)",r"$O(n\sqrt{\log\log n})$",r"expected time; specified word-RAM"],
            [r"Belazzougui et al. (2014)",r"$O(n)$ expected",r"$w=\Omega(\log^2 n\log\log n)$"],
            [r"research direction",r"remove restrictions",r"fix operations, word widths and randomness"],
        ]
        tab=grid_table([r"result",r"time",r"conditions matter"],rows,widths=[4.3,3.5,5.3],row_h=0.49,font_size=18,mono_cols=(),colors=[[WHITE,WHITE,GREY_B]]*7+[[HEAD,HEAD,HEAD]]).next_to(head,DOWN,buff=0.45)
        note=VGroup(label(r"selected historical bounds; consult each paper's precise instruction and space model",font_size=18,color=GREY_B),
                    label(r"fixed 32-bit radix sorting does not settle every growing-word-width model",font_size=19,color=HEAD)).arrange(DOWN,buff=0.15).to_edge(DOWN,buff=0.35)
        with self.voiceover(
            "Back to the question we left open: how fast can you sort whole numbers, if they may get longer as "
            "the list does? <bookmark mark='a'/> The table has some milestones. Each one has small print: how "
            "long the numbers are, and whether the method uses luck. Our four-pass sort only works for numbers of "
            "a fixed length. <bookmark mark='b'/> Some of these methods are truly linear, but only when the "
            "numbers are long enough. Is there one that's always linear? These results don't say.") as vo:
            self.play(FadeIn(head))
            vo.wait_until("a")
            self.play(FadeIn(tab.rule),*[FadeIn(c) for c in tab.cells[0]],LaggedStart(*[FadeIn(VGroup(*r)) for r in tab.cells[1:-1]],lag_ratio=0.12),run_time=1.8)
            vo.wait_until("b")
            self.play(FadeIn(VGroup(*tab.cells[-1])),FadeIn(note))
        self.wait(0.3);self.clear_scene()

    def finegrained(self):
        head = label(r"Fine-grained complexity", font_size=34).to_edge(UP, buff=0.3)
        rows = [[r"SETH: \ $k$-SAT needs $2^{(1 - o(1)) n}$ as $k$ grows", r"edit distance: "
                 r"\ no $n^{2 - \varepsilon}$ \ (Backurs and Indyk, \ 2015)"],
                [r"3SUM: \ no $n^{2 - \varepsilon}$ algorithm", r"many problems in computational geometry"],
                [r"weighted APSP: no $n^{3-\varepsilon}$ in the specified model", r"specific graph-problem versions, \ "
                 r"linked by exponent-sensitive reductions"]]
        tab = grid_table([r"if this conjecture holds", r"then these cannot be done faster"], rows, widths=[5.8, 6.6],
                         row_h=0.7, font_size=18, mono_cols=()).next_to(head, DOWN, buff=0.6)
        pts = VGroup(
            label(r"not ``polynomial or not'', \ but ``which polynomial'': \ reductions that preserve exponents",
                  font_size=21, color=GREY_A),
            label(r"conditional evidence for edit distance; \ not an unconditional quadratic lower bound", font_size=21, color=YES),
        ).arrange(DOWN, buff=0.15).to_edge(DOWN, buff=0.5)
        with self.voiceover(
            (
            
            
            "For many problems the best known method takes about n squared steps. Could it be far fewer? "
            "<bookmark mark='a'/> Nobody can prove that it can't. But people have found links: if this one could "
            "be done faster, so could a famous one that hardly anybody expects to. <bookmark mark='b'/> In 2015 "
            "Arturs Backurs and Piotr Indyk did it for comparing two texts letter by letter, the edit distance. A "
            "much faster way would break a well-known belief about SAT puzzles. It's strong evidence, and still "
            "not a proof. <bookmark mark='c'/> This is called fine-grained complexity."
        )
        ) as vo:
            self.play(FadeIn(head))
            vo.wait_until("a")
            self.play(FadeIn(tab))
            vo.wait_until("b")
            self.play(FadeIn(pts[1]))
            vo.wait_until("c")
            self.play(FadeIn(pts[0]))
        self.wait(0.3)
        self.clear_scene()

    def open(self):
        with self.voiceover(
            (
            
            "So what's still open? <bookmark mark='a'/> Sorting whole numbers, for every length. Is linear always "
            "possible? <bookmark mark='b'/> The exact fewest comparisons. We know it for small lists, and beyond "
            "that only roughly. <bookmark mark='c'/> Which of those beliefs about hard problems follow from "
            "which? <bookmark mark='d'/> And a theory that could look at your real data, and tell you beforehand "
            "how long it will take. <bookmark mark='e'/> The starred problem takes the first one. Fix the rules "
            "of the machine, see what's already known under those rules, and go one step beyond."
        )
        ) as vo:
            B.storyboard(self, vo, "abcde", [
                B.Panel(B.row(B.pic("light_bulb", 2.8), label("?", font_size=180, color=HEAD), buff=0.7), r"open questions", HEAD),
                B.Panel(B.row(pix.bits("10110", size=80), B.arrow(), label(r"$O(n)\,?$", font_size=130, color=DATA), buff=0.8), r"how fast can integers be sorted?", GREY_A),
                B.Panel(B.row(*[B.named(B.say_(b, c, 120), a, GREY_A, 48) for a, b, c in ((r"$n = 5$", "7", YES), (r"$n = 12$", "30", YES), (r"$n$ large", "?", HEAD))], buff=1.5), r"the exact fewest comparisons", GREY_A),
                B.Panel(B.row(pix.box("A", DATA, 80, w=1.5, h=1.5), B.arrow(), pix.box("B", LAM, 80, w=1.5, h=1.5), label("?", font_size=150, color=HEAD), buff=0.6), r"which hardness conjectures imply each other?", GREY_A),
                B.Panel(B.row(B.pic("hist", 2.4), B.arrow(), B.pic("clock", 2.2), buff=0.9), r"a theory that predicts real running times", GREY_A),
                B.Panel(B.row(pix.bits("10110", size=80), B.pic("clipboard", 2.4), buff=1.1), r"the research problem: sorting integers, rules first", LAM),
            ])
        self.clear_scene()
