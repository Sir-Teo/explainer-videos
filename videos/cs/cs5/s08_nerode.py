from __future__ import annotations

import numpy as np

from explainer import storyboard as B
from explainer.boards import picture
from explainer.industry import draw as D
from explainer.cs import pics as pix
from explainer.cs import *  # noqa: F403
from videos.cs.cs5.common import BG, CLOCK, CODE, COST, CTRL, DATA, FUNC, HEAD, INF, NO, PART, WIRE, YES, load

BLOCK = [YES, HEAD, INF, NO, FUNC, CTRL]


def mod6(colors=None):
    pos = {str(r): (2.2 * np.cos(PI / 2 - 2 * PI * r / 6), 2.2 * np.sin(PI / 2 - 2 * PI * r / 6) - 0.2) for r in range(6)}
    edges = []
    for r in range(6):
        for b in (0, 1):
            t = (2 * r + b) % 6
            if t == r:
                edges.append((str(r), str(t), str(b), [UP, RIGHT, DOWN, DOWN, LEFT, UP][r]))
            else:
                edges.append((str(r), str(t), str(b), 0.35 if b else -0.35))
    sd = StateDiagram(pos, edges, radius=0.42, font_size=24, edge_font=18, accept=("0", "3"))
    return sd


class Nerode(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.languages()
        self.theorem()
        self.refine()
        self.bridge()

    def way_in(self):
        with self.voiceover(
            "A friend reads you a long number, one digit at a time, and at the end you must say whether it "
            "divides by three. <bookmark mark='a'/> Do you have to write it down? It may have a thousand digits. "
            "<bookmark mark='b'/> Most of what you hear you can throw away. But not all of it. <bookmark "
            "mark='c'/> So here's the puzzle: what's the very least you must keep in your head? And how could you "
            "be sure that nobody can do it with less?"
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(B.row(D.person(2.2, '#5AC8FA'), B.pic('speech', 1.8), pix.mono('7 4 1 ...', '#FFD166', 90), buff=0.6), r"one digit at a time"),
                B.Panel(B.row(B.pic('clipboard', 2.4), B.say_(r'?', '#FFD166', 140), buff=0.9), r"do you need to write it down?"),
                B.Panel(B.row(pix.mono('741', '#8E9AAD', 90), B.arrow(), D.wheelie_bin(2.0), buff=0.8), r"most of it can go"),
                B.Panel(B.row(D.person(2.4), B.say_(r'\{\ ?\ \}', '#FFD166', 150), buff=0.9), r"what is the least you must keep?"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(7, r"Machines and languages", r"What is the smallest machine for a job?", lit=(1957, 1958, 1971), part=PART, said="Chapter seven. Machines and languages.")

    # ------------------------------------------------------------------
    def languages(self):
        head = label(r"A machine accepts a language", font_size=38).to_edge(UP, buff=0.35)
        sd = mod6().scale(0.85).move_to(LEFT * 4.3 + DOWN * 0.3)
        txt = VGroup(
            label(r"read a binary number, \ most significant bit first", font_size=26, color=GREY_A),
            MathTex(r"r \;\to\; 2r + b \pmod 6", font_size=36, color=CODE),
            label(r"accept if the number is divisible by 3: \ $r \in \{0, 3\}$", font_size=26, color=YES),
            label(r"six states: \ is that the fewest possible?", font_size=28, color=HEAD),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.35).move_to(RIGHT * 3.6 + UP * 0.2)
        with self.voiceover(
            "A state machine that only answers yes or no at the end of its input is called a finite automaton, and "
            "the set of inputs it says yes to is its language. <bookmark mark='a'/> Here is one for the binary numbers "
            "divisible by three, read from the most significant bit. Its state is the number read so far, modulo six: "
            "reading a bit b doubles the number and adds b. It accepts when the remainder is zero or three. "
            "<bookmark mark='b'/> It works, but it is wasteful. Is six states the fewest a machine for this language "
            "can have? A theorem from 1958 answers that question exactly, for every language at once."
        ) as vo:
            self.play(FadeIn(head), FadeIn(sd.nodes))
            vo.wait_until("a")
            self.play(LaggedStart(*[Create(e) for e in sd.edges], lag_ratio=0.06), run_time=3.0)
            self.play(LaggedStart(*[FadeIn(t) for t in txt[:3]], lag_ratio=0.3))
            vo.wait_until("b")
            self.play(FadeIn(txt[3]))
        self.wait(0.3)
        self.clear_scene()

    # ------------------------------------------------------------------
    def theorem(self):
        self.ask(r"Binary numbers divisible by three, read from the top bit. \\ The fewest states?", [r"2", r"3", r"8"], 1,
                 say="What's the smallest machine that recognises binary numbers divisible by three?",
                 reveal="Three states, one per remainder, and Myhill and Nerode prove no machine does better.")
        head = label(r"The Myhill--Nerode theorem \ (1958)", font_size=38).to_edge(UP, buff=0.35)
        defn = VGroup(
            label(r"two prefixes $x$ and $y$ are \textit{equivalent} if no suffix tells them apart:", font_size=26,
                  color=GREY_A),
            MathTex(r"x \equiv_L y \iff \forall z: \ \big(xz \in L \Leftrightarrow yz \in L\big)", font_size=38,
                    color=CODE),
        ).arrange(DOWN, buff=0.22).move_to(UP * 2.25)
        thm = label(r"$L$ is recognized by a finite automaton \ $\iff$ \ $\equiv_L$ has finitely many classes, \\ and "
                    r"the smallest automaton has exactly one state per class", font_size=28, color=YES).move_to(UP * 0.85)
        pf = VGroup(
            label(r"why: \ any machine must send inequivalent prefixes to different states", font_size=24,
                  color=GREY_A),
            label(r"(if $x$ and $y$ reached one state, \ every suffix would treat them alike)", font_size=22,
                  color=GREY_B),
            label(r"and the classes themselves form a machine: \ reading $b$ sends the class of $x$ to the class of "
                  r"$xb$", font_size=24, color=GREY_A),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.16).next_to(thm, DOWN, buff=0.35)
        bins = VGroup()
        for rem, words, c in ((0, r"\varepsilon,\ 11,\ 110,\ 1001", BLOCK[0]), (1, r"1,\ 100,\ 111,\ 1010", BLOCK[1]),
                              (2, r"10,\ 101,\ 1000,\ 1011", BLOCK[2])):
            bx = RoundedRectangle(width=3.6, height=1.0, corner_radius=0.12, stroke_color=c, stroke_width=2.5,
                                  fill_color=c, fill_opacity=0.12)
            t = label(rf"remainder {rem}", font_size=20, color=c).next_to(bx.get_top(), DOWN, buff=0.1)
            w = MathTex(words, font_size=26, color=GREY_A).next_to(t, DOWN, buff=0.1)
            bins.add(VGroup(bx, t, w))
        bins.arrange(RIGHT, buff=0.35).move_to(DOWN * 2.15)
        ex = label(r"for multiples of 3: \ the classes are the remainders 0, 1, 2 \ $\Rightarrow$ \ 3 states", font_size=26,
                   color=HEAD).to_edge(DOWN, buff=0.35)
        with self.voiceover(
            
            "In the 1950s John Myhill and Anil Nerode found a way to answer that without looking at any machine. "
            "<bookmark mark='a'/> Take two beginnings of a number. Suppose that whatever digits come next, the "
            "answer is always the same for both. Then there's no point in telling them apart. Call them "
            "equivalent. <bookmark mark='b'/> Now sort all possible beginnings into groups like that. The theorem "
            "says: a finite machine can do the job exactly when there are finitely many groups, and the smallest "
            "machine has one state for each. <bookmark mark='c'/> Why? If two beginnings are in different groups, "
            "some ending tells them apart, so a machine must keep them in different states. That means at least "
            "as many states as groups. And the groups themselves make a machine: read a digit, and you move from "
            "one group to another. <bookmark mark='d'/> For multiples of three, all that matters is the "
            "remainder: zero, one or two. Three groups, so three states are enough. Our machine with six has "
            "three too many."
        ) as vo:
            self.play(FadeIn(head), FadeIn(defn))
            vo.wait_until("a")
            self.play(Indicate(defn[1], scale_factor=1.03))
            vo.wait_until("b")
            self.play(FadeIn(thm))
            vo.wait_until("c")
            self.play(LaggedStart(*[FadeIn(p) for p in pf], lag_ratio=0.4), run_time=2.4)
            vo.wait_until("d")
            self.play(LaggedStart(*[FadeIn(b, shift=UP * 0.1) for b in bins], lag_ratio=0.3), FadeIn(ex))
        self.wait(0.3)
        self.clear_scene()

    # ------------------------------------------------------------------
    def refine(self):
        d = load("nerode")
        rounds = d["rounds"]
        head = label(r"Minimizing: \ split until nothing splits", font_size=36).to_edge(UP, buff=0.35)
        sd = mod6().scale(0.85).move_to(LEFT * 4.3 + DOWN * 0.3)
        steps = VGroup(
            label(r"round 0: \ accepting $\{0, 3\}$ \ vs \ rejecting $\{1, 2, 4, 5\}$", font_size=23, color=GREY_A),
            flush(r"round 1: \ from 1 and 4, \ reading 0 or 1 \\ leads to the same blocks; \\ from 2 and 5 too, "
                  r"\ but differently: \ split", font_size=23, color=GREY_A),
            flush(r"round 2: \ nothing splits: \\ $\{0, 3\}, \ \{1, 4\}, \ \{2, 5\}$", font_size=25, color=YES),
            flush(r"merge each block into one state: \\ 3 states, \ the Myhill--Nerode minimum", font_size=25,
                  color=HEAD),
            note(r"Moore's refinement: \ $O(n^2)$ in the worst case; \\ Hopcroft's (1971): \ $O(n \log n)$",
                 font_size=21),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.3)
        steps.next_to(sd, RIGHT, buff=0.6)

        def paint(r):
            return [sd.node[str(s)].circle.animate.set_fill(BLOCK[r[s]], 0.45).set_stroke(BLOCK[r[s]])
                    for s in range(6)]

        with self.voiceover(
            
            "You can find those groups by taking a machine and splitting its states. <bookmark mark='a'/> Start "
            "with two blocks: the states that say yes, and the states that say no. <bookmark mark='b'/> Then ask "
            "each state in a block: if I read a zero, or a one, which block do you go to? If two states disagree, "
            "they can't be the same, so split them up. Here one and four behave alike, and so do two and five, "
            "but not like one and four. So that block splits in two. <bookmark mark='c'/> Carry on until nothing "
            "splits. Three blocks are left: zero with three, one with four, two with five. Those are exactly the "
            "three remainders. <bookmark mark='d'/> Turn each block into one state, and you have the smallest "
            "machine. This is Edward Moore's method. In 1971 John Hopcroft found a much faster one. Tools that "
            "search text for patterns use ideas like these, though not all of them bother to find the smallest "
            "machine."
        ) as vo:
            self.play(FadeIn(head), FadeIn(sd))
            vo.wait_until("a")
            self.play(*paint(rounds[0]), FadeIn(steps[0]))
            vo.wait_until("b")
            self.play(*paint(rounds[-1]), FadeIn(steps[1]))
            vo.wait_until("c")
            self.play(FadeIn(steps[2]))
            vo.wait_until("d")
            self.play(FadeIn(steps[3]), FadeIn(steps[4]))
        self.wait(0.3)
        self.clear_scene()

    # ------------------------------------------------------------------
    def bridge(self):
        head = label(r"The first rung of a ladder", font_size=38).to_edge(UP, buff=0.4)
        outer = RoundedRectangle(width=11.6, height=5.4, corner_radius=0.3, stroke_color=HEAD, stroke_width=2.5,
                                 fill_color=HEAD, fill_opacity=0.05).move_to(DOWN * 0.35)
        mid = RoundedRectangle(width=8.0, height=3.7, corner_radius=0.3, stroke_color=INF, stroke_width=2.5,
                               fill_color=INF, fill_opacity=0.07).align_to(outer, DL).shift(UP * 0.3 + RIGHT * 0.3)
        inner = RoundedRectangle(width=4.4, height=2.0, corner_radius=0.3, stroke_color=YES, stroke_width=2.5,
                                 fill_color=YES, fill_opacity=0.1).align_to(mid, DL).shift(UP * 0.3 + RIGHT * 0.3)
        tl = VGroup(
            label(r"Turing machines: \ plus an unbounded tape \ (Part 1)", font_size=22, color=HEAD)
            .next_to(outer.get_corner(UL), DR, buff=0.2),
            label(r"pushdown automata: \ plus a stack \ (Part 12)", font_size=22, color=INF)
            .next_to(mid.get_corner(UL), DR, buff=0.2),
            label(r"finite automata: \\ a fixed number of states \ (this part)", font_size=22, color=YES)
            .next_to(inner.get_corner(UL), DR, buff=0.2),
        )
        exs = VGroup(
            MathTex(r"\text{multiples of 3},\ (01)^*", font_size=26, color=YES).move_to(inner).shift(DOWN * 0.35),
            MathTex(r"0^n 1^n,\ \text{balanced brackets}", font_size=26, color=INF).move_to(mid.get_right())
            .shift(LEFT * 1.6 + DOWN * 0.3),
            MathTex(r"0^n 1^n 2^n", font_size=26, color=HEAD).move_to(outer.get_right()).shift(LEFT * 1.3 + DOWN * 0.5),
        )
        rungs = VGroup(VGroup(inner, tl[2], exs[0]), VGroup(mid, tl[1], exs[1]), VGroup(outer, tl[0], exs[2]))
        bars = VGroup()
        lim = label(r"no finite automaton recognizes $\{0^n 1^n\}$: \ $0^i$ and $0^j$ are never equivalent \ (Part 12)",
                    font_size=24, color=NO).to_edge(DOWN, buff=0.25)
        with self.voiceover(
            "This is the first rung of a ladder that the series climbs in Part 12. <bookmark mark='a'/> Finite "
            "automata, with a fixed amount of memory, recognize the regular languages: the patterns of classical "
            "regular expressions and finite-state lexers. Features such as backreferences extend some practical "
            "regex engines beyond regular languages. Add a stack and you get the machines that parse programming "
            "languages. Add an unbounded tape and you are back at Part 1's Turing machine, which can do anything "
            "computable. <bookmark mark='b'/> Myhill–Nerode also marks the ladder's first edge. The language of "
            "some zeros followed by the same number of ones has infinitely many classes, since zero to the i and "
            "zero to the j are told apart by the suffix one to the i. So no finite machine, however clever, can "
            "recognize it."
        ) as vo:
            self.play(FadeIn(head), DrawBorderThenFill(inner), FadeIn(tl[2]), FadeIn(exs[0]))
            vo.wait_until("a")
            self.play(Indicate(inner, scale_factor=1.02))
            self.play(DrawBorderThenFill(mid), FadeIn(tl[1]), FadeIn(exs[1]))
            self.play(DrawBorderThenFill(outer), FadeIn(tl[0]), FadeIn(exs[2]))
            self.bring_to_front(mid, inner, tl, exs)
            vo.wait_until("b")
            self.play(Indicate(exs[1], color=NO, scale_factor=1.25), FadeIn(lim))
        self.wait(0.3)
        self.clear_scene()
