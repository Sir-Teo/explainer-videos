from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

import numpy as np

from explainer.cs import *  # noqa: F403
from videos.cs.cs16.common import (CODE, COST, CTRL, DATA, FUNC, HEAD, LAM, NO, PART, YES, big, load, mono, words)


class Hook(WatchScene):
    def construct(self):
        self.ledger()
        self.quadratic()
        self.preview()
        self.title(PART)

    def ledger(self):
        d = load("hook")
        led = d["ledger"]
        head = label(r"Seven rows of better machines", font_size=36).to_edge(UP, buff=0.35)
        rows = led + [{"part": 16, "label": r"sort, then count"}, {"part": 17, "label": r"a hash table"}]
        tab = ledger_table(rows, shown=len(led), font_size=21, row_h=0.42, label_width=4.8).move_to(DOWN * 0.3)
        best = min(r["seconds"] for r in led)
        cap = label(rf"the best so far: \ {human_time(best)} \ (four cores, \ Part 10)", font_size=23,
                    color=COST).to_edge(DOWN, buff=0.4)
        with self.voiceover(
            (
            "This ledger prices the same word-counting task on thirty novels. <bookmark mark='a'/> Act Two "
            "improved the machine: pipeline, out-of-order execution, caches and four cores. Act Three added a "
            "compiler, a type system and a runtime. These rows combine measured small runs with the stated corpus "
            "projections. <bookmark mark='b'/> The best projected time so far is about twelve seconds on four "
            "cores. The search algorithm is still the same. Act Four asks how much changing that algorithm can "
            "buy."
        )
        ) as vo:
            self.play(FadeIn(head), FadeIn(tab.axis),
                      LaggedStart(*[FadeIn(r) for r in tab.rows], lag_ratio=0.10), run_time=1.6)
            vo.wait_until("a")
            self.play(Indicate(tab.rows[-1], color=COST))
            vo.wait_until("b")
            self.play(FadeIn(cap))
        self.wait(0.3)
        self.clear_scene()

    def quadratic(self):
        d = load("hook")
        g = d["growth"]
        head = label(r"Repeated vocabulary scans can be quadratic", font_size=36).to_edge(UP, buff=0.35)
        xs = [np.log10(r["bytes"]) for r in g]
        ys = [np.log10(r["per_byte"]) for r in g]
        ax = Axes(x_range=[3.8, 7.6, 1], y_range=[1.5, 4.0, 0.5], x_length=7.0, y_length=4.0,
                  axis_config={"color": GREY_D, "include_numbers": False}).move_to(LEFT * 2.2 + DOWN * 0.4)
        pts = [ax.c2p(x, y) for x, y in zip(xs, ys)]
        line = VMobject(color=NO, stroke_width=3).set_points_as_corners(pts)
        dots = VGroup(*[Dot(p, radius=0.06, color=NO) for p in pts])
        xt = VGroup(*[label(t, font_size=16, color=GREY_B).next_to(ax.c2p(v, 1.5), DOWN, buff=0.1)
                      for v, t in ((4, r"10 kB"), (5, r"100 kB"), (6, r"1 MB"), (7, r"10 MB"))])
        yt = VGroup(*[label(t, font_size=16, color=GREY_B).next_to(ax.c2p(3.8, v), LEFT, buff=0.1)
                      for v, t in ((2, r"100"), (3, r"1,000"), (4, r"10,000"))])
        xl = label(r"text so far", font_size=18, color=GREY_B).next_to(xt, DOWN, buff=0.15)
        yl = label(r"cycles per byte", font_size=18, color=GREY_B).next_to(ax, UP, buff=0.1).align_to(ax, LEFT)
        last = g[-1]
        side = VGroup(
            label(r"each new word is looked for in the list of words seen so far", font_size=21, color=GREY_A),
            label(rf"all thirty novels: \ {words(last['words'])} words, \ {words(last['distinct'])} distinct",
                  font_size=21, color=GREY_A),
            label(r"the cost per byte keeps growing: \ the work grows faster than the text", font_size=21,
                  color=NO),
            label(r"fixed-factor hardware speedups preserve this model's growth", font_size=21,
                  color=HEAD),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.22).to_edge(RIGHT, buff=0.35)
        if side.width > 5.2:
            side.scale_to_fit_width(5.2)
        with self.voiceover(
            (
            "Here is the search algorithm's growing cost. <bookmark mark='a'/> Version zero keeps distinct words "
            "in a list and searches it for each occurrence. <bookmark mark='b'/> The modeled cycles per byte rise "
            "across these corpus prefixes. The work depends on both the number of occurrences and the vocabulary: "
            "with many distinct words, repeated full scans can take quadratic work. <bookmark mark='c'/> Faster hardware "
            "changes the constant. A different data structure or algorithm can change how the work grows."
        )
        ) as vo:
            self.play(FadeIn(head), Create(ax), FadeIn(xt), FadeIn(yt), FadeIn(xl), FadeIn(yl))
            vo.wait_until("a")
            self.play(FadeIn(side[:2]))
            vo.wait_until("b")
            self.play(Create(line), FadeIn(dots), FadeIn(side[2]), run_time=2.5)
            vo.wait_until("c")
            self.play(FadeIn(side[3]))
        self.wait(0.3)
        self.clear_scene()

    def preview(self):
        def bars(v, colors=None, w=0.55, h=0.38, gap=0.12):
            # a row of numbers as columns, standing on one line
            return VGroup(*[Rectangle(width=w, height=h * x, stroke_width=0, fill_color=(colors or {}).get(k, DATA), fill_opacity=0.9) for k, x in enumerate(v)]).arrange(RIGHT, buff=gap, aligned_edge=DOWN)
        with self.voiceover(
            "Here is where we are going. <bookmark mark='a'/> How to count the steps of an algorithm, and which "
            "steps to count. <bookmark mark='b'/> Recursion trees, and the master theorem that adds them up. "
            "<bookmark mark='c'/> A proof that no algorithm that sorts by comparing can beat n log n, a bound that "
            "comes from information. <bookmark mark='d'/> Quicksort's average cost, two n natural log n, derived "
            "from one clever observation, and a measurement of how rarely it strays from it. <bookmark mark='e'/> "
            "And the Job, sorted instead of searched: ledger row seven."
        ) as vo:
            B.storyboard(self, vo, "abcde", [
                B.Panel(B.row(bars((4, 7, 1, 8, 3, 6, 2, 5)), B.arrow(), bars(range(1, 9), {k: YES for k in range(8)}), buff=0.8), r"what does it cost to sort?", HEAD),
                B.Panel(B.row(pix.cells((7, 3, 5), color=DATA, lit=(0, 1), side=1.4, size=64), B.arrow(), label(r"$+1$", font_size=130, color=DATA), buff=0.8), r"count the steps, once you choose which", DATA),
                B.Panel(pix.tree(("$n$", (r"$\frac n2$", r"$\frac n4$", r"$\frac n4$"), (r"$\frac n2$", r"$\frac n4$", r"$\frac n4$")), dx=1.8, dy=1.35, color=LAM, r=0.5, size=48), r"trees of work, and the theorem that adds them up", LAM),
                B.Panel(B.row(B.crossed(pix.math(r"n", GREY_B, 150)), pix.math(r"n \log_2 n", YES, 170), buff=1.2), r"why no comparison sort can beat this", YES),
                B.Panel(pix.math(r"2n \ln n", CTRL, 230), r"quicksort's average, and how rarely it strays", CTRL),
                B.Panel(B.row(D.bookshelf(3.0), B.arrow(), pix.over(*[label(t, font_size=56, color=COST) for t in (r"a", r"abandon", r"abbey")], buff=0.25, align=LEFT), buff=0.9), r"the Job, sorted: ledger row 7", COST),
            ])
        self.clear_scene()

