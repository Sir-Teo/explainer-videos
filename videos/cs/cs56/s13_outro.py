from __future__ import annotations

from explainer.endscreen import end_screen
from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

from explainer import narration_credit
from explainer.cs import *  # noqa: F403
from videos.cs.cs56.common import BG, DATA, HEAD, KERN, LAM, NO, PART, YES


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
        head = label(rf"Part {PART}: \ Spectral Graphs and Expanders", font_size=34).to_edge(UP, buff=0.3)
        with self.voiceover(
            "Here's what we built. The Laplacian measures how much a labelling disagrees with itself "
            "across the lines of a graph, and its second eigenvalue says how well the graph hangs "
            "together. The Fiedler vector shows where to cut, and Cheeger promises that the cut is a "
            "good one. Random walks forget where they started, as fast as the gap allows. Expanders, "
            "random and Ramanujan, are sparse and yet have no weak spot, and the zig-zag product "
            "builds them by hand. Graphs as electrical circuits told us how long a round trip takes, "
            "and which lines we can throw away. One idea runs through it all: a handful of numbers "
            "can tell you the shape of the whole."
        ) as vo:
            self.play(FadeIn(head), run_time=0.4)
            B.mosaic(self, [
                (B.pic("map_dots"), r"energy", HEAD),
                (pix.graph({0: (0, 0), 1: (0, 1.6), 2: (1.2, 0.8), 3: (3.2, 0.8), 4: (4.4, 1.6), 5: (4.4, 0)}, [(0, 1), (1, 2), (0, 2), (2, 3), (3, 4), (4, 5), (3, 5)], hot=[(2, 3)], names={k: "" for k in range(6)}, r=0.24), r"Cheeger", YES),
                (B.pic("random_walk"), r"mixing", DATA),
                (B.pic("expander"), r"Ramanujan", KERN),
                (pix.path(((0, 0), (0.7, 1.5), (2.3, 0.3), (3.0, 1.8)), "#B79CFF", 11, dots=True), r"the zig-zag product", LAM),
                (B.pic("light_bulb"), r"graphs as circuits", NO),
            ], cols=3, vo=vo, marks=["The Laplacian", "The Fiedler", "Random walks", "Expanders random", "the zig-zag", "Graphs as"])
        self.wait(0.5)
        self.clear_scene()
        self.checkpoint(
            [(r"How is commute time related to resistance?", r"Commute time $= 2m \cdot R_{\text{eff}}$"),
             (r"How do spectral sparsifiers sample edges?", r"By effective resistance")],
            narration="Last checkpoint. How is a random walk's commute time related to effective resistance? And how do sparsifiers choose edges?",
            answers_narration="Commute time is twice the number of edges times the effective resistance. And they sample each "
                              "edge with probability proportional to its effective resistance.")

    def payoffs(self):
        card = payoff_card([
            (r"semantics and fixed points", [58]),
            (r"algorithms on graphs whose nodes see only their neighbours", [59]),
            (r"the unique games conjecture on the open-problems map", [61]),
        ], font_size=23)
        with self.voiceover(
            "Where this comes back. Part 58 meets fixed points again, in the meaning of programs. Part 59 runs "
            "algorithms on graphs where each node sees only its neighbourhood, and proves how far that sight must "
            "reach. And Part 61 puts this part's open problem, the unique games conjecture, on the map of what is "
            "still unknown."
        ):
            self.play(FadeIn(card.head), LaggedStart(*[FadeIn(r, shift=RIGHT * 0.15) for r in card.rows],
                                                     lag_ratio=0.3), run_time=3.0)
        self.wait(0.5)
        self.clear_scene()

    def practice(self):
        card = practice_card([
            (r"cluster", r"spectral clustering: \ embed by the bottom eigenvectors, \ then k-means"),
            (r"partition", r"METIS-style multilevel partitioning for sharding and parallel work"),
            (r"rank", r"PageRank and its relatives are random walks with a restart"),
            (r"wire", r"expander-like topologies for data-centre networks"),
            (r"solve", r"Laplacian systems with preconditioned CG or multigrid"),
        ])
        with self.voiceover(
            "In practice. Spectral clustering embeds a graph by its bottom eigenvectors and then clusters the points. "
            "Multilevel partitioners split graphs for sharding and for parallel computation. PageRank is a random "
            "walk with a restart. Data-centre networks have been built on expander-like topologies. And Laplacian "
            "systems are solved every day with preconditioned conjugate gradients and multigrid."
        ):
            self.play(FadeIn(card.head), LaggedStart(*[FadeIn(r, shift=RIGHT * 0.15) for r in card.rows],
                                                     lag_ratio=0.35), run_time=3.0)
        self.wait(0.3)
        self.clear_scene()

    def problems(self):
        ps = problem_set([
            r"Show that $x^{\mathsf T} L x = \sum_{(i,j) \in E} (x_i - x_j)^2$, \ and that the multiplicity of the "
            r"eigenvalue 0 equals the number of components.",
            r"Compute the Laplacian spectrum of the cycle $C_n$ and of the hypercube $Q_d$.",
            r"Prove the easy direction of Cheeger's inequality, \ $\lambda_2 / 2 \le \phi(G)$.",
            r"Prove the expander mixing lemma: \ $|e(S, T) - d|S||T|/n| \le \lambda \sqrt{|S||T|}$.",
            r"\textit{Build.} \ Build the zig-zag product of two graphs of your choice, \ and compare its second "
            r"eigenvalue with the RVW bound.",
            r"$\bigstar$ \textit{Research.} \ The small-set expansion hypothesis.",
        ], font_size=22)
        with self.voiceover(
            "Six problems, with full solutions in the part's notes. Pause on any of them. The fifth is a build "
            "problem: construct a zig-zag product yourself and check its second eigenvalue against the bound of "
            "Reingold, Vadhan and Wigderson. The last, marked with a star, is a research problem: whether telling if "
            "small sets expand is hard."
        ):
            self.play(FadeIn(ps.head), LaggedStart(*[FadeIn(r) for r in ps.rows], lag_ratio=0.3), run_time=3.0)
        self.wait(6.0)
        self.clear_scene()

    def next_time(self):
        with self.voiceover(
            "Next time, Part 57: learning theory. When can a machine learn from examples, <bookmark mark='a'/> how many examples does it "
            "need, <bookmark mark='b'/> and why do enormous neural networks generalize at all, <bookmark mark='c'/> when the classical theory says they should "
            "not?"
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(B.row(B.pic("scatter", 2.4), B.arrow(), B.pic("robot_head", 2.2), pix.math("?", HEAD, 170), buff=0.6), r"when can a machine learn from examples?", HEAD),
                B.Panel(B.row(B.pic("map_dots", 2.2), pix.math(r"n = \,?", YES, 170), buff=0.9), r"how many does it need?", YES),
                B.Panel(B.row(B.pic("neuron", 2.6), B.pic("neuron", 2.6), pix.tick(1.2), buff=0.6), r"enormous networks work on new data", DATA),
                B.Panel(B.row(D.book(2.0, GREY_B), pix.cross(1.1), pix.math("?", LAM, 180), buff=0.8), r"though the old theory says they should not", LAM),
            ])
        self.clear_scene()

    def references(self):
        card = reference_card(
            [r"Spielman, \ \textit{Spectral and Algebraic Graph Theory}; \ Chung, \ \textit{Spectral Graph Theory}",
             r"Hoory, \ Linial and Wigderson \ (2006); \ Vadhan, \ \textit{Pseudorandomness}"],
            [r"Fiedler \ (1973); \ Alon \ (1986); \ Sinclair and Jerrum \ (1989)",
             r"Reingold, \ Vadhan and Wigderson \ (2000); \ Reingold \ (2005); \ Spielman and Teng \ (2004)",
             r"Spielman and Srivastava \ (2008); \ Marcus, \ Spielman and Srivastava \ (2015)",
             r"Chen, \ Kyng, \ Liu, \ Peng, \ Probst Gutenberg and Sachdeva \ (2022)"])
        credit = note(rf"narration: \ {narration_credit()}", font_size=18).to_edge(DOWN, buff=0.15)
        with self.voiceover("The books and papers this part follows are on screen and in the notes. Thank you for "
                            "watching."):
            self.play(FadeIn(card), FadeIn(credit))
        self.wait(2.0)


_ = (NO, YES, KERN, LAM, DATA)
