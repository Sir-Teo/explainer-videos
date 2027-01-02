from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

import numpy as np

from explainer.ai.viz import grow_type
from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs10.common import (BG, CLOCK, CODE, CORE_COLORS, COST, CTRL, DATA, FUNC, HEAD, NO, PART, YES,
                                   core_box, load)

SERIES = [("transistors", r"transistors \ (thousands)", DATA), ("specint", r"single-thread performance", YES),
          ("frequency", r"clock \ (MHz)", NO), ("watts", r"power \ (watts)", CTRL), ("cores", r"cores", FUNC)]


def trend_axes(x_length=10.5, y_length=4.6):
    ax = Axes(x_range=[1970, 2022, 10], y_range=[0, 7.4, 1], x_length=x_length, y_length=y_length, tips=False,
              axis_config={"color": GREY_C, "font_size": 16})
    xt = VGroup(*[label(str(y), font_size=16, color=GREY_B).next_to(ax.c2p(y, 0), DOWN, buff=0.12)
                  for y in range(1970, 2021, 10)])
    yt = VGroup(*[label(rf"$10^{{{k}}}$", font_size=16, color=GREY_B).next_to(ax.c2p(1970, k), LEFT, buff=0.12)
                  for k in range(0, 8)])
    grow_type(list(xt), list(yt), None, None, x_length, 16, 17)
    return ax, xt, yt


def trend_dots(ax, pts, color, r=0.035):
    return VGroup(*[Dot(ax.c2p(x, np.log10(max(y, 1))), radius=r, color=color, fill_opacity=0.85) for x, y in pts])


class Hook(WatchScene):
    def construct(self):
        self.knees()
        self.trends()
        self.title(PART)

    def knees(self):
        with self.voiceover(
            "In October 2004, in front of thousands of people from the computer business, the head of Intel got "
            "down on his knees. He was joking, more or less. <bookmark mark='a'/> He was asking to be forgiven. "
            "Intel had promised a chip that ran at four gigahertz, and it had just cancelled it. <bookmark "
            "mark='b'/> For thirty years the cure for a slow program had been to wait for next year's chip. "
            "<bookmark mark='c'/> Then the clock stopped climbing. What had gone wrong, and how have computers "
            "kept getting better since?"
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(picture("p1 > p10"), r"Intel's chief, on his knees"),
                B.Panel(B.row(B.crossed(D.chip(2.6)), B.say_(r'4 GHz', '#FF7A7A', 130), buff=0.9), r"promised, then cancelled"),
                B.Panel(picture("calendar > chip > rocket"), r"wait a year, and it runs faster"),
                B.Panel(picture("plateau"), r"then the clock stopped"),
            ])
        self.clear_scene()

    # ------------------------------------------------------------------
    def trends(self):
        tr = load("trends")
        head = label(r"Fifty years of microprocessors", font_size=36).to_edge(UP, buff=0.3)
        ax, xt, yt = trend_axes()
        ax.shift(DOWN * 0.35)
        xt.shift(DOWN * 0.35)
        yt.shift(DOWN * 0.35)
        dots = {k: trend_dots(ax, tr["series"][k], c) for k, _, c in SERIES}
        legend = VGroup(*[VGroup(Dot(radius=0.06, color=c), label(t, font_size=17, color=c)).arrange(RIGHT, buff=0.1)
                          for _, t, c in SERIES]).arrange(RIGHT, buff=0.35).next_to(head, DOWN, buff=0.2)
        src = note(r"data: \ Karl Rupp's compilation \ (CC BY 4.0), \ after Horowitz, \ Labonte, \ Shacham, \ "
                   r"Olukotun, \ Hammond and Batten", font_size=15).to_edge(DOWN, buff=0.12)
        x05 = ax.c2p(2005, 0)[0]
        mark = DashedLine([x05, ax.c2p(0, 0)[1], 0], [x05, ax.c2p(0, 7.2)[1], 0], color=HEAD, stroke_width=2)
        mlab = label(r"2005", font_size=20, color=HEAD).next_to(mark, UP, buff=0.05)
        g = tr["clock_growth"]
        rate = label(rf"clock: \ +{100 * g['1985-2004']:.0f}\% a year to 2004, \ then {100 * g['2006-2021']:+.1f}\%",
                     font_size=22, color=NO).move_to(ax.c2p(1990, 6.6))
        with self.voiceover(
            (
            "Here are fifty years of microprocessors, each dot one chip, on a logarithmic scale. <bookmark "
            "mark='a'/> Across this historical sample, transistor counts rise roughly exponentially. Moore "
            "described a manufacturing trend, not a physical law or a promise for every chip. <bookmark "
            "mark='b'/> The speed of a single thread followed it for thirty years. <bookmark mark='c'/> So did "
            "the clock: from under a megahertz to over three gigahertz, roughly a third faster per year in the "
            "fitted 1985 to 2004 sample. <bookmark mark='d'/> And power rose with them, to about a hundred watts. "
            "<bookmark mark='e'/> Then, around 2005, three of the curves bent. Clock growth slowed sharply in the "
            "later sample. Power budgets constrained further scaling, while single-thread performance continued "
            "improving more slowly. <bookmark mark='f'/> And a new curve appeared: the number of cores. The "
            "transistors kept coming, and designers increasingly spent them on more cores, larger caches and "
            "specialized units."
        )
        ) as vo:
            self.play(FadeIn(head), Create(ax), FadeIn(xt), FadeIn(yt), FadeIn(src))
            for mk, (k, _, c) in zip("abcd", SERIES[:4]):
                vo.wait_until(mk)
                self.play(FadeIn(legend[[s[0] for s in SERIES].index(k)]),
                          LaggedStart(*[FadeIn(d) for d in dots[k]], lag_ratio=0.01), run_time=1.5)
            vo.wait_until("e")
            self.play(Create(mark), FadeIn(mlab))
            self.play(FadeIn(rate))
            vo.wait_until("f")
            self.play(FadeIn(legend[4]), LaggedStart(*[FadeIn(d) for d in dots["cores"]], lag_ratio=0.02),
                      run_time=1.5)
        self.wait(0.3)
        self.clear_scene()
