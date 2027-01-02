from __future__ import annotations

import random

from explainer import storyboard as B
from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs24.common import (CTRL, DATA, HEAD, LAM, NO, PART, YES, curve, load, log_axes, mono, words)


class Hook(WatchScene):
    def construct(self):
        self.hunt()
        self.race()
        self.chart()
        self.title(PART)

    def hunt(self):
        with self.voiceover(
            "Here are two ways to read a list. <bookmark mark='a'/> In the first, the numbers stand side by side, "
            "like books on a shelf. You run your finger along. <bookmark mark='b'/> In the second, it's a "
            "treasure hunt. Each number comes with a note telling you where to find the next one, and that could "
            "be anywhere in town. <bookmark mark='c'/> The two lists hold the same numbers, and a textbook will "
            "tell you that they are equally fast. Let's time them."
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(picture("clipboard = clipboard"), r"the same list, twice"),
                B.Panel(picture("bookshelf"), r"side by side, like books"),
                B.Panel(picture("pin > pin > pin"), r"a treasure hunt"),
                B.Panel(picture("clock + clock"), r"which one is faster?"),
            ])
        self.clear_scene()

    def race(self):
        head = label(r"Two loops, \ both $O(n)$", font_size=36).to_edge(UP, buff=0.4)
        c1 = VGroup(*[mono(t, 28, DATA) for t in ("for (i = 0; i < n; i++)", "    s += a[i];")]).arrange(
            DOWN, aligned_edge=LEFT, buff=0.08)
        c2 = VGroup(*[mono(t, 28, NO) for t in ("for (p = head; p; p = p->next)", "    s += p->val;")]).arrange(
            DOWN, aligned_edge=LEFT, buff=0.08)
        pair = VGroup(c1, c2).arrange(RIGHT, buff=1.0, aligned_edge=UP)
        pair.scale(min(1, 13.2 / pair.width)).next_to(head, DOWN, buff=1.0)
        t1 = label(r"an array, \ in order", font_size=30, color=DATA).next_to(c1, UP, buff=0.22)
        t2 = label(r"a linked list, \ scattered in memory", font_size=30, color=NO).next_to(c2, UP, buff=0.22)
        m = 32
        cw = 0.36
        mem = VGroup(*[Rectangle(width=cw, height=0.5, stroke_color=GREY_D, stroke_width=1) for _ in range(m)])
        mem.arrange(RIGHT, buff=0).move_to(DOWN * 0.9)
        ml = label(r"memory", font_size=28, color=GREY_A).next_to(mem, UP, buff=0.2).align_to(mem, LEFT)
        sweep = VGroup(*[mem[i].copy().set_fill(DATA, 0.6) for i in range(16)])
        rng = random.Random(7)
        order = list(range(m))
        rng.shuffle(order)
        hops = VGroup(*[CurvedArrow(mem[a].get_bottom(), mem[b].get_bottom(), angle=-TAU / 6, color=NO,
                                    stroke_width=2, tip_length=0.12) for a, b in zip(order[:10], order[1:11])])
        notes = VGroup(
            label(r"the same additions, \ the same big $O$, \ the same answer", font_size=32, color=WHITE),
            label(r"in a row: \ fetched ahead. \ \ By pointer: \ wait for each address", font_size=30, color=HEAD),
        ).arrange(DOWN, buff=0.22).to_edge(DOWN, buff=0.5)
        gap = label(rf"${load('hook')['rows'][-1]['ratio']:.0f}\times$ as long", font_size=84, color=HEAD).move_to(DOWN * 1.4)
        with self.voiceover(
            f"Here are two loops that add up the same numbers. On this machine, at sixteen million of them, one "
            f"takes about {round(load('hook')['rows'][-1]['ratio'])} times as long. <bookmark mark='a'/> The first "
            f"walks an array in order. <bookmark mark='b'/> The second follows a linked list whose nodes are "
            f"scattered through memory. <bookmark mark='c'/> Both do the same additions, and both are linear time. "
            f"Big O can't tell them apart. <bookmark mark='d'/> But memory in a row can be fetched ahead of time, "
            f"while a pointer has to arrive before you know where to go next. That's the likely reason; the "
            f"stopwatch alone doesn't prove it."
        ) as vo:
            self.play(FadeIn(head), FadeIn(c1, shift=UP * 0.2), FadeIn(c2, shift=UP * 0.2), run_time=0.8)
            vo.wait_until("takes about")
            self.play(FadeIn(gap, scale=1.3), run_time=0.7)
            vo.wait_until("a")
            self.play(FadeOut(gap), c2.animate.set_opacity(0.25), FadeIn(t1), FadeIn(mem), FadeIn(ml))
            self.play(LaggedStart(*[FadeIn(s) for s in sweep], lag_ratio=0.08), run_time=1.0)
            vo.wait_until("b")
            self.play(c2.animate.set_opacity(1), FadeIn(t2), FadeOut(sweep))
            self.play(LaggedStart(*[Create(h) for h in hops], lag_ratio=0.3), run_time=2.5)
            vo.wait_until("c")
            self.play(FadeIn(notes[0]))
            vo.wait_until("d")
            self.play(FadeIn(notes[1]))
        self.wait(0.3)
        self.clear_scene()

    def chart(self):
        h = load("hook")
        rows = h["rows"]
        head = label(r"Measured on this machine", font_size=34).to_edge(UP, buff=0.3)
        ax = log_axes([3, 8, 1], [-1, 3, 1], x_length=6.4, y_length=4.0, x_label=r"elements $n$",
                      y_label=r"nanoseconds per element").to_edge(LEFT, buff=0.9).shift(DOWN * 0.2)
        xs = [math.log10(r["n"]) for r in rows]
        arr = curve(ax.ax, xs, [math.log10(r["array_ns"]) for r in rows], DATA)
        lst = curve(ax.ax, xs, [math.log10(r["list_ns"]) for r in rows], NO)
        al = label(r"array", font_size=30, color=DATA).next_to(arr[0].get_end(), RIGHT, buff=0.12)
        ll = label(r"list", font_size=30, color=NO).next_to(lst[0].get_end(), RIGHT, buff=0.12)
        r16 = next(r for r in rows if r["logn"] == 16)
        r24 = rows[-1]
        side = VGroup(*[
            VGroup(label(rf"$n = {words(r['n'])}$", font_size=30, color=GREY_A),
                   label(rf"${r['ratio']:.0f}\times$ apart", font_size=46, color=c)).arrange(DOWN, aligned_edge=LEFT, buff=0.1)
            for r, c in ((rows[0], WHITE), (r16, HEAD), (r24, NO))],
            flush(r"same big $O$, \ different walks \\ through memory (Part 9)", font_size=30, color=YES),
            label(rf"{h['cpu']}, \ gcc \texttt{{-O2}}", font_size=16, color=GREY_B),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.36).to_edge(RIGHT, buff=0.4).shift(DOWN * 0.2)
        if side.width > 5.2:
            side.width = 5.2
            side.to_edge(RIGHT, buff=0.4)
        with self.voiceover(
            
            "Here are the times. <bookmark mark='a'/> At a thousand numbers, the two are already apart. <bookmark "
            "mark='b'/> At sixty-five thousand, the gap has grown. <bookmark mark='c'/> At sixteen million, it is "
            "enormous. Your computer would give other numbers, but it would not close the gap. <bookmark "
            "mark='d'/> On paper these two programs are equally good. So when two ideas look the same on paper, "
            "how do you choose? This part builds the tools programmers use every day, and asks what each of them "
            "really costs."
        ) as vo:
            self.play(FadeIn(head), FadeIn(ax), FadeIn(side[4]))
            vo.wait_until("a")
            self.play(Create(arr), Create(lst), FadeIn(al), FadeIn(ll), FadeIn(side[0]), run_time=2.5)
            for mk, n_ in zip("bcd", side[1:4]):
                vo.wait_until(mk)
                self.play(FadeIn(n_))
        self.wait(0.3)
        self.clear_scene()
