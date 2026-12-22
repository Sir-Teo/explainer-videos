from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

from explainer.cs import *  # noqa: F403
from videos.cs.cs27.common import (BG, CTRL, DATA, HEAD, LAM, NO, PART, YES, fit_right, grid_table, load, sci, words)


class Parameterized(WatchScene):
    def construct(self):
        self.card()
        self.search()
        self.theory()

    def card(self):
        self.chapter(12, r"Parameterized complexity", r"Can hardness be confined to one small number?", lit=(1992, 1999), extra=((1993, r"Buss's kernel"), (1999, r"Downey--Fellows")), part=PART, said="Chapter twelve. Parameterized complexity.")

    def search(self):
        self.ask(r"Vertex cover of size $k$: branch on an uncovered edge. \\ Running time?", [r"$n^k$",
                 r"$2^k \cdot$ poly$(n)$"], 1,
                 say="Find a vertex cover of size k by branching on an uncovered edge. How does the running time grow?",
                 reveal="Two to the k times a polynomial in n: exponential only in the parameter.")
        v = load("vc")
        head = label(r"Vertex cover of size $k$: \ exponential only in $k$", font_size=32).to_edge(UP, buff=0.3)
        rows = [[str(r["k"]), str(r["edges"]), words(r["nodes"]), words(r["bound"]), rf"${sci(r['brute_subsets'], 2)}$",
                 f"{r['seconds'] * 1000:.1f} ms"] for r in v["rows"]]
        tab = grid_table([r"$k$", r"edges", r"search-tree nodes", r"$\le 2^{k+1}$", r"brute force $\binom{40}{k}$",
                          r"time"], rows, widths=[0.9, 1.2, 2.6, 1.6, 3.0, 1.6], row_h=0.42, font_size=19,
                         mono_cols=(), colors=[[WHITE, GREY_A, YES, GREY_A, NO, DATA]] * len(rows))
        tab.next_to(head, DOWN, buff=0.4).set_x(0)
        tl = label(rf"graphs on {v['n']} vertices with a planted cover of size $k$", font_size=18,
                   color=GREY_A).next_to(tab, DOWN, buff=0.12)
        lines = VGroup(
            label(r"\textbf{bounded search tree}: \ some end of any edge $(u, v)$ is in the cover: \ branch on the "
                  r"two choices, \ $k$ levels", font_size=21, color=WHITE),
            label('branching costs $O(2^k m)$; graph work and parameter size both matter',
                  font_size=21, color=YES),
            label(r"\textbf{Buss's kernel}: \ a vertex of degree $> k$ must be in the cover; \ after removing them, "
                  r"more than $k^2$ edges means no", font_size=21, color=DATA),
            label('kernel theorem: $O(k^2)$ edges; this teaching implementation repeatedly scans edges', font_size=21,
                  color=HEAD),
        ).arrange(DOWN, buff=0.22).next_to(tl, DOWN, buff=0.35)
        with self.voiceover(
            "Parameterized algorithms separate dependence on a small parameter from dependence on the input size. <bookmark mark='a'/> For vertex cover of budget k, choose an uncovered edge. Every valid cover contains at least one endpoint, so branch on the two choices. <bookmark mark='b'/> The search tree has at most two to the k-plus-one minus one nodes. Each node still performs graph work; a small parameter does not by itself promise a practical runtime on arbitrarily large inputs. <bookmark mark='c'/> Buss’s rule forces a vertex whose degree exceeds the remaining budget. After applying it, too many remaining edges certify failure; otherwise an equivalent quadratic-size kernel remains. <bookmark mark='d'/>"
        ) as vo:
            self.play(FadeIn(head), FadeIn(tab), FadeIn(tl))
            for mk, ln in zip("abcd", lines):
                vo.wait_until(mk)
                self.play(FadeIn(ln, shift=UP * 0.1))
        self.wait(0.3)
        self.clear_scene()

    def theory(self):
        def bags():
            at = {"abc": (0, 1.3), "bcd": (-2.6, -0.6), "ace": (2.6, -0.6)}
            m = {t: pix.box(" ".join(t), DATA, 56, w=2.6, h=1.2).move_to([x, y, 0]) for t, (x, y) in at.items()}
            return VGroup(*[Line(m["abc"].get_bottom(), m[t].get_top(), stroke_width=7, color=GREY_B) for t in ("bcd", "ace")], *m.values())
        with self.voiceover(
            "Fixed-parameter tractability has a precise runtime definition. <bookmark mark='a'/> FPT means time f of k times n to a constant exponent independent of k. <bookmark mark='b'/> Vertex cover is FPT; the displayed one-point-two-seven-three-eight-to-the-k bound is a dated 2010 algorithmic example, not a verified current-record claim. <bookmark mark='c'/> Parameterized clique is W-one-hard. An FPT algorithm would collapse FPT and W-one; this does not rule out every improvement to the naive n-to-the-k enumeration. Stronger exponent barriers require stronger assumptions such as ETH. <bookmark mark='d'/> Treewidth measures how a graph can be decomposed into a tree of small overlapping bags. <bookmark mark='e'/> Courcelle’s theorem gives linear input-size dependence for each fixed monadic-second-order formula and fixed treewidth bound, with parameter-dependent constants and decomposition conditions. <bookmark mark='f'/> Colouring with a fixed palette, Hamiltonicity and independent-set variants illustrate this structural approach. Arbitrary formulas and unbounded treewidth are outside that fixed-parameter statement."
        ) as vo:
            B.storyboard(self, vo, "abcdef", [
                B.Panel(B.row(pix.math(r"n", DATA, 230), pix.math(r"k", HEAD, 230), buff=2.0), r"two sizes: the input, and a parameter", HEAD),
                B.Panel(pix.math((("f(k)", HEAD), ("\\,\\cdot\\,", GREY_A), ("n^{O(1)}", DATA)), 180), r"FPT: the explosion stays in $k$", WHITE),
                B.Panel(pix.math((("1.2738^{k}", HEAD), ("\\;+\\;", GREY_A), ("k\\,n", DATA)), 160), r"vertex cover, 2010", YES),
                B.Panel(B.row(pix.ring(5, 1.5, chords=[(0, 2), (0, 3), (1, 3), (1, 4), (2, 4)], color=NO), pix.math(r"n^{k}", NO, 170), buff=1.4), r"cliques seem to need $k$ in the exponent", NO),
                B.Panel(bags(), r"treewidth: a tree of small overlapping bags", DATA),
                B.Panel(B.row(pix.box(r"any MSO formula", LAM, 54), label("+", font_size=90), pix.box(r"small treewidth", DATA, 54), B.arrow(), pix.math("O(n)", YES, 90), buff=0.35), r"Courcelle, 1990", HEAD),
                B.Panel(pix.graph({0: (0, 0), 1: (1.6, 1), 2: (1.6, -1), 3: (3.2, 0), 4: (4.8, 1), 5: (4.8, -1), 6: (6.4, 0)}, [(0, 1), (0, 2), (1, 3), (2, 3), (3, 4), (3, 5), (4, 6), (5, 6)], names={k: "" for k in range(7)}, colors={0: DATA, 1: YES, 2: YES, 3: DATA, 4: NO, 5: NO, 6: DATA}, r=0.42), r"colouring becomes easy when a graph is tree-like", GREY_A),
            ])
        self.clear_scene()
