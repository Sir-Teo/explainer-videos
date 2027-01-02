from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

import numpy as np

from explainer.boards import picture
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
        self.bet()
        self.title(PART)

    def bet(self):
        with self.voiceover(
            "If every number were minutes away, nothing you run would ever feel fast. Yet most of the time a "
            "program doesn't notice. <bookmark mark='a'/> Right beside the processor sits a small, quick memory. "
            "It keeps copies of what the program used a moment ago, and of whatever lay next to it. <bookmark "
            "mark='b'/> The chip is making a bet: that you will want the same things again, soon. <bookmark "
            "mark='c'/> Most of the time it wins. This film is about how that bet is made, why it pays so well, "
            "and the innocent-looking programs that lose it."
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(picture("chip <> bookshelf"), r"far away, and yet it feels fast"),
                B.Panel(picture("chip <> wallet"), r"a small memory, close at hand"),
                B.Panel(picture("dice > repeat"), r"the bet: you'll want it again"),
                B.Panel(picture("trophy or hourglass"), r"most programs win, some lose badly"),
            ])
        self.clear_scene()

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
        head = label(rf"One cycle at {ghz:g} GHz \ $\to$ \ one second", font_size=34).to_edge(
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
