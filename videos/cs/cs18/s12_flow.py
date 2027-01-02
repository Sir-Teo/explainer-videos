from __future__ import annotations

import numpy as np

from explainer import storyboard as B
from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs18.common import (BG, CODE, COST, CTRL, DATA, FUNC, HEAD, LAM, NO, PART, YES, draw_graph, grid_table,
                                   load, mono, words)

POS = {"s": (-6.2, 0.0), "a": (-4.4, 1.5), "b": (-4.4, -1.5), "c": (-2.1, 1.5), "d": (-2.1, -1.5), "t": (-0.3, 0.0)}


class Flow(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.augment()
        self.theorem()
        self.bad()

    def way_in(self):
        with self.voiceover(
            "A full stadium empties. There are wide stairs, wide corridors, and then one narrow gate. <bookmark "
            "mark='a'/> Make the stairs twice as wide, and nobody gets home sooner. <bookmark mark='b'/> Open a "
            "second gate, and suddenly the trouble is somewhere else. <bookmark mark='c'/> There's always one "
            "narrowest line that decides how many get through. How do you find it?"
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(picture("stadium > crowd"), r"everybody leaves at once"),
                B.Panel(picture("crowd > door"), r"wider stairs don't help"),
                B.Panel(picture("door + door > ?"), r"a second gate moves the trouble"),
                B.Panel(picture("sieve > ?"), r"where is the narrowest line?"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(11, r"Flows and cuts", r"How much can get through?", lit=(1956,), extra=((1956, r"Ford and Fulkerson"), (1972, r"Edmonds and Karp")), part=PART, said="Chapter eleven. Flows and cuts.")

    def network(self, d):
        cap = d["cap"]
        edges = [(u, v) for u in cap for v in cap[u]]
        w = {(u, v): cap[u][v] for u, v in edges}
        return draw_graph(POS, edges, directed=True, weights=w)

    def augment(self):
        d = load("flow")
        head = label(r"Push flow along augmenting paths", font_size=34).to_edge(UP, buff=0.3)
        g, nodes, es = self.network(d)
        flow_lab = mono("flow = 0", 26, YES).move_to([3.2, 2.2, 0])
        pts = VGroup(
            flush(r"each pipe has a \textbf{capacity}; \\ send as much as possible from $s$ to $t$", font_size=21,
                  color=GREY_A),
            flush(r"find a path with room on every edge, \\ push its bottleneck, \ repeat", font_size=21,
                  color=GREY_A),
            flush(r"the \textbf{residual graph} \\ lets later paths undo earlier pushes", font_size=21, color=HEAD),
            flush(r"Edmonds and Karp \ (1972): \\ always the \textbf{shortest} path: \ $O(VE^2)$", font_size=21,
                  color=YES),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.3).to_edge(RIGHT, buff=0.4).shift(DOWN * 0.7)
        if pts.width > 6.0:
            pts.scale_to_fit_width(6.0).to_edge(RIGHT, buff=0.4)
        # A separate unit-capacity edge makes cancellation concrete without altering the network above.
        forward = Arrow([-5.3,-2.45,0],[-1.6,-2.45,0],buff=.18,color=GREY_D,stroke_width=2)
        backward = Arrow([-1.6,-2.95,0],[-5.3,-2.95,0],buff=.18,color=HEAD,stroke_width=3)
        residual = VGroup(
            forward,backward,
            mono('u',18,WHITE).move_to([-5.6,-2.7,0]),mono('v',18,WHITE).move_to([-1.3,-2.7,0]),
            label(r"forward residual: $c-f=0$",font_size=18,color=GREY_A).move_to([-3.45,-2.15,0]),
            label(r"reverse residual: $f=1$; cancel a previous unit",font_size=18,color=HEAD).move_to([-3.45,-3.25,0]),
            label(r"separate unit-edge example: $c=1$, $f=1$",font_size=17,color=GREY_B).move_to([-3.45,-3.65,0]),
        )
        cols = [YES, LAM, CTRL, DATA, HEAD]
        with self.voiceover(
            "A flow network is a graph of pipes, each with a capacity. <bookmark mark='a'/> The question is how much "
            "can flow from a source s to a sink t, with nothing lost along the way. <bookmark mark='b'/> Lester Ford "
            "and Delbert Fulkerson's method, from 1956: find any path from s to t with spare capacity on every "
            "pipe, push as much as its narrowest pipe allows, and repeat. <bookmark mark='c'/> The subtle part is "
            "the residual graph. Pushing flow along a pipe also creates the option of pushing it back, so a later "
            "path may cancel an earlier choice. <bookmark mark='d'/> Jack Edmonds and Richard Karp showed that "
            "always choosing a shortest path, by breadth-first search, bounds the number of rounds. Here four "
            "augmenting paths bring the flow to nineteen."
        ) as vo:
            self.play(FadeIn(head), FadeIn(g), FadeIn(flow_lab))
            vo.wait_until("a")
            self.play(FadeIn(pts[0]))
            vo.wait_until("b")
            self.play(FadeIn(pts[1]))
            vo.wait_until("c")
            self.play(FadeIn(pts[2]),FadeIn(residual))
            vo.wait_until("d")
            self.play(FadeIn(pts[3]))
            total = 0
            for (path, b), col in zip(d["paths"], cols):
                total += b
                segs = []
                for u, v in zip(path, path[1:]):
                    if (u, v) in es:
                        segs.append(es[(u, v)].copy().set_color(col).set_stroke(width=5))
                self.play(*[ShowPassingFlash(s, time_width=0.6) for s in segs], run_time=1.0)
                self.play(Transform(flow_lab, mono(f"flow = {total}", 24, YES).move_to(flow_lab)), run_time=0.4)
        self.wait(0.3)
        self.clear_scene()

    def theorem(self):
        self.ask(r"The maximum flow from $s$ to $t$, \\ and the smallest cut between them...", [r"the flow is always smaller",
                 r"they're equal"], 1,
                 say="Compare the most water that can flow from source to sink with the smallest cut that separates them.",
                 reveal="They're equal: the max-flow min-cut theorem.")
        d = load("flow")
        head = label(r"Max flow $=$ min cut", font_size=34).to_edge(UP, buff=0.3)
        g, nodes, es = self.network(d)
        side = set(d["side"])
        for k, n in nodes.items():
            n[0].set_fill(YES if k in side else LAM, 0.35)
        cutset = [(u, v) for u, v, _ in d["cut"]]
        steps = VGroup(
            flush(r"a \textbf{cut} splits the vertices, \ $s$ on one side, \ $t$ on the other; \\ its capacity is "
                  r"what crosses forward", font_size=20, color=GREY_A),
            flush(r"every flow must cross every cut: \\ flow $\le$ capacity of any cut", font_size=20, color=GREY_A),
            flush(r"when no augmenting path is left, \\ the vertices reachable from $s$ in the residual graph \\ form a "
                  r"cut whose edges are all full", font_size=20, color=YES),
            label(rf"so that flow equals that cut: \ here {d['flow']} \ $=$ \ " + r" \ $+$ \ ".join(
                f"{c}" for _, _, c in d["cut"]), font_size=22, color=HEAD),
            flush(r"the \textbf{max-flow min-cut theorem} \\ (Ford and Fulkerson; \ Elias, \ Feinstein and Shannon; "
                  r"\ 1956)", font_size=20, color=GREY_B),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.3).to_edge(RIGHT, buff=0.4)
        if steps.width > 6.2:
            steps.scale_to_fit_width(6.2).to_edge(RIGHT, buff=0.4)
        with self.voiceover(
            
            "How do you know that nineteen is the most? <bookmark mark='a'/> Draw a line that separates the "
            "source from the sink, and add up the pipes that cross it forwards. That's called a cut. <bookmark "
            "mark='b'/> Everything that flows has to cross your line, so no flow can beat any cut. <bookmark "
            "mark='c'/> Now look at the moment when no more can be pushed. Mark every place that could still get "
            "a bit more. At the edge of that region, every pipe out is full, and nothing flows back in. <bookmark "
            "mark='d'/> So the flow is exactly equal to that cut. Here it's ten from s to a, and nine from b to "
            "d: nineteen. <bookmark mark='e'/> That's the max-flow min-cut theorem. When the two numbers meet, "
            "each proves that the other can't be improved."
        ) as vo:
            self.play(FadeIn(head), FadeIn(g))
            vo.wait_until("a")
            self.play(FadeIn(steps[0]))
            vo.wait_until("b")
            self.play(FadeIn(steps[1]))
            vo.wait_until("c")
            self.play(FadeIn(steps[2]), *[es[e].animate.set_color(NO).set_stroke(width=5) for e in cutset if e in es])
            vo.wait_until("d")
            self.play(FadeIn(steps[3]))
            vo.wait_until("e")
            self.play(FadeIn(steps[4]))
        self.wait(0.3)
        self.clear_scene()

    def bad(self):
        d = load("flow")
        head = label(r"Why the choice of path matters", font_size=34).to_edge(UP, buff=0.3)
        pos = {"s": (-5.8, 0.0), "a": (-3.6, 1.6), "b": (-3.6, -1.6), "t": (-1.4, 0.0)}
        w = {("s", "a"): 1000, ("s", "b"): 1000, ("a", "b"): 1, ("a", "t"): 1000, ("b", "t"): 1000}
        g, nodes, es = draw_graph(pos, list(w), directed=True, weights=w)
        pts = VGroup(
            flush(r"unlucky paths zig-zag through the middle edge: \\ one unit at a time", font_size=21,
                  color=GREY_A),
            label(rf"an unlucky choice: \ {words(d['bad_ff'])} augmentations", font_size=23, color=NO),
            label(rf"shortest paths \ (Edmonds--Karp): \ {d['bad_ek']}", font_size=23, color=YES),
            flush(rf"a random network of {d['big_n']} vertices and {d['big_m']} pipes: \\ flow {d['big_flow']}, \ "
                  rf"{d['big_aug']} augmentations", font_size=20, color=GREY_B),
            flush(r"push--relabel \ (Goldberg and Tarjan, \ 1988) \\ and, \ since 2022, \ almost-linear time \ "
                  r"(chapter 16)", font_size=20, color=HEAD),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.22).to_edge(RIGHT, buff=0.5)
        if pts.width > 6.4:
            pts.scale_to_fit_width(6.4).to_edge(RIGHT, buff=0.5)
        with self.voiceover(
            "An augmenting-path rule affects the amount of work. <bookmark mark='a'/> This network "
            "carries two thousand units, but alternating zig-zag paths through its unit-capacity middle "
            "edge add only one unit each. A backward residual arc cancels previous flow; it is not a new "
            "original pipe. <bookmark mark='b'/> That prescribed unlucky sequence takes two thousand "
            "augmentations. Integer capacities ensure progress in integral units; arbitrary irrational "
            "capacities do not give the same termination guarantee for arbitrary path choices. <bookmark "
            "mark='c'/> Breadth-first augmenting paths take two on this example. <bookmark mark='d'/> The"
            " random sixty-vertex example separately reports its actual distinct directed arcs, not the "
            "number of attempted dictionary writes, and has a checked flow/cut certificate. <bookmark "
            "mark='e'/> The research chapter will distinguish almost-linear theoretical bounds from "
            "practical implementations."
        ) as vo:
            self.play(FadeIn(head), FadeIn(g))
            for mk, p in zip("abcde", pts):
                vo.wait_until(mk)
                self.play(FadeIn(p))
        self.wait(0.3)
        self.clear_scene()
        self.checkpoint(
            [(r"Why does Kruskal's greedy choice work?", r"The cut property: the lightest edge across a cut is safe"),
             (r"Floyd--Warshall's cost?", r"$V^3$")],
            narration="Checkpoint. Why can Kruskal's algorithm take the lightest edges greedily? And what does Floyd-Warshall "
                      "cost?",
            answers_narration="By the cut property: the lightest edge crossing any cut belongs to some minimum spanning tree. "
                              "And V cubed.")
