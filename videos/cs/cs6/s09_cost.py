from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

import numpy as np

from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs6.common import (BG, CLOCK, CODE, COST, CTRL, DATA, FUNC, HEAD, NO, PART, YES, box, fmt, load, say)


class Cost(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.iron()
        self.path()
        self.arrays()
        self.mix()

    def way_in(self):
        with self.voiceover(
            "Imagine a lift where every ride takes as long as the ride to the top floor. <bookmark mark='a'/> You "
            "only want to go up one. The doors close, and you stand there for a full minute, because somebody, "
            "some day, might want the fiftieth. <bookmark mark='b'/> Nobody would put up with it. <bookmark "
            "mark='c'/> The machine we've just built works exactly like that. How much time is it throwing away?"
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(B.row(B.tower(1.3), B.say_(r'$\uparrow$', '#FFD166', 170), D.person(2.0), buff=0.8), r"a very odd lift"),
                B.Panel(B.row(B.say_(r'$+1$ floor', '#5AC8FA', 110), B.arrow(), B.say_(r'60 s', '#FF7A7A', 140), buff=0.7), r"one floor, one full minute"),
                B.Panel(B.row(D.person(2.3, '#FF7A7A'), B.pic('hourglass', 2.3), buff=0.9), r"nobody would put up with it"),
                B.Panel(B.row(D.chip(2.4), B.pic('clock', 2.3), B.say_(r'?', '#FFD166', 140), buff=0.8), r"how much time is wasted?"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(8, r"What a program costs", r"How long does a program take?", part=PART, said="Chapter eight. What a program costs.")

    # ------------------------------------------------------------------
    def iron(self):
        with self.voiceover(
            "How long does a program take? Computer architects call the answer the iron law of performance. "
            "<bookmark mark='a'/> Time is the number of instructions executed, times the average number of clock "
            "cycles per instruction, times the length of a cycle. <bookmark mark='b'/> The three factors belong to "
            "different people. The instruction count belongs to the algorithm and the compiler. Cycles per "
            "instruction belong to how the processor is organized. The cycle time belongs to the circuits. "
            "<bookmark mark='c'/> Our single-cycle Pebble makes the middle factor exactly one: every instruction "
            "takes one cycle. The price is that the cycle must be long enough for the slowest instruction of all."
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(B.row(D.laptop(2.8), B.pic("clock", 2.4), pix.math("?", HEAD, 180), buff=0.8), r"how long does a program take?", HEAD),
                B.Panel(B.row(pix.math(r"\text{time}", COST, 100), pix.math("=", WHITE, 100), pix.math(r"\text{instructions}", CODE, 90), pix.math(r"\times", WHITE, 90), pix.math(r"\frac{\text{cycles}}{\text{instruction}}", YES, 90), pix.math(r"\times", WHITE, 90), pix.math(r"\frac{\text{seconds}}{\text{cycle}}", CLOCK, 90), buff=0.3), r"the iron law", COST),
                B.Panel(B.row(B.named(B.pic("code_page", 1.9), r"the program", CODE, 54), B.named(D.gear(0.95, color=YES), r"the processor", YES, 54), B.named(B.pic("gate", 1.7), r"the circuits", CLOCK, 54), buff=1.5), r"one factor each", WHITE),
                B.Panel(B.row(B.named(B.say_("1", YES, 190), r"cycle for each", GREY_A, 54), B.arrow(), B.named(B.pic("hourglass", 2.2), r"as long as the slowest", GREY_A, 54), buff=1.0), r"Pebble's bargain, for now", HEAD),
            ])
        self.clear_scene()

    # ------------------------------------------------------------------
    def path(self):
        cp = load("cpu")
        head = label(r"The slowest instruction sets the clock", font_size=38).to_edge(UP, buff=0.35)
        parts = [(r"fetch \\ (memory)", 2.2, DATA), (r"decode, \\ read registers", 1.6, YES),
                 (r"ALU", 2.0, FUNC), (r"data \\ memory", 2.2, DATA), (r"write \\ back", 1.0, YES)]
        bar = VGroup()
        for t, w, c in parts:
            r = Rectangle(width=w, height=0.8, stroke_color=BG, stroke_width=2, fill_color=c, fill_opacity=0.5)
            bar.add(VGroup(r, label(t, font_size=20, color=WHITE).move_to(r)))
        bar.arrange(RIGHT, buff=0).move_to(UP * 1.2)
        bl = label(r"a load's path through the cycle", font_size=22, color=GREY_A).next_to(bar, UP, buff=0.15)
        nums = VGroup(
            label(rf"netlist: \ depth {cp['depth']}; \ sampled maximum {cp['settle_max']} "
                  r"gate delays", font_size=24, color=GREY_A),
            label(rf"toy logic budget: \ 10 ps per gate + 70 ps registers: \ {cp['period_ps']} ps; "
                  rf"{cp['fmax_ghz']:.1f} GHz", font_size=24, color=CLOCK),
            label("assume two 1 ns accesses: \\ $T=2.63$ ns, \\ $f\\approx380$ MHz \\\\ illustrative budget; \\ not a certified hardware clock", font_size=24, color=NO),
        ).arrange(DOWN, buff=0.3).move_to(DOWN * 1.2)
        with self.voiceover(
            
            "The slowest instruction is the load. <bookmark mark='a'/> In one cycle it has to be fetched and "
            "decoded, read a register, work out an address, read the data, and write it back. <bookmark "
            "mark='b'/> How long does the logic take? The longest chain in our circuit is fifty-nine gates. In "
            "four thousand and ninety-six test inputs, we never saw it need more than fifty-six gate delays, "
            "though that doesn't prove it never could. Say each delay is ten picoseconds, and the registers need "
            "seventy. That makes six hundred and thirty picoseconds. <bookmark mark='c'/> But it also visits "
            "memory twice, and we allow a whole nanosecond for each visit. Together that's two point six three "
            "nanoseconds, or about three hundred and eighty megahertz. And an add, which never touches the data "
            "memory, has to sit and wait through it all. Part 7 fixes that by cutting the path into pieces."
        ) as vo:
            self.play(FadeIn(head), FadeIn(bl),
                      LaggedStart(*[GrowFromEdge(b, LEFT) for b in bar], lag_ratio=0.4), run_time=2.0)
            vo.wait_until("a")
            vo.wait_until("b")
            self.play(FadeIn(nums[0]))
            self.play(FadeIn(nums[1]))
            vo.wait_until("c")
            self.play(FadeIn(nums[2]), Indicate(bar[0], color=NO), Indicate(bar[3], color=NO))
        self.wait(0.3)
        self.clear_scene()

    # ------------------------------------------------------------------
    def arrays(self):
        self.ask(r"A loop adds 100 numbers from memory. \\ What fraction of its instructions is bookkeeping?",
                 [r"1 in 5", r"3 in 5", r"4 in 5"], 1,
                 say="A loop adds a hundred numbers from memory. What fraction of the instructions it runs are bookkeeping?",
                 reveal="Three in every five: the counter, the pointer and the branch.")
        d = load("programs")["array"]
        head = label(r"A loop over an array", font_size=38).to_edge(UP, buff=0.35)
        src = [s_ for s_ in d["source"] if s_.strip() and not s_.strip().startswith(("array:", ".align"))]
        lines = VGroup(*[Text(s_.rstrip()[:56], font="DejaVu Sans Mono", font_size=19, color=CODE) for s_ in src])
        lines.arrange(DOWN, aligned_edge=LEFT, buff=0.14).move_to(LEFT * 2.8 + UP * 0.7)
        k0 = next(i for i, s_ in enumerate(src) if s_.strip().startswith("loop:"))
        body = VGroup(*lines[k0:k0 + 5])
        work = VGroup(*lines[k0:k0 + 2])
        over = VGroup(*lines[k0 + 2:k0 + 5])
        bw = SurroundingRectangle(work, buff=0.05, color=YES, stroke_width=2)
        bo = SurroundingRectangle(over, buff=0.05, color=NO, stroke_width=2)
        lab = VGroup(label(r"the work", font_size=20, color=YES).next_to(bw, RIGHT, buff=0.2),
                     label(r"the bookkeeping", font_size=20, color=NO).next_to(bo, RIGHT, buff=0.2))
        mem = VGroup(*[Square(0.34, stroke_color=DATA, stroke_width=1.2) for _ in range(10)]).arrange(RIGHT, buff=0.02)
        mem.move_to(RIGHT * 3.4 + UP * 2.0)
        ptr = Triangle(color=HEAD, fill_opacity=1).scale(0.08).rotate(PI).next_to(mem[0], UP, buff=0.04)
        facts = VGroup(
            MathTex(rf"6 + 5n + 1 = {d['steps']} \ \text{{instructions for }} n = 100", font_size=30, color=COST),
            label(rf"sum $= {d['regs'][3]}$, \ gate level $=$ emulator", font_size=22, color=YES),
            label(r"3 of every 5 instructions only move the loop along: \\ a compiler can \textit{unroll} it, \ four "
                  r"elements per trip \ (Part 13)", font_size=22, color=GREY_A),
        ).arrange(DOWN, buff=0.3).move_to(RIGHT * 2.2 + DOWN * 1.9)
        with self.voiceover(
            "Most real work is a loop over data, so it is worth costing one exactly. <bookmark mark='a'/> This loop "
            "adds a hundred numbers stored in memory. A pointer register walks along the array a word at a time, and a "
            "counter counts down. <bookmark mark='b'/> Each trip runs five instructions: a load and an add do the work, "
            "and three more move the pointer, decrement the counter and branch back. With six instructions to start "
            "and a halt, that is five hundred and seven for a hundred elements, and the gate-level machine agrees. "
            "<bookmark mark='c'/> Three in every five instructions are bookkeeping. A compiler can unroll the loop, "
            "handling four elements per trip so the bookkeeping is paid a quarter as often, which is one of the "
            "optimizations Part 13 builds."
        ) as vo:
            self.play(FadeIn(head), FadeIn(lines))
            self.play(FadeIn(mem), FadeIn(ptr))
            vo.wait_until("a")
            for k in range(1, 5):
                self.play(ptr.animate.next_to(mem[k], UP, buff=0.04), run_time=0.3)
            vo.wait_until("b")
            self.play(Create(bw), Create(bo), FadeIn(lab))
            self.play(Write(facts[0]))
            self.play(FadeIn(facts[1]))
            vo.wait_until("c")
            self.play(FadeIn(facts[2]))
        self.wait(0.3)
        self.clear_scene()

    # ------------------------------------------------------------------
    def mix(self):
        j = load("job")["chapter"]
        counts = sorted(j["counts"].items(), key=lambda kv: -kv[1])[:10]
        total = j["steps"]
        head = label(r"What a real program executes", font_size=38).to_edge(UP, buff=0.35)
        ax_w = 7.0
        bars = VGroup()
        for k, (op, n) in enumerate(counts):
            w = ax_w * n / counts[0][1]
            r = Rectangle(width=w, height=0.34, stroke_width=0, fill_color=COST, fill_opacity=0.8)
            name = Text(op, font="DejaVu Sans Mono", font_size=18, color=CODE)
            pct = label(rf"{100 * n / total:.1f}\%", font_size=18, color=GREY_B)
            row = VGroup(name, r, pct)
            name.move_to([-4.3, 2.0 - 0.42 * k, 0], aligned_edge=RIGHT)
            r.move_to([-4.1 + w / 2, 2.0 - 0.42 * k, 0])
            pct.next_to(r, RIGHT, buff=0.1)
            bars.add(row)
        cap = label(rf"the Job, \ version 0, \ on chapter 1 of \textit{{Pride and Prejudice}}: \ "
                    rf"{fmt(total)} instructions", font_size=22, color=GREY_A).to_edge(DOWN, buff=1.0)
        notes = VGroup(
            label(r"adds, \ compares and branches, \ loads: \ the common case", font_size=22, color=YES),
            label(r"multiplies and divides: \ never \ (Pebble has none yet)", font_size=22, color=GREY_B),
        ).arrange(RIGHT, buff=0.8).to_edge(DOWN, buff=0.4)
        with self.voiceover(
            "Which instructions does a real program actually run? <bookmark mark='a'/> Here is the Job, version zero, "
            "counting the words of the first chapter of Pride and Prejudice: eight hundred thousand instructions, "
            "sorted by kind. <bookmark mark='b'/> A quarter are add-immediates, mostly stepping pointers and counters. "
            "Then branches, loads, and jumps back to the top of a loop. Arithmetic beyond addition hardly appears. "
            "<bookmark mark='c'/> This is the evidence behind the design rule to make the common case fast: real "
            "programs mostly move data, compare it and branch, and that is what the hardware should do quickly."
        ) as vo:
            self.play(FadeIn(head))
            self.play(FadeIn(cap), LaggedStart(*[GrowFromEdge(b[1], LEFT) for b in bars], lag_ratio=0.1),
                      LaggedStart(*[FadeIn(b[0]) for b in bars], lag_ratio=0.1), run_time=2.4)
            vo.wait_until("a")
            self.play(LaggedStart(*[FadeIn(b[2]) for b in bars], lag_ratio=0.05))
            vo.wait_until("b")
            self.play(Indicate(bars[0], color=YES))
            vo.wait_until("c")
            self.play(FadeIn(notes))
        self.wait(0.3)
        self.clear_scene()
