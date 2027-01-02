from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs19.common import (BG, CODE, COST, CTRL, DATA, FUNC, HEAD, LAM, NO, PART, YES, grid_table, load,
                                   mono, words)


class Dp(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.name()
        self.fib()
        self.dag()

    def way_in(self):
        with self.voiceover(
            "A friend lays out seventeen matches, and you count them. <bookmark mark='a'/> Now they add one more. "
            "How many are there? <bookmark mark='b'/> You say eighteen straight away. You didn't count again, "
            "because you remembered. <bookmark mark='c'/> It sounds too obvious to be called a method. It's one "
            "of the most powerful ones there are."
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(B.row(B.many(lambda k: pix.box(' ', color='#FFD166', w=0.16, h=1.5), 17, 17, 0.2)), r"count them"),
                B.Panel(B.row(B.many(lambda k: pix.box(' ', color='#FFD166' if k < 17 else '#4CD98A', w=0.16, h=1.5), 18, 18, 0.2)), r"and one more?"),
                B.Panel(picture("brain"), r"you didn't count. You remembered"),
                B.Panel(picture("brain > light_bulb"), r"a method, and a powerful one"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(9, r"Dynamic programming", r"What if the subproblems overlap?", lit=(1957,), extra=((1957, r"Bellman's book"),), part=PART, said="Chapter nine. Dynamic programming.")

    def name(self):
        with self.voiceover(
            "The name is a piece of camouflage. <bookmark mark='a'/> In the 1950s Richard Bellman worked at the "
            "RAND Corporation on decisions taken in many stages. <bookmark mark='b'/> RAND was funded through the "
            "Air Force, and according to Bellman's autobiography the Secretary of Defense, Charles Wilson, had a "
            "horror of the word research, let alone mathematical. <bookmark mark='c'/> So Bellman chose "
            "programming, which then meant planning, as in a training programme, and dynamic, because, he wrote, "
            "it is impossible to use the word dynamic in a pejorative sense. <bookmark mark='d'/> The idea behind "
            "the name: an optimal plan is made of optimal plans for smaller problems, so solve the smaller "
            "problems first and remember the answers."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.row(B.pic("mask", 2.4), pix.box(r"dynamic programming", HEAD, 64), buff=0.9), r"a name chosen as camouflage", HEAD),
                B.Panel(B.row(D.person(2.4, DATA), pix.graph({"a": (-2, 0), "b": (0, 0.9), "c": (0, -0.9), "d": (2, 0)}, ["ab", "ac", "bd", "cd"], directed=True), buff=1.0), r"Bellman, 1950s: decisions in many stages", GREY_A),
                B.Panel(B.row(B.crossed(pix.box(r"research", GREY_B, 80)), D.person(2.4, NO), buff=1.0), r"the Secretary of Defense hated this word", NO),
                B.Panel(B.row(B.named(pix.box(r"programming", HEAD, 60), r"planning", GREY_A, 52), B.named(pix.box(r"dynamic", HEAD, 60), r"nobody can object", GREY_A, 52), buff=1.0), r"so he picked two safe ones", HEAD),
                B.Panel(B.row(*[VGroup(*[pix.box("", YES, 30, w=0.85, h=0.85) for _ in range(k)]).arrange(RIGHT, buff=0.06) for k in (1, 2, 3)], buff=0.8), r"best plans, made of smaller best plans", YES),
            ])
        self.clear_scene()

    def fib(self):
        self.ask(r"Naive recursive $F(40)$. \\ How many calls?", [r"about 40", r"about 330 million"], 1,
                 say="Compute the fortieth Fibonacci number by the naive recursion. How many calls?",
                 reveal="About three hundred and thirty million. Remember each answer, and it's forty.")
        d = load("fib")
        head = label(r"Overlapping subproblems", font_size=34).to_edge(UP, buff=0.3)
        # the call tree of fib(5)
        nodes, edges = VGroup(), VGroup()
        pos = {}

        def place(k, x, y, w, path):
            pos[path] = (x, y, k)
            if k >= 2:
                place(k - 1, x - w, y - 0.85, w / 2, path + "L")
                place(k - 2, x + w, y - 0.85, w / 2, path + "R")
        place(5, -2.6, 2.1, 1.9, "")
        cols = {5: WHITE, 4: DATA, 3: YES, 2: HEAD, 1: LAM, 0: GREY_B}
        for path, (x, y, k) in pos.items():
            nodes.add(VGroup(Circle(radius=0.2, color=cols[k], fill_color=BG, fill_opacity=1, stroke_width=2),
                             mono(str(k), 15, cols[k])).move_to([x, y, 0]))
            if path:
                px, py, _ = pos[path[:-1]]
                edges.add(Line([px, py, 0], [x, y, 0], color=GREY_D, stroke_width=1.5).set_z_index(-1))
        lab = label(r"$F(5)$: \ 15 calls; \ $F(3)$ is computed twice, \ $F(2)$ three times", font_size=20,
                    color=GREY_A).next_to(VGroup(nodes, edges), DOWN, buff=0.25)
        rows = [[str(r["n"]), f"{r['naive_calls']:,}", str(r["memo_calls"])] for r in d["rows"]]
        tab = grid_table([r"$n$", r"plain recursion", r"remembering"], rows, widths=[1.0, 2.6, 2.2], row_h=0.44,
                         font_size=20, colors=[[WHITE, NO, YES]] * len(rows)).to_edge(RIGHT, buff=0.5).shift(UP * 1.4)
        pts = VGroup(
            label('call count grows as $\\Theta(\\varphi^n)$; answer bit length grows as $\\Theta(n)$', font_size=20, color=NO),
            label(r"\textbf{memoization}: \ cache each answer, \ top-down", font_size=20, color=YES),
            label(r"\textbf{tabulation}: \ fill a table bottom-up, \ in dependency order", font_size=20, color=LAM),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.2).next_to(tab, DOWN, buff=0.4).align_to(tab, LEFT)
        with self.voiceover(
            
            "Take the Fibonacci numbers, where each is the sum of the two before. <bookmark mark='a'/> Look at "
            "the tree for the fifth one. The same small questions come up again and again. <bookmark mark='b'/> "
            "So the number of calls explodes. The table has the exact count for the thirtieth. <bookmark "
            "mark='c'/> Now write down each answer the first time you get it. The thirtieth takes fifty-nine "
            "calls, and nearly half of them just look something up. <bookmark mark='d'/> Or start at the bottom "
            "and work upwards. Then you only ever need the last two numbers. The numbers themselves get longer, "
            "but we'll ignore that here."
        ) as vo:
            self.play(FadeIn(head))
            vo.wait_until("a")
            self.play(Create(edges), LaggedStart(*[FadeIn(n) for n in nodes], lag_ratio=0.06), run_time=3)
            self.play(FadeIn(lab))
            vo.wait_until("b")
            self.play(FadeIn(tab), FadeIn(pts[0]))
            vo.wait_until("c")
            self.play(FadeIn(pts[1]))
            vo.wait_until("d")
            self.play(FadeIn(pts[2]))
        self.wait(0.3)
        self.clear_scene()

    def dag(self):
        head = label('Dependencies: choice or combination', font_size=34).to_edge(UP, buff=0.3)
        n = 7
        xs = [-5.6 + 1.6 * i for i in range(n)]
        nodes = VGroup(*[VGroup(Circle(radius=0.28, color=DATA, stroke_width=2, fill_color=BG, fill_opacity=1),
                                MathTex(rf"F_{i}", font_size=26)).move_to([x, 0.8, 0]) for i, x in enumerate(xs)])
        arcs = VGroup()
        for i in range(2, n):
            arcs.add(CurvedArrow(nodes[i - 1].get_top() + UP * 0.02, nodes[i].get_top() + UP * 0.02, angle=-0.9,
                                 color=GREY_B, stroke_width=1.6, tip_length=0.12))
            arcs.add(CurvedArrow(nodes[i - 2].get_bottom() + DOWN * 0.02, nodes[i].get_bottom() + DOWN * 0.02,
                                 angle=0.8, color=GREY_B, stroke_width=1.6, tip_length=0.12))
        pts = VGroup(
            label(r"subproblems are vertices, \ dependencies are edges: \ a directed acyclic graph", font_size=22,
                  color=GREY_A),
            label(r"tabulation visits it in topological order \ (Part 18, \ chapter 4)", font_size=22, color=YES),
            label('min/max-plus choice can describe a path; Fibonacci sums both predecessors',
                  font_size=22, color=HEAD),
            label('total work $=\\sum_s$ transition work at state $s$', font_size=23, color=LAM),
        ).arrange(DOWN, buff=0.25).to_edge(DOWN, buff=0.5)
        combine=MathTex(r"F_5=F_3+F_4=2+3=5",font_size=32,color=HEAD).move_to([0,-.45,0])
        with self.voiceover(
            
            "There's a picture behind every one of these. <bookmark mark='a'/> Draw a dot for each small problem, "
            "and an arrow to every problem that uses its answer. The arrows never go round in a circle. <bookmark "
            "mark='b'/> So you can work through the dots in order, and each answer is ready when it's needed. "
            "<bookmark mark='c'/> If each step picks the best of several options, you're looking for the shortest "
            "or longest path. Fibonacci adds two answers together. Some problems combine many. <bookmark "
            "mark='d'/> The total work is the number of dots, times the work at each. The art is in choosing the "
            "dots: few enough to be fast, and enough to give the answer."
        ) as vo:
            self.play(FadeIn(head), FadeIn(nodes))
            vo.wait_until("a")
            self.play(Create(arcs), FadeIn(pts[0]), run_time=2)
            vo.wait_until("b")
            self.play(FadeIn(pts[1]), LaggedStart(*[Indicate(nd, color=YES) for nd in nodes], lag_ratio=0.3))
            vo.wait_until("c")
            self.play(FadeIn(pts[2]),FadeIn(combine),Indicate(nodes[3],color=HEAD),Indicate(nodes[4],color=HEAD))
            vo.wait_until("d")
            self.play(FadeIn(pts[3]))
        self.wait(0.3)
        self.clear_scene()
