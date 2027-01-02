from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs23.common import (CTRL, DATA, HEAD, LAM, NO, PART, YES, grid_table, load, mono, words)


class Unimodular(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.bipartite()
        self.triangle()
        self.flows()

    def way_in(self):
        with self.voiceover(
            "A computer is pairing people up for a dance. Its best plan: you dance with half of one partner, and "
            "half of another. <bookmark mark='a'/> That's no use to anybody. <bookmark mark='b'/> But if the "
            "pairs always come from two separate groups, the best plan can always be made of whole people, and "
            "you don't even have to ask for it. <bookmark mark='c'/> With three friends who all know each other, "
            "the halves come back. Why?"
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(B.row(D.person(2.0), B.say_(r'$\frac12$', '#FFD166', 120), D.person(2.0), B.say_(r'$\frac12$', '#FFD166', 120), D.person(2.0), buff=0.45), r"half a partner, twice"),
                B.Panel(picture("!p1 + !p1"), r"no use to anybody"),
                B.Panel(pix.graph({'a':(-1.6,1.1),'b':(-1.6,0),'c':(-1.6,-1.1),'x':(1.6,1.1),'y':(1.6,0),'z':(1.6,-1.1)},['ay','bx','cz','ax','by','bz'],hot=('ay','bx','cz')), r"two groups: whole pairs"),
                B.Panel(B.row(pix.graph({'a':(0,1.2),'b':(-1.4,-1),'c':(1.4,-1)},['ab','bc','ca'],hot=('ab','bc','ca')), B.say_('?', '#FFD166', 130), buff=0.8), r"three friends: halves again"),
            ])
        self.clear_scene()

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
            
            "Back to the dance. <bookmark mark='a'/> Draw a line for every pair that could dance. Each line gets "
            "a number between zero and one, and at every person they may add up to one at most. <bookmark "
            "mark='b'/> Write it as a table, with one column for each line. There's a one for each of its two "
            "people. <bookmark mark='c'/> If the people come in two separate groups, this table has a rare "
            "property. Take any square piece of it, work out its determinant, and you get zero, one or minus one. "
            "We checked all nine hundred and twenty-three pieces of this one. <bookmark mark='d'/> Why does that "
            "help? To find a corner, you have to divide by such a number. Dividing by one leaves whole numbers "
            "whole. <bookmark mark='e'/> So the best corner is always a real pairing. We tried a hundred random "
            "dances, and a second program found the same answers."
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
            flush(rf"the LP puts $\tfrac12$ on every edge: \\ value {d['tri_lp_value']:.1f}, \ but any matching has 1 edge",
                  font_size=22, color=HEAD),
            flush(rf"on {d['trials']} random weighted general graphs: \\ {d['frac_general']} fractional optima", font_size=22,
                  color=NO),
            flush(r"Edmonds (1965): \ add the \textbf{odd-set} constraints \\ $\sum_{e \subseteq S} x_e \le \lfloor |S|/2 "
                  r"\rfloor$ \ and the polytope is integral again", font_size=22, color=YES),
            flush(r"exponentially many constraints, \ but separable: \\ chapter 5's ellipsoid theorem applies",
                  font_size=21, color=GREY_A),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.3).to_edge(RIGHT, buff=0.4)
        if notes.width > 7.6:
            notes.width = 7.6
            notes.to_edge(RIGHT, buff=0.4)
        with self.voiceover(
            
            "And the three friends? <bookmark mark='a'/> For a triangle, that number is two. <bookmark mark='b'/> "
            "So you divide by two, and the halves are back. One half on each line adds up to one and a half, but "
            "three people can only make one pair. <bookmark mark='c'/> We tried a hundred random graphs that "
            "don't split into two groups. In a quarter of them, the best corner had halves in it. <bookmark "
            "mark='d'/> In 1965 Jack Edmonds mended it. For every odd group of people, add a limit: the pairs "
            "inside it are at most half the group, rounded down. Then every corner is whole again. <bookmark "
            "mark='e'/> That's a monstrous number of limits. But a broken one is quick to find, and we've just "
            "seen that this is enough."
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
            
            "The same luck turns up elsewhere. <bookmark mark='a'/> Take a network of pipes. Its table has the "
            "property too, and it keeps it when you add limits on the pipes. <bookmark mark='b'/> Maximum flow "
            "and minimum cut, from Part 18, are each other's duals. That's why the two numbers are equal. "
            "<bookmark mark='c'/> And if every pipe has a whole-number limit, there's a best flow in whole "
            "numbers. There may be others with fractions. <bookmark mark='d'/> Shifts that run from one hour to "
            "another, without a break, have the property as well. <bookmark mark='e'/> How can you tell whether a "
            "table has it? We tried every piece, and that only works for small ones. Paul Seymour showed how to "
            "take large ones apart into a few simple building blocks, and that led to a fast test."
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
