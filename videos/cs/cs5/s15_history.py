from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

import numpy as np

from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs5.common import BG, CLOCK, CODE, COST, CTRL, DATA, FUNC, HEAD, HIST, INF, NO, PART, WIRE, YES, load

MEMS = [
    (1949, r"delay lines", r"bits as sound pulses in tubes of mercury, \ read as they arrive; \ EDSAC, \ 1949"),
    (1948, r"Williams tubes", r"bits as charged spots on a TV screen; \ the Manchester Baby: \ 32 words of 32 bits"),
    (1953, r"core memory", r"magnetized ferrite rings, \ woven on wires; \ Forrester, \ MIT's Whirlwind"),
    (1970, r"DRAM", r"the Intel 1103: \ 1{,}024 bits on a chip; \ core is obsolete within a few years"),
    (1984, r"flash", r"charge trapped on a floating gate, \ kept without power \ (Part 34)"),
]


class History(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.timeline_()
        self.core()

    def way_in(self):
        with self.voiceover(
            "Stand in front of a cliff and shout a phone number. A moment later it comes back to you. <bookmark "
            "mark='a'/> Shout it again as you hear it, and it comes back again. <bookmark mark='b'/> You haven't "
            "written it down, and you aren't trying to remember it. The number is stored in the air, somewhere "
            "between you and the rock. <bookmark mark='c'/> One of the first computers kept its numbers like "
            "that."
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(B.row(D.person(2.2, '#FFD166'), B.pic('megaphone', 1.8), pix.mono('5550142', '#5AC8FA', 80), Polygon([-1.3, -1.4, 0], [-0.9, 0.4, 0], [-0.5, 1.5, 0], [1.4, 1.5, 0], [1.4, -1.4, 0], stroke_width=0, fill_color='#8A7968', fill_opacity=1), buff=0.5), r"shout a number at a cliff"),
                B.Panel(B.row(D.person(2.2, '#FFD166'), B.pic('repeat', 2.0), Polygon([-1.3, -1.4, 0], [-0.9, 0.4, 0], [-0.5, 1.5, 0], [1.4, 1.5, 0], [1.4, -1.4, 0], stroke_width=0, fill_color='#8A7968', fill_opacity=1), buff=0.8), r"hear it, and shout it again"),
                B.Panel(B.row(D.person(2.0, '#FFD166'), B.say_(r'5 \ 5 \ 5 \ 0 \ 1 \ 4 \ 2', '#5AC8FA', 90), Polygon([-1.3, -1.4, 0], [-0.9, 0.4, 0], [-0.5, 1.5, 0], [1.4, 1.5, 0], [1.4, -1.4, 0], stroke_width=0, fill_color='#8A7968', fill_opacity=1), buff=0.5), r"the number is in the air"),
                B.Panel(B.row(pix.mono('5550142', '#5AC8FA', 84), B.arrow(), B.pic('wave', 2.2), buff=0.8), r"an early computer did this"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(14, r"Remembering, before chips", r"How did the first computers store their bits?", lit=(1947, 1949, 1953, 1970), part=PART, said="Chapter fourteen. Remembering, before chips.")

    # ------------------------------------------------------------------
    def timeline_(self):
        with self.voiceover(
            "Before chips, computers remembered in ways that sound like science fiction. <bookmark mark='a'/> Delay "
            "lines turned bits into pulses of sound travelling down tubes of mercury; a bit was available only at the "
            "moment its pulse arrived at the end, so programmers arranged their data around the timing. Maurice "
            "Wilkes's EDSAC, at Cambridge in 1949, used them. <bookmark mark='b'/> The Williams tube stored bits as "
            "spots of charge on the face of a cathode-ray tube, which had to be redrawn constantly, like DRAM's "
            "refresh; the Manchester Baby, the first stored-program computer, ran on one in 1948, with thirty-two "
            "words of memory. <bookmark mark='c'/> Then core memory, magnetized rings, which ruled for twenty years, "
            "until the Intel 1103 of 1970 put a thousand bits on a chip, and the curve of Moore's law took over. "
            "<bookmark mark='d'/> Flash memory, which keeps its charge without power, arrived in the 1980s; it is the "
            "storage of Part 34."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.row(pix.cells(("1",), color=HIST, side=1.8, size=100), pix.math("?", HEAD, 180), buff=0.8), r"how did they remember a bit?", HEAD),
                B.Panel(B.row(VGroup(RoundedRectangle(width=7.0, height=1.2, corner_radius=0.5, stroke_width=5, color=GREY_B), *[Line([x, -0.4, 0], [x, 0.4, 0], stroke_width=9, color=DATA) for x in (-2.8, -2.2, -1.0, 0.8, 1.4, 2.6)]), B.pic("repeat", 1.7), buff=0.6), r"1949: sound, running through mercury", DATA),
                B.Panel(B.row(VGroup(Circle(radius=1.5, stroke_width=6, color=GREY_B), *[Dot([0.55 * i - 1.1 + 0.27, 0.5 * j - 0.75, 0], radius=0.12, color=YES if (i * 3 + j) % 4 else GREY_D) for i in range(4) for j in range(4)]), B.named(B.say_("32", YES, 140), r"words: the Baby, 1948", GREY_A, 52), buff=1.0), r"spots of charge on a screen, redrawn for ever", YES),
                B.Panel(B.row(VGroup(*[Line([-1.7, y, 0], [1.7, y, 0], stroke_width=3, color=GREY_B) for y in (-1, 0, 1)], *[Line([x, -1.6, 0], [x, 1.6, 0], stroke_width=3, color=GREY_B) for x in (-1, 0, 1)], *[Circle(radius=0.3, stroke_width=10, color=CTRL).move_to([x, y, 0]) for x in (-1, 0, 1) for y in (-1, 0, 1)]), B.arrow(), D.chip(2.2), buff=0.8), r"magnetic rings, until a chip in 1970", CTRL),
                B.Panel(B.row(D.chip(2.2, YES), B.pic("power_cut", 2.2), pix.tick(1.2), buff=0.8), r"flash: it keeps its charge without power", YES),
            ])
        self.clear_scene()


    # ------------------------------------------------------------------
    def core(self):
        self.ask(r"Core memory: \\ switch the power off. \\ The bits?", [r"are lost", r"are kept"], 1,
                 say="Core memory stored bits as magnetized rings. Switch the power off: what happens to the bits?",
                 reveal="They're kept: magnetism needs no power.")
        head = label(r"Core memory", font_size=38).to_edge(UP, buff=0.35)
        n = 5
        grid = VGroup()
        cores = []
        for r in range(n):
            for c in range(n):
                p = np.array([-4.8 + 0.8 * c, 1.6 - 0.8 * r, 0])
                ring = Ellipse(width=0.42, height=0.28, color=FUNC, stroke_width=4).rotate(PI / 4 if (r + c) % 2 else
                                                                                          -PI / 4).move_to(p)
                cores.append(ring)
                grid.add(ring)
        xw = VGroup(*[Line([-5.4, 1.6 - 0.8 * r, 0], [-1.0, 1.6 - 0.8 * r, 0], color=GREY_C, stroke_width=1.5)
                      for r in range(n)])
        yw = VGroup(*[Line([-4.8 + 0.8 * c, 2.2, 0], [-4.8 + 0.8 * c, -2.2, 0], color=GREY_C, stroke_width=1.5)
                      for c in range(n)])
        sel = (2, 3)
        hx = xw[sel[0]].copy().set_stroke(HEAD, 4)
        hy = yw[sel[1]].copy().set_stroke(HEAD, 4)
        notes = VGroup(
            flush(r"each ring is magnetized one way or the other: \\ 0 or 1", font_size=24, color=GREY_A),
            flush(r"half the needed current on one row wire \\ and one column wire: \\ only the core at the crossing "
                  r"gets enough to flip", font_size=24, color=HEAD),
            flush(r"reading flips it to 0 and senses the pulse: \\ destructive, \ like DRAM, \ so it is rewritten",
                  font_size=24, color=GREY_A),
            flush(r"non-volatile: \ the bits survive with the power off; \\ threaded by hand, \ often by women "
                  r"textile workers; \\ Apollo's software was woven into core rope", font_size=22, color=HIST),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.32)
        notes.next_to(xw, RIGHT, buff=0.6).shift(DOWN * 0.1)
        with self.voiceover(
            "Core memory deserves a closer look, because its ideas are still in every memory chip. <bookmark "
            "mark='a'/> Each bit was a tiny ring of ferrite, magnetized clockwise or anticlockwise, threaded on a "
            "grid of wires. <bookmark mark='b'/> To select one core, send half the current needed to flip a core "
            "down its row wire and half down its column wire. Only the core at the crossing feels the full "
            "current and flips: two-dimensional selection implemented directly by the magnetic threshold. "
            "<bookmark mark='c'/> Reading worked by trying to flip the core to zero and sensing whether it "
            "pulsed, which destroyed the value, so every read was followed by a write-back, exactly as in DRAM "
            "today. <bookmark mark='d'/> Unlike DRAM, core kept its bits with the power off. Many core arrays "
            "were laboriously assembled by hand, and the Apollo guidance computer's programs were woven "
            "permanently into a related form, rope memory, wire by wire."
        ) as vo:
            self.play(FadeIn(head), Create(xw), Create(yw), FadeIn(grid))
            vo.wait_until("a")
            self.play(FadeIn(notes[0]))
            vo.wait_until("b")
            self.play(Create(hx), Create(hy), FadeIn(notes[1]))
            self.play(cores[sel[0] * n + sel[1]].animate.set_stroke(HEAD, 6).rotate(PI / 2))
            vo.wait_until("c")
            self.play(FadeIn(notes[2]))
            vo.wait_until("d")
            self.play(FadeIn(notes[3]))
        self.wait(0.3)
        self.clear_scene()
