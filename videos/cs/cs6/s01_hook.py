from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

import numpy as np

from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from explainer.cs.gates import WIRE
from explainer.cs.pebble import isa as I
from videos.cs.cs6.common import (BG, CODE, COST, CTRL, DATA, FUNC, HEAD, NO, PART, YES, box, fmt, gate, load,
                                  say, sci)


class Hook(WatchScene):
    def construct(self):
        self.cables()
        self.stored()
        self.title(PART)

    def cables(self):
        with self.voiceover(
            "In 1946 the fastest calculating machine in the world filled a room. It could add five thousand "
            "numbers in a second. <bookmark mark='a'/> But to give it a new problem, people walked along its "
            "panels, pulling out cables and plugging them in somewhere else. That took days. <bookmark mark='b'/> "
            "Today you tap an icon, and the phone that was a camera becomes a map. Nobody touches a wire. "
            "<bookmark mark='c'/> The difference is one idea, and it is what turns a pile of logic gates into a "
            "computer."
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(B.row(*[D.server_rack(3.0) for _ in range(6)], buff=0.15), r"ENIAC: one machine, one room"),
                B.Panel(picture("plug > plug"), r"a new problem: days of moving cables"),
                B.Panel(picture("phone > photo or compass"), r"a new program: one tap"),
                B.Panel(picture("gate*4 > chip"), r"one idea turns gates into a computer"),
            ])
        self.clear_scene()

    # ------------------------------------------------------------------
    def stored(self):
        d = load("programs")["euclid"]
        head = label(r"The idea: \ the program lives in memory, \ as numbers", font_size=36).to_edge(UP, buff=0.35)
        listing = d["listing"]
        rows = VGroup()
        for k, (a, w, src) in enumerate(listing[:10]):
            y = 2.1 - 0.46 * k
            r = VGroup(MathTex(rf"\texttt{{{a:#06x}}}", font_size=22, color=GREY_B).move_to([-4.6, y, 0]),
                       MathTex(rf"\texttt{{{w:08x}}}", font_size=24, color=DATA).move_to([-2.85, y, 0]),
                       Text(I.disasm(w, a, d["labels"] and {v: k_ for k_, v in d["labels"].items()}),
                            font="DejaVu Sans Mono", font_size=17, color=CODE))
            r[2].move_to([-1.6, y, 0], aligned_edge=LEFT)
            rows.add(r)
        mem = SurroundingRectangle(VGroup(*[r[1] for r in rows]), buff=0.15, color=DATA, stroke_width=2)
        ml = label(r"memory", font_size=24, color=DATA).next_to(mem, UP, buff=0.12)
        pc = Arrow(LEFT, RIGHT, color=YES, stroke_width=5, buff=0).scale(0.6)
        pcl = MathTex(r"\text{pc}", font_size=28, color=YES)
        pc_g = VGroup(pcl, pc).arrange(RIGHT, buff=0.1)
        pc_g.next_to(rows[0][0], LEFT, buff=0.25)
        notes = VGroup(flush(r"the same memory \\ could hold data", font_size=24, color=GREY_A),
                       flush(r"the machine reads, \\ decodes and does \\ one word after another", font_size=24,
                             color=YES)).arrange(DOWN, buff=0.6, aligned_edge=LEFT).to_edge(RIGHT, buff=0.5)
        with self.voiceover(
            "The answer is the stored-program idea, developed during the 1940s and explored in this part. <bookmark "
            "mark='a'/> The program is not wired in. It sits in memory, as numbers, beside the data it works on. These"
            " words are Part 1's Euclid, the algorithm that found the greatest common divisor by repeated subtraction,"
            " written as Pebble instructions. <bookmark mark='b'/> A register called the program counter holds the "
            "address of the next instruction. The machine fetches that word, decodes what it asks for, does it, and "
            "moves on. <bookmark mark='c'/> Because the program is just numbers in memory, a machine can load a new "
            "one in a moment, and a program can even read or write programs. That single fact is why one machine can "
            "be a word processor in the morning and a game in the afternoon."
        ) as vo:
            self.play(FadeIn(head))
            self.play(FadeIn(mem), FadeIn(ml), LaggedStart(*[FadeIn(r[1]) for r in rows], lag_ratio=0.08),
                      run_time=1.6)
            vo.wait_until("a")
            self.play(LaggedStart(*[FadeIn(r[0]) for r in rows], lag_ratio=0.05),
                      LaggedStart(*[FadeIn(r[2], shift=LEFT * 0.1) for r in rows], lag_ratio=0.08), run_time=1.6)
            vo.wait_until("b")
            self.play(FadeIn(pc_g))
            for k in (1, 2, 3, 4, 5, 3, 4):
                self.play(pc_g.animate.next_to(rows[k][0], LEFT, buff=0.25), Indicate(rows[k][2], color=YES,
                                                                                      scale_factor=1.06),
                          run_time=0.55)
            self.play(FadeIn(notes[1]))
            vo.wait_until("c")
            self.play(FadeIn(notes[0]))
        self.wait(0.3)
        self.clear_scene()
