from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs26.common import (BG, CTRL, DATA, HEAD, LAM, NO, PART, YES, fit_right)


class Worlds(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.five()
        self.if_equal()
        self.unprovable()

    def way_in(self):
        with self.voiceover(
            "One morning the news says that somebody has found a fast way to solve every puzzle whose answer is "
            "easy to check. <bookmark mark='a'/> By lunch, the lorries have perfect routes and the school "
            "timetable finally fits. <bookmark mark='b'/> By evening your bank has shut its website, because "
            "breaking its codes is a puzzle too. <bookmark mark='c'/> Was that a good day or a bad one?"
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(picture("newspaper > puzzle"), r"every puzzle, solved fast"),
                B.Panel(picture("truck + calendar"), r"perfect routes by lunch"),
                B.Panel(picture("bank_building > !lock"), r"codes are puzzles too"),
                B.Panel(picture("sun or storm"), r"a good day or a bad one?"),
            ])
        self.clear_scene()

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
            
            "In 1995 Russell Impagliazzo described five worlds, and we don't know which one is ours. <bookmark "
            "mark='a'/> In Algorithmica, P equals NP. <bookmark mark='b'/> In Heuristica, hard puzzles exist, but "
            "you never meet one. The ones that turn up are easy, apart from rare exceptions. <bookmark mark='c'/> "
            "Pessiland is the worst. Ordinary puzzles are hard, and you still can't build any codes out of them. "
            "<bookmark mark='d'/> In Minicrypt, some things are easy to do and hard to undo. That's enough for "
            "codes between people who already share a key. <bookmark mark='e'/> In Cryptomania, even strangers "
            "can agree on a secret. Everyone who shops online is betting on that one. <bookmark mark='f'/> "
            "Proving that P and NP are different would only rule out the first."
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
            
            
            "Suppose P equals NP, and suppose the method is practical. <bookmark mark='a'/> Any theorem with a "
            "reasonably short proof could be found by machine. <bookmark mark='b'/> Routes and timetables could "
            "be made as good as possible. <bookmark mark='c'/> You could find the smallest circuit that fits your "
            "examples. The shortest program would still be out of reach. <bookmark mark='d'/> And nearly all the "
            "codes on the internet would break. The one-time pad would survive, since it never depended on hard "
            "puzzles. <bookmark mark='e'/> Large exponents could still mean that nothing changes. <bookmark "
            "mark='f'/> Most researchers think that P and NP are different. An opinion poll isn't evidence, "
            "though. <bookmark mark='g'/> There's a million-dollar prize for a proof, whichever way it goes."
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
            
            "Could it be that nobody can ever prove it, one way or the other? <bookmark mark='a'/> We know that "
            "every strong system of axioms leaves some statements undecided. Might this be one? <bookmark "
            "mark='b'/> The claim says: every fast program for SAT makes a mistake somewhere. That's a statement "
            "about whole numbers, and it may or may not be provable. <bookmark mark='c'/> There are statements "
            "like it, about specially built oracles, that certain systems can't decide. But that's about those "
            "oracles. <bookmark mark='d'/> For the real question, nobody has shown anything of the kind. "
            "<bookmark mark='e'/> And meanwhile there's work to do, since a clever algorithm can turn into a "
            "proof that something else is hard."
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
