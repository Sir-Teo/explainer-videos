from __future__ import annotations

from explainer.endscreen import end_screen
from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

from explainer import narration_credit
from explainer.cs import *  # noqa: F403
from videos.cs.cs23.common import (BG, COST, CTRL, DATA, HEAD, LAM, NO, PART, YES)


class Outro(WatchScene):
    def construct(self):
        self.recap()
        self.payoffs()
        self.practice()
        self.problems()
        self.next_time()
        self.references()
        end_screen(self)

    def recap(self):
        head = label(rf"Part {PART}: \ Optimization", font_size=38).to_edge(UP, buff=0.3)
        with self.voiceover(
            (
            
            "So that's choosing the best. A field of wheat and potatoes, and the one corner that earns most. A "
            "walk uphill, and a building made to slow it down. Prices that prove you can't do better. Treasure "
            "hunts, and a road through the middle. Dances that come out whole, and a television that doesn't. "
            "Street lamps within double, a tour of thirteen sights, and children on a globe. And when you can't "
            "see the future: rules for a late bus, and ten friends you learn to trust."
        )
        ) as vo:
            self.play(FadeIn(head), run_time=0.4)
            B.mosaic(self, [
                (B.row(pix.box("max", YES, 60), pix.math("=", YES, 110), pix.box("min", YES, 60), buff=0.3), r"duality's certificate", YES),
                (B.pic("polytope"), r"simplex: \ walk the edges", DATA),
                (pix.graph({0: (0, 0), 1: (1.7, 0), 2: (1.7, 1.7), 3: (0, 1.7), 4: (0.7, 0.6), 5: (2.4, 0.6), 6: (2.4, 2.3), 7: (0.7, 2.3)}, [(0, 1), (1, 2), (2, 3), (3, 0), (4, 5), (5, 6), (6, 7), (7, 4), (0, 4), (1, 5), (2, 6), (3, 7)], hot=[(0, 1), (1, 2), (2, 3), (3, 7), (6, 7), (5, 6), (4, 5)], names={k: "" for k in range(8)}, r=0.16), r"Klee--Minty; \ smoothed analysis", NO),
                (pix.cells(("0", "1", "-1", "0"), lit=(1, 2)), r"free integrality", HEAD),
                (VGroup(pix.ring(7), pix.path(((-2, -0.9), (2, 1.1)), "#F6C453", 12)), r"a random hyperplane", LAM),
                (B.pic("heights"), r"online; \ multiplicative weights", COST),
            ], cols=3, vo=vo, marks=["linear programs", "a feasible-basis", "Klee-Minty instances", "total unimodularity", "hyperplane rounding", "multiplicative weights"])
        self.wait(0.5)
        self.clear_scene()
        self.checkpoint(
            [(r"Goemans--Williamson's ratio?", r"About 0.878"),
             (r"What does an online algorithm lack?", r"Knowledge of the future")],
            narration="Last checkpoint. What ratio does Goemans and Williamson's algorithm guarantee? And what does an online "
                      "algorithm lack?",
            answers_narration="About point eight seven eight. And knowledge of the future: it decides as requests arrive.")

    def payoffs(self):
        card = payoff_card([
            (r"the PCP theorem, \ hardness of approximation, \ unique games", [27]),
            (r"page replacement in the kernel: \ CLOCK as cheap LRU", [32]),
            (r"packing virtual machines and scheduling jobs in the cloud", [45]),
            (r"load balancing online: \ two random choices", [48]),
            (r"condition numbers, \ and why solvers fight floating point", [52]),
            (r"online learning, \ regret and boosting, \ with proofs", [57]),
        ], font_size=23)
        with self.voiceover(
            
            "Where this comes back. Part 27 shows how a proof can be checked by reading a few letters. Part 32 "
            "decides what to throw out of memory, with a cheap trick called CLOCK. Part 45 packs virtual machines "
            "onto servers, and Part 48 spreads work as it arrives. Part 52 asks what rounding does to a linear "
            "program. And Part 57 turns the ten friends into a theory of learning. If you've seen the AI series, "
            "you've met much of this already: rolling downhill is how the models there are trained."
        ):
            self.play(FadeIn(card.head), LaggedStart(*[FadeIn(r, shift=RIGHT * 0.15) for r in card.rows],
                                                     lag_ratio=0.3), run_time=3.0)
        self.wait(0.5)
        self.clear_scene()

    def practice(self):
        card = practice_card([
            (r"solvers", r"HiGHS, \ Gurobi, \ CPLEX, \ OR-Tools, \ SCIP: \ simplex, \ barrier, \ branch and cut"),
            (r"logistics", r"vehicle routing, \ airline crews, \ supply chains: \ integer programs with millions of "
                           r"variables"),
            (r"markets", r"ad auctions, \ power grids, \ kidney exchanges: \ duals as prices"),
            (r"caches", r"CPU, \ page and CDN caches: \ online eviction, \ LRU approximations"),
            (r"learning", r"convex losses, \ SGD and Adam, \ boosting, \ online learning to rank"),
        ])
        with self.voiceover(
            
            "All this is at work right now. Programs called HiGHS, Gurobi, CPLEX and OR-Tools solve problems with "
            "millions of unknowns. They schedule airline crews and plan lorry routes. They decide which power "
            "stations run, and match kidney donors with patients. Every cache makes choices without knowing the "
            "future. And most AI models are trained by some descendant of gradient descent."
        ):
            self.play(FadeIn(card.head), LaggedStart(*[FadeIn(r, shift=RIGHT * 0.15) for r in card.rows],
                                                     lag_ratio=0.35), run_time=3.0)
        self.wait(0.3)
        self.clear_scene()

    def problems(self):
        ps = problem_set([
            r"Prove weak duality from the definitions, \ and derive complementary slackness from strong duality.",
            r"Prove that every vertex of the vertex-cover LP is \textbf{half-integral}: \ each $x_v \in \{0, "
            r"\tfrac12, 1\}$.",
            r"Show that renting $B - 1$ days and then buying is $(2 - 1/B)$-competitive, \ and that no deterministic "
            r"rule does better.",
            r"Show that $\theta/(1 - \cos\theta)$ is minimized where $\theta = \tan(\theta/2)$, \ and compute "
            r"Goemans--Williamson's $\alpha$ to four digits.",
            '\\textit{Build.} \\ Design a bounded $3\\times3$ rational simplex port in Pebble; \\ prove word bounds, \\ then verify on the emulator. \\ Not executed here.',
            '$\\bigstar$ \\textit{Research.} \\ Generate certified bounded 3D polytopes; \\ independently check BFS diameters; \\ compare a fixed routing rule and report seeds and failures.',
        ], font_size=22)
        with self.voiceover(
            (
            
            "There are six problems in the notes, with help for each one. The fifth puts a small simplex into "
            "Pebble, the machine we made. Show first that its numbers can't overflow, and then run it. The last "
            "is a little piece of research: make solids, walk along their edges, and report honestly what you "
            "find."
        )
        ):
            self.play(FadeIn(ps.head), LaggedStart(*[FadeIn(r) for r in ps.rows], lag_ratio=0.3), run_time=3.0)
        self.wait(6.0)
        self.clear_scene()

    def next_time(self):
        with self.voiceover(
            "Next time, algorithms in practice. Big-O hides constants, and in production the constants and the "
            "machine decide. <bookmark mark='a'/> The everyday tools of real code: prefix sums, Fenwick and segment trees, <bookmark mark='b'/> two pointers, "
            "monotonic stacks and bit tricks. <bookmark mark='c'/> Then algorithm engineering, where a textbook hash table or binary "
            "search becomes many times faster by respecting the caches, branch predictors and vector units of Act "
            "Two, <bookmark mark='d'/> and how to measure that honestly. Part 24, Algorithms in Practice."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.row(pix.math(r"O(n)", GREY_A, 150), pix.math(r"\times 20\,?", HEAD, 150), buff=1.1), r"big-O hides the constants", HEAD),
                B.Panel(pix.tree(("36", ("10", "3", "7"), ("26", "11", "15")), dx=1.5, dy=1.25, color=DATA, r=0.46, size=48), r"prefix sums and segment trees", DATA),
                B.Panel(B.row(pix.cells(("1", "3", "4", "6", "8", "9"), color=GREY_B, lit=(0, 5), hue=YES, side=1.1, size=56), pix.bits("0110", size=90), buff=0.9), r"two pointers, stacks, bit tricks", YES),
                B.Panel(B.row(D.chip(2.2), B.pic("pagetable", 2.2), B.pic("two_paths", 2.2), buff=0.8), r"caches, branches, vector units", LAM),
                B.Panel(B.row(B.pic("clock", 2.4), pix.tick(1.2), buff=0.9), r"and how to time them honestly", HEAD),
            ])
        self.clear_scene()

    def references(self):
        card = reference_card(
            [r"Bertsimas and Tsitsiklis, \textit{Introduction to Linear Optimization}; \ Chv\'atal, \textit{Linear "
             r"Programming}",
             r"Matou\v{s}ek and G\"artner, \textit{Understanding and Using Linear Programming}; \ Schrijver, "
             r"\textit{Theory of Linear and Integer Programming}",
             r"Williamson and Shmoys, \textit{The Design of Approximation Algorithms}; \ Borodin and El-Yaniv, "
             r"\textit{Online Computation}; \ Boyd and Vandenberghe"],
            [r"Dantzig (1947); \ Klee and Minty (1972); \ Khachiyan (1979); \ Karmarkar (1984); \ Spielman and Teng "
             r"(2001)",
             r"Hoffman and Kruskal (1956); \ Gomory (1958); \ Christofides (1976); \ Goemans and Williamson (1995)",
             r"Sleator and Tarjan (1985); \ Arora, Hazan and Kale (2012); \ Karlin, Klein and Oveis Gharan (2021)",
             r"Santos (2010); \ Cohen, Lee and Song (2019); \ Chen et al. (2022); \ Khot, Minzer and Safra (2018)"])
        credit = note(rf"narration: \ {narration_credit()}", font_size=18).to_edge(DOWN, buff=0.15)
        with self.voiceover("The books and papers this part follows are on screen and in the notes. Thank you for "
                            "watching."):
            self.play(FadeIn(card), FadeIn(credit))
        self.wait(4.0)
        self.clear_scene()
