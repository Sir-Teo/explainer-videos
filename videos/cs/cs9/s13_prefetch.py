from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

import numpy as np

from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs9.common import (BG, CODE, COST, CTRL, DATA, FUNC, HEAD, HIST, INF, NO, PART, YES, bar_chart, fmt,
                                  load, mono)


class Prefetch(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.idea()
        self.measured()
        self.software()

    def way_in(self):
        with self.voiceover(
            "Watch a good nurse in an operating theatre. The surgeon puts out a hand, and the right instrument is "
            "already there. <bookmark mark='a'/> Nobody asked. The nurse has seen what usually comes next. "
            "<bookmark mark='b'/> Guess right, and the surgeon never waits. <bookmark mark='c'/> Guess wrong, and "
            "the tray fills up with clutter. Could memory hand over data before it's asked for?"
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(picture("hospital > hand"), r"already there"),
                B.Panel(picture("brain > crystal"), r"what usually comes next?"),
                B.Panel(picture("!hourglass"), r"guess right: no waiting"),
                B.Panel(picture("pile"), r"guess wrong: clutter"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(12, r"Prefetching", r"Can the cache fetch a line before it is asked?", lit=(1995,), extra=((1995, r"stride prefetchers"),), part=PART, said="Chapter twelve. Prefetching.")

    def idea(self):
        with self.voiceover(
            "The idea is to fetch data before anyone asks. Guess early enough, and the wait disappears. <bookmark "
            "mark='a'/> The simplest guess is the neighbour: after this line, get the next one. <bookmark "
            "mark='b'/> A better one watches for a pattern. If you've been stepping by three lines, it fetches "
            "three further on. In our simulator those guesses arrive at once and for free, which is kinder than "
            "real life. <bookmark mark='c'/> A program that knows where it's going can also drop a hint. "
            "<bookmark mark='d'/> And a wrong guess does harm. It wastes a trip, and it can push out something "
            "you needed. So designers of real prefetchers worry about being right, and being on time."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.row(pix.cells(("", "", "", "", ""), color=GREY_B, lit=(1,), side=1.0), pix.math("?", HEAD, 150), buff=0.6), r"guess the next address, fetch it early", HEAD),
                B.Panel(pix.cells(("", r"$\ell$", r"$\ell{+}1$", "", "", ""), colors=[GREY_C, HEAD, DATA, GREY_C, GREY_C, GREY_C], side=1.6, size=56), r"next-line: always take the neighbour too", DATA),
                B.Panel(pix.cells(["", r"$\bullet$", "", r"$\bullet$", "", r"$\bullet$", "", r"$+d$", "", r"$+2d$"], colors=[GREY_C, HEAD, GREY_C, HEAD, GREY_C, HEAD, GREY_C, YES, GREY_C, YES], side=1.0, size=44), r"stride: spot the step, and keep stepping", YES),
                B.Panel(pix.code("__builtin_prefetch(p)", color=CTRL, size=64), r"or the program says so itself", CTRL),
                B.Panel(B.row(pix.box(r"useful line", GREY_B, 54), pix.cross(1.0), B.arrow().rotate(PI), pix.box(r"wrong guess", NO, 54), buff=0.5), r"a wrong guess throws something out", NO),
            ])
        self.clear_scene()

    def measured(self):
        d = load("scancost")["rows"]
        head = label(r"Synthetic scan: \ beyond assigned L2, \ within assigned L3", font_size=32).to_edge(UP, buff=0.35)
        r = d[-1]
        vals = [r["ideal"]["per_entry"], r["hierarchy"]["per_entry"], r["no prefetch"]["per_entry"]]
        ch = bar_chart(vals, ["default load model", "latency model, \\\\ free prefetch", "latency model, \\\\ no prefetch"],
                       [GREY_B, YES, NO], height=3.4, bar_w=1.4, gap=1.4, font_size=22,
                       fmt_=lambda v: f"{v:.2f}").move_to(DOWN * 0.3)
        yl = note(r"cycles/entry: \ (three passes - one pass)/two; \ assumed 885 MHz", font_size=18).next_to(
            ch, UP, buff=0.3).align_to(ch, LEFT)
        cold = label(rf"the first, \ cold pass: \ {r['hierarchy']['cold_pass']:.2f} \ with prefetching, \ "
                     rf"{r['no prefetch']['cold_pass']:.2f} \ without", font_size=22, color=GREY_A).to_edge(DOWN, buff=0.4)
        with self.voiceover(
            "Does it help our kind of program? Here is a scan over a table too big for the middle cache. "
            "<bookmark mark='a'/> The first bar pretends memory is perfect. <bookmark mark='b'/> The second uses "
            "real-sized caches, with the stride guesses switched on. It's almost the same. But remember that in "
            "our simulator guesses are free and instant, so this is the best case. <bookmark mark='c'/> The third "
            "switches the guesses off, and now you see the waiting. The labels compare a scan that starts from "
            "nothing with one that finds the table already in the cache."
        ) as vo:
            self.play(FadeIn(head), FadeIn(yl), FadeIn(ch[0]))
            for mk, k in zip("abc", range(3)):
                if mk != 'a':
                    vo.wait_until(mk)
                self.play(GrowFromEdge(ch.bars[k], DOWN), FadeIn(ch.vals[k]), FadeIn(ch.names[k]))
                if mk == 'a':
                    vo.wait_until(mk)
            self.play(FadeIn(cold))
        self.wait(0.3)
        self.clear_scene()

    def software(self):
        self.ask(r"Random reads, \\ but the indices are known in advance. \\ Can prefetch hints help?", [r"no", r"yes"], 1,
                 say="The reads are random, but the program knows the indices in advance. Can prefetch hints help?",
                 reveal="Yes: request each line well before it's needed, and the waiting overlaps.")
        d = load("swprefetch")
        head = label(r"Software prefetch: \ a cautionary measurement", font_size=34).to_edge(UP, buff=0.4)
        code = VGroup(mono("for (i = 0; i < n; i++) {", 20),
                      mono("    if (i + 16 < n) __builtin_prefetch(&a[idx[i + 16]]);", 19, color=HEAD),
                      mono("    sum += a[idx[i]];                      // random lines of 256 MiB", 20),
                      mono("}", 20)).arrange(DOWN, aligned_edge=LEFT, buff=0.1).move_to(UP * 1.0)
        res = VGroup(
            label(rf"16 million random lookups: \ {d['plain']:.2f} s plain, \ {d['prefetch']:.2f} s with the prefetch",
                  font_size=26, color=NO),
            label("timings do not count in-flight misses or isolate the cause", font_size=24, color=GREY_A),
            label("lookahead needs known future addresses or independent work; \\ measure the result",
                  font_size=24, color=HEAD),
        ).arrange(DOWN, buff=0.25).to_edge(DOWN, buff=0.5)
        with self.voiceover(
            "We tried a hint ourselves. The program adds up numbers scattered at random over a big array, and it "
            "has the list of where to go, so it can ask for a number sixteen steps ahead. <bookmark mark='a'/> "
            "Here are the times, the best of three runs each. <bookmark mark='b'/> A hint can only save what's "
            "left to save: the processor may already overlap these reads by itself, and each hint costs an "
            "instruction. <bookmark mark='c'/> And if each address is only found inside the last item, there's "
            "nothing to hint at. You can't ask for a place you don't know yet. So try it, and time it."
        ) as vo:
            self.play(FadeIn(head), FadeIn(code))
            for mk, r in zip("abc", res):
                if mk != 'a':
                    vo.wait_until(mk)
                self.play(FadeIn(r, shift=UP * 0.1))
                if mk == 'a':
                    vo.wait_until(mk)
        self.wait(0.3)
        self.clear_scene()
