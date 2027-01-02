from __future__ import annotations

import numpy as np

from explainer import storyboard as B
from explainer.boards import picture
from explainer.industry import draw as D
from explainer.cs import pics as pix
from explainer.cs import *  # noqa: F403
from explainer.cs.turing import CHAMPIONS, TM, run as tm_run
from videos.cs.cs6.common import (BG, CODE, COST, CTRL, DATA, FUNC, HEAD, HIST, INF, NO, PART, YES, box, fmt,
                                  load)


def mono(s, size=19, color=CODE):
    return Text(s, font="DejaVu Sans Mono", font_size=size, color=color)


class Universal(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.interp()
        self.emulators()

    def way_in(self):
        with self.voiceover(
            "A game you loved as a child won't run any more. The console it was made for broke years ago, and "
            "nobody makes them now. <bookmark mark='a'/> But you can play it on your phone. <bookmark mark='b'/> "
            "The phone isn't that console. It's pretending to be one, one tiny step after another, so well that "
            "the game can't tell. <bookmark mark='c'/> How far does that trick go? Is there any machine that a "
            "computer can't pretend to be?"
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(B.crossed(D.controller(3.2)), r"the console is long gone"),
                B.Panel(B.row(D.phone(2.8), D.controller(2.6), pix.tick(1.2), buff=0.9), r"but it runs on a phone"),
                B.Panel(B.row(D.phone(2.8), B.say_(r'$\to$', '#FFD166', 130), B.pic('mask', 2.2), buff=0.8), r"one machine pretending to be another"),
                B.Panel(B.row(D.chip(2.3), B.say_(r'$=$', WHITE, 120), B.say_(r'any machine?', '#FFD166', 100), buff=0.7), r"how far does it go?"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(11, r"Pebble and the Turing machine", r"Is Pebble more powerful than a Turing machine?", lit=(1936,), part=PART, said="Chapter eleven. Pebble and the Turing machine.")

    # ------------------------------------------------------------------
    def interp(self):
        self.ask(r"Pebble has finite memory. \\ Is it a universal Turing machine?",
                 [r"yes", r"no: a finite-state machine that can simulate small Turing machines"], 1,
                 say="Pebble has a finite memory. Is it a universal Turing machine?",
                 reveal="Strictly, no: it's a very large finite-state machine. It runs any Turing machine that fits.")
        d = load("tm")
        b3 = d["3"]
        head = label(r"A Turing machine, \ running on Pebble", font_size=36).to_edge(UP, buff=0.35)
        tm = TM.parse(b3["table"])
        r = tm_run(tm, max_steps=100, record=True)
        lo = min(h[1][0] for h in r.history) - 1
        hi = max(h[1][0] for h in r.history) + 1
        cells = VGroup(*[Square(0.62, stroke_color=GREY_C, stroke_width=1.5) for _ in range(hi - lo + 1)]).arrange(
            RIGHT, buff=0.02).move_to(UP * 1.6)
        syms = VGroup(*[MathTex("0", font_size=32, color=GREY_D).move_to(c) for c in cells])
        hd = Triangle(color=HEAD, fill_opacity=1).scale(0.15).rotate(PI).next_to(cells[0 - lo], UP, buff=0.05)
        st = MathTex(r"\text{state } A", font_size=28, color=CTRL).next_to(cells, LEFT, buff=0.4)
        tl = label(r"the tape: \ one byte per cell, \ in Pebble's memory", font_size=20, color=GREY_B).next_to(cells,
                                                                                                         DOWN, buff=0.2)
        rules = VGroup(*[mono(t, 17) for t in ("lbu  t0, 0(s1)       # the symbol under the head",
                                               "slli t1, s2, 3       # rules + 8 state + 4 symbol",
                                               "...  lw   t1, 0(t1)  # the rule: write, move, next",
                                               "sb   t2, 0(s1)       # write",
                                               "addi s1, s1, 1 / -1  # move",
                                               "srli s2, t1, 16      # next state")]).arrange(DOWN, aligned_edge=LEFT,
                                                                                         buff=0.1)
        rules.to_edge(LEFT, buff=0.4).shift(DOWN * 1.5)
        res = VGroup(
            flush(rf"the 3-state busy beaver: \\ {b3['steps']} steps, \ {b3['ones']} ones \ (Part 1's numbers)",
                  font_size=24, color=YES),
            flush(rf"{fmt(b3['pebble_steps'])} Pebble instructions, \\ most of them counting the ones at the end",
                  font_size=20, color=GREY_A),
            label("3-state example also checked at gate level", font_size=20, color=GREY_A),
            label(rf"the 4-state champion: \ {d['4']['steps']} steps, \ {d['4']['ones']} ones", font_size=22,
                  color=YES),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.18).to_edge(RIGHT, buff=0.4).shift(DOWN * 1.5)
        with self.voiceover(
            
            "A Turing machine has an endless tape. Pebble's memory runs out. So strictly speaking, Pebble can't "
            "be a Turing machine. But let's see how close it gets. <bookmark mark='a'/> The tape becomes a row of "
            "bytes in memory. The reading head is a pointer, and the machine's rules are a small table. <bookmark "
            "mark='b'/> The program is a loop of fifteen instructions. Read the symbol, look up the rule, write, "
            "move left or right, and change state. <bookmark mark='c'/> We gave it the three-state busy beaver "
            "from Part 1. It stopped after twenty-one steps with five ones on the tape, just as it should, on the "
            "emulator and on the gates. The four-state champion took a hundred and seven steps and left thirteen. "
            "We ran that one on the emulator only."
        ) as vo:
            self.play(FadeIn(head))
            self.play(FadeIn(cells), FadeIn(syms), FadeIn(hd), FadeIn(st), FadeIn(tl))
            vo.wait_until("a")
            vo.wait_until("b")
            self.play(FadeIn(rules, lag_ratio=0.1))
            vo.wait_until("c")
            for h in r.history[1:]:
                state, heads, tapes = h[0], h[1], h[2]
                anims = []
                for k in range(len(cells)):
                    ch = tapes[0].get(lo + k, "_")
                    want = "1" if ch == "1" else "0"
                    if syms[k].get_tex_string() != want:
                        anims.append(Transform(syms[k], MathTex(want, font_size=32, color=YES if want == "1" else
                                                                GREY_D).move_to(cells[k])))
                anims.append(hd.animate.next_to(cells[heads[0] - lo], UP, buff=0.05))
                anims.append(Transform(st, MathTex(rf"\text{{state }} {state if state not in ('H', 'Z') else 'halt'}",
                                                   font_size=28, color=CTRL).next_to(cells, LEFT, buff=0.4)))
                self.play(*anims, run_time=0.25)
            self.play(LaggedStart(*[FadeIn(x) for x in res], lag_ratio=0.3), run_time=2.0)
        self.wait(0.3)
        self.clear_scene()



    # ------------------------------------------------------------------
    def emulators(self):
        j = load("job")
        g_rate = j["paragraph"]["steps"] / j["paragraph"]["seconds"]
        e_rate = j["chapter"]["steps"] / j["chapter"]["seconds"]
        head = label("Two measured methods, \\ one clock projection", font_size=38).to_edge(UP, buff=0.35)
        rows = [(r"gate by gate \ (the netlist, compiled to C)", g_rate, YES),
                (r"the emulator \ (Python, an \texttt{if} per opcode)", e_rate, CODE),
                ("assumed silicon clock \\\\ 380 MHz (problem 3)", 3.8e8, HEAD)]
        lo, hi = 2, 9
        x0, width = -0.4, 5.0
        bars = VGroup()
        for k, (name, rate, c) in enumerate(rows):
            e = np.log10(rate)
            w = (e - lo) / (hi - lo) * width
            y = 1.3 - 0.95 * k
            r = Rectangle(width=w, height=0.5, stroke_width=0, fill_color=c, fill_opacity=0.7).move_to([x0 + w / 2, y, 0])
            nl = label(name, font_size=20, color=c).move_to([x0 - 0.25, y, 0], aligned_edge=RIGHT)
            vl = label(rf"{fmt(rate)} / s", font_size=19, color=GREY_A).next_to(r, RIGHT, buff=0.12)
            bars.add(VGroup(nl, r, vl))
        notes = VGroup(
            label("the shared paragraph: \\ gate netlist and emulator agree on output and steps", font_size=24, color=YES),
            label(r"QEMU runs ARM programs on x86 this way; \ console emulators run old games on new phones",
                  font_size=22, color=GREY_A),
            label("host-dependent measured rates; \\ hypothetical hardware bar is not a measurement",
                  font_size=22, color=GREY_B),
        ).arrange(DOWN, buff=0.22).to_edge(DOWN, buff=0.4)
        with self.voiceover(
            "Universality has a very practical face: emulation. Here are two measured execution methods and one "
            "hypothetical hardware projection. <bookmark mark='a'/> The bars show host-dependent rates from the cached"
            " paragraph and chapter runs: a C-evaluated gate netlist and a Python instruction emulator. The third bar "
            "assumes the clock budget of problem 3. It is a projection, not a third machine we ran. <bookmark "
            "mark='b'/> On the paragraph that both actually ran, output and step count agree. That is how QEMU runs "
            "ARM programs on an x86 laptop, and how a phone runs games written for consoles of the 1980s. <bookmark "
            "mark='c'/> These implementations have very different speeds. The test establishes agreement on the "
            "example, rather than a universal speed ratio or proof of equivalence."
        ) as vo:
            self.play(FadeIn(head))
            vo.wait_until("a")
            for b in bars:
                self.play(FadeIn(b[0]), GrowFromEdge(b[1], LEFT), FadeIn(b[2]), run_time=0.9)
            vo.wait_until("b")
            self.play(FadeIn(notes[0]))
            self.play(FadeIn(notes[1]))
            vo.wait_until("c")
            self.play(FadeIn(notes[2]))
        self.wait(0.3)
        self.clear_scene()
