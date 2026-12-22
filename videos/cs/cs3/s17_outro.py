from __future__ import annotations

from explainer.endscreen import end_screen
from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

import numpy as np

from explainer import narration_credit
from explainer.cs import *  # noqa: F403
from videos.cs.cs3.common import COST, CTRL, DATA, HEAD, NO, PART, WIRE, YES, gate, load, nmos, pmos, wire


def tile(content, caption, color, TW=3.6, TH=2.3):
    box = RoundedRectangle(width=TW + 0.3, height=TH + 0.75, corner_radius=0.15, stroke_color=GREY_D, stroke_width=1.5,
                           fill_color="#121722", fill_opacity=1)
    if content.width > TW:
        content.scale_to_fit_width(TW)
    if content.height > TH:
        content.scale_to_fit_height(TH)
    content.move_to(box.get_center() + UP * 0.25)
    cap = label(caption, font_size=22, color=color).move_to(box.get_bottom() + UP * 0.3)
    return Group(box, content, cap)


class Outro(WatchScene):
    def construct(self):
        self.recap()
        self.payoffs()
        self.problems()
        self.next_time()
        self.references()
        end_screen(self)

    def recap(self):
        d = load("cmos")
        vin, vout = np.asarray(d["vin"]), np.asarray(d["vout"])
        ax = Axes(x_range=[0, 1, 0.5], y_range=[0, 1, 0.5], x_length=2.2, y_length=2.0, tips=False,
                  axis_config={"color": GREY_D})
        curve = VGroup(ax, VMobject(color=CTRL, stroke_width=3).set_points_as_corners(
            [ax.c2p(x, y) for x, y in zip(vin[::8], vout[::8])]))
        nand = gate("NAND", size=1.0)
        eq = MathTex(r"x\,y \leftrightarrow \text{series}", r"\\ x + y \leftrightarrow \text{parallel}", font_size=30,
                     color=DATA)
        kmap = MathTex(r"f = A'D' + B'D' + BD", font_size=30, color=YES)
        bdd = MathTex(r"2k + 2 \ \text{vs} \ 2^{k+1}", font_size=34, color=COST)
        count = MathTex(r"\approx 2^n / n", font_size=44, color=NO)
        tiles = Group(
            tile(eq, r"Shannon: \ circuits are expressions", DATA),
            tile(curve, r"the CMOS inverter restores", CTRL),
            tile(nand, r"NAND alone is complete", YES),
            tile(kmap, r"maps and normal forms", YES),
            tile(bdd, r"BDDs: \ order matters", COST),
            tile(count, r"most functions are huge", NO),
        ).arrange_in_grid(rows=2, cols=3, buff=(0.35, 0.35)).move_to(DOWN * 0.2)
        head = label(rf"Part {PART}: \ Logic from Switches", font_size=38).to_edge(UP, buff=0.3)
        with self.voiceover(
            "What we built in this part. Shannon's dictionary, which turns switching circuits into Boole's algebra and "
            "back. The transistor as a switch, and the CMOS inverter, whose steep curve throws noise away at every "
            "stage. NAND and NOR in four transistors each, and the proof that NAND alone builds everything. Normal "
            "forms, maps and decision diagrams, the ways to write a function down and to shrink it. And Shannon's "
            "counting argument: almost every function needs an enormous circuit, though nobody can name one."
        ):
            self.play(FadeIn(head))
            self.play(LaggedStart(*[FadeIn(t, shift=UP * 0.15) for t in tiles], lag_ratio=0.25), run_time=4.0)
        self.wait(0.5)
        self.clear_scene()
        self.checkpoint(
            [(r"Switches in series compute...?", r"AND; in parallel, OR"),
             (r"Most functions of $n$ inputs need about how many gates?", r"$2^n / n$: Shannon's counting argument")],
            narration="Last checkpoint. Switches in series compute what? And how many gates does almost every function need?",
            answers_narration="Series is and, parallel is or. And about two to the n over n gates, by Shannon's counting.")

    def payoffs(self):
        card = payoff_card([
            (r"NAND, \ multiplexers, \ decoders", [4, 5, 6]),
            (r"depth and the critical path", [4, 5, 7]),
            (r"$P \approx \alpha C V^2 f$", [7, 10]),
            (r"BDDs and equivalence checking", [54]),
            (r"circuit lower bounds", [26, 27]),
            (r"reversible gates", [53]),
        ], font_size=26)
        with self.voiceover(
            "Where this comes back. Gates, multiplexers and decoders build the adders of Part 4, the memories of Part "
            "5 and Pebble itself in Part 6. Depth and the critical path decide how fast those circuits run, and Part "
            "7's pipeline exists to shorten it. The power formula explains Part 10's turn to many cores. Decision "
            "diagrams come back in Part 54 to check hardware and software, circuit lower bounds in Parts 26 and 27, "
            "and reversible gates in Part 53's quantum computer."
        ):
            self.play(FadeIn(card.head), LaggedStart(*[FadeIn(r, shift=RIGHT * 0.15) for r in card.rows],
                                                     lag_ratio=0.3), run_time=3.0)
        self.wait(0.5)
        self.clear_scene()


    def problems(self):
        ps = problem_set([
            r"Show that NOR alone is complete: \ build NOT, OR and AND from NOR gates, \ with as few as you can.",
            r"Use Post's test to show that $\{\textsc{xor}, \textsc{and}\}$ is not complete, \ but $\{\textsc{xor}, "
            r"\textsc{and}, 1\}$ is.",
            r"Find a minimal sum of products for $f = \sum m(1, 3, 4, 5, 9, 11, 12, 13)$ \ with a Karnaugh map.",
            r"How many Boolean functions of 3 inputs are there? \ How many of them are monotone?",
            r"$f = x\bar y + y z$ \ with $x = z = 1$: \ which input change causes a glitch, \ and what term removes it?",
            r"\textit{Build.} \ With \texttt{explainer/cs/pebble/hdl.py}, \ build a 4-to-1 multiplexer from NAND gates "
            r"only, \ verify it on all 64 inputs, \ and compare your count with \texttt{to\_nand()}.",
            r"$\bigstar$ \textit{Research.} \ Extend \texttt{compute\_census} to all 65{,}536 functions of four inputs "
            r"\ and recover Knuth's maximum of 7 gates. \ Open: \ is the Minimum Circuit Size Problem NP-complete?",
        ], font_size=22)
        with self.voiceover(
            "Seven problems, with full solutions in the part's notes. Pause on any of them. The sixth is a build "
            "problem: it asks you to use this series' hardware library yourself. The last, marked with a star, is a "
            "research problem: a computation that took Knuth real ingenuity, and a question nobody can answer."
        ):
            self.play(FadeIn(ps.head), LaggedStart(*[FadeIn(r) for r in ps.rows], lag_ratio=0.3), run_time=3.0)
        self.wait(6.0)
        self.clear_scene()

    def next_time(self):
        with self.voiceover(
            "Next time: arithmetic. With gates in hand, we teach them to count. <bookmark mark='a'/> A half adder, a full adder, and a "
            "ripple of them that adds numbers of any length, slowly; <bookmark mark='b'/> then the tricks that make addition take log n "
            "time instead of n, <bookmark mark='c'/> two's complement for negative numbers, multiplication, <bookmark mark='d'/> and the arithmetic unit at the "
            "heart of Pebble."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.row(B.pic("gate", 2.2), B.arrow(), pix.over(pix.mono("1011", DATA, 80), pix.mono("+0110", DATA, 80), buff=0.2, align=RIGHT), buff=0.8), r"next time: gates that count", HEAD),
                B.Panel(B.row(*[x for k in range(4) for x in (pix.box(r"$+$", CTRL, 70, w=1.3, h=1.3), B.arrow(0.7).rotate(PI))][:-1], buff=0.15), r"a ripple of adders: any length, but slow", CTRL),
                B.Panel(B.row(pix.math(r"n", NO, 170), B.arrow(), pix.math(r"\log n", YES, 170), buff=0.9), r"then the tricks that make it fast", YES),
                B.Panel(B.row(pix.mono("-5", DATA, 100), pix.math("=", GREY_A, 100), pix.bits("1011", size=100), buff=0.6), r"negative numbers, and multiplication", DATA),
                B.Panel(B.row(D.chip(2.6), buff=0), r"the arithmetic at the heart of Pebble", COST),
            ])
        self.clear_scene()

    def references(self):
        card = reference_card(
            [r"Harris and Harris, \textit{Digital Design and Computer Architecture}, ch. 1--2",
             r"Nisan and Schocken, \textit{The Elements of Computing Systems}, ch. 1",
             r"Petzold, \textit{Code}",
             r"Weste and Harris, \textit{CMOS VLSI Design}, ch. 1",
             r"Wegener, \textit{The Complexity of Boolean Functions}; \ Jukna, \textit{Boolean Function Complexity}",
             r"Knuth, \textit{The Art of Computer Programming}, vol. 4A, \S 7.1"],
            [r"Boole, \textit{An Investigation of the Laws of Thought} (1854); \ Shannon, ``A symbolic analysis of relay "
             r"and switching circuits'' (1938)",
             r"Post (1941); \ Shannon, ``The synthesis of two-terminal switching circuits'' (1949); \ Lupanov (1958); "
             r"\ Karnaugh (1953)",
             r"Landauer (1961); \ Moore (1965); \ Bennett (1973); \ Toffoli (1980); \ Bryant, ``Graph-based "
             r"algorithms for Boolean function manipulation'' (1986)",
             r"H\aa stad (1986); \ Umans (2001); \ Li and Yang, ``3.1n -- o(n) circuit lower bounds for explicit "
             r"functions'' (2022)"])
        credit = note(rf"narration: \ {narration_credit()}", font_size=18).to_edge(DOWN, buff=0.15)
        with self.voiceover("The books and papers this part follows are on screen and in the notes. Thank you for "
                            "watching."):
            self.play(FadeIn(card), FadeIn(credit))
        self.wait(4.0)
        self.clear_scene()
