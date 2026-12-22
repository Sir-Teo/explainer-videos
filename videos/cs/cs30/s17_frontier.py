from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

from explainer.cs import *  # noqa: F403
from videos.cs.cs30.common import (BG, CTRL, DATA, HEAD, LAM, NO, PART, YES, grid_table)


class Frontier(WatchScene):
    def construct(self):
        self.card()
        self.breaks()
        self.lattice_doubt()

    def card(self):
        self.chapter(16, r"Frontier: \ post-quantum and beyond", r"What is still unknown about public keys?", lit=(2022, 2024, 2025), extra=((2022, r"SIKE and Rainbow broken"),
                                                           (2024, r"a quantum LWE claim, \ withdrawn"),
                                                           (2025, r"HQC chosen")), part=PART, said="Chapter sixteen. The frontier: post-quantum, and beyond.")

    def breaks(self):
        self.ask(r"SIKE, a post-quantum finalist, fell in 2022. \\ Broken by...", [r"a quantum computer",
                 r"a laptop, in about an hour"], 1,
                 say="SIKE was a finalist in the post-quantum contest. In 2022 it was broken. By what?",
                 reveal="By a classical computer, in about an hour.")
        head = label(r"New assumptions, \ new breaks", font_size=34).to_edge(UP, buff=0.3)
        tab = grid_table([r"family", r"example", r"status"], [
            [r"lattices", r"ML-KEM, \ ML-DSA", r"standardised, \ 2024"],
            [r"hash functions", r"SLH-DSA", r"standardised, \ 2024"],
            [r"codes \ (Part 28)", r"HQC, \ Classic McEliece", r"HQC chosen as a backup, \ 2025"],
            [r"multivariate", r"Rainbow", r"broken \ (Beullens, 2022): \ a weekend on a laptop"],
            [r"isogenies", r"SIKE", r"broken \ (Castryck and Decru, 2022): \ an hour on one core"],
        ], widths=[2.6, 3.4, 5.6], row_h=0.55, font_size=21, mono_cols=())
        tab.next_to(head, DOWN, buff=0.5)
        for r in (4, 5):
            tab.cells[r][2].set_color(NO)
        for r in (1, 2, 3):
            tab.cells[r][2].set_color(YES)
        lines = VGroup(
            label(r"SIKE had just entered the fourth round of NIST's process; \ it fell to a 1997 theorem about curves",
                  font_size=21, color=WHITE),
            label(r"the lesson: \ assumptions earn trust only by surviving years of attack; \ so deploy "
                  r"\textbf{hybrids}, \ and keep a diverse backup", font_size=21, color=HEAD),
        ).arrange(DOWN, buff=0.16).to_edge(DOWN, buff=0.4)
        with self.voiceover(
            "Post-quantum cryptography rests on younger assumptions, and some have not survived. <bookmark mark='a'/> "
            "Lattices and hash functions became standards in 2024. In 2025 a code-based scheme, HQC, built on Part 28's "
            "mathematics, was chosen as a backup with a different foundation. <bookmark mark='b'/> But in 2022 two "
            "leading candidates fell. Ward Beullens broke the Rainbow signature scheme with a weekend on a laptop. Wouter "
            "Castryck and Thomas Decru broke SIKE, based on maps between elliptic curves, in about an hour on one core, "
            "using a theorem from 1997 that nobody had connected to it. <bookmark mark='c'/> The lesson is old: an "
            "assumption earns trust only by surviving years of attack. That is why new systems combine a classical "
            "and a post-quantum algorithm, and why the standards keep backups built on different mathematics."
        ) as vo:
            self.play(FadeIn(head), FadeIn(VGroup(*tab.cells[0])), FadeIn(tab.rule))
            vo.wait_until("a")
            self.play(FadeIn(VGroup(*tab.cells[1], *tab.cells[2], *tab.cells[3])))
            vo.wait_until("b")
            self.play(FadeIn(VGroup(*tab.cells[4], *tab.cells[5])), FadeIn(lines[0]))
            vo.wait_until("c")
            self.play(FadeIn(lines[1]))
        self.wait(0.3)
        self.clear_scene()

    def lattice_doubt(self):
        def lattice():
            return VGroup(*[Dot([0.85 * i + 0.3 * j, 0.75 * j, 0], radius=0.1, color=HEAD if (i, j) == (0, 0) else LAM) for i in range(-3, 4) for j in range(-2, 3)])
        with self.voiceover(
            "Even lattices carry uncertainty. <bookmark mark='a'/> Their security levels are estimates: the best known "
            "reduction attacks, extrapolated to hundreds of dimensions. <bookmark mark='b'/> Those estimates have moved, "
            "as better sieving algorithms took bits off the security of every scheme. <bookmark mark='c'/> In April 2024 "
            "a preprint claimed a quantum algorithm solving learning with errors in polynomial time, which would have "
            "broken the new standards before they were published. <bookmark mark='d'/> Within ten days, readers found "
            "a bug, and the claim was withdrawn. <bookmark mark='e'/> Nothing proves that lattice problems resist "
            "quantum computers. As with factoring before Shor, we know only that nobody has found a way."
        ) as vo:
            B.storyboard(self, vo, "abcde", [
                B.Panel(B.row(lattice(), label("?", font_size=170, color=HEAD), buff=0.8), r"how hard are lattices, really?", HEAD),
                B.Panel(B.row(B.plot((lambda x: 0.05 + 0.9 * x ** 2.4, DATA), w=6.5, h=3), buff=0), r"security levels are extrapolations (schematic)", WHITE),
                B.Panel(B.row(pix.math(r"2^{\lambda}", GREY_B, 150), B.arrow(), pix.math(r"2^{\lambda - \varepsilon}", HEAD, 150), buff=0.8), r"and better sieves keep shaving bits", HEAD),
                B.Panel(B.row(D.newspaper(2.4), B.pic("explosion", 2.4), buff=1.0), r"April 2024: LWE broken by quantum computers?", NO),
                B.Panel(B.row(B.crossed(D.newspaper(2.4)), B.named(B.say_("10", YES, 150), r"days later", GREY_A, 50), buff=1.3), r"a bug was found, and the claim withdrawn", YES),
                B.Panel(B.row(B.pic("shield_check", 2.2), label("?", font_size=170, color=GREY_A), buff=0.8), r"no proof: only that nobody has found the way", GREY_A),
            ])
        self.clear_scene()

