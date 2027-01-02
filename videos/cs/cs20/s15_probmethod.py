from __future__ import annotations

import itertools
import math
import random

import numpy as np

from explainer import storyboard as B
from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs20.common import (CTRL, DATA, HEAD, LAM, NO, PART, YES, grid_table, load, mono, words)


def k_n(n, radius, center, colors=None):
    pts = [np.array([center[0] + radius * math.cos(math.pi / 2 + 2 * math.pi * i / n),
                     center[1] + radius * math.sin(math.pi / 2 + 2 * math.pi * i / n), 0]) for i in range(n)]
    edges = VGroup()
    for i, j in itertools.combinations(range(n), 2):
        c = colors[(i, j)] if colors else GREY_B
        edges.add(Line(pts[i], pts[j], stroke_width=1.6, color=c))
    dots = VGroup(*[Dot(p, radius=0.06, color=WHITE) for p in pts])
    return VGroup(edges, dots), pts


class ProbMethod(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.ramsey()
        self.table()

    def way_in(self):
        with self.voiceover(
            "A class has sat a test, and the teacher says only one thing. On average, there was less than one "
            "mistake per pupil. <bookmark mark='a'/> You haven't seen a single paper. <bookmark mark='b'/> But "
            "now you know that somebody made no mistakes at all. If everyone had made at least one, the average "
            "couldn't be that low. <bookmark mark='c'/> With that small remark you can prove that things exist, "
            "even if nobody has ever seen one."
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(picture("schoolhouse > clipboard"), r"less than one mistake, on average"),
                B.Panel(picture("!folder"), r"you haven't seen a paper"),
                B.Panel(picture("p1 > seal"), r"yet somebody got everything right"),
                B.Panel(picture("? > light_bulb"), r"it exists, unseen"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(14, r"The probabilistic method", r"Can you prove something exists without finding it?", lit=(1947, 2010), extra=((1947, r"Erd\H{o}s on Ramsey"), (2010, r"Moser--Tardos")), part=PART, said='Chapter fourteen. The probabilistic method.')

    def ramsey(self):
        d = load("probmethod")
        head = label(r"Colour every edge red or blue", font_size=34).to_edge(UP, buff=0.35)
        rng = random.Random(5)
        n = 17
        qr = {(x * x) % 17 for x in range(1, 17)}
        paley = {(i, j): (DATA if ((j - i) % 17) in qr else NO) for i, j in itertools.combinations(range(n), 2)}
        rand = {(i, j): (DATA if rng.random() < 0.5 else NO) for i, j in itertools.combinations(range(n), 2)}
        g1, _ = k_n(n, 1.7, (-3.4, -0.6), rand)
        g2, _ = k_n(n, 1.7, (3.4, -0.6), paley)
        c1 = label(rf"a random colouring of $K_{{17}}$: \ {d['k4_mean']:.0f} one-colour $K_4$'s on average",
                   font_size=19, color=GREY_A).next_to(g1, DOWN, buff=0.3)
        c2 = label(r"the Paley colouring: \ blue when $j - i$ is a square mod 17: \ none", font_size=19, color=YES
                   ).next_to(g2, DOWN, buff=0.3)
        q = label(r"Ramsey: \ every colouring of a big enough $K_n$ has a one-colour $K_k$. \ How big is big enough?",
                  font_size=21, color=WHITE).next_to(head, DOWN, buff=0.25)
        with self.voiceover(
            (
            f'Colour every edge of a complete graph red or blue. Frank Ramsey proved in 1930 that if the graph is big'
            f" enough, some k vertices have all their edges the same colour, whatever you do. <bookmark mark='a'/> "
            f'With four vertices, seventeen are not enough. On the left, a random colouring of the complete graph on '
            f'seventeen vertices: on average it has '
            f"{d['k4_mean']:.0f}"
            f" groups of four in a single colour. <bookmark mark='b'/> On the right, a clever colouring, blue exactly"
            f' when the difference of the two vertices is a square modulo seventeen, has none at all. Eighteen '
            f"vertices always contain one, so the Ramsey number R of four, four is eighteen. <bookmark mark='c'/> "
            f'Larger diagonal Ramsey numbers pose much harder questions. For growing k, random colorings provide a '
            f'powerful existence proof.'
        )
        ) as vo:
            self.play(FadeIn(head), FadeIn(q))
            vo.wait_until("a")
            self.play(Create(g1[0]), FadeIn(g1[1]), FadeIn(c1), run_time=2.0)
            vo.wait_until("b")
            self.play(Create(g2[0]), FadeIn(g2[1]), FadeIn(c2), run_time=2.0)
            vo.wait_until("c")
        self.wait(0.3)
        self.clear_scene()

    def table(self):
        self.ask(r"Erd\H{o}s showed big graphs exist with no large one-colour clique. \\ Did he build one?",
                 [r"yes", r"no: he showed a random colouring usually works"], 1,
                 say="Erdős proved that large colourings without big one-colour cliques exist. Did he construct one?",
                 reveal="No. He showed a random colouring works with positive probability, and nobody can build one as good.")
        d = load("probmethod")
        head = label(r"Erd\H{o}s (1947): \ count, \ don't construct", font_size=34).to_edge(UP, buff=0.35)
        lines = VGroup(
            label(r"colour each edge of $K_n$ by a fair coin; \ a given $k$-set is one colour with probability "
                  r"$2 \cdot 2^{-\binom{k}{2}}$", font_size=21, color=WHITE),
            MathTex(r"\mathbb{E}[\#\text{one-colour } K_k] = \binom{n}{k}\, 2^{1 - \binom{k}{2}} < 1 "
                    r"\quad\Longrightarrow\quad \text{some colouring has none}", font_size=32, color=YES),
            MathTex(r"n = \lfloor 2^{k/2} \rfloor \text{ works for } k \ge 3: \qquad R(k, k) > 2^{k/2}", font_size=32,
                    color=HEAD),
        ).arrange(DOWN, buff=0.3).next_to(head, DOWN, buff=0.4)
        sel = [r for r in d["ramsey"] if r["k"] in (4, 6, 8, 10, 12, 16, 20)]
        rows = [[str(r["k"]), words(r["floor"]), words(r["n"])] for r in sel]
        tab = grid_table([r"$k$", r"$2^{k/2}$", r"largest $n$ with $\mathbb{E} < 1$"], rows, widths=[1.0, 1.8, 4.0],
                         row_h=0.36, font_size=19, mono_cols=(), colors=[[GREY_A, HEAD, YES]] * len(rows))
        tab.next_to(lines, DOWN, buff=0.4).to_edge(LEFT, buff=1.0)
        side = VGroup(
            flush(r"explicit constructions matching the random \\ asymptotic scale remain open",
                  font_size=20, color=WHITE),
            flush(r"selected upper bounds: \ $(4-\varepsilon)^k$ (2023); \\ $3.8^{k+o(k)}$ (2024 preprint, revised 2026)", font_size=20, color=LAM),
            flush(r"dated source reports; \ no complete record survey; \\ upper and lower exponential scales still differ", font_size=20, color=HEAD),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.35).next_to(tab, RIGHT, buff=0.6)
        if side.get_right()[0] > 6.9:
            side.scale((6.9 - side.get_left()[0]) / side.width, about_edge=LEFT)
        with self.voiceover(
            (
            
            "In 1947 Paul Erdős turned the question round. How large can a graph be and still avoid this? "
            "<bookmark mark='a'/> Toss a coin for every edge. Pick any k points. The chance that all their edges "
            "get the same colour is tiny. You can see it here. <bookmark mark='b'/> Add that up over every group "
            "of k, and you have the average number of bad groups. If the average is below one, some colouring has "
            "none at all. It's the class with less than one mistake per pupil. <bookmark mark='c'/> That works "
            "for graphs up to about two to the power k over two. <bookmark mark='d'/> The table gives the exact "
            "sizes it proves. It tells you a good colouring exists. It doesn't show you one. <bookmark mark='e'/> "
            "Nobody knows how to write down one nearly as good. <bookmark mark='f'/> From the other side, four to "
            "the k stood for decades. In 2023 Campos, Griffiths, Morris and Sahasrabudhe got below it, and a "
            "later preprint claims three point eight. <bookmark mark='g'/> The gap is still enormous."
        )
        ) as vo:
            self.play(FadeIn(head))
            for mk, ln in zip("abc", lines):
                vo.wait_until(mk)
                self.play(FadeIn(ln, shift=UP * 0.1))
            vo.wait_until("d")
            self.play(FadeIn(VGroup(*tab.cells[0])), FadeIn(tab.rule),
                      LaggedStart(*[FadeIn(VGroup(*r)) for r in tab.cells[1:]], lag_ratio=0.2))
            for mk, s_ in zip("efg", side):
                vo.wait_until(mk)
                self.play(FadeIn(s_))
        self.wait(0.3)
        self.clear_scene()
