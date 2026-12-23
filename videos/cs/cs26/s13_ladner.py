from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

from explainer.cs import *  # noqa: F403
from videos.cs.cs26.common import (CTRL, DATA, HEAD, LAM, NO, PART, YES, fit_right)


class Ladner(WatchScene):
    def construct(self):
        self.card()
        self.theorem()
        self.candidates()

    def card(self):
        self.chapter(12, r"Between P and NP-complete", r"If P $\ne$ NP, \ is every problem easy or complete?", lit=(1975,), extra=((1975, r"Ladner"),), part=PART, said="Chapter twelve. Between P and NP-complete.")

    def theorem(self):
        self.ask(r"If $P \ne NP$: is every NP problem \\ either in P or NP-complete?", [r"yes",
                 r"no: there are problems in between"], 1,
                 say="Suppose P is not NP. Is every problem in NP either easy or NP-complete?",
                 reveal="No. Ladner proved there are problems strictly in between.")
        head = label(r"Ladner's theorem \ (1975)", font_size=34).to_edge(UP, buff=0.35)
        np_ = Ellipse(width=6.4, height=3.8, color=HEAD).set_fill(HEAD, 0.05).shift(LEFT * 3.4 + DOWN * 0.5)
        p_ = Ellipse(width=2.0, height=1.4, color=DATA).set_fill(DATA, 0.2).move_to(np_.get_center() + LEFT * 1.7
                                                                                  + DOWN * 0.3)
        npc = Ellipse(width=2.0, height=1.4, color=NO).set_fill(NO, 0.2).move_to(np_.get_center() + RIGHT * 1.7
                                                                               + UP * 0.3)
        mid = Ellipse(width=1.6, height=1.0, color=LAM).set_fill(LAM, 0.25).move_to(np_.get_center() + DOWN * 1.0
                                                                                  + RIGHT * 0.4)
        labs = VGroup(label(r"P", font_size=22, color=DATA).move_to(p_), label(r"NP-complete", font_size=18,
                                                                              color=NO).move_to(npc),
                      label(r"NPI", font_size=20, color=LAM).move_to(mid),
                      label(r"NP \ (if P $\ne$ NP)", font_size=20, color=HEAD).next_to(np_.get_top(), DOWN, buff=0.15))
        lines = VGroup(
            flush(r"if P $\ne$ NP, \ there are problems in NP \\ that are \textbf{neither} in P \textbf{nor} "
                  r"NP-complete", font_size=21, color=WHITE),
            flush('proof sketch: restrict or pad SAT \\\\ at carefully selected lengths; \\\\ ordinary padding is not trivialization', font_size=21, color=DATA),
            flush('choose lengths by slow diagonalization: \\\\ too many holes puts it in P; \\\\ too few can retain completeness', font_size=21, color=GREY_A),
            flush(r"the construction defeats every polynomial algorithm \\ and every polynomial reduction in turn",
                  font_size=21, color=YES),
            flush(r"the problem it builds is artificial: \\ the question is which \textbf{natural} problems sit there",
                  font_size=21, color=HEAD),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.3).move_to(RIGHT * 3.5 + DOWN * 0.1)
        fit_right(lines)
        with self.voiceover(
            "Suppose P differs from NP. <bookmark mark='a'/> Ladner's theorem then supplies languages in NP that are neither in P nor NP-complete under polynomial-time many-one reductions. <bookmark mark='b'/> One proof uses a carefully controlled restriction or padding of satisfiability. This is a proof sketch, not a claim that ordinary padding makes SAT trivial. <bookmark mark='c'/> Delayed diagonalization chooses the growth rate slowly enough that the resulting language remains in NP. <bookmark mark='d'/> It defeats polynomial-time deciders and candidate completeness reductions in successive stages, under the assumption P differs from NP. <bookmark mark='e'/> The construction is artificial. Proving that a familiar natural candidate is intermediate remains a separate challenge."
        ) as vo:
            self.play(FadeIn(head), FadeIn(np_), FadeIn(p_), FadeIn(npc), FadeIn(labs[0]), FadeIn(labs[1]),
                      FadeIn(labs[3]))
            vo.wait_until("a")
            self.play(FadeIn(mid), FadeIn(labs[2]), FadeIn(lines[0]))
            for mk, ln in zip("bcde", lines[1:]):
                vo.wait_until(mk)
                self.play(FadeIn(ln, shift=UP * 0.1))
        self.wait(0.3)
        self.clear_scene()

    def candidates(self):
        def star5(r=1.4):
            # the five-cycle drawn as a star: the same graph
            pts = [r * np.array([np.sin(TAU * k / 5), np.cos(TAU * k / 5), 0]) for k in range(5)]
            return VGroup(*[Line(pts[k], pts[(k + 2) % 5], stroke_width=5, color=GREY_B) for k in range(5)],
                          *[Circle(radius=0.3, color=LAM, stroke_width=4, fill_color=BLACK, fill_opacity=1).move_to(p) for p in pts])
        with self.voiceover(
            "Several natural problems motivate the question. <bookmark mark='a'/> Suitable decision versions of factoring and discrete logarithm lie in NP intersect coNP. RSA inversion and Diffie-Hellman assumptions are related to those searches, but should not be described as proved equivalent to them. <bookmark mark='b'/> Graph isomorphism has a quasipolynomial algorithm and cannot be NP-complete under standard reductions unless the polynomial hierarchy collapses. <bookmark mark='c'/> The minimum circuit size problem is another candidate: given a full truth table, is there a small circuit computing it? <bookmark mark='d'/> None of these is proved intermediate; each might still be in P. Their possible NP-completeness has different known consequences. <bookmark mark='e'/> In contrast, Bulatov and Zhuk proved a dichotomy for each FIXED finite constraint language over a finite domain: its decision CSP is in P or NP-complete. The fixed-template condition matters."
        ) as vo:
            B.storyboard(self, vo, "abcde", [
                B.Panel(B.row(pix.box(r"P", YES, 80), pix.math(r"?", HEAD, 200), pix.box(r"NP-complete", NO, 70), buff=0.9), r"the suspects in between", HEAD),
                B.Panel(B.row(pix.math(r"8633 = 89 \times 97", HEAD, 130), B.pic("lock", 2.0), buff=0.9), r"factoring", HEAD),
                B.Panel(B.row(pix.ring(5, 1.4, color=DATA), pix.math(r"\cong\,?", WHITE, 130), star5(), buff=0.8), r"the same graph, drawn differently?", DATA),
                B.Panel(B.row(pix.bits("0110100110010110", size=60), B.arrow(), pix.box(r"smallest circuit?", LAM, 60), buff=0.6), r"minimum circuit size", LAM),
                B.Panel(B.row(*[B.named(pix.math(t, NO, 110), r"no proof", GREY_A, 48) for t in (r"\in \mathsf{P}\,?", r"\text{complete}?")], buff=1.6), r"none of them has been placed", NO),
                B.Panel(B.row(pix.box(r"P", YES, 90), pix.math(r"\text{or}", WHITE, 80), pix.box(r"NP-complete", NO, 80), buff=0.7), r"constraint problems: never in between (2017)", YES),
            ])
        self.clear_scene()
