from __future__ import annotations

import numpy as np

from explainer import storyboard as B
from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs17.common import (BG, CODE, COST, CTRL, DATA, FUNC, HEAD, LAM, NO, PART, YES, bst_children,
                                   draw_tree, grid_table, load, mono, words)


class Bst(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.search()
        self.random()
        self.bijection()

    def way_in(self):
        with self.voiceover(
            "Think of an animal, and I'll ask whether it's bigger than a dog. <bookmark mark='a'/> With good "
            "questions, each answer throws away about half of the animals. <bookmark mark='b'/> But if I start "
            "with a bug, then a bee, and work my way up, we'll be here all day. <bookmark mark='c'/> Now suppose "
            "nobody plans it: the first animal through the door becomes the first question. How long will the "
            "game last?"
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(picture("dog > horse"), r"is it bigger than this?"),
                B.Panel(picture("pie:50"), r"each answer halves what's left"),
                B.Panel(picture("bug > bee > dog > horse"), r"or creep up one at a time"),
                B.Panel(picture("door > ?"), r"first through the door, first question"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(5, r"Binary search trees", r"What if we need the keys in order?", lit=(1960,), extra=((1960, r"Windley, \ Booth and Colin, \ Hibbard"),), part=PART, said="Chapter five. Binary search trees.")

    def search(self):
        d = load("bst")
        head = label(r"Smaller to the left, \ larger to the right", font_size=34).to_edge(UP, buff=0.3)
        root, ch = bst_children(d["small"])
        tree, nodes, edges = draw_tree(root, ch, dx=7.0, dy=1.0)
        tree.next_to(head, DOWN, buff=0.6)
        path = [50, 30, 40, 45]
        pts = VGroup(
            label(r"find 45: \ compare, \ go left or right, \ one level per step", font_size=22, color=GREY_A),
            label(r"an in-order walk lists the keys sorted: \ range queries, \ predecessor, \ successor", font_size=22,
                  color=YES),
            label(r"cost: \ the depth of the key, \ and the depth depends on the order of insertion", font_size=22,
                  color=HEAD),
        ).arrange(DOWN, buff=0.2).to_edge(DOWN, buff=0.4)
        with self.voiceover(
            "Hash tables give up order: they cannot list keys alphabetically, or find the next key after "
            "a given one. <bookmark mark='a'/> A binary search tree keeps it. Each node holds a key, with"
            " smaller keys in its left subtree and larger ones in its right. <bookmark mark='b'/> To find"
            " a key, start at the root, compare, and go left or right: one level per comparison. "
            "<bookmark mark='c'/> And walking the tree left, node, right lists every key in sorted order,"
            " so the tree also answers range queries and finds neighbours. <bookmark mark='d'/> The cost "
            "of a find is the depth of the key, and the shape of the tree depends entirely on the order "
            "the keys arrived in."
        ) as vo:
            self.play(FadeIn(head))
            vo.wait_until("a")
            self.play(Create(edges), LaggedStart(*[FadeIn(n) for n in nodes.values()], lag_ratio=0.08), run_time=2)
            vo.wait_until("b")
            self.play(FadeIn(pts[0]))
            for k in path:
                self.play(nodes[k][0].animate.set_stroke(HEAD, width=4), run_time=0.45)
            vo.wait_until("c")
            self.play(FadeIn(pts[1]))
            vo.wait_until("d")
            self.play(FadeIn(pts[2]))
        self.wait(0.3)
        self.clear_scene()

    def random(self):
        self.ask(r"A binary search tree from $n$ keys in random order. \\ A typical depth?", [r"about $n/2$",
                 r"about $2 \ln n$", r"exactly $\log_2 n$"], 1,
                 say="Insert n keys into a binary search tree in random order. About how deep is a typical node?",
                 reveal="About two natural log n: the same sum as quicksort's comparisons.")
        d = load("bst")
        head = label(r"Random insertion order", font_size=34).to_edge(UP, buff=0.3)
        rows = [[words(r["n"]), f"{r['depth']:.2f}", f"{r['theory']:.2f}", f"{r['height']:.1f}",
                 f"{r['lg']:.1f}"] for r in d["rows"]]
        tab = grid_table([r"$n$", r"average depth", r"$2(1 + \tfrac1n)H_n - 4$", r"height (edges)", r"$\lg n$"], rows,
                         widths=[2.0, 2.4, 3.6, 1.8, 1.6], row_h=0.48, font_size=20).next_to(head, DOWN, buff=0.5)
        pts = VGroup(
            label(r"the average depth is $2 \ln n + O(1) \approx 1.39 \lg n$: \ only 39\% worse than perfectly "
                  r"balanced", font_size=22, color=YES),
            label(r"the height, \ the worst key, \ is about $4.311 \ln n$ \ (Devroye, \ 1986)", font_size=21,
                  color=GREY_A),
            label(rf"but insert the keys in sorted order: \ a path of edge depth {words(d['sorted_height'] - 1)} for 1,000 "
                  r"keys", font_size=22, color=NO),
        ).arrange(DOWN, buff=0.22).next_to(tab, DOWN, buff=0.45)
        with self.voiceover(
            
            "If the keys arrive in random order, the tree is usually shallow. <bookmark mark='a'/> The table "
            "shows the average depth of a key, counting the root as zero. The formula beside it is exact, "
            "averaged over every possible order. <bookmark mark='b'/> For large n it grows like two natural log "
            "n. That's about thirty-nine percent deeper than a perfectly balanced tree. <bookmark mark='c'/> The "
            "very deepest key is further down, but it too grows only with the logarithm. <bookmark mark='d'/> Now "
            "insert the keys in sorted order. Each one goes to the right of the last, and a thousand keys make a "
            "chain nine hundred and ninety-nine links deep. Nothing in a plain search tree stops that."
        ) as vo:
            self.play(FadeIn(head))
            vo.wait_until("a")
            self.play(FadeIn(tab))
            for mk, p in zip("bcd", pts):
                vo.wait_until(mk)
                self.play(FadeIn(p))
        self.wait(0.3)
        self.clear_scene()

    def bijection(self):
        d = load("bst")
        head = label(r"The same number as quicksort", font_size=34).to_edge(UP, buff=0.3)
        steps = VGroup(
            label(r"build a BST from $x_1, x_2, \ldots, x_n$: \ the root $x_1$ is compared with every later key",
                  font_size=22, color=GREY_A),
            label(r"quicksort with the first element as pivot: \ $x_1$ is compared with every other key", font_size=22,
                  color=GREY_A),
            label(r"then both recurse on the smaller keys and on the larger, \ in the same order", font_size=22,
                  color=GREY_A),
            label(r"so the comparisons are the \textbf{same pairs}: \ the tree is quicksort's recursion, \ frozen",
                  font_size=23, color=YES),
            label(rf"checked on 2,000 random keys: \ building the tree, \ {words(d['build_cmp'])} comparisons; \ "
                  rf"quicksort, \ {words(d['quick_cmp'])}", font_size=21, color=HEAD),
            label(r"so Part 16's $2n \ln n$ is the total depth of a random BST, \ and chapter 7's treaps inherit it",
                  font_size=21, color=GREY_B),
        ).arrange(DOWN, buff=0.26).next_to(head, DOWN, buff=0.5)
        witness = VGroup(
            mono("4 | 2 6 1 3 5 7", 24, CODE),
            MathTex(r"\{2,1,3\}\quad\leftarrow\quad4\quad\rightarrow\quad\{6,5,7\}", font_size=31, color=DATA),
            label(r"BST root = first pivot; \ recurse on the same smaller/larger subsequences", font_size=20, color=HEAD),
        ).arrange(DOWN, buff=0.18).to_edge(DOWN, buff=0.4)
        with self.voiceover(
            
            "Two natural log n. Haven't we seen that before? <bookmark mark='a'/> When you build the tree, the "
            "first key becomes the root, and every later key is compared with it. <bookmark mark='b'/> When "
            "quicksort splits on its first element, every other key is compared with that. <bookmark mark='c'/> "
            "Then both do the same again, on the smaller keys and on the larger. <bookmark mark='d'/> So they "
            "compare exactly the same pairs. A search tree is quicksort, frozen. <bookmark mark='e'/> On two "
            "thousand random keys, the two counts are identical. <bookmark mark='f'/> And quicksort's two n "
            "natural log n is the total depth of a random tree."
        ) as vo:
            self.play(FadeIn(head), FadeIn(witness))
            for mk, s in zip("abcdef", steps):
                vo.wait_until(mk)
                self.play(FadeIn(s))
        self.wait(0.3)
        self.clear_scene()
