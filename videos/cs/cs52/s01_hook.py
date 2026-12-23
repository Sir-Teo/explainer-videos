from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

from explainer.cs import *  # noqa: F403
from videos.cs.cs52.common import BG, DATA, HEAD, KERN, LAM, NO, PART, YES, load

TOP10 = [(r"1946", r"the Monte Carlo method", True), (r"1947", r"the simplex method", True),
         (r"1950", r"Krylov subspace iteration", True), (r"1951", r"matrix decompositions", True),
         (r"1957", r"the Fortran optimizing compiler", False), (r"1959--61", r"the QR algorithm", True),
         (r"1962", r"Quicksort", False), (r"1965", r"the fast Fourier transform", True),
         (r"1977", r"integer relation detection", True), (r"1987", r"the fast multipole method", True)]


class Hook(WatchScene):
    def construct(self):
        self.ten()
        self.trust()
        self.title(PART)

    def ten(self):
        with self.voiceover(
            "In the year 2000 a journal asked two numerical analysts to name the ten algorithms that had done most "
            "to shape science and engineering in the twentieth century. <bookmark mark='a'/> Their list runs from "
            "the Monte Carlo method, born at Los Alamos in 1946, through the simplex method, "
            "Krylov iterations, matrix decompositions, the first optimizing compiler, the QR algorithm, Quicksort, "
            "the fast Fourier transform, integer relation detection and the fast multipole method. "
            "<bookmark mark='b'/> Eight of the ten compute with real numbers. This part is about them, and about the "
            "question that hangs over every one: when every operation rounds, which answers can we trust?"
        ) as vo:
            B.storyboard(self, vo, ["Their list runs", "Krylov iterations", "Quicksort, the fast", "b", "when every operation"], [
                B.Panel(B.row(B.named(B.pair(B.say_(r"10", "#5AC8FA")), r"algorithms", size=40), B.say_(r"2000", "#5AC8FA"), buff=0.9), r"the best of a century"),
                B.Panel(B.pair(B.pic("dice"), B.pic("polytope"), h=2.6, w=3.6, buff=0.7), r"Monte Carlo, simplex"),
                B.Panel(B.pair(B.pic("matrix"), B.pic("code_page"), h=2.6, w=3.6, buff=0.7), r"matrices, and the first good compiler"),
                B.Panel(B.pair(B.pic("shuffle"), B.pic("waves_match"), h=2.6, w=3.6, buff=0.7), r"sorting, and hearing the notes in a sound"),
                B.Panel(B.row(B.named(B.pair(B.say_(r"8", "#FF9F43")), r"of ten", size=40), pix.math(r"\mathbb{R}"), buff=0.9), r"eight compute with real numbers"),
                B.Panel(B.pair(pix.mono("3.14159", "#5AC8FA", 72), B.say_(r"?", "#48D6C8"), h=2.6, w=3.6, buff=0.7), r"when every step rounds, what can we trust?"),
            ])
        self.clear_scene()

    def trust(self):
        p = {r["eps"]: r for r in load("pivot")["rows"]}[1e-20]
        with self.voiceover(
            "Here is the question in miniature. <bookmark mark='a'/> Two equations in two unknowns. The answer is "
            "almost exactly one and one. <bookmark mark='b'/> Gaussian elimination, done the way it is taught in "
            "school, in double precision, answers that the first unknown is zero. Every digit is wrong. "
            "<bookmark mark='c'/> Swap the two equations before eliminating, and the same arithmetic gets it right. "
            "<bookmark mark='d'/> Nothing about the problem is difficult. A tiny change in the data changes the "
            "answer only a little. The algorithm was the problem. Separating the difficulty of a problem from the "
            "quality of an algorithm is the first idea of numerical analysis, and the rest of the part is built on it."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(pix.math(r"\begin{aligned} 10^{-20}\,x_1 + x_2 &= 1 \\ x_1 + x_2 &= 2 \end{aligned}", WHITE, 120), r"two equations, two unknowns", HEAD),
                B.Panel(B.row(pix.math(r"x_1 \approx 1", YES, 150), pix.math(r"x_2 \approx 1", YES, 150), pix.tick(1.2), buff=1.0), r"the answer", YES),
                B.Panel(B.row(pix.math(rf"x_1 = {p['no_pivot'][0]:g}", NO, 170), pix.cross(1.3), buff=1.0), r"what the school method says", NO),
                B.Panel(B.row(B.pic("shuffle", 2.0), B.arrow(), pix.math(rf"x_1 = {p['pivot'][0]:g}", YES, 150), pix.tick(1.1), buff=0.7), r"swap the two rows first, and it is right", YES),
                B.Panel(B.row(B.named(pix.box(r"the problem", YES, 66), r"easy", YES, 56), pix.math(r"\neq", WHITE, 130), B.named(pix.box(r"the algorithm", NO, 66), r"unstable", NO, 56), buff=0.8), r"two different things: tell them apart", WHITE),
            ])
        self.clear_scene()



_ = (BG, DATA, KERN, LAM, NO, YES)
