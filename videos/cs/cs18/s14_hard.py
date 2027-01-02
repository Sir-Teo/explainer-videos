from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

import math

import numpy as np

from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs18.common import (BG, CODE, COST, CTRL, DATA, FUNC, HEAD, LAM, NO, PART, YES, grid_table, load,
                                   mono, words)


class Hard(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.icosian()
        self.contrast()
        self.measured()

    def way_in(self):
        with self.voiceover(
            "A street sweeper has to drive down every street once. A courier has to call at every house once, and "
            "wants the shortest round. <bookmark mark='a'/> The two jobs sound nearly the same. <bookmark "
            "mark='b'/> For the sweeper, you can work out a route as fast as you can read the map. <bookmark "
            "mark='c'/> For the courier, nobody knows a method that's always quick. Why is one so much harder?"
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(picture("bin_lorry vs van"), r"every street, or every house?"),
                B.Panel(B.row(D.bin_lorry(2.0), B.say_(r'='), D.van(2.0), B.say_(r'?', '#FFD166', 130), buff=0.6), r"they sound the same"),
                B.Panel(picture("bin_lorry > seal"), r"this one is easy"),
                B.Panel(picture("van > maze > ?"), r"no quick way is known"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(13, r"Easy and hard", r"Why is visiting every vertex so much harder than every edge?", lit=(1857,), extra=((1857, r"Hamilton's icosian game"), (1962, r"Held and Karp")), part=PART, said="Chapter thirteen. Easy and hard.")

    def icosian(self):
        d = load("hard")
        head = label(r"Hamilton's icosian game \ (1857)", font_size=34).to_edge(UP, buff=0.3)
        c0 = np.array([-3.3, -0.4, 0])
        pos = {}
        for i in range(5):
            a = np.deg2rad(90 + 72 * i)
            pos[i] = c0 + 2.7 * np.array([np.cos(a), np.sin(a), 0])
            pos[15 + i] = c0 + 0.95 * np.array([np.cos(a + np.deg2rad(36)), np.sin(a + np.deg2rad(36)), 0])
        for j in range(10):
            a = np.deg2rad(90 + 36 * j)
            pos[5 + j] = c0 + 1.85 * np.array([np.cos(a), np.sin(a), 0])
        edges = VGroup(*[Line(pos[a], pos[b], color=GREY_C, stroke_width=2) for a, b in d["dodeca_edges"]])
        dots = VGroup(*[Dot(pos[v], radius=0.1, color=DATA) for v in range(20)])
        cyc = d["dodeca_cycle"]
        tour = VGroup(*[Line(pos[cyc[i]], pos[cyc[(i + 1) % 20]], color=HEAD, stroke_width=6) for i in range(20)])
        start = Circle(radius=0.2, color=YES, stroke_width=3).move_to(pos[cyc[0]])
        side = VGroup(
            flush(r"the twenty corners of a dodecahedron, \\ drawn flat", font_size=21, color=GREY_A),
            flush(r"the puzzle: \ travel along the edges \\ through every corner exactly once, \\ and return",
                  font_size=21, color=GREY_A),
            flush(f"backtracking finds all {d['dodeca_cycles']} such cycles \\\\ with reverse orientations and starting positions identified", font_size=21,
                  color=HEAD),
            flush(r"twenty vertices are easy; \\ the trouble is how the search grows with $n$", font_size=21,
                  color=NO),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.4).to_edge(RIGHT, buff=0.4)
        if side.width > 5.6:
            side.scale_to_fit_width(5.6).to_edge(RIGHT, buff=0.4)
        with self.voiceover(
            "Hamilton's 1857 puzzle asks for a cycle through every corner of a dodecahedron. <bookmark "
            "mark='a'/> The flattened drawing has twenty vertices, thirty edges and degree three "
            "everywhere; the producer checks these counts. <bookmark mark='b'/> Visit each vertex once "
            "and return to the start. <bookmark mark='c'/> A complete backtracking enumeration finds "
            "thirty distinct undirected cycles, treating reverse orientations and different starting "
            "positions as the same cycle. One checked solution is highlighted. <bookmark mark='d'/> "
            "Success on twenty vertices is not a polynomial-time guarantee. The general decision problem "
            "is NP-complete; whether it has a polynomial algorithm is part of P versus NP, not something "
            "this small experiment resolves."
        ) as vo:
            self.play(FadeIn(head), Create(edges), FadeIn(dots))
            vo.wait_until("a")
            self.play(FadeIn(side[0]))
            vo.wait_until("b")
            self.play(FadeIn(side[1]), Create(start))
            vo.wait_until("c")
            self.play(LaggedStart(*[Create(t) for t in tour], lag_ratio=0.6), run_time=4.0)
            self.play(FadeIn(side[2]))
            vo.wait_until("d")
            self.play(FadeIn(side[3]))
        self.wait(0.3)
        self.clear_scene()

    def contrast(self):
        self.ask(r"Euler circuit, or Hamiltonian cycle: \\ which is easy to decide?", [r"the Euler circuit",
                 r"the Hamiltonian cycle", r"both"], 0,
                 say="Every edge once, or every vertex once. Which question is easy?",
                 reveal="Every edge once: count degrees. Every vertex once is NP-complete.")
        with self.voiceover(
            
            "So put the two side by side. <bookmark mark='a'/> Every edge once: check that each corner has an "
            "even number of edges, and build the route as you go. Our program's time grows with the size of the "
            "map, and no faster. <bookmark mark='b'/> Every corner once: this is NP-complete. No method is known "
            "that's fast on every map, though some do better than trying everything. <bookmark mark='c'/> And the "
            "shortest such round trip is the travelling salesman problem. The method we run is from 1962. It "
            "works through every set of cities, and there are two to the n of those."
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(pix.ring(4, chords=[], hot=[(0, 1), (1, 2), (2, 3), (3, 0)]), r"every road, or every town?"),
                B.Panel(B.pair(pix.ring(5, hot=[(0, 1), (1, 2), (2, 3), (3, 4), (4, 0)]), B.say_(r"$V + E$", "#FF7A7A"), h=2.6, w=3.6, buff=0.7), r"every edge once: easy"),
                B.Panel(B.pair(pix.ring(5, chords=[(0, 2), (1, 3), (2, 4)], lit=(0, 1, 2, 3, 4)), B.pic("hourglass"), h=2.6, w=3.6, buff=0.7), r"every vertex once: NP-complete"),
                B.Panel(B.pair(pix.ring(5, chords=[(0, 2), (1, 3), (2, 4), (3, 0), (4, 1)]), pix.math("2^n n^2"), h=2.6, w=3.6, buff=0.7), r"the shortest round trip"),
            ])
        self.clear_scene()

    def measured(self):
        d = load("hard")
        head = label(r"Timed on this machine", font_size=34).to_edge(UP, buff=0.3)
        def big(v):
            if v < 1e6:
                return f"{v:,.0f}"
            e = int(math.floor(math.log10(v)))
            return rf"${v / 10 ** e:.1f} \times 10^{{{e}}}$"
        rows = []
        for r in d["rows"]:
            rows.append([str(r["n"]), f"{r['held_karp_s'] * 1000:.1f} ms" if r["held_karp_s"] < 1 else
                         f"{r['held_karp_s']:.2f} s", big(r["brute"])])
        tab = grid_table([r"cities", r"Held--Karp, \ Python", r"tours to try by brute force"], rows,
                         widths=[1.6, 3.0, 3.8], row_h=0.44, font_size=20, colors=[[WHITE, LAM, NO]] * len(rows),
                         mono_cols=(0,)).next_to(head, DOWN, buff=0.45)
        last = d["rows"][-1]
        ratios = [b["held_karp_s"] / a["held_karp_s"] for a, b in zip(d["rows"], d["rows"][1:]) if a["n"] >= 10]
        lo, hi = min(ratios), max(ratios)
        side = VGroup(
            label(rf"each two more cities: \ {lo:.0f} to {hi:.0f}$\times$ slower", font_size=21, color=GREY_A),
            label(rf"illustrative $2^n n^2$ extrapolation only: \\ 50 cities, {last['held_karp_s'] * 2 ** (50 - last['n']) * (50 / last['n']) ** 2 / 31500000.0:,.0f} years; not executed \\ exponential state-space model, not a wall-time prediction", font_size=21, color=NO),
            label(rf"meanwhile an Euler circuit of {words(d['euler_edges'])} edges: \ {d['euler_s']:.2f} s", font_size=21,
                  color=YES),
            label(r"practical TSP solvers \ (Concorde) \ solve thousands of cities exactly, \ by cutting planes "
                  r"and branch-and-bound \ (Part 23)", font_size=19, color=GREY_B),
        ).arrange(DOWN, buff=0.16).to_edge(DOWN, buff=0.3)
        with self.voiceover(
            
            "How bad does it get? <bookmark mark='a'/> Here are the travelling-salesman times on this machine. "
            "Every answer was checked a second way. <bookmark mark='b'/> Add two cities, and it takes several "
            "times as long. Stretch that to fifty cities, and you get this. It's only an illustration, and you'd "
            "run out of memory long before. <bookmark mark='c'/> Meanwhile, the easy problem deals with a hundred "
            "and eighty thousand edges in well under a minute. <bookmark mark='d'/> Even so, good programs solve "
            "many large tours exactly, by being clever about what they can skip. They just can't promise to be "
            "fast every time."
        ) as vo:
            self.play(FadeIn(head), FadeIn(tab))
            vo.wait_until("a")
            self.play(FadeIn(side[0]))
            for mk, p in zip("bcd", side[1:]):
                vo.wait_until(mk)
                self.play(FadeIn(p))
        self.wait(0.3)
        self.clear_scene()
