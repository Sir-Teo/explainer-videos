from __future__ import annotations

from explainer.endscreen import end_screen
from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

from explainer import narration_credit
from explainer.cs import *  # noqa: F403
from videos.cs.cs59.common import BG, DATA, HEAD, KERN, LAM, NO, PART, YES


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
        head = label(rf"Part {PART}: \ Distributed Computing Theory", font_size=34).to_edge(UP, buff=0.3)
        with self.voiceover(
            "Here's what we built. We began with machines that can only talk to their neighbours. "
            "Cole and Vishkin coloured a ring of a million of them in seven rounds, and Linial "
            "showed that you can't do much better. The f plus one rounds are the price of f crashes, "
            "and the hexagon showed why three can't agree when one of them lies. Randomized "
            "consensus got past the impossible by tossing coins. We ranked the shared objects by how "
            "many machines they can bring to agreement. Then came the topological proof, where a "
            "shape without a hole decides what can be agreed on, and protocols for crowds of tiny "
            "machines without names. One idea runs through it all: what each one can't know limits "
            "what all of them can do."
        ) as vo:
            self.play(FadeIn(head), run_time=0.4)
            B.mosaic(self, [
                (pix.ring(9, colors={k: ("#FF7A7A", "#4CD98A", "#F6C453")[k % 3] for k in range(9)}, r=1.7, size=10), r"locality", HEAD),
                (B.pic("clock"), r"rounds with crashes", YES),
                (pix.ring(6, lit=(0,), hue="#FF7A7A"), r"Byzantine agreement", NO),
                (D.coin(0.9), r"randomized consensus", DATA),
                (pix.graph({0: (0, 0), 1: (1.3, 0), 2: (2.6, 0), 3: (0.65, 1.1), 4: (1.95, 1.1), 5: (1.3, 2.2)}, [(0, 1), (1, 2), (0, 3), (1, 3), (1, 4), (2, 4), (3, 4), (3, 5), (4, 5)], names={k: "" for k in range(6)}, r=0.2, colors={0: "#FF7A7A", 2: "#4CD98A", 5: "#F6C453", 1: "#FF7A7A", 3: "#F6C453", 4: "#4CD98A"}), r"topology", LAM),
                (B.pic("crowd_dots"), r"population protocols", KERN),
            ], cols=3, vo=vo, marks=["Cole and", "The f", "the hexagon", "Randomized consensus", "the topological", "and protocols"])
        self.wait(0.5)
        self.clear_scene()
        self.checkpoint(
            [(r"What does a failure detector add?", r"Just enough synchrony to solve consensus"),
             (r"What can population protocols compute?", r"Exactly the semilinear predicates")],
            narration="Last checkpoint. What does a failure detector add to an asynchronous system? And what can population protocols compute?",
            answers_narration="Just enough information about crashes to make consensus solvable. And exactly the semilinear "
                              "predicates: counting thresholds and remainders.")

    def payoffs(self):
        card = payoff_card([
            (r"grids of cells passing numbers to neighbours", [60]),
            (r"choosing an open problem, \ and measuring honestly", [61]),
            (r"consensus in practice", [38]),
            (r"scale and replication", [39]),
            (r"verifying protocols", [54]),
        ], font_size=23)
        with self.voiceover(
            "Where this comes back. Part 60's accelerators are networks of processing elements that pass messages to "
            "neighbours. Part 61 asks how to choose an open problem and measure honestly. And looking back, it is "
            "the theory under Part 38's consensus, Part 39's replication, and the protocols Part 54 checked."
        ):
            self.play(FadeIn(card.head), LaggedStart(*[FadeIn(r, shift=RIGHT * 0.15) for r in card.rows],
                                                     lag_ratio=0.3), run_time=3.0)
        self.wait(0.5)
        self.clear_scene()

    def practice(self):
        card = practice_card([
            (r"assume", r"state the fault model: \ crash, \ omission or Byzantine, \ and how many"),
            (r"bound", r"Byzantine tolerance needs $n > 3f$; \ no protocol beats it"),
            (r"time", r"partial synchrony: \ safety always, \ progress once the network settles"),
            (r"randomize", r"coins break symmetry where determinism cannot"),
            (r"gossip", r"epidemic protocols spread state in $O(\log n)$ rounds"),
        ])
        with self.voiceover(
            "In practice. State the fault model: which failures, and how many. Without signatures, no protocol can "
            "tolerate a third or more of the processes lying. Use partial synchrony: safety always, progress once "
            "the network settles. Use randomness to break symmetry where determinism cannot. And spread state by "
            "gossip, which reaches everyone in a logarithmic number of rounds."
        ):
            self.play(FadeIn(card.head), LaggedStart(*[FadeIn(r, shift=RIGHT * 0.15) for r in card.rows],
                                                     lag_ratio=0.35), run_time=3.0)
        self.wait(0.3)
        self.clear_scene()

    def problems(self):
        ps = problem_set([
            r"Prove that one Cole--Vishkin step keeps neighbouring colours different.",
            r"Show that FloodSet with $f$ crashes reaches agreement in $f + 1$ rounds.",
            r"Use the hexagon argument to show that 3 processes cannot tolerate 1 Byzantine fault.",
            r"Prove Sperner's lemma in two dimensions by counting doors.",
            r"\textit{Build.} \ Implement Ben-Or's consensus and measure its rounds against $n$ with split inputs.",
            r"$\bigstar$ \textit{Research.} \ The deterministic LOCAL complexity of maximal independent set.",
        ], font_size=22)
        with self.voiceover(
            "Six problems, with full solutions in the part's notes. Pause on any of them. The fifth is a build "
            "problem: implement Ben-Or's randomized consensus and measure how its rounds grow. The last, marked with "
            "a star, is a research problem: matching bounds for maximal independent set in the LOCAL model."
        ):
            self.play(FadeIn(ps.head), LaggedStart(*[FadeIn(r) for r in ps.rows], lag_ratio=0.3), run_time=3.0)
        self.wait(6.0)
        self.clear_scene()

    def next_time(self):
        def systolic():
            # a grid of multipliers, numbers marching right and down
            g = VGroup()
            for i in range(3):
                for j in range(4):
                    c = pix.box(r"$\times$", YES, 44, w=0.8, h=0.8).move_to([1.25 * j, -1.15 * i, 0])
                    g.add(c)
                    g.add(Arrow([1.25 * j - 0.85, -1.15 * i, 0], [1.25 * j - 0.4, -1.15 * i, 0], buff=0, stroke_width=5, color=DATA))
                    g.add(Arrow([1.25 * j, -1.15 * i + 0.75, 0], [1.25 * j, -1.15 * i + 0.4, 0], buff=0, stroke_width=5, color=HEAD))
            return g
        with self.voiceover(
            "Next time, Part 60: hardware built for one job. When the free speedups ended, the answer was "
            "specialization. <bookmark mark='a'/> We build a systolic array in Pebble's gate simulator, <bookmark mark='b'/> put it on the roofline, <bookmark mark='c'/> and end "
            "with the Job in hardware."
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(B.row(B.pic("plateau", 2.4), B.arrow(), pix.box(r"one job", HEAD, 76), D.chip(2.2, HEAD), buff=0.6), r"the free speedups ended: so specialize", HEAD),
                B.Panel(systolic(), r"a systolic array, gate by gate", YES),
                B.Panel(B.plot((lambda x: min(0.12 + 1.75 * x, 0.85), DATA), w=6.0, h=3.0), r"the roofline: what holds it back? (schematic)", DATA),
                B.Panel(B.row(D.bookshelf(2.6), B.arrow(), D.chip(2.4, LAM), buff=0.9), r"and the Job, in hardware", LAM),
            ])
        self.clear_scene()

    def references(self):
        card = reference_card(
            [r"Lynch, \ \textit{Distributed Algorithms}; \ Attiya and Welch, \ \textit{Distributed Computing}",
             r"Herlihy, \ Kozlov and Rajsbaum, \ \textit{Distributed Computing through Combinatorial Topology}"],
            [r"Cole and Vishkin \ (1986); \ Linial \ (1992); \ Naor and Stockmeyer \ (1995)",
             r"Fischer, \ Lynch and Merritt \ (1986); \ Dolev and Strong \ (1983); \ Ben-Or \ (1983)",
             r"Herlihy and Shavit \ (1999); \ Borowsky and Gafni \ (1993); \ Saks and Zaharoglou \ (2000)",
             r"Chandra and Toueg \ (1996); \ Angluin et al. \ (2006); \ Rozho\v{n} and Ghaffari \ (2020)"])
        credit = note(rf"narration: \ {narration_credit()}", font_size=18).to_edge(DOWN, buff=0.15)
        with self.voiceover("The books and papers this part follows are on screen and in the notes. Thank you for "
                            "watching."):
            self.play(FadeIn(card), FadeIn(credit))
        self.wait(2.0)


_ = (NO, YES, KERN, LAM, DATA)
