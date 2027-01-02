from __future__ import annotations

import numpy as np

from explainer import storyboard as B
from explainer.boards import picture
from explainer.industry import draw as D
from explainer.cs import *  # noqa: F403
from videos.cs.cs9.common import (BG, CODE, COST, CTRL, DATA, FUNC, HEAD, HIST, INF, LEVEL_COLOR, NO, PART, YES, fmt,
                                  load, mono, plot_range, size_label, staircase_axes)

CHASE_C = ["for (i = 0; i < steps; i++)", "    p = *p;      /* the next address is in the line just read */"]


class Measured(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.method()
        self.stairs()
        self.huge()
        self.bandwidth()

    def way_in(self):
        with self.voiceover(
            "Stand facing a cliff, and clap. <bookmark mark='a'/> A moment later the echo comes back. Time it, "
            "and you know how far away the cliff is, without taking a step. <bookmark mark='b'/> A chip's makers "
            "don't always tell you everything about its memory, and you can't look inside. <bookmark mark='c'/> "
            "But you can ask it for something, and time the answer."
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(picture("hand > wave"), r"clap, and listen"),
                B.Panel(picture("wave > clock"), r"time the echo"),
                B.Panel(B.row(B.pic('eye_crossed', 2.4), D.chip(2.4), buff=0.9), r"you can't see inside"),
                B.Panel(B.row(D.chip(2.2), B.arrow(), B.pic('clock', 2.3), buff=0.7), r"but you can time the answer"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(7, r"This machine's staircase", r"How far away is each level, \ really?", lit=(2007,), extra=((2007, r"Drepper: \ What every programmer should know"),), part=PART, said="Chapter seven. This machine's staircase.")

    # ------------------------------------------------------------------
    def method(self):
        head = label(r"Measuring latency: \ chase a pointer", font_size=36).to_edge(UP, buff=0.4)
        code = VGroup(*[mono(s, 22) for s in CHASE_C]).arrange(DOWN, aligned_edge=LEFT, buff=0.12).move_to(UP * 0.9)
        n = 10
        ring = VGroup(*[Square(side_length=0.5, stroke_color=GREY_C, stroke_width=1.5) for _ in range(n)]).arrange(
            RIGHT, buff=0.15).move_to(DOWN * 0.8)
        order = [0, 6, 3, 8, 1, 5, 9, 2, 7, 4]
        arrows = VGroup()
        for k in range(n):
            a, b = ring[order[k]], ring[order[(k + 1) % n]]
            arrows.add(CurvedArrow(a.get_top(), b.get_top(), angle=-0.8 if order[(k + 1) % n] > order[k] else 0.8,
                                   color=DATA, stroke_width=2, tip_length=0.12))
        cap = note("one pointer per 64-byte line; \\ random cycle suppresses ordinary stride prediction",
                   font_size=20).next_to(ring, DOWN, buff=0.35)
        rule = label("serial dependent loads: \\ effective access time includes system effects", font_size=26,
                     color=HEAD).to_edge(DOWN, buff=0.5)
        with self.voiceover(
            "Here's the trick for timing memory: a treasure hunt. <bookmark mark='a'/> In each sixty-four-byte "
            "line we put one thing, the address of the next line to visit, in a random order, until they all form "
            "a ring. Then we walk round it twenty million steps, and keep the best of three runs. <bookmark "
            "mark='b'/> The processor can't start the next step before this one has answered, so it can't hide "
            "the wait by overlapping. And the random order makes the next address hard to guess. What we get is "
            "the time per step that a program really feels, with everything else on the machine mixed in."
        ) as vo:
            self.play(FadeIn(head))
            self.play(FadeIn(code), FadeIn(ring))
            vo.wait_until("a")
            self.play(LaggedStart(*[Create(a) for a in arrows], lag_ratio=0.2), run_time=2.0)
            vo.wait_until("b")
            self.play(FadeIn(cap), FadeIn(rule))
        self.wait(0.3)
        self.clear_scene()

    # ------------------------------------------------------------------
    def stairs(self):
        self.ask(r"Dependent random reads, \\ the working set growing. \\ The time per read rises...",
                 [r"smoothly", r"in steps, one per cache level", r"not at all"], 1,
                 say="Make the working set bigger and bigger, reading it at random. How does the time per read change?",
                 reveal="In steps: each time the set outgrows one level of cache.")
        st = load("staircase")
        m = st["machine"]
        pts = st["points"]
        head = label(rf"The staircase, \ measured on this computer", font_size=34).to_edge(UP, buff=0.25)
        sub = note(rf"CPU: \ {m['cpu']} \\ reported totals: \ L1d {m['caches'].get('L1d', '?')}, \ L2 {m['caches'].get('L2', '?')}, \ "
                   rf"L3 {m['caches'].get('L3', '?')}", font_size=16).next_to(head, DOWN, buff=0.1)
        ymax, ystep = plot_range(p["ns"] for p in pts)
        ax, ticks = staircase_axes(pts, x_length=10.8, y_length=4.2, ymax=ymax)
        g = VGroup(ax, ticks).move_to(DOWN * 0.45)
        ax.y_axis.add_numbers(np.arange(0, ymax + ystep / 2, ystep).tolist(), font_size=16, num_decimal_places=0)
        yl = note(r"nanoseconds per load", font_size=18).next_to(ax, UP, buff=0.05).align_to(ax, LEFT)
        dots = VGroup(*[Dot(ax.c2p(np.log2(p["bytes"]), p["ns"]), radius=0.06, color=HEAD) for p in pts])
        line = VMobject(color=HEAD, stroke_width=3).set_points_as_corners([d.get_center() for d in dots])
        by = {p["bytes"]: p["ns"] for p in pts}
        ann = VGroup(
            label(rf"16 KiB: \ {by[16 << 10]:.1f} ns", font_size=20, color=YES).next_to(ax.c2p(14, by[16 << 10]), UP,
                                                                                buff=0.25),
            label(rf"256 KiB: \ {by[256 << 10]:.1f} ns", font_size=20, color=DATA).next_to(ax.c2p(18, by[256 << 10]), UP,
                                                                                  buff=0.5),
            label(rf"2 MiB: \ {by[2 << 20]:.0f} ns", font_size=20, color=CTRL).next_to(
                ax.c2p(21, by[2 << 20]), UP, buff=0.85),
            label(rf"8 MiB: \ {by[8 << 20]:.0f} ns", font_size=20, color=NO).next_to(ax.c2p(23, by[8 << 20]), UP,
                                                                                 buff=0.15),
            label(rf"512 MiB: \ {by[512 << 20]:.0f} ns", font_size=20, color=NO).next_to(
                ax.c2p(29, by[512 << 20]), UP, buff=0.25).shift(LEFT * 0.8),
        )
        vm = label("reported totals and timing transitions do not prove private available capacity", font_size=22,
                   color=GREY_A).to_edge(DOWN, buff=0.2)
        with self.voiceover(
            "Here is the result, on the computer named above the plot. <bookmark mark='a'/> A small ring fits in "
            "the nearest cache, and each step is quick. <bookmark mark='b'/> Make it bigger, and the time climbs "
            "to a new landing. <bookmark mark='c'/> Bigger again, and it climbs again. A dot is one measurement, "
            "so don't read the exact edge of a cache from it. <bookmark mark='d'/> The largest rings go all the "
            "way to main memory, and other delays pile on top, such as looking up where each page lives. "
            "<bookmark mark='e'/> The sizes printed above are what the machine reports. We may be sharing those "
            "caches with others, so they needn't match the steps."
        ) as vo:
            self.play(FadeIn(head), FadeIn(sub), Create(ax), FadeIn(ticks), FadeIn(yl))
            self.play(Create(line), LaggedStart(*[FadeIn(d) for d in dots], lag_ratio=0.05), run_time=2.5)
            for mk, a in zip("abcd", ann[:4]):
                vo.wait_until(mk)
                self.play(FadeIn(a))
            self.play(FadeIn(ann[4]))
            vo.wait_until("e")
            self.play(FadeIn(vm))
        self.wait(0.3)
        self.clear_scene()

    # ------------------------------------------------------------------
    def huge(self):
        d = load("hugepages")["points"]
        head = label(r"The top of the staircase: \ translation", font_size=34).to_edge(UP, buff=0.3)
        xs = [np.log2(p["bytes"]) for p in d]
        ymax, ystep = plot_range(p[k] for p in d for k in ("small", "huge"))
        ax = Axes(x_range=[min(xs), max(xs) + 0.3, 1], y_range=[0, ymax, ystep], x_length=9.5, y_length=3.8, tips=False,
                  axis_config={"color": GREY_C, "font_size": 16}).move_to(DOWN * 0.4 + LEFT * 0.6)
        ax.y_axis.add_numbers(np.arange(0, ymax + ystep / 2, ystep).tolist(), font_size=16, num_decimal_places=0)
        ticks = VGroup(*[label(size_label(p["bytes"]), font_size=15, color=GREY_B).next_to(
            ax.c2p(np.log2(p["bytes"]), 0), DOWN, buff=0.12) for p in d])
        small = VMobject(color=NO, stroke_width=4).set_points_as_corners(
            [ax.c2p(np.log2(p["bytes"]), p["small"]) for p in d])
        huge = VMobject(color=YES, stroke_width=4).set_points_as_corners(
            [ax.c2p(np.log2(p["bytes"]), p["huge"]) for p in d])
        ls = label("default allocation", font_size=22, color=NO).next_to(small.get_end(), UP, buff=0.1)
        lh = label("huge-page advice", font_size=22, color=YES).next_to(huge.get_end(), DOWN, buff=0.15)
        yl = note(r"nanoseconds per dependent load", font_size=18).next_to(ax, UP, buff=0.05).align_to(ax, LEFT)
        facts = VGroup(
            label("page-size advice requested; \\ actual backing-page sizes were not verified", font_size=22,
                  color=GREY_A),
            label(rf"512 MiB: \ default {d[-1]['small']:.0f} ns, \ advised {d[-1]['huge']:.0f} ns",
                  font_size=24, color=HEAD),
        ).arrange(DOWN, buff=0.2).to_edge(DOWN, buff=0.25)
        with self.voiceover(
            "Part of that last climb isn't memory at all. Every address a program uses has to be translated into "
            "a real one, and the chip remembers only its recent translations. <bookmark mark='a'/> When it has "
            "forgotten, it must look the page up in a table, and those look-ups take time too. <bookmark "
            "mark='b'/> So ask the system for huge pages, two mebibytes each instead of four kibibytes, and one "
            "translation covers five hundred and twelve times as much. Here are both runs. We asked for huge "
            "pages, but didn't check that we got them everywhere, so read the gap as the value of asking."
        ) as vo:
            self.play(FadeIn(head), Create(ax), FadeIn(ticks), FadeIn(yl), FadeIn(facts[0]))
            self.play(Create(small), FadeIn(ls), run_time=1.5)
            vo.wait_until("a")
            vo.wait_until("b")
            self.play(Create(huge), FadeIn(lh), run_time=1.5)
            self.play(FadeIn(facts[1]))
        self.wait(0.3)
        self.clear_scene()

    # ------------------------------------------------------------------
    def bandwidth(self):
        b = load("bandwidth")["points"]
        head = label(r"Bandwidth: \ reading in order", font_size=36).to_edge(UP, buff=0.3)
        xs = [np.log2(p["bytes"]) for p in b]
        ymax, ystep = plot_range(p["gbs"] for p in b)
        ax = Axes(x_range=[min(xs) - 1, max(xs) + 1, 2], y_range=[0, ymax, ystep], x_length=10.5, y_length=4.2, tips=False,
                  axis_config={"color": GREY_C, "font_size": 16},
                  x_axis_config={"include_ticks": False}).move_to(DOWN * 0.4)
        ax.y_axis.add_numbers(np.arange(0, ymax + ystep / 2, ystep).tolist(), font_size=16, num_decimal_places=0)
        ticks = VGroup(*[label(size_label(p["bytes"]), font_size=15, color=GREY_B).next_to(
            ax.c2p(np.log2(p["bytes"]), 0), DOWN, buff=0.12) for p in b])
        yl = note(r"GB/s of logical reads, \ one C thread", font_size=18).next_to(ax, UP, buff=0.05).align_to(ax, LEFT)
        bars = VGroup(*[Rectangle(width=0.45, height=4.2 * p["gbs"] / ymax, stroke_width=0,
                                  fill_color=YES if p["bytes"] <= 1 << 20 else (CTRL if p["bytes"] <= 8 << 20 else NO),
                                  fill_opacity=0.85).move_to(ax.c2p(np.log2(p["bytes"]), 0), aligned_edge=DOWN)
                        for p in b])
        vals = VGroup(*[label(f"{p['gbs']:.0f}", font_size=16, color=GREY_A).next_to(bar, UP, buff=0.05)
                        for p, bar in zip(b, bars)])
        punch = label("logical read throughput; \\ separate pointer-chase timing does not count in-flight requests",
                      font_size=24, color=HEAD).to_edge(DOWN, buff=0.25)
        with self.voiceover(
            "Now read in order instead of hopping about. This loop adds up an array again and again, and we keep "
            "the best of five runs. <bookmark mark='a'/> The bars show how many bytes arrive each second, for "
            "each size of array. <bookmark mark='b'/> There's a neat rule here, called Little's law. Multiply how "
            "long one request takes by how many bytes arrive per second, and you get how many bytes must be on "
            "their way at once. So memory isn't only slow to answer. It can also answer many questions at the "
            "same time."
        ) as vo:
            self.play(FadeIn(head), Create(ax), FadeIn(ticks), FadeIn(yl))
            self.play(LaggedStart(*[GrowFromEdge(x, DOWN) for x in bars], lag_ratio=0.1), FadeIn(vals))
            vo.wait_until("a")
            vo.wait_until("b")
            self.play(FadeIn(punch))
        self.wait(0.3)
        self.clear_scene()
