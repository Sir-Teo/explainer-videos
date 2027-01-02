from __future__ import annotations

from explainer import storyboard as B
from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs25.common import (CTRL, DATA, HEAD, LAM, NO, PART, YES, mono)


class Classes(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.defs()
        self.map_()

    def way_in(self):
        with self.voiceover(
            "You're waiting at a country bus stop, and there's no timetable. <bookmark mark='a'/> If the bus "
            "comes, you'll know for certain that there is one. <bookmark mark='b'/> But it's been an hour, and "
            "the road is empty. Is there no bus, or is it just late? <bookmark mark='c'/> Waiting can only ever "
            "tell you yes. Some questions about programs are exactly like that."
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(picture("p1 > clock"), r"a stop with no timetable"),
                B.Panel(B.row(B.pic('bus', 3.2), B.say_(r'yes!', '#4CD98A', 130), buff=0.8), r"if it comes, you know"),
                B.Panel(picture("!bus"), r"never, or only late?"),
                B.Panel(picture("hourglass > ?"), r"waiting never says no"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(1, r"Decidable and recognizable", r"What does it mean to half-solve a problem?", lit=(1936, 1944), extra=((1936, r"Turing; \ Church"), (1944, r"Post's r.e. sets")), part=PART, said="Chapter one. Decidable, and recognizable.")

    def defs(self):
        self.wrong_idea(r"Undecidable means \\ nobody has found the algorithm yet",
                        r"It means a proof that no algorithm can exist",
                        narration="Undecidable sounds like unsolved: nobody has found the algorithm yet.",
                        right_narration="It's much stronger: a proof that no algorithm can ever exist, however clever.")
        self.clear_scene()
        head = label(r"Three ways a machine can answer", font_size=34).to_edge(UP, buff=0.35)
        rows = VGroup(
            label(r"\textbf{decidable}: \ a machine that \textbf{always halts}, \ saying yes on members and no on the "
                  r"rest", font_size=22, color=YES),
            label('\\textbf{recognizable}: accepts every member, never a nonmember; \\ nonmembers may reject or diverge', font_size=22, color=DATA),
            label(r"\textbf{co-recognizable}: \ its complement is recognizable: \ the machine can confirm every "
                  r"\textbf{no}", font_size=22, color=LAM),
            MathTex(r"K = \{\, \langle M \rangle : M \text{ halts on its own description} \,\}", font_size=34,
                    color=HEAD),
            label(r"$K$ is recognizable: \ run $M$ on $\langle M \rangle$ and say yes if it stops \ (the universal "
                  r"machine of Part 1)", font_size=22, color=WHITE),
            label(r"$K$ is not decidable: \ Part 1's diagonal argument", font_size=22, color=NO),
        ).arrange(DOWN, buff=0.32).next_to(head, DOWN, buff=0.45)
        with self.voiceover(
            
            "So there are better and worse answers. <bookmark mark='a'/> The best is a machine that always stops, "
            "with the right answer: a decider. <bookmark mark='b'/> Weaker is the bus stop. Every yes is right, "
            "but a no may take for ever. That's a recognizer. <bookmark mark='c'/> Or only the noes are certain. "
            "<bookmark mark='d'/> The famous example is K, the machines that stop when fed their own description. "
            "<bookmark mark='e'/> To confirm one, just run it. <bookmark mark='f'/> But no machine can decide K "
            "in every case."
        ) as vo:
            self.play(FadeIn(head))
            for mk, r_ in zip("abcdef", rows):
                vo.wait_until(mk)
                self.play(FadeIn(r_, shift=UP * 0.1))
        self.wait(0.3)
        self.clear_scene()

    def map_(self):
        self.ask(r"The set of halting machines. \\ Recognizable?", [r"yes", r"no"], 0,
                 say="Halting is undecidable. But is it recognizable: can a machine at least say yes to every halting program?",
                 reveal="Yes: run it, and say yes if it halts. It's the no answers that can never be guaranteed.")
        head = label(r"The map", font_size=34).to_edge(UP, buff=0.3)
        re_ = Ellipse(width=7.0, height=4.2, color=DATA).set_fill(DATA, 0.08).shift(LEFT * 1.3 + DOWN * 0.3)
        co = Ellipse(width=7.0, height=4.2, color=LAM).set_fill(LAM, 0.08).shift(RIGHT * 1.3 + DOWN * 0.3)
        rl = label(r"recognizable", font_size=22, color=DATA).move_to(re_.get_center() + LEFT * 2.0 + UP * 1.4)
        cl = label(r"co-recognizable", font_size=22, color=LAM).move_to(co.get_center() + RIGHT * 2.0 + UP * 1.4)
        dl = label(r"decidable", font_size=22, color=YES).move_to(DOWN * 0.3 + UP * 0.9)
        dots_ = VGroup(
            VGroup(Dot(LEFT * 3.3 + DOWN * 0.4, color=HEAD), mono("K, HALT", 18, HEAD).next_to(LEFT * 3.3 + DOWN * 0.4,
                                                                                               DOWN, buff=0.1)),
            VGroup(Dot(RIGHT * 3.3 + DOWN * 0.4, color=HEAD), mono("complement of K", 18, HEAD).next_to(
                RIGHT * 3.3 + DOWN * 0.4, DOWN, buff=0.1)),
            VGroup(Dot(DOWN * 0.3, color=YES), mono("primes, CFG membership", 16, YES).next_to(DOWN * 0.3, DOWN,
                                                                                               buff=0.1)),
            VGroup(Dot(RIGHT * 5.2 + UP * 1.9, color=NO), mono("TOT: halts on every input", 16, NO).next_to(
                RIGHT * 5.2 + UP * 1.9, LEFT, buff=0.15)),
        )
        thm = label('\\textbf{theorem}: decidable $=$ recognizable $\\cap$ co-recognizable \\\\ dovetail both recognizers; wait for one to ACCEPT', font_size=21,
                    color=YES).to_edge(DOWN, buff=0.35)
        cor = label(r"so the complement of $K$ is \textbf{not} recognizable: \ otherwise $K$ would be decidable",
                    font_size=21, color=NO).next_to(thm, UP, buff=0.15)
        with self.voiceover(
            
            "Here they are as a map. <bookmark mark='a'/> On the left, questions where a yes can be confirmed. On "
            "the right, those where a no can. <bookmark mark='b'/> Where they overlap, you can confirm both, and "
            "that makes the question decidable. Run both machines in turn, and one of them must say yes. "
            "<bookmark mark='c'/> The halting set K is on the left only. Its opposite, never halting, can't be "
            "confirmed by any machine. <bookmark mark='d'/> And some questions are outside both. Does this "
            "program stop on every input? Neither answer can always be confirmed."
        ) as vo:
            self.play(FadeIn(head))
            vo.wait_until("a")
            self.play(Create(re_), Create(co), FadeIn(rl), FadeIn(cl))
            vo.wait_until("b")
            self.play(FadeIn(dl), FadeIn(dots_[2]), FadeIn(thm))
            vo.wait_until("c")
            self.play(FadeIn(dots_[0]), FadeIn(dots_[1]), FadeIn(cor))
            vo.wait_until("d")
            self.play(FadeIn(dots_[3]))
        self.wait(0.3)
        self.clear_scene()
