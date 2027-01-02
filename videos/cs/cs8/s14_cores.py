from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

import numpy as np

from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs8.common import (BG, CODE, COST, CTRL, DATA, FUNC, HEAD, HIST, INF, NO, PART, YES, box, fmt, load,
                                  mono)

# Historical reported retirement capacities. Counted operation units differ across designs.
# Firestorm's measured coalesced groups and rename-retire entries are discussed separately.
CORES = [
    ("Pentium Pro", 1995, 40, "Intel", 3),
    ("MIPS R10000", 1996, 32, "MIPS", 4),
    ("Alpha 21264", 1998, 80, "DEC", 4),
    ("Pentium 4", 2000, 126, "Intel", 3),
    ("Core 2", 2006, 96, "Intel", 4),
    ("Sandy Bridge", 2011, 168, "Intel", 4),
    ("Haswell", 2013, 192, "Intel", 4),
    ("Zen", 2017, 192, "AMD", 4),
    ("Skylake", 2015, 224, "Intel", 4),
    ("Sunny Cove", 2019, 352, "Intel", None),
    ("Golden Cove", 2021, 512, "Intel", 6),
    ("Zen 4", 2022, 320, "AMD", None),
    ("Zen 5", 2024, 448, "AMD", None),
]
VENDOR = {"Intel": DATA, "AMD": NO, "Apple": GREY_A, "MIPS": YES, "DEC": CTRL}


