from __future__ import annotations

import numpy as np

from explainer import storyboard as B
from explainer.boards import picture
from explainer.industry import draw as D
from explainer.cs import *  # noqa: F403
from videos.cs.cs7.common import (chapter, BG, CLOCK, CODE, COST, CTRL, DATA, FUNC, HEAD, HIST, INF, NO, PART, YES, box, fmt,
                                  load, mono)


class Amdahl(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.derive()
        self.curves()
        self.job()

    def way_in(self):
        with self.voiceover(
            "It takes six hours to get from your door to your aunt's. Two of them are in the plane. <bookmark "
            "mark='a'/> Somebody invents a plane that takes no time at all. <bookmark mark='b'/> Now it takes "
            "four hours. You still have the bus, the queues and the taxi. <bookmark mark='c'/> Before you speed "
            "something up, it's worth asking how much of the day it takes."
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(B.row(D.plane(4.0), B.say_(r'2 of 6 h', '#5AC8FA', 110), buff=0.7), r"two hours of the six"),
                B.Panel(B.row(D.plane(4.0), B.say_(r'0 h', '#4CD98A', 150), buff=0.7), r"a plane that takes no time"),
                B.Panel(B.row(B.pic('bus', 2.4), B.people(5, '#8E9AAD', h=1.0), B.pic('taxi', 2.4), B.say_(r'4 h', '#FF7A7A', 130), buff=0.45), r"and still four hours"),
                B.Panel(B.row(B.pic('clock', 2.3), B.pic('pie', 2.3), buff=1.0), r"how much of the day is it?"),
            ])
        self.clear_scene()

    def card(self):
        chapter(self, 13, r"Amdahl's law", r"How much can speeding up one part help?", lit=(1967,), extra=((1967, r"Amdahl's law"),))

    # ------------------------------------------------------------------
    def derive(self):
        head = label(r"Speed up a part of the work", font_size=38).to_edge(UP, buff=0.35)
        whole = Rectangle(width=9.0, height=0.7, stroke_width=0, fill_color=GREY_D, fill_opacity=0.6)
        part = Rectangle(width=9.0 * 0.7, height=0.7, stroke_width=0, fill_color=YES, fill_opacity=0.6)
        bar = VGroup(whole, part)
        part.align_to(whole, RIGHT)
        bar.move_to(UP * 1.4)
        lab = VGroup(label(r"$1 - p$", font_size=26, color=GREY_A).move_to(whole.get_left() + RIGHT * 1.35),
                     label(r"$p$: \ the part we improve", font_size=26, color=WHITE).move_to(part))
        fast = Rectangle(width=9.0 * 0.7 / 4, height=0.7, stroke_width=0, fill_color=YES, fill_opacity=0.9)
        fast.next_to(whole.get_left() + RIGHT * 2.7, RIGHT, buff=0).shift(DOWN * 1.2)
        slow = Rectangle(width=2.7, height=0.7, stroke_width=0, fill_color=GREY_D, fill_opacity=0.6).next_to(
            fast, LEFT, buff=0)
        fl = label(r"$p/n$", font_size=24, color=WHITE).move_to(fast)
        eqs = VGroup(
            MathTex(r"T_{\text{new}} = (1 - p)\,T + \frac{p}{n}\,T", font_size=38, color=CODE),
            MathTex(r"\text{speedup} = \frac{1}{(1 - p) + p/n} \ \le \ \frac{1}{1 - p}", font_size=42, color=HEAD),
        ).arrange(DOWN, buff=0.35).to_edge(DOWN, buff=0.6)
        with self.voiceover(
            
            "Gene Amdahl put this into a formula in 1967. <bookmark mark='a'/> Take the time your work needs now, "
            "and call it one. A fraction p of it can be made n times faster. The rest stays exactly as it was. "
            "<bookmark mark='b'/> The new time is the part you couldn't touch, plus p shared out over n. "
            "<bookmark mark='c'/> Turn that upside down, and you have the speedup. Now let n be as big as you "
            "like. The part you couldn't touch is still there, and it sets the limit. Make ninety percent of the "
            "work vanish, and you're ten times faster, and never more. This assumes that the job stays the same "
            "size, and that the new machine adds no costs of its own."
        ) as vo:
            self.play(FadeIn(head))
            self.play(FadeIn(bar), FadeIn(lab))
            vo.wait_until("b")
            self.play(FadeIn(slow), TransformFromCopy(part, fast), FadeIn(fl))
            self.play(Write(eqs[0]))
            vo.wait_until("c")
            self.play(Write(eqs[1]))
        self.wait(0.3)
        self.clear_scene()

    # ------------------------------------------------------------------
    def curves(self):
        a = load("amdahl")
        head = label(r"The ceiling", font_size=38).to_edge(UP, buff=0.3)
        ax = Axes(x_range=[0, 3, 1], y_range=[0, 100, 20], x_length=7.0, y_length=4.4, tips=False,
                  axis_config={"color": GREY_C, "font_size": 18}).move_to(LEFT * 1.2 + DOWN * 0.3)
        ax.y_axis.add_numbers(list(range(20, 101, 20)), font_size=18, num_decimal_places=0)
        xt = VGroup(*[MathTex(t, font_size=20, color=GREY_B).next_to(ax.c2p(k, 0), DOWN, buff=0.15)
                      for k, t in enumerate(["1", "10", "100", "1000"])])
        xl = note(r"$n$: \ how much faster the improved part runs", font_size=20).next_to(xt, DOWN, buff=0.15)
        yl = note(r"speedup", font_size=20).next_to(ax, UP, buff=0.1).align_to(ax, LEFT)
        ns = np.log10(np.array(a["n"]))
        cols = {"0.5": GREY_B, "0.9": DATA, "0.95": HEAD, "0.99": YES}
        curves = VGroup()
        tags = VGroup()
        for p, ys in a["curves"].items():
            c = VMobject(color=cols[p], stroke_width=3).set_points_as_corners([ax.c2p(x, min(y, 100)) for x, y in
                                                                               zip(ns, ys)])
            curves.add(c)
            tags.add(label(rf"$p = {p}$", font_size=20, color=cols[p]).next_to(ax.c2p(3, min(ys[-1], 100)), RIGHT,
                                                                             buff=0.1))
        notes = VGroup(
            label(r"corollary: \ make the common case fast", font_size=24, color=YES),
            flush(r"and look for the part you did not speed up: \\ it is now most of the time", font_size=22,
                  color=GREY_A),
            flush(r"Gustafson (1988): \ bigger machines run bigger problems, \\ and the parallel part grows",
                  font_size=20, color=GREY_B),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.3).to_edge(RIGHT, buff=0.3).shift(DOWN * 0.3)
        with self.voiceover(
            "Plot the speedup against n for a few values of p. <bookmark mark='a'/> Each curve rises, then flattens "
            "against its ceiling: two for p of a half, ten for ninety percent, twenty for ninety-five, a hundred for "
            "ninety-nine. <bookmark mark='b'/> The corollary is the design rule this series keeps meeting: make the "
            "common case fast. And after every improvement, look again, because the part you did not speed up is now "
            "most of the time. <bookmark mark='c'/> John Gustafson pointed out in 1988 that people given a bigger "
            "machine usually run a bigger problem, whose improvable part grows with it, which is why many processors "
            "turned out to be worth building after all."
        ) as vo:
            self.play(FadeIn(head), Create(ax), FadeIn(xt), FadeIn(xl), FadeIn(yl))
            self.play(LaggedStart(*[Create(c) for c in curves], lag_ratio=0.3), FadeIn(tags), run_time=3.0)
            vo.wait_until("b")
            self.play(FadeIn(notes[0]), FadeIn(notes[1]))
            vo.wait_until("c")
            self.play(FadeIn(notes[2]))
        self.wait(0.3)
        self.clear_scene()

    # ------------------------------------------------------------------
    def job(self):
        _a = load("amdahl")
        card = self.predict(rf"The Job spends {100 * _a['job_scan_share']:.1f}\% of its cycles in one loop. \\ "
                            r"Make that loop infinitely fast: \\ the Job speeds up by...",
                            [r"about $3\times$", rf"about ${_a['job_limit']:.0f}\times$", r"infinitely"],
                            narration=f"The Job spends {100 * _a['job_scan_share']:.1f} percent of its cycles in "
                                      "one search loop. Make that loop infinitely fast. How much faster is the Job?")
        self.park(card)
        self.expect(card, 1, narration=f"About {_a['job_limit']:.0f} times, and no more: the rest is the ceiling.")
        a = load("amdahl")
        il = load("ironlaw")
        head = label(r"Amdahl and the Job", font_size=38).to_edge(UP, buff=0.35)
        rows = VGroup(
            label(rf"same program: clock ratio / CPI ratio = \ {il['speedup']:.2f} times",
                  font_size=26, color=GREY_A),
            label(rf"the linear search is {100 * a['job_scan_share']:.1f}\% of the Job's instructions", font_size=26,
                  color=NO),
            label(rf"ideal single-cycle ceiling, no replacement work: \ at most $1/(1 - p) \approx {a['job_limit']:.0f}$ "
                  r"times", font_size=26, color=YES),
            label('pipeline: throughput, not shorter instruction latency; \\\\ algorithm changes require new instruction and time accounting', font_size=24, color=HEAD),
        ).arrange(DOWN, buff=0.35).move_to(DOWN * 0.1)
        with self.voiceover(
            
            
            "What does that say about the Job? <bookmark mark='a'/> The pipeline didn't make any single "
            "instruction quicker. It made more of them finish each second. So the speedup is how much faster the "
            "clock got, divided by how much worse the cycles per instruction got. <bookmark mark='b'/> Meanwhile, "
            "ninety-nine point seven percent of the Job's instructions are spent searching a list. <bookmark "
            "mark='c'/> Get rid of all that searching, for free, and on the simple machine the Job could be about "
            "three hundred and fifty times faster. <bookmark mark='d'/> On a pipeline you'd have to measure "
            "again. But the lesson holds. Better hardware does the work faster. A better algorithm has less work "
            "to do."
        ) as vo:
            self.play(FadeIn(head))
            for mk, r in zip("abcd", rows):
                vo.wait_until(mk)
                self.play(FadeIn(r, shift=UP * 0.1))
        self.wait(0.3)
        self.clear_scene()
