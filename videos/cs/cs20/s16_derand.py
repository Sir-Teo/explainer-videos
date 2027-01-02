from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

import numpy as np
from scipy.spatial.transform import Rotation, Slerp

from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs20.common import (CTRL, DATA, HEAD, LAM, NO, PART, YES, draw_graph, grid_table, load, mono, words)

CUBE_EDGES = [(a, b) for a in range(8) for b in range(a + 1, 8) if bin(a ^ b).count("1") == 1]
CORNERS = np.array([[(i >> 0) & 1, (i >> 1) & 1, (i >> 2) & 1] for i in range(8)], dtype=float)


class Derand(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.maxcut()
        self.pairwise()
        self.randu()

    def way_in(self):
        with self.voiceover(
            "There's a maze with gold in it, and at every fork you toss a coin. On average, people come out with "
            "fifty pieces. <bookmark mark='a'/> You'd like to be sure of fifty, without any luck. <bookmark "
            "mark='b'/> Suppose that at every fork a sign tells you the average on each side. <bookmark "
            "mark='c'/> Then put the coin away, and always take the better side. You can't do worse than fifty. "
            "Why?"
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(picture("maze + coin > gold_bar"), r"a coin at every fork"),
                B.Panel(picture("!dice > gold_bar"), r"fifty, without luck?"),
                B.Panel(B.row(pix.tree(('50', '40', '60'), lit=(2,))), r"a sign at every fork"),
                B.Panel(picture("!coin > trophy"), r"always take the better side"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(15, r"Removing the coins, \ and where they come from", r"Can we do without randomness?", lit=(1968,), extra=((1968, r"RANDU's planes"),), part=PART, said='Chapter fifteen. Removing the coins, and where they come from.')

    def maxcut(self):
        self.ask(r"The random MAX-CUT argument cuts half the edges. \\ Can the coins be removed?", [r"no",
                 r"yes, by conditional expectations"], 1,
                 say="A random cut gets half the edges, in expectation. Can you get that without randomness?",
                 reveal="Yes: place each vertex on the side that keeps the conditional expectation up.")
        d = load("derand")
        head = label(r"The method of conditional expectations", font_size=34).to_edge(UP, buff=0.35)
        example_edges = [(0,1),(1,2),(2,3),(3,0),(0,2)]
        graph, nodes, edges = draw_graph({0:(-5.3,1.4),1:(-3.6,1.4),2:(-3.6,-0.3),3:(-5.3,-0.3)},
                                         example_edges, r=0.28)
        for vertex, side in enumerate((0,1,0,1)):
            nodes[vertex][0].set_fill(DATA if side==0 else LAM, opacity=0.35)
        for (u,v),edge in edges.items():
            edge.set_color(YES if (u%2)!=(v%2) else GREY_D)
        example = label(r"worked graph: \ 5 edges; \ final cut 4", font_size=19, color=YES).next_to(graph, DOWN, buff=0.2)
        trace = grid_table([r"fixed vertex",r"choose 0",r"choose 1",r"keep"],
                           [["0","2.5","2.5","0"],["1","2","3","1"],
                            ["2","3","3","0"],["3","2","4","1"]],
                           widths=[1.7,1.7,1.7,1.1], row_h=0.36, font_size=19, mono_cols=(),
                           colors=[[GREY_A,DATA,LAM,YES]]*4).move_to(RIGHT*2.4+UP*0.6)
        trace_caption = label(r"conditional expected cut in each branch", font_size=18, color=GREY_A).next_to(trace, UP, buff=0.16)
        lines = VGroup(
            label(r"MAX-CUT: \ maximize crossing edges; \ finding the optimum is NP-hard", font_size=20, color=WHITE),
            MathTex(r"\mathbb E[\mathrm{cut}]=m/2;\qquad\text{unfixed edges contribute }1/2", font_size=28, color=LAM),
            label(r"fix one vertex: \ keep the larger branch value; \ ties may choose either side", font_size=20, color=WHITE),
            MathTex(r"2.5\ \longrightarrow\ 2.5\ \longrightarrow\ 3\ \longrightarrow\ 3\ \longrightarrow\ 4\ge5/2",
                    font_size=31, color=YES),
        ).arrange(DOWN, buff=0.16).move_to(DOWN*1.75)
        res = label(rf"separate measured graph: \ {d['n']} vertices, \ {d['m']} edges; \ random mean {d['rand_mean']:.1f}, "
                    rf"best of 2000: {d['rand_max']}; \ deterministic: {d['cut']}", font_size=18,
                    color=HEAD).to_edge(DOWN, buff=0.35)
        with self.voiceover(
            (
            
            "Can we take the coins away again? Sometimes, quite mechanically. <bookmark mark='a'/> Split the "
            "points of a graph into two teams, so that as many edges as possible run between them. The best split "
            "is hard to find. <bookmark mark='b'/> Toss a coin for each point, and every edge has an even chance "
            "to cross. So on average, half of them do. This small graph has five edges, so that's two and a half. "
            "<bookmark mark='c'/> Now decide the points one by one. For each side, work out the average you'd get "
            "if the rest were still left to coins. Take the better side. <bookmark mark='d'/> The average can't "
            "go down, since the two options average out to where you were. Here we end up with four, and no coin "
            "was tossed. It may not always be the best. <bookmark mark='e'/> On a graph of sixty points, here's "
            "the result next to two thousand random splits."
        )
        ) as vo:
            self.play(FadeIn(head), FadeIn(graph), FadeIn(example), FadeIn(trace), FadeIn(trace_caption))
            for mk, ln in zip("abcd", lines):
                vo.wait_until(mk)
                self.play(FadeIn(ln))
            vo.wait_until("e")
            self.play(FadeIn(res))
        self.wait(0.3)
        self.clear_scene()

    def pairwise(self):
        with self.voiceover(
            (
            "There is a second way. <bookmark mark='a'/> The MAX-CUT argument looks at one edge at a time, which "
            "involves only two vertices' coins. <bookmark mark='b'/> So the coins don't need to be fully "
            "independent, only pairwise independent. <bookmark mark='c'/> Pairwise independent bits are cheap. Pick "
            "k truly random bits s, and give vertex i the parity of the bits of s where i's binary expansion has a "
            "one. <bookmark mark='d'/> Any two of these bits are independent and fair, so k coins become about two "
            "to the k. <bookmark mark='e'/> With only about n possible seeds, we can try every one, "
            'deterministically, and keep the best cut: the expectation guarantees one of them reaches m over two. '
            "<bookmark mark='f'/> Limited independence, small-bias spaces and walks on expander graphs, Part 56, are"
            ' the general tools for stretching a few random bits a long way.'
        )
        ) as vo:
            B.storyboard(self, vo, "abcdef", [
                B.Panel(B.row(*[D.coin(0.5) for _ in range(6)], B.arrow(), *[D.coin(0.5) for _ in range(2)], buff=0.3), r"another way: use fewer coins", HEAD),
                B.Panel(pix.graph({"a": (0, 0), "b": (3.4, 0)}, ["ab"], colors={"a": DATA, "b": NO}, names={"a": "0", "b": "1"}, r=0.85, size=80), r"the argument sees one edge: two coins", WHITE),
                B.Panel(B.row(D.coin(0.9), pix.tick(0.9), D.coin(0.9), buff=0.7), r"so coins need only be independent in pairs", WHITE),
                B.Panel(B.row(pix.over(B.row(label(r"$s$", font_size=64, color=HEAD), pix.bits("101", size=80), buff=0.6), B.row(label(r"$i = 6$", font_size=64, color=DATA), pix.bits("110", size=80), buff=0.6), buff=0.45), B.arrow(), pix.math(r"1 \oplus 0 \oplus 0 = 1", YES, 90), buff=0.7), r"vertex $i$: the parity where both have a one", LAM),
                B.Panel(B.row(pix.math(r"k", DATA, 170), B.arrow(), pix.math(r"2^k - 1", YES, 170), buff=0.9), r"a few real coins make many", YES),
                B.Panel(B.row(B.many(lambda k: pix.box("", HEAD if k == 11 else GREY_D, 10, w=0.6, h=0.45), 24, 8, 0.12), B.arrow(), pix.math(r"\ge \tfrac{m}{2}", HEAD, 130), buff=0.8), r"so few seeds that you can try them all", HEAD),
                B.Panel(B.row(pix.bits("10", size=90), B.arrow(), pix.bits("1101000110", size=70), buff=0.7), r"stretching randomness: Part 56", GREY_A),
            ])
        self.clear_scene()

    def randu(self):
        d = load("derand")
        pts = np.array(d["randu"][:2500]) - 0.5
        n = np.array([9.0, -6.0, 1.0])
        n /= np.linalg.norm(n)
        r0 = Rotation.from_euler("xyz", [-60, 0, 30], degrees=True)
        # the final view looks along a direction inside the planes: put the planes' normal along the screen's x-axis
        u = n
        v = np.cross(n, [0, 0, 1.0])
        v /= np.linalg.norm(v)
        w = np.cross(u, v)
        r1 = Rotation.from_matrix(np.array([u, v, w]))
        slerp = Slerp([0, 1], Rotation.concatenate([r0, r1]))
        mats = slerp(np.linspace(0, 1, 241)).as_matrix()          # plain arrays: the updaters stay hashable
        t = ValueTracker(0.0)
        S = 3.4
        center = np.array([-2.6, -0.4, 0])

        def proj(P):
            R = mats[int(round(min(max(t.get_value(), 0.0), 1.0) * 240))]
            Q = P @ R.T
            return Q[:, :2] * S

        dots = VGroup(*[Dot(radius=0.018, color=HEAD) for _ in range(len(pts))])

        def upd(g):
            q = proj(pts)
            for dt, (x, y) in zip(g, q):
                dt.move_to(center + np.array([x, y, 0]))
        dots.add_updater(upd)
        upd(dots)
        cube = VGroup(*[Line(ORIGIN, RIGHT, stroke_width=1.2, color=GREY_C) for _ in CUBE_EDGES])

        def cupd(g):
            q = proj(CORNERS - 0.5)
            for ln, (a, b) in zip(g, CUBE_EDGES):
                ln.put_start_and_end_on(center + np.array([*q[a], 0]), center + np.array([*q[b], 0]))
        cube.add_updater(cupd)
        cupd(cube)
        head = label(r"Where do the coins come from?", font_size=34).to_edge(UP, buff=0.3)
        side = VGroup(
            label(r"RANDU, \ IBM's generator from the 1960s:", font_size=21, color=WHITE),
            MathTex(r"x_{k+1} = 65539\, x_k \bmod 2^{31}", font_size=32, color=LAM),
            label(r"triples $(x_k, x_{k+1}, x_{k+2})$, \ plotted in a cube", font_size=20, color=GREY_A),
            MathTex(r"65539 = 2^{16} + 3: \quad x_{k+2} = 6x_{k+1} - 9x_k \pmod{2^{31}}", font_size=28, color=HEAD),
            MathTex(r"9u - 6v + w \in \mathbb{Z}", font_size=32, color=YES),
            label(rf"every triple lies on one of {len(d['planes'])} planes", font_size=22, color=NO),
        ).arrange(DOWN, buff=0.28)
        if side.width > 5.6:
            side.width = 5.6
        side.to_edge(RIGHT, buff=0.4)
        with self.voiceover(
            (
            (
            f'The probabilistic guarantees use ideal randomness, with limited independence sufficient for some '
            f"arguments. Our reproducible experiments use seeded generators. <bookmark mark='a'/> In the 1960s and "
            f"70s, many scientific programs used IBM's RANDU: multiply by sixty-five thousand five hundred and "
            f"thirty-nine, modulo two to the thirty-one. <bookmark mark='b'/> Here are two and a half thousand "
            f"consecutive triples of its outputs, plotted as points in a cube. They look random. <bookmark mark='c'/>"
            f' Now turn the cube slowly. A projection can hide structure: watch how a cloud of points collapses into '
            f"evenly spaced sheets as the viewpoint changes. <bookmark mark='d'/> The multiplier is two to the "
            f'sixteen plus three, and squaring it shows that each output is six times the previous one minus nine '
            f"times the one before, modulo two to the thirty-one. <bookmark mark='e'/> So nine u minus six v plus w "
            f'is always a whole number, and every point lies on one of just '
            f"{len(d['planes'])}"
            f' planes. Any simulation that sampled points in space with RANDU was sampling fifteen sheets. Donald '
            f'Knuth called it truly horrible.'
        )
        )
        ) as vo:
            self.play(FadeIn(head), FadeIn(side[0]), FadeIn(side[1]), FadeIn(cube), FadeIn(dots))
            vo.wait_until("a")
            vo.wait_until("b")
            self.play(FadeIn(side[2]))
            vo.wait_until("c")
            self.play(t.animate.set_value(1.0), run_time=min(7.0, max(0.3, vo.until("d", minimum=0)-0.2)), rate_func=smooth)
            vo.wait_until("d")
            self.play(FadeIn(side[3]))
            vo.wait_until("e")
            self.play(FadeIn(side[4]), FadeIn(side[5]))
        dots.clear_updaters()
        cube.clear_updaters()
        self.wait(0.3)
        self.clear_scene()
