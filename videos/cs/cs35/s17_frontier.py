from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

import math

from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs35.common import (CODE, DATA, HEAD, KERN, LAM, NO, PART, YES, grid_table, load, mono, num)


class Frontier(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.triangles()
        self.agm()
        self.learned()
        self.checking()

    def way_in(self):
        with self.voiceover(
            "In a small town, find three people who all know one another. <bookmark mark='a'/> You might take "
            "each person in turn, and pair up their friends. Mostly that's a handful. <bookmark mark='b'/> But "
            "the mayor knows a thousand people, and a thousand people make almost half a million pairs. <bookmark "
            "mark='c'/> Nearly all of those are strangers to each other. So much work, for so few answers."
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(pix.ring(3, r=1.3), r"three who all know each other"),
                B.Panel(picture("p1 > p1*3"), r"pair up your friends"),
                B.Panel(B.row(B.say_('1,000', '#FFD166', 120), B.arrow(), B.say_('499,500', '#FF7A7A', 120), buff=0.7), r"the mayor's friends, in pairs"),
                B.Panel(picture("magnifier > hourglass"), r"so much work, so few answers"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(16, r"Frontier: \ joins, \ guesses, \ guarantees", r"What is still unsolved?", lit=(2008, 2012, 2019), extra=((2008, r"the AGM bound"),
                                                           (2012, r"worst-case optimal joins"),
                                                           (2019, r"learned optimizers")), part=PART, said="Chapter sixteen. Frontier: joins, guesses, and guarantees.")

    def triangles(self):
        self.ask(r"Triangles in a graph of $N$ edges. \\ Some pairwise join plan always costs up to...", [r"$N$",
                 r"$N^{1.5}$", r"$N^2$"], 2,
                 say="Find triangles in a graph of N edges with joins of two tables at a time. How bad can it get?",
                 reveal="N squared, though the answer has at most N to the one point five rows.")
        f = load("frontier")["rows"]
        head = label(r"A query every binary plan gets wrong", font_size=36).to_edge(UP, buff=0.3)
        sql = VGroup(mono("SELECT COUNT(*) FROM E AS R, E AS S, E AS T", 17, YES),
                     mono("WHERE R.b = S.a AND S.b = T.b AND R.a = T.a", 17, YES)).arrange(DOWN, aligned_edge=LEFT,
                                                                                          buff=0.06)
        sql.next_to(head, DOWN, buff=0.35)
        tri = VGroup()
        pts = [UP * 0.8, DL * 0.8 + LEFT * 0.2, DR * 0.8 + RIGHT * 0.2]
        for p in pts:
            tri.add(Dot(p, radius=0.08, color=HEAD))
        tri.add(*[Line(pts[i], pts[(i + 1) % 3], color=HEAD, stroke_width=2.5) for i in range(3)])
        tri.move_to([-4.6, 1.0, 0])
        tl = label(r"the triangles of a graph", font_size=18, color=HEAD).next_to(tri, DOWN, buff=0.15)
        hub = VGroup(Dot(ORIGIN, radius=0.1, color=NO))
        for k in range(14):
            a = 2 * math.pi * k / 14
            hub.add(Line(ORIGIN, [0.9 * math.cos(a), 0.9 * math.sin(a), 0], color=GREY_B, stroke_width=1.2))
        hub.move_to([-4.6, -1.15, 0])
        hl = label(r"a hub: \ $d$ edges make $d^2/2$ paths", font_size=18, color=NO).next_to(hub, DOWN, buff=0.12)
        rows = [[num(r["edges"]), num(r["paths"]), num(r["wcoj_work"]), num(r["triangles"])] for r in f]
        tab = grid_table([r"edges $N$", r"binary join: \ 2-paths built", r"generic join: \ work", r"triangles"],
                         rows, widths=[1.8, 3.2, 2.8, 1.8], row_h=0.44, font_size=19, mono_cols=())
        tab.move_to([1.9, 0.2, 0])
        for r in range(1, 4):
            tab.cells[r][1].set_color(NO)
            tab.cells[r][2].set_color(YES)
        lines = VGroup(
            label(r"any plan of two-way joins first joins two copies of the edges: \ every path of length two, \ "
                  r"most of which close no triangle", font_size=19, color=NO),
            label(r"a \textbf{generic join} binds one variable at a time: \ for each edge $(a, b)$, \ intersect the "
                  r"neighbours of $a$ and of $b$", font_size=19, color=YES),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.14).to_edge(DOWN, buff=0.35)
        for ln in lines:
            if ln.width > 12.8:
                ln.width = 12.8
        with self.voiceover(
            "Everything in this part's optimizer joins two tables at a time. Here is a query where that is "
            "provably the wrong idea. <bookmark mark='a'/> Join an edge table to itself three times to find "
            "triangles in a graph: a and b connected, b and c, and c back to a. <bookmark mark='b'/> Any plan made of "
            "two-way joins must first join two of the three, which produces every path of two edges. In a graph with "
            "a few hubs, a node with d edges makes about d squared over two such paths, and almost none of them close "
            "a triangle. <bookmark mark='c'/> On our graphs, four and a half thousand edges give over a million "
            "paths, to find four hundred and thirty-two triangles. <bookmark mark='d'/> A different kind of join "
            "binds one variable at a time: for each edge, intersect the neighbour lists of its two ends. Ten thousand "
            "steps instead of a million."
        ) as vo:
            self.play(FadeIn(head), FadeIn(sql))
            vo.wait_until("a")
            self.play(FadeIn(tri), FadeIn(tl))
            vo.wait_until("b")
            self.play(FadeIn(hub), FadeIn(hl), FadeIn(lines[0]))
            vo.wait_until("c")
            self.play(FadeIn(tab.cells[0][0]), FadeIn(tab.cells[0][1]), FadeIn(tab.cells[0][3]), FadeIn(tab.rule),
                      *[FadeIn(tab.cells[r][c]) for r in range(1, 4) for c in (0, 1, 3)])
            vo.wait_until("d")
            self.play(FadeIn(tab.cells[0][2]), *[FadeIn(tab.cells[r][2]) for r in range(1, 4)], FadeIn(lines[1]))
        self.wait(0.3)
        self.clear_scene()

    def agm(self):
        f = load("frontier")["rows"]
        head = label(r"The AGM bound, \ and joins that meet it", font_size=36).to_edge(UP, buff=0.3)
        eq = MathTex(r"|R \bowtie S \bowtie T| \;\le\; \sqrt{|R|\,|S|\,|T|} \;=\; N^{3/2}", font_size=40,
                     color=HEAD).next_to(head, DOWN, buff=0.5)
        lines = VGroup(
            label(r"Atserias, \ Grohe and Marx \ (2008): \ for any join query, \ the largest possible output is "
                  r"$\prod |R_i|^{x_i}$, \ with $x$ the optimal \textbf{fractional edge cover}", font_size=20,
                  color=WHITE),
            label(rf"for triangles: \ $N^{{3/2}}$; \ with $N$ = {num(f[0]['edges'])}, \ at most "
                  rf"{num(f[0]['agm'])} triangles could exist", font_size=20, color=HEAD),
            label(r"but a binary plan can take $\Theta(N^2)$ time on such inputs: \ worse than the largest output",
                  font_size=20, color=NO),
            label(r"Ngo, \ Porat, \ R\'e and Rudra \ (2012), \ Veldhuizen's leapfrog triejoin \ (2014): \ "
                  r"\textbf{worst-case optimal} joins, \ time $O(\text{AGM bound})$", font_size=20, color=YES),
            label(r"now in LogicBlox, \ Umbra, \ DuckDB extensions and graph databases; \ the open question is when "
                  r"to use them, \ and how to cost them", font_size=20, color=LAM),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.26).next_to(eq, DOWN, buff=0.5).set_x(0)
        for ln in lines:
            if ln.width > 12.8:
                ln.width = 12.8
        with self.voiceover(
            
            "How large can the answer to a join be? <bookmark mark='a'/> In 2008 Albert Atserias, Martin Grohe "
            "and Dániel Marx worked it out for any join query. Multiply the sizes of the tables, each raised to a "
            "certain weight. The weights come from a small linear program, called the fractional edge cover. "
            "<bookmark mark='b'/> For triangles, each weight is one half, and the bound is N to the three halves. "
            "So forty-five hundred edges can make at most three hundred thousand triangles. <bookmark mark='c'/> "
            "But joining two tables at a time can take time proportional to N squared, more than the largest "
            "possible answer. <bookmark mark='d'/> In 2012 Hung Ngo and colleagues found join algorithms whose "
            "running time never exceeds the bound. They're called worst-case optimal, and Todd Veldhuizen's "
            "leapfrog triejoin is a practical one. <bookmark mark='e'/> They now appear in commercial and "
            "research systems. When should you use them instead of ordinary joins, and how do you estimate their "
            "cost? That's open."
        ) as vo:
            self.play(FadeIn(head), FadeIn(eq))
            for mk, ln in zip("abcde", lines):
                vo.wait_until(mk)
                self.play(FadeIn(ln))
        self.wait(0.3)
        self.clear_scene()

    def learned(self):
        with self.voiceover(
            "The second frontier is estimation. <bookmark mark='a'/> We saw how badly independence assumptions fail. "
            "<bookmark mark='b'/> One line of research trains models, on the data itself or on the queries already "
            "run, to predict the sizes of results, capturing correlations that histograms miss. "
            "<bookmark mark='c'/> Another learns the plans directly. Neo, in 2019, replaced the optimizer with a "
            "neural network trained on experience. Bao, two years later, was more modest: it keeps the classical "
            "optimizer and learns only which hints to give it, query by query. <bookmark mark='d'/> The difficulty is "
            "trust. A model can be wrong in ways no one predicted, and a query that suddenly takes an hour instead of "
            "a second is worse for its users than one that was always a little slow. <bookmark mark='e'/> The goal is "
            "learning with guarantees: never much worse than the classical method, often much better."
        ) as vo:
            B.storyboard(self, vo, "abcde", [
                B.Panel(B.row(B.pic("dice", 2.2), pix.math(r"\text{rows} \approx\, ?", HEAD, 120), buff=0.9), r"learning to guess", HEAD),
                B.Panel(B.row(pix.math(r"P(A)\,P(B)", GREY_A, 120), pix.math(r"\neq", NO, 130), pix.math(r"P(A, B)", YES, 120), buff=0.5), r"independence can be wrong by 10{,}000 times", NO),
                B.Panel(B.row(pix.grid([[1, 0, 1, 1], [0, 1, 1, 0], [1, 1, 0, 1]], on=DATA, side=0.6), B.arrow(), B.pic("neuron", 2.2), B.arrow(), pix.math(r"\text{rows}", YES, 100), buff=0.6), r"a model that has seen the correlations", HEAD),
                B.Panel(B.row(B.named(B.pic("neuron", 2.0), r"Neo: whole plans", HEAD, 50), B.named(B.row(D.person(1.6, DATA), pix.math("+", GREY_A, 80), pix.box(r"hint", YES, 56), buff=0.3), r"Bao: only hints", YES, 50), buff=1.6), r"replace the optimizer, or steer it", YES),
                B.Panel(B.row(B.named(pix.math(r"1\ \text{s}", YES, 130), r"yesterday", GREY_A, 50), B.arrow(), B.named(pix.math(r"1\ \text{hour}", NO, 130), r"today", GREY_A, 50), buff=0.8), r"wrong in new ways", KERN),
                B.Panel(B.row(B.pic("shield_check", 2.4), B.pic("gauge_face", 2.2), buff=1.0), r"the goal: never much worse, often better", LAM),
            ])
        self.clear_scene()

    def checking(self):
        with self.voiceover(
            
            "The third frontier is checking. <bookmark mark='a'/> Does a database really deliver the isolation it "
            "promises? Run many transactions against it at once, write down what each read and wrote, and check "
            "the history. <bookmark mark='b'/> In general this is hard. Deciding whether a history is "
            "serializable is NP-complete. In 2019 the same was shown for snapshot isolation, although read "
            "committed is easy. <bookmark mark='c'/> The way out is a well-designed test, in which every read "
            "reveals which write it saw. For example, append to lists, and read whole lists. Then you can build "
            "chapter twelve's graph directly, and search it for cycles. <bookmark mark='d'/> Elle does this, and "
            "Cobra uses a constraint solver. Between them they check millions of operations, and they've found "
            "real anomalies in many shipped databases. <bookmark mark='e'/> Further out are proofs, of SQL's "
            "meaning and of the optimizer's rewrites. In general, though, whether two SQL queries are equivalent "
            "is undecidable, a cousin of Part 25's halting problem."
        ) as vo:
            B.storyboard(self, vo, "abcde", [
                B.Panel(B.row(B.pic("seal", 2.2), D.magnifier(1.1), pix.math("?", HEAD, 180), buff=0.8), r"does it keep its promise?", HEAD),
                B.Panel(B.row(B.pic("threads", 2.2), B.arrow(), D.server_rack(2.6), B.arrow(), B.pic("clipboard", 2.2), buff=0.6), r"run many at once; write down what each saw", WHITE),
                B.Panel(B.row(B.named(pix.box(r"serializable", NO, 56), r"NP-complete", NO, 50), B.named(pix.box(r"snapshot", NO, 56), r"NP-complete", NO, 50), B.named(pix.box(r"read committed", YES, 56), r"easy", YES, 50), buff=0.6), r"checking a history is hard", NO),
                B.Panel(B.row(pix.cells(("1", "2", "3"), color=DATA, side=1.2, size=60), B.arrow(), pix.cells(("1", "2", "3", "4"), color=DATA, lit=(3,), hue=HEAD, side=1.2, size=60), buff=0.7), r"append, and every read names its writers", HEAD),
                B.Panel(B.row(pix.box(r"Elle", YES, 76), pix.box(r"Cobra", YES, 76), B.named(label(r"millions", font_size=84, color=YES), r"of operations checked", GREY_A, 50), buff=0.6), r"real anomalies, in shipped databases", YES),
                B.Panel(B.row(pix.mono("SELECT a", DATA, 64), pix.math(r"\equiv\,?", LAM, 130), pix.mono("SELECT b", DATA, 64), B.pic("hourglass", 1.9), buff=0.5), r"are two queries equal? Undecidable, in general", LAM),
            ])
        self.clear_scene()



_ = (CODE, DATA, NO)
