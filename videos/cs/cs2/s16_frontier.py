from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

import numpy as np

from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs2.common import (ADV, COST, CTRL, DATA, FUNC, HEAD, HIST, INF, LIMIT, NO, PART, YES, fmt, load, say)

RED, BLUE = NO, DATA


def ring(n, r=1.6):
    return [np.array([r * np.cos(np.pi / 2 - 2 * np.pi * k / n), r * np.sin(np.pi / 2 - 2 * np.pi * k / n), 0])
            for k in range(n)]


class Frontier(WatchScene):
    """The research tier (videos/cs/SYLLABUS.md 1.1): Ramsey numbers, from the pigeonhole principle to the 2023
    exponential improvement, and the open problem of building what the probabilistic method proves exists."""

    def construct(self):
        self.card()
        self.way_in()
        self.party()
        self.bounds()
        self.breakthrough()
        self.explicit()

    def way_in(self):
        with self.voiceover(
            "Look up on a clear night. There's a bear, and a hunter, and a plough. <bookmark mark='a'/> Nobody "
            "put them there. The stars are scattered with no plan at all. <bookmark mark='b'/> But there are so "
            "many of them that some have to line up into something. <bookmark mark='c'/> Is that just our "
            "imagination? Or does enough of anything force a pattern to appear, whether it wants one or not?"
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(picture("bear + star*3"), r"a bear in the stars"),
                B.Panel(VGroup(*[Dot([0.24 * k - 3.1, ((k * 37) % 23) / 7 - 1.6, 0], radius=0.07 + 0.04 * (k % 3), color='#E9EDF3') for k in range(27)]), r"scattered with no plan"),
                B.Panel(B.row(pix.path([(-2.4, 0.9), (-1.5, 1.0), (-0.7, 0.6), (0, 0.2), (0.3, -0.8), (1.7, -0.8), (1.9, 0.3), (0, 0.2)], color='#FFD166', dots=True)), r"some line up into something"),
                B.Panel(picture("graph > ?"), r"is some order unavoidable?"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(15, r"Frontier: \ order in chaos", r"How big must a party be?", lit=(1930, 1947, 2023), part=PART, extra=((1930, r"Ramsey's theorem"), (1947, r"Erd\H{o}s: the probabilistic method"),
                                              (2023, r"$R(k) < (4 - \varepsilon)^k$")), said="Chapter fifteen. Frontier: order in chaos.")

    # ------------------------------------------------------------------
    def party(self):
        self.ask(r"The smallest party that guarantees \\ three mutual friends or three mutual strangers?",
                 [r"5", r"6", r"9"], 1,
                 say="How big must a party be to guarantee three mutual friends or three mutual strangers?",
                 reveal="Six. Five people can avoid both.")
        r = load("ramsey")
        head = label(r"Three friends or three strangers", font_size=36).to_edge(UP, buff=0.3)
        p5 = ring(5)
        k5 = VGroup(*[Line(p5[a], p5[b], color=RED if (b - a) % 5 in (1, 4) else BLUE, stroke_width=4)
                      for a in range(5) for b in range(a + 1, 5)])
        d5 = VGroup(*[Dot(p, radius=0.09, color=WHITE) for p in p5])
        g5 = VGroup(k5, d5).move_to(LEFT * 4.0 + DOWN * 0.2)
        l5 = label(r"five people: \ no three all friends \ (red), \\ no three all strangers \ (blue)", font_size=20,
                   color=GREY_A).next_to(g5, DOWN, buff=0.3)
        p6 = [p + RIGHT * 2.6 + DOWN * 0.2 for p in ring(6)]
        v = p6[0]
        spokes = VGroup(*[Line(v, p6[k], color=RED if k in (1, 2, 4) else BLUE, stroke_width=4) for k in range(1, 6)])
        d6 = VGroup(*[Dot(p, radius=0.09, color=WHITE) for p in p6])
        steps = VGroup(
            label(r"five edges at one person, \ two colours: \ three share a colour \ (pigeonhole)", font_size=20,
                  color=CTRL),
            label(r"if any two of those three are red, \ a red triangle; \ if none are, \ a blue one", font_size=20,
                  color=CTRL),
            label(rf"checked: \ all $2^{{15}} = 32{{,}}768$ colourings of six people: \ {fmt(r['good6'])} escape",
                  font_size=20, color=YES),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.18).to_edge(DOWN, buff=0.35).shift(RIGHT * 1.6)
        tri = VGroup(Line(p6[1], p6[2], color=BLUE, stroke_width=4), Line(p6[2], p6[4], color=BLUE, stroke_width=4),
                     Line(p6[1], p6[4], color=BLUE, stroke_width=4))
        res = MathTex(r"R(3, 3) = 6", font_size=44, color=HEAD).move_to(RIGHT * 2.6 + UP * 2.4)
        with self.voiceover(
            "Part 2's pigeons lead straight to an open frontier. Among any six people, either three all know each "
            "other or three are all strangers; five people are not enough. <bookmark mark='a'/> Here are five, with "
            "friendship in red and strangers in blue: the red pentagon and the blue star contain no triangle of either "
            "colour. <bookmark mark='b'/> With six, pick one person. Five edges, two colours: by the pigeonhole "
            "principle, three of them share a colour, say red. <bookmark mark='c'/> If any two of those three people "
            "are friends, they make a red triangle with the first; if no two are, the three of them are a blue "
            "triangle. <bookmark mark='d'/> A computer agrees: of all thirty-two thousand ways to colour six people's "
            "relationships, not one escapes. Frank Ramsey proved in 1930 that this happens for any size: for every k "
            "there is a number R of k, a party size where k mutual friends or k mutual strangers are forced. Complete "
            "disorder is impossible."
        ) as vo:
            self.play(FadeIn(head))
            vo.wait_until("a")
            self.play(Create(k5), FadeIn(d5), FadeIn(l5), run_time=2.0)
            vo.wait_until("b")
            self.play(FadeIn(d6), Create(spokes), FadeIn(steps[0]))
            vo.wait_until("c")
            self.play(FadeIn(steps[1]), Create(tri))
            vo.wait_until("d")
            self.play(FadeIn(steps[2]), Write(res))
        self.wait(0.3)
        self.clear_scene()


    # ------------------------------------------------------------------
    def bounds(self):
        def k6():
            # six people, every pair joined in one of two colours
            p = [1.35 * np.array([np.cos(a), np.sin(a), 0]) for a in np.arange(6) * PI / 3]
            g = VGroup(*[Line(p[i], p[j], stroke_width=5, color=DATA if (i * j + i + j) % 3 else NO) for i in range(6) for j in range(i + 1, 6)])
            return g.add(*[Dot(q, radius=0.15, color=WHITE) for q in p])
        with self.voiceover(
            "For large k, two bounds from Paul Erdős have stood for most of a century. <bookmark mark='a'/> The upper "
            "one, with George Szekeres in 1935, is an induction of the kind Part 2 taught: R of k and l is at most R of "
            "k minus one and l, plus R of k and l minus one, which solves to a binomial coefficient, less than four to "
            "the k. <bookmark mark='b'/> The lower one, from 1947, founded the probabilistic method. Colour every "
            "relationship by tossing a coin, and count the expected number of one-colour groups of k, by linearity of "
            "expectation. Below two to the k over two people, that expectation is less than one, so some colouring has "
            "no such group at all. <bookmark mark='c'/> So R of k lies between root two to the k and four to the k: "
            "an exponential gap, and for seventy-five years nobody could move either end by an exponential factor."
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(B.row(B.named(label(r"Erd\H{o}s", font_size=110, color=HEAD), r"two bounds on $R(k)$", GREY_A, 56), buff=0), r"and they stood for most of a century", HEAD),
                B.Panel(pix.over(pix.math(r"R(k, \ell) \le R(k-1, \ell) + R(k, \ell-1)", YES, 100), pix.math(r"R(k) < 4^k", YES, 140), buff=0.6), r"above, 1935: by induction", YES),
                B.Panel(B.row(D.coin(0.9), B.arrow(), k6(), B.arrow(), pix.math(r"R(k) > 2^{k/2}", DATA, 110), buff=0.5), r"below, 1947: colour each line by a coin toss", DATA),
                B.Panel(pix.math(((r"\sqrt{2}^{\,k}", DATA), (r"\;<\; R(k) \;<\; ", WHITE), (r"4^k", YES)), size=170), r"a vast gap, and nobody could move either end", HEAD),
            ])
        self.clear_scene()

    # ------------------------------------------------------------------
    def breakthrough(self):
        with self.voiceover(
            
            "Then, in 2023, the upper end moved. <bookmark mark='a'/> For decades people had only managed to "
            "shave a little off. <bookmark mark='b'/> In March 2023 four mathematicians, Marcelo Campos, Simon "
            "Griffiths, Robert Morris and Julian Sahasrabudhe, proved that R of k is less than four minus a small "
            "epsilon, all to the k. It was the first exponential improvement since 1935, and it came from growing "
            "a structure they called a book. <bookmark mark='c'/> A year later another team sharpened the "
            "argument to three point eight to the k. The lower bound hasn't moved by an exponential factor since "
            "1947. <bookmark mark='d'/> And even the small cases are brutally hard. For five people who all know "
            "each other, the answer is somewhere from forty-three to forty-six. Erdős liked to say: if aliens "
            "demanded R of five or they'd destroy the Earth, we should set every computer to work on it. If they "
            "asked for R of six, we should try to destroy the aliens."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.row(B.named(pix.math(r"4^k", GREY_A, 180), r"since 1935", GREY_A, 56), B.arrow(), pix.math("?", HEAD, 190), buff=0.9), r"2023: the upper end moves", HEAD),
                B.Panel(B.row(pix.math(r"4^k", GREY_B, 170), B.arrow(), pix.math(r"\frac{4^k}{\text{a little}}", GREY_A, 120), buff=0.9), r"for decades, only shavings", HIST),
                B.Panel(B.row(pix.math(r"(4 - \varepsilon)^k", HEAD, 180), D.book(1.8, YES), buff=1.0), r"the first real gain, by growing a ``book''", YES),
                B.Panel(B.row(pix.math(r"3.8^{\,k}", YES, 200), buff=0), r"and a year later, sharper still", YES),
                B.Panel(B.row(pix.math(r"43 \le R(5) \le 46", HEAD, 130), pix.math(r"R(6) = \,?", NO, 130), buff=1.1), r"five people: not even that is known", HIST),
            ])
        self.clear_scene()

    # ------------------------------------------------------------------
    def explicit(self):
        r = load("ramsey")
        head = label(r"Proved to exist, \ but where?", font_size=36).to_edge(UP, buff=0.3)
        pal = r["paley"]
        ax = Axes(x_range=[0, 400, 100], y_range=[0, 20, 5], x_length=6.0, y_length=3.8, tips=False,
                  axis_config={"color": GREY_C, "font_size": 16, "include_numbers": True}).move_to(LEFT * 2.6 + DOWN * 0.4)
        xl = note(r"prime $q$", font_size=18).next_to(ax, DOWN, buff=0.3)
        yl = note(r"largest group of friends in the Paley graph", font_size=18).next_to(ax, UP, buff=0.1).align_to(
            ax, LEFT)
        dots = VGroup(*[Dot(ax.c2p(p["q"], p["omega"]), radius=0.05, color=HEAD) for p in pal])
        qs = np.linspace(5, 400, 80)
        rnd = VMobject(color=DATA, stroke_width=2.5).set_points_as_corners([ax.c2p(q, 2 * np.log2(q)) for q in qs])
        sq = VMobject(color=GREY_B, stroke_width=2).set_points_as_corners([ax.c2p(q, np.sqrt(q)) for q in qs])
        lr = label(r"$2 \log_2 q$: \ a random colouring", font_size=18, color=DATA).next_to(ax.c2p(400, 2 * np.log2(400)),
                                                                                        DOWN, buff=0.15).shift(LEFT * 0.9)
        ls = label(r"$\sqrt{q}$: \ what can be proved", font_size=18, color=GREY_B).next_to(ax.c2p(290, np.sqrt(290)),
                                                                                         UP + LEFT, buff=0.1)
        side = VGroup(
            flush(r"the probabilistic method proves good colourings exist \\ without saying where any of them is",
                  font_size=20, color=GREY_A),
            flush(r"an \textit{explicit} colouring, \ built by a rule, \\ as good as a random one: \ open since 1947",
                  font_size=20, color=LIMIT),
            flush(r"Paley graphs look random: \ their cliques grow \\ like $\log q$ in every case computed, \ but the "
                  r"best \\ proved bound is about $\sqrt{q}$", font_size=20, color=HEAD),
            flush(r"the same question drives randomness extractors \\ and pseudorandomness \ (Parts 20, 27)",
                  font_size=20, color=GREY_B),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.3).to_edge(RIGHT, buff=0.3)
        with self.voiceover(
            
            "The lower bound hides a deeper puzzle. <bookmark mark='a'/> Erdős proved that good colourings exist, "
            "for two to the k over two people, with no large group all in one colour. But he didn't point to a "
            "single one. <bookmark mark='b'/> Nobody knows a rule for building one that does as well as tossing "
            "coins. That has been open since 1947. <bookmark mark='c'/> The natural candidates are called Paley "
            "graphs. We computed the largest group of friends in each of them, up to four hundred people. It's "
            "never above nine, about what coin tosses would give. But the best anyone can prove is around the "
            "square root, near twenty at four hundred. That's far from the truth we see. <bookmark mark='d'/> "
            "Making disorder on purpose is surprisingly hard. It's the same problem as squeezing good randomness "
            "out of a bad source, and it's this part's research problem."
        ) as vo:
            self.play(FadeIn(head), FadeIn(side[0]))
            vo.wait_until("b")
            self.play(FadeIn(side[1]))
            vo.wait_until("c")
            self.play(Create(ax), FadeIn(xl), FadeIn(yl))
            self.play(LaggedStart(*[FadeIn(d) for d in dots], lag_ratio=0.05), Create(rnd), FadeIn(lr), Create(sq),
                      FadeIn(ls), run_time=2.5)
            self.play(FadeIn(side[2]))
            vo.wait_until("d")
            self.play(FadeIn(side[3]))
        self.wait(0.3)
        self.clear_scene()
