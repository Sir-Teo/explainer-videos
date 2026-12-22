from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

import numpy as np

from explainer.cs import *  # noqa: F403
from videos.cs.cs9.common import (BG, CODE, COST, CTRL, DATA, FUNC, HEAD, INF, LEVEL_COLOR, NO, PART, REFERENCE_GHZ, YES, fmt, load,
                                  size_label)


def human(seconds: float) -> str:
    for unit, s in (("years", 3.15e7), ("months", 2.6e6), ("days", 86400), ("hours", 3600), ("minutes", 60)):
        if seconds >= s:
            v = seconds / s
            return rf"{v:.0f} {unit}" if v >= 10 else rf"{v:.1f} {unit}"
    return rf"{seconds:.0f} seconds" if seconds >= 10 else rf"{seconds:.1f} seconds"


class Hook(WatchScene):
    def construct(self):
        self.scale()
        self.wall()
        self.preview()
        self.title(PART)

    # ------------------------------------------------------------------
    def scale(self):
        st = load("staircase")
        ghz = REFERENCE_GHZ
        pts = {p["bytes"]: p["ns"] for p in st["points"]}
        rows = [("one cycle \\ (illustration)", 1 / ghz, YES),
                ("random walk, \\ 16 KiB", pts[16 << 10], YES),
                ("random walk, \\ 256 KiB", pts[256 << 10], DATA),
                ("random walk, \\ 2 MiB", pts[2 << 20], CTRL),
                ("random walk, \\ 8 MiB", pts[8 << 20], NO),
                ("random walk, \\ 512 MiB", pts[512 << 20], NO),
                ("SSD access \\ (rough example)", 100e3, INF), ("disk access \\ (rough example)", 5e6, INF)]
        head = label(rf"One cycle at an {ghz:g} GHz \ $\to$ \ one second", font_size=34).to_edge(
            UP, buff=0.35)
        table = VGroup()
        for name, ns, c in rows:
            secs = ns * ghz
            table.add(VGroup(label(name, font_size=23, color=c),
                             label(rf"{ns:,.1f} ns" if ns < 1000 else rf"{ns / 1000:,.0f} $\mu$s" if ns < 1e6 else
                                   rf"{ns / 1e6:,.0f} ms", font_size=22, color=GREY_B),
                             label(human(secs), font_size=28, color=c)))
        table.arrange(DOWN, buff=0.28).move_to(DOWN * 0.25)
        for r in table:
            if r[0].width > 4.3:
                r[0].scale_to_fit_width(4.3)
            r[0].move_to([-5.8, r[0].get_y(), 0], aligned_edge=LEFT)
            r[1].set_x(-0.5)
            r[2].move_to([1.5, r[2].get_y(), 0], aligned_edge=LEFT)
        cols = VGroup(note("time sample / example", font_size=18).move_to([-0.5, table.get_top()[1] + 0.35, 0]),
                      note("scaled reference time", font_size=18).move_to([3.0, table.get_top()[1] + 0.35, 0]))
        with self.voiceover(
            f"How far away is a piece of data? Suppose one cycle of a processor lasted one second. <bookmark "
            f"mark='a'/> <bookmark mark='b'/> Then a value picked at random from a small table is about "
            f"{round(pts[16 << 10] * ghz)} seconds away, and from a larger one, {round(pts[256 << 10] * ghz)}. "
            f"<bookmark mark='c'/> From two megabytes, about {round(pts[2 << 20] * ghz / 60)} minutes. <bookmark "
            f"mark='d'/> From half a gigabyte, {round(pts[512 << 20] * ghz / 60)} minutes, for a single number. "
            f"Those are times measured on this machine, scaled to a two-point-eight-gigahertz clock; caches, "
            f"address translation and the rest of the system all have a share in them, and the timing alone can't "
            f"say how much. <bookmark mark='e'/> And a spinning disk, as a rough example rather than a "
            f"measurement, is months away."
        ) as vo:
            self.play(FadeIn(head), FadeIn(cols))
            for mk, idx in zip("abcde", ([0], [1, 2], [3], [4, 5], [6, 7])):
                if mk != 'a':
                    vo.wait_until(mk)
                self.play(LaggedStart(*[FadeIn(table[i], shift=UP * 0.1) for i in idx], lag_ratio=0.4))
                if mk == 'a':
                    vo.wait_until(mk)
        self.wait(0.3)
        self.clear_scene()

    # ------------------------------------------------------------------
    def wall(self):
        j = load("job")
        sc = load("scans")
        with self.voiceover(
            "The corpus model gives an apparent puzzle. <bookmark mark='a'/> Its abstract word table grows to nearly "
            "fifty-eight thousand entries, about six hundred seventy-eight kibibytes. <bookmark mark='b'/> Prefix "
            "scans over the recorded corpus imply about two point eight billion table-line visits. <bookmark "
            "mark='c'/> A cold, fully associative thirty-two-kibibyte LRU cache misses about eighty-eight percent of "
            "these table-only visits. This excludes interleaved letters and writes. <bookmark mark='d'/> A separate "
            "fitted cost projection combines sampled cache events with short core benchmarks. Its small displayed "
            "slowdown depends strongly on idealized prefetching and the chosen clock. It is not a full-corpus "
            "execution through a realistic hardware memory system. We will build each model and see what it can "
            "establish."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.row(D.bookshelf(3.0), B.arrow(), pix.cells([""] * 5, color=DATA, side=0.8), buff=0.9), r"thirty novels: how much memory do they read?", HEAD),
                B.Panel(B.row(pix.grid([[1] * 9] * 4, on=DATA, side=0.45), B.named(B.say_(f"{sc['table_kb']:.0f}", DATA, 150), r"KiB of word table", GREY_A, 50), buff=1.1), r"nearly fifty-eight thousand words", DATA),
                B.Panel(B.row(B.pic("eye", 2.2), B.named(B.say_(f"{sc['line_reads'] / 1e9:.1f}", HEAD, 170), r"billion looks", GREY_A, 52), buff=1.1), r"at the table alone", GREY_A),
                B.Panel(B.row(pix.grid([[0] * 9, [0] * 9, [0] * 9, [1] * 4 + [0] * 5], on=YES, off="#7A2F3A", side=0.42), B.named(B.say_(f"{100 * sc['rows'][3]['lru']:.0f}\\%", NO, 170), r"misses", GREY_A, 52), buff=1.1), r"a 32 KiB cache holds a corner of it", NO),
                B.Panel(B.row(B.pic("clock", 2.2), B.named(B.say_(f"$+{100 * j['change']:.2f}\\%$", YES, 150), r"cycles, in a fitted model", GREY_A, 50), buff=1.0), r"and yet it barely slows: a puzzle", YES),
            ])
        self.clear_scene()

    # ------------------------------------------------------------------
    def preview(self):
        def stairs():
            # latency against working-set size, as steps
            pts = [(0, 0.3), (1.6, 0.3), (1.8, 0.8), (3.4, 0.8), (3.6, 1.6), (5.2, 1.6), (5.4, 3.0), (7, 3.0)]
            return VGroup(Line(ORIGIN, RIGHT * 7.2, stroke_width=4, color=GREY_B), Line(ORIGIN, UP * 3.4, stroke_width=4, color=GREY_B),
                          VMobject(stroke_width=9, color=YES).set_points_as_corners([[x, y, 0] for x, y in pts]))
        with self.voiceover(
            "Here is the route through the part. <bookmark mark='a'/> Build address fields, sets, ways and "
            "replacement decisions. <bookmark mark='b'/> Compare miss classifications under explicit reference "
            "models. <bookmark mark='c'/> Measure dependent-load time and sequential throughput, while keeping "
            "system attribution separate from observation. <bookmark mark='d'/> Then use the red-blue pebble game to "
            "reason about data movement for a specified classical matrix-multiplication computation. Fast "
            "multiplication algorithms and different graph rules need different bounds. <bookmark mark='e'/> "
            "Finally, combine corpus counts, sampled events and simplified core experiments into a conditional "
            "ledger projection."
        ) as vo:
            B.storyboard(self, vo, "abcde", [
                B.Panel(B.row(D.chip(2.0), B.arrow(), pix.cells([""] * 3, color=YES, side=0.7), B.arrow(), pix.cells([""] * 7, color=GREY_B, side=0.7), buff=0.5), r"the route", HEAD),
                B.Panel(pix.cells((r"tag", r"set", r"offset"), colors=[HEAD, YES, DATA], side=2.4, size=60), r"build a cache from an address", DATA),
                B.Panel(B.row(*[pix.box(t, c, 56) for t, c in ((r"first touch", DATA), (r"too small", CTRL), (r"collision", NO))], buff=0.5), r"three kinds of miss", CTRL),
                B.Panel(stairs(), r"this machine's latency, step by step (schematic)", YES),
                B.Panel(B.row(*[Circle(radius=0.55, stroke_width=0, fill_color=c, fill_opacity=0.95) for c in (NO, NO, DATA, DATA, DATA)], pix.math(r"n^3/\sqrt{M}", HEAD, 120), buff=0.4), r"pebbles: the least data you must move", HEAD),
                B.Panel(B.row(D.bookshelf(2.8), B.arrow(), D.price_tag(r"?", 1.8, COST), buff=0.9), r"the Job's memory bill: ledger row 3", COST),
            ])
        self.clear_scene()

