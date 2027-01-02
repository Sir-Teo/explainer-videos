from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

import numpy as np

from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs9.common import (BG, CODE, COST, CTRL, DATA, FUNC, HEAD, HIST, INF, NO, PART, REFERENCE_GHZ, YES, bar_chart, fmt,
                                  load, sci, size_label)


class Job(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.scans()
        self.without()
        self.price()
        self.ledger()

    def way_in(self):
        with self.voiceover(
            "A delivery driver complains that the van is too slow. <bookmark mark='a'/> Before you buy a new one, "
            "ride along for a day with a stopwatch. <bookmark mark='b'/> How much of the day is driving, how much "
            "is waiting, and how much is calling at houses that never needed a visit? <bookmark mark='c'/> We "
            "have a program to speed up. Let's ride along with it."
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(picture("van"), r"is the van too slow?"),
                B.Panel(B.row(D.van(2.8), B.pic('clock', 2.4), buff=0.9), r"ride along with a stopwatch"),
                B.Panel(picture("pie"), r"where does the day go?"),
                B.Panel(picture("code_page > clock"), r"now time the program"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(14, r"The Job meets memory", "What does the sampled memory model project?", part=PART, said="Chapter fourteen. The Job meets memory.")

    # ------------------------------------------------------------------
    def scans(self):
        self.ask(r"Scan more lines than the cache holds, in order, again and again. \\ With LRU, the hit rate?",
                 [r"most accesses hit", r"half hit", r"none hit"], 2,
                 say="Scan, in order, more lines than the cache holds, over and over. With LRU replacement, how many hits?",
                 reveal="None. LRU always evicts exactly the line the scan needs next.")
        sc = load("scans")
        head = label("Table-length prefix stream: \\ exact LRU counting within this model", font_size=34).to_edge(UP, buff=0.3)
        idea = VGroup(
            label(r"nonempty length-field scan: \ lines $0,1,\dots,e$; \ empty scan: no lines", font_size=23, color=GREY_A),
            label("repeated line $\\ell$ hits FA-LRU \\ $\\iff$ \\ previous covering scan had at most $C$ lines", font_size=24, color=HEAD),
            label(rf"so {sc['words'] / 1e6:.1f} million scans give all {sc['line_reads'] / 1e9:.1f} billion line reads' "
                  r"fates, \ in seconds", font_size=24, color=GREY_A),
        ).arrange(DOWN, buff=0.18).next_to(head, DOWN, buff=0.3)
        rows = sc["rows"]
        ax = Axes(x_range=[0, len(rows) - 1, 1], y_range=[0, 1, 0.25], x_length=8.0, y_length=2.8, tips=False,
                  axis_config={"color": GREY_C, "font_size": 16}).to_edge(DOWN, buff=0.75)
        ax.y_axis.add_numbers([0, 0.5, 1], font_size=16, num_decimal_places=1)
        xt = VGroup(*[label(size_label(r["kb"] * 1024), font_size=15, color=GREY_B).next_to(ax.c2p(k, 0), DOWN,
                                                                                           buff=0.1)
                      for k, r in enumerate(rows)])
        lru = VMobject(color=NO, stroke_width=4).set_points_as_corners([ax.c2p(k, r["lru"]) for k, r in enumerate(rows)])
        front = VMobject(color=YES, stroke_width=4).set_points_as_corners(
            [ax.c2p(k, r["keep_front"]) for k, r in enumerate(rows)])
        ll = label(r"LRU", font_size=20, color=NO).next_to(ax.c2p(3, rows[3]["lru"]), UP, buff=0.1)
        lf = label("pin $C-1$ lines; \\ one transient slot", font_size=20, color=YES).next_to(ax.c2p(5, rows[5]["keep_front"]),
                                                                                   LEFT, buff=0.1)
        with self.voiceover(
            "How can we count misses over billions of visits? By noticing a pattern. <bookmark mark='a'/> Every "
            "scan starts at the top of the table and stops somewhere. Just look at the table, and leave out the "
            "letters. <bookmark mark='b'/> Suppose we come back to line l. What has been touched since? Exactly "
            "what the last scan that got this far touched. So it's a hit if that scan fitted in the cache, and a "
            "miss if it didn't. <bookmark mark='c'/> One number for each scan settles everything, so the whole "
            "count takes seconds. <bookmark mark='d'/> The green curve shows what a smarter rule could do: keep "
            "the front of the table for good, and use one spare place for the rest. Perfect foresight would do at "
            "least as well."
        ) as vo:
            self.play(FadeIn(head))
            for mk, it in zip("abc", idea):
                if mk != 'a':
                    vo.wait_until(mk)
                self.play(FadeIn(it))
                if mk == 'a':
                    vo.wait_until(mk)
            vo.wait_until("d")
            self.play(Create(ax), FadeIn(xt))
            self.play(Create(lru), FadeIn(ll), run_time=1.5)
            self.play(Create(front), FadeIn(lf), run_time=1.5)
        self.wait(0.3)
        self.clear_scene()

    # ------------------------------------------------------------------
    def without(self):
        sc = load("scans")
        j = load("job")
        lat = j["clocks"]["pebble"]["latencies"]
        dram_s = sc["line_reads"] * lat[3] / (884.9557522123894e6)
        with self.voiceover(
            "Here is a deliberately serialized waiting-budget calculation. <bookmark mark='a'/> Assign the selected "
            "large-working-set delay to every abstract table-line visit, convert it at the Pebble clock, and "
            "allow no overlap. <bookmark mark='b'/> The product is the displayed number of minutes. It is neither a "
            "measured no-cache corpus execution nor a general lower or upper bound for actual runtime: real transfer "
            "size, reuse, bandwidth, parallelism and instruction work all matter. <bookmark mark='c'/> Compare it "
            "with the fitted ledger only as an illustration of how assumptions change the apparent cost."
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(B.row(D.chip(2.0), pix.math(r"\cdots", GREY_C, 150), pix.cells([""] * 8, color=GREY_B, side=0.6), buff=0.7), r"and with no cache at all?", HEAD),
                B.Panel(pix.math(rf"{sc['line_reads'] / 1e9:.1f}\text{{ billion}} \times {lat[3]}\text{{ cycles}}", NO, 110), r"wait for every single look", NO),
                B.Panel(B.row(B.pic("clock", 2.6), B.named(B.say_(f"{dram_s / 60:.0f}", HEAD, 190), r"minutes of waiting", GREY_A, 52), buff=1.1), r"if nothing ever overlaps", HEAD),
                B.Panel(B.row(D.calculator(2.4), label(r"$\neq$", font_size=130, color=NO), B.pic("clock", 2.2), buff=0.9), r"a sum on paper, not a measurement", YES),
            ])
        self.clear_scene()

    # ------------------------------------------------------------------
    def price(self):
        j = load("job")
        head = label(r"What the misses cost", font_size=36).to_edge(UP, buff=0.35)
        p = j["clocks"]["pebble"]
        n = j["clocks"]["comparison clock"]
        lines = VGroup(
            label(rf"sampled events: \ {100 * j['m_table']:.0f}\% table and {100 * j['m_pool']:.0f}\% first-letter "
                  r"events miss modeled L1", font_size=24, color=GREY_A),
            label(rf" 885 MHz \ (cumulative proxies {', '.join(map(str, p['latencies']))} cycles): \ "
                  rf"fitted increment $+{100 * j['change']:.2f}\%$", font_size=23, color=YES),
            label(rf"turn off the prefetcher: \ $+{100 * j['no_prefetch_change']:.1f}\%$", font_size=24, color=CTRL),
            label(rf"illustrative {REFERENCE_GHZ:g} GHz \ ({', '.join(map(str, n['latencies']))} cycles): \ "
                  rf"$+{100 * n['prefetch']['extra_cycles'] / j['row2']['cycles']:.0f}\%$", font_size=24, color=NO),
        ).arrange(DOWN, buff=0.35).move_to(DOWN * 0.1)
        with self.voiceover(
            "So what do the misses cost our word counter? We can't run all thirty novels on the simulator, so we "
            "sample four stretches of the text, and time short scans. <bookmark mark='a'/> First, how often the "
            "nearest cache misses, in those samples. <bookmark mark='b'/> Then price each miss at Pebble's clock "
            "speed. That's the extra time. <bookmark mark='c'/> Turn off the prefetcher, and the bill goes up. "
            "<bookmark mark='d'/> With a faster clock it goes up too, since each wait costs more ticks. This is "
            "an estimate. It leaves out traffic jams on the way to memory, so a real machine could pay more."
        ) as vo:
            self.play(FadeIn(head))
            for mk, l in zip("abcd", lines):
                if mk != 'a':
                    vo.wait_until(mk)
                self.play(FadeIn(l, shift=UP * 0.1))
                if mk == 'a':
                    vo.wait_until(mk)
        self.wait(0.3)
        self.clear_scene()

    # ------------------------------------------------------------------
    def ledger(self):
        j = load("job")
        head = label(r"Ledger row 3", font_size=38).to_edge(UP, buff=0.35)
        rows = j["ledger"] + [{"part": p_, "label": t} for p_, t in ((10, r"four cores"), (13, r"an optimizing compiler"),
                                                                     (16, r"sort, then count"), (17, r"a hash table"))]
        led = ledger_table(rows, shown=4, highlight=(3,), font_size=21, row_h=0.4, label_width=4.8).move_to(DOWN * 0.3)
        res = label(rf"{human_time(j['ledger'][2]['seconds'])} $\to$ {human_time(j['ledger'][3]['seconds'])}: \ "
                    r"conditional model increment; \ no full-corpus run or error bound", font_size=24,
                    color=COST).to_edge(DOWN, buff=0.35)
        with self.voiceover(
            "So here is row three of the ledger: our last estimate, with the cost of the misses added. It's an "
            "estimate built from counts and samples, since nobody has run the whole thing. <bookmark mark='a'/> "
            "And it hardly moved. Caches and prefetching make each look cheap. What they can't do is change how "
            "many looks there are. The program still reads the table far too often. The cure for that is a better "
            "way to store the words, and that comes later. A program that hops around memory, or a faster clock, "
            "would pay much more."
        ) as vo:
            self.play(FadeIn(head), FadeIn(led.axis), LaggedStart(*[FadeIn(r) for r in led.rows], lag_ratio=0.1))
            vo.wait_until("a")
            self.play(FadeIn(res))
        self.wait(0.3)
        self.clear_scene()
