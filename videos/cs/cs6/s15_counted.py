from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

import numpy as np

from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs3.s05_cmos import cmos_gate
from videos.cs.cs6.common import (BG, CODE, COST, CTRL, DATA, FUNC, HEAD, HIST, NO, PART, YES, Datapath, box, fmt,
                                  gate, load, say)


class Counted(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.blocks()
        self.missing()
        self.tower()

    def way_in(self):
        with self.voiceover(
            "Take the whole machine apart, and sort the pieces into piles on the floor. <bookmark mark='a'/> One "
            "pile for everything that does sums. One for everything that makes decisions. One for everything that "
            "carries a number from here to there. <bookmark mark='b'/> It's called a computer, so you'd expect "
            "the pile for computing to be the biggest. <bookmark mark='c'/> It isn't, by a long way. Before we "
            "count, guess which one is."
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(B.row(D.chip(2.4), B.arrow(), *[pix.box('', c, 40, w=0.8, h=0.8) for c in ('#5AC8FA', '#4CD98A', '#FF7A7A', '#FFD166')], buff=0.35), r"take it all apart"),
                B.Panel(B.row(B.named(pix.math(r'+', '#5AC8FA', 150), r'sums', GREY_A, 54), B.named(B.say_(r'?', '#4CD98A', 150), r'decisions', GREY_A, 54), B.named(B.say_(r'$\to$', '#FFD166', 150), r'carrying', GREY_A, 54), buff=1.5), r"three piles"),
                B.Panel(B.row(D.calculator(2.5), B.say_(r'biggest?', '#FFD166', 110), buff=0.9), r"surely the sums?"),
                B.Panel(B.row(B.crossed(D.calculator(2.5)), B.say_(r'?', '#FFD166', 160), buff=1.0), r"guess which one it is"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(14, r"The whole machine, \ counted", r"How big is a computer?", lit=(1975,), part=PART, said="Chapter fourteen. The whole machine, counted.")

    # ------------------------------------------------------------------
    def blocks(self):
        self.ask(r"Most of Pebble's 8{,}224 gates do what?", [r"arithmetic", r"choosing and moving data", r"control"], 1,
                 say="Pebble has eight thousand two hundred and twenty-four gates. Most of them do what?",
                 reveal="Choose and move data: multiplexers and the register file, more than the ALU.")
        cp = load("cpu")
        head = label(r"Where Pebble's gates go", font_size=38).to_edge(UP, buff=0.35)
        order = [("register read", r"register read ports", YES), ("write-back", r"write-back and register writes", YES),
                 ("ALU", r"ALU", FUNC), ("next pc", r"next pc: \ two adders, \ muxes", COST),
                 ("control", r"control", CTRL), ("immediate", r"immediates", HEAD)]
        tot = cp["gates"]
        scale = 7.4 / max(cp["blocks"].values())
        bars = VGroup()
        for k, (key, name, c) in enumerate(order):
            n = cp["blocks"][key]
            w = max(n * scale, 0.05)
            y = 1.9 - 0.62 * k
            r = Rectangle(width=w, height=0.42, stroke_width=0, fill_color=c, fill_opacity=0.75).move_to(
                [-3.2 + w / 2, y, 0])
            nl = label(name, font_size=20, color=c).move_to([-3.4, y, 0], aligned_edge=RIGHT)
            vl = label(rf"{fmt(n)} \ ({100 * n / tot:.0f}\%)", font_size=20, color=GREY_A).next_to(r, RIGHT, buff=0.12)
            bars.add(VGroup(nl, r, vl))
        tl = label(rf"{fmt(tot)} gates \ (AND, OR, NOT, XOR) \ and {cp['flip_flops']} flip-flops", font_size=26,
                   color=HEAD).to_edge(DOWN, buff=0.95)
        notes = label(r"most of the machine is moving data between registers, \ not computing on it", font_size=22,
                      color=GREY_A).to_edge(DOWN, buff=0.4)
        with self.voiceover(
            "Now count the whole machine. <bookmark mark='a'/> The biggest block is not the ALU. It is the register "
            "file's two read ports: thirty-two-bit multiplexer trees choosing among sixteen registers, about three "
            "thousand logic gates. The four hundred and eighty register-state inputs belong to storage and are "
            "excluded from that logic count. Next are the multiplexers that write a register or keep its value, then "
            "the ALU itself, the two adders and multiplexers that choose the next program counter, and finally the "
            "control unit, a few hundred gates, and the immediates, almost nothing. <bookmark mark='b'/> Eight "
            "thousand two hundred and twenty-four gates and five hundred and twelve flip-flops. Most of a processor, "
            "it turns out, is choosing and moving data, not computing on it."
        ) as vo:
            self.play(FadeIn(head), FadeIn(bars[0][0]), GrowFromEdge(bars[0][1], LEFT), FadeIn(bars[0][2]))
            vo.wait_until("a")
            self.play(LaggedStart(*[AnimationGroup(FadeIn(b[0]), GrowFromEdge(b[1], LEFT), FadeIn(b[2]))
                                  for b in bars[1:]], lag_ratio=0.35), run_time=2.4)
            vo.wait_until("b")
            self.play(FadeIn(tl))
            self.play(FadeIn(notes))
        self.wait(0.3)
        self.clear_scene()


    # ------------------------------------------------------------------
    def missing(self):
        with self.voiceover(
            "Pebble is a complete computer, but a modest one, and the next acts add what real processors have. "
            "<bookmark mark='a'/> Pipelines and then out-of-order execution, to work on many instructions at once. "
            "Multiplication, division and floating point, from Part 4's circuits. <bookmark mark='b'/> Caches, so that "
            "most memory accesses never leave the chip. Several cores, and the surprisingly deep problem of letting them "
            "share memory. And privilege levels and virtual memory, so that an operating system can keep programs from "
            "trampling each other. <bookmark mark='c'/> Each of these keeps the contract of the instruction set. The "
            "Job's program will not change for the next three parts; only the machine under it will."
        ) as vo:
            B.storyboard(self, vo, ["Pipelines and then", "Multiplication, division", "Caches, so", "Several cores", "And privilege levels", "c"], [
                B.Panel(D.laptop(3.0), r"complete, but modest"),
                B.Panel(B.pic("pipeline"), r"many instructions at once"),
                B.Panel(B.pair(pix.math(r"\times \;\; \div"), pix.math("3.14"), h=2.6, w=3.6, buff=0.7), r"more arithmetic"),
                B.Panel(B.pair(D.folder(2.2), D.chip(1.6), h=2.6, w=3.6, buff=0.7), r"memory kept close"),
                B.Panel(B.pair(D.chip(1.4), D.chip(1.4, "#5BA8FF"), D.chip(1.4, "#5BC98C"), h=2.2, w=3.0, buff=0.6), r"several cores"),
                B.Panel(B.pair(B.pic("lock"), B.pic("two_docs"), h=2.6, w=3.6, buff=0.7), r"programs kept apart"),
                B.Panel(B.then(B.pair(B.pic("code_page")), B.pair(D.chip(1.6))), r"the program stays; the machine changes"),
            ])
        self.clear_scene()

    # ------------------------------------------------------------------
    def tower(self):
        head = label(r"Down the tower, \ and back", font_size=38).to_edge(UP, buff=0.35)
        dp = Datapath().scale(0.8).shift(DOWN * 0.3)
        alu = dp.blocks["alu"]
        # level 2: the ALU's adder, bit by bit
        bits = VGroup(*[box(0.8, 0.8, rf"\Sigma_{{{k}}}", FUNC, 22) for k in range(8)]).arrange(LEFT, buff=0.15)
        bits.move_to(DOWN * 0.2)
        carry = VGroup(*[Arrow(bits[k].get_left(), bits[k + 1].get_right(), buff=0.02, color=COST, stroke_width=2,
                               max_tip_length_to_length_ratio=0.4) for k in range(7)])
        bl = label(r"the ALU's adder: \ one full adder per bit \ (Part 4)", font_size=24, color=FUNC).next_to(
            bits, DOWN, buff=0.5)
        # level 3: a full adder in gates
        g1, g2 = gate("XOR", size=0.8).move_to(LEFT * 1.6 + UP * 0.6), gate("XOR", size=0.8).move_to(RIGHT * 0.8 +
                                                                                                    UP * 0.4)
        g3, g4 = gate("AND", size=0.8).move_to(LEFT * 1.6 + DOWN * 0.9), gate("AND", size=0.8).move_to(RIGHT * 0.2 +
                                                                                                    DOWN * 0.8)
        g5 = gate("OR", size=0.8).move_to(RIGHT * 2.2 + DOWN * 0.9)
        fa = VGroup(g1, g2, g3, g4, g5)
        fl = label(r"one full adder: \ five gates \ (Part 4)", font_size=24, color=GREY_A).next_to(fa, DOWN, buff=0.5)
        # level 4: a NAND gate in transistors
        cm = cmos_gate("NAND", center=ORIGIN + DOWN * 0.2, s=0.85).scale(0.85)
        cl = label(r"each gate: \ a few NANDs; \ each NAND: \ four transistors \ (Part 3)", font_size=24,
                   color=GREY_A).to_edge(DOWN, buff=0.3)
        up = label(r"and back up: \ transistors, \ gates, \ adders, \ an ALU, \ a computer", font_size=26,
                   color=HEAD).to_edge(DOWN, buff=0.3)
        with self.voiceover(
            "Before we leave Act One, take the trip down the tower once, all the way. <bookmark mark='a'/> Here is "
            "Pebble's datapath. Pick the ALU, and look inside. <bookmark mark='b'/> Its adder is a row of full adders,"
            " one per bit, with carries rippling between them, or racing through a prefix tree, as in Part 4. "
            "<bookmark mark='c'/> Pick one full adder: five gates. <bookmark mark='d'/> Pick one gate, built as NANDs,"
            " and one NAND is four transistors, two pulling the output up and two pulling it down, as in Part 3. "
            "<bookmark mark='e'/> And back up again: transistors make gates, gates make adders, adders make an ALU, "
            "and an ALU, registers and a little control make a computer that runs programs within its instruction set "
            "and available memory. Every layer of that tower, in this series, is code you can read and run."
        ) as vo:
            self.play(FadeIn(head))
            self.play(FadeIn(dp))
            vo.wait_until("a")
            self.play(Indicate(alu, color=HEAD, scale_factor=1.15))
            vo.wait_until("b")
            self.play(FadeOut(dp, scale=2.0), FadeIn(bits, scale=0.4), run_time=1.2)
            self.play(LaggedStart(*[GrowArrow(c) for c in carry], lag_ratio=0.15), FadeIn(bl))
            vo.wait_until("c")
            self.play(Indicate(bits[3], color=HEAD, scale_factor=1.3), run_time=0.5)
            self.play(FadeOut(VGroup(bits, carry, bl), scale=2.0), FadeIn(fa, scale=0.4), run_time=1.0)
            self.play(FadeIn(fl), run_time=0.5)
            vo.wait_until("d")
            self.play(Indicate(g1, color=HEAD, scale_factor=1.3))
            self.play(FadeOut(VGroup(fa, fl), scale=2.0), FadeIn(cm, scale=0.4), run_time=1.2)
            self.play(FadeIn(cl))
            vo.wait_until("e")
            self.play(FadeOut(VGroup(cm, cl), scale=0.3), run_time=0.8)
            dp2 = Datapath().scale(0.8).shift(DOWN * 0.3)
            self.play(FadeIn(dp2, scale=0.3), FadeIn(up), run_time=1.4)
        self.wait(0.3)
        self.clear_scene()
