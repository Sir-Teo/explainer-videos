from __future__ import annotations

import numpy as np

from explainer import storyboard as B
from explainer.boards import picture
from explainer.industry import draw as D
from explainer.cs import *  # noqa: F403
from videos.cs.cs10.common import (BG, CODE, CORE_COLORS, CTRL, DATA, FUNC, HEAD, NO, PART, YES, load, mono)
from videos.cs.cs9.common import plot_range


class FalseShare(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.layout()
        self.measure()

    def way_in(self):
        with self.voiceover(
            "Two people are keeping diaries, and somebody has given them one notebook. She writes on the left "
            "page, he writes on the right. <bookmark mark='a'/> They never read each other's words. <bookmark "
            "mark='b'/> But only one of them can hold the book. So it goes back and forth across the table, all "
            "day long. <bookmark mark='c'/> The cure is obvious. The trouble is noticing."
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(B.row(B.people(1), D.book(2.4), B.people(1, color='#FFD166'), buff=0.7), r"two diaries, one notebook"),
                B.Panel(picture("eye_crossed"), r"nothing is really shared"),
                B.Panel(picture("swap"), r"back and forth all day"),
                B.Panel(B.row(D.book(2.4), D.book(2.4), buff=1.4), r"the cure: a book each"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(4, r"False sharing", r"Can two cores slow each other down without sharing anything?", part=PART, said="Chapter four. False sharing.")

    # ------------------------------------------------------------------
    def layout(self):
        head = label(r"Four counters, \ one per thread", font_size=34).to_edge(UP, buff=0.35)
        code = VGroup(mono("long count[4];                 // 32 bytes: one cache line", 20),
                      mono("// thread k, fifty million times:", 20, GREY_B),
                      mono("__atomic_fetch_add(&count[k], 1, __ATOMIC_RELAXED);", 20)).arrange(
            DOWN, aligned_edge=LEFT, buff=0.15).next_to(head, DOWN, buff=0.35)
        line = VGroup()
        for k in range(8):
            c = CORE_COLORS[k] if k < 4 else GREY_D
            line.add(Rectangle(width=1.0, height=0.6, stroke_color=GREY_C, stroke_width=1.5, fill_color=c,
                               fill_opacity=0.35 if k < 4 else 0.05))
        line.arrange(RIGHT, buff=0).shift(DOWN * 0.4)
        labs = VGroup(*[Text(f"count[{k}]", font="DejaVu Sans Mono", font_size=14, color=WHITE).move_to(line[k])
                        for k in range(4)])
        br = Brace(line, DOWN, color=HEAD)
        bl = label(r"one 64-byte line: \ the unit coherence works in", font_size=20, color=HEAD).next_to(br, DOWN,
                                                                                                         buff=0.1)
        ping = label(r"shared-line writes need ownership; \ ownership moves when another core requests it",
                     font_size=22, color=NO).to_edge(DOWN, buff=0.5)
        with self.voiceover(
            (
            "Here is a trap that catches experienced programmers. Four threads each count something, in an array "
            "of four counters, one per thread. <bookmark mark='a'/> No two threads ever touch the same counter, "
            "so there is no real sharing at all. <bookmark mark='b'/> But coherence does not work in variables. "
            "It works in cache lines, and all four counters fit in one sixty-four-byte line. <bookmark mark='c'/> "
            "To increment its counter, a core needs that line in the Modified state, which means taking it away "
            "from whichever core had it last. Each thread performs fifty million atomic increments. Ownership "
            "transfers when another core needs the line; several local increments may occur before it moves "
            "again, so transfers need not equal increments. This is false sharing: the hardware sees sharing "
            "where the program has none."
        )
        ) as vo:
            self.play(FadeIn(head), FadeIn(code))
            vo.wait_until("a")
            self.play(FadeIn(line), FadeIn(labs))
            vo.wait_until("b")
            self.play(GrowFromCenter(br), FadeIn(bl))
            vo.wait_until("c")
            self.play(FadeIn(ping))
            for k in (1, 2, 3, 0):
                self.play(Indicate(line[k], color=CORE_COLORS[k], scale_factor=1.15), run_time=0.4)
        self.wait(0.3)
        self.clear_scene()

    # ------------------------------------------------------------------
    def measure(self):
        self.ask(r"Four threads, each incrementing its own counter. \\ The counters sit side by side. Against padded "
                 r"counters...", [r"the same speed", r"much slower"], 1,
                 say="Four threads each increment their own counter, but the counters sit side by side in memory. Compared "
                     "with counters on separate cache lines?",
                 reveal="Much slower. The line ping-pongs between cores, though no thread touches another's counter.")
        fs = load("falseshare")["rows"]
        head = label(r"Measured on this computer", font_size=34).to_edge(UP, buff=0.3)
        ymax, ystep = plot_range([r[k] for r in fs for k in ("same", "padded")])
        ax = Axes(x_range=[0.5, 4.5, 1], y_range=[0, ymax, ystep], x_length=7.5, y_length=4.0, tips=False,
                  axis_config={"color": GREY_C, "font_size": 16}).shift(DOWN * 0.3 + LEFT * 1.0)
        xt = VGroup(*[label(rf"{n}", font_size=18, color=GREY_B).next_to(ax.c2p(n, 0), DOWN, buff=0.12)
                      for n in (1, 2, 3, 4)])
        yt = VGroup(*[label(rf"{v:g}", font_size=16, color=GREY_B).next_to(ax.c2p(0.5, v), LEFT, buff=0.1)
                      for v in np.arange(0, ymax + ystep / 2, ystep)])
        xl = label(r"threads", font_size=18, color=GREY_B).next_to(ax.x_axis, DOWN, buff=0.45)
        yl = label(r"elapsed ns / increments per thread", font_size=18, color=GREY_B).next_to(ax, UP, buff=0.15).align_to(
            ax, LEFT)
        same = VMobject(color=NO, stroke_width=4).set_points_as_corners([ax.c2p(r["threads"], r["same"]) for r in fs])
        pad = VMobject(color=YES, stroke_width=4).set_points_as_corners([ax.c2p(r["threads"], r["padded"])
                                                                         for r in fs])
        sd = VGroup(*[Dot(ax.c2p(r["threads"], r["same"]), color=NO, radius=0.07) for r in fs])
        pd = VGroup(*[Dot(ax.c2p(r["threads"], r["padded"]), color=YES, radius=0.07) for r in fs])
        ls = label(r"counters in one line", font_size=20, color=NO).next_to(ax.c2p(4, fs[3]["same"]), RIGHT, buff=0.15)
        lp = label(r"separate 64-byte lines", font_size=20, color=YES).next_to(
            ax.c2p(4, fs[3]["padded"]), RIGHT, buff=0.15).shift(UP * 0.25)
        r4 = fs[3]["same"] / fs[3]["padded"]
        punch = label(rf"four threads: \ {fs[3]['same']:.0f} ns against {fs[3]['padded']:.1f} ns, \ {r4:.0f} times "
                      r"slower, \ for nothing", font_size=24, color=HEAD).to_edge(DOWN, buff=0.3)
        with self.voiceover(
            f"Here it is, measured on this computer. Each thread increments its own counter fifty million times, and we divide elapsed wall time by the fifty million increments per thread. This is a per-thread completion interval, not aggregate time per increment across all threads. <bookmark mark='a'/> One thread alone: {fs[0]['same']:.1f} nanoseconds in this run, the cost of an atomic add on a line the core already owns. <bookmark mark='b'/> Give each counter a line of its own, by padding it to sixty-four bytes, and the chart shows how much this run improves. Padding removes false sharing between counters, but scheduling, frequency and shared resources still affect time. <bookmark mark='c'/> Put the four counters in one line, and contending cores repeatedly transfer ownership. With four threads, each increment takes {fs[3]['same']:.0f} nanoseconds, {r4:.0f} times the padded four-thread interval, though no thread ever reads another's counter."
        ) as vo:
            self.play(FadeIn(head), Create(ax), FadeIn(xt), FadeIn(yt), FadeIn(xl), FadeIn(yl))
            vo.wait_until("a")
            self.play(FadeIn(sd[0]), FadeIn(pd[0]))
            vo.wait_until("b")
            self.play(Create(pad), FadeIn(pd), FadeIn(lp))
            vo.wait_until("c")
            self.play(Create(same), FadeIn(sd), FadeIn(ls))
            self.play(FadeIn(punch))
        self.wait(0.3)
        self.clear_scene()
        self.checkpoint(
            [(r"Why did clocks stop getting faster?", r"Voltage stopped scaling, so power per hertz soared"),
             (r"What is false sharing?", r"Different variables on one cache line, bouncing between cores")],
            narration="Checkpoint. Why did clock speeds stop rising? And what is false sharing?",
            answers_narration="Voltage stopped falling, so every extra hertz cost power. And false sharing is different "
                              "variables on one cache line, bouncing between cores.")
