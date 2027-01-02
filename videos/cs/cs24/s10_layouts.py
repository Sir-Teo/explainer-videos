from __future__ import annotations

from explainer import storyboard as B
from explainer.boards import picture
from explainer.industry import draw as D
from explainer.cs import *  # noqa: F403
from videos.cs.cs24.common import (CTRL, DATA, HEAD, LAM, NO, PART, YES, curve, grid_table, load, mono, words)


def human_bytes(b):
    for unit, v in (("GiB", 1 << 30), ("MiB", 1 << 20), ("KiB", 1 << 10)):
        if b >= v:
            return f"{b / v:.0f} {unit}"
    return f"{b} B"


class Layouts(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.eytzinger()
        self.measured()
        self.branches()

    def way_in(self):
        with self.voiceover(
            "You make the same pancakes every morning. The flour is in the cellar, the eggs are in the shed and "
            "the pan's in the attic. <bookmark mark='a'/> The recipe has only three steps, and it still takes "
            "half an hour. <bookmark mark='b'/> Put all three on one shelf, and it's five minutes. Nothing in the "
            "recipe changed. <bookmark mark='c'/> A computer fetching numbers has the same trouble. How should "
            "you arrange its shelf?"
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(picture("sack + house + basket"), r"everything is somewhere else"),
                B.Panel(B.row(B.pic('clock', 2.4), B.say_(r'30 min', '#FF7A7A', 110), buff=0.8), r"three steps, half an hour"),
                B.Panel(picture("shelf"), r"the same things, side by side"),
                B.Panel(B.row(D.shelf(2.4), B.arrow(), D.chip(2.0), buff=0.7), r"how should numbers be arranged?"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(9, r"Algorithm engineering I: \ layouts", r"Where should the data live for binary search?", lit=(1590, 2017), extra=((1590, r"Eytzinger's genealogies"), (2017, r"Khuong--Morin")), part=PART, said="Chapter nine. Algorithm engineering, part one: layouts.")

    def eytzinger(self):
        self.wrong_idea(r"Same big-O, same speed", r"Constants, layout and branches \\ can differ by ten times or more",
                        narration="Two algorithms with the same big-O should run at about the same speed. Shouldn't they?",
                        right_narration="Not on a real machine. Constants, memory layout and branch behaviour can differ by ten "
                                        "times or more.")
        self.clear_scene()
        head = label(r"The same 15 keys, \ three layouts", font_size=34).to_edge(UP, buff=0.3)
        keys = list(range(10, 160, 10))
        n = len(keys)
        eyt = [None] * (n + 1)
        it = iter(keys)

        def build(k):
            if k <= n:
                build(2 * k)
                eyt[k] = next(it)
                build(2 * k + 1)
        build(1)
        cw = 0.6

        def row(vals, y, color, path=()):
            g = VGroup()
            for i, v in enumerate(vals):
                b = Rectangle(width=cw, height=0.5, stroke_color=GREY_B, stroke_width=1.2).set_fill(
                    color, 0.55 if i in path else 0.08)
                g.add(VGroup(b, mono(str(v), 17, WHITE).move_to(b)))
            g.arrange(RIGHT, buff=0).move_to([0, y, 0])
            return g
        target = 110
        # sorted: the probes of binary search
        lo, hi, probes = 0, n - 1, []
        while lo <= hi:
            m = (lo + hi) // 2
            probes.append(m)
            if keys[m] < target:
                lo = m + 1
            elif keys[m] > target:
                hi = m - 1
            else:
                break
        r1 = row(keys, 1.7, DATA, probes)
        l1 = label(r"sorted: \ probes jump across the array", font_size=20, color=DATA).next_to(r1, UP, buff=0.12)
        k, ep = 1, []
        while k <= n:
            ep.append(k - 1)
            if eyt[k] == target:
                break
            k = 2 * k + (eyt[k] < target)
        r2 = row(eyt[1:], -0.1, LAM, ep)
        l2 = label(r"Eytzinger \ (breadth-first): \ node $k$'s children at $2k$, $2k + 1$", font_size=20,
                   color=LAM).next_to(r2, UP, buff=0.12)
        notes = VGroup(
            label('sorted: early probes are far apart; cache misses are not counted here', font_size=21,
                  color=DATA),
            label('Eytzinger: grouped top levels; prefetch a contiguous future candidate region \\\\ the guarded address stays inside the allocation', font_size=21, color=LAM),
            label(r"B-tree layout: \ 16 keys per 64-byte node, \ compared with one AVX-512 instruction; \ "
                  r"$\log_{17} n$ levels", font_size=21, color=HEAD),
            label(r"Khuong and Morin (2017): \ ``Array layouts for comparison-based searching''", font_size=20,
                  color=GREY_A),
        ).arrange(DOWN, buff=0.2).to_edge(DOWN, buff=0.35)
        with self.voiceover(
            
            "Here are the same fifteen keys on three different shelves. <bookmark mark='a'/> In a sorted array, "
            "binary search starts in the middle and leaps far away, again and again. <bookmark mark='b'/> So "
            "store the keys in the order you'll need them: the middle one first, then the two you might ask for "
            "next, then the next four. That's the Eytzinger layout. Now the early steps are neighbours, and the "
            "later ones can be fetched ahead of time. <bookmark mark='c'/> Or make each node bigger. Sixteen keys "
            "fit in one sixty-four-byte block, and one vector instruction compares all sixteen. <bookmark "
            "mark='d'/> Khuong and Morin compared layouts like these in 2017. Let's time ours."
        ) as vo:
            self.play(FadeIn(head))
            vo.wait_until("a")
            self.play(FadeIn(r1), FadeIn(l1), FadeIn(notes[0]))
            vo.wait_until("b")
            self.play(FadeIn(r2), FadeIn(l2), FadeIn(notes[1]))
            vo.wait_until("c")
            self.play(FadeIn(notes[2]))
            vo.wait_until("d")
            self.play(FadeIn(notes[3]))
        self.wait(0.3)
        self.clear_scene()

    def measured(self):
        self.ask(r"Binary search on a large array: \\ sorted order, or the Eytzinger layout?", [r"sorted order is faster",
                 r"Eytzinger is faster"], 1,
                 say="Binary search over a big array. Faster in plain sorted order, or in the Eytzinger layout?",
                 reveal="Eytzinger: the next probes sit together in memory, so they can be prefetched.")
        d = load("layouts")
        rows = d["rows"]
        head = label(r"Nanoseconds per search, \ by array size", font_size=32).to_edge(UP, buff=0.3)
        ax = Axes(x_range=[12, 28, 2], y_range=[0, 1000, 200], x_length=7.0, y_length=4.4,
                  axis_config={"color": GREY_D, "include_numbers": False}).to_edge(LEFT, buff=1.0).shift(DOWN * 0.2)
        yt = VGroup(*[mono(str(v), 15, GREY_B).next_to(ax.c2p(12, v), LEFT, buff=0.1) for v in range(0, 1001, 200)])
        xt = VGroup(*[mono(human_bytes(1 << k), 14, GREY_B).next_to(ax.c2p(k, 0), DOWN, buff=0.12)
                      for k in range(12, 29, 4)])
        xs = [math.log2(r["bytes"]) for r in rows]
        series = [("branchy", r"sorted, \ branchy", NO), ("branchless", r"sorted, \ branchless", GREY_A),
                  ("eytzinger", r"Eytzinger + prefetch", LAM), ("btree", r"B-tree, \ AVX-512", YES)]
        curves = VGroup(*[curve(ax, xs, [r[key] for r in rows], col, dots=True) for key, _, col in series])
        keys = VGroup(*[label(txt, font_size=18, color=col) for _, txt, col in series]).arrange(
            DOWN, aligned_edge=LEFT, buff=0.08).next_to(ax.c2p(12.3, 1000), DR, buff=0.05)
        caches = VGroup()
        big_ = rows[-1]
        small = rows[0]
        side = VGroup(
            flush(rf"{words(small['bytes'] // 4)} keys: \\ branchy {small['branchy']:.0f} ns, \ B-tree "
                  rf"{small['btree']:.0f} ns", font_size=20, color=WHITE),
            flush(rf"{words(big_['bytes'] // 4)} keys \ ({human_bytes(big_['bytes'])}): \\ {big_['branchy']:.0f} ns "
                  rf"against {big_['btree']:.0f} ns, \ {big_['branchy'] / big_['btree']:.1f}$\times$", font_size=20,
                  color=YES),
            label('latency alone does not identify cache or branch misses', font_size=20,
                  color=GREY_A),
            label('same lookup specification; different scalar, SIMD and memory work', font_size=20,
                  color=HEAD),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.22).to_edge(RIGHT, buff=0.3)
        if side.width > 5.0:
            side.width = 5.0
            side.to_edge(RIGHT, buff=0.3)
        with self.voiceover(
            
            "We ask each shelf a million questions, for larger and larger arrays. <bookmark mark='a'/> Red is "
            "ordinary binary search. <bookmark mark='b'/> Grey is the same search written without branches, so "
            "the processor never has to guess which way it will go. <bookmark mark='c'/> Purple is the Eytzinger "
            "layout, fetching ahead. <bookmark mark='d'/> And green is the tree of wide nodes, sixteen "
            "comparisons at a time. Every answer was checked. <bookmark mark='e'/> The times don't say how much "
            "is due to memory and how much to guessing or wide instructions, because the four programs differ in "
            "all of them. They do say that the same question, with the same big O, can cost very different "
            "amounts."
        ) as vo:
            self.play(FadeIn(head), Create(ax), FadeIn(yt), FadeIn(xt), FadeIn(caches))
            vo.wait_until("a")
            self.play(Create(curves[0]), FadeIn(keys[0]), FadeIn(side[0]), run_time=2.0)
            vo.wait_until("b")
            self.play(Create(curves[1]), FadeIn(keys[1]), FadeIn(side[2]), run_time=2.0)
            vo.wait_until("c")
            self.play(Create(curves[2]), FadeIn(keys[2]), run_time=2.0)
            vo.wait_until("d")
            self.play(Create(curves[3]), FadeIn(keys[3]), FadeIn(side[1]), run_time=2.0)
            vo.wait_until("e")
            self.play(FadeIn(side[3]))
        self.wait(0.3)
        self.clear_scene()

    def branches(self):
        b = load("branches")
        head = label(r"When branches do matter", font_size=34).to_edge(UP, buff=0.35)
        code_ = VGroup(*[mono(t, 22, c) for t, c in (("for (i = 0; i < n; i++)", WHITE),
                                                      ("    if (a[i] >= 128) s += a[i];", NO),
                                                      ("// or, with no branch:", GREY_B),
                                                      ("    s += a[i] & -(a[i] >= 128);", YES))]).arrange(
            DOWN, aligned_edge=LEFT, buff=0.08).next_to(head, DOWN, buff=0.45)
        rows = [[r"with a branch", f"{b['random_branchy']:.2f}", f"{b['sorted_branchy']:.2f}"],
                [r"branch-free \ (a mask)", f"{b['random_branchless']:.2f}", f"{b['sorted_branchless']:.2f}"]]
        tab = grid_table([rf"ns per element, \ {words(b['n'])} 32-bit values in $[0,255]$", r"shuffled", r"sorted"], rows,
                         widths=[5.4, 2.0, 2.0], row_h=0.48, font_size=22, mono_cols=(),
                         colors=[[NO] * 3, [YES] * 3])
        tab.next_to(code_, DOWN, buff=0.45).set_x(0)
        notes = VGroup(
            label('shuffled versus sorted: measured time, not a measured miss rate',
                  font_size=21, color=NO),
            label(r"each misprediction throws away the pipeline's speculative work \ (Parts 7 and 8)", font_size=21,
                  color=WHITE),
            label('mask version: inspect its actual instructions and measured times', font_size=21,
                  color=YES),
            label('branch effects depend on code, data, compiler and processor',
                  font_size=21, color=HEAD),
        ).arrange(DOWN, buff=0.2).next_to(tab, DOWN, buff=0.4)
        with self.voiceover(
            
            "There's another cost that big O can't see: guessing. <bookmark mark='a'/> This loop adds up only the "
            "large values. At every step, the processor guesses whether the next one will count, and starts work "
            "before it knows. <bookmark mark='b'/> On shuffled data, the guesses are often wrong. Sort the same "
            "data first, and they're nearly always right. The sum is the same, and the time isn't. That fits the "
            "guessing story, though we timed it and didn't count the wrong guesses. <bookmark mark='c'/> Or write "
            "the sum with no branch at all, and there's nothing to guess. <bookmark mark='d'/> Compare all four "
            "times. They belong to these loops on this machine, and another compiler might give you others."
        ) as vo:
            self.play(FadeIn(head))
            vo.wait_until("a")
            self.play(FadeIn(code_[:2]))
            vo.wait_until("b")
            self.play(FadeIn(VGroup(*tab.cells[0])), FadeIn(tab.rule), FadeIn(VGroup(*tab.cells[1])),
                      FadeIn(notes[0]), FadeIn(notes[1]))
            vo.wait_until("c")
            self.play(FadeIn(code_[2:]), FadeIn(VGroup(*tab.cells[2])), FadeIn(notes[2]))
            vo.wait_until("d")
            self.play(FadeIn(notes[3]))
        self.wait(0.3)
        self.clear_scene()
