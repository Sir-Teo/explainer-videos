from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

import numpy as np

from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs4.common import (BG, CLOCK, CODE, COST, CTRL, DATA, FUNC, HEAD, KIND_COLOR, LIMIT, NO, PART, WIRE, YES,
                                  axis_plot, load)

NAMES = {"ripple": r"ripple", "carry-skip": r"carry-skip", "carry-select": r"carry-select",
         "brent-kung": r"Brent--Kung", "sklansky": r"Sklansky", "kogge-stone": r"Kogge--Stone"}


def block(w, h, text, color=CTRL, font_size=22):
    b = RoundedRectangle(width=w, height=h, corner_radius=0.08, stroke_color=color, stroke_width=2.2, fill_color=BG,
                         fill_opacity=1)
    return VGroup(b, MathTex(text, font_size=font_size, color=color).move_to(b))


class Race(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.race()
        self.table()

    def way_in(self):
        with self.voiceover(
            "You can cross town on foot, by bus or by taxi. <bookmark mark='a'/> The walk is free, and it takes "
            "an hour. The taxi takes ten minutes, and it costs you. <bookmark mark='b'/> Nobody can say which is "
            "best until you tell them what a minute is worth. <bookmark mark='c'/> We now have six ways to add "
            "two numbers, and the currency is gates. What does a minute cost?"
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(B.row(D.person(2.2), B.pic('bus', 2.8), B.pic('taxi', 2.8), buff=0.9), r"three ways across town"),
                B.Panel(B.row(B.named(D.person(1.9), r'60 min', '#4CD98A', 60), B.named(B.pic('taxi', 2.8), r'10 min', '#FFD166', 60), buff=1.8), r"free and slow, or fast and dear"),
                B.Panel(B.row(B.pic('clock', 2.3), B.say_(r'$=$'), D.coin(1.0), B.say_(r'?', '#FFD166', 130), buff=0.6), r"what is a minute worth?"),
                B.Panel(B.row(pix.math('a + b', '#5AC8FA', 130), B.arrow(), B.say_(r'6 ways', '#FFD166', 120), buff=0.8), r"and the price is in gates"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(5, r"The adders, raced", r"Which adder is fastest, and what does it cost?", lit=(1962,), part=PART, said="Chapter five. The adders, raced.")



    # ------------------------------------------------------------------
    def race(self):
        self.ask(r"Which adder do real 64-bit processors use?", [r"ripple carry", r"a prefix tree", r"carry select"], 1,
                 say="Which of these adders is inside the processor you're watching on?",
                 reveal="A prefix tree, tuned to the length of its wires.")
        d = load("adders")
        rows = d["rows"]
        head = label(r"Measured: \ gate delays and gates, \ 4 to 64 bits", font_size=36).to_edge(UP, buff=0.3)
        ax = Axes(x_range=[2, 6, 1], y_range=[0, 130, 32], x_length=5.4, y_length=4.4, tips=False,
                  axis_config={"color": GREY_C, "font_size": 18},
                  y_axis_config={"include_numbers": True}).move_to(LEFT * 3.3 + DOWN * 0.5)
        xl = VGroup(*[MathTex(str(2 ** k), font_size=20, color=GREY_B).next_to(ax.c2p(k, 0), DOWN, buff=0.15)
                      for k in range(2, 7)])
        t1 = note(r"delay (gate delays) \ against bits \ (log scale)", font_size=20).next_to(ax, UP, buff=0.12)
        ax2 = Axes(x_range=[2, 6, 1], y_range=[0, 1200, 300], x_length=5.4, y_length=4.4, tips=False,
                   axis_config={"color": GREY_C, "font_size": 18},
                   y_axis_config={"include_numbers": True}).move_to(RIGHT * 3.4 + DOWN * 0.5)
        xl2 = VGroup(*[MathTex(str(2 ** k), font_size=20, color=GREY_B).next_to(ax2.c2p(k, 0), DOWN, buff=0.15)
                       for k in range(2, 7)])
        t2 = note(r"gates \ against bits \ (log scale)", font_size=20).next_to(ax2, UP, buff=0.12)
        curves, curves2, keys = VGroup(), VGroup(), VGroup()
        for kind in NAMES:
            rs = sorted([r for r in rows if r["kind"] == kind], key=lambda r: r["n"])
            xs = [np.log2(r["n"]) for r in rs]
            curves.add(axis_plot(xs, [r["settle"] for r in rs], ax, KIND_COLOR[kind]))
            curves2.add(axis_plot(xs, [r["gates"] for r in rs], ax2, KIND_COLOR[kind]))
            keys.add(label(NAMES[kind], font_size=22, color=KIND_COLOR[kind]))
        keys.arrange(RIGHT, buff=0.4).to_edge(DOWN, buff=0.25)
        with self.voiceover(
            "Now race them. Every adder here is a netlist from this series' hardware library, checked against Python's "
            "integers on every input at eight bits and on thousands of chosen inputs up to sixty-four, then timed gate "
            "by gate. <bookmark mark='a'/> On the left, delay against width. The ripple adder climbs in a straight "
            "line; carry-skip and carry-select bend like square roots; the three prefix adders barely rise, adding a "
            "couple of gate delays each time the width doubles. <bookmark mark='b'/> On the right, the bill. The ripple "
            "adder is cheapest, Kogge-Stone grows like n log n and costs more than three times as much at sixty-four "
            "bits, and carry-select pays for its duplicated work. Brent-Kung costs half again as much as the ripple, "
            "and is five times faster."
        ) as vo:
            self.play(FadeIn(head), Create(ax), FadeIn(xl), FadeIn(t1), FadeIn(keys))
            vo.wait_until("a")
            self.play(LaggedStart(*[Create(c) for c in curves], lag_ratio=0.2), run_time=3.0)
            vo.wait_until("b")
            self.play(Create(ax2), FadeIn(xl2), FadeIn(t2))
            self.play(LaggedStart(*[Create(c) for c in curves2], lag_ratio=0.2), run_time=3.0)
        self.wait(0.3)
        self.clear_scene()

    # ------------------------------------------------------------------
    def table(self):
        d = load("adders")
        r64 = {r["kind"]: r for r in d["rows"] if r["n"] == 64}
        with self.voiceover(
            "At sixty-four bits, the numbers side by side. <bookmark mark='a'/> The ripple adder: three hundred and "
            "twenty gates, a hundred and twenty-nine delays. Kogge-Stone: about a thousand gates, fifteen delays, "
            "almost nine times faster for three and a half times the gates. <bookmark mark='b'/> That trade, spending "
            "area to buy time, is the theme of every chapter on hardware in this series. Real processors make it every "
            "time: their adders are prefix trees, tuned to the length of their wires, and they add sixty-four bits in "
            "a fraction of a clock cycle. Pebble's arithmetic unit will use Kogge-Stone."
        ) as vo:
            B.storyboard(self, vo, "ab", [
                B.Panel(B.row(B.pic("curves_race", 2.8), buff=0), r"64-bit adders, side by side", HEAD),
                B.Panel(B.row(*[B.named(B.bars([(r64[a][k], str(r64[a][k]), n, c) for a, n, c in (('ripple', r"ripple", NO), ('kogge-stone', r"Kogge--Stone", YES))], 1.5, 1.3), t, GREY_A, 50) for k, t in (('gates', r"gates"), ('settle', r"delay"))], buff=1.8), r"more gates, far less waiting", HEAD),
                B.Panel(B.row(B.named(pix.grid([[1] * 6] * 4, on=COST, side=0.42), r"area", COST, 54), B.arrow(), B.named(B.pic("clock", 2.0), r"time", YES, 54), buff=1.0), r"spend space to buy time", HEAD),
            ])
        self.clear_scene()
