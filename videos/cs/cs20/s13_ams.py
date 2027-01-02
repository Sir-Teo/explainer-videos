from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

import numpy as np

from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs20.common import (CTRL, DATA, HEAD, LAM, NO, PART, YES, grid_table, load, mono, words)


class Ams(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.moments()
        self.sketch()

    def way_in(self):
        with self.voiceover(
            "There are two villages, with a hundred people in each. In the first, no two families share a name. "
            "In the second, half the people are called Jones. <bookmark mark='a'/> Stop two people at random. Do "
            "they have the same name? <bookmark mark='b'/> In the first village, hardly ever. In the second, "
            "about one time in four. <bookmark mark='c'/> So one number can tell you how lopsided a place is. Can "
            "you find it without writing down the names?"
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(picture("house*6 vs house*6"), r"two villages, a hundred each"),
                B.Panel(picture("p1 + p1 > ?"), r"do these two share a name?"),
                B.Panel(B.bars([(2,'rarely','','#5AC8FA'),(25,'1 in 4','','#FFD166')],2.8,1.3,1.2), r"how often two names match"),
                B.Panel(picture("!clipboard > ?"), r"without writing the names down?"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(12, r"Sketching the second moment", r"How skewed is a stream?", lit=(1996,), extra=((1996, r"Alon, Matias and Szegedy"),), part=PART, said='Chapter twelve. Sketching the second moment.')

    def moments(self):
        d = load("ams")
        with self.voiceover(
            (
            "Counting distinct items and counting the stream's length are two cases of one family. <bookmark "
            "mark='a'/> The p-th frequency moment is the sum, over items, of each item's count to the power p. "
            "<bookmark mark='b'/> F zero is the number of distinct items, the last chapter. <bookmark mark='c'/> F "
            "one is the length of the stream, which one counter tracks. <bookmark mark='d'/> F two, the sum of the "
            "squared counts, measures how concentrated the stream is. <bookmark mark='e'/> It is the number of rows "
            'when a database joins a table with itself on that column, and it jumps when a network sees a flood of '
            "identical packets. <bookmark mark='f'/> For the novels it is a hundred and seventy-seven billion, and "
            'the word the contributes thirty percent of it on its own. Can we estimate F two without counting every '
            'word?'
        )
        ) as vo:
            B.storyboard(self, vo, "abcdef", [
                B.Panel(B.row(B.pic("stream", 2.6), label("?", font_size=170, color=HEAD), buff=0.9), r"two questions, one family", HEAD),
                B.Panel(pix.math(r"F_p = \sum_x f_x^{\,p}", YES, 170), r"each count, to the power $p$", YES),
                B.Panel(B.row(pix.math(r"F_0", DATA, 150), pix.cells(("a", "b", "c", "d"), color=DATA, side=1.2), buff=0.9), r"how many different things?", DATA),
                B.Panel(B.row(pix.math(r"F_1", GREY_A, 150), pix.cells(("a", "b", "a", "c", "a", "d", "b"), color=GREY_B, side=1.0), buff=0.9), r"how long is the stream?", GREY_A),
                B.Panel(B.row(pix.math(r"F_2", LAM, 150), B.row(*[Square(side_length=0.55 * n, stroke_width=4, color=LAM, fill_opacity=0.35) for n in (5, 3, 2, 1)], buff=0.25, edge=DOWN), buff=0.9), r"how concentrated is it?", LAM),
                B.Panel(B.row(B.many(lambda k: B.arrow(0.9, NO), 15, 3, 0.15), D.server_rack(2.6), buff=0.5), r"it leaps when a flood of packets arrives", GREY_A),
                B.Panel(B.row(B.donut(d['the'], HEAD, r=1.5, says=f"{d['the'] * 100:.0f}\\%"), B.named(B.say_(r"``the''", HEAD, 120), r"of the novels' $F_2$", GREY_A, 50), buff=1.2), r"one word is almost a third of it", HEAD),
            ])
        self.clear_scene()

    def sketch(self):
        self.ask(r"Give each item a random sign; sum them; square. \\ The expected value is...",
                 [r"the number of distinct items", r"$\sum_i f_i^2$, the second moment"], 1,
                 say="Give every item a random sign, add up the signed stream, and square it. What's the expected value?",
                 reveal="The second frequency moment: cross terms cancel in expectation.")
        head = label(r"Alon, \ Matias and Szegedy: \ one random sign per item", font_size=34).to_edge(UP, buff=0.35)
        lines = VGroup(
            label(r"consistent signs: \ $s_a=+1$, \ $s_b=-1$, \ $s_c=+1$; \ each arrival adds its sign",
                  font_size=20, color=WHITE),
            MathTex(r"Z=\sum_x s_xf_x,\qquad Z^2=F_2+\sum_{x\ne y}s_xs_yf_xf_y", font_size=31, color=LAM),
            MathTex(r"\mathbb E[Z^2]=F_2\quad\text{(unbiased pairwise-independent signs)}", font_size=29, color=YES),
            MathTex(r"\operatorname{Var}(Z^2)\le2F_2^2\quad\text{(4-wise independence)}", font_size=29, color=HEAD),
            label(r"average $k$ copies: \ relative SD $\le\sqrt{2/k}$; \ threshold + groups give confidence",
                  font_size=19, color=WHITE),
            label(r"Chebyshev for each mean; \ independent groups + Chernoff for the median", font_size=18,
                  color=GREY_A),
        ).arrange(DOWN, buff=0.18).next_to(head, DOWN, buff=0.28)
        trace = grid_table([r"arrival", "a", "b", "a", "c", "b", "a"],
                           [[r"add sign", "+1", "-1", "+1", "+1", "-1", "+1"],
                            [r"counter $Z$", "1", "0", "1", "2", "1", "2"]],
                           widths=[2.1]+[1.05]*6, row_h=0.36, font_size=19, mono_cols=(),
                           colors=[[GREY_A]+[DATA,NO,DATA,YES,NO,DATA], [LAM]+[LAM]*6])
        trace.to_edge(DOWN, buff=0.85).set_x(0)
        witness = label(r"this sign choice: \ $Z^2=4$; \ truth $F_2=3^2+2^2+1^2=14$; \ all 8 signs: \ mean 14",
                        font_size=20, color=HEAD).to_edge(DOWN, buff=0.32)
        with self.voiceover(
            (
            
            "In 1996 Alon, Matias and Szegedy found a beautiful way. <bookmark mark='a'/> Give every item a "
            "random sign, plus or minus, and always the same one. When an item comes, add its sign to a single "
            "counter. Here, after six arrivals, the counter says two. Square it, and you get four. The true "
            "answer is fourteen. <bookmark mark='b'/> So one try can be far off. The square holds the number we "
            "want, plus a mess of terms that mix two different items. <bookmark mark='c'/> But those have random "
            "signs, and on average they cancel. Take all eight ways to choose the signs here, and the average is "
            "exactly fourteen. <bookmark mark='d'/> How far off is it usually? With slightly better random signs, "
            "that can be limited too. <bookmark mark='e'/> Averaging k counters cuts the typical error to the "
            "root of two over k. <bookmark mark='f'/> And for a firm promise, make several such averages, and "
            "take the one in the middle."
        )
        ) as vo:
            self.play(FadeIn(head), FadeIn(trace), FadeIn(witness))
            for mk, ln in zip("abcdef", lines):
                vo.wait_until(mk)
                self.play(FadeIn(ln, shift=UP * 0.1))
                if mk == "a":
                    self.play(Indicate(VGroup(*trace.cells[2][1:]), color=LAM))
                if mk == "c":
                    self.play(Indicate(witness, color=YES))
        self.wait(0.3)
        self.clear_scene()
