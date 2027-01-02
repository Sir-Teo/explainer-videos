from __future__ import annotations

from explainer.endscreen import end_screen
from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

import numpy as np

from explainer import narration_credit
from explainer.cs import *  # noqa: F403
from videos.cs.cs2.common import CLOCK, COST, CTRL, DATA, FUNC, HEAD, INF, NO, PART, YES, load, tile_board


class Outro(WatchScene):
    def construct(self):
        self.recap()
        self.payoffs()
        self.problems()
        self.next_time()
        self.references()
        end_screen(self)

    def recap(self):
        loyd = tile_board(list(range(1, 14)) + [15, 14, 0], 4, cell=0.5, font_size=22, hot=(14, 15))
        sier = bitmap(np.asarray(load("pascal")["mod2"]), ["#0E131C", C.CS_HEAD], width=3.4, height=1.75)
        head = label(rf"Part {PART}: \ Proof and Counting", font_size=38).to_edge(UP, buff=0.3)
        with self.voiceover(
            "Here's what we built. Logic gave us a grammar for saying things exactly, and five ways "
            "to prove them. Invariants, which never change, showed that Loyd's puzzle can't be "
            "solved, and that every jug amount is a multiple of one number. Then we learned to count "
            "without counting: with choices, with Pascal's triangle and the fractal hiding in it, "
            "with pigeonholes, with inclusion and exclusion, and with the Catalan numbers. And "
            "remainders, chance and graphs are the raw material of secret codes, algorithms and "
            "networks."
        ) as vo:
            self.play(FadeIn(head), run_time=0.4)
            B.mosaic(self, [
                (loyd, r"an invariant settles the puzzle", HEAD),
                (B.row(D.bottle(2.2, water=0.9), D.bottle(1.5, water=0.4), buff=0.6), r"what every move preserves", YES),
                (sier, r"Pascal's triangle, mod 2", HEAD),
                (B.pic("pigeon"), r"pigeons: \ Erd\H{o}s--Szekeres", CTRL),
                (B.pic("venn"), r"inclusion--exclusion", COST),
                (B.pic("clock"), r"remainders: \ Sunzi, \ Bezout", CLOCK),
            ], cols=3, vo=vo, marks=["Invariants which", "every jug", "Pascal's triangle", "pigeonholes", "inclusion and", "And remainders"])
        self.wait(0.5)
        self.clear_scene()
        self.checkpoint(
            [(r"How does the proof that $\sqrt2$ is irrational go?", r"By contradiction: $p$ and $q$ would both be even"),
             (r"Why can't the 14--15 puzzle be solved?", r"Every move keeps an invariant the swap breaks")],
            narration="Last checkpoint. How do you prove the square root of two is irrational? And why couldn't anyone "
                      "win Sam Loyd's prize?",
            answers_narration="By contradiction: p and q would both have to be even. And every move keeps the parity sum even, "
                              "while the swap makes it odd.")

    def payoffs(self):
        card = payoff_card([
            (r"invariants and variants", [16, 33, 39, 54]),
            (r"induction on structures", [12, 14]),
            (r"counting and pigeonholes", [16, 17, 20]),
            (r"Bezout, \ congruences, \ the CRT", [29, 30]),
            (r"indicators, \ linearity, \ tail bounds", [16, 17, 20]),
            (r"trees, \ two-colouring, \ graphs", [18, 36]),
        ], font_size=26)
        with self.voiceover(
            
            "You'll meet all of this again. Invariants, and things that can only shrink, prove that algorithms "
            "and whole programs are right. Induction on structures is how we'll reason about languages. Counting "
            "and pigeonholes show that some tasks can't be done any faster. Remainders become the secret codes of "
            "Parts 29 and 30. Adding up averages explains every algorithm that tosses a coin. And graphs carry "
            "maps, networks and the web."
        ):
            self.play(FadeIn(card.head), LaggedStart(*[FadeIn(r, shift=RIGHT * 0.15) for r in card.rows],
                                                     lag_ratio=0.3), run_time=3.0)
        self.wait(0.5)
        self.clear_scene()


    def problems(self):
        ps = problem_set([
            r"Prove by induction that $1 + 3 + 5 + \cdots + (2n - 1) = n^2$, \ and draw the picture that suggests it.",
            r"On the $3 \times 3$ puzzle, \ can you reach the position with only the 1 and the 2 swapped, \ blank in "
            r"its corner? \ Use the invariant; \ then check with breadth-first search.",
            r"Show that among any $5$ points in a unit square, \ two are at distance at most $\sqrt2 / 2$.",
            r"Count the derangements of $5$ items, \ and prove $D_n = (n - 1)(D_{n-1} + D_{n-2})$ \ by a counting "
            r"argument.",
            r"Find $x$ with $x \equiv 1 \pmod 4$, \ $x \equiv 2 \pmod 5$, \ $x \equiv 3 \pmod 7$, \ by the Chinese "
            r"remainder construction.",
            r"\textit{Build.} \ Run the breadth-first search of \texttt{videos/cs/cs2/compute.py} on the $2 \times 4$ "
            r"puzzle: \ how many positions are reachable, \ and how far is the farthest?",
            r"$\bigstar$ \textit{Research.} \ Compute the largest clique of the Paley graph $P_q$ for primes "
            r"$q \equiv 1 \pmod 4$ up to 1000. \ Open: \ prove it is at most $(\log q)^{C}$ for some constant $C$.",
        ], font_size=22)
        with self.voiceover(
            
            "There are seven problems, with full solutions in the notes. Pause on any of them. The sixth asks you "
            "to run our search on a board you haven't seen. The last one, with the star, is research: nobody has "
            "solved its second half."
        ):
            self.play(FadeIn(ps.head), LaggedStart(*[FadeIn(r) for r in ps.rows], lag_ratio=0.3), run_time=3.0)
        self.wait(6.0)
        self.clear_scene()

    def next_time(self):
        with self.voiceover(
            
            "Next time: logic from switches. Here, the truth tables were written on paper. <bookmark mark='a'/> "
            "Part 3 builds them out of real switches. Relays come first, the way Claude Shannon showed in 1937, "
            "<bookmark mark='b'/> and then transistors. <bookmark mark='c'/> And there's a surprise. One kind of "
            "gate, called NAND, can be wired up to make every truth table there is. <bookmark mark='d'/> It's the "
            "only part our computer will need."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.row(pix.grid([[0, 0, 1], [0, 1, 1], [1, 0, 1], [1, 1, 0]], on=DATA, side=0.7), B.arrow(), pix.math("?", HEAD, 180), buff=0.8), r"truth tables, on paper", HEAD),
                B.Panel(B.row(pix.switch(1, 1.1), pix.switch(0, 1.1), B.named(label(r"Shannon", font_size=84, color=HEAD), r"1937", GREY_A, 56), buff=0.8), r"and in switches", CTRL),
                B.Panel(B.row(pix.switch(1, 1.0), B.arrow(), D.chip(2.4), buff=0.9), r"relays, then transistors", DATA),
                B.Panel(B.row(B.pic("gate", 2.4), B.arrow(), *[pix.grid(g, on=c, side=0.55) for g, c in (([[0, 0], [0, 1]], DATA), ([[0, 1], [1, 1]], YES), ([[0, 1], [1, 0]], CTRL))], buff=0.6), r"one gate, NAND, makes every table there is", YES),
                B.Panel(B.row(*[B.pic("gate", 1.2) for _ in range(3)], B.arrow(), D.chip(2.4), buff=0.5), r"the only part Pebble needs", HEAD),
            ])
        self.clear_scene()

    def references(self):
        card = reference_card(
            [r"Lehman, Leighton and Meyer, \textit{Mathematics for Computer Science}",
             r"Rosen, \textit{Discrete Mathematics and Its Applications}",
             r"Graham, Knuth and Patashnik, \textit{Concrete Mathematics}",
             r"Velleman, \textit{How to Prove It}; \ P\'olya, \textit{How to Solve It}",
             r"Aigner and Ziegler, \textit{Proofs from THE BOOK}",
             r"Stanley, \textit{Enumerative Combinatorics}, vol. 1, ch. 1"],
            [r"Johnson and Story, ``Notes on the `15' puzzle'' (1879); \ Euler, the K\"onigsberg bridges (1736)",
             r"Erd\H{o}s and Szekeres (1935); \ Dilworth (1950); \ Vershik and Kerov, \ Logan and Shepp (1977)",
             r"Floyd, ``Assigning meanings to programs'' (1967); \ Hoare, ``An axiomatic basis for computer "
             r"programming'' (1969)",
             r"Calkin and Wilf, ``Recounting the rationals'' (2000); \ \textit{Sunzi Suanjing} (c.\ 400)"])
        credit = note(rf"narration: \ {narration_credit()}", font_size=18).to_edge(DOWN, buff=0.15)
        with self.voiceover("The books and papers this part follows are on screen and in the notes. Thank you for "
                            "watching."):
            self.play(FadeIn(card), FadeIn(credit))
        self.wait(4.0)
        self.clear_scene()
