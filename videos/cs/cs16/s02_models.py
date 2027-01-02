from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

import numpy as np

from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs16.common import (CODE, COST, CTRL, DATA, FUNC, HEAD, LAM, NO, PART, YES, code, load, mono, words)


class Models(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.ram()
        self.pitfall()
        self.others()

    def way_in(self):
        with self.voiceover(
            "How long is the trip to your aunt's? One friend says two hours. Another says thirty pounds. "
            "<bookmark mark='a'/> A third says four changes of train. <bookmark mark='b'/> They're all right, but "
            "they aren't counting the same thing. <bookmark mark='c'/> To say that one method is quicker than "
            "another, we must agree on what to count. So what is one step?"
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(B.row(B.pic('clock', 2.3), B.say_(r'or', '#FFFFFF', 70), B.pic('wallet', 2.3), buff=0.8), r"two hours, or thirty pounds"),
                B.Panel(B.row(D.locomotive(2.4), B.say_(r'$\times\; 4$', '#FFD166', 140), buff=0.6), r"or four changes"),
                B.Panel(B.row(B.say_(r'2', '#5AC8FA', 140), B.say_(r'30', '#FFD166', 140), B.say_(r'4', '#4CD98A', 140), buff=1.0), r"three right answers"),
                B.Panel(picture("steps > ?"), r"what is one step?"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(1, r"What counts as a step", r"How do we measure an algorithm, not a machine?", lit=(1963,), extra=((1963, r"Shepherdson and Sturgis: \ register machines"),), part=PART, said="Chapter one. What counts as a step.")

    def ram(self):
        head = label(r"The RAM: \ a machine for counting", font_size=34).to_edge(UP, buff=0.3)
        cells = VGroup(*[VGroup(Rectangle(width=0.9, height=0.5, color=GREY_B, stroke_width=1.5),
                                mono(str(v), 16, WHITE)) for v in (7, 3, 0, 12, 5, 9, 1, 4)])
        for c in cells:
            c[1].move_to(c[0])
        cells.arrange(RIGHT, buff=0).move_to(UP * 1.4)
        addr = VGroup(*[mono(str(k), 13, GREY_B).next_to(c, UP, buff=0.08) for k, c in enumerate(cells)])
        cpu = VGroup(RoundedRectangle(width=2.6, height=1.0, corner_radius=0.12, color=DATA, stroke_width=2),
                     label(r"one instruction, \ one step", font_size=20, color=DATA))
        cpu[1].move_to(cpu[0])
        cpu.next_to(cells, DOWN, buff=0.8)
        ar = DoubleArrow(cpu.get_top(), cells[3].get_bottom(), buff=0.08, color=GREY_B, stroke_width=2,
                         tip_length=0.14)
        pts = VGroup(
            label(r"the \textbf{RAM}: \ memory cells with addresses; \ read, \ write, \ add, \ compare, \ jump: "
                  r"\ each one step", font_size=21, color=GREY_A),
            label(r"the \textbf{word-RAM}: \ a cell holds $w$ bits, \ with $w \ge \log_2 n$ \ (enough to hold an "
                  r"address)", font_size=21, color=GREY_A),
            label(r"Pebble is one: \ 32-bit words, \ and instructions that cost a cycle or a few", font_size=21,
                  color=YES),
            label(r"state the word width and allowed operations; \ count within that model",
                  font_size=21, color=HEAD),
        ).arrange(DOWN, buff=0.15).to_edge(DOWN, buff=0.4)
        with self.voiceover(
            (
            
            
            "So let's agree on what a step is. <bookmark mark='a'/> Here's our counting machine, called a RAM. It "
            "has numbered boxes for memory, and a short list of things it can do: read, write, add, compare, "
            "jump. Each costs one step. <bookmark mark='b'/> One more rule: a box holds only so many bits, called "
            "w. That has to be enough to write down where things are, so it grows a little as the input grows. "
            "<bookmark mark='c'/> Pebble is a machine like that, with thirty-two bits in a box. <bookmark "
            "mark='d'/> Now we can count, and compare two methods fairly. Seconds are another matter."
        )
        ) as vo:
            self.play(FadeIn(head), FadeIn(cells), FadeIn(addr), FadeIn(cpu), GrowArrow(ar))
            vo.wait_until("a")
            self.play(FadeIn(pts[0]))
            vo.wait_until("b")
            self.play(FadeIn(pts[1]))
            vo.wait_until("c")
            self.play(FadeIn(pts[2]))
            vo.wait_until("d")
            self.play(FadeIn(pts[3]))
        self.wait(0.3)
        self.clear_scene()

    def pitfall(self):
        self.ask(r"Start from 3 and square it, $n$ times. \\ The result has about how many digits?",
                 [r"about $n$", r"about $2^n$"], 1,
                 say="Start from three and square it n times. A machine that charges one step per multiplication says n steps. "
                     "How many digits does the answer have?",
                 reveal="About two to the n. That's why a fair cost model bounds the size of a word.")
        d = load("ram")
        head = label(r"The pitfall of unit cost", font_size=34).to_edge(UP, buff=0.3)
        src = code(["x = 3", "repeat n times:", "    x = x * x        # one step?"], size=20,
                   color=CODE).to_edge(LEFT, buff=0.7).shift(UP * 1.6)
        rows = [r for r in d["rows"] if r["step"] >= 8]
        ax = Axes(x_range=[8, rows[-1]["step"] + 1, 2], y_range=[-7, 1, 2], x_length=6.0, y_length=3.6,
                  axis_config={"color": GREY_D, "include_numbers": False, "include_tip": False},
                  x_axis_config={"include_ticks": False}).to_edge(RIGHT, buff=0.6).shift(DOWN * 0.4)
        ax.x_axis.shift(ax.c2p(8, -7) - ax.x_axis.n2p(8))        # time runs up from a tenth of a microsecond
        pts = [ax.c2p(r["step"], np.log10(max(r["seconds"], 1e-7))) for r in rows]
        line = VMobject(color=NO, stroke_width=3).set_points_as_corners(pts)
        dots = VGroup(*[Dot(p, radius=0.05, color=NO) for p in pts])
        yt = VGroup(*[label(t, font_size=15, color=GREY_B).next_to(ax.c2p(8, v), LEFT, buff=0.1)
                      for v, t in ((-6, r"1 $\mu$s"), (-3, r"1 ms"), (0, r"1 s"))])
        xt = VGroup(*[mono(str(k), 14, GREY_B).next_to(ax.c2p(k, -7), DOWN, buff=0.08) for k in (8,12,16,20)])
        xl = label(r"squaring number", font_size=17, color=GREY_B).next_to(xt, DOWN, buff=0.12)
        yl = label(r"time for that one multiplication, \ CPython, \ this machine", font_size=17,
                   color=GREY_B).next_to(ax, UP, buff=0.1)
        last = d["rows"][-1]
        pts2 = VGroup(
            label(r"after $n$ squarings, \ $x = 3^{2^n}$ \ has about $1.6 \cdot 2^n$ bits", font_size=21, color=GREY_A),
            label(rf"step {last['step']}: \ a {words(last['bits'])}-bit number, \ "
                  rf"{human_time(last['seconds'])} for one ``step''", font_size=21, color=NO),
            VGroup(label(r"a unit-cost RAM with unbounded words", font_size=20, color=HEAD),
                   label(r"hides operand growth; \ multiword arithmetic needs its own cost", font_size=20,
                         color=HEAD)).arrange(DOWN, aligned_edge=LEFT, buff=0.08),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.16).to_edge(LEFT, buff=0.7).shift(DOWN * 0.6)
        if pts2.width > 5.4:
            pts2.scale_to_fit_width(5.4)
        with self.voiceover(
            (
            
            "Why that rule about the boxes? <bookmark mark='a'/> Start with three and square it, again and again. "
            "After n squarings, the number has about one point six times two to the n bits. Call each squaring "
            "one step, and you've hidden something enormous. <bookmark mark='b'/> Here are real timings in "
            "Python. At first they hardly change, because the numbers are small. Then they take off. <bookmark "
            "mark='c'/> So one step may only touch a few boxes. Multiplying huge numbers has to pay its own way."
        )
        ) as vo:
            self.play(FadeIn(head), FadeIn(src))
            vo.wait_until("a")
            self.play(FadeIn(pts2[0]))
            vo.wait_until("b")
            self.play(Create(ax), FadeIn(yt), FadeIn(xt), FadeIn(xl), FadeIn(yl))
            self.play(Create(line), FadeIn(dots), FadeIn(pts2[1]), run_time=2)
            vo.wait_until("c")
            self.play(FadeIn(pts2[2]))
        self.wait(0.3)
        self.clear_scene()

    def others(self):
        with self.voiceover(
            (
            
            "You can choose to count other things. <bookmark mark='a'/> A Turing machine has only a tape. It's "
            "slower than our RAM, but not hopelessly: what's practical for one is practical for the other, as "
            "long as the boxes stay small. <bookmark mark='b'/> We can count only comparisons: how often do we "
            "ask which of two is bigger? We'll need that soon. <bookmark mark='c'/> We can count only looks at "
            "memory, and let all the thinking be free. <bookmark mark='d'/> Or, for files on a disk, count only "
            "the blocks we fetch. <bookmark mark='e'/> So whenever somebody says an algorithm is fast, ask what "
            "they're charging for."
        )
        ) as vo:
            B.storyboard(self, vo, "abcde", [
                B.Panel(B.row(*[B.pic(n, 1.9) for n in ("tape", "weights", "pagetable", "disc")], buff=0.9), r"other ways to count", HEAD),
                B.Panel(B.row(pix.tape("1011", 2, side=0.95), label(r"$\approx$", font_size=120, color=LAM), D.laptop(2.6), buff=0.8), r"a Turing machine: slower, but only polynomially", LAM),
                B.Panel(B.row(pix.box("7", DATA, 80, w=1.5, h=1.5), label(r"$<$", font_size=130, color=YES), pix.box("9", DATA, 80, w=1.5, h=1.5), label(r"$?$", font_size=130, color=HEAD), buff=0.6), r"comparisons: pay for each question", DATA),
                B.Panel(B.row(pix.cells([""] * 7, color=GREY_B, lit=(4,), side=0.95), D.magnifier(0.8), buff=0.7), r"cell probes: pay only to look at memory", YES),
                B.Panel(B.row(B.pic("disc", 2.4), B.arrow(), pix.cells([""] * 4, colors=[CTRL] * 4, side=0.8), B.arrow(), D.laptop(2.2), buff=0.6), r"external memory: pay for each block moved", CTRL),
                B.Panel(B.row(D.price_tag("?", 2.0, HEAD), label(r"before the bound", font_size=76, color=HEAD), buff=0.8), r"say what you are charging for", HEAD),
            ])
        self.clear_scene()
