from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B

from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs23.common import (CTRL, DATA, HEAD, LAM, NO, PART, YES, grid_table, load, mono, words)


class Tsp(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.tours()
        self.ratios()
        self.practice()

    def way_in(self):
        with self.voiceover(
            "You've got one day in a strange city, and thirteen places to see. You want to end where you began. "
            "<bookmark mark='a'/> Which order has the least walking? <bookmark mark='b'/> Try them all, and there "
            "are more than two hundred million round trips. <bookmark mark='c'/> Draw a route by eye, and it'll "
            "look fine. But how much further are you walking than you need to?"
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(picture("skyline + photo"), r"thirteen places, one day"),
                B.Panel(picture("map_dots > ?"), r"in which order?"),
                B.Panel(B.row(B.say_(r'12!/2', '#5AC8FA', 100), B.say_(r'=', '#FFFFFF', 100), B.say_(r'239{,}500{,}800', '#FF7A7A', 100), buff=0.35), r"round trips to choose from"),
                B.Panel(picture("two_paths + ruler"), r"how much too long is yours?"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(9, r"The travelling salesman", r"How close can we get to the shortest tour?", lit=(1976, 2021), extra=((1976, r"Christofides--Serdyukov"),
                                                     (2021, r"Karlin, \ Klein and Oveis Gharan")), part=PART, said="Chapter nine. The travelling salesman.")

    def tours(self):
        self.ask(r"Christofides' algorithm on metric TSP. \\ Within...", [r"$1.5\times$", r"$2\times$",
                 r"exact"], 0,
                 say="Christofides' tour, when distances obey the triangle inequality. How close to optimal?",
                 reveal="Within one and a half times: a spanning tree plus a matching.")
        d = load("tsp")["draw"]
        P = d["P"]
        L = d["lengths"]
        sc = 0.78
        O0 = np.array([-6.4, -2.6, 0])

        def T(i):
            return O0 + np.array([P[i][0] * sc, P[i][1] * sc, 0])
        head = label(r"Thirteen cities", font_size=34).to_edge(UP, buff=0.3)
        cities = VGroup(*[Dot(T(i), radius=0.06, color=WHITE) for i in range(len(P))])

        def tour_mob(t, col, w=3):
            return Polygon(*[T(i) for i in t], color=col, stroke_width=w)
        mst = VGroup(*[Line(T(u), T(v), color=LAM, stroke_width=3) for u, v in d["mst"]])
        dbl = VGroup(*[Line(T(u), T(v), color=LAM, stroke_width=3).shift(0.04 * UR) for u, v in d["mst"]])
        dt = tour_mob(d["double_tree"], NO)
        odd = VGroup(*[Circle(radius=0.13, color=HEAD).move_to(T(i)) for i in d["odd"]])
        mm = VGroup(*[DashedLine(T(u), T(v), color=HEAD, stroke_width=3) for u, v in d["matching"]])
        ch = tour_mob(d["christofides"], HEAD)
        opt = tour_mob(d["tour"], YES, 4)
        side = VGroup(
            flush('general nonmetric TSP: \\ no fixed-factor polynomial approximation unless $P=NP$', font_size=20,
                  color=NO),
            flush(r"so assume the \textbf{triangle inequality}: \\ shortcuts never hurt", font_size=20, color=WHITE),
            flush(rf"\textbf{{double tree}}: \ minimum spanning tree $\le$ OPT, \\ walk it twice, \ shortcut: \ "
                  rf"$\le 2\,$OPT \ ({L['double_tree'] / L['opt']:.2f})", font_size=20, color=NO),
            flush(r"\textbf{Christofides--Serdyukov} \ (1976): \\ pair up the tree's odd-degree vertices by a min matching "
                  r"\\ ($\le$ OPT$/2$), \ Euler tour, \ shortcut", font_size=20, color=HEAD),
            label(rf"$\le \tfrac32\,$OPT: \ here {L['christofides'] / L['opt']:.3f}", font_size=20, color=HEAD),
            label(rf"the optimum, \ by Held--Karp's $O(2^n n^2)$ DP \ (Part 19): \ {L['opt']:.2f}", font_size=20,
                  color=YES),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.22).to_edge(RIGHT, buff=0.3)
        if side.width > 5.6:
            side.width = 5.6
            side.to_edge(RIGHT, buff=0.3)
        with self.voiceover(
            (
            
            "This is the travelling salesman's problem. <bookmark mark='a'/> If distances can be anything at all, "
            "no fast method can promise to stay within any fixed factor, unless P equals NP. <bookmark mark='b'/> "
            "So say that a detour is never shorter than going straight. That's true of points on a map. <bookmark "
            "mark='c'/> First join up all the cities as cheaply as possible, with a tree. The best tour can't be "
            "cheaper than that. Walk round the tree, every branch there and back, and skip places you've already "
            "seen. That's at most twice the best. <bookmark mark='d'/> Nicos Christofides and Anatoliy Serdyukov "
            "found something better. Some cities have an odd number of branches. Pair those up as cheaply as you "
            "can, and that costs at most half the best tour. Now you can walk every line exactly once. <bookmark "
            "mark='e'/> So you're within one and a half times the best. Other programs checked our tree and our "
            "pairs. <bookmark mark='f'/> The true best comes from Part 19's table, and a second method confirmed "
            "it. Our way of pairing is slow, and only works for a few cities. Fast ones exist."
        )
        ) as vo:
            self.play(FadeIn(head), FadeIn(cities))
            vo.wait_until("a")
            self.play(FadeIn(side[0]))
            vo.wait_until("b")
            self.play(FadeIn(side[1]))
            vo.wait_until("c")
            self.play(LaggedStart(*[Create(x) for x in mst], lag_ratio=0.1), FadeIn(side[2]))
            self.play(FadeIn(dbl), run_time=0.6)
            self.play(Create(dt), FadeOut(dbl), run_time=2.0)
            vo.wait_until("d")
            self.play(FadeOut(dt), FadeIn(side[3]), FadeIn(odd), LaggedStart(*[Create(x) for x in mm], lag_ratio=0.3))
            vo.wait_until("e")
            self.play(FadeOut(mst), FadeOut(mm), FadeOut(odd), Create(ch), FadeIn(side[4]), run_time=2.0)
            vo.wait_until("f")
            self.play(FadeOut(ch), Create(opt), FadeIn(side[5]), run_time=2.0)
        self.wait(0.3)
        self.clear_scene()

    def ratios(self):
        t = load("tsp")
        s = t["summary"]
        head = label(rf"Forty random 12-city instances, \ against the exact optimum", font_size=30).to_edge(UP, buff=0.35)
        rows = [[r"double tree", r"$\le 2$", f"{s['double_tree']['mean']:.3f}", f"{s['double_tree']['max']:.3f}"],
                [r"Christofides--Serdyukov", r"$\le 1.5$", f"{s['christofides']['mean']:.3f}",
                 f"{s['christofides']['max']:.3f}"],
                [r"nearest neighbour", r"$O(\log n)$", f"{s['nn']['mean']:.3f}", f"{s['nn']['max']:.3f}"],
                [r"nearest neighbour + 2-opt", r"$O(\log n)$", f"{s['two_opt']['mean']:.3f}", f"{s['two_opt']['max']:.3f}"]]
        tab = grid_table([r"", r"guarantee", r"mean", r"worst"], rows, widths=[4.6, 2.2, 1.6, 1.6], row_h=0.5,
                         font_size=22, mono_cols=(), colors=[[NO] * 4, [HEAD] * 4, [GREY_A] * 4, [YES] * 4])
        tab.next_to(head, DOWN, buff=0.5).set_x(0)
        notes = VGroup(
            label('\\textbf{2-opt}: \\ replace any improving pair of tour edges; \\ reversals include uncrossings', font_size=22,
                  color=YES),
            label('this finite sample: \\ nearest neighbour plus 2-opt has the lowest mean ratio', font_size=22,
                  color=WHITE),
            label('selected 2021 randomized metric-TSP theorem: \\ $3/2-\\varepsilon$, \\ $\\varepsilon>10^{-36}$; \\\\ not executed by these local algorithms', font_size=22, color=LAM),
            label(r"in the plane: \ Arora (1996) and Mitchell: \ a $(1 + \varepsilon)$-approximation for every "
                  r"$\varepsilon$ \ (a PTAS)", font_size=22, color=HEAD),
        ).arrange(DOWN, buff=0.28).next_to(tab, DOWN, buff=0.45)
        with self.voiceover(
            (
            
            "Here are forty maps with twelve cities, each measured against the true best. <bookmark mark='a'/> "
            "Both methods keep their promise. But the winner here is something else. Always go to the nearest "
            "city, and then keep repairing: take two stretches out, and put them back the other way round if "
            "that's shorter. That's called two-opt. <bookmark mark='b'/> It wins on these maps. What it can "
            "promise in the worst case is much weaker. <bookmark mark='c'/> In 2021 Anna Karlin, Nathan Klein and "
            "Shayan Oveis Gharan finally got below one and a half, by a tiny amount: a little more than ten to "
            "the minus thirty-six. We haven't run their method. <bookmark mark='d'/> And for points on a flat "
            "map, you can get as close to the best as you like, if you're willing to wait longer."
        )
        ) as vo:
            self.play(FadeIn(head), FadeIn(VGroup(*tab.cells[0])), FadeIn(tab.rule),
                      LaggedStart(*[FadeIn(VGroup(*r)) for r in tab.cells[1:]], lag_ratio=0.3))
            vo.wait_until("a")
            self.play(FadeIn(notes[0]))
            for mk, n_ in zip("bcd", notes[1:]):
                vo.wait_until(mk)
                self.play(FadeIn(n_))
        self.wait(0.3)
        self.clear_scene()

    def practice(self):
        with self.voiceover(
            (
            
            
            "How far can you get in practice? <bookmark mark='a'/> The exact method already struggles at fifteen "
            "cities. The time is on the screen. <bookmark mark='b'/> At three hundred, two-opt is done in a "
            "moment. That's without the time for the first tour. <bookmark mark='c'/> How long should a good tour "
            "be? For random points in a square there's a rule of thumb: about zero point seven one two four times "
            "the square root of n. It's a forecast for large n, and not a proof about this map. <bookmark "
            "mark='d'/> Cleverer repairs, by Lin and Kernighan and later LKH, do better still. <bookmark "
            "mark='e'/> And a program called Concorde solved a tour of eighty-five thousand nine hundred stops on "
            "a computer chip, with proof. Don't expect that for every map. <bookmark mark='f'/> Real deliveries "
            "also have time windows, lorries that fill up, and roads with one direction. That makes each of them "
            "a new problem."
        )
        ) as vo:
            B.storyboard(self, vo, "abcdef", [
                B.Panel(B.pair(D.truck(2.6), B.pic("clock"), h=2.6, w=3.6, buff=0.7), r"a promise, and a running time"),
                B.Panel(B.row(B.named(B.pair(B.say_(r"15", "#FF7A7A")), r"cities", size=40), B.pic("hourglass"), buff=0.9), r"exact, but only for tiny maps"),
                B.Panel(B.row(B.named(B.pair(B.say_(r"300", "#4CD98A")), r"cities", size=40), B.pic("two_paths"), buff=0.9), r"uncross two roads, again and again"),
                B.Panel(B.pair(B.say_(r"$0.7124\sqrt{n}$", "#B79CFF"), B.pic("ruler"), h=2.6, w=3.6, buff=0.7), r"how long a random tour should be"),
                B.Panel(B.pair(D.wrench(2.0), D.wrench(2.4), h=2.6, w=3.6, buff=0.7), r"bigger moves, better tours"),
                B.Panel(B.row(B.named(B.pair(B.say_(r"85{,}900", "#48D6C8")), r"cities, solved exactly", size=40), D.chip(1.6), buff=0.9), r"the layout of a chip"),
                B.Panel(B.pair(D.van(2.4), B.pic("clock"), D.toll_road(3.0), h=2.2, w=3.0, buff=0.6), r"real deliveries have more rules"),
            ])
        self.clear_scene()
        self.checkpoint(
            [(r"Why are bipartite matching LPs integral?", r"Their matrix is totally unimodular"),
             (r"The 2-approximation for vertex cover takes...?", r"Both endpoints of a maximal matching")],
            narration="Checkpoint. Why does the bipartite matching LP always have an integer optimum? And how does the "
                      "two-approximation for vertex cover work?",
            answers_narration="Its constraint matrix is totally unimodular, so every vertex is integral. And it takes both "
                              "endpoints of a maximal matching.")
