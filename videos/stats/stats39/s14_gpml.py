from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B

import numpy as np

from videos.stats.stats39.common import *  # noqa: F403


class GPML(StatsScene):
    def construct(self):
        self.card()
        self.ask("Gaussian process regression in machine learning is...",
                 ["kriging, renamed", "a different method"], 0,
                 say="Machine learning rediscovered a method in the 1990s: Gaussian process regression. What is it?",
                 reveal="Kriging, renamed: the covariance is the kernel, and the predictions and variances are "
                        "identical. Smoothing splines are the same object too.")
        self.same()
        self.occam()
        self.emulators()
        self.ei()
        self.run()
        self.result()
        self.wider()
        self.answer()

    def card(self):
        self.chapter(13, r"Gaussian processes in machine learning", r"Kriging, \ renamed", lit=(1989, 1998), part=PART, said="Chapter thirteen. Gaussian processes in machine learning.")

    def same(self):
        rows = [[r"geostatistics", r"machine learning"],
                [r"kriging", r"GP regression"],
                [r"covariance, \ variogram", r"kernel"],
                [r"range, \ sill, \ nugget", r"length-scale, \ signal variance, \ noise"],
                [r"likelihood, REML or variogram fitting (different objectives)", r"maximizing the marginal likelihood"],
                [r"kriging variance", r"predictive uncertainty"]]
        tab = table_rows(rows, font_size=26, col_buff=1.4, row_buff=0.32, colors=[GREY_A, FIELDC, TAUC, BANDC, PTC, AREAC]).move_to([0, 0.6, 0])
        foot = label(r"Rasmussen \& Williams, \ \emph{Gaussian Processes for Machine Learning} \ (2006)", font_size=22, color=GREY_A).move_to([0, -2.4, 0])
        with self.voiceover(
            "<bookmark mark='a'/> Machine learning rediscovered kriging in the 1990s, under other names. <bookmark "
            "mark='b'/> Kriging is Gaussian process regression. <bookmark mark='c'/> The covariance is the kernel. "
            "<bookmark mark='d'/> The range, sill and nugget are the length-scale, the signal variance and the noise. "
            "<bookmark mark='e'/> Fitting them by likelihood is maximizing the marginal likelihood, <bookmark mark='f'/> and "
            "the kriging variance is the predictive uncertainty. Carl Rasmussen and Christopher Williams's book of 2006 is "
            "the machine-learning reference."
        ) as vo:
            vo.wait_until("a")
            self.play(FadeIn(tab[0]))
            for k, m_ in enumerate("bcdef"):
                vo.wait_until(m_)
                self.play(FadeIn(tab[k + 1]))
            self.play(FadeIn(foot))
        self.clear_scene()

    def emulators(self):
        with self.voiceover(
            "<bookmark mark='a'/> Before machine learning, statisticians had already moved kriging off the map. "
            "Jerome Sacks, William Welch, Toby Mitchell and Henry Wynn wrote in 1989 on the design and analysis of "
            "computer experiments. <bookmark mark='b'/> A simulator, a climate model or a crash test, may take hours "
            "for each run. <bookmark mark='c'/> Run it at a few well-chosen inputs and krige the outputs over the "
            "input space: an emulator, cheap to evaluate anywhere. <bookmark mark='d'/> For a deterministic "
            "simulator, a zero-noise GP with nonsingular covariance interpolates, and its variance shows where the "
            "emulator is unsure, and so where to run the simulator next."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.pair(D.laptop(2.4), B.say_(r"1989", "#5AC8FA"), h=2.6, w=3.6, buff=0.7), r"experiments run on a computer"),
                B.Panel(B.pair(D.car(2.6), B.pic("explosion"), B.pic("hourglass"), h=2.2, w=3.0, buff=0.6), r"each crash takes hours to simulate"),
                B.Panel(B.then(B.pair(B.pic("target"), B.pic("map_dots")), B.pair(B.pic("contour"))), r"run a few, and krige the rest"),
                B.Panel(B.pair(B.say_("?", "#B79CFF"), D.magnifier(), h=2.6, w=3.6, buff=0.7), r"and it says where to look next"),
            ])
        self.clear_scene()

    def ei(self):
        rows = [
            cmath(r"f^* ", r"=", r"\min_i f(x_i): \ \text{the best value so far}", font_size=30),
            cmath(r"\text{EI}(x)", r"=", r"E\big[\max(f^* - f(x), 0)\big], \ \ f(x) \sim N(\mu(x), s(x)^2)", font_size=30),
            cmath(r"\text{EI}(x)", r"=", r"(f^* - \mu)\, \Phi(z) + s\, \phi(z), \ \ z = (f^* - \mu)/s", font_size=30),
            cmath(r"\text{next}", r":", r"x_{n+1} = \arg\max_x \text{EI}(x)", font_size=30),
        ]
        rows[2][-1].set_color(TAUC)
        whys = [why(r"minimize an expensive $f$"), why(r"Jones, \ Schonlau \& Welch (1998)"), why(r"exploit low $\mu$, \ explore high $s$"),
                why(r"Bayesian optimization")]
        with self.voiceover(
            "<bookmark mark='a'/> That leads to Bayesian optimization. We want the minimum of an expensive function, and "
            "have evaluated it a few times. <bookmark mark='b'/> Donald Jones, Matthias Schonlau and William Welch's "
            "expected improvement of 1998 asks, for each candidate input, how much we expect to beat the best value so "
            "far, under the Gaussian process's predictive distribution. <bookmark mark='c'/> It has a closed form, and it "
            "balances two pulls: a low predicted mean, exploitation, and a high predictive spread, exploration. <bookmark "
            "mark='d'/> Evaluate next where it is largest, update, and repeat."
        ) as vo:
            intro=label('Expected improvement balances predicted value and uncertainty',font_size=36).move_to([0,3.3,0])
            if intro.width>12.5:intro.width=12.5
            self.play(FadeIn(intro))
            step = ladder(self, rows, whys, keep=4, top=2.6, x=-0.6, buff=0.85, edge=6.9)
            for k, m_ in enumerate("abcd"):
                vo.wait_until(m_)
                step(k, transform=False)
        self.clear_scene()

    def _panels(self, d, s, k):
        grid = np.asarray(d["grid"], float)
        lows = [np.min(np.asarray(q["mu"])-1.645*np.asarray(q["sd"])) for q in d["steps"]]
        highs = [np.max(np.asarray(q["mu"])+1.645*np.asarray(q["sd"])) for q in d["steps"]]
        lower, upper = float(np.floor(min(lows))), float(np.ceil(max(highs)))
        A = axes([-2, 2], [lower, upper], x_length=7.6, y_length=3.1, xlabel=r"$x$", ylabel=r"$f(x)$", xticks=[-2, -1, 0, 1, 2],
                 yticks=[-1, 0, 1, 2, 3], xfmt=lambda v: f"{v:g}", yfmt=lambda v: f"{v:g}", center=[-1.6, 1.3, 0])
        ax = A.ax
        mu, sd = np.asarray(s["mu"], float), np.asarray(s["sd"], float)
        lo, hi = mu - 1.645 * sd, mu + 1.645 * sd
        g = VGroup(band(ax, grid, lo, hi, FIELDC, 0.25), polyline(ax, grid, mu, FIELDC, 3),
                   scatter(ax, s["x"], s["y"], OBSC, 0.08))
        ei = np.asarray(s["ei"], float)
        B = axes([-2, 2], [0, 1], x_length=7.6, y_length=1.3, xlabel=r"", ylabel=r"EI", xticks=[], yticks=[],
                 center=[-1.6, -2.3, 0])
        bx = B.ax
        e = polyline(bx, grid, ei / max(ei.max(), 1e-12), TAUC, 3)
        nx = DashedLine(bx.c2p(s["next"], 0), ax.c2p(s["next"], upper), color=TAUC, stroke_width=2)
        t = label(rf"after {len(s['x'])} evaluations", font_size=24, color=GREY_A).move_to([4.8, 2.4, 0])
        return A, B, g, e, nx, t

    def run(self):
        d = load("bayesopt")
        grid = np.asarray(d["grid"], float)
        steps = d["steps"]
        A, B, g, e, nx, t = self._panels(d, steps[0], 0)
        truth = polyline(A.ax, grid, np.asarray(d["f"], float), GREY_B, 2, 0.6)
        side = fit_rows(VGroup(
            label(r"grey: \ the hidden function", font_size=22, color=GREY_B),
            label(r"blue: \ the GP mean and 90\% band", font_size=22, color=FIELDC),
            label(r"gold: EI divided by its maximum separately at each step", font_size=22, color=TAUC),
        ), 3.6, 0.4, [5.0, 0.6, 0])
        with self.voiceover(
            "<bookmark mark='a'/> A one-dimensional example. A function with two dips, hidden from the optimizer, "
            "evaluated at three points. <bookmark mark='b'/> The Gaussian process's mean and band, <bookmark mark='c'/> and "
            "below, the expected improvement, which points first to the unexplored right side. <bookmark mark='d'/> Each "
            "new evaluation updates the process. The first tries probe the right, where the band was wide, and then the "
            "search moves left, into the deeper dip."
        ) as vo:
            self.add(seeded_tag())
            vo.wait_until("a")
            self.play(FadeIn(A), Create(truth), FadeIn(side[0]), FadeIn(t))
            self.play(FadeIn(g[2]))
            vo.wait_until("b")
            self.play(FadeIn(g[0]), Create(g[1]), FadeIn(side[1]))
            vo.wait_until("c")
            self.play(FadeIn(B), Create(e), Create(nx), FadeIn(side[2]))
            vo.wait_until("d")
            for k in (2, 4, 7):
                A2, B2, g2, e2, nx2, t2 = self._panels(d, steps[k], k)
                self.play(ReplacementTransform(g, g2), ReplacementTransform(e, e2), ReplacementTransform(nx, nx2),
                          ReplacementTransform(t, t2), run_time=1.2)
                g, e, nx, t = g2, e2, nx2, t2
                self.wait(1.0)
        self.clear_scene()

    def result(self):
        d = load("bayesopt")
        rows = fit_rows(VGroup(
            label(rf"the true minimum: \ $x = {d['true_min']:.2f}$, \ $f = {d['f_min']:.2f}$", font_size=28, color=TRUEC),
            label(rf"found: \ $x = {d['found']:.2f}$, \ within eight evaluations", font_size=28, color=BANDC),
            label(r"a grid search at the same resolution: \ 401 evaluations", font_size=28, color=MISSC),
            label(r"Snoek, \ Larochelle \& Adams (2012): \ tuning neural networks this way", font_size=28, color=TAUC),
        ), 12.4, 0.6, [0, 0, 0])
        with self.voiceover(
            "<bookmark mark='a'/> The true minimum is at " + say(d["true_min"], 2) + ". <bookmark mark='b'/> Bayesian "
            "optimization found " + say(d["found"], 2) + " within eight evaluations, counting the first three. <bookmark mark='c'/> This run makes eleven function"
            " evaluations in total; its best point is first reached at evaluation eight. Exhaustively evaluating the "
            "401-point reference grid costs four hundred and one evaluations. That grid optimum is not a certified "
            "continuous global optimum. <bookmark mark='d'/> Jasper Snoek, Hugo Larochelle and Ryan Adams showed in "
            "2012 that this beats experts at tuning the hyperparameters of neural networks, where each evaluation is "
            "a full training run. Krige's mine valuation, choosing learning rates."
        ) as vo:
            self.add(seeded_tag())
            for k, m_ in enumerate("abcd"):
                vo.wait_until(m_)
                self.play(FadeIn(rows[k], shift=RIGHT * 0.2))
        self.clear_scene()

    def wider(self):
        with self.voiceover(
            "<bookmark mark='a'/> The connections run further. Radford Neal showed in 1996 that the prior over "
            "functions of a single-hidden-layer network, with appropriately scaled independent weights and suitable "
            "activation moments, converges to a Gaussian process as width grows. This is not a statement that any "
            "trained network is a GP. <bookmark mark='b'/> Part twenty-nine's kernel ridge regression is the "
            "posterior mean of a Gaussian process, <bookmark mark='c'/> and George Kimeldorf and Grace Wahba showed "
            "in 1970 that smoothing splines are too. <bookmark mark='d'/> One mathematical object, found "
            "independently by miners, meteorologists, statisticians and computer scientists."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.then(B.pair(B.pic("matrix"), B.pic("growth_line")), B.pair(B.pic("bell"))), r"widen a network: a Gaussian process"),
                B.Panel(B.pair(B.pic("wave"), B.say_(r"$=$", "#FF7A7A"), B.pic("wave"), h=2.2, w=3.0, buff=0.6), r"ridge regression is one too"),
                B.Panel(B.then(B.pair(VMobject(stroke_color="#FFD166", stroke_width=14).set_points_as_corners([[-1.6, -0.7, 0], [0, -0.7, 0], [0, 0.7, 0], [1.6, 0.7, 0]])), B.pair(B.pic("wave"), B.say_(r"1970", "#4CD98A"))), r"and so are smoothing splines"),
                B.Panel(B.pair(D.gold_bar(2.2), D.umbrella(2.4), B.pic("robot_head"), h=2.2, w=3.0, buff=0.6), r"one idea, found by miners and machines"),
            ])
        self.clear_scene()

    def occam(self):
        rows = [
            cmath(r"\log p(y \mid \theta)", r"=", r"-\tfrac12 y^\top K_\theta^{-1} y \; - \; \tfrac12 \log |K_\theta| \; - \; \tfrac n2 \log 2\pi", font_size=30),
            cmath(r"\text{fit}", r":", r"-\tfrac12 y^\top K_\theta^{-1} y \ \text{ rewards kernels that explain } y", font_size=30),
            cmath(r"\text{complexity}", r":", r"-\tfrac12 \log|K_\theta| \ \text{ penalizes kernels that could explain anything}", font_size=30),
            cmath(r"\text{so}", r":", r"\text{fit and normalization trade off; neither is monotone in roughness}", font_size=30),
        ]
        rows[2][-1].set_color(TAUC)
        whys = [why(r"chapter 6's likelihood"), why(r"the data term"), why(r"the volume of plausible data"),
                why(r"MacKay (1992)")]
        with self.voiceover(
            "<bookmark mark='a'/> Machine learning fits the kernel's hyperparameters by the log marginal likelihood, "
            "which is chapter six's likelihood with the field integrated out. <bookmark mark='b'/> Its first term "
            "rewards kernels under which the observed data are typical. <bookmark mark='c'/> Its second penalizes "
            "kernels that spread their probability over many possible data sets, such as a very short length-scale, "
            "which could fit almost anything. <bookmark mark='d'/> The quadratic data-fit and log-determinant terms "
            "must be assessed jointly; more wiggle does not invariably improve fit or make either term monotone.  "
            "David MacKay called this the automatic Occam's razor of Bayesian evidence, the same balance as Part "
            "twenty-eight's model choice."
        ) as vo:
            intro=label('Gaussian marginal likelihood balances data fit and normalization',font_size=36).move_to([0,3.3,0])
            if intro.width>12.5:intro.width=12.5
            self.play(FadeIn(intro))
            step = ladder(self, rows, whys, keep=4, top=2.6, x=-0.6, buff=0.85, edge=6.9)
            for k, m_ in enumerate("abcd"):
                vo.wait_until(m_)
                step(k, transform=False)
        self.clear_scene()
