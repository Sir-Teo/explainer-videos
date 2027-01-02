from __future__ import annotations

import numpy as np

from explainer import storyboard as B
from explainer.boards import picture
from explainer.industry import draw as D
from explainer.cs import pics as pix
from explainer.cs import *  # noqa: F403
from videos.cs.cs5.common import (BG, CLOCK, CODE, COST, CTRL, DATA, FUNC, HEAD, INF, NO, PART, WIRE, YES, gate, load, wire,
                                  wave)


def cell(bit, size=0.55, col=DATA):
    b = Square(size, stroke_color=GREY_C, stroke_width=2, fill_color=BG, fill_opacity=1)
    return VGroup(b, MathTex(str(bit), font_size=30, color=col if bit else GREY_B).move_to(b))


class Lfsr(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.counters()
        self.lfsr()
        self.algebra()

    def way_in(self):
        with self.voiceover(
            "Press shuffle, and fifteen songs come out in a jumbled order, each of them once. <bookmark "
            "mark='a'/> You'd think the player needs a list, or a pair of dice. <bookmark mark='b'/> Suppose it "
            "has neither. It has four bits that slide along by one place, and a single gate. <bookmark mark='c'/> "
            "That's enough to visit all fifteen, never one twice, in an order that looks like chance. How can so "
            "little do so much?"
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(B.row(D.headphones(2.6), pix.mono('7 3 12 1 ...', '#FFD166', 84), buff=0.8), r"fifteen songs, shuffled"),
                B.Panel(B.row(B.table_(), B.say_(r'or', GREY_A, 70), B.pic('dice', 2.2), buff=0.8), r"a list, or dice?"),
                B.Panel(B.row(pix.cells((1, 0, 0, 0), side=1.2, size=70), B.say_(r'$+$', WHITE, 110), B.pic('gate', 2.0), buff=0.6), r"four bits and one gate"),
                B.Panel(B.row(B.say_(r'15', '#4CD98A', 180), pix.tick(1.3), buff=0.8), r"every one, exactly once"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(8, r"Counters and shift registers", r"What can a register do with almost no logic?", lit=(1954, 1967), part=PART, said="Chapter eight. Counters and shift registers.")

    # ------------------------------------------------------------------
    def counters(self):
        head = label(r"Two simple sequential circuits", font_size=38).to_edge(UP, buff=0.35)
        bits = [format(k, "04b") for k in range(16)]
        ctr = VGroup(*[MathTex(b, font_size=26, color=DATA) for b in bits]).arrange(DOWN, buff=0.05).move_to(LEFT * 4.4 + DOWN * 0.3)
        cl = label(r"a counter: \\ register $+ 1$ every cycle", font_size=24, color=GREY_A).next_to(ctr, RIGHT, buff=0.4)
        regs = VGroup(*[cell(b, col=YES) for b in (1, 0, 1, 1, 0, 0, 1, 0)]).arrange(RIGHT, buff=0.06).move_to(
            RIGHT * 2.6 + UP * 1.0)
        arrows = VGroup(*[Arrow(regs[i].get_right(), regs[i + 1].get_left(), buff=0.0, stroke_width=2, color=WIRE,
                                max_tip_length_to_length_ratio=0.5) for i in range(7)])
        sin = Arrow(regs[0].get_left() + LEFT * 0.6, regs[0].get_left(), buff=0, stroke_width=3, color=DATA)
        sl = label(r"a shift register: \ every bit moves one place per cycle", font_size=24, color=GREY_A).next_to(
            regs, DOWN, buff=0.35)
        uses = label(r"serial links \ (USB, \ PCIe, \ Ethernet) \ turn bytes into streams and back \\ with shift "
                     r"registers", font_size=22, color=HEAD).next_to(sl, DOWN, buff=0.4)
        with self.voiceover(
            "With registers and a clock, some useful circuits need almost no logic. <bookmark mark='a'/> A counter is "
            "a register whose next value is itself plus one: Part 4's adder, fed back. It steps through every number "
            "and wraps around, and it is how a processor keeps its place in a program. <bookmark mark='b'/> A shift "
            "register needs no logic at all: each flip-flop takes the value of its neighbour at every clock edge, so "
            "the whole pattern slides one place per cycle. Every serial link, USB, PCI Express, Ethernet, uses shift "
            "registers to turn parallel words into a stream of bits and back. And with one small change, a shift "
            "register becomes something remarkable."
        ) as vo:
            self.play(FadeIn(head), FadeIn(ctr), FadeIn(cl))
            vo.wait_until("a")
            self.play(Indicate(ctr, scale_factor=1.02))
            vo.wait_until("b")
            self.play(FadeIn(regs), Create(arrows), GrowArrow(sin), FadeIn(sl))
            self.play(FadeIn(uses))
        self.wait(0.3)
        self.clear_scene()

    # ------------------------------------------------------------------
    def lfsr(self):
        self.ask(r"A 4-bit linear-feedback shift register, from a nonzero seed. \\ States before it repeats?",
                 [r"4", r"15", r"16"], 1,
                 say="A four-bit feedback shift register, started anywhere but zero. How many states before it repeats?",
                 reveal="Fifteen: every pattern except all zeros.")
        d = load("lfsr")
        seq = d["seq4"]
        head = label(r"A linear-feedback shift register", font_size=38).to_edge(UP, buff=0.35)
        val = ValueTracker(0)
        x = gate("XOR", size=0.7).rotate(PI).move_to(LEFT * 2.5 + UP * 2.0)

        def regs_at(k):
            v = seq[k]
            bits = [(v >> i) & 1 for i in range(4)]
            g = VGroup(*[cell(b) for b in bits]).arrange(RIGHT, buff=0.12).move_to(LEFT * 1.6 + UP * 0.6)
            return g

        regs = regs_at(0)
        hi, lo = sorted([x.inp[0](), x.inp[1]()], key=lambda p: -p[1])
        taps = VGroup(
            VMobject(color=WIRE, stroke_width=2.5).set_points_as_corners(
                [regs[3].get_top(), [regs[3].get_x(), hi[1], 0], hi]),
            VMobject(color=WIRE, stroke_width=2.5).set_points_as_corners(
                [regs[2].get_top(), [regs[2].get_x(), lo[1], 0], lo]))
        tw = VGroup(Dot(taps[0].get_start(), radius=0.05, color=WIRE), Dot(taps[1].get_start(), radius=0.05, color=WIRE))
        o = x.out()
        fb = VMobject(color=HEAD, stroke_width=3).set_points_as_corners(
            [o, [regs[0].get_left()[0] - 0.45, o[1], 0], [regs[0].get_left()[0] - 0.45, 0.6, 0], regs[0].get_left()])
        fbt = Triangle(color=HEAD, fill_opacity=1, stroke_width=0).scale(0.07).rotate(-PI / 2).move_to(
            regs[0].get_left() + LEFT * 0.07)
        fb = VGroup(fb, fbt)
        shift_arrows = VGroup(*[Arrow(regs[i].get_right(), regs[i + 1].get_left(), buff=0.0, color=GREY_C,
                                      stroke_width=2, max_tip_length_to_length_ratio=0.5) for i in range(3)])
        taps.add(shift_arrows)
        idx = VGroup(*[MathTex(f"b_{i}", font_size=22, color=GREY_B).next_to(regs[i], DOWN, buff=0.12) for i in range(4)])
        hist = VGroup()
        for k, v in enumerate(seq[:15]):
            hist.add(MathTex(format(v, "04b")[::-1], font_size=22, color=DATA if k else HEAD))
        hist.arrange(DOWN, buff=0.04).move_to(RIGHT * 3.4 + DOWN * 0.2)
        hl = label(r"15 states, \ then it repeats", font_size=24, color=YES).next_to(hist, LEFT, buff=0.4)
        poly = MathTex(r"x^4 + x^3 + 1", font_size=34, color=CODE).move_to(LEFT * 2.4 + DOWN * 1.8)
        pl = label(r"every nonzero 4-bit pattern \ exactly once: \ period $2^4 - 1$", font_size=26,
                   color=HEAD).next_to(poly, DOWN, buff=0.3)
        with self.voiceover(
            "Take a four-bit shift register, and instead of feeding it from outside, feed it the exclusive-or of two "
            "of its own bits. <bookmark mark='a'/> Each clock cycle, the bits shift along, and the new bit is the "
            "exclusive-or of the last two. Start from one zero zero zero and watch the states. "
            "<bookmark mark='b'/> It runs through fifteen different patterns, every non-zero four-bit pattern exactly "
            "once, in a scrambled-looking order, before coming back to where it started. The all-zero state is the "
            "only one missing, since it would stay zero forever. <bookmark mark='c'/> This is a linear-feedback shift "
            "register, and the choice of taps corresponds to the polynomial x to the four plus x cubed plus one. "
            "With the wrong taps, the cycle would be shorter."
        ) as vo:
            self.play(FadeIn(head), FadeIn(regs), FadeIn(idx), FadeIn(x), Create(taps), Create(tw), Create(fb))
            vo.wait_until("a")
            for k in range(1, 6):
                self.play(Transform(regs, regs_at(k)), FadeIn(hist[k - 1]), run_time=0.6)
            vo.wait_until("b")
            self.play(LaggedStart(*[FadeIn(h) for h in hist[5:]], lag_ratio=0.15), FadeIn(hl), run_time=2.0)
            vo.wait_until("c")
            self.play(Write(poly), FadeIn(pl))
        self.wait(0.3)
        self.clear_scene()

    # ------------------------------------------------------------------
    def algebra(self):
        head = label(r"Why: \ arithmetic in $\mathrm{GF}(2^n)$", font_size=38).to_edge(UP, buff=0.35)
        lines = VGroup(
            label(r"read the register as a polynomial over $\{0, 1\}$, \ with $1 + 1 = 0$ \ (in its Galois wiring)",
                  font_size=25, color=GREY_A),
            MathTex(r"b_0 + b_1 x + b_2 x^2 + b_3 x^3", font_size=36, color=CODE),
            label(r"one clock step \ $=$ \ multiply by $x$, \ then reduce modulo $p(x) = x^4 + x^3 + 1$", font_size=25,
                  color=GREY_A),
        ).arrange(DOWN, buff=0.22).move_to(UP * 1.9)
        tail = VGroup(
            label(r"the states are the powers $1, x, x^2, x^3, \ldots$: \ the period is the order of $x$", font_size=25,
                  color=GREY_A),
            label(r"maximal period $2^n - 1$ \ $\iff$ \ $p$ is \textit{primitive}: \ $x$ generates every nonzero "
                  r"element", font_size=25, color=YES),
        ).arrange(DOWN, buff=0.22).to_edge(DOWN, buff=0.4)
        size, gap = 0.7, 0.15
        boxes = VGroup(*[Square(size, stroke_color=GREY_C, stroke_width=2) for _ in range(5)]).arrange(RIGHT, buff=gap)
        boxes.move_to(DOWN * 0.45 + RIGHT * 0.4)
        boxes[4].set_stroke(NO, opacity=0.8).set_fill(opacity=0)
        ghost = DashedVMobject(boxes[4].copy().set_stroke(NO), num_dashes=16)
        boxes.remove(boxes[4])
        pw = VGroup(*[MathTex(t, font_size=26, color=GREY_B).next_to(boxes[i], DOWN, buff=0.12) for i, t in
                      enumerate(("1", "x", "x^2", "x^3"))])
        pw4 = MathTex("x^4", font_size=26, color=NO).next_to(ghost, DOWN, buff=0.12)

        def bits_mob(v):
            return VGroup(*[MathTex(str(b), font_size=32, color=DATA if b else GREY_B).move_to(boxes[i]) for i, b in
                            enumerate(v)])

        state = [0, 0, 0, 1]
        bm = bits_mob(state)
        sl = MathTex(r"x^3", font_size=32, color=CODE).next_to(boxes, LEFT, buff=0.5)
        red = MathTex(r"x^4 \equiv x^3 + 1", font_size=30, color=NO).next_to(ghost, RIGHT, buff=0.35)
        with self.voiceover(
            
            "The explanation is a small, strange kind of arithmetic. There are only two numbers, and one plus one "
            "is zero. That's exactly what an exclusive-or gate does. <bookmark mark='a'/> Read the four bits as a "
            "polynomial: this many ones, this many x's, x squareds and x cubeds. It's easiest to see with the "
            "same gate wired slightly differently, in what's called the Galois form. <bookmark mark='b'/> Each "
            "tick multiplies the polynomial by x, so every bit moves up one place. If one falls off the top, a "
            "rule puts it back lower down: x to the four is x cubed plus one. It's like a clock, where going past "
            "twelve brings you back to one. <bookmark mark='c'/> So the register is simply counting through the "
            "powers of x, and it repeats when a power comes back to one. Both ways of wiring take equally long to "
            "repeat. <bookmark mark='d'/> With a well-chosen rule, called primitive, the powers of x reach every "
            "pattern except all zeros. Solomon Golomb worked this out in the 1950s, and these registers have been "
            "making codes, ciphers and test patterns ever since."
        ) as vo:
            self.play(FadeIn(head), FadeIn(lines[0]), FadeIn(lines[1]))
            vo.wait_until("a")
            self.play(Indicate(lines[1], scale_factor=1.03))
            self.play(FadeIn(boxes), FadeIn(pw), FadeIn(bm), FadeIn(sl))
            vo.wait_until("b")
            self.play(FadeIn(lines[2]), Create(ghost), FadeIn(pw4))
            moved = VGroup(*[bm[i].copy() for i in range(4)])
            self.play(*[m.animate.move_to(boxes[i + 1] if i < 3 else ghost) for i, m in enumerate(moved)],
                      FadeOut(bm), run_time=1.0)
            zero = MathTex("0", font_size=32, color=GREY_B).move_to(boxes[0])
            self.play(FadeIn(zero), Write(red))
            over = moved[3]
            c0, c3 = over.copy(), over.copy()
            self.play(c0.animate.move_to(boxes[0]).set_color(NO), c3.animate.move_to(boxes[3]).set_color(NO),
                      FadeOut(over), run_time=1.0)
            new = bits_mob([1, 0, 0, 1])
            sl2 = MathTex(r"x^4 = x^3 + 1", font_size=32, color=CODE).next_to(boxes, LEFT, buff=0.5)
            self.play(FadeOut(VGroup(zero, c0, c3, *moved[:3])), FadeIn(new), Transform(sl, sl2))
            vo.wait_until("c")
            self.play(FadeIn(tail[0]))
            # keep stepping: the register runs through the powers of x
            cur = [1, 0, 0, 1]
            for k in range(5, 8):
                top = cur[3]
                cur = [top, cur[0], cur[1], cur[2] ^ top]
                terms = [t for t, b in zip(("1", "x", "x^2", "x^3"), cur) if b][::-1]
                lab = MathTex(rf"x^{k} = " + " + ".join(terms), font_size=32, color=CODE).next_to(boxes, LEFT, buff=0.5)
                self.play(Transform(new, bits_mob(cur)), Transform(sl, lab), run_time=0.6)
                self.wait(0.4)
            vo.wait_until("d")
            self.play(FadeIn(tail[1]))
        self.wait(0.3)
        self.clear_scene()
