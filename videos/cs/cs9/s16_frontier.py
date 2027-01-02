from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

import numpy as np

from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs9.common import (BG, CODE, COST, CTRL, DATA, FUNC, HEAD, HIST, INF, NO, PART, YES, bar_chart, box, fmt,
                                  load)


class Frontier(WatchScene):
    """The research tier (videos/cs/SYLLABUS.md 1.1): how close can a real replacement policy come to Belady, and
    what do learned policies do?"""

    def construct(self):
        self.card()
        self.way_in()
        self.insertion()
        self.learned()
        self.now()

    def way_in(self):
        with self.voiceover(
            "On the way home from a holiday, everyone knows exactly what they should have packed. <bookmark "
            "mark='a'/> By then it's too late for this trip. <bookmark mark='b'/> But it isn't useless. Remember "
            "it, and you'll pack better next time. <bookmark mark='c'/> A cache also finds out, too late, what it "
            "should have kept. Could it learn from that?"
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(picture("plane > light_bulb"), r"now you know what to pack"),
                B.Panel(picture("!handbag"), r"too late for this trip"),
                B.Panel(picture("clipboard > handbag"), r"better next time"),
                B.Panel(B.row(D.chip(2.4), B.arrow(), B.pic('brain', 2.4), buff=0.7), r"can a cache learn from hindsight?"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(15, r"Frontier: \ learning to replace", r"How close can a cache come to the crystal ball?", lit=(2007, 2016, 2019), extra=((2007, r"adaptive insertion"), (2016, r"Hawkeye"),
                                                           (2019, r"Glider")), part=PART, said="Chapter fifteen. Frontier: learning to replace.")

    def insertion(self):
        self.ask(r"Same scan, but insert new lines at the LRU end. \\ Hits?", [r"still none", r"some"], 1,
                 say="Same endless scan. Now insert each new line where it will be evicted first. Any hits?",
                 reveal="Some: part of the table stays put, and every pass hits it.")
        d = load("frontier")
        head = label(r"Where to put a new line? \ The Job's scans, \ scaled down", font_size=32).to_edge(UP, buff=0.3)
        r = d["rows"]
        vals = [100 * r[k] for k in ("lru", "random", "bip", "opt")]
        ch = bar_chart(vals, [r"LRU", r"random", r"bimodal \\ insertion", r"Belady"], [NO, FUNC, DATA, YES], height=3.2,
                       bar_w=1.2, gap=1.1, font_size=22, fmt_=lambda v: rf"{v:.0f}\%").move_to(DOWN * 0.3)
        cap = note(rf"first {d['words']:,} words: \ {d['accesses'] / 1e6:.2f} million approximate line events; \ "
                   rf"a cache of {d['cache_lines']} lines", font_size=18).next_to(ch, UP, buff=0.3)
        rule = label(r"bimodal insertion: \ put a new line at the \textit{least}-recently-used end, \ except once in 32",
                     font_size=24, color=DATA).to_edge(DOWN, buff=0.4)
        with self.voiceover(
            "This experiment replays an approximate line-event stream from the first six thousand corpus words in a "
            "cold fully associative one-hundred-twenty-eight-line cache. It is not the full instruction-level memory "
            "trace. <bookmark mark='a'/> The LRU and seeded-random bars use that same stream and capacity. <bookmark "
            "mark='b'/> Bimodal insertion usually places a newly fetched line at the LRU end, promoting a fraction "
            "of new lines to the MRU end. Here that fraction is one in thirty-two in expectation, not an exact "
            "periodic schedule. Hits update recency. <bookmark mark='c'/> MIN supplies the offline comparison under "
            "the same forced-insertion miss model. A reduced gap on this stream says nothing universal about other "
            "workloads; changing locality phases, training information or available state can change the result."
        ) as vo:
            self.play(FadeIn(head), FadeIn(cap), FadeIn(ch[0]))
            for mk, ks in (("a", [0, 1]), ("b", [2]), ("c", [3])):
                if mk != 'a':
                    vo.wait_until(mk)
                self.play(*[GrowFromEdge(ch.bars[k], DOWN) for k in ks], *[FadeIn(ch.vals[k]) for k in ks],
                          *[FadeIn(ch.names[k]) for k in ks])
                if mk == "b":
                    self.play(FadeIn(rule))
                if mk == 'a':
                    vo.wait_until(mk)
        self.wait(0.3)
        self.clear_scene()

    def learned(self):
        head = label(r"Learning from Belady", font_size=38).to_edge(UP, buff=0.4)
        items = VGroup(
            label(r"Hawkeye \ (2016): \ sampled historical OPTgen labels; \ PC-based prediction", font_size=24, color=DATA),
            label(r"Glider \ (2019): \ offline LSTM analysis; \ online unordered PC-history model", font_size=24, color=YES),
            label(r"Mockingjay \ (2022): \ reuse-distance classes; \ predicted reuse-time ordering", font_size=24, color=HEAD),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.4).move_to(UP * 0.5)
        flow = VGroup(*[VGroup(
            RoundedRectangle(width=3.0, height=.65, corner_radius=.08, stroke_color=col,
                             stroke_width=2.2, fill_color=BG, fill_opacity=1),
            label(text, font_size=21, color=col))
            for text, col in (("observed history", DATA), ("online prediction", HEAD),
                              ("replacement decision", YES))])
        flow.arrange(RIGHT, buff=.45).move_to(DOWN * 1.6)
        arrows = VGroup(*[Arrow(a.get_right(), b.get_left(), buff=0.08, color=GREY_B, stroke_width=2)
                         for a, b in zip(flow, flow[1:])])
        scope = note(r"different mechanisms; \ no complete hardware evaluation reproduced here", font_size=19).to_edge(DOWN, buff=0.35)
        with self.voiceover(
            "Three designs learn from hindsight. <bookmark mark='a'/> Hawkeye looks back at some past accesses "
            "and works out what the perfect rule would have kept. Then it learns which instructions bring in "
            "lines worth keeping. <bookmark mark='b'/> Glider, three years later, first trained a large neural "
            "network away from the chip, saw what mattered to it, and built something far cheaper that looks at "
            "the same clues. <bookmark mark='c'/> Mockingjay, in 2022, predicts when each line will be wanted "
            "again, and throws out the one that seems furthest away. They did well in their own tests, which we "
            "haven't repeated here."
        ) as vo:
            self.play(FadeIn(head))
            for mk, it in zip("abc", items):
                if mk != 'a':
                    vo.wait_until(mk)
                self.play(FadeIn(it, shift=RIGHT * 0.1))
                if mk == 'a':
                    vo.wait_until(mk)
            self.play(FadeIn(flow), Create(arrows), FadeIn(scope))
        self.wait(0.3)
        self.clear_scene()

    def now(self):
        with self.voiceover(
            "Some things are still open. <bookmark mark='a'/> How close can a cache that must guess get to one "
            "that sees the future? For simple rules there are proofs. For the learned ones, we mostly find out by "
            "trying. <bookmark mark='b'/> The pebble game has good answers for some calculations, and for others "
            "the best possible is still unknown. <bookmark mark='c'/> Machines in a data centre can now share "
            "memory over a link called CXL. How slow that is depends on how they're wired. <bookmark mark='d'/> "
            "And perhaps we've been moving the wrong thing. Some chips do their sums inside the memory, so the "
            "data hardly has to travel. They bring limits of their own."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.row(B.pic("light_bulb", 2.8), label("?", font_size=180, color=HEAD), buff=0.7), r"open questions", HEAD),
                B.Panel(B.row(B.named(B.pic("eye", 1.9), r"sees the future", YES, 50), pix.math(r"\text{vs}", GREY_B, 70), B.named(B.pic("dice", 1.9), r"must guess", NO, 50), buff=1.0), r"how close can a real policy get to the best?", YES),
                B.Panel(B.row(pix.ring(7, 1.5, chords=[(0, 3), (1, 4), (2, 6)], color=HEAD), VGroup(Dot(radius=0.4, color=NO), Dot(radius=0.4, color=NO), Dot(radius=0.4, color=DATA)).arrange(RIGHT, buff=0.3), buff=1.1), r"pebble games on other graphs", HEAD),
                B.Panel(B.row(D.server_rack(2.8), B.arrow(), pix.box(r"shared memory", CTRL, 56), B.arrow().rotate(PI), D.server_rack(2.8), buff=0.5), r"memory shared between machines", CTRL),
                B.Panel(B.row(pix.cells(("", "$+$", "", "$+$", ""), colors=[GREY_B, DATA, GREY_B, DATA, GREY_B], side=1.2, size=64), buff=0), r"or move the arithmetic into the memory", DATA),
            ])
        self.clear_scene()
