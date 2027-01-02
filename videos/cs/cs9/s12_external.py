from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

import numpy as np

from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs9.common import (BG, CODE, COST, CTRL, DATA, FUNC, HEAD, HIST, INF, NO, PART, YES, box, fmt, load)


class External(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.model()
        self.merge()
        self.btree()

    def way_in(self):
        with self.voiceover(
            "You have to put thousands of exam papers in order, and all you have is a small desk. <bookmark "
            "mark='a'/> So you take a deskful, sort it, and put the pile on the floor. Then another deskful. "
            "<bookmark mark='b'/> Then you look only at the top sheet of each pile, and keep taking the one that "
            "comes first. <bookmark mark='c'/> The desk never got any bigger."
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(picture("exam*6 > ?"), r"thousands of papers, a small desk"),
                B.Panel(picture("clipboard*3"), r"sort one deskful at a time"),
                B.Panel(B.row(B.many(lambda k: B.pic('exam', 1.3), 3, 3), B.arrow(), B.pic('exam', 2.4), buff=0.7), r"take the first of the tops"),
                B.Panel(picture("trophy"), r"sorted, on a small desk"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(11, r"External memory and B-trees", r"What if the data is on a disk?", lit=(1972, 1988), extra=((1972, r"Bayer and McCreight: \ B-trees"), (1988, r"Aggarwal and Vitter")), part=PART, said="Chapter eleven. External memory and B-trees.")

    def model(self):
        with self.voiceover(
            "The external-memory model counts block transfers between a limited fast memory and a larger slow store. "
            "It can describe more than a physical spinning disk. <bookmark mark='a'/> Memory holds M items and a "
            "transfer moves B items. Scanning requires order one plus N over B transfers, with ceilings for short "
            "inputs. <bookmark mark='b'/> The comparison-based, indivisible-record sorting bound includes a scan "
            "term and a logarithm with base M over B, under the usual memory-size assumptions. This is not a lower "
            "bound for every possible integer-sorting model. <bookmark mark='c'/> In this example M is one billion "
            "items, not one gigabyte. Ten initial runs fit into one merge round: two passes, each reading and "
            "writing the data, rather than two individual transfers per block."
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(B.row(D.laptop(2.4), B.arrow(), B.pic("disc", 2.4), buff=0.9), r"when the data live on disk", HEAD),
                B.Panel(B.row(pix.cells([""] * 10, color=GREY_B, lit=(4, 5, 6), side=0.7), pix.math(r"\frac{N}{B}", DATA, 150), buff=1.0), r"scan: pay for each block of $B$", DATA),
                B.Panel(B.row(pix.math(r"\frac{N}{B}", DATA, 150), label(r"$\times$", font_size=100), pix.math(r"\log_{M/B} \frac{N}{B}", HEAD, 150), buff=0.5), r"sort: that many blocks, each time round", HEAD),
                B.Panel(B.row(pix.over(*[pix.cells([""] * 5, color=YES, side=0.3, buff=0) for _ in range(10)], buff=0.05), B.arrow(), pix.cells([""] * 14, color=YES, side=0.36, buff=0), buff=0.8), r"$10^{10}$ records: ten sorted runs, one merge", YES),
            ])
        self.clear_scene()

    def merge(self):
        head = label(r"External merge sort: \ two kinds of pass", font_size=34).to_edge(UP, buff=0.35)
        n_runs = 8
        blocks = VGroup(*[Rectangle(width=1.3, height=0.5, stroke_color=GREY_C, stroke_width=1.5) for _ in range(n_runs)])
        blocks.arrange(RIGHT, buff=0.15).move_to(UP * 1.3)
        lab0 = label(r"the input: \ $N$ items on disk", font_size=20, color=GREY_B).next_to(blocks, UP, buff=0.15)
        runs = VGroup(*[b.copy().set_fill(DATA, opacity=0.4).set_stroke(DATA) for b in blocks])
        rl = label(r"pass 1: \ read $M$ items, \ sort them in memory, \ write a sorted run: \ $N/M$ runs", font_size=22,
                   color=DATA).next_to(blocks, DOWN, buff=0.3)
        merged = Rectangle(width=blocks.width, height=0.5, stroke_color=YES, stroke_width=2, fill_color=YES,
                           fill_opacity=0.35).move_to(DOWN * 1.2)
        arrows = VGroup(*[Arrow(r.get_bottom(), merged.get_top() + RIGHT * (r.get_x() - merged.get_x()),
                               buff=0.1, color=GREY_C, stroke_width=1.5, tip_length=0.10) for r in runs])
        ml = label(r"merge fan-in $f \le \lfloor M/B\rfloor-1$: \ input blocks + output buffer", font_size=22,
                   color=YES).next_to(merged, DOWN, buff=0.3)
        tot = label(r"$R\ge1$, $f\ge2$: \ passes $=1+\lceil\log_f R\rceil$; \ read + write each pass",
                    font_size=24, color=HEAD).to_edge(DOWN, buff=0.4)
        with self.voiceover(
            "So sorting more than fits takes two stages. <bookmark mark='a'/> First, read as much as memory "
            "holds, sort it, and write it out. Each sorted piece is called a run. <bookmark mark='b'/> Then "
            "merge. Keep one block from each run in memory, and one block for the output, and always take the "
            "smallest item at the front. When a block empties, fetch the next from that run. When the output is "
            "full, write it away. <bookmark mark='c'/> If there are too many runs for one merge, do another "
            "round. Each pass reads and writes everything once, and very often two passes are enough."
        ) as vo:
            self.play(FadeIn(head), FadeIn(blocks), FadeIn(lab0))
            vo.wait_until("a")
            self.play(LaggedStart(*[Transform(b, r) for b, r in zip(blocks, runs)], lag_ratio=0.15), FadeIn(rl))
            vo.wait_until("b")
            self.play(LaggedStart(*[GrowArrow(a) for a in arrows], lag_ratio=0.05), FadeIn(merged), FadeIn(ml))
            vo.wait_until("c")
            self.play(FadeIn(tot))
        self.wait(0.3)
        self.clear_scene()

    def btree(self):
        self.ask(r"A billion keys in a B-tree, \\ a thousand keys per block. \\ Block reads to find one?",
                 [r"about 3", r"about 30", r"about 1{,}000"], 0,
                 say="A billion keys, a thousand per block. How many block reads to find one key?",
                 reveal="About three: log base a thousand of a billion.")
        head = label(r"The B-tree: \ a node is a block", font_size=36).to_edge(UP, buff=0.35)
        root = box(4.2, 0.6, r"\text{keys} \ 1 \ \dots \ B", HEAD, 20).move_to(UP * 1.6)
        kids = VGroup(*[box(2.0, 0.5, r"\dots", DATA, 18) for _ in range(5)]).arrange(RIGHT, buff=0.3).move_to(UP * 0.2)
        dots = label(r"$\cdots$", font_size=30, color=GREY_B).next_to(kids, RIGHT, buff=0.2)
        edges = VGroup(*[Line(root.get_bottom(), k.get_top(), color=GREY_D, stroke_width=2) for k in kids])
        facts = VGroup(
            label(r"height depends on fan-out, occupancy and cached upper nodes", font_size=25,
                  color=YES),
            label("Bayer and McCreight, \\ 1972; \\ common among several index families", font_size=25,
                  color=HIST),
            label(r"Parts 17 and 35 build them", font_size=25, color=HEAD),
        ).arrange(DOWN, buff=0.25).to_edge(DOWN, buff=0.5)
        with self.voiceover(
            "B-trees organize search around blocks. Bayer and McCreight's work appeared in 1972. <bookmark "
            "mark='a'/> A node groups many ordered keys and child pointers, with a node size chosen for a page or "
            "other useful transfer unit. <bookmark mark='b'/> With maintained occupancy and fan-out on the order of "
            "B, search height is on the order of one plus log base B of N. Cached upper nodes can reduce slow-store "
            "reads, while variable-size records, updates and concurrency add design choices. B-tree relatives are "
            "common in databases and file systems, alongside hash indexes, log-structured merge trees and other "
            "structures."
        ) as vo:
            self.play(FadeIn(head))
            self.play(FadeIn(root), Create(edges), FadeIn(kids), FadeIn(dots))
            vo.wait_until("a")
            vo.wait_until("b")
            self.play(LaggedStart(*[FadeIn(f) for f in facts], lag_ratio=0.4))
        self.wait(0.3)
        self.clear_scene()
