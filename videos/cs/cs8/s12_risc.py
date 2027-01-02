from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

import numpy as np

from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs8.common import (BG, CODE, COST, CTRL, DATA, FUNC, HEAD, HIST, INF, KIND_COLOR, NO, PART, YES, box,
                                  fmt, load, mono)


class Risc(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.history()
        self.mix()
        self.today()

    def way_in(self):
        with self.voiceover(
            "Ask a friend to make tea, and two words will do. <bookmark mark='a'/> Ask a robot, and you may need "
            "twenty: walk to the kettle, pick it up, turn on the tap. <bookmark mark='b'/> The short order looks "
            "faster. But somebody still has to walk to the kettle, and the simple steps are easy to do at top "
            "speed. <bookmark mark='c'/> People who design processors argued about this for years."
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(B.row(D.person(2.2), B.pic('speech', 1.7), B.arrow(), B.pic('teacup', 2.2), buff=0.6), r"make tea"),
                B.Panel(B.row(B.pic('robot_head', 2.3), pix.over(*[pix.box(t, '#5AC8FA', 44, w=3.6, h=0.8) for t in (r'walk', r'pick up', r'turn on')], buff=0.18), buff=0.9), r"walk, pick up, turn on, \dots"),
                B.Panel(B.row(D.tap(2.0), B.pic('steps', 2.2), B.pic('clock', 2.1), buff=0.9), r"somebody still does the steps"),
                B.Panel(B.row(D.person(2.3, '#5AC8FA'), B.pic('swap', 1.9), D.person(2.3, '#FF7A7A'), buff=0.8), r"years of argument"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(11, r"RISC and CISC", r"Should instructions be simple, \ or powerful?", lit=(1980, 2017), extra=((1980, r"Patterson and Ditzel"), (2017, r"Turing Award: \ Hennessy, \ Patterson")), part=PART, said="Chapter eleven. RISC and CISC.")

    # ------------------------------------------------------------------
    def history(self):
        head = label(r"The argument", font_size=40).to_edge(UP, buff=0.35)
        law = MathTex(r"T", r"=", r"N", r"\times", r"\text{CPI}", r"\times", r"t_{\text{clk}}", font_size=48).move_to(
            UP * 1.7)
        cisc = VGroup(label(r"CISC \ (VAX, \ 1977)", font_size=26, color=INF),
                      label(r"powerful instructions: \ fewer of them", font_size=22, color=GREY_A),
                      label("implementation-dependent latency; \\ direct hardware or microcode", font_size=22, color=GREY_A)).arrange(
            DOWN, buff=0.15)
        risc = VGroup(label(r"RISC \ (IBM 801, \ Berkeley RISC, \ Stanford MIPS)", font_size=26, color=YES),
                      label(r"simple instructions: \ more of them", font_size=22, color=GREY_A),
                      label("pipelined throughput differs from each operation latency", font_size=22, color=GREY_A)).arrange(
            DOWN, buff=0.15)
        cols = VGroup(cisc, risc).arrange(RIGHT, buff=1.2).move_to(DOWN * 0.3)
        arrows = VGroup(Arrow(cisc.get_top(), law[2].get_bottom(), buff=0.15, color=INF, stroke_width=3),
                        Arrow(risc.get_top(), law[4].get_bottom(), buff=0.15, color=YES, stroke_width=3))
        who = label(r"John Cocke (IBM, \ 1970s); \ David Patterson and David Ditzel (1980); \ John Hennessy (1981)",
                    font_size=22, color=HIST).to_edge(DOWN, buff=0.45)
        with self.voiceover(
            
            "Back to the iron law: how many instructions, how many cycles each, how long a cycle. <bookmark "
            "mark='a'/> One camp said: make each instruction do a lot. Then you need fewer. <bookmark mark='b'/> "
            "That's CISC. A single instruction may set off a whole series of small steps inside. <bookmark "
            "mark='c'/> The other camp said: keep them simple and regular, and the pipeline can start a new one "
            "every cycle. You'll need more of them, but they'll fly. That's RISC, and it leaned on good "
            "compilers. <bookmark mark='d'/> The idea grew up at IBM, Berkeley and Stanford. And nobody won by "
            "slogan. They measured real programs, and looked at all three numbers together."
        ) as vo:
            self.play(FadeIn(head))
            self.play(Write(law))
            vo.wait_until("a")
            vo.wait_until("b")
            self.play(FadeIn(cisc), GrowArrow(arrows[0]))
            vo.wait_until("c")
            self.play(FadeIn(risc), GrowArrow(arrows[1]))
            vo.wait_until("d")
            self.play(FadeIn(who))
        self.wait(0.3)
        self.clear_scene()

    # ------------------------------------------------------------------
    def mix(self):
        d = load("risc")
        head = label(r"The Job, \ as a RISC program", font_size=36).to_edge(UP, buff=0.35)
        n = d["instructions"]
        order = [("alu", r"arithmetic"), ("branch", r"branches"), ("load", r"loads"), ("jump", r"jumps"),
                 ("store", r"stores")]
        bar = VGroup()
        x = 0
        W = 11.0
        for k, nm in order:
            w = W * d["mix"][k] / n
            r = Rectangle(width=w, height=0.8, stroke_color=BG, stroke_width=2, fill_color=KIND_COLOR[k],
                          fill_opacity=0.75).move_to([x + w / 2, 0, 0])
            t = label(rf"{nm} \\ {100 * (d['mix'][k] / n):.0f}\%", font_size=20 if w > 1 else 14, color=WHITE).move_to(r)
            if w < 0.8:
                t = label(rf"{nm} {100 * (d['mix'][k] / n):.1f}\%", font_size=16, color=KIND_COLOR[k]).next_to(r, UP, buff=0.1)
            bar.add(VGroup(r, t))
            x += w
        bar.move_to(UP * 1.2)
        cap = note(rf"{n:,} instructions run; \ {d['static_instructions']} in the program, \ {d['code_bytes']} bytes",
                   font_size=20).next_to(bar, UP, buff=0.35)
        ex = VGroup(mono("lw   t1, 4(t0)", 22), mono("bne  t1, a1, next", 22)).arrange(DOWN, aligned_edge=LEFT, buff=0.1)
        x86 = VGroup(mono("cmp  ecx, [rax+4]", 22, color=INF),
                     mono("jne  next", 22, color=INF)).arrange(DOWN, aligned_edge=LEFT, buff=0.1)
        arr = MathTex(r"\longrightarrow", font_size=40, color=GREY_C)
        row = VGroup(ex, arr, x86).arrange(RIGHT, buff=0.4).move_to(DOWN * 0.6)
        fold = label(rf"{d['foldable_loads']:,} of {d['loads']:,} loads: local use/death candidates \\ "
                     r"compare plus jump still counts as two; no instruction savings established",
                     font_size=23, color=HEAD).to_edge(DOWN, buff=0.5)
        with self.voiceover(
            
            "Here's what the Job is made of. <bookmark mark='a'/> Mostly arithmetic, branches and loads, with "
            "some jumps. <bookmark mark='b'/> Pebble loads a length, then compares it and branches. An x86 chip "
            "can compare straight from memory, in a single instruction. But it still needs the jump after it. So "
            "that's two instructions on both sides. <bookmark mark='c'/> About fifty-nine percent of the Job's "
            "loads look like this one: the next instruction uses the number, and then it's finished with. That "
            "doesn't mean that they'd all disappear on an x86. To know that, you'd have to translate the program "
            "and count."
        ) as vo:
            self.play(FadeIn(head), FadeIn(cap))
            self.play(LaggedStart(*[FadeIn(b) for b in bar], lag_ratio=0.2))
            vo.wait_until("a")
            vo.wait_until("b")
            self.play(FadeIn(ex))
            self.play(GrowFromCenter(arr), FadeIn(x86))
            vo.wait_until("c")
            self.play(FadeIn(fold))
        self.wait(0.3)
        self.clear_scene()


    # ------------------------------------------------------------------
    def today(self):
        self.ask(r"How does a modern x86 core run x86 instructions?", [r"directly, as written",
                 r"translated into simpler internal operations"], 1,
                 say="Inside a modern x86 core, how are its complicated instructions executed?",
                 reveal="Mostly translated into simpler internal operations, which the out-of-order core schedules.")
        with self.voiceover(
            
            "Why do instruction sets live so long? <bookmark mark='a'/> Because of the software. Nobody wants to "
            "write it all again. <bookmark mark='b'/> Arm is in phones, laptops and servers, in many different "
            "shapes. <bookmark mark='c'/> RISC-V is open: you can build it without paying for the instructions "
            "themselves. <bookmark mark='d'/> MIPS and other designs taught a whole generation how a processor "
            "works. Across these families the rule is the same. Don't trust the label. Run the program on the "
            "chip, and measure."
        ) as vo:
            B.storyboard(self, vo, ["b", "c", "MIPS and other", "Across these families"], [
                B.Panel(B.then(B.pair(B.pic("code_page")), B.pair(D.chip(1.6), D.chip(1.6, "#5BA8FF"))), r"software outlives the chip"),
                B.Panel(B.pair(D.phone(2.4), D.laptop(2.4), D.server_rack(2.4), h=2.2, w=3.0, buff=0.6), r"Arm: many markets"),
                B.Panel(B.pair(pix.box("RISC-V", "#5BC98C", 60), B.crossed(D.price_tag("fee", 1.6)), h=2.6, w=3.6, buff=0.7), r"RISC-V: no licence fee for the instructions"),
                B.Panel(B.pair(D.book(1.8), pix.box("MIPS", "#B79CFF", 60), h=2.6, w=3.6, buff=0.7), r"MIPS taught a generation"),
                B.Panel(B.pair(B.pic("clock"), D.scales(2.4), h=2.6, w=3.6, buff=0.7), r"don't trust the label: measure"),
            ])
        self.clear_scene()
