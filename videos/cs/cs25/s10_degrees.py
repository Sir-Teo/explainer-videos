from __future__ import annotations

from explainer import storyboard as SB
from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs25.common import (fit_right, BG, CTRL, DATA, HEAD, LAM, NO, PART, YES, grid_table, mono)


class Degrees(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.oracles()
        self.ladder()
        self.post()

    def way_in(self):
        with self.voiceover(
            "You find a lamp, and the genie inside knows one thing. Show it any program, and it tells you whether "
            "that program ever stops. <bookmark mark='a'/> No more waiting. <bookmark mark='b'/> So you write new "
            "programs, and these ones may ask the genie for help while they run. <bookmark mark='c'/> Will they "
            "ever stop? The genie looks at them, and shrugs. You need a better genie."
        ) as vo:
            SB.storyboard(self, vo, "abc", [
                SB.Panel(picture("crystal"), r"it knows what stops"),
                SB.Panel(picture("!hourglass"), r"no more waiting"),
                SB.Panel(picture("code_page > crystal"), r"programs that may ask"),
                SB.Panel(picture("crystal > crystal > ?"), r"you need a better genie"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(9, r"Oracles and the arithmetic hierarchy", r"Is there anything harder than halting?", lit=(1939, 1957), extra=((1939, r"Turing's oracles"), (1957, r"Friedberg--Muchnik")), part=PART, said="Chapter nine. Oracles and the arithmetic hierarchy.")

    def oracles(self):
        head = label(r"A machine with a magic box", font_size=34).to_edge(UP, buff=0.35)
        m = RoundedRectangle(width=2.6, height=1.6, corner_radius=0.12, color=DATA).set_fill(BG, 1).shift(
            LEFT * 3.4 + UP * 1.0)
        ml = label(r"machine $M^A$", font_size=22, color=DATA).move_to(m)
        o = RoundedRectangle(width=2.2, height=1.6, corner_radius=0.12, color=HEAD).set_fill(HEAD, 0.25).shift(
            RIGHT * 1.4 + UP * 1.0)
        ol = label(r"oracle for $A$", font_size=22, color=HEAD).move_to(o)
        q = Arrow(m.get_right() + UP * 0.3, o.get_left() + UP * 0.3, buff=0.05, color=WHITE, stroke_width=2.5)
        a = Arrow(o.get_left() + DOWN * 0.3, m.get_right() + DOWN * 0.3, buff=0.05, color=YES, stroke_width=2.5)
        ql = label(r"is $x \in A$?", font_size=18, color=WHITE).next_to(q, UP, buff=0.05)
        al = label(r"yes / no, \ in one step", font_size=18, color=YES).next_to(a, DOWN, buff=0.05)
        lines = VGroup(
            label(r"Turing \ (1939): \ $A \le_T B$ \ if some machine with a $B$-oracle decides $A$", font_size=22,
                  color=WHITE),
            label('a $K$ oracle: one query AFTER a computable reduction decides a $\\Sigma_1$ question', font_size=22,
                  color=DATA),
            label(r"but the diagonal argument \textbf{relativizes}: \ oracle machines cannot decide their own halting "
                  r"problem $K'$", font_size=22, color=NO),
            label(r"so $\emptyset < K < K' < K'' < \cdots$: \ an infinite tower of ever harder problems, \ the "
                  r"\textbf{jumps}", font_size=22, color=HEAD),
        ).arrange(DOWN, buff=0.28).next_to(VGroup(m, o), DOWN, buff=0.7).set_x(0)
        with self.voiceover(
            
            "Alan Turing imagined that genie in 1939, and called it an oracle. <bookmark mark='a'/> A program may "
            "ask it a question at any moment, and the answer comes in one step. <bookmark mark='b'/> With an "
            "oracle for K, one question settles whether an ordinary program stops. <bookmark mark='c'/> But do "
            "the programs that ask it stop? The old argument works on them word for word, so they can't tell. "
            "That question is called K prime. <bookmark mark='d'/> Above every question stands a harder one, for "
            "ever."
        ) as vo:
            self.play(FadeIn(head), FadeIn(m), FadeIn(ml), FadeIn(o), FadeIn(ol))
            vo.wait_until("a")
            self.play(GrowArrow(q), FadeIn(ql), GrowArrow(a), FadeIn(al), FadeIn(lines[0]))
            for mk, ln in zip("bcd", lines[1:]):
                vo.wait_until(mk)
                self.play(FadeIn(ln, shift=UP * 0.1))
        self.wait(0.3)
        self.clear_scene()

    def ladder(self):
        self.ask(r"Is there a problem \\ strictly harder than halting?", [r"no", r"yes"], 1,
                 say="Is there any problem strictly harder than the halting problem?",
                 reveal="Yes: halting for machines that can ask a halting oracle, and so on up forever.")
        head = label('Alternating quantifier blocks over computable predicates', font_size=34).to_edge(UP, buff=0.3)
        rungs = [
            ('$\\Delta_1$: decidable', r"$x$ is prime; \ $M$ halts within 100 steps", YES),
            (r"$\Sigma_1$: \ $\exists t$", r"$M$ halts \ ($K$); \ an equation has a solution \ (ch. 7)", DATA),
            (r"$\Pi_1$: \ $\forall t$", r"$M$ never halts; \ Goldbach; \ the Riemann hypothesis; \ Con(ZFC)", DATA),
            (r"$\Sigma_2$: \ $\exists \forall$", r"FIN: \ $M$ halts on only finitely many inputs", HEAD),
            (r"$\Pi_2$: \ $\forall \exists$", r"TOT: \ $M$ halts on \textbf{every} input; \ twin primes; \ Collatz; "
                                              r"\ P $\ne$ NP", HEAD),
            (r"$\Sigma_3$: \ $\exists \forall \exists$", r"COF: \ $M$ halts on all but finitely many inputs", LAM),
        ]
        ladder = VGroup()
        for i, (lv, ex, col) in enumerate(rungs):
            box_ = RoundedRectangle(width=3.0, height=0.62, corner_radius=0.08, color=col).set_fill(col, 0.18)
            lt = label(lv, font_size=21, color=col).move_to(box_)
            et = label(ex, font_size=19, color=WHITE).next_to(box_, RIGHT, buff=0.3)
            ladder.add(VGroup(box_, lt, et))
        ladder.arrange(UP, aligned_edge=LEFT, buff=0.18).next_to(head, DOWN, buff=0.35).to_edge(LEFT, buff=0.6)
        fit_right(ladder)
        notes = VGroup(
            label('Post: $\\Sigma_{n+1}$ is r.e. relative to $\\emptyset^{(n)}$; $\\Pi_{n+1}$ is co-r.e. relative to it',
                  font_size=20, color=WHITE),
            label(r"FIN is $\Sigma_2$-complete; \ TOT is $\Pi_2$-complete; \ COF is $\Sigma_3$-complete", font_size=20,
                  color=GREY_A),
        ).arrange(DOWN, buff=0.12).to_edge(DOWN, buff=0.3)
        with self.voiceover(
            
            "You can measure how hard a question is by how you have to ask it. <bookmark mark='a'/> At the bottom "
            "are questions a program can simply decide. <bookmark mark='b'/> One step up: there is some moment "
            "when it stops. One search is enough to confirm it. <bookmark mark='c'/> Or the other way round: for "
            "every moment, it's still running. Goldbach's conjecture has that shape too. <bookmark mark='d'/> "
            "Higher still: it stops on only finitely many inputs. There is a limit, and for everything beyond it, "
            "no stop. <bookmark mark='e'/> Or: for every input, there is a moment when it stops. <bookmark "
            "mark='f'/> And each new there is, or for every, can make it harder again. <bookmark mark='g'/> Emil "
            "Post tied this ladder to the oracles. Each rung is what you can confirm, or refute, with the oracle "
            "from the rung below."
        ) as vo:
            self.play(FadeIn(head))
            for mk, r in zip("abcdef", ladder):
                vo.wait_until(mk)
                self.play(FadeIn(r, shift=UP * 0.15))
            vo.wait_until("g")
            self.play(FadeIn(notes))
        self.wait(0.3)
        self.clear_scene()

    def post(self):
        head = label(r"Post's problem", font_size=34).to_edge(UP, buff=0.35)
        lo = Dot(DOWN * 2.0 + LEFT * 3.0, color=YES, radius=0.1)
        hi = Dot(UP * 1.2 + LEFT * 3.0, color=NO, radius=0.1)
        lol = label(r"decidable", font_size=20, color=YES).next_to(lo, DOWN, buff=0.1)
        hil = label(r"$K$", font_size=22, color=NO).next_to(hi, UP, buff=0.1)
        A = Dot(LEFT * 4.0 + DOWN * 0.4, color=HEAD, radius=0.09)
        B = Dot(LEFT * 2.0 + DOWN * 0.4, color=HEAD, radius=0.09)
        Al = label(r"$A$", font_size=22, color=HEAD).next_to(A, LEFT, buff=0.1)
        Bl = label(r"$B$", font_size=22, color=HEAD).next_to(B, RIGHT, buff=0.1)
        edges = VGroup(*[Line(x.get_center(), y.get_center(), color=GREY_B, stroke_width=1.5)
                         for x, y in ((lo, A), (lo, B), (A, hi), (B, hi))])
        cross = label(r"$A \not\le_T B, \ B \not\le_T A$", font_size=20, color=HEAD).next_to(VGroup(A, B), DOWN,
                                                                                         buff=0.25)
        lines = VGroup(
            label('Post: must every c.e. degree below $K$ be decidable or complete?', font_size=21, color=WHITE),
            flush(r"Post \ (1944) \ asked; \\ Friedberg \ (1957) \ and Muchnik \ (1956) \ answered \textbf{no}",
                  font_size=21, color=HEAD),
            flush(r"the \textbf{priority method}: \ build $A$ and $B$ in stages, \\ meeting infinitely many demands, "
                  r"\ each injured finitely often", font_size=21, color=DATA),
            label('Sacks density: between DISTINCT COMPARABLE c.e. degrees; not between incomparable $A,B$', font_size=21, color=LAM),
            label('natural intermediate examples: a research theme; naturalness is an informal criterion', font_size=21, color=GREY_A),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.26).next_to(VGroup(A, B), RIGHT, buff=0.9).shift(DOWN * 0.2)
        fit_right(lines)
        with self.voiceover(
            
            "Take the questions where a yes can be confirmed. Every one Post knew was decidable, or as hard as "
            "halting. <bookmark mark='a'/> Is there anything in between? <bookmark mark='b'/> It took until 1956 "
            "and 1957, when Muchnik and Friedberg, each alone, built two sets, A and B. Both lie strictly "
            "between, and neither helps you solve the other. <bookmark mark='c'/> They're built to meet an "
            "endless list of demands, and each may be upset only finitely often. <bookmark mark='d'/> Between any "
            "two such levels, one above the other, there's always a third. <bookmark mark='e'/> But these sets "
            "are artificial. Nobody has found a convincing natural problem in between."
        ) as vo:
            self.play(FadeIn(head), FadeIn(lo), FadeIn(hi), FadeIn(lol), FadeIn(hil))
            vo.wait_until("a")
            self.play(FadeIn(lines[0]))
            vo.wait_until("b")
            self.play(FadeIn(A), FadeIn(B), FadeIn(Al), FadeIn(Bl), Create(edges), FadeIn(cross), FadeIn(lines[1]))
            for mk, ln in zip("cde", lines[2:]):
                vo.wait_until(mk)
                self.play(FadeIn(ln, shift=UP * 0.1))
        self.wait(0.3)
        self.clear_scene()
