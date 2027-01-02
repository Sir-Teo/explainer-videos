from __future__ import annotations

import numpy as np

from explainer import storyboard as B
from explainer.boards import picture
from explainer.industry import draw as D
from explainer.cs import *  # noqa: F403
from videos.cs.cs9.common import (BG, CODE, COST, CTRL, DATA, FUNC, HEAD, HIST, INF, NO, PART, YES, fmt, load,
                                  size_label)


class Locality(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.scatter()
        self.reuse()
        self.curve()

    def way_in(self):
        with self.voiceover(
            "Look at somebody's desk in the week before an exam. They may own two hundred books, but the same "
            "three lie open. <bookmark mark='a'/> And when they finish a page, the page they want is nearly "
            "always the next one. <bookmark mark='b'/> That is why a small desk is enough. <bookmark mark='c'/> "
            "Does a program behave like that too?"
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(B.row(D.bookshelf(2.6), B.arrow(), D.book(1.7), D.book(1.7), D.book(1.7), buff=0.45), r"two hundred books, three in use"),
                B.Panel(B.row(B.say_(r'41', '#FFD166', 130), B.arrow(), B.say_(r'42', '#4CD98A', 130), B.arrow(), B.say_(r'43', '#4CD98A', 130), buff=0.5), r"after this page, the next"),
                B.Panel(picture("!bookshelf"), r"no need for the whole shelf"),
                B.Panel(picture("code_page > ?"), r"do programs work like this?"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(2, r"Locality", r"Why does a small memory help a big program?", lit=(1968,), extra=((1968, r"Denning: \ the working set"),), part=PART, said="Chapter two. Locality.")

    # ------------------------------------------------------------------
    def scatter(self):
        self.ask(r"You read one byte. \\ How many bytes come in from memory?", [r"1", r"8", r"64"], 2,
                 say="A program reads a single byte that isn't in the cache. How many bytes come in from memory?",
                 reveal="A whole sixty-four-byte line, betting that the neighbours are next.")
        d = load("trace")
        sc = d["scatter"]
        head = label("Sampled chapter-1 data references; \\ instruction count versus address", font_size=34).to_edge(UP, buff=0.3)
        steps = np.array(sc["step"])
        addr = np.array(sc["addr"])
        table = (addr >= 65536) & (addr < 524288)
        pool = addr >= 524288
        ax_t = Axes(x_range=[0, steps.max(), steps.max() / 4], y_range=[0, 1, 1], x_length=11.0, y_length=2.2,
                    tips=False, axis_config={"color": GREY_D}).move_to(UP * 0.85)
        ax_p = Axes(x_range=[0, steps.max(), steps.max() / 4], y_range=[0, 1, 1], x_length=11.0, y_length=1.3,
                    tips=False, axis_config={"color": GREY_D}).move_to(DOWN * 1.55)
        tmax = max(addr[table].max() - 65536, 1)
        pmax = max(addr[pool].max() - 524288, 1)
        dots_t = VGroup(*[Dot(ax_t.c2p(s, (a - 65536) / tmax), radius=0.012, color=DATA)
                          for s, a in zip(steps[table], addr[table])])
        dots_p = VGroup(*[Dot(ax_p.c2p(s, (a - 524288) / pmax), radius=0.015, color=CTRL)
                          for s, a in zip(steps[pool], addr[pool])])
        lt = label(rf"the word table \ ({tmax / 1024:.1f} KiB)", font_size=20, color=DATA).next_to(ax_t, LEFT, buff=0.1)
        lp = label(rf"the letters \ ({pmax / 1024:.1f} KiB)", font_size=20, color=CTRL).next_to(ax_p, LEFT, buff=0.1)
        for l_ in (lt, lp):
            if l_.get_left()[0] < -7:
                l_.shift(RIGHT * (-6.9 - l_.get_left()[0]))
        xl = note(rf"time: \ {d['instructions']:,} instructions \quad (one dot for every {d['accesses'] // len(steps)} accesses)",
                  font_size=18).to_edge(DOWN, buff=0.25)
        with self.voiceover(
            "These dots are a sample of the places our word-counting program touched in chapter one. Time runs to "
            "the right, and the address in memory runs up. <bookmark mark='a'/> See the strokes climbing again "
            "and again? Each is a walk down the table of words, entry after entry. <bookmark mark='b'/> "
            "Underneath are the letters, read over and over as words are compared, and written when a new word "
            "arrives. <bookmark mark='c'/> So two habits show up. The program goes to places near where it has "
            "just been: that's called spatial locality. And it goes back to the same places: temporal locality. "
            "Not every program is this well behaved, so you have to measure."
        ) as vo:
            self.play(FadeIn(head), Create(ax_t), Create(ax_p), FadeIn(xl))
            self.play(FadeIn(lt), LaggedStart(*[FadeIn(x) for x in dots_t], lag_ratio=0.0005), run_time=3.0)
            vo.wait_until("a")
            vo.wait_until("b")
            self.play(FadeIn(lp), LaggedStart(*[FadeIn(x) for x in dots_p], lag_ratio=0.002), run_time=2.0)
        self.wait(0.3)
        self.clear_scene()

    # ------------------------------------------------------------------
    def reuse(self):
        d = load("trace")
        head = label(r"Reuse distance: \ how many other lines since the last time?", font_size=32).to_edge(UP, buff=0.35)
        h = np.array(d["reuse_hist16"][:64], float)
        h0 = h / h.sum()
        ax = Axes(x_range=[0, 64, 8], y_range=[0, 1, 0.25], x_length=10, y_length=3.6, tips=False,
                  axis_config={"color": GREY_C, "font_size": 16}).move_to(DOWN * 0.2)
        bars = VGroup(*[Rectangle(width=10 / 64 * 0.9, height=max(3.6 * v, 0.005), stroke_width=0, fill_color=DATA,
                                  fill_opacity=0.85).move_to(ax.c2p(k + 0.5, 0), aligned_edge=DOWN)
                        for k, v in enumerate(h0)])
        xt = VGroup(*[label(str(16 * k), font_size=16, color=GREY_B).next_to(ax.c2p(k, 0), DOWN, buff=0.1)
                      for k in range(0, 65, 8)])
        xl = note(r"distinct cache lines touched since this line's last access \ (LRU stack distance)",
                  font_size=18).next_to(xt, DOWN, buff=0.1)
        frac0 = h0[0]
        key = VGroup(
            label(rf"{100 * frac0:.0f}\% of repeated references: \ fewer than 16 other lines", font_size=24,
                  color=YES),
            label("fully associative LRU: \\ repeated-reference distance $< C$ means hit", font_size=24,
                  color=HEAD),
        ).arrange(DOWN, buff=0.15).next_to(head, DOWN, buff=0.3)
        with self.voiceover(
            "When the program comes back to something, how much else has it touched in between? Count the other "
            "cache lines, each once. That number is called the reuse distance. <bookmark mark='a'/> Here is the "
            "whole chapter. A tall bar near zero means most things are wanted again almost at once. <bookmark "
            "mark='b'/> And there's a lovely rule. Take a cache with room for C lines, where any line can go "
            "anywhere and the one unused longest is thrown out. A repeat hits exactly when its distance is less "
            "than C. So this one picture tells you the hit rate of every size of that cache."
        ) as vo:
            self.play(FadeIn(head), Create(ax), FadeIn(xt), FadeIn(xl))
            self.play(LaggedStart(*[GrowFromEdge(b, DOWN) for b in bars], lag_ratio=0.02), FadeIn(key[0]))
            vo.wait_until("a")
            vo.wait_until("b")
            self.play(FadeIn(key[1]))
        self.wait(0.3)
        self.clear_scene()

    # ------------------------------------------------------------------
    def curve(self):
        d = load("trace")
        sc = load("scans")
        head = label(r"Miss rate against cache size", font_size=36).to_edge(UP, buff=0.3)
        caps = d["capacities_lines"]
        mr = d["miss_curve"]
        ax = Axes(x_range=[0, 14, 2], y_range=[0, 1, 0.25], x_length=5.6, y_length=3.6, tips=False,
                  axis_config={"color": GREY_C, "font_size": 16}).move_to(LEFT * 3.4 + DOWN * 0.4)
        ax.y_axis.add_numbers([0, 0.5, 1], font_size=16, num_decimal_places=1)
        xt = VGroup(*[label(size_label(64 << k), font_size=14, color=GREY_B).next_to(ax.c2p(k, 0), DOWN, buff=0.1)
                      for k in range(0, 15, 4)])
        c1 = VMobject(color=DATA, stroke_width=4).set_points_as_corners([ax.c2p(k, m) for k, m in enumerate(mr)])
        t1 = label(rf"chapter 1: \ {d['distinct_lines']} lines in all", font_size=20, color=DATA).next_to(ax, UP,
                                                                                                    buff=0.1)
        rows = sc["rows"]
        ax2 = Axes(x_range=[0, len(rows) - 1, 1], y_range=[0, 1, 0.25], x_length=5.6, y_length=3.6, tips=False,
                   axis_config={"color": GREY_C, "font_size": 16}).move_to(RIGHT * 3.4 + DOWN * 0.4)
        ax2.y_axis.add_numbers([0, 0.5, 1], font_size=16, num_decimal_places=1)
        xt2 = VGroup(*[label(size_label(r["kb"] * 1024), font_size=14, color=GREY_B).next_to(ax2.c2p(k, 0), DOWN,
                                                                                            buff=0.1)
                       for k, r in enumerate(rows) if k % 2 == 0])
        c2 = VMobject(color=NO, stroke_width=4).set_points_as_corners([ax2.c2p(k, r["lru"]) for k, r in enumerate(rows)])
        t2 = label(rf"thirty novels: \ the table, \ {sc['table_kb']:.0f} KiB", font_size=20, color=NO).next_to(ax2, UP,
                                                                                                       buff=0.1)
        note_ = label("a cliff can indicate a working-set fit; \\ other shapes are possible", font_size=26, color=HEAD).to_edge(DOWN, buff=0.3)
        with self.voiceover(
            "These two curves describe different reference streams. <bookmark mark='a'/> Chapter 1's full data trace "
            "touches ninety-two distinct lines. With a large enough fully associative LRU cache, only its first "
            "touches miss. <bookmark mark='b'/> The corpus curve instead models table-only prefix-line visits and "
            "omits interleaved pool accesses and writes. Its larger abstract table keeps the miss ratio high at "
            "small capacities. The compared event definitions must stay visible. <bookmark mark='c'/> A sharp drop "
            "can indicate that a useful working set fits. Other workloads can show several drops, gradual changes or "
            "no single cliff, and capacity alone does not determine application runtime."
        ) as vo:
            self.play(FadeIn(head))
            self.play(Create(ax), FadeIn(xt), FadeIn(t1), Create(c1, run_time=1.5))
            vo.wait_until("a")
            vo.wait_until("b")
            self.play(Create(ax2), FadeIn(xt2), FadeIn(t2), Create(c2, run_time=1.5))
            vo.wait_until("c")
            self.play(FadeIn(note_))
        self.wait(0.3)
        self.clear_scene()
