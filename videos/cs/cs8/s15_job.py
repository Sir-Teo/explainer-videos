from __future__ import annotations

import numpy as np

from explainer import storyboard as B
from explainer.boards import picture
from explainer.industry import draw as D
from explainer.cs import *  # noqa: F403
from videos.cs.cs8.common import (BG, CODE, COST, CTRL, DATA, FUNC, HEAD, HIST, INF, NO, PART, YES, box, fmt, load,
                                  mono, sci)


class Job(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.stack()
        self.model()
        self.corpus()

    def way_in(self):
        with self.voiceover(
            "The box says these running shoes will make you faster. Everybody in the shop agrees. <bookmark "
            "mark='a'/> There's only one way to find out. Same hill, same watch, old shoes, then new shoes. "
            "<bookmark mark='b'/> Our processor has had a lot of new shoes by now: renaming, guessing, queues, a "
            "whole ring of waiting results. <bookmark mark='c'/> Time to run the same hill again."
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(B.row(D.sneaker(2.8), B.say_(r'faster!', '#FFD166', 110), buff=0.8), r"says the box"),
                B.Panel(B.row(D.person(2.2), Polygon([-2, -1, 0], [2, -1, 0], [2, 1, 0], color='#4CD98A', fill_opacity=0.7), B.pic('clock', 2.0), buff=0.6), r"same hill, same watch"),
                B.Panel(B.row(D.chip(2.2), *[D.sneaker(1.5) for _ in range(4)], buff=0.4), r"lots of new shoes"),
                B.Panel(B.row(D.bookshelf(2.5), B.arrow(), D.chip(2.0), B.arrow(), B.pic('clock', 2.0), buff=0.5), r"the same Job, once more"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(14, r"The Job out of order", r"Where do the Job's cycles go now?", part=PART, said="Chapter fourteen. The Job out of order.")

    # ------------------------------------------------------------------
    def stack(self):
        self.ask(r"The Job on the out-of-order core, \\ against Part 7's pipeline. Faster by about...",
                 [r"$1.2\times$", r"$2.5\times$", r"$10\times$"], 1,
                 say="The Job on the out-of-order core. How much faster than Part 7's pipeline?",
                 reveal="About two and a half times.")
        sp = load("speculate")["rows"]
        h = load("hook")
        head = label("Chapter 1 CPI: counterfactual accounting, not unique causes", font_size=34).to_edge(UP, buff=0.3)
        n = sp["tournament"]["committed"]
        cpi_pipe = h["pipeline"]["cpi"]
        cpi_perf = 1 / sp["perfect"]["ipc"]
        cpi_real = 1 / sp["tournament"]["ipc"]
        ideal = 0.25
        parts = [(r"4-wide retirement \\ floor", ideal, GREY_B), (r"oracle-assisted \\ gap above floor", cpi_perf - ideal, FUNC),
                 (r"configuration \\ gap", cpi_real - cpi_perf, NO)]
        S = 9.0
        bar = VGroup()
        x = 0
        for nm, v, c in parts:
            w = S * v
            r = Rectangle(width=w, height=0.9, stroke_color=BG, stroke_width=2, fill_color=c, fill_opacity=0.8)
            r.move_to([x + w / 2, 0, 0])
            t = label(rf"{nm} \\ {v:.3f}", font_size=19, color=WHITE).move_to(r)
            if t.width > w - 0.1:
                t = label(rf"{nm} \\ {v:.3f}", font_size=17, color=c).next_to(r, DOWN, buff=0.15)
            bar.add(VGroup(r, t))
            x += w
        bar.move_to(UP * 0.9).to_edge(LEFT, buff=1.5)
        tot = label(rf"CPI {cpi_real:.3f} \ (IPC {1 / cpi_real:.2f})", font_size=26, color=HEAD).next_to(bar, UP,
                                                                                                    buff=0.3)
        pipe = Rectangle(width=S * cpi_pipe, height=0.5, stroke_width=0, fill_color=GREY_D, fill_opacity=0.6)
        pipe.next_to(bar, DOWN, buff=1.1).align_to(bar, LEFT)
        pl = label(rf"Part 7's pipeline: \ CPI {cpi_pipe:.3f}", font_size=22, color=GREY_A).move_to(pipe)
        share = label(rf"oracle-assisted run: {100 * ((cpi_real - cpi_perf) / cpi_real):.0f}\% fewer cycles \\ "
                      r"configuration comparison; not unique time spent on branches", font_size=24, color=NO).to_edge(DOWN, buff=0.6)
        with self.voiceover(
            
            "Where do the cycles go? <bookmark mark='a'/> Our core can finish four instructions a cycle. So each "
            "one costs at least a quarter of a cycle. <bookmark mark='b'/> Tell it every branch in advance, and "
            "it needs about zero point three one seven. <bookmark mark='c'/> With real guessing, about zero point "
            "five two nine. <bookmark mark='d'/> The pipeline from Part 7 needed about one point two. <bookmark "
            "mark='e'/> So knowing the answers would save about forty percent of the cycles on this chapter. It "
            "doesn't follow that all of that is lost to branches, because everything in a core affects everything "
            "else. But it does show you where to look."
        ) as vo:
            self.play(FadeIn(head))
            for mk, k in zip("abc", range(3)):
                if mk != "a":
                    vo.wait_until(mk)
                self.play(GrowFromEdge(bar[k], LEFT))
                if mk == "a":
                    vo.wait_until(mk)
            self.play(FadeIn(tot))
            vo.wait_until("d")
            self.play(GrowFromEdge(pipe, LEFT), FadeIn(pl))
            vo.wait_until("e")
            self.play(FadeIn(share))
        self.wait(0.3)
        self.clear_scene()

    # ------------------------------------------------------------------
    def model(self):
        j = load("job")
        ck = j["check"]
        head = label(r"From passages to the corpus", font_size=36).to_edge(UP, buff=0.35)
        s = j["samples"]
        x = np.array([r["instructions"] for r in s], float) / 1e6
        y = np.array([r["cycles"] for r in s], float) / 1e6
        ax = Axes(x_range=[0, 7, 1], y_range=[0, 3.5, 1], x_length=7.0, y_length=4.0, tips=False,
                  axis_config={"color": GREY_C, "font_size": 16}).move_to(LEFT * 2.4 + DOWN * 0.4)
        ax.x_axis.add_numbers(list(range(0, 8)), font_size=16, num_decimal_places=0)
        ax.y_axis.add_numbers([0, 1, 2, 3], font_size=16, num_decimal_places=0)
        xl = note(r"millions of instructions", font_size=18).next_to(ax, DOWN, buff=0.15)
        yl = note(r"millions of cycles", font_size=18).next_to(ax, UP, buff=0.05).align_to(ax, LEFT)
        dots = VGroup(*[Dot(ax.c2p(a, b), radius=0.06, color=DATA) for a, b in zip(x, y)])
        chk = Dot(ax.c2p(ck["instructions"] / 1e6, ck["cycles"] / 1e6), radius=0.1, color=YES)
        guide = DashedLine(ax.c2p(0, 0), ax.c2p(7, 3.5), color=GREY_D, stroke_width=2)
        gl = label(r"IPC 2", font_size=18, color=GREY_B).next_to(ax.c2p(4.4, 2.2), UP + LEFT, buff=0.05)
        cl = label(r"the check passage", font_size=18, color=YES).next_to(chk, LEFT, buff=0.15)
        side = VGroup(
            flush("24 slices of 400 to 4000 characters; \\\\ features count encoded bytes", font_size=22, color=DATA),
            flush(r"cycles fitted as a linear function \\ of the text's events \ (words, \ entries scanned, \ \dots)",
                  font_size=22, color=GREY_A),
            flush(rf"heldout: 16000 chars / 16019 bytes \\ measured: {ck['cycles']:,} cycles \\ "
                  rf"predicted: {ck['predicted']:,.0f} ({100 * ck['error']:+.2f}\%)", font_size=22, color=YES),
        ).arrange(DOWN, buff=0.35, aligned_edge=LEFT).to_edge(RIGHT, buff=0.4)
        with self.voiceover(
            
            "We can't run all thirty novels through this simulator. So we estimate. <bookmark mark='a'/> We ran "
            "twenty-four pieces of text, chosen at random, from four hundred to four thousand characters long. "
            "<bookmark mark='b'/> From those we learned how the cycles depend on things we can count: words, "
            "entries searched, letters compared. <bookmark mark='c'/> Then a test, on a longer piece of Moby-Dick "
            "that it hadn't seen. The simulator took about three point two nine million cycles. Our estimate was "
            "within zero point zero nine percent. That's one good sign. It's not a guarantee for every book."
        ) as vo:
            self.play(FadeIn(head), Create(ax), FadeIn(xl), FadeIn(yl), Create(guide), FadeIn(gl))
            vo.wait_until("a")
            self.play(LaggedStart(*[FadeIn(d_, scale=1.5) for d_ in dots], lag_ratio=0.05), FadeIn(side[0]))
            vo.wait_until("b")
            self.play(FadeIn(side[1]))
            vo.wait_until("c")
            self.play(FadeIn(chk, scale=2), FadeIn(cl), FadeIn(side[2]))
        self.wait(0.3)
        self.clear_scene()

    # ------------------------------------------------------------------
    def corpus(self):
        j = load("job")
        co = j["corpus"]
        head = label("Projected corpus runtime: \\ ledger row 2", font_size=34).to_edge(UP, buff=0.3)
        steps = VGroup(
            label(rf"projected corpus: \ ${sci(co['instructions'], 4)}$ instructions, \ ${sci(co['cycles'], 4)}$ cycles: \ "
                  rf"IPC {co['ipc']:.2f}", font_size=24, color=HEAD),
            label(rf"assumed teaching clock: {j['clock_mhz']:.0f} MHz; \ no out-of-order gate timing result", font_size=21, color=GREY_A),
        ).arrange(DOWN, buff=0.2).move_to(UP * 1.9)
        rows = j["ledger"] + [{"part": p_, "label": t} for p_, t in ((9, r"caches"), (10, r"four cores"),
                                                                     (13, r"an optimizing compiler"),
                                                                     (16, r"sort, then count"), (17, r"a hash table"))]
        led = ledger_table(rows, shown=3, highlight=(2,), font_size=21, row_h=0.38, label_width=4.8).move_to(DOWN * 1.1)
        res = label(rf"{human_time(j['ledger'][1]['seconds'])} $\to$ {human_time(co['seconds'])}: \ "
                    rf"{j['speedup']:.2f} times: fitted projections at the shared assumed clock", font_size=26,
                    color=COST).to_edge(DOWN, buff=0.25)
        with self.voiceover(
            
            "Now the whole library. <bookmark mark='a'/> About a hundred and seven billion instructions, in an "
            "estimated fifty point seven billion cycles. That's about two point one per cycle. <bookmark "
            "mark='b'/> To turn cycles into seconds we need a clock. We'll borrow the one from Part 7, eight "
            "hundred and eighty-five megahertz. Nobody has checked that this bigger core could really keep up "
            "with it. If it can, the Job takes about fifty-seven seconds. <bookmark mark='c'/> The pipeline took "
            "about two and a half times as long. That goes in the ledger, as an estimate, with its assumptions "
            "beside it."
        ) as vo:
            self.play(FadeIn(head), FadeIn(steps[0]))
            vo.wait_until("a")
            self.play(FadeIn(steps[1]))
            vo.wait_until("b")
            self.play(FadeIn(led.axis), LaggedStart(*[FadeIn(r) for r in led.rows], lag_ratio=0.1))
            vo.wait_until("c")
            self.play(FadeIn(res))
        self.wait(0.3)
        self.clear_scene()
