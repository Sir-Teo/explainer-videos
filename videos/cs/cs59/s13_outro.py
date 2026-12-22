from __future__ import annotations

from explainer.endscreen import end_screen
from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

from explainer import narration_credit
from explainer.cs import *  # noqa: F403
from videos.cs.cs59.common import BG, DATA, HEAD, KERN, LAM, NO, PART, YES


def tile(content, caption, color, TW=3.6, TH=2.3):
    frame = RoundedRectangle(width=TW + 0.3, height=TH + 0.75, corner_radius=0.15, stroke_color=GREY_D,
                             stroke_width=1.5, fill_color=BG, fill_opacity=1)
    if content.width > TW:
        content.scale_to_fit_width(TW)
    if content.height > TH:
        content.scale_to_fit_height(TH)
    content.move_to(frame.get_center() + UP * 0.25)
    cap = label(caption, font_size=22, color=color).move_to(frame.get_bottom() + UP * 0.3)
    return Group(frame, content, cap)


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
        tiles = Group(
            tile(MathTex(r"\log^* n", font_size=60, color=HEAD), r"locality", HEAD),
            tile(MathTex(r"n > 3f", font_size=60, color=NO), r"Byzantine agreement", NO),
            tile(MathTex(r"f + 1", font_size=60, color=YES), r"rounds with crashes", YES),
            tile(label(r"flip a coin", font_size=40, color=DATA), r"randomized consensus", DATA),
            tile(label(r"Sperner's triangle", font_size=34, color=LAM), r"topology", LAM),
            tile(label(r"$A + B \to a + b$", font_size=40, color=KERN), r"population protocols", KERN),
        ).arrange_in_grid(rows=2, cols=3, buff=(0.35, 0.35)).move_to(DOWN * 0.2)
        with self.voiceover(
            "What we built in this part. Models of distributed computation, and the faults they allow. Cole and "
            "Vishkin's colouring of a million-node ring in seven rounds, and Linial's proof that log star is "
            "unavoidable. The f plus one round bound for crashes, and the hexagon that shows three processes cannot "
            "survive one liar. Randomized consensus that escapes FLP; the consensus hierarchy of shared objects; the "
            "topological proof that k-set agreement is impossible; failure detectors; and protocols for "
            "populations of anonymous agents. One idea runs through it: in a distributed system, what each process "
            "cannot know limits what all of them can do."
        ):
            self.play(FadeIn(head))
            self.play(LaggedStart(*[FadeIn(t, shift=UP * 0.15) for t in tiles], lag_ratio=0.25), run_time=4.0)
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
            "In practice. State the fault model: which failures, and how many. For Byzantine faults no protocol can "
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
