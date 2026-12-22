from __future__ import annotations

from explainer.endscreen import end_screen
from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

from explainer import narration_credit
from explainer.cs import *  # noqa: F403
from videos.cs.cs18.common import (BG, CODE, COST, CTRL, DATA, FUNC, HEAD, LAM, NO, PART, YES, load, mono)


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
        a = load("astar")["avg"]
        tiles = Group(
            tile(MathTex(r"\text{all degrees even}", font_size=36, color=HEAD), r"Euler", HEAD),
            tile(MathTex(r"[d(u), f(u)]", font_size=44, color=DATA), r"DFS's parentheses", DATA),
            tile(MathTex(r"d(y) \le \ell(P) < d(u)", font_size=36, color=YES), r"Dijkstra's invariant", YES),
            tile(MathTex(rf"{a['dijkstra'] / a['ch']:.0f}\times \text{{ fewer}}", font_size=40, color=LAM),
                 r"city expansion count", LAM),
            tile(MathTex(r"\max \text{flow} = \min \text{cut}", font_size=36, color=CTRL), r"flows", CTRL),
            tile(MathTex(r"V - E + F = 2", font_size=44, color=FUNC), r"planarity", FUNC),
        ).arrange_in_grid(rows=2, cols=3, buff=(0.35, 0.35)).move_to(DOWN * 0.2)
        head = label(rf"Part {PART}: \ Graphs", font_size=38).to_edge(UP, buff=0.3)
        with self.voiceover(
            "We built checked examples of Euler circuits, breadth-first layers and bipartiteness; "
            "depth-first intervals and edge classes; topological orders, strong components and two-SAT. "
            "We proved Dijkstra's nonnegative-weight invariant, explored negative edges and reweighting, "
            "and compared actual route-search expansions on one synthetic city. Spanning-tree exchanges, "
            "feasible flows and matching certificates show how a proof can accompany an answer. Subset "
            "dynamic programming, damped PageRank and planar colouring illustrate different guarantees. "
            ""
        ):
            self.play(FadeIn(head))
            self.play(LaggedStart(*[FadeIn(t, shift=UP * 0.15) for t in tiles], lag_ratio=0.25), run_time=4.0)
        self.wait(0.5)
        self.clear_scene()
        self.checkpoint(
            [(r"Max flow equals...?", r"Min cut"),
             (r"Which needs non-negative weights: Dijkstra or Bellman--Ford?", r"Dijkstra")],
            narration="Last checkpoint. Max flow equals what? And which shortest-path algorithm needs non-negative weights?",
            answers_narration="The minimum cut. And Dijkstra's.")

    def payoffs(self):
        card = payoff_card([
            (r"dynamic programming: \ Floyd--Warshall and Held--Karp generalized", [19]),
            (r"random walks and expanders; \ randomized min cut", [20]),
            (r"linear programming duality: \ max flow and min cut", [23]),
            (r"Hamiltonian cycles, \ 3-colouring and NP-completeness", [26]),
            (r"the APSP conjecture", [27]),
            (r"routing: \ distance vectors and link states", [36]),
            (r"graph databases and query planning", [35]),
            (r"web search: \ crawling, \ ranking", [47]),
        ], font_size=24)
        with self.voiceover(
            "Where this comes back. Part 19 turns Floyd–Warshall and Held–Karp into a general method, dynamic "
            "programming. Part 20 studies random walks and finds minimum cuts by randomly contracting edges. Part 23 "
            "shows that max flow and min cut are dual linear programs. Part 26 is about Hamiltonian cycles, "
            "three-colouring and NP-completeness, and Part 27 about the all-pairs conjecture. The internet's "
            "routing in Part 36 runs Bellman–Ford and Dijkstra across routers, Part 35's databases plan queries "
            "over graphs, and Part 47's search engine ranks the web."
        ):
            self.play(FadeIn(card.head), LaggedStart(*[FadeIn(r, shift=RIGHT * 0.15) for r in card.rows],
                                                     lag_ratio=0.3), run_time=3.0)
        self.wait(0.5)
        self.clear_scene()

    def practice(self):
        card = practice_card([
            (r"routing", "routing uses direct search or preprocessing, \\ according to updates and objectives"),
            (r"builds", "dependency ordering plus caching and invalidation"),
            (r"networks", "OSPF runs Dijkstra on every router; \\ BGP adds path attributes and routing policy"),
            (r"data", r"graph databases, \ fraud rings as cycles, \ social graphs as BFS"),
            (r"interviews", "BFS, \\ DFS, \\ topological sort, \\ Dijkstra and union--find are useful building blocks"),
        ])
        with self.voiceover(
            "In practice, routing systems may use contraction hierarchies, landmark bounds, other "
            "preprocessing or direct searches, depending on updates and objectives. Build systems combine"
            " dependency ordering with caching and invalidation. OSPF uses shortest-path computation on "
            "link-state data, while BGP adds path attributes and policy; it is not simply a shortest "
            "numeric-distance solver. Graph databases and fraud analysis use reachability, cycles and "
            "neighbourhood queries. These algorithms are "
            "useful building blocks whose application assumptions still need checking."
        ):
            self.play(FadeIn(card.head), LaggedStart(*[FadeIn(r, shift=RIGHT * 0.15) for r in card.rows],
                                                     lag_ratio=0.35), run_time=3.0)
        self.wait(0.3)
        self.clear_scene()

    def problems(self):
        ps = problem_set([
            "Prove that a connected graph with all degrees even has an Euler circuit, \\ and that Hierholzer's algorithm uses expected $O(V+E)$ including validation.",
            r"Prove that BFS dequeues vertices in non-decreasing order of distance, \ and use it to show the BFS "
            r"tree contains shortest paths.",
            r"Show that Dijkstra can fail with a single negative edge, \ and that Johnson's reweighting $w + p(u) - "
            r"p(v)$ preserves every shortest path.",
            r"Prove the cut property, \ and deduce that Kruskal's and Prim's algorithms are correct.",
            r"\textit{Build.} \ Implement Dijkstra in the Pebble language with Part 17's binary heap, \ run it on our city "
            r"grid on the emulator, \ and count instructions per edge.",
            "$\\bigstar$ \\textit{Research.} \\ Distance-only single-source shortest paths in $O(m+n)$ time on directed graphs with non-negative real weights in the comparison-addition model, \\ or a lower bound.",
        ], font_size=22)
        with self.voiceover(
            "Six problems, with full solutions in the part's notes. Pause on any of them. The fifth is a build "
            "problem: Dijkstra in the Pebble language, on the emulator, counting instructions per edge. The last, "
            "marked with a star, is a research problem: its answer is not known, and the notes say where to start."
        ):
            self.play(FadeIn(ps.head), LaggedStart(*[FadeIn(r) for r in ps.rows], lag_ratio=0.3), run_time=3.0)
        self.wait(6.0)
        self.clear_scene()

    def next_time(self):
        with self.voiceover(
            "Next time. This part used several design ideas without naming them: divide and conquer, greedy "
            "choices, dynamic programming, search. Part 19 makes them methods: <bookmark mark='a'/> the fast Fourier transform and the "
            "closest pair of points, <bookmark mark='b'/> when greedy choices are provably right, <bookmark mark='c'/> dynamic programming from edit "
            "distance to knapsack, <bookmark mark='d'/> and backtracking. Part 19, The Great Paradigms."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.row(*[pix.box(t, c, 60) for t, c in ((r"divide", DATA), (r"greedy", LAM), (r"remember", YES), (r"search", COST))], buff=0.4), r"four ideas we used without naming", HEAD),
                B.Panel(B.row(B.pic("wave", 2.4), pix.tree(("", ("", "", ""), ("", "", "")), dx=1.0, dy=1.0, color=DATA, r=0.28), buff=1.0), r"divide: the fast Fourier transform", DATA),
                B.Panel(B.row(D.coin_stack(5, 0.9), pix.math("?", LAM, 180), buff=0.9), r"greedy: when is it right?", LAM),
                B.Panel(B.row(pix.mono("kitten", DATA, 84), B.arrow(), pix.mono("sitting", YES, 84), buff=0.7), r"remember: edit distance", YES),
                B.Panel(B.row(B.pic("maze", 2.6), B.pic("repeat", 1.9), buff=0.9), r"search: try, and step back", COST),
            ])
        self.clear_scene()

    def references(self):
        card = reference_card(
            [r"Cormen, Leiserson, Rivest and Stein, \textit{Introduction to Algorithms}, \ chapters 20--26",
             r"Kleinberg and Tardos, \textit{Algorithm Design}, \ chapters 3, 4, 7",
             r"Tarjan, \textit{Data Structures and Network Algorithms}; \ Even, \textit{Graph Algorithms}",
             r"Ahuja, Magnanti and Orlin, \textit{Network Flows}; \ Schrijver, \textit{Combinatorial Optimization}"],
            [r"Euler (1736); \ Hierholzer (1873); \ Moore (1959); \ Tarjan (1972); \ Kahn (1962)",
             r"Dijkstra (1959); \ Ford (1956); \ Bellman (1958); \ Floyd (1962); \ Johnson (1977)",
             r"Hart, Nilsson and Raphael (1968); \ Goldberg and Harrelson (2005); \ Geisberger et al. (2008)",
             r"Bor\r{u}vka (1926); \ Kruskal (1956); \ Prim (1957); \ Karger, Klein and Tarjan (1995)",
             r"Ford and Fulkerson (1956); \ Edmonds and Karp (1972); \ Gale and Shapley (1962); \ Brin and Page (1998)",
             r"Chen et al. (2022); \ Haeupler et al. (2024); \ Duan et al. (2025)"])
        credit = note(rf"narration: \ {narration_credit()}", font_size=18).to_edge(DOWN, buff=0.15)
        with self.voiceover("The books and papers this part follows are on screen and in the notes. Thank you for "
                            "watching."):
            self.play(FadeIn(card), FadeIn(credit))
        self.wait(4.0)
        self.clear_scene()
