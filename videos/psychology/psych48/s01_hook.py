from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B

from videos.psychology.psych48.common import *  # noqa: F403
from explainer.chapter_art import title_art


class Hook(VoiceoverScene):
    def construct(self):
        self.estes()
        self.craft()
        self.question()
        self.part()

    def estes(self):
        d = load("jump")
        head = heading(r"A curve no animal had")
        A = axes([0, 40], [0, 1], x_length=5.6, y_length=3.4, xticks=[0, 10, 20, 30, 40], yticks=[0, 0.5, 1],
                 xfmt=lambda v: f"{v:.0f}", yfmt=lambda v: f"{v:g}", xlabel=r"trial", ylabel=r"P(correct)",
                 center=[-3.3, 0.3, 0], font_size=13)
        cols = [SYMP, PERSON, GOOD, AUTH, MODEL, CARE, YOU, GREY_A]
        steps = VGroup(*[curve(A.ax, d["t"], y, c, stroke_width=2) for y, c in zip(d["each"], cols)])
        avg = curve(A.ax, d["t"], d["mean"], WHITE, stroke_width=5)
        rows = rows_of([
            (r"1956: \ William Estes asks what a smooth learning curve means", WHITE),
            (r"Psyche's learners each jump from guessing to knowing on one trial: \ every curve is a step", PERSON),
            (r"average 200 of them, \ and a smooth, \ gradual curve appears: \ the shape of no learner at all", MODEL),
            (r"a model fitted to the average would describe a mind that does not exist; \ this part is the craft of "
             r"not fooling yourself with models", YOU),
        ], 6.0, 19, 0.38).move_to([3.4, -0.1, 0])
        tag = psyche_tag(r"\texttt{fit.jump\_learners}, \ 200 simulated learners")
        with self.voiceover(
            "In 1956 the psychologist William Estes asked what a smooth learning curve means. <bookmark mark='a'/> "
            "Here are some of Psyche's learners. Each jumps from guessing to knowing on a single trial, so every "
            "curve is a step. <bookmark mark='b'/> Average two hundred of them, and a smooth, gradual curve appears. "
            "It's the shape of no learner at all. <bookmark mark='c'/> A model fitted to that average would describe "
            "a mind that doesn't exist. This part is the craft of not fooling yourself with models."
        ) as vo:
            self.play(FadeIn(head), FadeIn(tag), FadeIn(A), FadeIn(rows[0]))
            vo.wait_until("a")
            self.play(FadeIn(rows[1]), LaggedStart(*[Create(s) for s in steps], lag_ratio=0.2), run_time=2.5)
            vo.wait_until("b")
            self.play(FadeIn(rows[2]), Create(avg))
            vo.wait_until("c")
            self.play(FadeIn(rows[3]))
        self.clear_scene()

    def craft(self):
        with self.voiceover(
            "The series has fitted models all along. <bookmark mark='a'/> Part 17 fitted learning rates. Part 25 "
            "fitted diffusion models, and Part 40 a model of mood. <bookmark mark='b'/> "
            "Each time, a program that turns parameters into behaviour, and a search for the parameters that make the "
            "data most likely. <bookmark mark='c'/> This part opens that harness. Can the parameters be recovered? Can "
            "the models be told apart? Does the winner reproduce the data's signature? <bookmark mark='d'/> A model "
            "is more than a curve fit when it could have failed, and didn't."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.pair(D.gear(), B.pic("two_docs"), h=2.6, w=3.6, buff=0.7), r"the series has fitted models all along"),
                B.Panel(B.pair(B.pic("steps"), B.pic("two_paths"), B.pic("heart"), h=2.2, w=3.0, buff=0.6), r"learning, deciding, mood"),
                B.Panel(B.then(B.pair(D.gear()), B.pair(B.pic("hand"), B.pic("lever"))), r"dials in, behaviour out, then search"),
                B.Panel(B.pair(D.magnifier(), D.gear(), B.say_("?", "#B79CFF"), h=2.2, w=3.0, buff=0.6), r"can the dials be recovered?"),
                B.Panel(B.pair(B.pic("target"), B.pic("shield_check"), h=2.6, w=3.6, buff=0.7), r"it could have failed, and didn't"),
            ])
        self.clear_scene()

    def question(self):
        with self.voiceover(
            "So this part asks when a computational model of the mind is more than a curve fit. "
            "<bookmark mark='a'/> Generative models, likelihoods and fitting. <bookmark mark='b'/> Recovery, "
            "trade-offs and model comparison. <bookmark mark='c'/> Posterior prediction, hierarchy, and the danger of "
            "averages. <bookmark mark='d'/> And rational analysis, neural networks, and language models offered as "
            "models of minds."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.pair(D.gear(), B.say_(r"$\neq$", "#5AC8FA"), B.pic("growth_line"), B.say_("?", "#5AC8FA"), h=1.9, w=2.4), r"when is it more than a curve fit?"),
                B.Panel(B.pair(D.gear(), B.pic("likelihood"), h=2.6, w=3.6, buff=0.7), r"generate, score, and fit"),
                B.Panel(B.pair(B.pic("repeat"), D.scales(), h=2.6, w=3.6, buff=0.7), r"recover, and compare"),
                B.Panel(B.pair(B.pic("crystal"), B.pic("crowd_dots"), h=2.6, w=3.6, buff=0.7), r"predict, and beware the average"),
                B.Panel(B.pair(B.pic("robot_head"), B.pic("brain"), h=2.6, w=3.6, buff=0.7), r"and machines, offered as minds"),
            ])
        self.clear_scene()

    def part(self):
        head = VGroup(label(r"Part 48", font_size=34, color=GREY_B), label(r"Modelling Behaviour", font_size=56))
        title_art("psych48", head, 0.25)
        with self.voiceover(
            "This is Part 48 of Psychology, Built: modelling behaviour."
        ):
            self.play(FadeIn(head, shift=UP * 0.2))
        self.clear_scene()
