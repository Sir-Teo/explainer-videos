from __future__ import annotations

import numpy as np

from explainer import storyboard as B
from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs18.common import (BG, CODE, COST, CTRL, DATA, FUNC, HEAD, LAM, NO, PART, YES, grid_table, load,
                                   mono, words)


class PageRank(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.surfer()
        self.power()
        self.top()

    def way_in(self):
        with self.voiceover(
            "Put a tourist in a strange city with no map. At every corner they pick a street at random. <bookmark "
            "mark='a'/> After a few weeks, they've crossed some squares a hundred times, and some alleys never. "
            "<bookmark mark='b'/> Nobody told them which places matter. The streets did. <bookmark mark='c'/> "
            "What if you let somebody loose on the web in the same way?"
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(picture("random_walk"), r"a random street at every corner"),
                B.Panel(picture("pin*5"), r"some squares, again and again"),
                B.Panel(B.city(), r"the streets decide what matters"),
                B.Panel(picture("p1 > browser > browser > browser"), r"and on the web?"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(14, r"PageRank", r"Which page matters most?", lit=(1998,), extra=((1998, r"Brin and Page"),), part=PART, said="Chapter fourteen. PageRank.")

    def surfer(self):
        d = load("pagerank")
        head = label(r"A random surfer", font_size=34).to_edge(UP, buff=0.3)
        small = {int(k): v for k, v in d["small"].items()}
        rank = {int(k): v for k, v in d["small_rank"].items()}
        n = len(small)
        ang = np.linspace(0, 2 * np.pi, n, endpoint=False)
        pos = {u: np.array([2.3 * np.cos(a) - 3.7, 2.1 * np.sin(a) - 0.4, 0]) for u, a in zip(range(n), ang)}
        mx = max(rank.values())
        nodes = VGroup(*[Circle(radius=0.12 + 0.45 * rank[u] / mx, color=DATA, fill_color=DATA,
                                fill_opacity=0.25 + 0.5 * rank[u] / mx).move_to(pos[u]) for u in range(n)])
        arrows = VGroup(*[Arrow(pos[u], pos[v], buff=0.3, stroke_width=1.4, color=GREY_B,
                                max_tip_length_to_length_ratio=0.1) for u in small for v in small[u]])
        for u in small:
            if not small[u]:nodes[u].set_stroke(HEAD,width=3)
        dangling_caption=label(r"gold outline: no outgoing links; redistribute rank uniformly",
                               font_size=18,color=HEAD).move_to([-3.7,-3.25,0])
        if dangling_caption.width>6.0:dangling_caption.scale_to_fit_width(6.0)
        steps = VGroup(
            flush(r"a surfer follows a random link with probability $d = 0.85$, \\ and jumps to a random page otherwise",
                  font_size=21, color=GREY_A),
            MathTex("r(v) = \\frac{1-d+dD}{n} + d \\sum_{u \\to v} \\frac{r(u)}{\\mathrm{outdeg}(u)}", font_size=30,
                    color=YES),
            flush("$D$: rank on pages with no outgoing links; \\\\ redistributed uniformly to all $n$ pages", font_size=21, color=GREY_A),
            flush(r"important pages are those linked from important pages: \\ circular, \ but well defined", font_size=21,
                  color=HEAD),
            flush(r"the stationary distribution of a Markov chain \\ (\textit{AI, Built}, \ Part 5)", font_size=20,
                  color=GREY_B),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.32).to_edge(RIGHT, buff=0.4)
        if steps.width > 6.0:
            steps.scale_to_fit_width(6.0).to_edge(RIGHT, buff=0.4)
        with self.voiceover(
            
            "On the web, the tourist is called a random surfer. <bookmark mark='a'/> Most of the time, "
            "eighty-five percent, they follow a random link. Otherwise they jump to any page at all. They also "
            "jump when a page has no links. <bookmark mark='b'/> So a page's rank has three parts: a share of the "
            "jumps, a share from the pages with no links, and whatever flows in from the pages that link to it. "
            "<bookmark mark='c'/> A big circle is a page where the surfer spends a lot of time. <bookmark "
            "mark='d'/> It sounds circular, since rank depends on rank. But there's exactly one answer, and you "
            "can walk to it. That doesn't make it a good ranking. It makes it a well-defined one."
        ) as vo:
            self.play(FadeIn(head), Create(arrows), FadeIn(nodes))
            vo.wait_until("a")
            self.play(FadeIn(steps[0]),FadeIn(dangling_caption))
            vo.wait_until("b")
            self.play(FadeIn(steps[1]))
            vo.wait_until("c")
            self.play(FadeIn(steps[2]))
            vo.wait_until("d")
            self.play(FadeIn(steps[3:]))
        self.wait(0.3)
        self.clear_scene()

    def power(self):
        d = load("pagerank")
        head = label(rf"Power iteration on {words(d['n'])} pages", font_size=34).to_edge(UP, buff=0.3)
        res = d["residuals"]
        ax = Axes(x_range=[0, len(res) + 2, 10], y_range=[-13, 1, 2], x_length=7.0, y_length=4.0,
                  axis_config={"color": GREY_D, "include_numbers": False}).to_edge(LEFT, buff=0.9).shift(DOWN * 0.3)
        pts = [ax.c2p(i + 1, np.log10(r)) for i, r in enumerate(res)]
        line = VGroup(VMobject(color=YES, stroke_width=3).set_points_as_corners(pts),
                      *[Dot(p, radius=0.03, color=YES) for p in pts])
        ref = DashedLine(ax.c2p(1, np.log10(res[0])), ax.c2p(len(res), np.log10(res[0]) + (len(res) - 1) *
                                                               np.log10(0.85)), color=HEAD, stroke_width=2)
        xt = VGroup(*[label(str(v), font_size=15, color=GREY_B).next_to(ax.c2p(v, -13), DOWN, buff=0.1)
                      for v in (10, 20, 30, 40, 50)])
        yt = VGroup(*[label(t, font_size=15, color=GREY_B).next_to(ax.c2p(0, v), LEFT, buff=0.1)
                      for v, t in ((0, "1"), (-6, r"$10^{-6}$"), (-12, r"$10^{-12}$"))])
        xl = label(r"iteration", font_size=17, color=GREY_B).next_to(xt, DOWN, buff=0.1)
        yl = label("$L_1$ iterate change, \\ log scale", font_size=17, color=GREY_B).next_to(ax, UP, buff=0.1
                                                                                             ).align_to(ax, LEFT)
        side = VGroup(
            flush(r"start uniform; \\ apply the equation to every page; \\ repeat", font_size=21, color=GREY_A),
            flush("$C_{k+1}\\le d C_k$ in $L_1$; \\ $0\\le d<1$ \\\\ dashed: first change $\\times d^{k-1}$", font_size=21, color=HEAD),
            flush(rf"{len(res)} rounds to $10^{{-12}}$, \\ each one pass over the {words(d['m'])} links", font_size=21,
                  color=YES),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.4).to_edge(RIGHT, buff=0.4)
        if side.width > 5.0:
            side.scale_to_fit_width(5.0).to_edge(RIGHT, buff=0.4)
        check=d['certificates'][0]
        fixed_point=VGroup(
            label(rf"checked stationarity residual: {check['stationarity_l1']:.2e}",font_size=18,color=YES),
            MathTex(r"\|r-r^*\|_1\le\frac{\|T(r)-r\|_1}{1-d}",font_size=27,color=HEAD),
        ).arrange(DOWN,buff=.16).move_to([4.0,-2.65,0])
        with self.voiceover(
            
            "So how do you find it? <bookmark mark='a'/> Give every page the same rank, apply the rule to all of "
            "them, and do it again. The green curve shows how much changes each time. <bookmark mark='b'/> Every "
            "round shrinks the change to at most eighty-five percent of the last. That's the dashed line, and we "
            "do better than it here. <bookmark mark='c'/> We checked the end result with separate code. It hardly "
            "moves when the rule is applied once more, and that tells us how far we can still be from the true "
            "answer."
        ) as vo:
            self.play(FadeIn(head), Create(ax), FadeIn(xt), FadeIn(yt), FadeIn(xl), FadeIn(yl), Create(line))
            vo.wait_until("a")
            self.play(FadeIn(side[0]))
            vo.wait_until("b")
            self.play(Create(ref), FadeIn(side[1]))
            vo.wait_until("c")
            self.play(FadeIn(side[2]),FadeIn(fixed_point))
        self.wait(0.3)
        self.clear_scene()

    def top(self):
        self.ask(r"Top ten by PageRank, \\ against top ten by incoming links. The same?", [r"identical",
                 r"overlapping, but different"], 1,
                 say="Rank the pages by PageRank, and by number of incoming links. Are the top tens the same?",
                 reveal="They overlap, but differ: a link from an important page counts for more.")
        d = load("pagerank")
        head = label(r"The top pages", font_size=34).to_edge(UP, buff=0.3)
        rows = [[str(u), f"{100 * r:.2f}\\%", words(deg)] for u, r, deg in d["top"][:8]]
        tab = grid_table([r"page", r"PageRank", r"incoming links"], rows, widths=[1.8, 2.6, 2.8], row_h=0.44,
                         font_size=20, colors=[[WHITE, YES, GREY_A]] * len(rows)).next_to(head, DOWN, buff=0.6).to_edge(LEFT, buff=0.6)
        side = VGroup(
            label(rf"{d['overlap_top10']} of the top ten by rank are in the top ten by links", font_size=21,
                  color=GREY_A),
            flush(r"on this synthetic web, \ where links grow by popularity, \\ rank mostly follows in-degree", font_size=21,
                  color=GREY_A),
            flush(r"on the real web it resisted cheap link counts: \\ a link from an important page is worth more",
                  font_size=21, color=YES),
            flush(r"spam farms then learned to fake importance: \\ ranking became an adversarial game \ (Part 47)",
                  font_size=20, color=HEAD),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.4).to_edge(RIGHT, buff=0.4)
        if side.width > 6.0:
            side.scale_to_fit_width(6.0).to_edge(RIGHT, buff=0.4)
        with self.voiceover(
            
            "Here are the top pages of our artificial web. <bookmark mark='a'/> How many of the top ten would you "
            "have found by simply counting links? This many. <bookmark mark='b'/> On this web the two go "
            "together, because new pages were made to link to popular ones. <bookmark mark='c'/> The difference "
            "is that a link from an important page is worth more. <bookmark mark='d'/> That's harder to fake, and "
            "people faked it all the same, by building farms of pages that link to each other. Real search "
            "engines need many more signals."
        ) as vo:
            self.play(FadeIn(head), FadeIn(tab))
            for mk, s in zip("abcd", side):
                vo.wait_until(mk)
                self.play(FadeIn(s))
        self.wait(0.3)
        self.clear_scene()
