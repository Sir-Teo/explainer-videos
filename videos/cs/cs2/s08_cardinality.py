from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

import numpy as np

from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs2.common import ADV, CTRL, DATA, FUNC, HEAD, INF, LIMIT, NO, PART, YES, load


class Cardinality(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.rationals()
        self.cantor()

    def way_in(self):
        with self.voiceover(
            "A hotel has endless rooms, and every one is taken. A traveller walks in and asks for a bed. "
            "<bookmark mark='a'/> No problem, says the manager. Everyone moves one room along, and room one is "
            "free. <bookmark mark='b'/> David Hilbert used to tell this story. Full doesn't mean what you think "
            "when there is no last room. <bookmark mark='c'/> Now a bus pulls up, with one passenger for every "
            "fraction there is. Will they all fit?"
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(picture("hotel + p1"), r"full, and someone wants a bed"),
                B.Panel(B.row(B.say_(r'$1$', '#4CD98A', 120), B.arrow(), B.say_(r'$2$', '#5AC8FA', 120), B.arrow(), B.say_(r'$3$', '#5AC8FA', 120), B.arrow(), B.say_(r'$\cdots$', '#5AC8FA', 120), buff=0.45), r"everyone moves along one"),
                B.Panel(picture("door > door > door > ..."), r"there is no last room"),
                B.Panel(B.row(B.pic('bus', 3.0), B.say_(r'$\tfrac12\ \ \tfrac13\ \ \tfrac23\ \ \tfrac14\ \cdots$', '#FFD166', 90), buff=0.8), r"a passenger for every fraction"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(7, r"Sizes of infinity", r"When are two infinite sets the same size?", lit=(1874, 1891), part=PART, said="Chapter seven. Sizes of infinity.")

    # ------------------------------------------------------------------
    def rationals(self):
        self.ask(r"Fractions, \\ or whole numbers: \\ which are there more of?",
                 [r"fractions", r"whole numbers", r"exactly as many"], 2,
                 say="Between any two whole numbers lie infinitely many fractions. So which are there more of?",
                 reveal="Exactly as many. The listing pairs every fraction with one whole number.")
        d = load("rationals")
        cw = d["calkin_wilf"]
        head = label(r"Every positive fraction, \ exactly once", font_size=38).to_edge(UP, buff=0.3)
        rule = label(r"each $\tfrac{p}{q}$ has two children: \ $\tfrac{p}{p + q}$ \ and \ $\tfrac{p + q}{q}$",
                     font_size=30, color=CTRL).next_to(head, DOWN, buff=0.3)
        nodes = []
        levels = 4
        for k in range(2 ** levels - 1):
            lvl = int(np.floor(np.log2(k + 1)))
            i = k + 1 - 2 ** lvl
            n = 2 ** lvl
            x = (i - (n - 1) / 2) * (12.4 / n)
            y = 1.4 - lvl * 1.05
            p, q = cw[k]
            nodes.append(MathTex(rf"\tfrac{{{p}}}{{{q}}}", font_size=38 if lvl < 3 else 32,
                                 color=[HEAD, DATA, FUNC, INF][lvl]).move_to([x, y, 0]))
        edges = VGroup(*[Line(nodes[k].get_bottom(), nodes[c].get_top(), buff=0.08, color=GREY_D, stroke_width=1.5)
                         for k in range(2 ** (levels - 1) - 1) for c in (2 * k + 1, 2 * k + 2)])
        seq = MathTex(r",\ ".join(rf"\tfrac{{{p}}}{{{q}}}" for p, q in cw[:15]) + r",\ \dots", font_size=34,
                      color=GREY_A).to_edge(DOWN, buff=0.55)
        why = note(r"read the tree row by row: \ every positive rational appears once, \ in lowest terms \ "
                   r"(Calkin and Wilf, 2000)", font_size=22).next_to(seq, UP, buff=0.18)
        with self.voiceover(
            "Part 1 said the fractions can be listed. Here is a listing so neat it was only found in the year 2000. "
            "<bookmark mark='a'/> Start with one over one. Every fraction p over q has two children: p over p plus q, "
            "and p plus q over q. <bookmark mark='b'/> The tree grows: one half and two; one third, three halves, two "
            "thirds, three. <bookmark mark='c'/> Neil Calkin and Herbert Wilf proved that every positive fraction "
            "appears in this tree exactly once, already in lowest terms. So reading it row by row lists them all, with "
            "no repeats: a bijection between the natural numbers and the positive rationals. There are exactly as many "
            "fractions as whole numbers."
        ) as vo:
            self.play(FadeIn(head))
            vo.wait_until("a")
            self.play(FadeIn(rule), FadeIn(nodes[0]))
            vo.wait_until("b")
            for lvl in range(1, levels):
                ks = range(2 ** lvl - 1, 2 ** (lvl + 1) - 1)
                es = [edges[(k - 1)] for k in ks]
                self.play(*[Create(e) for e in es], *[FadeIn(nodes[k], shift=DOWN * 0.15) for k in ks], run_time=1.0)
            vo.wait_until("c")
            self.play(FadeIn(why), Write(seq), run_time=2.0)
        self.wait(0.3)
        self.clear_scene()



    # ------------------------------------------------------------------
    def cantor(self):
        def table(mark=False):
            # each element and its subset; the ones that miss themselves are lit
            g = VGroup()
            for i, (e, s, own) in enumerate((("a", r"\{a, c\}", 1), ("b", r"\{a\}", 0), ("c", r"\{\,\}", 0), ("d", r"\{a, b, c, d\}", 1))):
                c = ADV if mark and not own else GREY_C if mark else DATA
                y = -0.95 * i
                g.add(MathTex(e, font_size=76, color=c).move_to([0, y, 0]), Arrow([0.4, y, 0], [1.5, y, 0], buff=0, stroke_width=6, color=GREY_B), MathTex(s, font_size=76, color=c if mark else FUNC).move_to([1.9, y, 0], aligned_edge=LEFT))
            return g
        with self.voiceover(
            "Part 1's diagonal argument proves something more general. <bookmark mark='a'/> Take any set, and any way of "
            "assigning to each element a subset. Here, a goes to a and c; b to a alone; c to the empty set; d to "
            "everything. <bookmark mark='b'/> Collect the elements that are not in their own subset: b and c. Call it D. "
            "<bookmark mark='c'/> Could D be anyone's subset? If D were f of x, then x would be in D exactly when it is "
            "not. So no assignment hits every subset: the subsets of any set always outnumber its elements. "
            "<bookmark mark='d'/> Apply it again and again, and there is a tower of ever larger infinities, with no top. "
            "The same move, the diagonal, is what proved the halting problem undecidable, and Part 25 uses it once more "
            "to prove that some problems need more time than others."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.row(pix.cells(("a", "b", "c", "d"), color=DATA, side=1.2, size=64), pix.math("<", INF, 150), pix.math(r"\mathcal{P}", INF, 190), buff=0.8), r"a set, against all of its subsets", HEAD),
                B.Panel(table(), r"give every element a subset", FUNC),
                B.Panel(B.row(table(True), B.arrow(), pix.math(r"D = \{b, c\}", ADV, 110), buff=0.6), r"collect those not in their own", ADV),
                B.Panel(B.row(pix.math(r"x \in D", ADV, 120), pix.math(r"\Longleftrightarrow", WHITE, 90), pix.math(r"x \notin D", ADV, 120), pix.cross(1.1), buff=0.6), r"if $D$ were the subset of some $x$", NO),
                B.Panel(pix.math(r"|\mathbb{N}| < |\mathcal{P}(\mathbb{N})| < |\mathcal{P}(\mathcal{P}(\mathbb{N}))| < \cdots", INF, 110), r"a tower of infinities, with no top", INF),
            ])
        self.clear_scene()
