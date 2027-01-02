from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs26.common import (CTRL, DATA, HEAD, LAM, NO, PART, YES, fit_right)


class Ladner(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.theorem()
        self.candidates()

    def way_in(self):
        with self.voiceover(
            "Think of a muddy pool. Every spot anyone has measured is either ankle-deep or very deep. <bookmark "
            "mark='a'/> So you might guess there's a cliff down the middle, with nothing in between. <bookmark "
            "mark='b'/> But a few spots nobody has ever measured, <bookmark mark='c'/> and one of them guards "
            "secret messages all over the internet. Is there a slope down there after all?"
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(B.row(B.say_(r"ankle-deep","#4ADE80",64),B.pic("river",2.6),B.say_(r"very deep","#FF7A7A",64),buff=0.6), r"shallow or deep"),
                B.Panel(B.plot((lambda x: 0.85 if x<0.5 else 0.1,"#5AC8FA"),w=7,h=3.0), r"a cliff in the middle?"),
                B.Panel(picture("head_ruler > ?"), r"never measured"),
                B.Panel(picture("lock + envelope"), r"one of them guards secrets"),
            ])
        self.clear_scene()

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
            
            "Suppose P and NP really are different. <bookmark mark='a'/> Then Richard Ladner proved that there "
            "are problems in between: not in P, and not NP-complete either. <bookmark mark='b'/> His way is to "
            "take SAT and spoil it at certain lengths, so that there the answers are easy. <bookmark mark='c'/> "
            "The lengths are chosen very slowly, while the construction watches itself. Spoil too much, and it's "
            "in P. Spoil too little, and it's still complete. <bookmark mark='d'/> One after another, it defeats "
            "every fast method and every possible reduction. <bookmark mark='e'/> The result is a real problem "
            "that nobody would ever want to solve. So the next question is: does anything natural live in "
            "between?"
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
            
            "There are a few suspects. <bookmark mark='a'/> One is breaking a number into its factors. Much of "
            "today's secrecy online leans on that being hard, or on its cousin, the discrete logarithm. <bookmark "
            "mark='b'/> Another is telling whether two networks are the same. It has a nearly fast method, and if "
            "it were NP-complete, the tower of classes would fall. <bookmark mark='c'/> A third is this: given a "
            "full table of answers, what's the smallest circuit that produces it? <bookmark mark='d'/> Nobody has "
            "placed any of them. They could all still be in P. <bookmark mark='e'/> One large family never lands "
            "in between, though. Those are puzzles built from a fixed set of rules over a few values. In 2017 "
            "Andrei Bulatov and Dmitriy Zhuk proved that each one is either in P or NP-complete."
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
