from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs30.common import (BG, CTRL, DATA, HEAD, LAM, NO, PART, YES, grid_table)


class Frontier(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.breaks()
        self.lattice_doubt()

    def way_in(self):
        with self.voiceover(
            "A skydiver wears two parachutes. The second one isn't there because the first is bad. It's there "
            "because nobody can be quite sure. <bookmark mark='a'/> Now suppose the old parachute has worked for "
            "forty years, but it will fail on one day that's coming. The new one has hardly ever been used. "
            "<bookmark mark='b'/> Which would you jump with? <bookmark mark='c'/> The people who protect the "
            "internet had to answer that, and so they've strapped on both."
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(B.row(D.shield(2.4) if hasattr(D,"shield") else B.pic("shield_check",2.4),B.say_("+","#9CA3AF",100),B.pic("shield_check",2.4),buff=0.6), r"one, and one to spare"),
                B.Panel(B.row(B.named(B.pic("shield_check",2.2),r"old",size=50),B.named(B.pic("light_bulb",2.0),r"new",size=50),buff=1.4), r"proven, or hardly tried"),
                B.Panel(B.row(picture("person").scale_to_fit_height(2.0),B.say_("?","#FFD166",165),buff=0.8), r"which would you trust?"),
                B.Panel(B.row(B.pic("world",2.4),B.pic("lock",1.8),B.pic("lock",1.8),buff=0.6), r"the internet wears both"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(16, r"Frontier: \ post-quantum and beyond", r"What is still unknown about public keys?", lit=(2022, 2024, 2025), extra=((2022, r"SIKE and Rainbow broken"),
                                                           (2024, r"a quantum LWE claim, \ withdrawn"),
                                                           (2025, r"HQC chosen")), part=PART, said="Chapter sixteen. The frontier: post-quantum, and beyond.")

    def breaks(self):
        self.ask(r"SIKE, a post-quantum candidate, fell in 2022. \\ Broken by...", [r"a quantum computer",
                 r"a laptop, in about an hour"], 1,
                 say="SIKE was still in the running in the post-quantum contest. In 2022 it was broken. By what?",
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
            
            "The new parachutes really are new, and some have already torn. <bookmark mark='a'/> Lattices and "
            "hashes became standards in 2024. In 2025 a third kind, HQC, was chosen as a backup. It's built on "
            "the codes from Part 28. <bookmark mark='b'/> But look at 2022. Ward Beullens broke one of the "
            "favourites, a signature scheme called Rainbow, in a weekend on a laptop. Then Wouter Castryck and "
            "Thomas Decru broke another, SIKE, in about an hour on a single core. They used a theorem from 1997 "
            "that nobody had thought of trying. <bookmark mark='c'/> You can only trust a lock that people have "
            "attacked for years. So new systems use an old one and a new one together, and keep spares made in "
            "another way."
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
            
            
            "And how sure are we about lattices? Not entirely. <bookmark mark='a'/> We take the best attacks we "
            "know, and work out how they'd do in hundreds of dimensions. <bookmark mark='b'/> Those sums have "
            "moved, because the attacks got better and took a little off every scheme. <bookmark mark='c'/> Then, "
            "in April 2024, a paper claimed that a quantum computer could break them outright. The new standards "
            "weren't even out yet. <bookmark mark='d'/> Within ten days they'd found a mistake, and the claim was "
            "withdrawn. <bookmark mark='e'/> So there's no proof that lattices are safe from quantum computers. "
            "All we know is that nobody has found a way. Before Shor, that was true of RSA."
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
