from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

import numpy as np

from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs18.common import (BG, CODE, COST, CTRL, DATA, FUNC, HEAD, LAM, NO, PART, YES, draw_graph, load,
                                   mono, words)


class Mst(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.properties()
        self.kruskal()
        self.algorithms()

    def way_in(self):
        with self.voiceover(
            "In the nineteen twenties, the villages of Moravia were waiting for electricity. <bookmark mark='a'/> "
            "Wire is expensive, so nobody wants a loop that isn't needed. But every village has to be connected. "
            "<bookmark mark='b'/> The puzzle reached a young mathematician, Otakar Borůvka. <bookmark mark='c'/> "
            "There are more possible networks than anyone could ever check. Which one uses the least wire?"
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(picture("house*6"), r"villages without electricity"),
                B.Panel(picture("pylon > house"), r"every metre of wire costs money"),
                B.Panel(picture("p1 > light_bulb"), r"a mathematician is asked"),
                B.Panel(pix.graph({'s': (-3.0, 0), 'a': (-1.0, 1.1), 'b': (-1.0, -1.1), 'c': (1.0, 1.1), 'd': (1.0, -1.1), 't': (3.0, 0)}, ['sa', 'ab', 'ac', 'cd', 'ct'], r=0.3, names={k: '' for k in 'sabcdt'}, ), r"which network uses least wire?"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(10, r"Minimum spanning trees", r"What is the cheapest way to connect everything?", lit=(1926,), extra=((1926, r"Bor\r{u}vka: \ the Moravian grid"),
                                                (1956, r"Kruskal"), (1957, r"Prim")), part=PART, said="Chapter ten. Minimum spanning trees.")

    def properties(self):
        self.ask(r"A connected graph with $V$ vertices. \\ Its spanning tree has how many edges?",
                 [r"$V - 1$", r"$V$", r"as many as the graph"], 0,
                 say="A spanning tree of a connected graph with V vertices. How many edges?",
                 reveal="V minus one, whatever the graph.")
        head = label(r"Two properties, \ one proof each", font_size=34).to_edge(UP, buff=0.3)
        pos = {"a": (-5.8, 1.3), "b": (-5.3, -1.3), "c": (-4.1, 0.2), "d": (-2.2, 1.4), "e": (-1.8, -1.2),
               "f": (-0.7, 0.4)}
        w = {("a", "b"): 2, ("a", "c"): 3, ("b", "c"): 5, ("d", "e"): 2, ("d", "f"): 3, ("e", "f"): 6,
             ("c", "d"): 4, ("b", "e"): 9, ("a", "d"): 7}
        g, nodes, es = draw_graph(pos, list(w), weights=w, r=0.24, font=17)
        cut = DashedLine([-3.15, 2.3, 0], [-3.15, -2.3, 0], color=HEAD, stroke_width=2.5)
        sides = VGroup(label(r"$S$", font_size=24, color=HEAD).move_to([-4.6, 2.2, 0]),
                       label(r"$V - S$", font_size=24, color=HEAD).move_to([-1.6, 2.2, 0]))
        crossing = [("c", "d"), ("b", "e"), ("a", "d")]
        tree = [("a", "b"), ("a", "c"), ("d", "e"), ("d", "f"), ("b", "e")]
        cycle = [("c", "d"), ("d", "e"), ("b", "e"), ("a", "b"), ("a", "c")]
        steps = VGroup(
            flush(r"a \textbf{spanning tree}: \ $V - 1$ edges joining all $V$ vertices, \ no cycle; \\ find one of "
                  r"least total weight", font_size=21, color=GREY_A),
            flush(r"\textbf{cut property}: \ split the vertices in two; \\ the lightest edge across the split \\ is "
                  r"in some minimum tree", font_size=21, color=YES),
            flush(r"proof: \ take a minimum tree without it \ (blue); \\ adding it closes a cycle, \ which crosses "
                  r"the split again \\ on an edge at least as heavy \ (9): \ swap them", font_size=20, color=GREY_A),
            flush("\\textbf{cycle property}: \\ the uniquely heaviest edge on a cycle \\\\ belongs to no minimum tree; \\ ties require care", font_size=21, color=NO),
            label("these three classic algorithms schedule safe cut choices", font_size=21, color=HEAD),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.3).to_edge(RIGHT, buff=0.4)
        if steps.width > 6.2:
            steps.scale_to_fit_width(6.2).to_edge(RIGHT, buff=0.4)
        with self.voiceover(
            "A minimum spanning tree connects a connected undirected weighted graph with the least total "
            "edge weight. <bookmark mark='a'/> It has V minus one edges and no cycle. The weights may be "
            "negative; shortest-path assumptions are not needed here. <bookmark mark='b'/> For any cut, "
            "any lightest crossing edge belongs to some minimum spanning tree. <bookmark mark='c'/> Add "
            "that edge to a minimum tree that avoids it. The resulting cycle crosses the cut again; "
            "replace a crossing edge of at least its weight. The new tree is no worse and contains the "
            "chosen edge. <bookmark mark='d'/> The related cycle rule needs care with ties: an edge "
            "uniquely heaviest on a cycle belongs to no minimum tree. A tied maximum edge may belong to "
            "one. <bookmark mark='e'/> The three classic algorithms use these safe choices in different "
            "orders."
        ) as vo:
            self.play(FadeIn(head), FadeIn(g))
            vo.wait_until("a")
            self.play(FadeIn(steps[0]))
            vo.wait_until("b")
            self.play(Create(cut), FadeIn(sides), FadeIn(steps[1]),
                      *[es[e].animate.set_color(HEAD) for e in crossing])
            self.play(es[("c", "d")].animate.set_color(YES).set_stroke(width=6))
            vo.wait_until("c")
            self.play(FadeIn(steps[2]), *[es[e].animate.set_color(DATA).set_stroke(width=5) for e in tree],
                      es[("c", "d")].animate.set_stroke(width=2).set_opacity(0.4),
                      es[("a", "d")].animate.set_color(GREY_D))
            self.play(es[("c", "d")].animate.set_color(YES).set_stroke(width=6).set_opacity(1))
            self.play(*[Indicate(es[e], color=WHITE, scale_factor=1.0) for e in cycle], run_time=1.2)
            self.play(es[("b", "e")].animate.set_color(NO).set_stroke(width=6))
            self.play(es[("b", "e")].animate.set_opacity(0.15),
                      es[("c", "d")].animate.set_color(DATA).set_stroke(width=5))
            vo.wait_until("d")
            self.play(FadeIn(steps[3]))
            vo.wait_until("e")
            self.play(FadeIn(steps[4]))
        self.wait(0.3)
        self.clear_scene()

    def kruskal(self):
        d = load("mst")
        head = label(rf"Kruskal \ (1956): \ {d['n']} points, \ lightest edges first", font_size=32).to_edge(
            UP, buff=0.3)
        pts = [np.array([x, 0.85 * y - 0.55, 0]) for x, y in d["pts"]]
        dots = VGroup(*[Dot(p, radius=0.05, color=GREY_A) for p in pts])
        tree = sorted(d["tree"], key=lambda e: np.linalg.norm(pts[e[0]] - pts[e[1]]))
        lines = [Line(pts[u], pts[v], color=YES, stroke_width=2.2) for u, v in tree]
        note_ = label(rf"total length {d['kruskal']:.2f}: \ the same from Prim's and Bor\r{{u}}vka's algorithms",
                      font_size=20, color=HEAD).to_edge(DOWN, buff=0.3)
        side = label(r"sort the edges; \ take each one unless it closes a cycle \ (Part 17's union--find decides)",
                     font_size=20, color=GREY_A).next_to(head, DOWN, buff=0.15)
        with self.voiceover(
            "Joseph Kruskal's algorithm is the cut property applied greedily. <bookmark mark='a'/> Sort all the edges "
            "by weight, and go through them from the lightest, keeping each edge unless it would close a cycle. "
            "Whether two points are already connected is exactly the question Part 17's union–find answers in "
            "almost constant time. <bookmark mark='b'/> Watch the forest form: short edges first, joining nearby "
            "points into clusters, then longer edges joining clusters. <bookmark mark='c'/> The result, on these "
            "hundred and twenty points, has the same total length that Prim's and Borůvka's algorithms find."
        ) as vo:
            self.play(FadeIn(head), FadeIn(dots), FadeIn(side))
            vo.wait_until("a")
            self.wait(0.5)
            vo.wait_until("b")
            batch = 6
            for k in range(0, len(lines), batch):
                self.play(*[Create(l) for l in lines[k:k + batch]], run_time=0.25)
            vo.wait_until("c")
            self.play(FadeIn(note_))
        self.wait(0.3)
        self.clear_scene()

    def algorithms(self):
        AT = {"a": (-2.6, 0), "b": (-0.9, 1.1), "c": (-0.9, -1.1), "d": (0.9, 1.1), "e": (0.9, -1.1), "f": (2.6, 0)}
        ED = ["ab", "ac", "bc", "bd", "ce", "de", "df", "ef"]
        
        
        def net(lit=(), hot=(), hue=None, names=None, directed=False):
            return pix.graph(AT, ED, lit=lit, hot=hot, hue=hue or YES, directed=directed, r=0.36, names=names or {k: "" for k in AT})
        with self.voiceover(
            
            "Three classic methods all use this fact, and differ only in the order. <bookmark mark='a'/> Kruskal "
            "sorts the edges and takes the lightest that doesn't close a loop. Sorting is most of the work. "
            "<bookmark mark='b'/> Prim starts in one place and lets a single tree grow. Jarník had described it "
            "earlier. <bookmark mark='c'/> Borůvka lets every village choose its own cheapest wire, all at once. "
            "Then the joined-up villages choose together. Each round at least halves the number of groups. "
            "<bookmark mark='d'/> There's even a method that flips coins and takes time in proportion to the "
            "number of edges, on average. We haven't built that one. <bookmark mark='e'/> And since everyone "
            "chooses at once, Borůvka's idea of 1926 suits computers with many processors."
        ) as vo:
            B.storyboard(self, vo, "abcde", [
                B.Panel(net(hot=("ab", "ac", "bd", "de", "df"), hue=YES), r"which safe edge next?", HEAD),
                B.Panel(B.row(pix.cells(("1", "2", "3", "5", "8"), color=YES, lit=(0, 1), side=1.0, size=56), B.arrow(), net(hot=("ab", "df"), hue=YES), buff=0.6), r"Kruskal: sort them, take the lightest", YES),
                B.Panel(net(lit=("a", "b", "c"), hot=("ab", "ac"), hue=DATA), r"Prim: grow one tree", DATA),
                B.Panel(net(hot=("ab", "ce", "df"), hue=LAM), r"Bor\r{u}vka: everyone picks at once", LAM),
                B.Panel(B.row(B.pic("dice", 2.2), net(hot=("ab", "ce", "df"), hue=HEAD), pix.math(r"O(E)", HEAD, 130), buff=0.7), r"add luck: linear time, on average", HEAD),
                B.Panel(B.row(*[D.chip(1.6, c) for c in (DATA, YES, LAM, CTRL)], buff=0.5), r"and picking at once suits many machines", GREY_A),
            ])
        self.clear_scene()
