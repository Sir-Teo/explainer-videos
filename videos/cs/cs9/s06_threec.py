from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

import numpy as np

from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs9.common import (BG, CODE, COST, CTRL, DATA, FUNC, HEAD, HIST, INF, NO, PART, YES, fmt, grid_table,
                                  load)


class ThreeC(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.kinds()
        self.table()

    def way_in(self):
        with self.voiceover(
            "You open the fridge, and there's no milk. <bookmark mark='a'/> Perhaps you never bought any. "
            "<bookmark mark='b'/> Perhaps the fridge was full, and the milk had to go. <bookmark mark='c'/> Or "
            "perhaps there was plenty of room, but only one shelf fits a tall bottle, and the juice was standing "
            "on it. Each of those needs a different cure."
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(picture("!bottle"), r"where is the milk?"),
                B.Panel(picture("!trolley"), r"never bought"),
                B.Panel(B.row(B.many(lambda k: D.can(1.2), 6, 3), B.arrow(), B.crossed(D.bottle(2.4)), buff=0.7), r"everything is full"),
                B.Panel(B.row(D.bottle(2.6), B.say_(r'vs', '#FFFFFF', 90), D.bottle(2.6), buff=0.8), r"two bottles, one tall shelf"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(5, r"Three kinds of miss", r"Why did that access miss?", lit=(1987,), extra=((1987, r"Hill's three Cs"),), part=PART, said="Chapter five. Three kinds of miss.")

    def kinds(self):
        self.ask(r"Make the cache fully associative, \\ same size, \\ and the miss disappears. It was a...",
                 [r"compulsory miss", r"capacity miss", r"conflict miss"], 2,
                 say="Keep the size, but let any line go anywhere, and a miss disappears. What kind of miss was it?",
                 reveal="A conflict miss: the line was evicted by another that mapped to the same set.")
        with self.voiceover(
            "Misses come in three kinds. <bookmark mark='a'/> The first is compulsory. You've never touched this "
            "line before, so of course it isn't there. <bookmark mark='b'/> The second is capacity. There's "
            "simply too much to hold. You find these by replaying the program on an ideal cache of the same size, "
            "where any line can go anywhere. <bookmark mark='c'/> The third is conflict. The ideal cache would "
            "have kept it, but here two lines wanted the same place. <bookmark mark='d'/> One warning. When we "
            "subtract the totals, the conflict number can come out negative, because the ideal cache isn't always "
            "the better one. So it's book-keeping, not a count of real misses."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.named(B.pair(B.say_(r"3", "#5AC8FA"), h=2.9, w=5.0), r"kinds of miss", size=40), r"why did it miss?"),
                B.Panel(B.row(B.door(), B.named(B.pair(B.say_(r"1st", "#FF7A7A")), r"visit", size=40), buff=0.9), r"compulsory: never seen before"),
                B.Panel(B.pic("bucket"), r"capacity: too much to hold"),
                B.Panel(B.pair(D.car(2.4), D.car(2.4, "#FF7A7A"), h=2.6, w=3.6, buff=0.7), r"conflict: two want one place"),
                B.Panel(B.pair(B.say_(r"$< 0$", "#FF9F43"), h=2.6, w=5.0), r"the totals can even go negative"),
            ])
        self.clear_scene()

    def table(self):
        d = load("threec")["rows"]
        head = label(r"The Job's first chapter, \ by size and ways", font_size=34).to_edge(UP, buff=0.3)
        rows, colors = [], []
        for r in d:
            if r["kb"] not in (1, 4, 8):
                continue
            rows.append([rf"{r['kb']} KiB", rf"{r['ways']}", rf"{r['misses']:,}", rf"{r['compulsory']}",
                         rf"{r['capacity']:,}", rf"{r['conflict']:,}"])
            colors.append([WHITE, GREY_B, HEAD, YES, DATA, NO if r["conflict"] > 0 else CTRL])
        t = grid_table([r"size", r"ways", r"misses", r"compulsory", r"FA capacity", r"delta"], rows,
                       [1.4, 1.0, 1.8, 2.0, 1.8, 1.8], row_h=0.5, font_size=22, colors=colors, mono_cols=())
        t.move_to(DOWN * 0.2)
        notes = VGroup(
            label(r"8 KiB holds every line the chapter touches: \ only the 92 compulsory misses remain \ (with 2 ways)",
                  font_size=22, color=YES),
            label("negative delta: \\ target has fewer misses than FA-LRU; \\ not negative miss events", font_size=22, color=CTRL),
        ).arrange(DOWN, buff=0.15).to_edge(DOWN, buff=0.3)
        with self.voiceover(
            "The table compares the same chapter trace, line size and cold initial state. <bookmark mark='a'/> "
            "Ninety-two distinct lines give ninety-two first-touch events. The capacity column comes from a fully "
            "associative LRU reference, regardless of the target's number of ways. <bookmark mark='b'/> At eight "
            "kibibytes, the two-way target has only first touches, while the direct-mapped target suffers many "
            "additional misses. <bookmark mark='c'/> The displayed conflict entry is target misses minus first "
            "touches minus reference capacity misses. A negative value means the target had fewer total misses than "
            "the fully associative LRU reference. Set partitioning can protect some lines from scans; this signed "
            "difference is useful comparison accounting, not a negative number of physical miss events."
        ) as vo:
            self.play(FadeIn(head), FadeIn(t))
            vo.wait_until("a")
            self.play(*[Indicate(t.cells[i][3], color=YES) for i in range(1, len(rows) + 1)])
            vo.wait_until("b")
            self.play(FadeIn(notes[0]))
            vo.wait_until("c")
            self.play(FadeIn(notes[1]))
        self.wait(0.3)
        self.clear_scene()
        self.checkpoint(
            [(r"Why do caches work at all?", r"Locality: programs reuse recent data, and its neighbours"),
             (r"Name the three kinds of miss.", r"Compulsory, capacity, conflict")],
            narration="Checkpoint. Why do caches work at all? And what are the three kinds of miss?",
            answers_narration="Locality: programs reuse data they touched recently, and data near it. And misses are "
                              "compulsory, capacity, or conflict.")
