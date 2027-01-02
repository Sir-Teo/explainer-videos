from __future__ import annotations

import numpy as np

from explainer import storyboard as B
from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs5.common import (BG, CODE, CTRL, DATA, FUNC, HEAD, NO, PART, WIRE, YES, gate, load, nand_latch, wave)


class Hook(WatchScene):
    def construct(self):
        self.press()
        self.loop()
        self.balance()
        self.title(PART)

    def press(self):
        with self.voiceover(
            "Press a doorbell and it rings. Let go and it stops. <bookmark mark='a'/> Now press the power button "
            "on a laptop. It comes on. <bookmark mark='b'/> Press the same button again, and it goes off. The "
            "same finger, the same button, and a different answer. <bookmark mark='c'/> The bell only knows what "
            "is happening now. The laptop has to remember what it did last. <bookmark mark='d'/> But a computer "
            "is built from switches, and a switch forgets the moment you let go. So how do you build a memory out "
            "of parts that have none?"
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(picture("hand > bell_ring"), r"press: it rings. Let go: it stops"),
                B.Panel(picture("hand > laptop"), r"press: on"),
                B.Panel(picture("hand > !laptop"), r"press again: off"),
                B.Panel(picture("bell_ring vs brain"), r"one forgets, one remembers"),
                B.Panel(picture("gate + gate > ?"), r"how do forgetful parts remember?"),
            ])
        self.clear_scene()

    # ------------------------------------------------------------------
    def loop(self):
        head = label(r"Feed the output back in", font_size=40).to_edge(UP, buff=0.4)
        lat = nand_latch(scale=1.2).move_to(UP * 0.2)
        cap = label(r"two NAND gates, \ each feeding the other", font_size=28, color=GREY_A).next_to(lat, DOWN, buff=0.6)
        hold = label(r"once set, \ it holds its value \ with both inputs idle", font_size=28, color=YES).next_to(
            cap, DOWN, buff=0.25)
        with self.voiceover(
            "The trick is a loop. <bookmark mark='a'/> Take two NAND gates, and wire each one's output into the "
            "other's input. Every circuit so far flowed from inputs to outputs; this one feeds back on itself, "
            "and that changes everything. <bookmark mark='b'/> Push it one way and it stays that way; push it the "
            "other way and it stays the other way. With its inputs left alone, it remembers which way it was "
            "pushed last. This bistable feedback is the basis of latches and static memory. Dynamic memory will "
            "use a different mechanism: stored charge that must be refreshed."
        ) as vo:
            self.play(FadeIn(head), FadeIn(lat), FadeIn(cap))
            vo.wait_until("a")
            self.play(Indicate(lat, scale_factor=1.03))
            vo.wait_until("b")
            self.play(FadeIn(hold))
        self.wait(0.3)
        self.clear_scene()

    # ------------------------------------------------------------------
    def balance(self):
        head = label(r"A ball between two valleys", font_size=40).to_edge(UP, buff=0.4)
        ax = Axes(x_range=[-1.6, 1.6, 0.5], y_range=[-0.4, 1.2, 0.5], x_length=9.0, y_length=3.4, tips=False,
                  axis_config={"color": BG, "stroke_opacity": 0}).move_to(DOWN * 0.3)
        U = lambda x: (x ** 2 - 1) ** 2 * 0.8  # noqa: E731
        curve = ax.plot(U, x_range=[-1.5, 1.5], color=CTRL, stroke_width=4)
        xs = ValueTracker(0.0)
        ball = always_redraw(lambda: Dot(ax.c2p(xs.get_value(), U(xs.get_value())) + UP * 0.16, radius=0.16, color=HEAD))
        l0 = label(r"0", font_size=36, color=DATA).next_to(ax.c2p(-1, 0), DOWN, buff=0.3)
        l1 = label(r"1", font_size=36, color=DATA).next_to(ax.c2p(1, 0), DOWN, buff=0.3)
        top = label(r"balanced on the ridge: \ neither 0 nor 1", font_size=28, color=NO).next_to(ax.c2p(0, U(0)), UP,
                                                                                                 buff=0.5)
        foot = label(r"metastability: \ how long it stays up there \ has no upper bound", font_size=28,
                     color=HEAD).to_edge(DOWN, buff=0.5)
        with self.voiceover(
            "Memory brings something else into the story: time, and a strange risk. <bookmark mark='a'/> A latch "
            "is like a ball in a landscape with two valleys. Left is zero, right is one, and the ball rests in "
            "one of them. <bookmark mark='b'/> Between them is a ridge. In the ideal symmetric model, a ball can "
            "balance on top indefinitely. A real latch can hover near its unstable decision point before noise "
            "and imbalance resolve it. There is no fixed settling-time bound that works for every possible input "
            "arrival. It is called metastability, and every computer that listens to the outside world has to "
            "live with it."
        ) as vo:
            self.play(FadeIn(head), Create(curve), FadeIn(l0), FadeIn(l1))
            self.add(ball)
            self.play(xs.animate.set_value(-1.0), run_time=1.2)
            vo.wait_until("a")
            self.play(xs.animate.set_value(1.0), run_time=1.5, rate_func=there_and_back_with_pause)
            self.play(xs.animate.set_value(1.0), run_time=1.2)
            vo.wait_until("b")
            self.play(xs.animate.set_value(0.0), run_time=1.6, rate_func=rate_functions.ease_out_cubic)
            self.play(FadeIn(top))
            self.wait(1.0)
            self.play(FadeIn(foot))
        self.wait(0.3)
        self.clear_scene()
