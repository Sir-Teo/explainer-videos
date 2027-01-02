from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

import numpy as np

import math

from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs40.common import (DATA, HEAD, KERN, LAM, NO, PART, YES, axes, grid_table, load, trace)


class Estimation(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.lognormal()
        self.schedule()
        self.cone()
        self.practice()

    def way_in(self):
        with self.voiceover(
            "You tell a friend you'll be there in twenty minutes. <bookmark mark='a'/> If every light is green, "
            "you might make it in fifteen. <bookmark mark='b'/> But with roadworks, or a lost key, it's an hour. "
            "<bookmark mark='c'/> You can be forty minutes late. You can't ever be forty minutes early. Add up "
            "twenty promises like that one, and you have a software project."
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(picture("phone > car"), r"twenty minutes!"),
                B.Panel(B.row(D.car(2.0), B.say_(r'15', '#4CD98A', 170), buff=1.0), r"every light is green"),
                B.Panel(B.row(B.pic('barrier', 2.0), D.locomotive(1.6), B.say_(r'60', '#FF7A7A', 170), buff=0.9), r"or anything goes wrong"),
                B.Panel(picture("skew"), r"late is easy, early is not"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(10, r"Estimates", r"Why is software always late?", lit=(1979, 1979), extra=((1979, r"Kahneman and Tversky: \ the planning fallacy"),), part=PART, said="Chapter ten. Estimates.")

    def lognormal(self):
        head = label(r"One task", font_size=36).to_edge(UP, buff=0.3)
        g = axes([0, 20, 5], [0, 0.17, 0.05], x_length=7.0, y_length=3.4, x_label=r"days", y_label=r"probability",
                 xticks=(0, 5, 10, 15, 20), yticks=(0.05, 0.1, 0.15)).move_to([-2.4, -0.3, 0])
        ax = g.ax
        mu, s = np.log(5.0), 0.6

        def pdf(x):
            return float(np.exp(-(np.log(x) - mu) ** 2 / (2 * s * s)) / (x * s * np.sqrt(2 * np.pi))) if x > 0 else 0
        curve = ax.plot(pdf, x_range=[0.2, 20, 0.05], color=HEAD, stroke_width=3)
        med = DashedLine(ax.c2p(5, 0), ax.c2p(5, pdf(5)), color=YES)
        mean_x = float(np.exp(mu + s * s / 2))
        mean = DashedLine(ax.c2p(mean_x, 0), ax.c2p(mean_x, pdf(mean_x)), color=NO)
        ml = label(r"median: \ 5 days", font_size=18, color=YES).next_to(ax.c2p(5, pdf(5)), UP, buff=0.1).shift(
            LEFT * 0.6)
        mnl = label(rf"mean: \ {mean_x:.1f} days", font_size=18, color=NO).next_to(ax.c2p(mean_x, pdf(mean_x)),
                                                                                RIGHT, buff=0.15)
        notes = VGroup(
            wrapped_label(r"task durations are skewed: \ a task can finish a little early, \ or very late \ "
                          r"(lognormal; \ the spread here is $\sigma = 0.6$)", 4.8, font_size=19, color=WHITE),
            wrapped_label(r"an honest ``most likely'' estimate is the median, \ but the work adds up as means", 4.8,
                          font_size=19, color=NO),
            wrapped_label(r"the \textbf{planning fallacy} \ (Kahneman and Tversky, 1979): \ we plan from the best "
                          r"case of the task in front of us, \ not from how long such tasks took", 4.8,
                          font_size=19, color=HEAD),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.25).move_to([4.2, -0.2, 0])
        with self.voiceover(
            
            "Estimates go wrong in one direction, and a picture of a single task shows why. <bookmark mark='a'/> "
            "It can finish a little early, or very late. A shape called the lognormal fits such times well. "
            "<bookmark mark='b'/> Say the middle value, the median, is five days. The long tail on the right "
            "pulls the average up to six. An honest estimate gives you the median, and the schedule gets the "
            "average. <bookmark mark='c'/> And people think of the best case, instead of how long such tasks took "
            "last time. Daniel Kahneman and Amos Tversky called that the planning fallacy. Experience doesn't "
            "cure it."
        ) as vo:
            self.play(FadeIn(head), FadeIn(g))
            vo.wait_until("a")
            self.play(Create(curve), FadeIn(notes[0]))
            vo.wait_until("b")
            self.play(Create(med), FadeIn(ml), Create(mean), FadeIn(mnl), FadeIn(notes[1]))
            vo.wait_until("c")
            self.play(FadeIn(notes[2]))
        self.wait(0.4)
        self.clear_scene()

    def schedule(self):
        self.ask(r"Twenty tasks, each with a median of five days, in a row. \\ The plan says 100. Typical outcome:",
                 [r"about $100$ days", r"noticeably more"], 1,
                 say="Twenty tasks in a row, each with a median of five days. The plan says a hundred days. What is typical?",
                 reveal="More: each task's long right tail adds up, and medians don't.")
        e = load("estimate")
        head = label(r"Twenty tasks, \ a hundred thousand times", font_size=34).to_edge(UP, buff=0.3)
        rows = []
        for r in e["serial"]:
            rows.append([rf"$\sigma = {r['sigma']}$", r"one after another", f"{r['plan']:.0f}", f"{r['p50']:.0f}",
                         f"{r['p80']:.0f}", f"{r['p95']:.0f}", f"{r['on_time'] * 100:.0f}\\%"])
        for r in e["parallel"][1:]:
            rows.append([rf"$\sigma = {r['sigma']}$", rf"{r['parallel']} streams in parallel", f"{r['plan']:.0f}",
                         f"{r['p50']:.0f}", f"{r['p80']:.0f}", f"{r['p95']:.0f}", f"{r['on_time'] * 100:.0f}\\%"])
        tab = grid_table([r"spread", r"how", r"plan \ (days)", r"P50", r"P80", r"P95", r"on time"], rows,
                         widths=[1.6, 3.4, 1.7, 1.2, 1.2, 1.2, 1.4], row_h=0.48, font_size=20, mono_cols=())
        tab.next_to(head, DOWN, buff=0.55).set_x(0)
        for i in range(1, len(rows) + 1):
            tab.cells[i][6].set_color(NO)
            tab.cells[i][2].set_color(HEAD)
        lines = VGroup(
            wrapped_label(r"the plan adds up medians, \ five days a task; \ the work adds up draws from the tail", 12.4,
                          font_size=21, color=WHITE),
            wrapped_label(r"parallel streams make it worse: \ the project ends when the \textit{slowest} stream "
                          r"ends \ (a maximum, \ like the fan-out tail of Part 39)", 12.4, font_size=21, color=NO),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.25).next_to(tab, DOWN, buff=0.45)
        with self.voiceover(
            "Now plan a project of twenty such tasks, each with a median of five days, and simulate it a hundred "
            "thousand times. <bookmark mark='a'/> Done one after another, the plan says a hundred days. With a "
            "modest spread the project meets the plan only about a quarter of the time; with the spread we drew, "
            "one time in eight; with a wide spread, one in twenty-five, and the bad cases run to two and a half "
            "times the plan. <bookmark mark='b'/> Splitting the work into parallel streams makes it worse: the "
            "project ends when its slowest stream ends, a maximum, like the fan-out tail of Part 39. With four "
            "streams the plan is met one time in a hundred."
        ) as vo:
            self.play(FadeIn(head))
            vo.wait_until("a")
            self.play(FadeIn(VGroup(*tab.cells[0])), Create(tab.rule),
                      *[FadeIn(VGroup(*tab.cells[i])) for i in range(1, 4)], FadeIn(lines[0]))
            vo.wait_until("b")
            self.play(*[FadeIn(VGroup(*tab.cells[i])) for i in range(4, len(rows) + 1)], FadeIn(lines[1]))
        self.wait(0.4)
        self.clear_scene()

    def practice(self):
        with self.voiceover(
            "What helps? <bookmark mark='a'/> Give a range, or a percentile, instead of a date: eighty percent "
            "likely by the fifteenth. <bookmark mark='b'/> Bent Flyvbjerg's reference-class forecasting starts from "
            "how long similar projects actually took, before looking at the details of this one. "
            "<bookmark mark='c'/> When the date is fixed, cut scope rather than "
            "quality, and re-estimate from the throughput you have actually measured."
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(B.row(B.pic("clock", 2.4), pix.math("?", HEAD, 180), buff=0.9), r"what helps?", HEAD),
                B.Panel(B.row(pix.math(r"80\%", YES, 180), label(r"by the 15th", font_size=80, color=YES), buff=0.9), r"a chance and a date, never a date alone", YES),
                B.Panel(B.row(B.pic("hist", 2.8), B.arrow().rotate(PI), label(r"ours?", font_size=84, color=HEAD), buff=0.7), r"start from how long the others took", HEAD),
                B.Panel(B.row(B.pic("scissors", 2.0), pix.over(pix.box(r"scope", YES, 60, w=3.4), pix.box(r"quality", GREY_B, 60, w=3.4), buff=0.3), buff=0.9), r"cut the scope, not the quality", WHITE),
            ])
        self.clear_scene()

    def cone(self):
        head = label(r"The cone of uncertainty", font_size=36).to_edge(UP, buff=0.3)
        stages = [(r"initial concept", 0.25, 4.0), (r"approved definition", 0.5, 2.0),
                  (r"requirements done", 0.67, 1.5), (r"interface design done", 0.8, 1.25),
                  (r"detailed design done", 0.9, 1.1), (r"finished", 1.0, 1.0)]
        g = axes([0, 5.4, 1], [-2.1, 2.1, 1], x_length=8.6, y_length=4.2, y_label=r"actual effort / estimate "
                 r"\ (log scale)", yticks=(-2, -1, 0, 1, 2), fy=lambda v: {-2: "0.25", -1: "0.5", 0: "1", 1: "2",
                                                                          2: "4"}[int(v)]).move_to([-1.0, -0.4, 0])
        ax = g.ax
        top = trace(ax, [(i, math.log2(hi)) for i, (_, lo, hi) in enumerate(stages)], NO, width=3)
        bot = trace(ax, [(i, math.log2(lo)) for i, (_, lo, hi) in enumerate(stages)], NO, width=3)
        mid = DashedLine(ax.c2p(0, 0), ax.c2p(5, 0), color=GREY_B)
        names = VGroup(*[label(n, font_size=15, color=GREY_A).rotate(0.5).move_to(ax.c2p(i, -2.1) + DOWN * 0.45)
                         for i, (n, _, _) in enumerate(stages)])
        note = wrapped_label(r"Boehm \ (1981) \ and McConnell \ (2006): \ at the first idea, \ the real effort is "
                             r"anywhere from a quarter to four times the estimate; \ the range narrows only as "
                             r"decisions are made, \ not as time passes", 3.6, font_size=18, color=WHITE).move_to(
            [5.2, 0.2, 0])
        with self.voiceover(
            
            "Uncertainty has a shape too, over the life of a project. <bookmark mark='a'/> It's a cone. At the "
            "first idea, the real effort could be a quarter of your estimate, or four times it. Once the product "
            "is defined, half to double. With the requirements complete, within fifty percent, and with the "
            "design detailed, within ten. <bookmark mark='b'/> But time alone doesn't narrow it. Decisions do. A "
            "project that keeps putting them off stays at the wide end, however long it runs."
        ) as vo:
            self.play(FadeIn(head), FadeIn(g), Create(mid), FadeIn(names))
            vo.wait_until("a")
            self.play(Create(top), Create(bot), run_time=2)
            vo.wait_until("b")
            self.play(FadeIn(note))
        self.wait(0.4)
        self.clear_scene()


_ = (DATA, KERN, LAM)
