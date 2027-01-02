from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs27.common import (BG, CTRL, DATA, HEAD, LAM, NO, PART, YES, fit_right, grid_table)


class Frontier(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.ladder()
        self.mipstar()
        self.practice()
        self.open_()

    def way_in(self):
        with self.voiceover(
            "The police question two witnesses in separate rooms. Together, they could patch up their story as "
            "they went along. <bookmark mark='a'/> Apart, one slip gives them away. So two liars are easier to "
            "catch than one. <bookmark mark='b'/> Now suppose the two share something odd from quantum physics, "
            "and it ties their answers together. <bookmark mark='c'/> They still can't talk. How much could you "
            "get them to prove?"
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(B.row(D.person(2.4),B.pic("separator",2.4) if 0 else pix.box("","#9CA3AF",10,w=0.25,h=2.8),D.person(2.4),buff=0.9), r"two witnesses, two rooms"),
                B.Panel(picture("speech vs speech"), r"one slip gives them away"),
                B.Panel(picture("person + qubit + person"), r"tied together by physics"),
                B.Panel(picture("clipboard > ?"), r"how much can they prove?"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(15, r"Frontier: \ MIP* = RE \ and proofs in practice", r"What can a verifier check, \ and how cheaply?", lit=(1988, 2020), extra=((1991, r"MIP = NEXP"), (2016, r"Groth16"), (2020, r"MIP* = RE")), part=PART, said="Chapter fifteen. The frontier: MIP star equals RE, and proofs in practice.")

    def ladder(self):
        head = label(r"More provers, \ more power", font_size=34).to_edge(UP, buff=0.3)
        rungs = [
            (r"NP", r"read a proof", r"Part 26", DATA),
            (r"IP = PSPACE", r"question one prover, \ with coins", r"Shamir, 1990", YES),
            (r"MIP = NEXP", r"question \textbf{two} provers \\ who cannot talk to each other", r"Babai, \ Fortnow, \ "
             r"Lund, 1991", HEAD),
            (r"MIP* = RE", r"two provers who share \\ \textbf{quantum entanglement}", r"Ji, \ Natarajan, \ Vidick, \\ "
             r"Wright, \ Yuen, 2020", NO),
        ]
        rows = VGroup()
        for i, (cls, how, who, col) in enumerate(rungs):
            box = RoundedRectangle(width=3.2, height=0.8, corner_radius=0.12, stroke_color=col, stroke_width=2.5,
                                   fill_color=col, fill_opacity=0.12)
            c = label(cls, font_size=24, color=col).move_to(box)
            h = label(how, font_size=19, color=WHITE)
            w = label(who, font_size=17, color=GREY_A)
            row = VGroup(VGroup(box, c), h, w)
            h.next_to(box, RIGHT, buff=0.5)
            w.next_to(box, RIGHT, buff=5.0)
            rows.add(row)
        rows.arrange(UP, buff=0.35, aligned_edge=LEFT).next_to(head, DOWN, buff=0.5).to_edge(LEFT, buff=0.8)
        for r in rows:
            r[1].next_to(r[0], RIGHT, buff=0.5)
            r[2].next_to(r[0], RIGHT, buff=5.2)
        arrows = VGroup(*[Arrow(rows[i][0].get_top(), rows[i + 1][0].get_bottom(), buff=0.05, color=GREY_B,
                                stroke_width=2.5, max_tip_length_to_length_ratio=0.3) for i in range(3)])
        note = label(r"RE: \ everything a program can \textbf{confirm}, \ including ``this program halts'' "
                     r"\ (Part 25)", font_size=21, color=NO).to_edge(DOWN, buff=0.45)
        with self.voiceover(
            
            "Here's the ladder, from one witness to two. <bookmark mark='a'/> A written proof gives you NP. "
            "<bookmark mark='b'/> A conversation with one prover gives you everything that polynomial memory can "
            "do. <bookmark mark='c'/> Two provers who can't talk to each other give you much more, a class called "
            "NEXP. They may agree on a plan beforehand. <bookmark mark='d'/> Now let them share quantum "
            "entanglement. In 2020 came the astonishing answer: you can check anything a computer could ever "
            "confirm. <bookmark mark='e'/> That includes the claim that some program halts. It doesn't mean we "
            "can decide whether programs halt. If it never does, no prover may be able to convince you of "
            "anything."
        ) as vo:
            self.play(FadeIn(head))
            for i, mk in enumerate("abcd"):
                vo.wait_until(mk)
                anims = [FadeIn(rows[i], shift=UP * 0.1)]
                if i:
                    anims.append(GrowArrow(arrows[i - 1]))
                self.play(*anims)
            vo.wait_until("e")
            self.play(FadeIn(note))
        self.wait(0.3)
        self.clear_scene()

    def mipstar(self):
        self.ask(r"Two provers share entanglement and can't talk. \\ A verifier can check...", [r"NP",
                 r"NEXP", r"the halting problem"], 2,
                 say="Two provers who share quantum entanglement but can't communicate. How much can a verifier check?",
                 reveal="Everything recursively enumerable, the halting problem included: MIP star equals RE.")
        with self.voiceover(
            
            "And then it spilled over into physics. <bookmark mark='a'/> You question two players who can't talk, "
            "and watch how well their answers match. Entanglement helps the honest ones, and the cheats as well. "
            "<bookmark mark='b'/> How much of it might they need? There's no limit you can work out in advance. "
            "<bookmark mark='c'/> The trick is a game that checks another, longer game, which checks another, and "
            "so on. We're only giving you the outline. <bookmark mark='d'/> Physicists have two ways of "
            "describing separate systems, and everyone wondered whether they always agree. They don't. <bookmark "
            "mark='e'/> And that also answers a famous question in pure mathematics, which Alain Connes had "
            "raised in 1976. <bookmark mark='f'/>"
        ) as vo:
            B.storyboard(self, vo, "abcde", [
                B.Panel(B.then(B.pair(pix.box("proof", "#F6C453", 56)), B.pair(D.moon(0.9))), r"a proof idea that reached physics"),
                B.Panel(B.pair(D.person(2.2), B.say_(r"?", "#FF7A7A"), D.person(2.2, "#5BA8FF"), h=2.2, w=3.0, buff=0.6), r"one asks; two must agree without talking"),
                B.Panel(B.pair(B.say_(r"$\infty$", "#4CD98A"), B.pic("links"), h=2.6, w=3.6, buff=0.7), r"how much entanglement? no limit known"),
                B.Panel(B.then(B.pair(pix.box("game", "#5BA8FF", 72)), B.pair(pix.box("game", "#5BA8FF", 48)), B.pair(pix.box("game", "#5BA8FF", 32))), r"games that check games"),
                B.Panel(B.pair(B.pic("two_squares"), B.say_(r"$\ne$", "#FF9F43"), h=2.6, w=3.6, buff=0.7), r"two pictures of quantum physics, not the same"),
                B.Panel(B.pair(D.book(1.8), B.pic("chain_break"), h=2.6, w=3.6, buff=0.7), r"and Connes' 1976 conjecture falls"),
            ])
        self.clear_scene()

    def practice(self):
        head = label(r"Proofs in practice: \ succinct arguments", font_size=32).to_edge(UP, buff=0.3)
        steps = [(r"computation", r"a program, \\ a circuit", DATA),
                 (r"arithmetize", r"polynomials \\ over a field", HEAD),
                 (r"sum-check / PCP", r"chapters 6 and 8", YES),
                 (r"commit", 'PCS / oracle commitments', LAM),
                 (r"Fiat--Shamir", r"hash replaces \\ the verifier's coins", CTRL)]
        boxes = VGroup()
        for t, s, c in steps:
            b = RoundedRectangle(width=2.2, height=1.3, corner_radius=0.12, stroke_color=c, stroke_width=2.5)
            boxes.add(VGroup(b, label(t, font_size=19, color=c).move_to(b.get_center() + UP * 0.28),
                             label(s, font_size=15, color=GREY_A).move_to(b.get_center() + DOWN * 0.25)))
        boxes.arrange(RIGHT, buff=0.38).next_to(head, DOWN, buff=0.5)
        arrows = VGroup(*[Arrow(boxes[i].get_right(), boxes[i + 1].get_left(), buff=0.04, color=GREY_B,
                                stroke_width=2, max_tip_length_to_length_ratio=0.35) for i in range(4)])
        lines = VGroup(
            label('proof size, verifier work and setup depend on the system, security parameters and public input', font_size=21, color=WHITE),
            label(r"Kilian \ (1992), \ Micali \ (1994): \ PCPs plus hashing; \ GKR \ (2008): \ sum-check for "
                  r"delegating computation", font_size=21, color=GREY_A),
            label(r"Groth \ (2016): \ three group elements; \ Zcash \ (2016) \ made them zero-knowledge payments",
                  font_size=21, color=HEAD),
            label('validity rollups: aggregate argument; optimistic rollups use dispute mechanisms',
                  font_size=21, color=YES),
            label(r"\textbf{zkVMs}: \ proofs that a whole RISC-V program ran correctly \ (Part 6's machine, "
                  r"certified)", font_size=21, color=DATA),
            label(r"the cost: \ the prover is still orders of magnitude slower than running the program", font_size=21,
                  color=NO),
        ).arrange(DOWN, buff=0.2).next_to(boxes, DOWN, buff=0.45)
        with self.voiceover(
            
            "Today you can send a short proof that a long computation was done right. Here's the recipe. "
            "<bookmark mark='a'/> Turn the computation into equations between numbers. Sum-check often helps with "
            "that. <bookmark mark='b'/> Seal the big tables, so that nobody can change them later. How you seal "
            "them decides what you have to trust. <bookmark mark='c'/> Let a hash ask the questions, so that no "
            "conversation is needed. That's safe for suitable systems, under assumptions. <bookmark mark='d'/> "
            "One popular system, Groth16, makes proofs just three numbers long, but it needs a trusted setup. "
            "Others don't, and their proofs are longer. <bookmark mark='e'/> Some blockchains use this to check "
            "thousands of payments at once. <bookmark mark='f'/> Others prove that a whole program ran correctly. "
            "Short doesn't mean secret, though. That's an extra. <bookmark mark='g'/> And making the proof is "
            "still slow."
        ) as vo:
            self.play(FadeIn(head))
            vo.wait_until("a")
            self.play(LaggedStart(*[FadeIn(b) for b in boxes], lag_ratio=0.4),
                      LaggedStart(*[GrowArrow(a) for a in arrows], lag_ratio=0.4), run_time=5.0)
            for mk, ln in zip("bcdefg", lines):
                vo.wait_until(mk)
                self.play(FadeIn(ln, shift=UP * 0.1))
        self.wait(0.3)
        self.clear_scene()

    def open_(self):
        with self.voiceover(
            
            "Here's what nobody knows yet. <bookmark mark='a'/> Does luck ever truly help a fast program? Most "
            "people think it doesn't. <bookmark mark='b'/> Are those clock puzzles as hard as we suspect? "
            "<bookmark mark='c'/> Do the three guesses about speed hang together? <bookmark mark='d'/> Is the "
            "permanent really harder than the determinant, for circuits that add and multiply? <bookmark "
            "mark='e'/> Can we build secrets on problems that are hard only in the worst case? <bookmark "
            "mark='f'/> When a three-glance test passes, exactly how much does it tell you about large tables? "
            "We've only settled the smallest ones. <bookmark mark='g'/> That last one is your research problem. "
            "Start from complete small cases, and see which pattern you can prove."
        ) as vo:
            B.storyboard(self, vo, "abcdefg", [
                B.Panel(B.row(B.pic("light_bulb", 2.8), label("?", font_size=180, color=HEAD), buff=0.7), r"open problems", HEAD),
                B.Panel(B.row(B.pic("dice", 2.2), pix.math(r"\mathrm{P} \stackrel{?}{=} \mathrm{BPP}", HEAD, 140), buff=0.9), r"does luck help?", WHITE),
                B.Panel(B.row(pix.graph({"a": (0, 0), "b": (3, 0)}, ["ab"], names={"a": "3", "b": "5"}, r=0.8, size=70), label("?", font_size=170, color=HEAD), buff=0.9), r"are unique games hard?", WHITE),
                B.Panel(B.row(*[pix.box(t, c, 60) for t, c in ((r"SETH", NO), (r"3SUM", DATA), (r"APSP", LAM))], buff=1.2), r"how do these three relate?", WHITE),
                B.Panel(B.row(pix.math(r"\det", YES, 150), label(r"$\neq$", font_size=120, color=GREY_B), pix.math(r"\mathrm{perm}", NO, 150), label("?", font_size=150, color=HEAD), buff=0.7), r"one is easy; must the other be hard?", WHITE),
                B.Panel(B.row(pix.box(r"worst case", NO, 58), B.arrow(), B.pic("lock", 2.2), label("?", font_size=150, color=HEAD), buff=0.6), r"can secrets rest on worst-case hardness?", WHITE),
                B.Panel(B.row(pix.math(r"f(x) + f(y) = f(x + y)", DATA, 110), pix.tick(1.0), buff=0.7), r"how much does a small test tell you?", WHITE),
                B.Panel(B.row(pix.grid([format(k * 11 % 16, "04b") for k in range(8)], on=LAM, side=0.42), B.arrow(), label(r"for every $n$?", font_size=80, color=LAM), buff=0.8), r"the research problem: the small case first", LAM),
            ])
        self.clear_scene()
