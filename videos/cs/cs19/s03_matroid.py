from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as SB
from explainer.cs import pics as pix

import numpy as np

from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs19.common import (BG, CODE, COST, CTRL, DATA, FUNC, HEAD, LAM, NO, PART, YES, draw_graph, load,
                                   mono, words)


class Matroid(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.axioms()
        self.theorem()
        self.matching()

    def way_in(self):
        with self.voiceover(
            "You're on a hillside in thick fog, and you want to reach the top. So you always step uphill. "
            "<bookmark mark='a'/> On one hill, that takes you to the summit every time. <bookmark mark='b'/> On "
            "another, you end up on a little bump, with the real summit somewhere in the fog. <bookmark "
            "mark='c'/> What is it about the first hill that makes it safe?"
        ) as vo:
            SB.storyboard(self, vo, "abc", [
                SB.Panel(picture("cloud > steps"), r"always one step up"),
                SB.Panel(SB.plot((lambda x: 0.1 + 3.2 * x * (1 - x), '#4CD98A')), r"here, up always means the top"),
                SB.Panel(picture("two_humps"), r"here, it may not"),
                SB.Panel(SB.row(SB.plot((lambda x: 0.1 + 3.2 * x * (1 - x), '#4CD98A'), w=3.6, h=2.2), SB.say_(r'?', '#FFD166', 170), buff=0.8), r"what makes a hill safe?"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(2, r"When greedy is right: \ matroids", r"What structure makes greedy optimal?", lit=(1971,), extra=((1935, r"Whitney: \ matroids"), (1971, r"Edmonds: \ the greedy "
                                                                                       r"theorem")), part=PART, said="Chapter two. When greedy is right: matroids.")

    def axioms(self):
        head = label(r"Independence, \ abstracted \ (Whitney, \ 1935)", font_size=34).to_edge(UP, buff=0.3)
        ax = VGroup(
            label(r"a ground set $E$, \ and a family of \textbf{independent} subsets:", font_size=23, color=GREY_A),
            label(r"1. \ the empty set is independent", font_size=22, color=GREY_A),
            label(r"2. \ subsets of independent sets are independent", font_size=22, color=GREY_A),
            label(r"3. \ \textbf{exchange}: \ if $|A| < |B|$, \ some $x \in B \setminus A$ keeps $A \cup \{x\}$ "
                  r"independent", font_size=22, color=YES),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.26).next_to(head, DOWN, buff=0.5).to_edge(LEFT, buff=0.7)
        ex = VGroup(
            label(r"\textbf{vectors}: \ linearly independent sets \ (where the name comes from)", font_size=21,
                  color=DATA),
            label(r"\textbf{forests}: \ edge sets with no cycle \ (the graphic matroid)", font_size=21, color=HEAD),
            label(r"\textbf{small sets}: \ any $k$ or fewer elements", font_size=21, color=LAM),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.22).to_edge(DOWN, buff=0.6).to_edge(LEFT, buff=0.7)
        # forests: a small graph with an independent set growing
        pos = {0: (2.6, 0.6), 1: (4.2, 1.3), 2: (5.8, 0.6), 3: (3.0, -1.0), 4: (5.4, -1.0)}
        E = [(0, 1), (1, 2), (0, 3), (3, 4), (2, 4), (1, 3), (1, 4)]
        g, nodes, es = draw_graph(pos, E, r=0.2, font=14)
        g.shift(DOWN * 0.1)
        A = [(0, 1), (3, 4)]
        B = [(0, 3), (1, 2), (2, 4)]
        with self.voiceover(
            
            "In 1935 Hassler Whitney noticed the same pattern in very different places. <bookmark mark='a'/> Take "
            "a set of things, and call some of its groups independent. Three rules must hold. The empty group is "
            "independent. <bookmark mark='b'/> Take something away from an independent group, and it stays "
            "independent. <bookmark mark='c'/> And the exchange rule: if one independent group is smaller than "
            "another, it can always borrow something from the larger one and still be independent. <bookmark "
            "mark='d'/> Independent vectors obey these rules. That's where the name matroid comes from. <bookmark "
            "mark='e'/> So do edges in a graph, as long as they close no cycle. Here the two blue edges can take "
            "a green one without closing a loop. <bookmark mark='f'/> And so, trivially, do all groups of at most "
            "k things."
        ) as vo:
            self.play(FadeIn(head), FadeIn(g))
            for mk, a in zip("abc", ax[:2]):
                vo.wait_until(mk)
                self.play(FadeIn(a))
            vo.wait_until("c")
            self.play(FadeIn(ax[2:]))
            vo.wait_until("d")
            self.play(FadeIn(ex[0]))
            vo.wait_until("e")
            self.play(FadeIn(ex[1]), *[es[e].animate.set_color(DATA).set_stroke(width=5) for e in A],
                      *[es[e].animate.set_color(YES).set_stroke(width=5) for e in B])
            self.play(Indicate(es[(1, 2)], color=WHITE))
            vo.wait_until("f")
            self.play(FadeIn(ex[2]))
        self.wait(0.3)
        self.clear_scene()

    def theorem(self):
        d = load("matroid")
        def row_down(*bars):
            return VGroup(*[Rectangle(width=0.95, height=h, stroke_width=0, fill_color=c, fill_opacity=0.9) for h, c in bars]).arrange(RIGHT, buff=0.2, aligned_edge=DOWN)
        with self.voiceover(
            
            "Now give everything a weight, and look for the heaviest independent group. <bookmark mark='a'/> "
            "Greedy goes from heavy to light, and keeps each one that fits. That's for weights of zero or more. "
            "If some are negative, leave those out. <bookmark mark='b'/> The theorem: greedy is right for every "
            "choice of such weights exactly when the structure is a matroid. <bookmark mark='c'/> To see why, put "
            "greedy's picks and a best answer side by side, heaviest first. <bookmark mark='d'/> Suppose the best "
            "answer pulls ahead at some point. The exchange rule says something at least that heavy was still "
            "free for greedy. <bookmark mark='e'/> But greedy would already have taken it. So that never happens. "
            "<bookmark mark='f'/> On the edges of a graph this gives the heaviest forest. Kruskal's method runs "
            "the same idea from light to heavy. We checked greedy against every possible answer on four hundred "
            "graphs."
        ) as vo:
            SB.storyboard(self, vo, "abcdef", [
                SB.Panel(SB.row(pix.box(r"greedy works", YES, 64), pix.math(r"\iff", WHITE, 110), pix.box(r"matroid", HEAD, 64), buff=0.6), r"when is the greedy choice safe?", HEAD),
                SB.Panel(row_down((3.0, YES), (2.4, YES), (1.9, GREY_D), (1.3, YES), (0.7, GREY_D)), r"heaviest first; keep it if you still can", GREY_A),
                SB.Panel(SB.row(pix.math(r"\text{for every weighting}", GREY_A, 80), pix.math(r"\iff", WHITE, 110), pix.box(r"matroid", HEAD, 76), buff=0.5), r"Rado, 1957; Edmonds, 1971", YES),
                SB.Panel(pix.over(pix.cells(("$g_1$", "$g_2$", "$g_3$", "$g_4$"), color=YES, side=1.25, size=60), pix.cells(("$o_1$", "$o_2$", "$o_3$", "$o_4$"), color=LAM, side=1.25, size=60), buff=0.35), r"greedy's choice, and the best, in order", GREY_A),
                SB.Panel(pix.over(pix.cells(("$g_1$", "$g_2$", "$g_3$", ""), color=YES, colors=[YES, YES, NO, GREY_D], side=1.25, size=60), pix.cells(("$o_1$", "$o_2$", "$o_3$", ""), colors=[LAM, LAM, HEAD, GREY_D], side=1.25, size=60), buff=0.35), r"suppose $o_3$ is heavier than $g_3$", GREY_A),
                SB.Panel(SB.row(pix.math(r"x", HEAD, 170), SB.arrow(), pix.cells(("$g_1$", "$g_2$", ""), color=YES, side=1.25, size=60), buff=0.7), r"something that heavy still fitted: greedy had it", HEAD),
                SB.Panel(SB.row(pix.graph({"a": (-1.6, 1), "b": (0.2, 1.3), "c": (1.6, 0.2), "d": (0.2, -1.2), "e": (-1.6, -0.9)}, ["ab", "bc", "cd", "de", "ea", "bd", "ad"], hot=("ab", "bc", "bd", "de"), hue=LAM), SB.named(SB.say_(f"{d['forest_ok']}/{d['trials']}", LAM, 120), r"random graphs", GREY_A, 52), buff=1.2), r"forests: greedy was best every time", LAM),
            ])
        self.clear_scene()

    def matching(self):
        self.ask(r"A path with edge weights 2, 3, 2. \\ Greedy matching takes the 3 first. Optimal?", [r"yes",
                 r"no: 4 was possible"], 1,
                 say="Three edges in a row, weighing two, three and two. Greedy takes the three. Is that the best matching?",
                 reveal="No. The two outer edges together weigh four. Matchings aren't a matroid.")
        d = load("matroid")
        head = label(r"Matchings are not a matroid", font_size=34).to_edge(UP, buff=0.3)
        pos = {"a": (-5.6, 0.6), "b": (-3.8, 0.6), "c": (-2.0, 0.6), "d": (-0.2, 0.6)}
        w = {("a", "b"): 2, ("b", "c"): 3, ("c", "d"): 2}
        g, nodes, es = draw_graph(pos, list(w), weights=w, r=0.26)
        gl = label(rf"greedy takes the 3: \ total {d['path_greedy']:.0f}", font_size=22, color=NO).move_to([-2.9, -0.5, 0])
        bl = label(rf"best: \ both 2s, \ total {d['path_best']:.0f}", font_size=22, color=YES).next_to(gl, DOWN,
                                                                                                    buff=0.25)
        pts = VGroup(
            flush(r"matchings fail the exchange rule: \\ $\{bc\}$ cannot borrow from $\{ab, cd\}$", font_size=21,
                  color=GREY_A),
            flush(rf"on {d['trials']} random graphs: \\ greedy matching optimal {d['match_ok']} times, \\ "
                  rf"worst {100 * d['match_worst']:.0f}\% of the best", font_size=21, color=HEAD),
            flush('nonnegative weights: at least half; \\\\ each chosen edge receives at most two charges', font_size=21, color=LAM),
            flush(r"exact matching needs more: \\ augmenting paths \ (Part 18; \ Edmonds, \ 1965)", font_size=21,
                  color=GREY_B),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.35).to_edge(RIGHT, buff=0.5)
        with self.voiceover(
            
            
            "Now pair people up, so that nobody is in two pairs. <bookmark mark='a'/> Greedy takes the middle "
            "edge, worth three, and that blocks both neighbours. <bookmark mark='b'/> The two outer edges are "
            "worth four together. And the middle edge can't borrow either of them, so the exchange rule fails. "
            "<bookmark mark='c'/> On these four hundred random graphs, this is how often greedy was right, and "
            "how bad its worst case was. <bookmark mark='d'/> It never gets less than half of the best. Each edge "
            "it missed was blocked by one at least as heavy, and one edge can only block two. <bookmark "
            "mark='e'/> To get the very best pairing every time, you need a method that can change its mind about "
            "earlier choices."
        ) as vo:
            self.play(FadeIn(head), FadeIn(g))
            vo.wait_until("a")
            self.play(es[("b", "c")].animate.set_color(NO).set_stroke(width=6), FadeIn(gl))
            vo.wait_until("b")
            self.play(es[("a", "b")].animate.set_color(YES).set_stroke(width=6),
                      es[("c", "d")].animate.set_color(YES).set_stroke(width=6), FadeIn(bl), FadeIn(pts[0]))
            vo.wait_until("c")
            self.play(FadeIn(pts[1]))
            vo.wait_until("d")
            self.play(FadeIn(pts[2]))
            vo.wait_until("e")
            self.play(FadeIn(pts[3]))
        self.wait(0.3)
        self.clear_scene()
