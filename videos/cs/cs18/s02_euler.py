from __future__ import annotations

import numpy as np

from explainer import storyboard as B
from explainer.boards import picture
from explainer.industry import draw as D
from explainer.cs import pics as pix
from explainer.cs import *  # noqa: F403
from videos.cs.cs18.common import (BG, CODE, COST, CTRL, DATA, FUNC, HEAD, LAM, NO, PART, YES, draw_graph, grid_table,
                                   load, mono, words)


class Euler(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.theorem()
        self.hierholzer()
        self.representation()

    def way_in(self):
        with self.voiceover(
            "Draw this house without lifting your pencil, and without going over a line twice. <bookmark "
            "mark='a'/> Start at a bottom corner, and you can do it. <bookmark mark='b'/> Start at the tip of the "
            "roof, and you'll get stuck every time. <bookmark mark='c'/> It has nothing to do with skill. One "
            "look at the corners tells you, before you draw anything."
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(pix.graph({'a': (-1.0, -1.2), 'b': (1.0, -1.2), 'c': (1.0, 0.5), 'd': (-1.0, 0.5), 'e': (0, 1.6)}, ['ab', 'bc', 'cd', 'ad', 'ac', 'bd', 'ce', 'de'], lit=(), r=0.22, names={k: '' for k in 'abcde'}), r"every line once, in one go"),
                B.Panel(pix.graph({'a': (-1.0, -1.2), 'b': (1.0, -1.2), 'c': (1.0, 0.5), 'd': (-1.0, 0.5), 'e': (0, 1.6)}, ['ab', 'bc', 'cd', 'ad', 'ac', 'bd', 'ce', 'de'], lit=('a', 'b'), r=0.22, names={k: '' for k in 'abcde'}), r"start here, and it works"),
                B.Panel(pix.graph({'a': (-1.0, -1.2), 'b': (1.0, -1.2), 'c': (1.0, 0.5), 'd': (-1.0, 0.5), 'e': (0, 1.6)}, ['ab', 'bc', 'cd', 'ad', 'ac', 'bd', 'ce', 'de'], lit=('e',), r=0.22, names={k: '' for k in 'abcde'}), r"start here, and you get stuck"),
                B.Panel(B.row(D.magnifier(1.2), pix.graph({'a': (-1.0, -1.2), 'b': (1.0, -1.2), 'c': (1.0, 0.5), 'd': (-1.0, 0.5), 'e': (0, 1.6)}, ['ab', 'bc', 'cd', 'ad', 'ac', 'bd', 'ce', 'de'], lit=('a', 'b', 'c', 'd', 'e'), r=0.22, names={k: '' for k in 'abcde'}), buff=0.8), r"the corners already know"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(1, r"Euler's bridges, \ and how to store a graph", r"When can you use every edge once?", lit=(1736,), extra=((1736, r"Euler: \ the seven bridges"),
                                                (1873, r"Hierholzer: \ the construction")), part=PART, said="Chapter one. Euler's bridges, and how to store a graph.")

    def theorem(self):
        self.ask(r"A connected graph has an Euler circuit exactly when...", [r"every vertex has even degree",
                 r"at most two vertices have odd degree", r"no vertex has degree one"], 0,
                 say="When does a connected graph have a circuit that uses every edge exactly once and returns home?",
                 reveal="Exactly when every vertex has even degree: every visit needs a way in and a way out.")
        d = load("euler")
        head = label(r"Euler's theorem", font_size=34).to_edge(UP, buff=0.3)
        g, nodes, es = draw_graph({"N": (-3.6, 1.6), "K": (-5.2, 0.0), "E": (-2.0, 0.0), "S": (-3.6, -1.6)},
                                  [("N", "K"), ("N", "K"), ("S", "K"), ("S", "K"), ("K", "E"), ("N", "E"), ("S", "E")],
                                  color=HEAD, r=0.3)
        # draw the doubled edges as arcs so both are visible
        arcs = VGroup()
        for (a, b), bend in ((("N", "K"), 0.35), (("S", "K"), -0.35)):
            pa, pb = nodes[a].get_center(), nodes[b].get_center()
            arcs.add(ArcBetweenPoints(pa, pb, angle=bend, color=GREY_B, stroke_width=2))
        deg = {"N": 3, "K": 5, "E": 3, "S": 3}
        dl = VGroup(*[mono(str(deg[k]), 18, NO).next_to(nodes[k], UR, buff=0.02) for k in nodes])
        pts = VGroup(
            label(r"a walk enters and leaves each vertex it passes through: \ two edges per visit", font_size=22,
                  color=GREY_A),
            label(r"so a closed walk using every edge once needs \textbf{every degree even}", font_size=22,
                  color=YES),
            label(r"an open trail has exactly two odd endpoints; \ all edge-bearing vertices must connect", font_size=22, color=GREY_A),
            label(r"K\"onigsberg's degrees are 5, \ 3, \ 3, \ 3: \ four odd vertices, \ no walk", font_size=22,
                  color=NO),
            label(r"and the converse holds too: \ connected and all even \ $\Rightarrow$ \ a circuit exists",
                  font_size=22, color=HEAD),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.24).to_edge(RIGHT, buff=0.5)
        if pts.width > 7.2:
            pts.scale_to_fit_width(7.2).to_edge(RIGHT, buff=0.5)
        with self.voiceover(
            
            "Euler counted the ways in and the ways out. <bookmark mark='a'/> Every time you pass through a "
            "place, you use up two bridges: one to arrive, and one to leave. <bookmark mark='b'/> So if you want "
            "to end where you began, every place needs an even number of bridges. <bookmark mark='c'/> If you may "
            "end somewhere else, then exactly two places can be odd: where you start, and where you stop. And of "
            "course the bridges must all hang together. <bookmark mark='d'/> Königsberg has five, three, three "
            "and three. Four odd places, so the walk is impossible. <bookmark mark='e'/> It works the other way "
            "too. If everything is connected and every number is even, there is always a round trip. Hierholzer's "
            "method, published in 1873, finds it."
        ) as vo:
            self.play(FadeIn(head), *[FadeIn(n) for n in nodes.values()], *[Create(es[k]) for k in
                                                                           (("K", "E"), ("N", "E"), ("S", "E"))],
                      Create(arcs), Create(es[("N", "K")]), Create(es[("S", "K")]))
            vo.wait_until("a")
            self.play(FadeIn(pts[0]))
            vo.wait_until("b")
            self.play(FadeIn(pts[1]))
            vo.wait_until("c")
            self.play(FadeIn(pts[2]))
            vo.wait_until("d")
            self.play(FadeIn(dl), FadeIn(pts[3]))
            vo.wait_until("e")
            self.play(FadeIn(pts[4]))
        self.wait(0.3)
        self.clear_scene()

    def hierholzer(self):
        d = load("euler")
        head = label(r"Hierholzer's construction \ (1873)", font_size=34).to_edge(UP, buff=0.3)
        pos = {0: (0, 1.4), 1: (-2.4, 0.6), 2: (-2.4, -1.4), 3: (0, -2.2), 4: (2.4, -0.4), 5: (1.2, 0.2)}
        g = d["graph"]
        edges = sorted({tuple(sorted((int(u), v))) for u in g for v in g[u]})
        gr, nodes, es = draw_graph(pos, edges, color=DATA)
        gr.shift(LEFT * 2.2)
        circ = d["circuit"]
        steps = VGroup(
            flush(r"walk from a vertex with an edge, \ never reusing an edge, \\ until you are stuck: \\ with even degrees "
                  r"you are stuck only at the start", font_size=22, color=GREY_A),
            flush(r"if edges remain, \ start a detour \\ from a vertex on the circuit, \ and splice it in",
                  font_size=22, color=GREY_A),
            label(r"paired edge identifiers; \ expected $O(V+E)$ including validation", font_size=24, color=YES),
            label(rf"here: \ {r' $\to$ '.join(str(c) for c in circ)}", font_size=22, color=HEAD),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.4).to_edge(RIGHT, buff=0.5)
        if steps.width > 6.0:
            steps.scale_to_fit_width(6.0).to_edge(RIGHT, buff=0.4)
        with self.voiceover(
            "The proof becomes a stack algorithm. <bookmark mark='a'/> Start at a vertex with an edge and"
            " follow unused edges. At a vertex other than the start, entering consumes one of an even "
            "number, so an unused exit remains whenever the walk would otherwise stop. The walk closes at"
            " its start. <bookmark mark='b'/> If edges remain, connectivity gives a detour from a vertex "
            "already on the circuit; splice that closed detour into it. <bookmark mark='c'/> Our "
            "implementation pairs edge incidences with identifiers and skips used identifiers. It handles"
            " each incidence a constant number of times, including validation: expected order V plus E "
            "with hash tables, rather than repeatedly removing from the middle of a list. <bookmark "
            "mark='d'/> The highlighted edges show the checked circuit on this graph."
        ) as vo:
            self.play(FadeIn(head), FadeIn(gr))
            vo.wait_until("a")
            self.play(FadeIn(steps[0]))
            vo.wait_until("b")
            self.play(FadeIn(steps[1]))
            vo.wait_until("c")
            self.play(FadeIn(steps[2]))
            vo.wait_until("d")
            self.play(FadeIn(steps[3]))
            for a, b in zip(circ, circ[1:]):
                key = (a, b) if (a, b) in es else (b, a)
                self.play(es[key].animate.set_color(YES).set_stroke(width=5), run_time=0.35)
        self.wait(0.3)
        self.clear_scene()

    def representation(self):
        d = load("representation")
        head = label(r"Graph storage: models and actual allocations", font_size=34).to_edge(UP, buff=0.3)
        rows = [[words(r['n']), words(r['m']), f"{r['list_bytes']/1e6:.2f}", f"{r['matrix_bytes']/1e6:.2f}",
                 f"{r['actual_list_bytes']/1e6:.2f}", f"{r['matrix_array_bytes']/1e6:.2f}"] for r in d['rows']]
        tab = grid_table([r"vertices", r"edges", r"ideal lists", r"packed bits", r"Python lists", r"NumPy bool"],
                         rows, widths=[1.4,1.8,2.0,2.0,2.2,2.2], row_h=.47, font_size=20,
                         colors=[[WHITE,WHITE,YES,LAM,DATA,HEAD]]*3).next_to(head, DOWN, buff=.4)
        memory = label(r"MB; ideal models exclude object overhead; NumPy bool uses one byte per cell",
                       font_size=20, color=GREY_A).next_to(tab, DOWN, buff=.2)
        times = grid_table([r"vertices",r"Python entry visits",r"NumPy full-row counts",r"checked entries"],
                           [[words(r['n']),f"{r['list_s']*1000:.2f} ms",f"{r['matrix_s']*1000:.2f} ms",words(r['visited'])]
                            for r in d['rows']], widths=[1.8,3.0,3.4,2.5], row_h=.45, font_size=20,
                           colors=[[WHITE,DATA,HEAD,YES]]*3).move_to(DOWN * .9)
        protocol = label(r"minimum of three complete scans; same graph; both counts equal $2E$",
                         font_size=20,color=YES).next_to(times,DOWN,buff=.2)
        scope = label(r"different execution paths; packed-bit scan and cache-level causes are unmeasured",
                      font_size=20,color=GREY_A).to_edge(DOWN,buff=.35)
        with self.voiceover(
            "How do you store a graph? <bookmark mark='a'/> You can give every vertex a list of its neighbours. "
            "That takes room for each vertex and each edge, and no more. <bookmark mark='b'/> Or you can draw a "
            "big table, with a box for every pair. At best a box is one bit. NumPy spends a whole byte on it. "
            "<bookmark mark='c'/> Then we timed both, reading the whole graph. Python goes through the lists one "
            "entry at a time, and NumPy counts whole rows. Both must find every edge twice. <bookmark mark='d'/> "
            "When the graph is dense, the table wins here. When it's sparse, most of the table is empty.") as vo:
            self.play(FadeIn(head),FadeIn(tab),FadeIn(memory))
            vo.wait_until('a')
            self.play(Indicate(VGroup(*[row[2] for row in tab.cells]),color=YES),run_time=.7)
            vo.wait_until('b')
            self.play(Indicate(VGroup(*[row[3] for row in tab.cells],*[row[5] for row in tab.cells]),color=HEAD),run_time=.7)
            vo.wait_until('c')
            self.play(FadeIn(times),FadeIn(protocol))
            vo.wait_until('d')
            self.play(FadeIn(scope))
        self.wait(.3)
        self.clear_scene()
