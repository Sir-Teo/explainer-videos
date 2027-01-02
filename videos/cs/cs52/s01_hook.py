from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs52.common import BG, DATA, HEAD, KERN, LAM, NO, PART, YES, load

TOP10 = [(r"1946", r"the Monte Carlo method", True), (r"1947", r"the simplex method", True),
         (r"1950", r"Krylov subspace iteration", True), (r"1951", r"matrix decompositions", True),
         (r"1957", r"the Fortran optimizing compiler", False), (r"1959--61", r"the QR algorithm", True),
         (r"1962", r"Quicksort", False), (r"1965", r"the fast Fourier transform", True),
         (r"1977", r"integer relation detection", True), (r"1987", r"the fast multipole method", True)]


class Hook(WatchScene):
    def construct(self):
        self.index()
        self.trust()
        self.title(PART)

    def index(self):
        with self.voiceover(
            "In January 1982 the stock exchange in Vancouver started a new index, at one thousand. <bookmark "
            "mark='a'/> Nearly two years later it stood at about five hundred and twenty. Yet the shares "
            "themselves were doing well. <bookmark mark='b'/> Nobody had stolen anything. After every trade, the "
            "computer worked out the index again and threw away everything after the third decimal place. Each "
            "time, it lost less than a thousandth of a point. <bookmark mark='c'/> It did that thousands of times "
            "a day. <bookmark mark='d'/> One weekend they put it right, and on Monday the index was nearly eleven "
            "hundred. Which of the numbers a computer gives you can you believe?"
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.row(B.pic('growth_line', 2.6), B.say_(r'1000', '#FFD166', 150), buff=0.9), r"Vancouver, January 1982"),
                B.Panel(B.row(B.say_(r'1000', '#FFD166', 130), B.arrow(), B.say_(r'524', '#FF7A7A', 150), buff=0.7), r"falling, while the shares did well"),
                B.Panel(B.row(B.say_(r'540.832', '#FFFFFF', 130), B.crossed(B.say_(r'71', '#FF7A7A', 130)), buff=0.15), r"a thousandth of a point, thrown away"),
                B.Panel(picture("drop*9"), r"thousands of times a day"),
                B.Panel(B.row(B.say_(r'524', '#FF7A7A', 130), B.arrow(), B.say_(r'1098', '#4CD98A', 160), buff=0.7), r"put right in one weekend"),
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
