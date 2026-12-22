from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

import numpy as np

from explainer.cs import *  # noqa: F403
from videos.cs.cs3.common import PART, load, gate, wire

GATE = C.CS_CONTROL
WIRE = C.CS_DATA
COSTC = C.CS_COST
YES = C.CS_TRUE
NO = C.CS_FALSE
LIMIT = C.CS_LIMIT
HEAD = C.CS_HEAD
HIST = C.HUMAN


class Frontier(WatchScene):
    """The research tier (videos/cs/SYLLABUS.md 1.1): exact minimum circuits for small functions, why the census
    stops at five inputs, and the open problem of deciding a function's circuit size."""

    def construct(self):
        self.card()
        self.census()
        self.wall()
        self.elimination()
        self.mcsp()

    def card(self):
        self.chapter(15, r"Frontier: \ the smallest circuit", r"Can we find the best circuit, \ and can we "
                            r"prove it is best?", lit=(2000, 2022), part=PART, extra=((2000, r"Kabanets and Cai: MCSP"), (2022, r"$3.1n$; partial MCSP is NP-hard")), said="Chapter fifteen. Frontier: the smallest circuit.")

    # ------------------------------------------------------------------
    def census(self):
        self.ask(r"The hardest function of three inputs. \\ How many two-input gates does it need?",
                 [r"3", r"4", r"7"], 1,
                 say="Of all two hundred and fifty-six functions of three inputs, the hardest needs how many gates?",
                 reveal="Four. We know the exact cost of every one.")
        d = load("census")
        head = label(r"Every function of three inputs, \ solved exactly", font_size=36).to_edge(UP, buff=0.3)
        steps = VGroup(*[label(rf"{k + 1} gate{'s' if k else ''}: \ {n:,} distinct search states".replace(",", "{,}"),
                               font_size=22, color=GREY_A) for k, n in enumerate(d["states"])]).arrange(
            DOWN, aligned_edge=LEFT, buff=0.2).move_to(LEFT * 4.2 + UP * 0.6)
        meth = label(r"breadth first: \ a search state is the set of functions on its wires; \\ add every possible gate, \ "
                     r"keep each new set once", font_size=20, color=GREY_B).next_to(steps, UP, buff=0.35).align_to(
            steps, LEFT)
        hist = d["hist"]
        bars = VGroup()
        for k, v in enumerate(hist):
            h = 3.4 * v / max(hist)
            r = Rectangle(width=0.8, height=max(h, 0.02), stroke_width=0, fill_color=GATE if k < 4 else LIMIT,
                          fill_opacity=0.8).move_to([0.8 + 1.05 * k, -1.9 + h / 2, 0])
            bars.add(VGroup(r, label(str(v), font_size=20, color=GREY_A).next_to(r, UP, buff=0.08),
                            label(str(k), font_size=20, color=GREY_B).next_to([0.8 + 1.05 * k, -1.9, 0], DOWN,
                                                                               buff=0.12)))
        bl = note(r"gates needed \ (all 256 functions)", font_size=20).next_to(bars, DOWN, buff=0.45)
        nm = d["named"]
        named = VGroup(
            label(rf"$x \oplus y \oplus z$: \ {nm['x xor y xor z']} gates", font_size=22, color=YES),
            label(rf"if $x$ then $y$ else $z$ \ (the multiplexer): \ {nm['if x then y else z']}", font_size=22,
                  color=GATE),
            label(rf"majority of three: \ {nm['majority']}, \ among the hardest", font_size=22, color=LIMIT),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.18).to_edge(DOWN, buff=0.3).align_to(steps, LEFT)
        with self.voiceover(
            "Chapter nine counted how many gates a typical function needs. For very small functions we can do better "
            "than count: we can find the best circuit for every one. <bookmark mark='a'/> Treat a search state as the set of "
            "functions its wires compute. Start from the three inputs and free constants, allow tied input pins, add every possible two-input gate, and keep each "
            "new set once. <bookmark mark='b'/> With constants and source wires free, one gate gives thirty-three distinct search states, two give eight hundred and "
            "twenty-eight, three give twenty thousand three hundred and sixty, four give over half a million, and at four gates every "
            "one of the two hundred and fifty-six functions of three inputs has appeared. <bookmark mark='c'/> So every "
            "function of three inputs needs at most four gates, and we know exactly how many each needs: parity of "
            "three needs two, the multiplexer three, and majority four, one of the twenty-four hardest. These are not "
            "estimates but proofs, by exhaustion."
        ) as vo:
            self.play(FadeIn(head), FadeIn(meth), FadeIn(bars), FadeIn(bl))
            vo.wait_until("a")
            self.play(Circumscribe(bars[1], color=HEAD))
            vo.wait_until("b")
            self.play(LaggedStart(*[FadeIn(s) for s in steps], lag_ratio=0.4), run_time=2.5)
            vo.wait_until("c")
            self.play(Circumscribe(bars[4], color=LIMIT), run_time=2.0)
            self.play(FadeIn(named))
        self.wait(0.3)
        self.clear_scene()

    # ------------------------------------------------------------------
    def wall(self):
        with self.voiceover(
            "This cannot go much further. <bookmark mark='a'/> Four inputs give sixty-five thousand functions, and "
            "Donald Knuth computed all of their exact costs in 2005: the hardest need seven gates. Five inputs give "
            "four billion functions; Knuth settled almost all of them, and the last few were finished by computer in "
            "2019: the hardest needs twelve. <bookmark mark='b'/> At six inputs there are eighteen quintillion "
            "functions, and nobody knows the hardest cost. <bookmark mark='c'/> The number of functions squares with "
            "every input added. Modern SAT solvers, which Part 26 builds, can find circuits of ten or twelve gates, "
            "but proving that no twelve-gate circuit exists for a single six-input function is already at their limit. "
            "Exact knowledge of circuit size ends at five inputs."
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(pix.math(r"2^{2^n}", HEAD, 230), r"how many functions are there?", HEAD),
                B.Panel(B.row(B.named(B.say_("7", HEAD, 180), r"gates, four inputs", GREY_A, 52), B.named(B.say_("12", HEAD, 180), r"gates, five inputs", GREY_A, 52), buff=1.6), r"what the hardest function needs", GREY_A),
                B.Panel(B.row(B.named(B.say_("?", LIMIT, 220), r"six inputs", GREY_A, 52), pix.math(r"1.8 \times 10^{19}", LIMIT, 120), buff=1.3), r"too many functions to try", LIMIT),
                B.Panel(B.row(B.named(pix.tick(1.4), r"find 12 gates", YES, 52), B.named(pix.math("?", LIMIT, 180), r"prove 12 are too few", LIMIT, 52), buff=1.6), r"finding is easier than ruling out", GREY_A),
            ])
        self.clear_scene()

    # ------------------------------------------------------------------
    def elimination(self):
        head = label(r"How every linear lower bound is proved", font_size=36).to_edge(UP, buff=0.3)
        steps = VGroup(
            label(r"pick an input $x_i$ \ and fix it to a constant", font_size=24, color=WIRE),
            label(r"fixing $x_i$ yields constants, copies or negations: \ simplify, folding negations into later gates",
                  font_size=24, color=GATE),
            label(r"if the function is chosen so that some choice always removes \textit{three} gates \\ and leaves a "
                  r"function of the same kind, \ induction on $n$ gives", font_size=24, color=GREY_A),
            MathTex(r"C(f) \;\ge\; C(f|_{x_i = c}) + 3 \;\ge\; \cdots \;\ge\; 3n - O(1)", font_size=40, color=HEAD),
        ).arrange(DOWN, buff=0.3).move_to(UP * 0.5)
        hist = VGroup(
            label(r"gate elimination: \ $2n$ \ (Kloss, \ Schnorr, \ 1960s--70s); \ $3n$ \ (Blum, \ 1984); \ "
                  r"\\ $(3 + \tfrac{1}{86})n$ \ (Find, Golovnev, Hirsch and Kulikov, \ 2016); \ $3.1n$ \ (Li and Yang, \ 2022)",
                  font_size=18, color=HIST),
            label(r"November 2026 preprint: \ $4n-O(\log n)$ \ reported by Mishra and Santhanam",
                  font_size=20, color=HEAD),
            label(r"each step needs a function where no input is ``cheap'': \ the 2016 and 2022 bounds use affine "
                  r"dispersers, \\ functions that are not constant on any large affine subspace", font_size=20,
                  color=GREY_B),
        ).arrange(DOWN, buff=0.18).to_edge(DOWN, buff=0.4)
        example_gate = gate("AND", size=0.65).move_to(LEFT * 3.8 + UP * 1.65)
        example = VGroup(example_gate,
                         MathTex("x", font_size=28, color=WIRE).next_to(example_gate.inp[0](), LEFT, buff=0.45),
                         MathTex("y", font_size=28, color=WIRE).next_to(example_gate.inp[1](), LEFT, buff=0.45),
                         wire(example_gate.inp[0]() + LEFT * 0.35, example_gate.inp[0]()),
                         wire(example_gate.inp[1]() + LEFT * 0.35, example_gate.inp[1]()),
                         MathTex(r"x\,y", font_size=28, color=GATE).next_to(example_gate.out(), RIGHT, buff=0.25))
        cases = VGroup(MathTex(r"x=0:\quad 0\wedge y=0", font_size=30, color=GATE),
                       MathTex(r"x=1:\quad 1\wedge y=y", font_size=30, color=YES)).arrange(DOWN, buff=0.24)
        cases.move_to(RIGHT * 2.5 + UP * 1.65)
        steps.scale(0.88).move_to(DOWN * 0.65)
        with self.voiceover(
            "How are the lower bounds that do exist proved? Almost all of them by one idea, gate elimination. "
            "<bookmark mark='a'/> Fix one input to a constant. <bookmark mark='b'/> A gate that input fed becomes "
            "a constant, a copy, or an inverted copy of its other input. Simplify constants and copies, and fold "
            "inversions into following gates; sometimes further gates disappear too. <bookmark mark='c'/> Choose the function so cleverly that, whatever the circuit, some input "
            "can always be fixed to remove at least three gates, and what remains is a function of the same kind with "
            "one input fewer. Then induction on the number of inputs gives three n. <bookmark mark='d'/> Norbert Blum "
            "reached three n in 1984. It took thirty-two years to add one eighty-sixth of n, and six more to reach three "
            "point one n, each by a longer case analysis of how a minimal circuit can look, for functions called affine "
            "dispersers, which stay non-constant on every large affine subspace. A November 2026 preprint by "
            "Mishra and Santhanam reports four n minus a logarithmic term, by eliminating independent parameters "
            "rather than only fixing input variables. The bound is still linear, a long way from two to the n over n."
        ) as vo:
            self.play(FadeIn(head), FadeIn(example), FadeIn(cases))
            for mk, st in zip("abc", steps[:3]):
                vo.wait_until(mk)
                self.play(FadeIn(st, shift=UP * 0.1))
            self.play(Write(steps[3]))
            vo.wait_until("d")
            self.play(FadeIn(hist[0]))
            self.play(FadeIn(hist[1]))
            self.play(FadeIn(hist[2]))
        self.wait(0.3)
        self.clear_scene()

    # ------------------------------------------------------------------
    def mcsp(self):
        def circuit():
            return pix.tree((r"", (r"", "$a$", "$b$"), (r"", "$b$", "$c$")), dx=1.1, dy=1.1, color=GATE, r=0.4, size=50)
        with self.voiceover(
            "So ask a computer the question directly. <bookmark mark='a'/> Given the truth table of a function and a "
            "number s, is there a circuit of at most s gates? This is the minimum circuit size problem. "
            "<bookmark mark='b'/> It is in NP, the class Part 26 defines: a small circuit, once found, is easy to check "
            "against every row. Is it as hard as everything in NP? Leonid Levin wondered in the 1970s, Valentine "
            "Kabanets and Jin-Yi Cai made the question famous in 2000, and it is still open. "
            "<bookmark mark='c'/> In 2022 Shuichi Hirahara proved the version with some rows left unspecified NP-hard, "
            "the closest anyone has come. <bookmark mark='d'/> And the question reaches cryptography: Yanyi Liu and "
            "Rafael Pass proved in 2020 that one-way functions, the foundation of Parts 29 and 30, exist exactly when a "
            "time-bounded version of Kolmogorov complexity is mildly hard on average. <bookmark mark='e'/> This young "
            "field, meta-complexity, asks how hard it is to tell how hard something is, and it is one of the most "
            "active in theory today."
        ) as vo:
            B.storyboard(self, vo, "abcde", [
                B.Panel(B.row(B.pic("eye", 2.2), pix.math("?", HEAD, 180), buff=0.9), r"put the question to a computer", HEAD),
                B.Panel(B.row(pix.cells(tuple("01010010"), color=WIRE, side=0.75, size=48), B.arrow(), circuit(), pix.math(r"\le s\,?", GATE, 110), buff=0.45), r"is there a circuit this small?", GATE),
                B.Panel(B.row(circuit(), pix.tick(1.2), pix.math(r"\mathsf{NP}\text{-complete?}", LIMIT, 90), buff=0.8), r"easy to check; how hard to find is open", YES),
                B.Panel(B.row(pix.cells(("0", "1", "?", "1", "?", "0"), colors=[WIRE, WIRE, HEAD, WIRE, HEAD, WIRE], side=1.0, size=56), B.arrow(), pix.box(r"NP-hard", NO, 70), buff=0.6), r"2022: hard, with some rows left blank", HEAD),
                B.Panel(B.row(B.pic("lock", 2.4), pix.math(r"\iff", GREY_A, 120), B.pic("hourglass", 2.4), buff=0.8), r"cryptography rests on a question like this", GREY_A),
                B.Panel(B.row(pix.box(r"how hard is it", HEAD, 56), pix.box(r"to tell how hard it is?", HEAD, 56), buff=0.3), r"a young field: meta-complexity", HEAD),
            ])
        self.clear_scene()
