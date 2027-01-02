from __future__ import annotations

import numpy as np

from explainer import storyboard as B
from explainer.boards import picture
from explainer.industry import draw as D
from explainer.cs import pics as pix
from explainer.cs import *  # noqa: F403
from videos.cs.cs7.common import (chapter, BG, CLOCK, CODE, COST, CTRL, DATA, FUNC, HEAD, HIST, INF, NO, PART, YES, box, fmt,
                                  load, mono)


class Targets(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.btb()
        self.ras()
        self.measured()

    def way_in(self):
        with self.voiceover(
            "Your grandparents have gone on holiday. You're sure of it: the car has gone. <bookmark mark='a'/> "
            "But to send them a card, you need an address. <bookmark mark='b'/> Luckily they're creatures of "
            "habit. You look up where the last one went. <bookmark mark='c'/> A processor knows the program is "
            "about to jump. Now it has to know where to."
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(B.row(picture('house'), B.arrow(), D.car(3.0), buff=0.7), r"they've gone"),
                B.Panel(B.row(B.pic('envelope', 2.4), B.say_(r'to: ?', '#FFD166', 120), buff=0.9), r"but where to?"),
                B.Panel(B.row(B.pic('repeat', 2.0), B.pic('envelope', 2.4), pix.tick(1.2), buff=0.8), r"the same place as last time"),
                B.Panel(B.row(pix.mono('jump', '#5AC8FA', 110), B.arrow(), B.say_(r'?', '#FFD166', 160), buff=0.8), r"it jumps. where to?"),
            ])
        self.clear_scene()

    def card(self):
        chapter(self, 9, r"Where the branch goes", r"Knowing it is taken is not enough")

    # ------------------------------------------------------------------
    def btb(self):
        head = label(r"The branch target buffer", font_size=38).to_edge(UP, buff=0.35)
        rows = [("0x0094", "branch", "0x00b4"), ("0x00a8", "jal", "0x0090"), ("0x00c0", "return", "stack"),
                ("0x0170", "branch", "0x0128")]
        tab = VGroup()
        for k, r in enumerate([("pc", "kind", "target")] + rows):
            row = VGroup(*[Text(t, font="DejaVu Sans Mono", font_size=20, color=GREY_B if k == 0 else
                                [DATA, CTRL, HEAD][j]) for j, t in enumerate(r)]).arrange(RIGHT, buff=0.7)
            tab.add(row)
        tab.arrange(DOWN, buff=0.18).move_to(RIGHT * 2.8 + UP * 0.6)
        frame = SurroundingRectangle(tab[1:], buff=0.15, color=GREY_C)
        pc = mono("pc = 0x00a8", 22, DATA).move_to(LEFT * 4.0 + UP * 1.4)
        arr = Arrow(pc.get_right(), tab[2].get_left(), buff=0.2, color=HEAD)
        nx = mono("next pc = 0x0090", 22, YES).move_to(LEFT * 4.0 + DOWN * 0.2)
        notes = VGroup(
            label(r"in IF, \ before the instruction is even decoded: \ is this a branch or jump, \ and where to?",
                  font_size=22, color=GREY_A),
            label(r"a hit, \ predicted taken: \ fetch from the target next cycle; \ a miss: \ \texttt{pc} $+ 4$",
                  font_size=22, color=GREY_A),
            label('a warm, correct BTB hit removes the modeled jump redirect; misses still cost', font_size=22,
                  color=YES),
        ).arrange(DOWN, buff=0.18).to_edge(DOWN, buff=0.4)
        with self.voiceover(
            
            
            "Guessing that a branch will jump isn't enough. You need to know where to. <bookmark mark='a'/> So "
            "the front of the pipeline keeps an address book. Look up the current instruction, and it tells you: "
            "this one is a jump, and last time it went there. It's called the branch target buffer. <bookmark "
            "mark='b'/> If it's in the book, and the book is right, the next instruction is fetched straight from "
            "the new place. If not, carry on with the next one in line, and fix it later. <bookmark mark='c'/> So "
            "in our model, a jump we've seen before costs nothing at all. New ones still cost, and so do wrong "
            "addresses. Real chips have other limits too."
        ) as vo:
            self.play(FadeIn(head))
            self.play(FadeIn(frame), FadeIn(tab))
            vo.wait_until("b")
            self.play(FadeIn(pc), GrowArrow(arr), Indicate(tab[2], color=HEAD))
            self.play(FadeIn(nx), FadeIn(notes[0]), FadeIn(notes[1]))
            vo.wait_until("c")
            self.play(FadeIn(notes[2]))
        self.wait(0.3)
        self.clear_scene()

    # ------------------------------------------------------------------
    def ras(self):
        head = label(r"Returns go to different places", font_size=38).to_edge(UP, buff=0.35)
        code = VGroup(*[mono(t, 19) for t in ("main:  call fib      # returns to A", "A:     ...",
                                              "       call fib      # returns to B", "B:     ...",
                                              "fib:   ...", "       ret           # to A?  to B?  to fib itself?")]).arrange(
            DOWN, aligned_edge=LEFT, buff=0.12).move_to(LEFT * 3.0 + UP * 0.8)
        stack = VGroup(*[Rectangle(width=1.8, height=0.45, stroke_color=HEAD, stroke_width=1.5) for _ in range(5)]
                       ).arrange(UP, buff=0.0).move_to(RIGHT * 3.4 + UP * 0.3)
        sl = label(r"return-address stack", font_size=22, color=HEAD).next_to(stack, UP, buff=0.15)
        vals = ["A", "fib+40", "fib+40"]
        items = VGroup(*[MathTex(rf"\texttt{{{v}}}", font_size=22, color=YES).move_to(stack[k]) for k, v in
                         enumerate(vals)])
        notes = VGroup(
            label(r"a return's target is the call's \texttt{pc} $+ 4$, \ and calls nest: \ last called, \ first returned",
                  font_size=22, color=GREY_A),
            label('push recognized calls, pop balanced returns; \\\\ a 16-entry stack helps here; overflow and recovery matter',
                  font_size=22, color=YES),
            label(r"the BTB alone remembers one target per return: \ the last one, \ usually wrong in recursion",
                  font_size=22, color=NO),
        ).arrange(DOWN, buff=0.18).to_edge(DOWN, buff=0.4)
        with self.voiceover(
            
            "One kind of jump makes a fool of the address book: the return. <bookmark mark='a'/> The same "
            "function gets called from many places, and it has to go back to a different one each time. Where it "
            "went last time is often wrong. <bookmark mark='b'/> But calls are like plates in a pile. The last "
            "one you put on is the first you take off. So each time we call, put the way back on a small pile, "
            "and each time we return, take the top one. <bookmark mark='c'/> Sixteen places are plenty for the "
            "programs here. Call deeper than that, and the oldest ones fall off the bottom. Real chips also have "
            "to mend the pile after a wrong guess."
        ) as vo:
            self.play(FadeIn(head), FadeIn(code))
            vo.wait_until("a")
            self.play(FadeIn(notes[2]))
            vo.wait_until("b")
            self.play(FadeIn(stack), FadeIn(sl))
            for it in items:
                self.play(FadeIn(it, shift=DOWN * 0.3), run_time=0.5)
            self.play(FadeOut(items[-1], shift=UP * 0.3))
            self.play(FadeIn(notes[0]), FadeIn(notes[1]))
            vo.wait_until("c")
        self.wait(0.3)
        self.clear_scene()

    # ------------------------------------------------------------------
    def measured(self):
        _b = load("btbras")
        _f = _b["BTB"]["jalr_miss"] / _b["BTB"]["jalr"]
        card = self.predict(r"A BTB remembers each return's last target. \\ In recursive Fibonacci, \\ how often is "
                            r"that wrong?", [r"almost never", rf"about {100 * _f:.0f}\%", r"every time"],
                            narration="A target buffer remembers where each return went last time. In recursive "
                                      "Fibonacci, how often is that the wrong place?")
        self.park(card)
        self.expect(card, 1, narration=f"{100 * _f:.0f} percent of returns: the buffer only ever knows the last "
                                       "caller. The return stack fixes almost all of them.")
        b = load("btbras")
        head = label(r"Fibonacci of 18, \ three front ends", font_size=36).to_edge(UP, buff=0.35)
        names = list(b)
        scale = 5.0 / max(v["cpi"] for v in b.values())
        rows = VGroup()
        for k, n in enumerate(names):
            v = b[n]
            y = 1.3 - 1.0 * k
            nl = label(n, font_size=22, color=GREY_A).move_to([-2.4, y, 0], aligned_edge=RIGHT)
            r = Rectangle(width=v["cpi"] * scale, height=0.45, stroke_width=0, fill_color=[NO, HEAD, YES][k],
                          fill_opacity=0.65).move_to([-2.2 + v["cpi"] * scale / 2, y, 0])
            vl = label(rf"CPI {v['cpi']:.2f}; \ returns mispredicted {fmt(v['jalr_miss'])} of {fmt(v['jalr'])}",
                       font_size=18, color=GREY_A).next_to(r, RIGHT, buff=0.15)
            rows.add(VGroup(nl, r, vl))
        note = label(r"the same program, \ the same predictor for conditional branches; \ only the front end differs",
                     font_size=22, color=GREY_B).to_edge(DOWN, buff=0.4)
        with self.voiceover(
            
            "Now run one program, which calls itself over and over, on three different front ends. <bookmark "
            "mark='a'/> With no address book, every jump and every return costs us. <bookmark mark='b'/> With an "
            "address book, most of the jumps are free, but the returns are still mostly wrong. <bookmark "
            "mark='c'/> Add the little pile of sixteen, and only a few hundred returns go wrong. Each instruction "
            "now takes about one point one two cycles."
        ) as vo:
            self.play(FadeIn(head), FadeIn(note))
            for mk, r in zip("abc", rows):
                vo.wait_until(mk)
                self.play(FadeIn(r[0]), GrowFromEdge(r[1], LEFT), FadeIn(r[2]))
        self.wait(0.3)
        self.clear_scene()
