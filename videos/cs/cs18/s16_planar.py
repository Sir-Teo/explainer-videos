from __future__ import annotations

import numpy as np

from explainer import storyboard as B
from explainer.boards import picture
from explainer.cs import pics as pix
from explainer.cs import *  # noqa: F403
from videos.cs.cs18.common import (BG, CODE, COST, CTRL, DATA, FUNC, HEAD, LAM, NO, PART, YES, draw_graph, load,
                                   mono, words)


class Planar(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.formula()
        self.colours()
        self.five()
        self.mapview()

    def way_in(self):
        with self.voiceover(
            "Three houses each need water, gas and electricity. Draw the nine pipes on paper, and don't let any "
            "two cross. <bookmark mark='a'/> Eight of them fit. The ninth never does. <bookmark mark='b'/> It "
            "isn't you: it can't be done. <bookmark mark='c'/> A flat sheet of paper has laws of its own. One of "
            "them says how many colours a map can ever need."
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(picture("house*3 > tap + flame + plug"), r"nine pipes, and no crossing"),
                B.Panel(B.row(B.say_(r'8', '#4CD98A', 200), B.say_(r'9', '#FF7A7A', 200), buff=1.6), r"eight fit, the ninth never does"),
                B.Panel(picture("!quill"), r"nobody can draw it"),
                B.Panel(pix.graph({'a': (0, 0), 'b': (2.4, 0), 'c': (1.2, 2.0), 'd': (1.2, 0.72)}, ['ab', 'bc', 'ac', 'ad', 'bd', 'cd'], names={k: '' for k in 'abcd'}, colors={'a': '#FF7A7A', 'b': '#4CD98A', 'c': '#F6C453', 'd': '#5BA8FF'}), r"how many colours does a map need?"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(15, r"Planar graphs and four colours", r"How many colours does a map need?", lit=(1976,), extra=((1852, r"Guthrie's question"), (1976, r"Appel and Haken"),
                                   (2005, r"Gonthier: \ checked in Coq")), part=PART, said="Chapter fifteen. Planar graphs and four colours.")

    def formula(self):
        d = load("planar")
        head = label(r"Euler's formula", font_size=34).to_edge(UP, buff=0.3)
        cube = {0: (-5.0, 1.4), 1: (-2.6, 1.4), 2: (-2.6, -1.0), 3: (-5.0, -1.0), 4: (-4.2, 0.6), 5: (-3.4, 0.6),
                6: (-3.4, -0.2), 7: (-4.2, -0.2)}
        edges = [(0, 1), (1, 2), (2, 3), (3, 0), (4, 5), (5, 6), (6, 7), (7, 4), (0, 4), (1, 5), (2, 6), (3, 7)]
        g, nodes, es = draw_graph(cube, edges, r=0.16, font=12)
        f = MathTex(r"V - E + F = 2", font_size=44, color=YES).to_edge(RIGHT, buff=1.2).shift(UP * 1.4)
        steps = VGroup(
            flush(r"a cube drawn flat: \ $8 - 12 + 6 = 2$ \\ (the outside is a face)", font_size=21, color=GREY_A),
            label(rf"our triangulated map: \ {d['V']} $-$ {d['E']} $+$ {d['F']} $=$ {d['euler']}", font_size=21,
                  color=GREY_A),
            flush("simple planar graph, \\ $V\\ge3$: \\ every face boundary has at least 3 incidences, \\\\ every edge borders 2 faces: \\ $E \\le 3V - 6$", font_size=21,
                  color=HEAD),
            flush(r"so a planar graph is sparse, \\ and has a vertex of degree at most 5", font_size=21, color=YES),
            flush(r"$K_5$ has $10 > 3 \cdot 5 - 6$ edges: \\ it cannot be drawn without crossings", font_size=21,
                  color=NO),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.3).next_to(f, DOWN, buff=0.45).to_edge(RIGHT, buff=0.4)
        if steps.width > 6.6:
            steps.scale_to_fit_width(6.6).to_edge(RIGHT, buff=0.4)
        with self.voiceover(
            
            "A graph you can draw without crossings is called planar. <bookmark mark='a'/> Count its corners, "
            "take away its edges, add its faces, and the answer is always two, if it's all in one piece. The "
            "outside counts as a face. A cube gives eight minus twelve plus six. <bookmark mark='b'/> Our map of "
            "triangles obeys it too. <bookmark mark='c'/> Every face needs at least three edges, and every edge "
            "has two sides. So there can't be many edges: at most three V minus six. <bookmark mark='d'/> That "
            "means some corner has five neighbours or fewer. Remember that one. <bookmark mark='e'/> And five "
            "points, all joined to each other, have too many edges. Nobody will ever draw that without a "
            "crossing."
        ) as vo:
            self.play(FadeIn(head), FadeIn(g), FadeIn(f))
            for mk, s in zip("abcde", steps):
                vo.wait_until(mk)
                self.play(FadeIn(s))
        self.wait(0.3)
        self.clear_scene()

    def colours(self):
        self.ask(r"How many colours suffice for any map?", [r"3", r"4", r"5"], 1,
                 say="How many colours are enough for every map, if neighbouring regions must differ?",
                 reveal="Four, proved with a computer in 1976. Five has a proof on one page.")
        head = label(r"Four colours suffice", font_size=34).to_edge(UP, buff=0.3)
        steps = VGroup(
            label(r"1852: \ Francis Guthrie colours the counties of England with four colours, \\ and asks if that "
                  r"always works", font_size=21, color=GREY_A),
            label(r"five colours: \ Heawood \ (1890), \ from the vertex of degree $\le 5$ \ (next)", font_size=21,
                  color=GREY_A),
            label(r"four: \ Appel and Haken \ (1976), \ 1,936 configurations checked by computer: \\ the first major "
                  r"proof that needed one", font_size=21, color=HEAD),
            label("Gonthier \\ (2005): \\ a formal four-colour proof checked in Coq \\ (Part 54)", font_size=21,
                  color=YES),
        ).arrange(DOWN, buff=0.3).next_to(head, DOWN, buff=0.5)
        pal = [DATA, YES, NO, LAM]
        c4 = DOWN * 2.15
        regions = VGroup(*[AnnularSector(inner_radius=0.55, outer_radius=1.25, angle=2 * PI / 3, start_angle=PI / 2 +
                                         k * 2 * PI / 3, color=pal[k], fill_opacity=0.55, stroke_color=WHITE,
                                         stroke_width=2).move_arc_center_to(c4) for k in range(3)],
                         Circle(radius=0.55, color=pal[3], fill_opacity=0.55, stroke_color=WHITE,
                                stroke_width=2).move_to(c4))
        rcap = label(r"four regions that all touch each other: \\ four colours are sometimes necessary",
                     font_size=19, color=GREY_B).next_to(regions, RIGHT, buff=0.5)
        with self.voiceover(
            
            "Colour a map so that countries with a common border are different. <bookmark mark='a'/> In 1852 "
            "Francis Guthrie, colouring the counties of England, asked whether four colours are always enough. "
            "<bookmark mark='b'/> Five colours are. That has a short proof, and it's next. <bookmark mark='c'/> "
            "Four took until 1976. Kenneth Appel and Wolfgang Haken cut the question down to a long but finite "
            "list of cases, and had a computer check them. <bookmark mark='d'/> Not everybody trusted that, so "
            "later Georges Gonthier had a computer check the whole argument, step by step."
        ) as vo:
            self.play(FadeIn(head), FadeIn(regions), FadeIn(rcap))
            for mk, s in zip("abcd", steps):
                vo.wait_until(mk)
                self.play(FadeIn(s))
        self.wait(0.3)
        self.clear_scene()

    def five(self):
        head = label(r"Why five colours always suffice", font_size=34).to_edge(UP, buff=0.3)
        pal = [DATA, YES, NO, LAM, HEAD]
        c0 = np.array([-3.6, -0.5, 0])

        def disc(p, k, r=0.26):
            return VGroup(Circle(radius=r, color=pal[k - 1], fill_color=pal[k - 1], fill_opacity=0.55,
                                 stroke_width=2).move_to(p), mono(str(k), 18, WHITE).move_to(p))

        def at(deg, rad):
            a = np.deg2rad(deg)
            return c0 + rad * np.array([np.cos(a), np.sin(a), 0])
        npos = [at(90 + 72 * k, 1.6) for k in range(5)]
        spokes = VGroup(*[Line(c0, p, color=GREY_B, stroke_width=2) for p in npos])
        ring = VGroup(*[Line(npos[k], npos[(k + 1) % 5], color=GREY_D, stroke_width=1.5) for k in range(5)])
        ns = VGroup(*[disc(p, k + 1) for k, p in enumerate(npos)])
        nl = VGroup(*[label(rf"$n_{k + 1}$", font_size=18, color=GREY_B).move_to(c0 + (p - c0) * 1.32)
                      for k, p in enumerate(npos)])
        v = VGroup(Circle(radius=0.26, color=WHITE, stroke_width=3, fill_color=BG, fill_opacity=1).move_to(c0),
                   MathTex(r"v", font_size=30).move_to(c0))
        # a chain of colours 1 and 3 from n1 round the left to n3
        cp = [at(130, 2.75), at(180, 2.95)]
        chain_nodes = VGroup(disc(cp[0], 3, 0.22), disc(cp[1], 1, 0.22))
        path = [npos[0], cp[0], cp[1], npos[2]]
        chain = VGroup(*[Line(a, b, color=WHITE, stroke_width=4) for a, b in zip(path, path[1:])])
        loop = Polygon(c0, *path, color=YES, stroke_width=0, fill_color=YES, fill_opacity=0.12)
        steps = VGroup(
            flush(r"every planar graph has a vertex $v$ of degree $\le 5$: \\ remove it, \ colour the rest by "
                  r"induction", font_size=20, color=GREY_A),
            flush(r"if $v$'s neighbours use at most 4 colours, \\ $v$ takes the fifth", font_size=20, color=GREY_A),
            flush(r"otherwise look at a \textbf{Kempe chain}: \\ the vertices of colours 1 and 3 reachable from $n_1$; "
                  r"\\ if it misses $n_3$, \ swap 1 and 3 in it", font_size=20, color=GREY_A),
            flush(r"if it reaches $n_3$, \ it closes a loop through $v$ \\ that separates $n_2$ from $n_4$: \\ so the "
                  r"2--4 chain from $n_2$ misses $n_4$, \ and we swap that one", font_size=20, color=HEAD),
            label(r"either way a colour is freed for $v$", font_size=21, color=YES),
            flush(r"Kempe \ (1879) \ claimed this proves four; \\ Heawood \ (1890) \ found the gap, \ and it stayed "
                  r"open for 86 years", font_size=19, color=NO),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.3).to_edge(RIGHT, buff=0.35)
        if steps.width > 6.6:
            steps.scale_to_fit_width(6.6).to_edge(RIGHT, buff=0.35)
        with self.voiceover(
            
            "Here's why five are enough. <bookmark mark='a'/> Take a place v with at most five neighbours, and "
            "remove it. Suppose we can colour the smaller map. <bookmark mark='b'/> Put v back. If its neighbours "
            "use only four colours, v gets the fifth. <bookmark mark='c'/> The hard case is five neighbours with "
            "five colours. Start at neighbour one, and follow only colours one and three. If that chain never "
            "reaches neighbour three, swap the two colours along it, and colour one is free for v. <bookmark "
            "mark='d'/> If it does reach neighbour three, it closes a loop through v, and the loop cuts neighbour "
            "two off from neighbour four. So swap colours two and four on neighbour two's side. <bookmark "
            "mark='e'/> Either way, v gets a colour. <bookmark mark='f'/> Alfred Kempe used these chains in 1879 "
            "to prove that four are enough. Eleven years later Percy Heawood found the mistake, and saved the "
            "proof for five."
        ) as vo:
            self.play(FadeIn(head), Create(ring), Create(spokes), FadeIn(ns), FadeIn(nl), FadeIn(v))
            vo.wait_until("a")
            self.play(FadeIn(steps[0]))
            vo.wait_until("b")
            self.play(FadeIn(steps[1]))
            vo.wait_until("c")
            self.play(FadeIn(steps[2]), FadeIn(chain_nodes), Create(chain))
            vo.wait_until("d")
            self.play(FadeIn(loop), FadeIn(steps[3]))
            self.play(Indicate(ns[1], color=WHITE), Indicate(ns[3], color=WHITE))
            self.play(Transform(ns[1], disc(npos[1], 4)))
            vo.wait_until("e")
            self.play(Transform(v, disc(c0, 2)), FadeIn(steps[4]))
            vo.wait_until("f")
            self.play(FadeIn(steps[5]))
        self.wait(0.3)
        self.clear_scene()

    def mapview(self):
        d = load("planar")
        head = label(rf"Colouring our {d['V']}-vertex map", font_size=34).to_edge(UP, buff=0.3)
        pal = [DATA, YES, NO, LAM, HEAD]

        def P(v):
            return np.array([-6.2 + 0.74 * v[0], -2.5 + 0.74 * v[1], 0])
        es = VGroup(*[Line(P(a), P(b), color=GREY_D, stroke_width=1.5) for a, b in d["edges"]])
        greedy = {tuple(v): c for v, c in d["greedy_col"]}
        four = {tuple(v): c for v, c in d["four"]}
        dots = {v: Dot(P(v), radius=0.13, color=pal[c]) for v, c in greedy.items()}
        dg = VGroup(*dots.values())
        fifth = VGroup(*[Circle(radius=0.22, color=WHITE, stroke_width=2).move_to(P(v)) for v, c in greedy.items()
                         if c == 4])
        adj = {}
        for a, b in d["edges"]:
            adj.setdefault(tuple(a), set()).add(tuple(b))
            adj.setdefault(tuple(b), set()).add(tuple(a))
        hub = next(v for v in sorted(adj) if 0 < v[0] < 8 and 0 < v[1] < 5 and len(adj[v]) == 5
                   and all(len(adj[u] & adj[v]) == 2 for u in adj[v]))
        wheel = VGroup(*[Line(P(a), P(b), color=WHITE, stroke_width=4) for a in adj[hub] for b in adj[hub] & adj[a]
                         if a < b], *[Line(P(hub), P(a), color=WHITE, stroke_width=2.5) for a in adj[hub]])
        side = VGroup(
            flush(r"greedy colouring, \ vertex by vertex, \\ smallest free colour:", font_size=21, color=GREY_A),
            flush(rf"{d['greedy']} colours \\ (the circled vertex needed the fifth)", font_size=22, color=NO),
            flush(r"backtracking, \ most constrained vertex first: \\ 4 colours", font_size=22, color=YES),
            flush(r"and the same search proves 3 impossible: \\ a vertex ringed by an odd cycle needs a fourth", font_size=21,
                  color=HEAD),
            flush(r"deciding 3-colourability is NP-complete, \\ even for planar graphs \ (Part 26)", font_size=20,
                  color=GREY_B),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.34).to_edge(RIGHT, buff=0.4)
        if side.width > 5.6:
            side.scale_to_fit_width(5.6).to_edge(RIGHT, buff=0.4)
        with self.voiceover(
            f"Now our triangulated map. <bookmark mark='a'/> Greedy colouring visits the vertices in order and "
            f"gives each the smallest colour its coloured neighbours do not use. <bookmark mark='b'/> It needs "
            f"{words(d['greedy'])} colours here: this circled vertex took the fifth. Greedy is fast but not "
            f"optimal. <bookmark mark='c'/> A backtracking search, which always colours the most constrained "
            f"vertex next and undoes choices that lead nowhere, finds a colouring with four. <bookmark mark='d'/> "
            f"It also proves that three are not enough: the map contains a vertex whose five neighbours form a "
            f"cycle, and an odd cycle needs three colours on its own, leaving none for the centre. <bookmark mark='e'/> Four colours always exist and are "
            f"found in quadratic time. But deciding whether three suffice is NP-complete, even for planar graphs."
        ) as vo:
            self.play(FadeIn(head), Create(es), FadeIn(dg))
            vo.wait_until("a")
            self.play(FadeIn(side[0]))
            vo.wait_until("b")
            self.play(FadeIn(side[1]), Create(fifth))
            vo.wait_until("c")
            self.play(FadeOut(fifth), *[dots[v].animate.set_color(pal[four[v]]) for v in dots], FadeIn(side[2]),
                      run_time=1.5)
            vo.wait_until("d")
            self.play(FadeIn(side[3]), Create(wheel))
            vo.wait_until("e")
            self.play(FadeIn(side[4]), FadeOut(wheel))
        self.wait(0.3)
        self.clear_scene()
