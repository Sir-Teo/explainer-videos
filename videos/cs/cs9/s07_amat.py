from __future__ import annotations

import numpy as np

from explainer import storyboard as B
from explainer.boards import picture
from explainer.industry import draw as D
from explainer.cs import *  # noqa: F403
from videos.cs.cs9.common import (BG, CODE, COST, CTRL, DATA, FUNC, HEAD, HIST, INF, NO, PART, YES, fmt, load)


class Amat(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.formula()
        self.levels()

    def way_in(self):
        with self.voiceover(
            "Nineteen mornings out of twenty, your keys are on the hook, and leaving the house takes a minute. "
            "<bookmark mark='a'/> On the twentieth, they aren't, and you hunt for an extra hour. <bookmark "
            "mark='b'/> Average it out, and every morning costs four minutes. One bad morning in twenty has made "
            "the usual one four times as long."
        ) as vo:
            B.storyboard(self, vo, "ab", [
                B.Panel(B.row(D.house_key(2.4), B.arrow(), B.say_(r'1 min', '#4CD98A', 120), buff=0.7), r"nineteen mornings in twenty"),
                B.Panel(B.row(D.magnifier(2.4), B.arrow(), B.say_(r'$+60$ min', '#FF7A7A', 120), buff=0.7), r"the twentieth"),
                B.Panel(B.row(B.say_(r'$1 + 60/20 = 4$ min', '#FFD166', 120)), r"the average morning"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(6, r"Average memory access time", r"What does a hierarchy cost, on average?", part=PART, said="Chapter six. Average memory access time.")

    def formula(self):
        self.ask(r"Hits take 1 cycle. 5\% of accesses miss, \\ and a miss costs 100 more. \\ The average access?",
                 [r"1.05 cycles", r"6 cycles", r"100 cycles"], 1,
                 say="Hits take one cycle. Five percent of accesses miss, and a miss costs a hundred cycles more. What's the "
                     "average?",
                 reveal="Six cycles: one, plus five percent of a hundred. Small miss rates still dominate.")
        head = label(r"One level", font_size=38).to_edge(UP, buff=0.4)
        f = MathTex(r"\text{AMAT}", r"=", r"t_{\text{hit}}", r"+", r"m", r"\times", r"t_{\text{penalty}}",
                    font_size=56).move_to(UP * 1.0)
        f[2].set_color(YES)
        f[4].set_color(NO)
        f[6].set_color(INF)
        ex = MathTex(r"= 4 + 0.05 \times 200 = 14 \text{ cycles}", font_size=42).next_to(f, DOWN, buff=0.5)
        keys = label("serial lookup + additional miss penalty; \\ execution overlap is separate",
                     font_size=26, color=HEAD).to_edge(DOWN, buff=0.7)
        with self.voiceover(
            "Here is that sum as a formula. Every access pays the time to look. A fraction m of them miss, and "
            "pay a penalty on top. <bookmark mark='a'/> So the average is the hit time, plus m times the penalty. "
            "<bookmark mark='b'/> Say a look takes four cycles, and five percent of accesses miss and wait two "
            "hundred more. That's four plus ten: fourteen cycles. The rare misses cost more than all the hits. "
            "<bookmark mark='c'/> It's a handy sum, but it assumes the waits come one after another. Real "
            "processors overlap them, so it can't tell you the running time by itself."
        ) as vo:
            self.play(FadeIn(head))
            self.play(Write(f))
            vo.wait_until("a")
            vo.wait_until("b")
            self.play(Write(ex))
            vo.wait_until("c")
            self.play(FadeIn(keys))
        self.wait(0.3)
        self.clear_scene()

    def levels(self):
        st = load("staircase")
        pts = {p["bytes"]: p["ns"] for p in st["points"]}
        head = label(r"Many levels: \ the penalty is the next level's AMAT", font_size=34).to_edge(UP, buff=0.35)
        f = MathTex(r"\text{AMAT} = t_1 + m_1 \big( \Delta t_2 + m_2 \big( \Delta t_3 + m_3\, \Delta t_4 \big)\big)",
                    font_size=44).move_to(UP * 1.4)
        cumulative = np.maximum.accumulate([pts[k] for k in (16 << 10, 512 << 10, 2 << 20, 64 << 20)])
        l1, l2, l3, dram = np.diff(np.r_[0, cumulative])
        m1, m2, m3 = 0.10, 0.20, 0.30
        amat = l1 + m1 * (l2 + m2 * (l3 + m3 * dram))
        ex = MathTex(rf"= {l1:.1f} + 0.1\,\big({l2:.1f} + 0.2\,\big({l3:.0f} + 0.3 \times {dram:.0f}\big)\big) "
                     rf"\approx {amat:.1f}\ \text{{ns}}", font_size=36).next_to(f, DOWN, buff=0.45)
        cap = note("nonnegative increments from cumulative samples; \\ illustrative conditional miss rates", font_size=18).next_to(
            ex, DOWN, buff=0.2)
        punch = VGroup(
            label(rf"largest cumulative sample: \ {cumulative[-1] / l1:.0f} times first; \ modeled mean: \ {amat / l1:.1f} "
                  r"times first", font_size=24, color=YES),
            label("a serial access expectation, \\ without overlap or bandwidth costs", font_size=24, color=HEAD),
        ).arrange(DOWN, buff=0.15).to_edge(DOWN, buff=0.5)
        with self.voiceover(
            "With several levels, the penalty of one level is just the average time of the next one down, so the "
            "formula nests. <bookmark mark='a'/> We fill in waits measured on this machine, counting only the "
            "extra time each level adds. The miss rates are our own choice, for illustration. <bookmark "
            "mark='b'/> Look how small the answer is beside the longest wait. Very few requests go all the way "
            "down. Like the last sum, it leaves out overlap and queues, so use it to think with, and then test a "
            "real program."
        ) as vo:
            self.play(FadeIn(head), Write(f))
            self.play(Write(ex), FadeIn(cap))
            vo.wait_until("a")
            vo.wait_until("b")
            self.play(FadeIn(punch))
        self.wait(0.3)
        self.clear_scene()
