from __future__ import annotations

import numpy as np

from explainer import storyboard as B
from explainer.boards import picture
from explainer.industry import draw as D
from explainer.cs import pics as pix
from explainer.cs import *  # noqa: F403
from videos.cs.cs4.common import BG, CODE, COST, CTRL, DATA, FUNC, HEAD, INF, NO, PART, YES, bit_cells, load


class Fixed(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.qformat()
        self.range_()

    def way_in(self):
        with self.voiceover(
            "A sandwich costs three pounds seventy-five. The till in the shop doesn't know what a fraction is. "
            "<bookmark mark='a'/> It stores three hundred and seventy-five pence, a plain whole number. <bookmark "
            "mark='b'/> The point is only put in when the receipt is printed. <bookmark mark='c'/> Everybody has "
            "agreed where it goes, so nobody has to store it. You can do a lot with an agreement like that, until "
            "you meet a number that won't fit."
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(B.row(B.pic('wallet', 2.4), B.say_(r'3.75', '#FFD166', 150), buff=0.9), r"the price you see"),
                B.Panel(B.row(pix.cells((3, 7, 5), side=1.3, size=76), buff=0), r"what the till stores"),
                B.Panel(B.row(D.invoice(2.4), B.say_(r'3', '#5AC8FA', 150), B.say_(r'.', '#FF7A7A', 190), B.say_(r'75', '#5AC8FA', 150), buff=0.35), r"the point goes in at the end"),
                B.Panel(B.row(D.person(2.2), B.pic('deal', 2.2), D.person(2.2), buff=0.7), r"everyone agrees where it goes"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(9, r"Fixed point", r"How do integers hold fractions?", part=PART, said="Chapter nine. Fixed point.")

    # ------------------------------------------------------------------
    def qformat(self):
        head = label(r"A binary point, \ in a fixed place", font_size=38).to_edge(UP, buff=0.35)
        bits = "01011010"
        cells = bit_cells(bits, cell=0.6, font_size=36).move_to(UP * 1.4)
        point = Dot(radius=0.07, color=HEAD).move_to((cells[3].get_right() + cells[4].get_left()) / 2 + DOWN * 0.28)
        w = VGroup(*[MathTex(t, font_size=24, color=GREY_B).next_to(cells[i], UP, buff=0.15)
                     for i, t in enumerate([r"-8", r"4", r"2", r"1", r"\tfrac12", r"\tfrac14", r"\tfrac18", r"\tfrac1{16}"])])
        val = MathTex(r"0101.1010_2 = 4 + 1 + \tfrac12 + \tfrac18 = 5.625 = \tfrac{90}{16}", font_size=38,
                      color=YES).move_to(UP * 0.0)
        rules = VGroup(
            MathTex(r"\text{signed Q4.4: } x = \frac{\text{a signed 8-bit integer}}{2^4}", font_size=34, color=CODE),
            label(r"add/subtract: \ same integer circuit; \ choose an overflow policy", font_size=26, color=GREY_A),
            MathTex(r"\text{multiply: } \frac{A}{2^4} \cdot \frac{B}{2^4} = \frac{A B / 2^4}{2^4} \ \Rightarrow "
                    r"\text{ wide product, round, rescale by } 2^4", font_size=30, color=GREY_A),
        ).arrange(DOWN, buff=0.3).move_to(DOWN * 1.9)
        with self.voiceover(
            
            "Our circuits only know whole numbers, but they can hold fractions, if we agree on something first. "
            "<bookmark mark='a'/> Say the point always sits four bits from the right. The places to its left are "
            "worth minus eight, four, two and one. To its right come a half, a quarter, an eighth and a "
            "sixteenth. <bookmark mark='b'/> So these eight bits mean five point six two five. To the circuit, "
            "they're just ninety, and we divide by sixteen in our heads. <bookmark mark='c'/> This layout is "
            "called Q four point four. Adding and subtracting need nothing new. Multiplying does: the product "
            "comes out sixteen times too big, so you have to scale it back, and decide how to round. The point "
            "costs nothing to store, but somebody still has to look after it."
        ) as vo:
            self.play(FadeIn(head), FadeIn(cells))
            vo.wait_until("a")
            self.play(FadeIn(point), FadeIn(w))
            vo.wait_until("b")
            self.play(Write(val))
            vo.wait_until("c")
            self.play(LaggedStart(*[FadeIn(r) for r in rules], lag_ratio=0.4), run_time=2.0)
        self.wait(0.3)
        self.clear_scene()


    # ------------------------------------------------------------------
    def range_(self):
        self.ask(r"One 32-bit fixed-point format. \\ Can it hold an electron's mass and the Sun's?",
                 [r"yes", r"no"], 1,
                 say="Could one thirty-two-bit fixed-point format hold both the mass of an electron and the mass of the Sun?",
                 reveal="No. Sixty orders of magnitude don't fit on an evenly spaced ruler.")
        head = label(r"What fixed point cannot do: \ range", font_size=38).to_edge(UP, buff=0.35)
        ax = NumberLine(x_range=[-40, 40, 10], length=12.0, color=GREY_C).move_to(UP * 0.3)
        ticks = VGroup(*[MathTex(rf"10^{{{k}}}", font_size=22, color=GREY_B).next_to(ax.n2p(k), DOWN, buff=0.15)
                         for k in range(-40, 41, 10)])
        things = [(-30.04, r"electron mass (kg)", INF), (-10, r"atom (m)", GREY_A), (0, r"1", GREY_A),
                  (30.3, r"the Sun (kg)", FUNC), (26.9, r"observable universe (m)", GREY_A)]
        marks = VGroup()
        for k, (x, t, c) in enumerate(things):
            y = 0.9 + 0.45 * (k % 2)
            marks.add(VGroup(Line(ax.n2p(x), ax.n2p(x) + UP * (y - 0.15), color=c, stroke_width=2),
                             label(t, font_size=20, color=c).move_to(ax.n2p(x) + UP * y)))
        q = (np.log10(2.0 ** -16), np.log10(2.0 ** 15))
        win = Rectangle(width=ax.n2p(q[1])[0] - ax.n2p(q[0])[0], height=0.5, stroke_color=NO, stroke_width=2.5,
                        fill_color=NO, fill_opacity=0.25).move_to((ax.n2p(q[0]) + ax.n2p(q[1])) / 2 + DOWN * 1.0)
        wl = label(r"Q16.16 \ (32 bits): \ $1.5 \times 10^{-5}$ to $3.3 \times 10^{4}$: \ 9 decades", font_size=24,
                   color=NO).next_to(win, DOWN, buff=0.2)
        fwin = Rectangle(width=ax.n2p(38.5)[0] - ax.n2p(-37.9)[0], height=0.5, stroke_color=YES, stroke_width=2.5,
                         fill_color=YES, fill_opacity=0.18).move_to((ax.n2p(-37.9) + ax.n2p(38.5)) / 2 + DOWN * 2.2)
        fl = label(r"float32 normal range: \ $10^{-38}$ to $10^{38}$, \ about 7 significant digits", font_size=24,
                   color=YES).next_to(fwin, DOWN, buff=0.2)
        with self.voiceover(
            "What fixed point cannot do is range. <bookmark mark='a'/> Science deals with numbers from the mass of an "
            "electron, about ten to the minus thirty kilograms, to the mass of the Sun, about ten to the thirty. "
            "<bookmark mark='b'/> A thirty-two-bit fixed-point number with sixteen bits on each side of the point "
            "covers nine decades, from about one sixty-thousandth to about thirty thousand, with the same absolute "
            "spacing everywhere: superb near thirty thousand and useless near zero. Classic Doom did its geometry in "
            "exactly this format, and signal processors and embedded chips still live in it. "
            "<bookmark mark='c'/> To cover all of science you would need two hundred bits. Instead, let the point "
            "float: store the digits and, separately, where the point goes. A thirty-two-bit floating-point number "
            "has a normal range spanning seventy-six decades with about seven significant digits. Subnormals extend it towards zero with less precision. That is the next chapter."
        ) as vo:
            self.play(FadeIn(head), Create(ax), FadeIn(ticks))
            vo.wait_until("a")
            self.play(LaggedStart(*[FadeIn(m) for m in marks], lag_ratio=0.2))
            vo.wait_until("b")
            self.play(FadeIn(win), FadeIn(wl))
            vo.wait_until("c")
            self.play(FadeIn(fwin), FadeIn(fl))
        self.wait(0.3)
        self.clear_scene()
