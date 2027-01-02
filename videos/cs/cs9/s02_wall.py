from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

import numpy as np

from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs9.common import (BG, CODE, COST, CTRL, DATA, FUNC, HEAD, HIST, INF, NO, PART, REFERENCE_GHZ, YES, fmt, load)


class Wall(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.gap()
        self.ratio()
        self.pyramid()

    def way_in(self):
        with self.voiceover(
            "A cook learns to chop an onion in ten seconds. With practice it takes five, then one. <bookmark "
            "mark='a'/> But the onions are kept in a shop down the road, and the walk is as long as ever. "
            "<bookmark mark='b'/> So the faster the hands get, the more of the day is spent walking. <bookmark "
            "mark='c'/> Something very like that happened to computers."
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(B.row(B.pic('snip', 2.4), B.say_(r'10 s, \ 5 s, \ 1 s', '#4CD98A', 110), buff=0.9), r"the hands get faster"),
                B.Panel(picture("house > shop"), r"the walk stays the same"),
                B.Panel(picture("hourglass"), r"most of the day goes on walking"),
                B.Panel(D.chip(2.6), r"fast hands, far away food"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(1, r"The memory wall", r"Why is memory so far away?", lit=(1995,), extra=((1995, r"Wulf and McKee"),), part=PART, said="Chapter one. The memory wall.")

    # ------------------------------------------------------------------
    def gap(self):
        head = label(r"Processors against DRAM, \ 1980 to 2005", font_size=36).to_edge(UP, buff=0.35)
        ax = Axes(x_range=[1980, 2006, 5], y_range=[0, 4.2, 1], x_length=9.5, y_length=4.4, tips=False,
                  axis_config={"color": GREY_C, "font_size": 18}).move_to(DOWN * 0.3 + LEFT * 0.8)
        ax.x_axis.add_numbers(list(range(1980, 2006, 5)), font_size=16, group_with_commas=False)
        yl = VGroup(*[label(t, font_size=16, color=GREY_B).next_to(ax.c2p(1980, e), LEFT, buff=0.1)
                      for e, t in ((0, "1"), (1, "10"), (2, "100"), (3, "1,000"), (4, "10,000"))])
        cap = note(r"improvement since 1980 \ (log scale; \ growth rates as Hennessy and Patterson give them)",
                   font_size=18).next_to(ax, UP, buff=0.1).align_to(ax, LEFT)

        def grow(rates):
            xs, ys, v = [], [], 0.0
            for yr in range(1980, 2006):
                xs.append(yr)
                ys.append(v)
                r = next(r for (a, b), r in rates.items() if a <= yr < b)
                v += np.log10(r)
            return VMobject(stroke_width=4).set_points_as_corners([ax.c2p(x, y) for x, y in zip(xs, ys)])

        cpu = grow({(1980, 1986): 1.25, (1986, 2006): 1.52}).set_color(DATA)
        mem = grow({(1980, 2006): 1.07}).set_color(NO)
        lc = label(r"processor performance: \ +25\%, \ then +52\% a year", font_size=20, color=DATA).next_to(
            ax.c2p(1994, 2.6), LEFT, buff=0.1)
        lm = label("DRAM latency improvement: \\ 7\\% per year", font_size=20, color=NO).next_to(ax.c2p(1996, 0.47), DOWN,
                                                                                      buff=0.2)
        gap = DoubleArrow(ax.c2p(2004, 0.75), ax.c2p(2004, 3.75), color=HEAD, buff=0.05, stroke_width=3)
        gl = label(r"the gap", font_size=22, color=HEAD).next_to(gap, RIGHT, buff=0.1)
        quote = label(r"Wulf and McKee, \ 1995: \ ``Hitting the memory wall: \ implications of the obvious''",
                      font_size=22, color=HIST).to_edge(DOWN, buff=0.25)
        with self.voiceover(
            "Here are two curves, starting level in 1980. <bookmark mark='a'/> The blue one is the processor. For "
            "two decades it raced ahead, as clocks sped up and chips learned to do several things at once. "
            "<bookmark mark='b'/> The red one is memory. It got quicker too, but slowly. Up means a shorter wait. "
            "<bookmark mark='c'/> Two different rates of growth, compounded year after year, pull apart. How wide "
            "the gap is depends on which years and which programs you choose. <bookmark mark='d'/> In 1995 Wulf "
            "and McKee saw where this led: more and more of a program's time would go on waiting for memory. They "
            "called it the memory wall."
        ) as vo:
            self.play(FadeIn(head), Create(ax), FadeIn(yl), FadeIn(cap))
            self.play(Create(cpu), FadeIn(lc), run_time=2.0)
            vo.wait_until("a")
            vo.wait_until("b")
            self.play(Create(mem), FadeIn(lm), run_time=2.0)
            vo.wait_until("c")
            self.play(GrowFromCenter(gap), FadeIn(gl))
            vo.wait_until("d")
            self.play(FadeIn(quote))
        self.wait(0.3)
        self.clear_scene()

    # ------------------------------------------------------------------
    def ratio(self):
        self.ask(r"A read that misses every cache, \\ against an add. \\ How many times longer?",
                 [r"about twice", r"about ten times", r"hundreds of times"], 2,
                 say="A memory read that misses every cache, against an add. How many times longer does it take?",
                 reveal="Hundreds of cycles. That gap is the memory wall.")
        with self.voiceover(
            "Is a hundred nanoseconds long? It depends how fast your clock ticks. <bookmark mark='a'/> We "
            "measured the waits on this computer by hopping around memory at random. Each is the time a program "
            "actually feels, not the speed of one chip. <bookmark mark='b'/> Multiply the wait by the clock rate, "
            "and you get cycles: how many ticks the core could have used for something else. <bookmark mark='c'/> "
            "So the same wait costs a faster core more ticks. <bookmark mark='d'/> Caches hide part of it, and so "
            "does doing other work meanwhile. That's why a single ratio, like a hundred to one, can't tell you "
            "how fast a program will run."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.then(B.pair(B.pic("clock")), B.pair(D.chip(1.6))), r"nanoseconds mean nothing without a clock"),
                B.Panel(B.pair(B.pic("random_walk"), B.pic("clock"), h=2.6, w=3.6, buff=0.7), r"measured here, by a random walk"),
                B.Panel(B.pair(pix.math(r"\text{ns} \times \text{GHz}"), B.say_(r"$=$", "#4CD98A"), B.say_(r"$\text{cycles}$", "#4CD98A"), h=2.2, w=3.0, buff=0.6), r"time, in the core's own beats"),
                B.Panel(B.then(B.pair(D.chip(1.6)), B.pair(B.pic("hourglass"))), r"a faster core waits more beats"),
                B.Panel(B.pair(pix.over(*[pix.box(" ", "#5BA8FF", 20, 2.2, 0.55) for _ in range(4)], buff=0.12), B.crossed(B.say_(r"$100\times$", "#FF9F43")), h=2.6, w=3.6, buff=0.7), r"caches hide part of it"),
            ])
        self.clear_scene()

    # ------------------------------------------------------------------
    def pyramid(self):
        self.wrong_idea(r"A bigger cache is always a faster cache", r"Bigger is slower to search. \\ A hierarchy wins",
                        narration="If caches help, why not make one enormous cache?",
                        right_narration="Because a bigger memory is slower to search. A small fast level, backed by bigger "
                                        "slower ones, beats any single cache.")
        self.clear_scene()
        head = label(r"The hierarchy: \ small and fast, \ big and cheap", font_size=36).to_edge(UP, buff=0.35)
        levels = [(r"registers", r"about 1 KiB", r"in the core", YES, 1.6),
                  (r"L1 \ / \ L2 caches", r"32 KiB \ / \ 1 MiB per core", r"SRAM on the chip", YES, 3.0),
                  (r"L3", r"tens of MiB, \ shared", r"SRAM on the chip", DATA, 4.4),
                  (r"DRAM", "GiB to TiB \\ (examples)", "capacity, placement and product vary", CTRL, 5.8),
                  (r"SSD", r"terabytes", "nonvolatile flash storage", INF, 7.2),
                  (r"disk", r"tens of terabytes", "magnetic storage; workload matters", NO, 8.6)]
        g = VGroup()
        for k, (name, size, cost, col, w) in enumerate(levels):
            r = Rectangle(width=w, height=0.62, stroke_color=col, stroke_width=2, fill_color=col, fill_opacity=0.18)
            t = label(name, font_size=22, color=WHITE).move_to(r)
            g.add(VGroup(r, t))
        g.arrange(DOWN, buff=0.06).move_to(LEFT * 1.6 + DOWN * 0.2)
        sides = VGroup()
        for (name, size, cost, col, w), row in zip(levels, g):
            side = label(rf"{size} \quad {cost}", font_size=19, color=col)
            available = 6.6 - row.get_right()[0] - 0.3
            if side.width > available:
                side.scale_to_fit_width(available)
            sides.add(side.next_to(row, RIGHT, buff=0.3))
        arrow = Arrow(g.get_corner(UL) + LEFT * 0.25, g.get_corner(DL) + LEFT * 0.25,
                      color=GREY_B, stroke_width=3)
        al = label(r"slower, \\ bigger, \\ cheaper", font_size=18, color=GREY_B).next_to(arrow, LEFT, buff=0.06)
        if al.get_left()[0] < -6.8:
            al.shift(RIGHT * (-6.8 - al.get_left()[0]))
        cap = note("illustrative capacities and technologies; \\ costs vary", font_size=18).to_edge(DOWN, buff=0.2)
        with self.voiceover(
            "No single memory is fast, big and cheap at once. So computers use several kinds, stacked up. "
            "<bookmark mark='a'/> At the top are a few registers, inside the core. Below them are the caches, "
            "usually built from a cell of six transistors called SRAM. It's quick, but it takes up room. "
            "<bookmark mark='b'/> Main memory, DRAM, usually needs just one transistor and one tiny capacitor for "
            "each bit, so you can have far more of it. Below that come flash drives and disks, which keep their "
            "contents when the power goes off. <bookmark mark='c'/> As you go down, things get slower, bigger and "
            "cheaper per byte. The goal is simple: keep what you need now near the top."
        ) as vo:
            self.play(FadeIn(head))
            self.play(LaggedStart(*[FadeIn(VGroup(r, sd)) for r, sd in zip(g[:3], sides[:3])], lag_ratio=0.3))
            vo.wait_until("a")
            vo.wait_until("b")
            self.play(LaggedStart(*[FadeIn(VGroup(r, sd)) for r, sd in zip(g[3:], sides[3:])], lag_ratio=0.3))
            vo.wait_until("c")
            self.play(GrowArrow(arrow), FadeIn(al), FadeIn(cap))
        self.wait(0.3)
        self.clear_scene()
