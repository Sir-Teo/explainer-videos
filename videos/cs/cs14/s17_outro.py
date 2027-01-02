from __future__ import annotations

from explainer.endscreen import end_screen
from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

from explainer import narration_credit
from explainer.cs import *  # noqa: F403
from explainer.cs.lam import parse
from videos.cs.cs14.common import (BG, CODE, CTRL, DATA, FUNC, HEAD, LAM, NO, PART, YES, church_boxes, code,
                                   deriv_tree, lam_tree, load, mono)


class Outro(WatchScene):
    def construct(self):
        self.recap()
        self.payoffs()
        self.problems()
        self.next_time()
        self.references()
        end_screen(self)

    def recap(self):
        head = label(rf"Part {PART}: \ Lambda and Types", font_size=38).to_edge(UP, buff=0.3)
        with self.voiceover(
            (
            
            "We started with nothing but functions. With one rule, they could count, hold lists and call "
            "themselves. The order of work could decide whether you ever finish, but never what the answer is. "
            "Then we gave things types. Programs with types never get stuck, and in the simplest system they "
            "always stop. The machine worked out the types of the whole Job by itself. And at the end came the "
            "surprise: a type is a statement, and a program is its proof."
        )
        ) as vo:
            self.play(FadeIn(head), run_time=0.4)
            B.mosaic(self, [
                (lam_tree(parse(r"(\x. x x) ((\y. y) z)"), font_size=18), r"terms and $\beta$", LAM),
                (church_boxes(3), r"Church encodings", FUNC),
                (B.pic("repeat"), r"recursion", CTRL),
                (deriv_tree(load("stlc")["small_deriv"], font_size=20), r"types and safety", YES),
                (mono("('a -> 'a) -> 'a -> 'a", 22, YES), r"inference", DATA),
                (B.row(B.pic("seal", 2.2), pix.math("=", HEAD, 130), B.pic("code_page", 1.9), buff=0.35), r"propositions as types", HEAD),
            ], cols=3, vo=vo, marks=["We started", "they could count", "call themselves", "Programs with types", "worked out the types", "a program is"])
        self.wait(0.5)
        self.clear_scene()
        self.checkpoint(
            [(r"Propositions as types: a proof is a...?", r"Program of that type"),
             (r"What does linearity restrict?", r"How many times a value is used: exactly once")],
            narration="Last checkpoint. Under propositions as types, what is a proof? And what does a linear type restrict?",
            answers_narration="A program of that type. And how often a value is used: exactly once.")

    def payoffs(self):
        card = payoff_card([
            (r"environments, \ closures, \ continuations, \ a VM, \ a garbage collector", [15]),
            (r"the Job in the $\lambda$-core, \ collected: \ ledger row 6", [15]),
            (r"diagonalization, \ the recursion theorem, \ Rice", [25]),
            (r"type-checked APIs and schemas", [43]),
            (r"proof assistants: \ Lean and Rocq", [54]),
            (r"Rust, \ and trusting the compiler", [55]),
            (r"semantics: \ what programs mean", [58]),
        ], font_size=24)
        with self.voiceover(
            "This comes back. The next film turns these functions into something that really runs, with a memory, "
            "and somebody to clean it up. Later we'll meet the questions no program can answer. And near the end "
            "of the series, we prove whole programs correct, go back to Rust, and ask what a program really "
            "means."
        ):
            self.play(FadeIn(card.head), LaggedStart(*[FadeIn(r, shift=RIGHT * 0.15) for r in card.rows],
                                                     lag_ratio=0.3), run_time=3.0)
        self.wait(0.5)
        self.clear_scene()


    def problems(self):
        ps = problem_set([
            r"Reduce $(\lambda x\,y.\; y\;x\;x)\;((\lambda z.\,z)\;a)\;(\lambda w.\,w)$ to normal form by normal order "
            r"and by applicative order, \ count the steps, \ and explain the difference.",
            "Define Church exponentiation, zero test and subtraction; measure a stated reduction strategy.",
            r"Prove progress for the cases \textsc{If} and \textsc{Succ}, \ stating the canonical forms lemma you need.",
            r"Infer by hand the principal type of $\lambda f\,g\,x.\; g\,(f\,x)\,x$, \ showing each unification.",
            "\\textit{Build.} Add an option ADT; define the pattern fragment before checking exhaustiveness.",
            "$\\bigstar$ \\textit{Investigate.} Reproduce space-efficient coercions; state a cost model and test a precise extension.",
        ], font_size=22)
        with self.voiceover(
            (
            
            "Here are six problems. Pause on any of them. In one you work out the same term in two orders, and "
            "compare. In another you find a type by hand, as the machine did. The one to build is a checker that "
            "tells you when you forgot a case. And the starred one rebuilds a known way to make those border "
            "checks cheap, and then asks you to take it one step further."
        )
        ):
            self.play(FadeIn(ps.head), LaggedStart(*[FadeIn(r) for r in ps.rows], lag_ratio=0.3), run_time=3.0)
        self.wait(6.0)
        self.clear_scene()

    def next_time(self):
        with self.voiceover(
            "Next time. These functions get a machine to live in: <bookmark mark='a'/> closures and environments "
            "instead of substitution, <bookmark mark='b'/> continuations that turn the stack into data, <bookmark "
            "mark='c'/> a bytecode virtual machine, <bookmark mark='d'/> and a garbage collector kept correct by "
            "a rule in three colours. Part 15, Runtimes."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.row(pix.math(r"\lambda", LAM, 240), B.arrow(), D.laptop(3.0), buff=0.9), r"next: Part 15, Runtimes", HEAD),
                B.Panel(B.row(pix.math(r"\lambda y.\,x + y", LAM, 100), label("+", font_size=100), pix.box(r"$x = 3$", DATA, 64), buff=0.5), r"closures and environments", LAM),
                B.Panel(B.row(pix.over(*[pix.box(t, CTRL, 44, w=2.6) for t in (r"frame", r"frame", r"frame")], buff=0.12), B.arrow(), pix.box(r"a value", DATA, 60), buff=0.7), r"the stack becomes data", CTRL),
                B.Panel(pix.code("PUSH 2", "PUSH 3", "ADD", size=60, hot=(2,)), r"a bytecode machine", DATA),
                B.Panel(B.row(*[Circle(radius=0.85, stroke_width=5, stroke_color=GREY_A, fill_color=c, fill_opacity=1) for c in (WHITE, GREY_C, BLACK)], buff=0.8), r"garbage collection, in three colours", YES),
            ])
        self.clear_scene()

    def references(self):
        card = reference_card(
            [r"Pierce, \textit{Types and Programming Languages}",
             r"Harper, \textit{Practical Foundations for Programming Languages}",
             r"Barendregt, \textit{The Lambda Calculus: Its Syntax and Semantics}; \ Hindley and Seldin",
             r"S\o rensen and Urzyczyn, \textit{Lectures on the Curry--Howard Isomorphism}",
             r"Girard, Lafont and Taylor, \textit{Proofs and Types}"],
            [r"Church, ``An unsolvable problem of elementary number theory'' (1936); \ Church and Rosser (1936)",
             r"Church, ``A formulation of the simple theory of types'' (1940)",
             r"Tait, ``Intensional interpretations of functionals of finite type I'' (1967)",
             r"Milner, ``A theory of type polymorphism in programming'' (1978); \ Damas and Milner (1982)",
             r"Robinson, ``A machine-oriented logic based on the resolution principle'' (1965)",
             r"Girard (1972); \ Reynolds, ``Towards a theory of type structure'' (1974)",
             r"Wadler, ``Theorems for free!'' (1989); \ Howard (1969/1980); \ Griffin (1990)",
             r"Martin-L\"of, \textit{Intuitionistic Type Theory} (1984); \ Coquand and Huet (1988)",
             r"Siek and Taha, ``Gradual typing for functional languages'' (2006); \ Takikawa et al. (2016)",
             r"Jung et al., ``RustBelt'' (2018); \ Cohen, Coquand, Huber and M\"ortberg (2015)"])
        credit = note(rf"narration: \ {narration_credit()}", font_size=18).to_edge(DOWN, buff=0.15)
        with self.voiceover("The books and papers this part follows are on screen and in the notes. Thank you for "
                            "watching."):
            self.play(FadeIn(card), FadeIn(credit))
        self.wait(4.0)
        self.clear_scene()