class Cores(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.windows()
        self.widths()

    def way_in(self):
        with self.voiceover(
            "I'll read you some numbers, and you say them back. Seven? No trouble. Seventy? Forget it. <bookmark "
            "mark='a'/> Processors have a limit like that as well: how many instructions they can have on the go "
            "before they lose track. <bookmark mark='b'/> In 1995 a good one from Intel managed forty. <bookmark "
            "mark='c'/> What do you think it is now?"
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(B.row(D.person(2.3), pix.cells((4, 1, 9, 2, 7, 3, 8), side=0.95, size=60), buff=0.6), r"can you say them back?"),
                B.Panel(B.row(D.chip(2.3), *[pix.box('', '#5AC8FA', 30, w=0.7, h=1.3) for _ in range(6)], B.say_(r'\dots', GREY_A, 100), buff=0.25), r"how many on the go?"),
                B.Panel(B.row(D.chip(2.2), pix.grid([[1] * 10] * 4, on='#5AC8FA', side=0.5), B.say_(r'40', '#FFD166', 150), buff=0.7), r"1995: forty"),
                B.Panel(B.row(D.chip(2.8), B.say_(r'?', '#FFD166', 180), buff=0.9), r"and today?"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(13, r"Modern cores in numbers", r"How far have real machines taken all this?", lit=(1995, 2021), extra=((1995, r"Pentium Pro: \ 40"), (2021, r"Golden Cove: \ 512")), part=PART, said="Chapter thirteen. Modern cores in numbers.")

    # ------------------------------------------------------------------
    def windows(self):
        self.ask(r"A big 2024 core's reorder buffer. \\ About how many instructions in flight?",
                 [r"about 32", r"about 500", r"about 50{,}000"], 1,
                 say="How many instructions can a big core from 2024 keep in flight at once?",
                 reveal="Around five hundred.")
        head = label("Reported retirement capacities, \\ 1995 to 2024: \\ counted units vary", font_size=32).to_edge(UP,
                                                                                                     buff=0.3)
        ax = Axes(x_range=[1994, 2026, 4], y_range=[0, 700, 100], x_length=10.5, y_length=4.6, tips=False,
                  axis_config={"color": GREY_C, "font_size": 18}).move_to(DOWN * 0.3)
        ax.x_axis.add_numbers(list(range(1994, 2027, 4)), font_size=16, num_decimal_places=0, group_with_commas=False)
        ax.y_axis.add_numbers(list(range(0, 701, 200)), font_size=16, num_decimal_places=0)
        dots = VGroup()
        for name, yr, rob, v, _ in CORES:
            p = ax.c2p(yr, rob)
            dt = Dot(p, radius=0.08, color=VENDOR[v])
            t = label(rf"{name} \ {rob}", font_size=17, color=VENDOR[v])
            side = {"Pentium Pro": UP, "Pentium 4": UP, "Sandy Bridge": LEFT, "Haswell": UP,
                    "Skylake": UP, "Sunny Cove": LEFT, "Apple M1 (Firestorm)": LEFT, "Golden Cove": LEFT}.get(name, RIGHT)
            t.next_to(dt, side, buff=0.1)
            dots.add(VGroup(dt, t))
        ours = DashedLine(ax.c2p(1994, 128), ax.c2p(2026, 128), color=HEAD, stroke_width=2)
        ol = label(r"our core: \ 128", font_size=18, color=HEAD).next_to(ax.c2p(2026, 128), UP, buff=0.05).shift(
            LEFT * 0.8)
        fn = note("Firestorm measured separately: \\ $\\sim330$ coalesced retire groups; \\\\ $\\sim623$ rename-retire entries (Dougall Johnson; reverse engineered)",
                  font_size=17).to_edge(DOWN, buff=0.15)
        with self.voiceover(
            
            
            "How many instructions can a core keep in flight? <bookmark mark='a'/> In the nineties, somewhere "
            "between thirty and eighty. <bookmark mark='b'/> By the time of Haswell and Skylake, around two "
            "hundred. <bookmark mark='c'/> And now several hundred, up to five hundred and twelve. Be a little "
            "careful: different makers count different things. For Apple's Firestorm we only have outside "
            "measurements, by Dougall Johnson, and they don't fit on the same scale. So they're in a note of "
            "their own. <bookmark mark='d'/> Our own core has room for a hundred and twenty-eight. On this "
            "chapter it never fills up. And a big number doesn't tell you how fast your program will be."
        ) as vo:
            self.play(FadeIn(head), Create(ax))
            groups = {"a": [0, 1, 2], "b": [3, 4, 5, 6, 7, 8], "c": [9, 10, 11, 12]}
            for mk, idx in groups.items():
                if mk != "a":
                    vo.wait_until(mk)
                self.play(LaggedStart(*[FadeIn(dots[i], scale=1.3) for i in idx], lag_ratio=0.2))
                if mk == "a":
                    vo.wait_until(mk)
            self.play(FadeIn(fn))
            vo.wait_until("d")
            self.play(Create(ours), FadeIn(ol))
        self.wait(0.3)
        self.clear_scene()

    # ------------------------------------------------------------------
    def widths(self):
        with self.voiceover(
            
            "Why so big? Because of memory. <bookmark mark='a'/> Say one trip to memory takes three hundred "
            "cycles. At four instructions a cycle, that's twelve hundred chances to start something. <bookmark "
            "mark='b'/> But only if there's something to start. You have to guess your way past the branches, and "
            "find work that doesn't need the missing number. <bookmark mark='c'/> People like to say how wide a "
            "core is. Ask them where. It can fetch one number of instructions, start another, and finish a third. "
            "<bookmark mark='d'/> And a longer list costs space and energy. So every maker draws the line "
            "somewhere else."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.row(*[D.chip(s) for s in (0.8, 1.4, 2.4)], buff=1.0), r"why are cores so big?", HEAD),
                B.Panel(B.row(pix.math(r"300 \times 4 = 1200", INF, 150), buff=0), r"one trip to memory: 1200 lost chances to start", INF),
                B.Panel(B.row(*[B.pic(n, 1.9) for n in ("dice", "dominoes", "hourglass")], buff=1.2), r"if they can be found, and predicted", NO),
                B.Panel(B.row(*[x for t, w in ((r"fetch", 1.9), (r"decode", 1.6), (r"issue", 2.2), (r"retire", 1.8)) for x in (pix.box(t, DATA, 48, h=w), B.arrow(0.7))][:-1], buff=0.2), r"``width'' means something else at each stage", DATA),
                B.Panel(B.row(pix.grid([[1] * 14] * 5, on=COST, side=0.36), B.pic("thermometer", 2.4), buff=1.0), r"a longer list costs area and energy", COST),
            ])
        self.clear_scene()
