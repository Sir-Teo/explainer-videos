from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs27.common import (BG, CTRL, DATA, HEAD, LAM, NO, PART, YES, fit_right, grid_table, load, sci, words)


class Parameterized(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.search()
        self.theory()

    def way_in(self):
        with self.voiceover(
            "A museum wants a guard at one end or the other of every corridor. There are thousands of corridors, "
            "and money for only ten guards. <bookmark mark='a'/> Take any corridor. The guard stands at this end "
            "or that end. That's two cases. <bookmark mark='b'/> Then take one that's still unguarded, and do it "
            "again. <bookmark mark='c'/> Ten guards make about a thousand cases, however big the museum is. Does "
            "one small number always save you?"
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(picture("bank_building + person*3"), r"ten guards, many corridors"),
                B.Panel(B.row(D.person(2.2),B.say_(r"or","#9CA3AF",80),D.person(2.2),buff=1.2), r"this end, or that end?"),
                B.Panel(picture("multiply_tree"), r"two cases, again and again"),
                B.Panel(B.say_(r"$2 \times 2 \times \cdots \approx 1000$","#4ADE80",100), r"however big the museum is"),
            ])
        self.clear_scene()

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
            
            "So here are the museum's guards on a network. <bookmark mark='a'/> Pick a line that nobody guards. "
            "One of its two ends needs a guard, so try both. <bookmark mark='b'/> With k guards, there are at "
            "most about two to the k-plus-one cases. Each one still takes a look at the network, so a huge museum "
            "isn't free. <bookmark mark='c'/> And there's a short cut. A point with more than k lines must get a "
            "guard, or else each of its lines would need one at the far end, and that's too many. Do that first, "
            "and only a small puzzle is left, or you know it can't be done. <bookmark mark='d'/>"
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
            
            "When does one small number save you? <bookmark mark='a'/> When the explosion depends only on k, and "
            "the rest is a fixed power of n. That's called fixed-parameter tractable. <bookmark mark='b'/> The "
            "guards are like that. By 2010 the two to the k had come down to about one point two seven to the k. "
            "<bookmark mark='c'/> Finding k mutual friends seems not to be. There the k appears to sit up in the "
            "exponent of n. <bookmark mark='d'/> Another good small number measures how close a network is to "
            "being a tree. <bookmark mark='e'/> When it's small, a remarkable theorem by Bruno Courcelle solves "
            "whole families of problems in linear time. The constants can be frightful. <bookmark mark='f'/> "
            "Colouring a map or finding a round trip are two of them."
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
