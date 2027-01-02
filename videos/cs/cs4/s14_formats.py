from __future__ import annotations

import numpy as np

from explainer import storyboard as B
from explainer.boards import picture
from explainer.industry import draw as D
from explainer.cs import *  # noqa: F403
from videos.cs.cs4.common import BG, CODE, COST, CTRL, DATA, FUNC, HEAD, INF, NO, PART, YES, load, sci

SIGN, EXP, FRAC = "#E5484D", "#4DABF7", "#69DB7C"


def layout_bar(e, m, unit=0.17, h=0.36):
    g = VGroup()
    for n, col in ((1, SIGN), (e, EXP), (m, FRAC)):
        if n:
            g.add(Rectangle(width=unit * n, height=h, stroke_color=BG, stroke_width=1, fill_color=col, fill_opacity=0.9))
    g.arrange(RIGHT, buff=0)
    return g


class Formats(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.ml()

    def way_in(self):
        with self.voiceover(
            "You want to send a friend a hundred holiday photos. <bookmark mark='a'/> You shrink them first. Look "
            "closely and a little detail is gone, but your friend will never notice, and they arrive in a quarter "
            "of the time. <bookmark mark='b'/> A large neural network has billions of numbers to send back and "
            "forth. <bookmark mark='c'/> How much detail could you throw away there before anybody noticed?"
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(B.row(*[B.pic('photo', 2.0) for _ in range(4)], buff=0.35), r"a hundred photos"),
                B.Panel(B.row(B.pic('photo', 2.8), B.arrow(), B.pic('photo', 1.3), buff=0.8), r"smaller, and nobody minds"),
                B.Panel(B.row(D.neural_net(3.0), B.say_(r'billions', '#FFD166', 110), buff=0.9), r"numbers going back and forth"),
                B.Panel(B.row(B.say_(r'32 bits', '#5AC8FA', 110), B.arrow(), B.say_(r'?', '#FFD166', 170), buff=0.8), r"how few would do?"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(13, r"Beyond IEEE", r"Why does machine learning want fewer bits?", lit=(2017, 2022), part=PART, said="Chapter thirteen. Beyond IEEE.")


    # ------------------------------------------------------------------
    def ml(self):
        self.ask(r"bfloat16 has 16 bits; float32 has 32. \\ Is bfloat16's range much smaller?", [r"yes",
                 r"no: the same range"], 1,
                 say="Google's bfloat16 uses half the bits of a single-precision float. Is its range much smaller?",
                 reveal="No. It keeps all eight exponent bits, and gives up precision instead.")
        d = load("floats")
        fm = {f["name"]: f for f in d["formats"]}
        head = label(r"Range over precision: \ bfloat16", font_size=38).to_edge(UP, buff=0.3)
        b32 = VGroup(label(r"binary32", font_size=26, color=GREY_A), layout_bar(8, 23, unit=0.2)).arrange(RIGHT, buff=0.3)
        b16 = VGroup(label(r"bfloat16", font_size=26, color=YES), layout_bar(8, 7, unit=0.2)).arrange(RIGHT, buff=0.3)
        h16 = VGroup(label(r"binary16", font_size=26, color=NO), layout_bar(5, 10, unit=0.2)).arrange(RIGHT, buff=0.3)
        bars = VGroup(b32, b16, h16).arrange(DOWN, aligned_edge=LEFT, buff=0.3).move_to(LEFT * 2.0 + UP * 1.4)
        for b in bars:
            b[1].align_to(bars[0][1], LEFT)
        same = label(r"bfloat16 shares float32's high-bit layout; \ conversion usually rounds", font_size=26,
                     color=YES).next_to(bars, DOWN, buff=0.4)
        pts = VGroup(
            label(r"bfloat16's wider exponent range reduces gradient underflow", font_size=24,
                  color=GREY_A),
            label(r"many models tolerate low precision; \ training still needs care", font_size=24, color=GREY_A),
            label(r"half the bits: \ twice the values per transfer; \ smaller multipliers",
                  font_size=24, color=HEAD),
            label(r"FP8 (2022): \ E4M3 for weights and activations, \ E5M2 for gradients", font_size=24, color=INF),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.22).to_edge(DOWN, buff=0.4)
        with self.voiceover(
            
            "Neural networks made an unusual choice. <bookmark mark='a'/> Google's bfloat16 keeps the same eight "
            "bits for the size of the number as an ordinary float does, and only seven bits for the digits. The "
            "older sixteen-bit format does the opposite: five bits for the size, and ten for the digits. "
            "<bookmark mark='b'/> In training, some numbers are enormously smaller than others. A wide range "
            "stops the small ones from vanishing to zero. And many networks don't mind rough digits, though not "
            "every step is so forgiving. <bookmark mark='c'/> Half the bits also means twice as many numbers in "
            "every trip to memory, which is usually what holds you up. The multipliers get smaller too. In 2022 "
            "the industry went down to eight bits, with one format for more precision and one for more range."
        ) as vo:
            self.play(FadeIn(head), FadeIn(bars))
            vo.wait_until("a")
            self.play(Indicate(bars, scale_factor=1.02), FadeIn(same))
            vo.wait_until("b")
            self.play(FadeIn(pts[0]), FadeIn(pts[1]))
            vo.wait_until("c")
            self.play(FadeIn(pts[2]), FadeIn(pts[3]))
        self.wait(0.3)
        self.clear_scene()
