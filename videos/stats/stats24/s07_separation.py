from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B

import numpy as np
from scipy import special

from videos.stats.stats24.common import *  # noqa: F403


class Separation(StatsScene):
    def construct(self):
        self.card()
        self.wrong_idea("A huge standard error means the variable doesn't matter",
                        "Under separation it's the strongest predictor in the data",
                        narration="A tempting reading of the output: this coefficient has a huge standard error, so "
                                  "the variable doesn't matter. Drop it.",
                        right_narration="Under separation it's the opposite: the variable predicts the outcome "
                                        "perfectly, and the Wald standard error is meaningless. Use Firth's "
                                        "correction or a prior, not the delete key.")
        self.ask("Perfectly separated data. The logistic MLE of the slope...",
                 ["is zero", "doesn't exist: it runs to infinity", "is finite but large"], 1,
                 say="Every observation below zero is a zero, every one above is a one. What's the maximum "
                     "likelihood estimate of the logistic slope?",
                 reveal="It doesn't exist: the likelihood keeps rising as the curve steepens into a step. Firth's "
                        "penalty or a weakly informative prior gives a finite answer.")
        self.picture()
        self.runaway()
        self.why_()
        self.firth()
        self.rare()
        self.practice()
        self.answer()

    def card(self):
        self.chapter(6, r"Separation", r"When the likelihood has no top", lit=(1984, 1993), part=PART, said="Chapter six. Separation.")

    def picture(self):
        d = load("separation")
        x, y = np.asarray(d["x"]), np.asarray(d["y"])
        A = axes([-2.5, 2.5], [-0.1, 1.1], x_length=8.0, y_length=4.2, xlabel=r"$x$", ylabel=r"$y$",
                 xticks=[-2, -1, 0, 1, 2], yticks=[0, 1], center=[-1.6, 0.3, 0])
        ax = A.ax
        dots = VGroup(*[Dot(ax.c2p(a, b), radius=0.09, color=RES if b else BLUE) for a, b in zip(x, y)])
        gap = DashedLine(ax.c2p(0.1, -0.1), ax.c2p(0.1, 1.1), color=PATH, stroke_width=2.5)
        gr = np.linspace(-2.5, 2.5, 200)
        curves = VGroup(*[curve(ax, gr, special.expit(b * (gr - 0.1)), interpolate_color(ManimColor(GREY_B), ManimColor(MODEL), k / 3), 3)
                          for k, b in enumerate((2, 6, 20, 80))])
        rows = fit_rows(VGroup(
            label(r"12 points: \ every $x < 0$ is a 0, \ every $x > 0$ a 1", font_size=22),
            label(r"a line separates them perfectly", font_size=22, color=PATH),
            label(r"steeper curves fit better, \ forever", font_size=22, color=MODEL),
            label(r"the MLE of the slope: \ $+\infty$", font_size=22, color=RES),
        ), 3.45, 0.42, [5.1, 0.3, 0])
        with self.voiceover(
            "<bookmark mark='a'/> Twelve observations. Every one with x below zero is a zero, and every one above is "
            "a one. <bookmark mark='b'/> A vertical line separates the two outcomes perfectly. <bookmark mark='c'/> A"
            " logistic curve fits better the steeper it gets: each steeper curve gives every point a probability "
            "closer to its outcome. <bookmark mark='d'/> There is no best curve. The likelihood supremum is "
            "approached as the slope diverges; there is no finite maximum-likelihood estimate."
        ) as vo:
            self.play(FadeIn(A), LaggedStart(*[FadeIn(q, scale=0.5) for q in dots], lag_ratio=0.08))
            vo.wait_until("a")
            self.play(FadeIn(rows[0]))
            vo.wait_until("b")
            self.play(Create(gap), FadeIn(rows[1]))
            vo.wait_until("c")
            self.play(LaggedStart(*[Create(c) for c in curves], lag_ratio=0.5), FadeIn(rows[2]), run_time=3)
            vo.wait_until("d")
            self.play(FadeIn(rows[3]))
        self.clear_scene()

    def runaway(self):
        d = load("separation")
        s = np.asarray(d["slopes"])
        ll = np.asarray(d["loglik"])
        it = np.arange(1, len(s) + 1)
        A = axes([0, 25], [0, 120], x_length=6.0, y_length=4.2, xlabel=r"IRLS step", ylabel=r"slope",
                 xticks=[0, 5, 10, 15, 20, 25], yticks=[0, 40, 80, 120], center=[-3.0, 0.3, 0])
        ax = A.ax
        pl = polyline(ax, it, s, MODEL, 3.5)
        B = axes([0, 25], [-3.5, 0.2], x_length=4.4, y_length=2.4, xlabel=r"step", ylabel=r"log likelihood",
                 xticks=[0, 10, 20], yticks=[-3, -2, -1, 0], center=[3.9, 1.4, 0], font_size=16)
        pl2 = polyline(B.ax, it, ll, PATH, 3)
        rows = fit_rows(VGroup(
            label(rf"slope after 25 steps: \ {s[-1]:.0f}, \ and climbing by 5 a step", font_size=22, color=MODEL),
            label(r"log likelihood: \ $\to 0$, \ never reaching it", font_size=22, color=PATH),
            label(r"software: \ ``fitted probabilities 0 or 1 occurred''", font_size=20, color=GREY_A),
            label(r"the reported SE: \ huge; \ the Wald test: \ useless", font_size=22, color=RES),
        ), 5.0, 0.35, [3.6, -1.6, 0])
        with self.voiceover(
            "<bookmark mark='a'/> Run IRLS anyway. The slope grows by five every step, a hundred and eight after "
            "twenty-five steps, and would keep going. <bookmark mark='b'/> The log likelihood creeps up towards zero, its "
            "ceiling, without reaching it. <bookmark mark='c'/> Software stops at its iteration limit and prints a warning "
            "that fitted probabilities of zero or one occurred. <bookmark mark='d'/> The standard error it reports is "
            "enormous, so the Wald test, Part 22's Hauck–Donner effect at its extreme, says the strongest possible effect is "
            "not significant."
        ) as vo:
            self.play(FadeIn(A), FadeIn(B))
            vo.wait_until("a")
            self.play(Create(pl), FadeIn(rows[0]), run_time=2.0)
            vo.wait_until("b")
            self.play(Create(pl2), FadeIn(rows[1]))
            for k, m_ in enumerate("cd"):
                vo.wait_until(m_)
                self.play(FadeIn(rows[k + 2]))
        self.clear_scene()

    def why_(self):
        rows = [
            cmath(r"\text{complete separation}", r":", r"\exists b:\ (2y_i-1)x_i^\top b>0\ \forall i", font_size=30),
            cmath(r"\ell(cb)", r"\uparrow", r"0 \ \text{as } c \to \infty", font_size=30),
            cmath(r"\text{quasi-complete}", r":", r"\text{separation with ties on the boundary}", font_size=30),
            cmath(r"\text{when}", r":", r"\text{small } n, \ \text{rare outcomes, \ many predictors, \ sparse categories}", font_size=28),
        ]
        rows[1][2].set_color(RES)
        whys = [why(r"Albert \& Anderson (1984)"), why(r"every probability tends to its outcome"),
                why(r"some coefficients still run away"), why(r"more common than one might hope")]
        intro = label('Separation prevents a finite likelihood maximum', font_size=36).move_to([0, 3.3, 0])
        if intro.width > 12.5:
            intro.width = 12.5
        with self.voiceover(
            "<bookmark mark='a'/> Adelin Albert and John Anderson characterized it in 1984. Complete separation means some "
            "direction in coefficient space puts every one on one side and every zero on the other. <bookmark mark='b'/> "
            "Scaling that direction up sends every fitted probability towards its own outcome, and the log likelihood up "
            "towards zero. <bookmark mark='c'/> Quasi-complete separation, with some ties on the boundary, sends just some "
            "coefficients to infinity. <bookmark mark='d'/> It happens far more often than one might hope: small samples, "
            "rare outcomes, many predictors, or a category in which everyone responded."
        ) as vo:
            self.add(intro)
            step = ladder(self, rows, whys, keep=4, top=2.6, x=-0.9, buff=0.85, edge=6.9)
            for k, m_ in enumerate("abcd"):
                vo.wait_until(m_)
                step(k, transform=False)
        self.clear_scene()

    def firth(self):
        d = load("separation")
        rows = [
            cmath(r"\ell^*(\beta)", r"=", r"\ell(\beta) + \tfrac12 \log\det \mathcal I(\beta)", font_size=30),
            cmath(r"U^*", r"=", r"X^\top\big(y - p + h(\tfrac12 - p)\big)", font_size=30),
            cmath(r"\text{our data}", r":", rf"\hat\beta_1^{{\text{{Firth}}}} = {d['firth'][1]:.2f} \ \ (\mathrm{{SE}} \ {d['firth_se'][1]:.2f})", font_size=30),
            cmath(r"\text{bonus}", r":", r"\text{leading regular }O(1/n)\text{ bias term removed}", font_size=30),
        ]
        rows[0][2].set_color(HIT)
        whys = [why(r"Firth (1993): \ Jeffreys's prior as a penalty"), why(r"$h$: \ the hat values; \ half an observation each way"),
                why(r"finite, \ and sensible"), why(r"why it was invented")]
        intro = label('An information penalty regularizes separated logistic fits', font_size=36).move_to([0, 3.3, 0])
        if intro.width > 12.5:
            intro.width = 12.5
        with self.voiceover(
            "<bookmark mark='a'/> David Firth's cure, from 1993, adds half the log determinant of the information to "
            "the log likelihood. That's the logarithm of Jeffreys's prior from Part 22, used as a penalty. <bookmark "
            "mark='b'/> In the score equations it amounts to adding, for each observation, a fraction of a "
            "pseudo-observation split between the two outcomes, which penalizes collapse of the information. For "
            "full-rank logistic designs this yields finite fitted coefficients even under separation. <bookmark "
            "mark='c'/> For our twelve points the slope is now finite, two point five five. <bookmark mark='d'/> "
            "Firth designed it to remove the leading term of the bias of maximum likelihood, which it also does when "
            "there is no separation; that it tames separation was a happy bonus."
        ) as vo:
            self.add(intro)
            step = ladder(self, rows, whys, keep=4, top=2.6, x=-0.9, buff=0.85, edge=6.9)
            for k, m_ in enumerate("abcd"):
                vo.wait_until(m_)
                step(k, transform=False)
        self.clear_scene()

    def rare(self):
        rows = [
            cmath(r"\text{rare events}", r":", r"\text{few events: substantial finite-sample bias possible}", font_size=30),
            cmath(r"\text{bias}", r"\approx", r"O(1/n)\ \text{at fixed prevalence; rare-event constants can be large}", font_size=30),
            cmath(r"\text{case--control}", r":", r"\text{sample the 1s heavily; \ slopes still valid}", font_size=30),
            cmath(r"\text{intercept}", r":", r"\alpha_{\rm sample}=\alpha_{\rm pop}+\log(s_1/s_0)", font_size=30),
        ]
        rows[1][-1].set_color(RES)
        whys = [why(r"King \& Zeng (2001): \ wars, \ coups"), why(r"events, \ not people, \ set the precision"),
                why(r"Prentice \& Pyke (1979)"), why(r"only the constant knows the sampling")]
        intro = label('Rare outcomes can limit information and worsen finite-sample bias', font_size=36).move_to([0, 3.3, 0])
        if intro.width > 12.5:
            intro.width = 12.5
        with self.voiceover(
            "<bookmark mark='a'/> A milder relative of separation is rarity. With few ones, maximum likelihood can "
            "have substantial finite-sample bias, as Gary King and Langche Zeng showed for rare political events. "
            "<bookmark mark='b'/> Information can be limited by the number of events. The usual fixed-prevalence bias"
            " order is still one over sample size, with constants that can worsen as events become rarer: a million "
            "people with fifty cases is a small sample. Firth's correction helps here too. <bookmark mark='c'/> The "
            "flip side: for rare outcomes you can sample the cases heavily, a case–control design, and under a "
            "correct logistic model with sampling depending only on outcome, logistic slopes remain valid, as "
            "Prentice and Pyke established. <bookmark mark='d'/> If cases and controls have selection probabilities s"
            " one and s zero, the sample intercept equals the population intercept plus log of s one over s zero."
        ) as vo:
            self.add(intro)
            step = ladder(self, rows, whys, keep=4, top=2.6, x=-0.9, buff=0.85, edge=6.9)
            for k, m_ in enumerate("abcd"):
                vo.wait_until(m_)
                step(k, transform=False)
        self.clear_scene()

    def practice(self):
        d = load("separation")
        with self.voiceover(
            "<bookmark mark='a'/> Separation is fragile. Move just two of the twelve points across the line <bookmark"
            " mark='b'/> and the maximum likelihood estimate exists, a slope of three point four five with a sizeable"
            " standard error. <bookmark mark='c'/> When it does happen, use Firth's estimate, profile-likelihood "
            "intervals, which can be unbounded on one side, or exact conditional methods. <bookmark mark='d'/> A "
            "weakly informative prior, Part 26, works too. <bookmark mark='e'/> What not to do is drop the variable "
            "because its standard error looked huge: it is the strongest predictor in the data."
        ) as vo:
            B.storyboard(self, vo, "abcde", [
                B.Panel(B.pair(B.pic("shuffle"), B.say_(r"2", "#5AC8FA"), h=2.6, w=3.6, buff=0.7), r"swap just two points"),
                B.Panel(B.pair(B.pic("target"), B.say_(r"3.45", "#FF7A7A"), h=2.6, w=3.6, buff=0.7), r"and the answer exists"),
                B.Panel(B.pair(B.pic("shrink"), B.pic("shield_check"), h=2.6, w=3.6, buff=0.7), r"or use a method that copes"),
                B.Panel(B.pair(B.pic("hand"), B.pic("bell"), h=2.6, w=3.6, buff=0.7), r"or a gentle prior"),
                B.Panel(B.pair(B.crossed(B.pic("snip")), D.trophy(2.0), h=2.6, w=3.6, buff=0.7), r"don't drop the best predictor you have"),
            ])
        self.clear_scene()
