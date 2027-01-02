from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

import numpy as np

from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs10.common import (BG, CODE, CORE_COLORS, CTRL, DATA, FUNC, HEAD, NO, PART, YES, bar_chart,
                                   grid_table, load, mono, timeline)


class Atomics(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.lost()
        self.instructions()
        self.costs()

    def way_in(self):
        with self.voiceover(
            "A note on the savings jar says one hundred. Two people come in at the same moment, each with ten to "
            "put in. <bookmark mark='a'/> Both read the note. Both add ten in their heads. Both write one hundred "
            "and ten. <bookmark mark='b'/> But there's one hundred and twenty in the jar. <bookmark mark='c'/> "
            "Each of them did the sum correctly. So what went wrong?"
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(B.row(B.pic('piggy', 2.8), B.say_(r'100', '#FFD166', 130), buff=0.8), r"two people, ten each"),
                B.Panel(B.row(B.say_(r'110', '#FF7A7A', 130), B.say_(r'110', '#FF7A7A', 130), buff=1.4), r"both write the same"),
                B.Panel(B.row(B.pic('piggy', 2.8), B.say_(r'120', '#4CD98A', 130), buff=0.8), r"what's really inside"),
                B.Panel(picture("calculator > ?"), r"every sum was right"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(6, r"Atomic instructions", r"How do two cores agree on anything?", lit=(1964, 1991), extra=((1964, r"test-and-set, \ IBM System/360"), (1991, r"Herlihy: \ wait-free "
                                                                                    r"synchronization")), part=PART, said="Chapter six. Atomic instructions.")

    # ------------------------------------------------------------------
    def lost(self):
        self.ask(r"Two threads each add 1 to a shared counter, \\ a million times, unsynchronized. Final count?",
                 [r"2{,}000{,}000", r"less than 2{,}000{,}000", r"more"], 1,
                 say="Two threads each add one to a shared counter a million times, with no synchronization. The final count?",
                 reveal="Less than two million. Read, add, write is three steps, and the other thread gets in between.")
        at = load("atomics")["rows"][0]["t4"]
        head = label(r"A lost update", font_size=36).to_edge(UP, buff=0.35)
        code = mono("long v = atomic_load_explicit(&count, memory_order_relaxed);\n"
                    "atomic_store_explicit(&count, v + 1, memory_order_relaxed);", 18).next_to(head, DOWN, buff=0.35)
        t0 = timeline(["load 5", "add: 6", "store 6"], CORE_COLORS[0], -4.6, 0.6, dx=1.7)
        t1 = timeline(["load 5", "add: 6", "store 6"], CORE_COLORS[1], -2.9, -0.4, dx=1.7)
        n0 = label(r"thread 0", font_size=20, color=CORE_COLORS[0]).next_to(t0, LEFT, buff=0.3)
        n1 = label(r"thread 1", font_size=20, color=CORE_COLORS[1]).next_to(t1, LEFT, buff=0.3).align_to(n0, LEFT)
        tl = Arrow(LEFT * 5.8 + DOWN * 1.1, RIGHT * 3.2 + DOWN * 1.1, color=GREY_C, stroke_width=2, buff=0)
        tll = label(r"time", font_size=18, color=GREY_B).next_to(tl, RIGHT, buff=0.1)
        res = label(r"two increments, \ and the count went from 5 to 6", font_size=24, color=NO).next_to(tl, DOWN,
                                                                                                       buff=0.35)
        meas = label(rf"four threads, \ ten million increments each, \ on this computer: \ the count reaches "
                     rf"{min(at['count']):,} to {max(at['count']):,} \ of {at['expected']:,}", font_size=22,
                     color=HEAD).to_edge(DOWN, buff=0.35)
        with self.voiceover(
            f"Coherence keeps the caches in agreement about each line. It does not make a sequence of operations indivisible. <bookmark mark='a'/> In our defined C demonstration, a relaxed atomic load, local addition and separate relaxed atomic store form three steps. Each access is atomic; their combination is not an atomic increment. <bookmark mark='b'/> Thread zero loads five. Before it stores, thread one also loads five. Both add one; both store six. <bookmark mark='c'/> Two increments, and the counter went up by one. <bookmark mark='d'/> On this computer, four threads each adding one to a shared counter ten million times end with a count of between {min(at['count']) / 1000000.0:.0f} and {max(at['count']) / 1000000.0:.0f} million, out of forty. The counts shown are measured outcomes, not a guaranteed lost fraction. Using an ordinary non-atomic C variable for this race would instead make the program undefined."
        ) as vo:
            self.play(FadeIn(head), run_time=0.5)
            self.play(FadeIn(code), run_time=0.6)
            vo.wait_until('a')
            vo.wait_until("b")
            self.play(FadeIn(n0), FadeIn(n1), Create(tl), FadeIn(tll))
            for k in range(3):
                self.play(FadeIn(t0[k]), FadeIn(t1[k]), run_time=0.6)
            vo.wait_until("c")
            self.play(FadeIn(res))
            vo.wait_until("d")
            self.play(FadeIn(meas))
        self.wait(0.3)
        self.clear_scene()

    # ------------------------------------------------------------------
    def instructions(self):
        with self.voiceover(
            (
            
            "The fix needs help from the hardware: one instruction that reads, changes and writes a place in "
            "memory, with nobody able to cut in. <bookmark mark='a'/> The oldest is test-and-set, on IBM's "
            "System/360 in 1964. It sets a flag, and tells you whether it was set already. That makes a lock: "
            "whoever finds it unset has the key. <bookmark mark='b'/> Fetch-and-add adds to a number and hands "
            "back the old value. That's our counter, in one go. <bookmark mark='c'/> Compare-and-swap writes a "
            "new value only if the old one is still what you expect, and says whether it did. <bookmark "
            "mark='d'/> Some chips split the job into two halves, and the second half fails if anyone touched the "
            "place in between. Then you try again. <bookmark mark='e'/> Underneath, the core usually takes the "
            "cache line for itself and holds on to it until it has finished."
        )
        ) as vo:
            B.storyboard(self, vo, "abcde", [
                B.Panel(B.pair(B.pic("lock"), pix.box("read, change, write", "#5BA8FF", 52), h=2.6, w=3.6, buff=0.7), r"one step nobody can cut"),
                B.Panel(B.then(B.pair(pix.cells("0", side=1.6, size=80)), B.pair(pix.cells("1", lit=(0,), side=1.6, size=80), B.pic("lock"))), r"test-and-set: who got the 0?"),
                B.Panel(B.then(B.pair(B.say_(r"7", "#4CD98A")), B.pair(B.say_(r"8", "#4CD98A"), pix.box("+1", "#5BC98C", 72))), r"fetch-and-add: the counter, at last"),
                B.Panel(B.then(B.pair(pix.box("still 7?", "#F6C453", 60)), B.pair(B.say_(r"8", "#B79CFF"))), r"compare-and-swap: only if unchanged"),
                B.Panel(B.then(B.pair(D.ticket(2.6, text="")), B.pair(B.pic("shield_check"))), r"reserve, then store if still yours"),
                B.Panel(B.pair(D.chip(1.6), B.say_(r"$\ne$", "#48D6C8"), D.chip(1.6, "#5BA8FF"), h=2.2, w=3.0, buff=0.6), r"each chip has its own way"),
            ])
        self.clear_scene()

    # ------------------------------------------------------------------
    def costs(self):
        rows = load("atomics")["rows"]
        head = label(r"Counting correctly: \ the price, \ measured", font_size=34).to_edge(UP, buff=0.3)
        good = rows[1:]
        names = [r"fetch-and-add", r"CAS loop", r"mutex", r"spinlock \\ (test-and-set)"]
        v1 = [r["t1"]["ns"] for r in good]
        v4 = [r["t4"]["ns"] for r in good]
        c = bar_chart(v1 + v4, names + names, [YES, CTRL, DATA, FUNC] * 2, height=3.2, bar_w=0.62, gap=0.45,
                      fmt_=lambda v: f"{v:.0f}", font_size=17).move_to(DOWN * 0.4)
        for k in range(4, 8):
            c.bars[k].set_fill(opacity=0.95)
            c.bars[k - 4].set_fill(opacity=0.45)
        g1 = label(r"one thread", font_size=22, color=GREY_A).next_to(VGroup(*c.bars[:4]), UP, buff=1.0)
        g4 = label(r"four threads, \ one counter", font_size=22, color=GREY_A).next_to(VGroup(*c.bars[4:]), UP,
                                                                                         buff=0.2)
        yl = note(r"elapsed ns / all increments; \ correct four-thread totals: \ 40,000,000", font_size=18).to_edge(
            DOWN, buff=0.3)
        plain = rows[0]["t1"]["ns"]
        cmp_ = label(rf"separate relaxed load/store: \ {plain:.1f} ns \ (not an atomic increment)", font_size=20, color=NO).next_to(head, DOWN,
                                                                                                          buff=0.2)
        with self.voiceover(
            f"Here are four correct counters, timed on this host with their final counts checked. The vertical unit is elapsed nanoseconds per aggregate increment, unlike the previous chapter's per-thread interval. <bookmark mark='a'/> With one thread, the split relaxed load-store counter takes {plain:.0f} nanoseconds per increment. Fetch-and-add, a compare-and-swap retry loop, a mutex and a simple test-and-set spinlock have the costs in the chart. These timings include the surrounding loop and implementation overhead, not just instruction latency. <bookmark mark='b'/> Four threads contend for one counter. Ownership transfers, retries, scheduling and lock behavior all matter. Fetch-and-add performs one atomic update per call; CAS may retry, and a test-and-set spinlock may generate heavy traffic while waiting. The ranking belongs to this benchmark and this run. Reducing shared updates is often a larger improvement than choosing a cheaper primitive."
        ) as vo:
            self.play(FadeIn(head))
            B.beside(self, vo, (-5.75, 5.75, -2.8, 2.4), [None, "The vertical unit"], [
                ("clock + clipboard", r"timed, and the final count checked"), ("clock / calculator", r"nanoseconds for each increment")], until="a")
            self.play(FadeIn(cmp_), FadeIn(yl), FadeIn(c[0]), FadeIn(g1), *[GrowFromEdge(c.bars[k], DOWN) for k in range(4)],
                      *[FadeIn(c.vals[k]) for k in range(4)], *[FadeIn(c.names[k]) for k in range(4)])
            vo.wait_until("b")
            self.play(FadeIn(g4), *[GrowFromEdge(c.bars[k], DOWN) for k in range(4, 8)],
                      *[FadeIn(c.vals[k]) for k in range(4, 8)], *[FadeIn(c.names[k]) for k in range(4, 8)])
        self.wait(0.3)
        self.clear_scene()
