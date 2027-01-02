from __future__ import annotations

import math

from explainer import storyboard as B
from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs57.common import BG, DATA, HEAD, KERN, LAM, NO, PART, YES, load


class Hook(WatchScene):
    def construct(self):
        self.memorise()
        self.puzzle()
        self.title(PART)

    def memorise(self):
        with self.voiceover(
            "Imagine a student who learns the answers to last year's exam by heart, every one of them, misprints "
            "included. <bookmark mark='a'/> This year's questions are different. You would expect that student to "
            "fail. <bookmark mark='b'/> For a long time, people who fit models to data have been taught the same "
            "lesson. If your model is big enough to memorize everything, it has learned nothing. <bookmark "
            "mark='c'/> The biggest AI models have far more room to memorize than that rule allows. By the old "
            "lesson they should be useless. <bookmark mark='d'/> So is the lesson wrong? Here is the smallest "
            "experiment that shows what happens."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(picture("p1 > exam"), r"learn every old answer by heart"),
                B.Panel(picture("!exam"), r"new questions: surely they fail"),
                B.Panel(B.say_(r'big model = bad model?', '#FFD166', 84), r"the lesson everyone was taught"),
                B.Panel(picture("brain > laptop"), r"today's AI breaks that rule"),
                B.Panel(picture("exam > ?"), r"is the lesson wrong?"),
            ])
        self.clear_scene()

    def puzzle(self):
        d = load("descent")
        rows = d["rows"]
        head = label(r"More parameters than examples, \ and it still works", font_size=36).to_edge(UP, buff=0.3)
        ax = Axes(x_range=[0, 200, 50], y_range=[-1, 2, 1], x_length=9.0, y_length=4.4,
                  axis_config={"color": GREY_D, "include_numbers": False}).next_to(head, DOWN, buff=0.5)
        xt = VGroup(*[label(rf"{v}", font_size=16, color=GREY_B).next_to(ax.c2p(v, -1), DOWN, buff=0.1)
                      for v in (0, 50, 100, 150, 200)])
        yt = VGroup(*[label(rf"$10^{{{v}}}$", font_size=16, color=GREY_B).next_to(ax.c2p(0, v), LEFT, buff=0.1)
                      for v in (-1, 0, 1, 2)])
        xl = label(r"parameters $p$ \ (examples: \ $n = 50$)", font_size=18, color=GREY_A).next_to(ax, DOWN,
                                                                                               buff=0.45)
        yl = label(r"test error", font_size=18, color=GREY_A).next_to(ax, LEFT, buff=0.7).shift(UP * 1.5)
        pts = [ax.c2p(r["p"], math.log10(max(r["test"], 0.1))) for r in rows]
        left = [p for p, r in zip(pts, rows) if r["p"] <= d["n"]]
        right = [p for p, r in zip(pts, rows) if r["p"] >= d["n"]]
        c1 = VMobject(color=NO, stroke_width=3).set_points_as_corners(left)
        c2 = VMobject(color=YES, stroke_width=3).set_points_as_corners(right)
        peak = DashedLine(ax.c2p(d["n"], -1), ax.c2p(d["n"], 2), color=HEAD, stroke_width=1.5)
        pl = label(r"$p = n$: \ the model can fit any data, \ noise included", font_size=17, color=HEAD).next_to(
            ax.c2p(d["n"], 2), RIGHT, buff=0.2).shift(DOWN * 0.2)
        best = min(rows, key=lambda r: r["test"])
        note_ = note(r"minimum-norm least squares on Gaussian features; \ median of 50 trials", font_size=16).to_edge(
            DOWN, buff=0.3)
        with self.voiceover(
            "Here is a puzzle that learning theory had to face. <bookmark mark='a'/> We fit fifty noisy examples with "
            "a linear model that uses p features. With few features the model is too simple. As p grows, the error on "
            "new data rises, slowly and then steeply, the classical picture of overfitting. <bookmark mark='b'/> At p equal "
            "to fifty the model can fit anything, noise included, and the test error explodes. <bookmark mark='c'/> "
            "And then, past that point, adding still more parameters makes the error fall again, to below where it "
            f"started: at {best['p']} features it is lower than any model with fewer parameters than examples. "
            "This is double descent. To understand it we first need the classical theory: when is learning possible "
            "at all, and how many examples does it take?"
        ) as vo:
            self.play(FadeIn(head), Create(ax), FadeIn(xt), FadeIn(yt), FadeIn(xl), FadeIn(yl), FadeIn(note_))
            vo.wait_until("a")
            self.play(Create(c1), run_time=2.5)
            vo.wait_until("b")
            self.play(Create(peak), FadeIn(pl))
            vo.wait_until("c")
            self.play(Create(c2), run_time=2.5)
        self.wait(0.4)
        self.clear_scene()

_ = (DATA, KERN, LAM, NO, YES)
