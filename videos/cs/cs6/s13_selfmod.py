from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

import numpy as np

from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from explainer.cs.pebble import isa as I
from videos.cs.cs6.common import (BG, CODE, COST, CTRL, DATA, FUNC, HEAD, HIST, NO, PART, YES, box, fmt, load,
                                  word_bits)


def mono(s, size=19, color=CODE):
    return Text(s, font="DejaVu Sans Mono", font_size=size, color=color)


class SelfMod(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.rewrite()
        self.why_not()

    def way_in(self):
        with self.voiceover(
            "Here's a strange recipe. Line one: add one spoon of sugar. <bookmark mark='a'/> Line two: take a "
            "pen, go back to line one, and change one to two. <bookmark mark='b'/> Line three: start again from "
            "the top. <bookmark mark='c'/> Next time round it says two spoons, and then three. The cook is "
            "following the recipe perfectly, and the recipe keeps changing. In a computer that isn't a joke. It "
            "used to be the normal way to work."
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(pix.mono('1  add 1 spoon', '#E9EDF3', 84), r"line one"),
                B.Panel(B.row(B.pic('quill', 2.2), B.say_(r'1', '#FF7A7A', 150), B.arrow(), B.say_(r'2', '#4CD98A', 150), buff=0.6), r"line two: change line one"),
                B.Panel(B.row(B.pic('repeat', 2.4), buff=0), r"line three: start again"),
                B.Panel(pix.over(pix.mono('1  add 1 spoon', '#5B6678', 64), pix.mono('1  add 2 spoons', '#8E9AAD', 64), pix.mono('1  add 3 spoons', '#4CD98A', 64), buff=0.3, align=LEFT), r"a recipe that rewrites itself"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(12, r"Code is data", r"What if a program rewrites itself?", lit=(1949,), part=PART, said="Chapter twelve. Code is data.")

    # ------------------------------------------------------------------
    def rewrite(self):
        self.ask(r"Why did EDSAC's programmers rewrite their own instructions?",
                 [r"to save memory", r"to step through an array", r"to hide their code"], 1,
                 say="Why did early programmers write programs that rewrote their own instructions?",
                 reveal="To step through an array: there was no other way to change an address.")
        d = load("programs")["selfmod"]
        head = label(r"Summing an array \ by rewriting an instruction", font_size=36).to_edge(UP, buff=0.35)
        src = [s_ for s_ in d["source"] if s_.strip() and not s_.strip().startswith("#")][:10]
        lines = VGroup(*[mono(s_.rstrip()[:58], 16) for s_ in src]).arrange(DOWN, aligned_edge=LEFT, buff=0.1)
        lines.move_to(LEFT * 3.0 + UP * 0.6)
        k_load = next(i for i, s_ in enumerate(src) if s_.strip().startswith("load:"))
        hl = SurroundingRectangle(lines[k_load], buff=0.05, color=HEAD, stroke_width=2)
        words = d["load_words"]
        arr = [3, 1, 4, 1, 5, 9, 2, 6]
        cells = VGroup(*[VGroup(Square(0.5, stroke_color=DATA, stroke_width=1.5),
                                MathTex(str(v), font_size=26, color=DATA)) for v in arr])
        for c in cells:
            c[1].move_to(c[0])
        cells.arrange(RIGHT, buff=0.04).move_to(RIGHT * 3.4 + UP * 1.6)
        al = label(r"the array", font_size=20, color=DATA).next_to(cells, UP, buff=0.12)
        wb = word_bits(words[0], I.fields(words[0]), cell=0.2, font_size=13, show_value=True).move_to(DOWN * 1.6)
        wl = label(r"the load instruction, \ as it sits in memory", font_size=20, color=HEAD).next_to(wb, UP,
                                                                                                   buff=0.15)
        total = ValueTracker(0)
        tv = always_redraw(lambda: MathTex(rf"\text{{sum}} = {int(total.get_value())}", font_size=32,
                                           color=YES).next_to(cells, DOWN, buff=0.45))
        ptr = Triangle(color=HEAD, fill_opacity=1).scale(0.1).rotate(PI).next_to(cells[0], UP, buff=0.05)
        with self.voiceover(
            "Because instructions are data, a program can change itself, and early programmers did it all the time. "
            "<bookmark mark='a'/> EDSAC had no way to say load the next element of an array: an instruction's address "
            "was fixed in the instruction. So to walk through an array, a program added one to the address inside its "
            "own load instruction, each time round the loop. <bookmark mark='b'/> Here is that trick on Pebble. The "
            "load reads the element at offset zero. Then the program loads the load instruction itself, as an "
            "ordinary word, adds four to it, which adds four to its offset field, and stores it back. "
            "<bookmark mark='c'/> Next time round, the same instruction reads the next element. Eight trips later the "
            "sum is thirty-one, on the emulator and on the gates."
        ) as vo:
            self.play(FadeIn(head), FadeIn(lines))
            self.play(FadeIn(cells), FadeIn(al), Create(hl))
            vo.wait_until("a")
            vo.wait_until("b")
            self.play(FadeIn(wb), FadeIn(wl), FadeIn(ptr))
            self.add(tv)
            vo.wait_until("c")
            run = 0
            for k in range(8):
                run += arr[k]
                self.play(ptr.animate.next_to(cells[k], UP, buff=0.05), Indicate(cells[k], color=YES),
                          total.animate.set_value(run), run_time=0.45)
                if k + 1 < len(words):
                    nw = word_bits(words[k + 1], I.fields(words[k + 1]), cell=0.2, font_size=13,
                                   show_value=True).move_to(wb)
                    self.play(Transform(wb, nw), Indicate(lines[k_load], color=HEAD), run_time=0.45)
        self.wait(0.3)
        self.clear_scene()

    # ------------------------------------------------------------------
    def why_not(self):
        with self.voiceover(
            "Self-modifying code has almost disappeared, for three reasons. <bookmark mark='a'/> The first was "
            "invented in 1949 at Manchester: the B-lines, the first index registers, which add a register to an "
            "instruction's address. Pebble's loads work this way, base plus offset, so the trick is unnecessary. "
            "<bookmark mark='b'/> The second is speed. Pipelined processors and caches fetch instructions long before "
            "they run, so a rewritten instruction may already be on its way in its old form. <bookmark mark='c'/> The "
            "third is security. Writable executable memory can make code injection easier. Many systems therefore "
            "restrict pages from being writable and executable at the same time: write xor execute, which Part 55 "
            "returns to. <bookmark mark='d'/> And yet the idea lives on, carefully fenced. A JavaScript engine with a "
            "just-in-time compiler compiles hot code to machine code while your page runs, writes it into memory as "
            "data, and only then flips that memory to executable. Code is data, still."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.row(B.pic("code_page", 2.2), B.pic("quill", 2.0), pix.cross(1.2), buff=0.8), r"code that rewrites itself: almost gone", HEAD),
                B.Panel(B.row(pix.mono("lw t0, 8(s0)", CODE, 80), B.arrow(), pix.math(r"s_0 + 8", HIST, 130), buff=0.7), r"1949: index registers made it needless", HIST),
                B.Panel(B.row(pix.box(r"new", YES, 60), pix.math(r"\neq", NO, 120), pix.box(r"old copy", NO, 60), B.arrow(), D.chip(2.0), buff=0.5), r"the old copy may already be on its way", GREY_A),
                B.Panel(B.row(pix.box(r"write", DATA, 76), pix.math(r"\text{or}", GREY_B, 80), pix.box(r"execute", CTRL, 76), B.pic("lock", 2.0), buff=0.5), r"a page may be one, not both at once", NO),
                B.Panel(B.row(B.named(B.pic("browser", 2.0), r"hot code", GREY_A, 50), B.arrow(), B.named(pix.box(r"write", DATA, 60), r"as data", GREY_A, 50), B.arrow(), B.named(pix.box(r"execute", CTRL, 60), r"as code", GREY_A, 50), buff=0.5), r"yet your browser does it, carefully fenced", YES),
            ])
        self.clear_scene()
