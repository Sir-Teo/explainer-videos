from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

import numpy as np

from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs55.common import BG, DATA, HEAD, KERN, LAM, NO, PART, YES, mono


class Hardware(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.rowhammer()
        self.spectre()
        self.channel()
        self.lesson()

    def way_in(self):
        with self.voiceover(
            "In old films, the burglar never breaks the safe. <bookmark mark='a'/> They press a stethoscope to "
            "the steel and turn the dial, slowly, listening for a click. <bookmark mark='b'/> The lock keeps its "
            "promise: it opens only for the right number. But the metal talks. <bookmark mark='c'/> A chip is a "
            "physical thing too. It warms up, and it takes time. What does it say about you?"
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(picture("safe"), r"nobody breaks it open"),
                B.Panel(picture("stethoscope > safe"), r"listen for a click"),
                B.Panel(picture("lock + speaker"), r"it keeps its promise, and talks"),
                B.Panel(B.row(D.chip(2.2), B.arrow(), B.pic('ear', 2.6), buff=0.7), r"what does a chip give away?"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(4, r"When the hardware leaks", r"Can a layer below you betray you?", lit=(2014, 2018), extra=((1996, r"Kocher: \ timing"), (2014, r"Rowhammer"), (2018, r"Spectre, Meltdown")), part=PART, said="Chapter four. When the hardware leaks.")

    def rowhammer(self):
        self.ask(r"Open two DRAM rows again and again. \\ Bits can flip in...", [r"those two rows",
                 r"the row between them"], 1,
                 say="Open two rows of DRAM alternately, millions of times. Where can bits flip?",
                 reveal="In the row between them, which the program never touched.")
        head = label(r"Rowhammer \ (Kim et al., 2014) \ --- \ Part 5", font_size=36).to_edge(UP, buff=0.3)
        nrows, ncols = 5, 14
        cells = []
        g = VGroup()
        for r in range(nrows):
            row = []
            for c in range(ncols):
                sq = Square(0.34, stroke_color=GREY_D, stroke_width=1, fill_color=YES, fill_opacity=0.6)
                sq.move_to([-5.2 + 0.4 * c, 1.7 - 0.5 * r, 0])
                row.append(sq)
                g.add(sq)
            cells.append(row)
        aggr, victim = (1, 3), 2
        tags = VGroup(label(r"aggressor", font_size=18, color=NO).next_to(cells[1][-1], RIGHT, buff=0.2),
                      label(r"victim row", font_size=18, color=HEAD).next_to(cells[2][-1], RIGHT, buff=0.2),
                      label(r"aggressor", font_size=18, color=NO).next_to(cells[3][-1], RIGHT, buff=0.2))
        notes = VGroup(
            wrapped_label(r"open two rows, \ again and again, \ as fast as you can", 5.0, font_size=19, color=GREY_A),
            wrapped_label(r"each activation disturbs the row between them \ and drains a little charge", 5.0,
                          font_size=19, color=GREY_A),
            wrapped_label(r"110 of 129 DDR3 modules flipped bits, \ some after $\approx$139{,}000 activations \ "
                          r"(within one 64 ms refresh)", 5.0, font_size=19, color=NO),
            wrapped_label(r"defences: \ refresh more often, \ count activations \ (TRR), \ ECC; \ in 2020 new "
                          r"patterns still flipped bits on DDR4", 5.0, font_size=19, color=YES),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.25).move_to([3.9, -0.2, 0])
        weak = [2, 6, 10]
        with self.voiceover(
            
            "Start at the bottom, with the memory itself. Each bit is a tiny charge in a cell, and the cells sit "
            "in rows. <bookmark mark='a'/> Pick two rows and open them in turn, over and over, as fast as the "
            "machine allows. <bookmark mark='b'/> Each opening disturbs the row between them, and a little charge "
            "drains from cells that your program never touched. <bookmark mark='c'/> In 2014 Yoongu Kim and "
            "colleagues tested a hundred and twenty-nine memory modules. A hundred and ten of them flipped bits, "
            "some after only about a hundred and thirty-nine thousand openings, which fits inside one sixty-four "
            "millisecond refresh. <bookmark mark='d'/> Each defence has helped: refresh more often, count the "
            "openings, add error-correcting codes. And each was later worked around. In 2020, new patterns "
            "flipped bits on DDR4 memory."
        ) as vo:
            self.play(FadeIn(head), FadeIn(g, lag_ratio=0.01), FadeIn(tags))
            vo.wait_until("a")
            self.play(FadeIn(notes[0]))
            for k in range(4):
                rr = aggr[k % 2]
                self.play(*[cells[rr][c].animate.set_fill(NO, 0.9) for c in range(ncols)], run_time=0.2)
                self.play(*[cells[rr][c].animate.set_fill(YES, 0.6) for c in range(ncols)], run_time=0.12)
            vo.wait_until("b")
            self.play(FadeIn(notes[1]), *[cells[victim][c].animate.set_fill(YES, 0.25) for c in range(ncols)])
            vo.wait_until("c")
            self.play(*[cells[victim][c].animate.set_fill(NO, 1.0) for c in weak], FadeIn(notes[2]))
            vo.wait_until("d")
            self.play(FadeIn(notes[3]))
        self.wait(0.4)
        self.clear_scene()

    def spectre(self):
        head = label(r"Spectre and Meltdown \ (2018) \ --- \ Part 8", font_size=36).to_edge(UP, buff=0.3)
        code = VGroup(mono("if x < len(array):        # a guess, predicted taken", 17, color=WHITE),
                      mono("    y = probe[ array[x]*64 ]  # runs before the check resolves", 17, color=NO)
                      ).arrange(DOWN, aligned_edge=LEFT, buff=0.12).move_to([0, 1.9, 0])
        n = 16
        lines = VGroup(*[Rectangle(width=0.5, height=0.5, stroke_color=GREY_C, stroke_width=1.3) for _ in range(n)])
        lines.arrange(RIGHT, buff=0.07).move_to([0, 0.2, 0])
        idx = VGroup(*[label(str(k), font_size=13, color=GREY_B).next_to(l, DOWN, buff=0.06)
                       for k, l in enumerate(lines)])
        hot = 11
        probe_l = label(r"probe array: \ one cache line per possible byte \ (16 of 256 shown)", font_size=17,
                        color=GREY_A).next_to(lines, UP, buff=0.3).set_x(0)
        notes = VGroup(
            wrapped_label(r"the branch predictor guesses ``in bounds'' and runs ahead, \ reading past the array", 12.4,
                          font_size=20, color=NO),
            wrapped_label(r"the result is \textit{rolled back} \ --- \ but the cache line it touched stays warm", 12.4,
                          font_size=20, color=HEAD),
            wrapped_label(r"time every line: \ the fast one names the secret byte \ (Flush+Reload, \ Yarom \& "
                          r"Falkner 2014). \ Meltdown read kernel memory the same way", 12.4, font_size=20,
                          color=YES),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.2).to_edge(DOWN, buff=0.4)
        with self.voiceover(
            
            "Climb one layer, to the processor. It is always in a hurry, so it guesses. <bookmark mark='a'/> When "
            "it meets a test, it guesses the answer and runs ahead before the check is done. Here it guesses that "
            "an index is in bounds. It reads past the end of an array, and uses that secret byte to touch one "
            "line of another array. <bookmark mark='b'/> The guess was wrong, so the processor takes the work "
            "back. Officially, it never happened. But the line it touched is still in the cache, and that isn't "
            "taken back. <bookmark mark='c'/> So the attacker times a read of every line, and the fast one names "
            "the secret byte. The timing trick is called Flush and Reload. With tricks like it, Spectre and "
            "Meltdown, made public in 2018, read memory that every check said was closed."
        ) as vo:
            self.play(FadeIn(head), FadeIn(code))
            vo.wait_until("a")
            self.play(FadeIn(lines), FadeIn(idx), FadeIn(probe_l), FadeIn(notes[0]))
            vo.wait_until("b")
            self.play(lines[hot].animate.set_fill(YES, 0.8).set_stroke(YES), FadeIn(notes[1]))
            vo.wait_until("c")
            self.play(Indicate(lines[hot], color=YES, scale_factor=1.3), FadeIn(notes[2]))
        self.wait(0.4)
        self.clear_scene()

    def channel(self):
        head = label(r"Side channels \ (Parts 8 and 29)", font_size=36).to_edge(UP, buff=0.3)
        ax = Axes(x_range=[0, 16, 4], y_range=[0, 600, 200], x_length=5.4, y_length=3.0, tips=False,
                  axis_config={"color": GREY_C, "font_size": 15}).move_to([-3.3, -0.1, 0])
        xs = np.linspace(0, 16, 9)
        early = VMobject(color=NO, stroke_width=3).set_points_as_corners(
            [ax.c2p(x, 200 + 20 * x) for x in xs])
        const = VMobject(color=YES, stroke_width=3).set_points_as_corners(
            [ax.c2p(x, 520) for x in xs])
        xl = label(r"correct leading bytes of a guess", font_size=15, color=GREY_A).next_to(ax, DOWN, buff=0.2)
        yl = label(r"time (schematic)", font_size=15, color=GREY_A).next_to(ax, UP, buff=0.05).align_to(ax, LEFT)
        el = label(r"stop at first mismatch", font_size=16, color=NO).next_to(ax.c2p(9, 380), DR, buff=0.1)
        cl = label(r"constant time", font_size=16, color=YES).next_to(ax.c2p(1, 520), UR, buff=0.1)
        ill = label(r"illustrative", font_size=14, color=GREY_B).next_to(ax, DOWN, buff=0.5)
        notes = VGroup(
            wrapped_label(r"what you did not mean to say also leaks: \ \textbf{time}, \ \textbf{power}, \ the "
                          r"\textbf{cache}, \ even \textbf{sound}", 5.6, font_size=20, color=HEAD),
            wrapped_label(r"a check that quits early reveals how much of a guess was right \ (Kocher, 1996)", 5.6,
                          font_size=20, color=NO),
            wrapped_label(r"the fix: \ code whose time and memory use do not depend on secrets \ --- \ "
                          r"\textit{constant time}", 5.6, font_size=20, color=YES),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.3).move_to([3.3, 0.0, 0])
        with self.voiceover(
            "Rowhammer and Spectre are two cases of a wider truth, the one Parts 8 and 29 kept meeting. "
            "<bookmark mark='a'/> A computation says more than its output. It leaks through how long it takes, how "
            "much power it draws, what it leaves in the cache, even the sound the capacitors make. "
            "<bookmark mark='b'/> The classic example is a comparison that stops at the first wrong byte. The more "
            "of a guess is right, the longer it runs, so the time quietly tells the attacker how close they are, and "
            "they recover a secret one byte at a time. Paul Kocher showed in 1996 that timing alone breaks real "
            "cryptography. <bookmark mark='c'/> The defence is to write code whose running time and memory use do "
            "not depend on the secret at all, so the line is flat. It is called constant-time code, and it is as "
            "much a discipline as a technique."
        ) as vo:
            self.play(FadeIn(head), Create(ax), FadeIn(xl), FadeIn(yl), FadeIn(ill))
            vo.wait_until("a")
            self.play(FadeIn(notes[0]))
            vo.wait_until("b")
            self.play(Create(early), FadeIn(el), FadeIn(notes[1]))
            vo.wait_until("c")
            self.play(Create(const), FadeIn(cl), FadeIn(notes[2]))
        self.wait(0.4)
        self.clear_scene()

    def lesson(self):
        with self.voiceover(
            
            "These attacks all have one shape. <bookmark mark='a'/> Every layer makes a promise, so that the "
            "layer above needn't look down. Memory holds what you wrote. Work that was taken back leaves no "
            "trace. <bookmark mark='b'/> A side channel is the physics underneath, the charge, the timing, the "
            "shared cache, showing through the promise. <bookmark mark='c'/> And no fix is free. A barrier "
            "against speculation, or a faster refresh, costs real speed. <bookmark mark='d'/> So hardware and "
            "software people are learning to write a contract. It says exactly what the layer below may leak, so "
            "the layer above can finally rely on it."
        ) as vo:
            B.storyboard(self, vo, ["Every layer makes", "b", "c", "d"], [
                B.Panel(pix.over(*[pix.box(t, c, 36, 4.2, 0.7) for t, c in (("program", "#5AC8FA"), ("system", "#4CD98A"), ("chip", "#FF9F43"))], buff=0.12), r"one shape under them all"),
                B.Panel(B.pair(B.pic("hand"), pix.box("promise", "#F6C453", 60), h=2.6, w=3.6, buff=0.7), r"each layer makes a promise"),
                B.Panel(B.pair(D.battery(2.2), B.pic("clock"), B.pic("speaker"), h=2.2, w=3.0, buff=0.6), r"but physics shows through"),
                B.Panel(B.pair(B.pic("shield_check"), B.pic("hourglass"), h=2.6, w=3.6, buff=0.7), r"every fix costs speed"),
                B.Panel(B.pair(D.lease(2.0), D.chip(1.6), h=2.6, w=3.6, buff=0.7), r"write down what may leak"),
            ])
        self.clear_scene()
        self.checkpoint(
            [(r"What does return-oriented programming defeat?", r"W xor X: it reuses existing code"),
             (r"What does Rust's borrow checker forbid?", r"Aliasing together with mutation")],
            narration="Checkpoint. What defence does return-oriented programming defeat? And what does Rust's borrow checker forbid?",
            answers_narration="W xor X: it chains fragments of code already there. And a value being both shared and mutable "
                              "at the same time.")


_ = (BG, DATA, HEAD, KERN, LAM, NO, YES, PART, mono)
