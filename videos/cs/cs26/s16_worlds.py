from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

from explainer.cs import *  # noqa: F403
from videos.cs.cs26.common import (BG, CTRL, DATA, HEAD, LAM, NO, PART, YES, fit_right)


class Worlds(WatchScene):
    def construct(self):
        self.card()
        self.five()
        self.if_equal()
        self.unprovable()

    def card(self):
        self.chapter(15, r"Five possible worlds", r"What would each answer mean?", lit=(1995,), extra=((1995, r"Impagliazzo"),), part=PART, said="Chapter fifteen. Five possible worlds.")

    def five(self):
        head = label(r"Impagliazzo's five worlds \ (1995)", font_size=34).to_edge(UP, buff=0.3)
        worlds = [
            (r"Algorithmica", 'P = NP: \\\\ polynomially bounded \\\\ verifiable search is easy', YES),
            (r"Heuristica", 'worst-case hard; \\\\ average easy on relevant \\\\ samplable distributions', DATA),
            (r"Pessiland", r"hard on average, \\ but no one-way functions: \\ the worst of both", NO),
            (r"Minicrypt", 'one-way functions; \\\\ private-key primitives; \\\\ no public-key crypto', LAM),
            (r"Cryptomania", 'public-key capabilities \\\\ exist as well \\\\ (Part 30)',
             HEAD),
        ]
        cards = VGroup()
        for nm, d, col in worlds:
            box_ = RoundedRectangle(width=2.5, height=3.0, corner_radius=0.15, stroke_color=col, fill_color=BG,
                                    fill_opacity=1)
            t = label(nm, font_size=22, color=col).move_to(box_.get_top() + DOWN * 0.4)
            dd = label(d, font_size=17, color=WHITE).next_to(t, DOWN, buff=0.35)
            if dd.width > 2.3:
                dd.width = 2.3
            cards.add(VGroup(box_, t, dd))
        cards.arrange(RIGHT, buff=0.18).next_to(head, DOWN, buff=0.5)
        arrow = Arrow(cards[0].get_bottom() + DOWN * 0.3, cards[-1].get_bottom() + DOWN * 0.3, buff=0, color=GREY_B)
        al = VGroup(label(r"algorithms win", font_size=18, color=YES).next_to(arrow.get_start(), DOWN, buff=0.12),
                    label(r"cryptography wins", font_size=18, color=HEAD).next_to(arrow.get_end(), DOWN, buff=0.12))
        note = label('hypothetical worlds with distributional / security assumptions; P $\\ne$ NP alone does not choose one',
                     font_size=22, color=WHITE).to_edge(DOWN, buff=0.4)
        with self.voiceover(
            "Impagliazzo's five worlds organize hypothetical possibilities. <bookmark mark='a'/> Algorithmica means P equals NP. <bookmark mark='b'/> Heuristica keeps worst-case hardness while NP problems are easy on the relevant efficiently samplable distributions; it does not say every generated input is easy. <bookmark mark='c'/> Pessiland has average-case hard NP problems but no one-way functions. <bookmark mark='d'/> Minicrypt has one-way functions and the private-key primitives they imply, while public-key cryptography remains unavailable in the intended picture. <bookmark mark='e'/> Cryptomania adds public-key cryptographic capabilities. These are informal worlds with specific distributional and security assumptions, rather than five proven consistency theorems. <bookmark mark='f'/> P differs from NP alone does not choose among the average-case and cryptographic worlds. Parts 29 and 30 develop those distinctions."
        ) as vo:
            self.play(FadeIn(head))
            for mk, c in zip("abcde", cards):
                vo.wait_until(mk)
                self.play(FadeIn(c, shift=UP * 0.1))
            self.play(GrowArrow(arrow), FadeIn(al))
            vo.wait_until("f")
            self.play(FadeIn(note))
        self.wait(0.3)
        self.clear_scene()

    def if_equal(self):
        self.ask(r"If $P = NP$, with a fast algorithm. \\ What breaks first?", [r"nothing much",
                 r"most of public-key cryptography"], 1,
                 say="Suppose P equals NP, with a practical algorithm. What would break?",
                 reveal="Most of public-key cryptography, along with the hardness of finding proofs.")
        with self.voiceover(
            "What would P equals NP imply? <bookmark mark='a'/> A bounded proof search with an efficiently checkable formal proof could recover a proof in polynomial time in the statement and the chosen length bound. It would not decide unbounded mathematical truth. <bookmark mark='b'/> Efficiently verifiable finite scheduling and routing objectives could be optimized through decision queries. <bookmark mark='c'/> Certain bounded circuit-learning searches would become efficient; finding the smallest unrestricted program remains undecidable. <bookmark mark='d'/> Computational cryptography based on one-way functions would fail. Information-theoretic secrecy, including a properly used one-time pad, is outside that conclusion. <bookmark mark='e'/> Large exponents, constants and the need to identify an algorithm could still make the theorem impractical. <bookmark mark='f'/> Historical opinion polls measure researchers' beliefs, not evidence of a mathematical separation. <bookmark mark='g'/> The Clay prize recognizes a valid resolution; neither applications nor consensus substitute for a proof."
        ) as vo:
            B.storyboard(self, vo, ["a", "b", "c", "d", "Large exponents", "f", "g"], [
                B.Panel(B.pair(B.say_(r"$P = NP$", "#5AC8FA"), B.say_(r"?", "#5AC8FA"), h=2.6, w=3.6, buff=0.7), r"suppose it were true"),
                B.Panel(B.then(B.pair(D.book(1.8)), B.pair(B.pic("light_bulb"))), r"short proofs would be easy to find"),
                B.Panel(B.pair(D.truck(2.4), B.pic("calendar"), h=2.6, w=3.6, buff=0.7), r"perfect routes and timetables"),
                B.Panel(B.then(B.pair(D.chip(1.6)), B.pair(D.chip(0.9))), r"the smallest circuit for a job"),
                B.Panel(B.pair(B.pic("chain_break"), B.pic("lock"), h=2.6, w=3.6, buff=0.7), r"and codes would break"),
                B.Panel(B.pair(B.say_(r"$n^{100}$", "#48D6C8"), B.pic("hourglass"), h=2.6, w=3.6, buff=0.7), r"unless the exponent is huge"),
                B.Panel(B.pair(B.pic("hand"), B.say_(r"?", "#FF7AC6"), h=2.6, w=3.6, buff=0.7), r"a poll of experts is not a proof"),
                B.Panel(B.row(D.trophy(2.0), B.named(B.pair(B.say_(r"\$1M", "#FFD166")), r"for a proof, either way", size=40), buff=0.9), r"the prize"),
            ])
        self.clear_scene()

    def unprovable(self):
        with self.voiceover(
            "Could the unrelativized question be independent of our axioms? <bookmark mark='a'/> Part 25 explained that effective arithmetic theories can leave statements undecided. <bookmark mark='b'/> P differs from NP can be expressed by saying that every clocked polynomial-time SAT decider has a finite counterexample. Encoding machines and polynomial clocks gives a universal-existential arithmetic form; quantifier count alone is no evidence of independence. <bookmark mark='c'/> Relative independence examples concern particular constructed oracles and specified formal theories. They do not prove that ordinary P versus NP is independent of ZFC. <bookmark mark='d'/> No such independence conclusion is established here. <bookmark mark='e'/> The connections between algorithms and lower bounds instead provide concrete mathematical methods for continued work."
        ) as vo:
            B.storyboard(self, vo, "abcde", [
                B.Panel(B.row(pix.math(r"\mathsf{P} \overset{?}{=} \mathsf{NP}", HEAD, 150), B.pic("lock", 2.2), buff=1.1), r"could nobody ever prove it?", HEAD),
                B.Panel(B.row(D.book(2.0, DATA), pix.math(r"\nvdash", NO, 150), pix.math(r"G", HEAD, 170), buff=0.8), r"some statements escape their axioms: Part 25", WHITE),
                B.Panel(B.row(pix.math(r"\forall\, M\ \exists\, x", DATA, 140), pix.math(r"M(x) \text{ wrong}", NO, 100), buff=0.7), r"``every fast solver fails somewhere''", DATA),
                B.Panel(B.row(pix.box(r"special oracles", GREY_B, 58), pix.math(r"\neq", NO, 130), pix.box(r"our question", HEAD, 58), buff=0.7), r"what is known concerns other worlds", HEAD),
                B.Panel(B.row(B.pic("clipboard", 2.4), pix.math(r"?", YES, 180), buff=1.0), r"nobody has shown it here", YES),
                B.Panel(B.row(pix.box(r"algorithm", DATA, 64), B.arrow(), pix.box(r"lower bound", YES, 64), buff=0.8), r"the irony: the best bounds come from algorithms", GREY_A),
            ])
        self.clear_scene()
