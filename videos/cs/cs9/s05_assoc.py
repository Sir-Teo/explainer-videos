from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

import numpy as np

from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs9.common import (BG, CODE, COST, CTRL, DATA, FUNC, HEAD, HIST, INF, NO, PART, YES, Shelves,
                                  bar_chart, box, fmt, load, mono)


class Assoc(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.ways()
        self.replace()
        self.plru()
        self.measured()
        self.writes()

    def way_in(self):
        with self.voiceover(
            "Two neighbours are given the same parking space, number four. They fight over it every evening, "
            "while the rest of the car park stands empty. <bookmark mark='a'/> Give each of them two spaces to "
            "choose from, and most fights stop. <bookmark mark='b'/> Let everyone park anywhere, and the fights "
            "are over. But now you have to walk past every car to find your own."
        ) as vo:
            B.storyboard(self, vo, "ab", [
                B.Panel(B.row(D.car(2.8), B.say_(r'4', '#FFD166', 170), D.car(2.8, '#FF7A7A'), buff=0.6), r"two cars, one space"),
                B.Panel(B.row(D.car(2.8), B.arrow(), B.say_(r'4 \ or \ 5', '#4CD98A', 130), buff=0.6), r"a choice of two"),
                B.Panel(B.row(D.magnifier(2.4), B.many(lambda k: D.car(1.5), 6, 3), buff=0.8), r"park anywhere, then search"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(4, r"Associativity and replacement", r"When a line must go, which one?", lit=(1966,), extra=((1966, r"Belady: \ the optimal policy"),), part=PART, said="Chapter four. Associativity and replacement.")

    # ------------------------------------------------------------------
    def ways(self):
        head = label(r"The same eight lines, \ arranged three ways", font_size=34).to_edge(UP, buff=0.35)
        a = Shelves(8, 1, w=0.9, h=0.32, font_size=12)
        b = Shelves(4, 2, w=0.9, h=0.32, font_size=12)
        c = Shelves(1, 8, w=0.5, h=0.32, set_labels=False)
        ga = VGroup(a, label(r"direct-mapped \\ 8 sets $\times$ 1 way", font_size=20, color=NO))
        gb = VGroup(b, label(r"2-way set-associative \\ 4 sets $\times$ 2 ways", font_size=20, color=DATA))
        gc = VGroup(c, label(r"fully associative \\ 1 set $\times$ 8 ways", font_size=20, color=YES))
        for g in (ga, gb, gc):
            g[1].next_to(g[0], DOWN, buff=0.3)
        row = VGroup(ga, gb, gc).arrange(RIGHT, buff=1.0, aligned_edge=UP).move_to(UP * 0.2)
        cost = label("more eligible ways; \\ mapping, replacement, latency and energy still matter", font_size=24,
                     color=HEAD).to_edge(DOWN, buff=0.5)
        with self.voiceover(
            "The cure is to give each line a choice of places. Here are the same eight lines, arranged three "
            "ways. <bookmark mark='a'/> One place each: that's direct mapping. <bookmark mark='b'/> Pair them up, "
            "and two lines that used to fight can sit side by side. That's called two-way. <bookmark mark='c'/> "
            "Put all eight in one group, and any line can go anywhere: fully associative. <bookmark mark='d'/> "
            "But every extra place is one more tag to check, which costs time and energy. And more ways usually "
            "mean fewer misses, though nobody guarantees it."
        ) as vo:
            self.play(FadeIn(head))
            for mk, g in zip("abc", (ga, gb, gc)):
                if mk != 'a':
                    vo.wait_until(mk)
                self.play(FadeIn(g, shift=UP * 0.1))
                if mk == 'a':
                    vo.wait_until(mk)
            vo.wait_until("d")
            self.play(FadeIn(cost))
        self.wait(0.3)
        self.clear_scene()

    # ------------------------------------------------------------------
    def replace(self):
        self.ask(r"If you knew the future, \\ which line would you evict?",
                 [r"the least recently used", r"the one used farthest in the future", r"a random one"], 1,
                 say="If you knew every future access, which line should you evict?",
                 reveal="The one needed farthest in the future. That's Belady's optimum, and real policies guess at it.")
        with self.voiceover(
            "The set is full, and a new line has arrived. Someone has to go. <bookmark mark='a'/> The classic "
            "rule is LRU: throw out the line that has gone unused for longest. <bookmark mark='b'/> Keeping the "
            "exact order is expensive, so many chips keep a tiny tree of bits that nearly remembers it. <bookmark "
            "mark='c'/> Simpler still, throw out whichever came in first, or roll a dice. <bookmark mark='d'/> "
            "The best you could do was worked out by László Belady: throw out the line that will be wanted "
            "furthest in the future. That takes a crystal ball, so no real cache can do it. But it tells us how "
            "good the others are."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.pair(pix.cells("ABCD", side=1.2, size=56), B.say_(r"E?", "#5AC8FA"), h=2.6, w=3.6, buff=0.7), r"the set is full: who leaves?"),
                B.Panel(B.pair(pix.cells("ABCD", lit=(0,), hue="#F25F5C", side=1.2, size=56), B.pic("clock"), h=2.6, w=3.6, buff=0.7), r"LRU: the one unused for longest"),
                B.Panel(pix.tree(("", ("", "A", "B"), ("", "C", "D")), lit=(0, 1)), r"a small tree nearly remembers"),
                B.Panel(B.pair(pix.cells("ABCD", side=1.2, size=56), B.pic("dice"), h=2.6, w=3.6, buff=0.7), r"or first in, or a throw of the dice"),
                B.Panel(B.pair(B.pic("crystal"), pix.cells("ABCD", lit=(2,), hue="#F25F5C", side=1.2, size=56), h=2.6, w=3.6, buff=0.7), r"the best: used farthest in the future"),
            ])
        self.clear_scene()

    # ------------------------------------------------------------------
    def plru(self):
        head = label(r"Tree pseudo-LRU: \ three bits for four ways", font_size=34).to_edge(UP, buff=0.35)
        ways = VGroup(*[box(1.2, 0.6, rf"\text{{way {k}}}", DATA, 20) for k in range(4)]).arrange(RIGHT, buff=0.35)
        ways.move_to(DOWN * 1.6)
        n0 = Circle(radius=0.32, color=CTRL).move_to(UP * 1.2)
        n1 = Circle(radius=0.32, color=CTRL).move_to(UP * 0.0 + LEFT * 1.6)
        n2 = Circle(radius=0.32, color=CTRL).move_to(UP * 0.0 + RIGHT * 1.6)
        edges = VGroup(Line(n0.get_bottom(), n1.get_top(), color=GREY_D), Line(n0.get_bottom(), n2.get_top(), color=GREY_D),
                       *[Line(n.get_bottom(), w.get_top(), color=GREY_D) for n, w in
                         ((n1, ways[0]), (n1, ways[1]), (n2, ways[2]), (n2, ways[3]))])
        bits = [0, 0, 0]

        def bitlabels():
            return VGroup(*[MathTex(str(b), font_size=30, color=CTRL).move_to(n) for b, n in zip(bits, (n0, n1, n2))])

        cur = bitlabels()
        rule = label(r"each bit points to the half used \textit{less} recently: \ follow the bits to the victim",
                     font_size=24, color=HEAD).to_edge(DOWN, buff=0.35)
        seq = [0, 2, 1]
        with self.voiceover(
            "A four-way set can represent approximate recency with three tree bits. <bookmark mark='a'/> Each bit "
            "points toward a subtree to consider for replacement. Touching a way updates its path to point away from "
            "that way. <bookmark mark='b'/> Follow the shown accesses to ways zero, two and one. Unvisited ways "
            "still need valid-bit and free-slot handling. <bookmark mark='c'/> Once the set is full, follow the tree "
            "to its candidate victim. It need not be the exact least recently used way. An arbitrary exact order of "
            "sixteen ways has sixteen factorial possibilities, requiring at least forty-five bits to encode; a tree "
            "uses fifteen direction bits. Real implementation state and update costs depend on the chosen encoding."
        ) as vo:
            self.play(FadeIn(head), Create(edges), Create(n0), Create(n1), Create(n2), FadeIn(ways), FadeIn(cur))
            vo.wait_until("a")
            self.play(FadeIn(rule))
            vo.wait_until("b")
            for w in seq:
                # point away from the used half
                bits[0] = 1 if w < 2 else 0
                if w < 2:
                    bits[1] = 1 if w == 0 else 0
                else:
                    bits[2] = 1 if w == 2 else 0
                new = bitlabels()
                self.play(Indicate(ways[w], color=YES), Transform(cur, new), run_time=0.9)
            vo.wait_until("c")
            v = (2 + (0 if bits[2] == 0 else 1)) if bits[0] else (0 if bits[1] == 0 else 1)
            self.play(Indicate(ways[v], color=NO, scale_factor=1.2))
        self.wait(0.3)
        self.clear_scene()

    # ------------------------------------------------------------------
    def measured(self):
        d = load("policies")["rows"]["4"]
        head = label(r"Chapter 1: \ 4 KiB; \ eight-way policies versus fully associative MIN", font_size=30).to_edge(UP, buff=0.35)
        keys = ["lru", "plru", "fifo", "random", "opt (fully associative)"]
        names = [r"LRU", r"pseudo-LRU", r"FIFO", r"random", r"Belady"]
        vals = [100 * d[k] for k in keys]
        ch = bar_chart(vals, names, [DATA, CTRL, INF, FUNC, YES], height=3.6, bar_w=1.1, gap=0.9, font_size=22,
                       fmt_=lambda v: rf"{v:.1f}\%").move_to(DOWN * 0.3)
        yl = note(r"miss rate", font_size=20).next_to(ch, UP, buff=0.2).align_to(ch, LEFT)
        punch = label(r"random beats LRU here: \ a scan longer than the cache is LRU's worst case", font_size=26,
                      color=HEAD).to_edge(DOWN, buff=0.35)
        with self.voiceover(
            "Which rule wins on our word counter? We replay chapter one through a small cache of four kibibytes. "
            "<bookmark mark='a'/> Here are the count of misses for LRU, for the little tree, and for first in, "
            "first out. <bookmark mark='b'/> And here is rolling a dice. It beats them, at least in this one run. "
            "<bookmark mark='c'/> The last bar is Belady's crystal ball, with the extra freedom to put any line "
            "anywhere. <bookmark mark='d'/> Why would dice beat a sensible rule? Our program scans a table "
            "slightly too long for the cache. By the time it comes round again, LRU has just thrown out the very "
            "line it needs. Dice sometimes spare it."
        ) as vo:
            self.play(FadeIn(head), FadeIn(yl), FadeIn(ch[0]))
            for mk, ks in (("a", [0, 1, 2]), ("b", [3]), ("c", [4])):
                if mk != 'a':
                    vo.wait_until(mk)
                self.play(*[GrowFromEdge(ch.bars[k], DOWN) for k in ks], *[FadeIn(ch.vals[k]) for k in ks],
                          *[FadeIn(ch.names[k]) for k in ks])
                if mk == 'a':
                    vo.wait_until(mk)
            vo.wait_until("d")
            self.play(FadeIn(punch))
        self.wait(0.3)
        self.clear_scene()

    # ------------------------------------------------------------------
    def writes(self):
        with self.voiceover(
            "What about writing? <bookmark mark='a'/> One way is to pass every write straight on to the next "
            "level down. That's called write-through, and it's simple but busy. <bookmark mark='b'/> The other is "
            "to change only the copy here, and mark the line as dirty. It gets written back when it has to leave. "
            "Write to it a hundred times while it stays, and that's one trip. This is write-back. <bookmark "
            "mark='c'/> And if the line you're writing isn't here? You can fetch it first, which is "
            "write-allocate, or just send the write on down. <bookmark mark='d'/> Our simulator counts the dirty "
            "lines that leave. It doesn't put a price on all the traffic that writing causes."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.row(D.chip(1.9), B.arrow(), pix.box("8", YES, 90, w=1.7, h=1.7), pix.math("?", HEAD, 150), buff=0.7), r"and when the processor writes?", HEAD),
                B.Panel(B.row(pix.box("8", YES, 80, w=1.5, h=1.5), B.arrow(1.6, INF), pix.box("8", INF, 80, w=1.5, h=1.5), B.arrow(1.6, INF), pix.box("8", INF, 80, w=1.5, h=1.5), buff=0.35), r"write-through: pass every store on", INF),
                B.Panel(B.row(B.named(pix.box("8", NO, 80, w=1.5, h=1.5), r"dirty", NO, 50), B.arrow(1.6, GREY_D), B.named(pix.box("5", GREY_B, 80, w=1.5, h=1.5), r"old", GREY_B, 50), buff=0.8), r"write-back: only when it has to leave", DATA),
                B.Panel(B.row(pix.cells(("", "", "", ""), lit=(1,), hue=CTRL, color=GREY_B, side=1.0), B.arrow(1.6, CTRL).rotate(PI), pix.box(r"missed line", CTRL, 54), buff=0.6), r"write-allocate: fetch the line, then write", CTRL),
                B.Panel(B.row(D.magnifier(0.9), pix.over(label(r"counted: dirty lines", font_size=60, color=YES), label(r"not priced: all the traffic", font_size=60, color=NO), buff=0.45, align=LEFT), buff=0.9), r"what our simulator sees", HEAD),
            ])
        self.clear_scene()
