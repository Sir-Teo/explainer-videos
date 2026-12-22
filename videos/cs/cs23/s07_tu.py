from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

from explainer.cs import *  # noqa: F403
from videos.cs.cs23.common import (CTRL, DATA, HEAD, LAM, NO, PART, YES, grid_table, load, mono, words)


class Unimodular(WatchScene):
    def construct(self):
        self.card()
        self.bipartite()
        self.triangle()
        self.flows()

    def card(self):
        self.chapter(6, r"When the vertices are integers", r"When is an integer program secretly easy?", lit=(1956,), extra=((1956, r"Hoffman--Kruskal"),), part=PART, said="Chapter six. When the vertices are integers.")

    def bipartite(self):
        d = load("tu")
        E = [tuple(e) for e in d["edges"]]
        head = label(r"Matching as a linear program", font_size=34).to_edge(UP, buff=0.3)
        L = [np.array([-5.6, 1.2 - 1.2 * i, 0]) for i in range(3)]
        R = [np.array([-3.2, 1.2 - 1.2 * i, 0]) for i in range(3)]
        nodes = VGroup(*[VGroup(Circle(radius=0.25, color=DATA).move_to(p), mono(f"a{i}", 16, DATA).move_to(p))
                         for i, p in enumerate(L)],
                       *[VGroup(Circle(radius=0.25, color=LAM).move_to(p), mono(f"b{i}", 16, LAM).move_to(p))
                         for i, p in enumerate(R)])
        lines = VGroup(*[Line(L[u], R[v], buff=0.25, color=GREY_B, stroke_width=2) for u, v in E])
        M = d["M"]
        hdr = [""] + [f"$e_{k}$" for k in range(len(E))]
        rows = [[f"a{i}" if i < 3 else f"b{i - 3}"] + [str(v) for v in M[i]] for i in range(6)]
        tab = grid_table(hdr, rows, widths=[0.9] + [0.7] * len(E), row_h=0.4, font_size=20, mono_cols=(),
                         colors=[[DATA if i < 3 else LAM] + [YES if v else GREY_D for v in M[i]] for i in range(6)])
        tab.move_to(RIGHT * 2.6 + UP * 0.6)
        lp = MathTex(r"\max \sum_e w_e x_e \quad \text{s.t.} \quad \sum_{e \ni v} x_e \le 1,\ \ 0 \le x_e \le 1",
                     font_size=30, color=WHITE).next_to(tab, DOWN, buff=0.4)
        notes = VGroup(
            label(r"one column per edge, \ a 1 at each end: \ the \textbf{incidence matrix}", font_size=21, color=WHITE),
            label(r"\textbf{totally unimodular}: \ every square submatrix has determinant $0$, $1$ or $-1$ \ "
                  r"(checked: \ all of this one's)", font_size=21, color=YES),
            label(r"then every vertex of $\{x : Mx \le b\}$ is integral for integral $b$ \ (Cramer's rule)",
                  font_size=21, color=HEAD),
            label(rf"so the LP \textbf{{is}} the integer program: \ {d['trials']} random weighted bipartite graphs, \ "
                  rf"{d['frac_bipartite']} fractional optima", font_size=21, color=YES),
        ).arrange(DOWN, buff=0.18).to_edge(DOWN, buff=0.3)
        with self.voiceover(
            (
            "Some integer models have integral linear relaxations. <bookmark mark='a'/> Give each edge of a "
            'bipartite graph a variable between zero and one, with incident values summing to at most one at '
            "each vertex. <bookmark mark='b'/> Its unsigned vertex-edge incidence matrix has two ones per "
            "column. <bookmark mark='c'/> Bipartiteness makes this matrix totally unimodular: every square minor "
            'is zero or plus or minus one. We independently check all nine hundred twenty-three nonempty square '
            "minors in the drawing. A partial minor search would be inconclusive. <bookmark mark='d'/> With "
            'integer right-hand sides and integer variable bounds, the augmented constraint matrix stays totally '
            "unimodular. Every nonsingular vertex basis has determinant plus or minus one, so Cramer's rule "
            "gives integer coordinates. <bookmark mark='e'/> Thus an optimal vertex solves the matching problem. "
            'All one hundred seeded weighted bipartite LPs have exact primal-dual certificates and agree with '
            'independent integer matching optima.'
        )
        ) as vo:
            self.play(FadeIn(head), FadeIn(nodes), Create(lines))
            vo.wait_until("a")
            self.play(FadeIn(lp))
            vo.wait_until("b")
            self.play(FadeIn(tab), FadeIn(notes[0]))
            vo.wait_until("c")
            self.play(FadeIn(notes[1]))
            vo.wait_until("d")
            self.play(FadeIn(notes[2]))
            vo.wait_until("e")
            self.play(FadeIn(notes[3]))
        self.wait(0.3)
        self.clear_scene()

    def triangle(self):
        self.ask(r"The matching relaxation on a triangle. \\ Its optimum?", [r"1", r"1.5"], 1,
                 say="Relax matching on a triangle to fractions between zero and one. What's the best value?",
                 reveal="One and a half: a half on each edge. The integer answer is one.")
        d = load("tu")
        head = label(r"An odd cycle breaks it", font_size=34).to_edge(UP, buff=0.35)
        P = [np.array([-4.0, 1.4, 0]), np.array([-5.4, -1.0, 0]), np.array([-2.6, -1.0, 0])]
        nodes = VGroup(*[Circle(radius=0.25, color=DATA).move_to(p) for p in P])
        E = [(0, 1), (1, 2), (0, 2)]
        lines = VGroup(*[Line(P[u], P[v], buff=0.25, color=HEAD, stroke_width=3) for u, v in E])
        labs = VGroup(*[MathTex(r"\tfrac12", font_size=30, color=HEAD).move_to((P[u] + P[v]) / 2 +
                                                                              0.35 * (P[u] + P[v] - 2 * np.mean(P, 0)) /
                                                                              np.linalg.norm(P[u] + P[v] - 2 * np.mean(P, 0)))
                        for u, v in E])
        notes = VGroup(
            label(r"a triangle: \ the incidence matrix has determinant $2$", font_size=22, color=NO),
            label(rf"the LP puts $\tfrac12$ on every edge: \\ value {d['tri_lp_value']:.1f}, \ but any matching has 1 edge",
                  font_size=22, color=HEAD),
            label(rf"on {d['trials']} random weighted general graphs: \\ {d['frac_general']} fractional optima", font_size=22,
                  color=NO),
            label(r"Edmonds (1965): \ add the \textbf{odd-set} constraints \\ $\sum_{e \subseteq S} x_e \le \lfloor |S|/2 "
                  r"\rfloor$ \ and the polytope is integral again", font_size=22, color=YES),
            label(r"exponentially many constraints, \ but separable: \\ chapter 5's ellipsoid theorem applies",
                  font_size=21, color=GREY_A),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.3).to_edge(RIGHT, buff=0.4)
        if notes.width > 7.6:
            notes.width = 7.6
            notes.to_edge(RIGHT, buff=0.4)
        with self.voiceover(
            "Outside bipartite graphs it fails, and the smallest failure is a triangle. <bookmark mark='a'/> Its "
            "incidence matrix has determinant two. <bookmark mark='b'/> The linear program happily puts one half on "
            "each edge, for a total of one and a half, though any matching in a triangle has just one edge. "
            "<bookmark mark='c'/> On a hundred random weighted graphs that were not bipartite, a quarter of the "
            "optimal vertices were fractional. <bookmark mark='d'/> Jack Edmonds repaired it in 1965: add a constraint "
            "for every odd set of vertices, saying it contains at most half as many edges, rounded down, and the "
            "polytope is integral again. <bookmark mark='e'/> There are exponentially many such constraints, but a "
            "violated one can be found quickly, so by chapter five's theorem the program is still solvable in "
            "polynomial time."
        ) as vo:
            self.play(FadeIn(head), FadeIn(nodes), Create(lines))
            vo.wait_until("a")
            self.play(FadeIn(notes[0]))
            vo.wait_until("b")
            self.play(FadeIn(labs), FadeIn(notes[1]))
            for mk, n_ in zip("cde", notes[2:]):
                vo.wait_until(mk)
                self.play(FadeIn(n_))
        self.wait(0.3)
        self.clear_scene()

    def flows(self):
        def net(cut=False, flow=False):
            at = {"s": (-3, 0), "a": (-1, 1.2), "b": (-1, -1.2), "c": (1, 1.2), "d": (1, -1.2), "t": (3, 0)}
            e = ["sa", "sb", "ac", "bd", "ad", "ct", "dt"]
            return pix.graph(at, e, directed=True, lit=("s", "t"), hot=("sa", "ac", "ct", "sb", "bd", "dt") if flow else ("ac", "ad", "bd") if cut else (), hue=YES if flow else NO)
        with self.voiceover(
            (
            "Integrality explains familiar combinatorial optimization results. <bookmark mark='a'/> A directed "
            "graph's node-arc incidence matrix is totally unimodular; adding integer capacity bounds preserves "
            "the flow integrality argument. <bookmark mark='b'/> LP duality then yields the max-flow min-cut "
            "relationship. <bookmark mark='c'/> Integral capacities admit an integral maximum flow, although "
            "fractional optimal flows may also exist as combinations of optimal vertices. <bookmark mark='d'/> "
            'Consecutive-ones interval matrices and network matrices provide other useful totally unimodular '
            "families. <bookmark mark='e'/> Seymour's decomposition of regular matroids, using graphic, "
            'cographic and the exceptional R-ten building block with specified sums, underlies polynomial '
            'recognition. Our brute-force minor enumeration is an exact small-matrix teaching check, not that '
            'recognition algorithm.'
        )
        ) as vo:
            B.storyboard(self, vo, "abcde", [
                B.Panel(net(), r"flows, cuts, and whole numbers for free", HEAD),
                B.Panel(B.row(net(), pix.cells(("$1$", "$-1$", "$0$"), color=LAM, side=1.2, size=60), buff=0.9), r"a network's matrix is totally unimodular", WHITE),
                B.Panel(B.row(net(flow=True), pix.math("=", WHITE, 130), net(cut=True), buff=0.5), r"max-flow and min-cut: duality again", YES),
                B.Panel(B.row(pix.cells(("3", "2", "5"), color=DATA, side=1.2, size=64), B.arrow(), pix.cells(("2", "2", "4"), color=YES, side=1.2, size=64), buff=0.8), r"whole capacities, a whole-number flow", LAM),
                B.Panel(pix.grid([[1, 1, 1, 0, 0, 0], [0, 1, 1, 1, 0, 0], [0, 0, 0, 1, 1, 0], [0, 0, 1, 1, 1, 1]], on=HEAD, side=0.68), r"schedules too: ones in a row", HEAD),
                B.Panel(B.row(B.named(D.magnifier(1.0), r"ours: every minor", GREY_A, 50), B.named(B.pic("tiles", 2.0), r"Seymour: take it apart", GREY_A, 50), buff=1.6), r"two ways to recognize one", GREY_A),
            ])
        self.clear_scene()
