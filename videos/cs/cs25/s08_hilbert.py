from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

from explainer.cs import *  # noqa: F403
from videos.cs.cs25.common import (CTRL, DATA, HEAD, LAM, NO, PART, YES, grid_table, load, mono, words)


class Hilbert(WatchScene):
    def construct(self):
        self.card()
        self.pell()
        self.dprm()
        self.primes()

    def card(self):
        self.chapter(7, r"Hilbert's tenth problem", r"Can you decide whether an equation has whole-number "
                            r"solutions?", lit=(1900, 1970), extra=((1900, r"Hilbert"), (1970, r"Matiyasevich")), part=PART, said="Chapter seven. Hilbert's tenth problem.")

    def pell(self):
        self.ask(r"$x^2 - 61 y^2 = 1$. \\ The smallest positive solution has $x$ about...", [r"under 100",
                 r"about 1.8 billion"], 1,
                 say="x squared minus sixty-one y squared equals one. How big is the smallest solution?",
                 reveal="x is about one point eight billion. Witnesses can be astronomically far away.")
        h = load("hilbert")
        head = label(r"Searching is not deciding", font_size=34).to_edge(UP, buff=0.35)
        rows = [[str(r["D"]), r["x"] if len(r["x"]) < 22 else r["x"][:20] + "...", str(r["digits"])]
                for r in h["rows"]]
        tab = grid_table([r"$D$", 'least $x$ ($y>0$), $x^2-Dy^2=1$', r"digits"], rows, widths=[1.2, 6.2, 1.4],
                         row_h=0.38, font_size=19, mono_cols=(1,), colors=[[WHITE, HEAD, GREY_A]] * len(rows))
        tab.next_to(head, DOWN, buff=0.4).set_x(0)
        b = {r["D"]: r for r in h["brute"]}
        notes = VGroup(
            label(rf"brute force over $y$: \ $D = 13$ in {b[13]['tried']} tries, \ $D = 29$ in {words(b[29]['tried'])}; "
                  rf"\ $D = 61$: \ {words(b[61]['tried'])} tries, \ nothing", font_size=21, color=NO),
            label('positive nonsquare $D$, $y>0$: a solution exists; all convergents and nine timing runs retained', font_size=21, color=YES),
            label('a bounded unsuccessful search excludes its searched range; a general no-solution claim needs proof', font_size=21,
                  color=WHITE),
        ).arrange(DOWN, buff=0.22).next_to(tab, DOWN, buff=0.35)
        with self.voiceover(
            "Hilbert asked for an algorithm deciding integer polynomial solvability. <bookmark mark='a'/> Pell's equation illustrates distant witnesses: take positive nonsquare D and require y positive. Continued fractions give least solutions, including the thirty-digit x for D equal to nine hundred and ninety-one. <bookmark mark='b'/> Our deterministic brute search finds D thirteen in one hundred and eighty attempts and D twenty-nine in one thousand, eight hundred and twenty. A million attempts for sixty-one find none. <bookmark mark='c'/> For positive nonsquare D, Lagrange's theorem ensures a positive solution. We retain every convergent through the least one, check its exact identity, and record nine timing repetitions. <bookmark mark='d'/> A cutoff only excludes the searched range. General no-solution claims require a proof, not merely a search that has not yet found a witness."
        ) as vo:
            self.play(FadeIn(head))
            vo.wait_until("a")
            self.play(FadeIn(VGroup(*tab.cells[0])), FadeIn(tab.rule),
                      LaggedStart(*[FadeIn(VGroup(*r)) for r in tab.cells[1:]], lag_ratio=0.15))
            for mk, n_ in zip("bcd", notes):
                vo.wait_until(mk)
                self.play(FadeIn(n_))
        self.wait(0.3)
        self.clear_scene()

    def dprm(self):
        with self.voiceover(
            "The answer took seventy years and four people. <bookmark mark='a'/> Call a set of numbers Diophantine if, over natural-number parameters and auxiliary variables, an integer-coefficient polynomial vanishes exactly for its members. Integer-variable solvability is equivalent by standard encodings, such as sums of four squares for nonnegativity. <bookmark mark='b'/> In 1961 Martin Davis, Hilary Putnam and Julia Robinson proved that every recognizable set is Diophantine, provided that exponentiation is. <bookmark mark='c'/> In 1970 Yuri Matiyasevich, aged twenty-two, closed the gap: the relation y equals two to the x is Diophantine, with a construction built on the Fibonacci numbers. <bookmark mark='d'/> So the recognizable sets and the Diophantine sets are the same. <bookmark mark='e'/> In particular there is a polynomial that has a solution exactly when machine number n halts on itself. <bookmark mark='f'/> A process for Hilbert's problem would decide halting. There is none."
        ) as vo:
            B.storyboard(self, vo, "abcdef", [
                B.Panel(B.row(pix.math(r"p(x, y, z) = 0\,?", HEAD, 130), B.pic("hourglass", 2.3), buff=1.0), r"seventy years, four people", HEAD),
                B.Panel(pix.math(r"n \in S \iff \exists\, \vec{x}:\ p(n, \vec{x}) = 0", WHITE, 120), r"Diophantine: members make a polynomial vanish", WHITE),
                B.Panel(B.row(*[D.person(1.9, DATA) for _ in range(3)], pix.math(r"y = 2^x\,?", HEAD, 130), buff=0.5), r"1961: Davis, Putnam, Robinson: true, if powers are", DATA),
                B.Panel(B.row(pix.cells(("1", "1", "2", "3", "5", "8", "13"), color=HEAD, side=0.95, size=48), B.arrow(), pix.math(r"2^x", YES, 150), buff=0.6), r"1970: Matiyasevich, with Fibonacci numbers", HEAD),
                B.Panel(B.row(pix.box(r"recognizable", YES, 60), pix.math("=", WHITE, 130), pix.box(r"Diophantine", YES, 60), buff=0.6), r"the two kinds of set are one", YES),
                B.Panel(B.row(pix.math(r"p_K(n, \vec{x}) = 0", DATA, 110), pix.math(r"\iff", WHITE, 100), label(r"$n$ halts on itself", font_size=70, color=HEAD), buff=0.5), r"a polynomial that knows about halting", WHITE),
                B.Panel(B.row(pix.math(r"p(\vec{x}) = 0\,?", GREY_B, 130), pix.cross(1.3), buff=0.9), r"so Hilbert's process cannot exist", NO),
            ])
        self.clear_scene()

    def primes(self):
        with self.voiceover(
            "Recognizable sets are Diophantine, including the primes. <bookmark mark='a'/> Jones, Sato, Wada and Wiens wrote a twenty-six-variable polynomial of degree twenty-five. <bookmark mark='b'/> Over nonnegative integer inputs, its positive values are exactly the primes. <bookmark mark='c'/> It is k plus two times one minus a sum of fourteen squares. Positivity forces every square to vanish. For each prime k plus two, THERE EXISTS an auxiliary tuple satisfying those equations. An arbitrary auxiliary tuple need not satisfy them. <bookmark mark='d'/> This is a representation theorem, not an efficient prime generator or a measured assertion about random inputs. The existential auxiliary variables carry the computation."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(pix.cells(("2", "3", "5", "7", "11", "13", "17"), color=YES, side=1.3, size=64), r"a polynomial whose positive values are the primes", HEAD),
                B.Panel(B.row(B.named(B.say_("26", HEAD, 170), r"variables", GREY_A, 54), B.named(B.say_("25", HEAD, 170), r"degree", GREY_A, 54), buff=1.8), r"Jones, Sato, Wada and Wiens, 1976", WHITE),
                B.Panel(B.row(B.named(pix.math(r"> 0", YES, 150), r"always a prime", YES, 54), B.named(pix.math(r"\le 0", GREY_B, 150), r"says nothing", GREY_B, 54), buff=1.6), r"and every prime appears", YES),
                B.Panel(pix.math(r"(k+2)\left(1 - \sum_{i=1}^{14} E_i^2\right)", DATA, 140), r"positive only if all fourteen squares vanish", DATA),
                B.Panel(B.row(B.pic("hourglass", 2.2), pix.math(r"\neq", NO, 130), B.pic("key", 2.2), buff=0.8), r"a way to \emph{say} prime, not to find one", GREY_A),
            ])
        self.clear_scene()
