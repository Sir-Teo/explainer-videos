from __future__ import annotations

import numpy as np

from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs22.common import (CTRL, DATA, HEAD, LAM, NO, PART, YES, load, mono, words)
from explainer.industry import draw as D
from explainer import storyboard as B


def sign_image(fl, ex=None, scale=4):
    """The orientation signs as pixels: left blue, right green, zero grey; wrong ones (against ``ex``) in red."""
    fl = np.asarray(fl)
    img = np.zeros(fl.shape + (3,), dtype=np.uint8)
    img[fl > 0] = (74, 144, 226)
    img[fl < 0] = (91, 209, 122)
    img[fl == 0] = (90, 90, 100)
    if ex is not None:
        ex = np.asarray(ex)
        img[(fl != ex)] = (255, 92, 92)
    img = img[::-1]                                     # row 0 at the bottom
    img = np.repeat(np.repeat(img, scale, axis=0), scale, axis=1)
    m = ImageMobject(img)
    m.set_resampling_algorithm(RESAMPLING_ALGORITHMS["nearest"])
    return m


class Hook(WatchScene):
    def construct(self):
        self.dot()
        self.question()
        self.grid()
        self.title(PART)

    def dot(self):
        with self.voiceover(
            "Draw a straight line, and put a dot beside it. Is the dot on the left or on the right? <bookmark "
            "mark='a'/> A small child can tell you. <bookmark mark='b'/> Ask a computer, and it can answer left. "
            "Ask the same question again, with the points named in another order, and it says right. Ask once "
            "more, and it says the dot is on the line. <bookmark mark='c'/> Maps, games, and the robots that cut "
            "metal all depend on this one question. What is going wrong?"
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(B.VGroup(B.Line([-3, -1.4, 0], [3, 1.4, 0], stroke_width=7, color='#5AC8FA'), B.Dot([0.4, 1.2, 0], radius=0.2, color='#FFD166')), r"left, or right?"),
                B.Panel(picture("face"), r"easy, for a child"),
                B.Panel(B.row(B.say_(r'left', '#4CD98A', 110), B.say_(r'right', '#5AC8FA', 110), B.say_(r'neither', '#FF7A7A', 110), buff=0.9), r"one question, three answers"),
                B.Panel(picture("map_dots + controller + robot_arm"), r"they all depend on it"),
            ])
        self.clear_scene()

    def question(self):
        d = load("hook")
        ex = d["example"]
        head = label(r"Is $p$ to the left of the line through $q$ and $r$?", font_size=34).to_edge(UP, buff=0.35)
        line = Line(LEFT * 6.2 + DOWN * 2.4, LEFT * 0.4 + UP * 1.1, color=GREY_B, stroke_width=2.5)
        q = Dot(line.point_from_proportion(0.62), color=DATA, radius=0.08)
        r = Dot(line.point_from_proportion(0.92), color=DATA, radius=0.08)
        p = Dot(line.point_from_proportion(0.12), color=HEAD, radius=0.08)
        labs = VGroup(MathTex("q = (12, 12)", font_size=28, color=DATA).next_to(q, DR, buff=0.12),
                      MathTex("r = (24, 24)", font_size=28, color=DATA).next_to(r, DR, buff=0.12),
                      MathTex("p", font_size=30, color=HEAD).next_to(p, UP + LEFT, buff=0.1))
        pv = VGroup(mono(f"p.x = {ex['p'][0]}", 20, HEAD), mono(f"p.y = {ex['p'][1]}", 20, HEAD)
                    ).arrange(DOWN, aligned_edge=LEFT, buff=0.12).to_edge(RIGHT, buff=0.5).shift(UP * 1.2)
        names = ["orient(p, q, r)", "orient(q, r, p)", "orient(r, p, q)"]
        word = {1: ("left", DATA), 0: ("on the line", GREY_B), -1: ("right", YES)}
        rows = VGroup()
        for nm, s in zip(names, ex["signs"]):
            w, c = word[s]
            rows.add(VGroup(mono(nm, 20, WHITE), mono(f"{s:+d}", 22, c), label(w, font_size=22, color=c)
                            ).arrange(RIGHT, buff=0.35))
        rows.arrange(DOWN, aligned_edge=LEFT, buff=0.22).next_to(pv, DOWN, buff=0.45).align_to(pv, LEFT)
        truth = label(r"exactly: \ \textbf{right}, \ always", font_size=24, color=YES).next_to(rows, DOWN, buff=0.4
                                                                                            ).align_to(rows, LEFT)
        VGroup(pv, rows, truth).to_edge(RIGHT, buff=0.45)
        cap = label(rf"one question asked three ways in double precision: \ three answers. \ Near this line, \ "
                    rf"{words(d['disagree'])} of the {words(d['n'] ** 2)} nearest floats disagree with themselves",
                    font_size=20, color=NO).to_edge(DOWN, buff=0.4)
        with self.voiceover(
            "Here is the most basic question in computational geometry. Is the point p to the left of the line "
            "through q and r, or to the right, or on it? <bookmark mark='a'/> Take q at twelve, twelve and r at "
            "twenty-four, twenty-four, and put p a whisker from the point one half, one half, a few floating-point "
            "steps off the line. <bookmark mark='b'/> The test is a two by two determinant, and the answer should "
            "not depend on which point we list first. In double precision it does. Ask it one way and p is on the "
            "left. Rotate the three points and p is exactly on the line. Rotate again and p is on the right. "
            "<bookmark mark='c'/> The true answer is right, every time. <bookmark mark='d'/> This is not a rare "
            "accident: near this line, thousands of the nearest floating-point points get contradictory answers, "
            "and algorithms built on contradictory answers crash, loop forever, or return hulls that are not "
            "convex."
        ) as vo:
            B.meanwhile(self, vo, "a", VGroup(Line([-2.6, -1.2, 0], [2.6, 1.2, 0], color=WHITE, stroke_width=8), Dot([-0.9, 0.75, 0], radius=0.17, color=HEAD), label("?", font_size=90, color=HEAD).move_to([-1.7, 1.25, 0])),
                        r"left of the line, right of it, or on it?", HEAD, also=(FadeIn(head),))
            self.play(Create(line), FadeIn(q), FadeIn(r), run_time=0.6)
            self.play(FadeIn(labs), FadeIn(p), FadeIn(pv))
            vo.wait_until("b")
            self.play(LaggedStart(*[FadeIn(x, shift=RIGHT * 0.1) for x in rows], lag_ratio=0.6), run_time=3.0)
            vo.wait_until("c")
            self.play(FadeIn(truth))
            vo.wait_until("d")
            self.play(FadeIn(cap))
        self.wait(0.3)
        self.clear_scene()

    def grid(self):
        o = load("orient")
        head = label('a $256\\times256$ successor-float grid, \\ starting at $(\\tfrac12,\\tfrac12)$', font_size=32).to_edge(UP, buff=0.3)
        img = sign_image(o["grid_float"], scale=3).set_height(5.2).move_to(LEFT * 3.0 + DOWN * 0.35)
        img2 = sign_image(o["grid_float"], o["grid_exact"], scale=3).set_height(5.2).move_to(img)
        key = VGroup(
            label(r"blue: \ floating point says \textbf{left}", font_size=22, color=DATA),
            label(r"green: \ it says \textbf{right}", font_size=22, color=YES),
            label(r"grey: \ it says \textbf{on the line}", font_size=22, color=GREY_B),
            label(rf"red: \ \textbf{{wrong}}: \ {words(o['wrong'])} of 65,536", font_size=22, color=NO),
            label(rf"the true line holds {o['zero_exact']} of these points; \ floating point puts "
                  rf"{words(o['zero_float'])} on it", font_size=20, color=GREY_A),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.3).to_edge(RIGHT, buff=0.5)
        if key.width > 6.4:
            key.width = 6.4
            key.to_edge(RIGHT, buff=0.5)
        with self.voiceover(
            "In 2008 Lutz Kettner and his colleagues drew a picture of it. <bookmark mark='a'/> Take "
            "a tiny square of points around one half, one half. It's so tiny that neighbours are as "
            "close as the computer can tell apart. For each one we ask: left of the line, or right? "
            "Blue is left, green is right, and grey is exactly on it. The true line is the diagonal. "
            "<bookmark mark='b'/> It ought to be one clean edge. Instead you get speckles. "
            "<bookmark mark='c'/> The red ones are simply wrong; we checked all sixty-five thousand "
            "of them with exact fractions. So the computer can say that a point is on the left, and "
            "that the point next to it, further left, is on the right. Build anything on that, and "
            "it falls over. We have to fix it first."
        ) as vo:
            self.play(FadeIn(head))
            vo.wait_until("a")
            self.play(FadeIn(img), FadeIn(key[:3]))
            vo.wait_until("b")
            self.play(Indicate(img, scale_factor=1.02))
            vo.wait_until("c")
            self.play(FadeIn(img2), FadeIn(key[3:]))
        self.wait(0.3)
        self.clear_scene()
