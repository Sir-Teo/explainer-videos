from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

import numpy as np

from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs6.common import (BG, CODE, COST, CTRL, DATA, FUNC, HEAD, HIST, NO, PART, YES, box, fmt, load)


class Interrupts(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.interrupt()
        self.saving()
        self.exceptions()

    def way_in(self):
        with self.voiceover(
            "You're waiting for a parcel. You could walk to the front door every ten seconds and look outside. "
            "<bookmark mark='a'/> You wouldn't miss it. You wouldn't get anything else done either. <bookmark "
            "mark='b'/> Or you could fit a doorbell, and read your book. When it rings, you mark the page, deal "
            "with the parcel, and carry on from the same line. <bookmark mark='c'/> A processor needs a doorbell "
            "too, and a very good bookmark."
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(B.row(D.person(2.3), B.arrow(), picture('door'), buff=0.8), r"is it here yet?"),
                B.Panel(B.row(B.pic('repeat', 2.2), picture('door'), B.pic('hourglass', 2.0), buff=0.8), r"back and forth all day"),
                B.Panel(B.row(B.pic('bell_ring', 2.4), B.arrow(), D.parcel(1.8), B.arrow(), D.book(2.2, '#5AC8FA'), buff=0.45), r"it rings, you go, you come back"),
                B.Panel(B.row(D.chip(2.3), B.pic('bell_ring', 2.2), buff=1.0), r"a doorbell for the processor"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(13, r"When the world interrupts", r"How does a processor notice a key press?", lit=(1954,), part=PART, said="Chapter thirteen. When the world interrupts.")

    # ------------------------------------------------------------------
    def interrupt(self):
        head = label(r"Polling, \ or interrupts", font_size=38).to_edge(UP, buff=0.35)
        t0 = -5.6
        line1 = Line([t0, 1.3, 0], [5.8, 1.3, 0], color=GREY_C)
        line2 = Line([t0, -1.0, 0], [5.8, -1.0, 0], color=GREY_C)
        l1 = label(r"polling", font_size=24, color=NO).next_to(line1, UP, buff=0.15).align_to(line1, LEFT)
        l2 = label(r"interrupts", font_size=24, color=YES).next_to(line2, UP, buff=0.15).align_to(line2, LEFT)
        polls = VGroup(*[Line([x, 1.15, 0], [x, 1.45, 0], color=NO, stroke_width=2) for x in np.arange(t0 + 0.2, 5.6,
                                                                                                    0.25)])
        key = 2.6
        keymark = VGroup(Line([key, 1.6, 0], [key, -1.4, 0], color=HEAD, stroke_width=2),
                         label(r"a key is pressed", font_size=20, color=HEAD).move_to([key, 1.95, 0]))
        work = Rectangle(width=key - t0 - 0.1, height=0.35, stroke_width=0, fill_color=CODE,
                         fill_opacity=0.5).move_to([(t0 + key) / 2, -1.0, 0])
        wl = label(r"useful work", font_size=18, color=WHITE).move_to(work)
        handler = Rectangle(width=0.9, height=0.35, stroke_width=0, fill_color=HEAD, fill_opacity=0.8).move_to(
            [key + 0.5, -1.0, 0])
        hl = label(r"handler", font_size=16, color=BG).move_to(handler)
        work2 = Rectangle(width=5.8 - key - 1.0, height=0.35, stroke_width=0, fill_color=CODE,
                          fill_opacity=0.5).move_to([(key + 0.95 + 5.8) / 2, -1.0, 0])
        steps = VGroup(
            label(r"the device raises a signal; \ at the end of the current instruction the processor saves \texttt{pc}, "
                  r"\\ jumps to a \textit{handler}, \ and returns to exactly where it was", font_size=22, color=GREY_A),
            label("DYSEAC (1954): \\ an early interrupt-capable system", font_size=20, color=HIST),
        ).arrange(DOWN, buff=0.2).to_edge(DOWN, buff=0.35)
        with self.voiceover(
            "Polling asks a device again and again whether anything has happened. <bookmark mark='a'/> For a keyboard,"
            " that means checking thousands of times for every key, and doing nothing useful in between. <bookmark "
            "mark='b'/> The alternative turns it round. The processor gets on with its work, and when the key is "
            "pressed, the device raises a signal. At the end of the instruction it is running, the processor saves the"
            " program counter, jumps to a piece of code called a handler, deals with the key, and returns to exactly "
            "where it was, as though nothing had happened. <bookmark mark='c'/> The idea appeared in the mid-1950s, "
            "with early systems including the DYSEAC of 1954, and it changed what computers could be: interrupts let "
            "an operating system respond to devices and regain control without relying only on polling, which is Part "
            "31's subject."
        ) as vo:
            self.play(FadeIn(head), Create(line1), Create(line2), FadeIn(l1), FadeIn(l2))
            self.play(LaggedStart(*[Create(p) for p in polls], lag_ratio=0.03), run_time=2.0)
            vo.wait_until("a")
            vo.wait_until("b")
            self.play(GrowFromEdge(work, LEFT), FadeIn(wl), run_time=1.2)
            self.play(FadeIn(keymark))
            self.play(FadeIn(handler), FadeIn(hl))
            self.play(GrowFromEdge(work2, LEFT), FadeIn(steps[0]))
            vo.wait_until("c")
            self.play(FadeIn(steps[1]))
        self.wait(0.3)
        self.clear_scene()

    # ------------------------------------------------------------------
    def saving(self):
        self.ask(r"A key is pressed in the middle of an instruction. \\ When does the processor respond?",
                 [r"immediately", r"at the end of that instruction", r"when the program ends"], 1,
                 say="A key is pressed halfway through an instruction. When does the processor respond?",
                 reveal="At the end of that instruction, so the saved state is clean.")
        head = label(r"Saving the machine's place", font_size=38).to_edge(UP, buff=0.35)
        steps = VGroup(*[box(3.0, 0.8, t, c, 22) for t, c in (
            (r"\text{finish this instruction}", YES), (r"\texttt{epc} \leftarrow \texttt{pc}, \ \text{cause}", HEAD),
            (r"\texttt{pc} \leftarrow \text{handler}", CTRL), (r"\text{handler saves registers}", FUNC),
            (r"\texttt{eret}: \ \texttt{pc} \leftarrow \texttt{epc}", YES))]).arrange(DOWN, buff=0.22)
        steps.move_to(LEFT * 3.2 + DOWN * 0.2)
        arrows = VGroup(*[Arrow(steps[k].get_bottom(), steps[k + 1].get_top(), buff=0.03, color=GREY_B,
                                stroke_width=2.5, max_tip_length_to_length_ratio=0.3) for k in range(4)])
        notes = VGroup(
            label(r"two new registers: \ where to return, \ and why we came", font_size=22, color=GREY_A),
            label(r"Pebble reserves opcodes for \texttt{ecall}, \ \texttt{eret}, \ \texttt{csrr} and "
                  r"\texttt{csrw} \ (Part 31)", font_size=22, color=GREY_A),
            flush("precise: \\ earlier instructions committed; \\\\ no later architectural effects visible", font_size=24,
                  color=HEAD),
            flush("single cycle: \\ a simpler boundary, \\ still needs control; \\\\ overlap and speculation make recovery harder (Parts 7 and 8)",
                  font_size=22, color=NO),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.3).move_to(RIGHT * 3.0 + DOWN * 0.2)
        with self.voiceover(
            
            "So what must the hardware do when the bell rings? <bookmark mark='a'/> Finish the instruction it's "
            "on. Write down where it was, and why it was interrupted. Then jump to the handler. The handler saves "
            "any registers it wants to use, does its work, and puts them back. A special instruction at the end "
            "returns to the saved place. <bookmark mark='b'/> Pebble already has opcodes set aside for this, "
            "ready for Part 31. <bookmark mark='c'/> The hard part is a clean break. Everything before the saved "
            "place must be completely finished, and nothing after it may have left a trace. Our machine does one "
            "instruction at a time, so that's fairly easy. With five instructions on the go, or a hundred out of "
            "order, it's one of the hardest things to get right."
        ) as vo:
            self.play(FadeIn(head))
            vo.wait_until("a")
            for k in range(5):
                self.play(FadeIn(steps[k], shift=DOWN * 0.1), *( [GrowArrow(arrows[k - 1])] if k else []), run_time=0.7)
            self.play(FadeIn(notes[0]))
            vo.wait_until("b")
            self.play(FadeIn(notes[1]))
            vo.wait_until("c")
            self.play(FadeIn(notes[2]))
            self.play(FadeIn(notes[3]))
        self.wait(0.3)
        self.clear_scene()

    # ------------------------------------------------------------------
    def exceptions(self):
        with self.voiceover(
            "The same mechanism handles events that come from inside. <bookmark mark='a'/> An instruction the machine "
            "does not understand: Pebble's control unit already raises a signal for that, and today the machine simply"
            " stops. Pebble's emulator also stops on division by zero; an operating system could handle such an event."
            " That is a Pebble design choice: RISC-V integer division instead defines a result without a "
            "divide-by-zero trap. <bookmark mark='b'/> A load from memory that has been moved to disk, which the "
            "operating system quietly fetches before re-running the load. And a system call, a synchronous exception "
            "by which a program asks the operating system to do something on its behalf. <bookmark mark='c'/> These "
            "are called exceptions or traps, and they are how an operating system takes control. Until Part 31, Pebble"
            " has none to return to, so it stops."
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(B.row(D.chip(2.4), B.pic("shock", 2.2), buff=0.9), r"interruptions from inside", HEAD),
                B.Panel(B.row(pix.mono("0xFFFFFFFF", NO, 84), B.arrow(), D.chip(2.0), pix.math("?", HEAD, 180), buff=0.6), r"an instruction it does not understand", NO),
                B.Panel(B.row(B.named(B.row(B.pic("disc", 1.7), B.arrow(1.0), D.chip(1.6, DATA), buff=0.25), r"fetch what was moved to disk", DATA, 48), B.named(B.row(D.person(1.5, YES), pix.mono("ecall", YES, 64), buff=0.4), r"ask the system for help", YES, 48), buff=1.4), r"a missing page, and a request", DATA),
                B.Panel(B.row(pix.box(r"program", CODE, 60), B.arrow(), pix.box(r"trap", NO, 60), B.arrow(), B.named(pix.box(r"system", GREY_B, 60), r"from Part 31", GREY_A, 48), buff=0.5), r"exceptions: how an operating system takes control", GREY_A),
            ])
        self.clear_scene()
