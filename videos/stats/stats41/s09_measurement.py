from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B

import numpy as np

from videos.stats.stats41.common import *  # noqa: F403


class Measurement(StatsScene):
    def construct(self):
        self.card()
        self.ask("Classical error in an exposure with reliability 0.5. The slope is attenuated to...",
                 ["half", "a quarter", "nothing: it's unbiased"], 0,
                 say="Classical measurement error: what we record is the truth plus independent noise, with "
                     "reliability one half. What happens to the regression slope on the recorded exposure?",
                 reveal="It's halved: attenuated by the reliability. Replicates or validation data let regression "
                        "calibration or SIMEX undo it.")
        self.spearman()
        self.attenuation()
        self.picture()
        self.nhanes()
        self.rc()
        self.simex_idea()
        self.simex_plot()
        self.instruments()
        self.deming()
        self.seeded()
        self.other()
        self.board()
        self.answer()

    def card(self):
        self.chapter(8, r"Measurement error", r"Values we see, \ but wrongly", lit=(1904, 1994), part=PART, said="Chapter eight. Measurement error.")

    def spearman(self):
        rows = [
            cmath(r"W", r"=", r"X + U, \ \ U \perp X, \ \ E\,U = 0", font_size=32),
            cmath(r"\text{reliability}", r":", r"\lambda = \sigma_X^2 / (\sigma_X^2 + \sigma_U^2)", font_size=32),
            cmath(r"\text{corr}(W_1, W_2)", r"=", r"\lambda\quad\text{for independent equal-variance classical replicates}", font_size=32),
            cmath(r"r_{XY}", r"=", r"r_{WY} / \sqrt{\lambda}: \ \text{Spearman's correction}", font_size=32),
        ]
        rows[3][-1].set_color(TAUC)
        whys = [why(r"classical error"), why(r"the signal's share"), why(r"measure twice"), why(r"Spearman (1904)")]
        with self.voiceover(
            "<bookmark mark='a'/> The classical model of measurement error: what we record is the truth plus "
            "independent noise. <bookmark mark='b'/> The reliability is the share of the recorded variance that is "
            "signal. <bookmark mark='c'/> Measure the same thing twice, with mutually independent, mean-zero "
            "classical errors of equal variance, and their population correlation equals the common reliability. "
            "Unequal error variances give the geometric mean of the two reliabilities instead. <bookmark mark='d'/> "
            "Charles Spearman, in 1904, used this to correct correlations between mental test scores: divide by the "
            "square root of the reliability, the correction for attenuation."
        ) as vo:
            heading = label('Replicate reliability needs classical-error assumptions', font_size=36).move_to([0,3.3,0])
            if heading.width > 12.5: heading.width = 12.5
            self.play(FadeIn(heading))
            step = ladder(self, rows, whys, keep=4, top=2.6, x=-0.6, buff=0.85, edge=6.9)
            for k, m_ in enumerate("abcd"):
                vo.wait_until(m_)
                step(k, transform=False)
        self.clear_scene()

    def attenuation(self):
        rows = [
            cmath(r"Y", r"=", r"\alpha + \beta X + \varepsilon", font_size=32),
            cmath(r"\hat\beta_{\text{naive}}", r"\to", r"\dfrac{\text{Cov}(W, Y)}{\text{Var}\, W} = \lambda \beta", font_size=32),
            cmath(r"\text{with covariates } Z", r":", r"\lambda \text{ is the reliability of } W \text{ given } Z \text{ (smaller)}", font_size=30),
            cmath(r"\text{error in } Y", r":", r"\text{no bias, \ only noise}", font_size=30),
        ]
        rows[1][-1].set_color(MNC)
        whys = [why(r"the truth"), why(r"regression dilution"), why(r"classical error and error-free adjustment covariates"), why(r"an asymmetry")]
        with self.voiceover(
            "<bookmark mark='a'/> In a regression on the true exposure, <bookmark mark='b'/> replacing it by an "
            "error-prone measurement shrinks the slope by the reliability: regression dilution. A reliability of one "
            "half halves the estimated effect. <bookmark mark='c'/> With error-free covariates and classical error "
            "independent of them, the relevant attenuation can be stronger after adjustment, because the reliability "
            "that matters is the error-prone variable's, given the others. <bookmark mark='d'/> Classical error in "
            "the outcome, by contrast, adds noise but no bias."
        ) as vo:
            heading = label('Classical measurement error attenuates a simple linear slope', font_size=36).move_to([0,3.3,0])
            if heading.width > 12.5: heading.width = 12.5
            self.play(FadeIn(heading))
            step = ladder(self, rows, whys, keep=4, top=2.6, x=-0.6, buff=0.85, edge=6.9)
            for k, m_ in enumerate("abcd"):
                vo.wait_until(m_)
                step(k, transform=False)
        self.clear_scene()

    def picture(self):
        g = np.random.Generator(np.random.PCG64(4112))
        n = 200
        x = g.normal(0, 1, n)
        y = 2 * x + g.normal(0, 1, n)
        w = x + g.normal(0, 1, n)
        lower_x = float(np.floor(min(x.min(), w.min())))
        upper_x = float(np.ceil(max(x.max(), w.max())))
        lower_y = float(np.floor(min(y.min(), -7.)))
        upper_y = float(np.ceil(max(y.max(), 7.)))
        A = axes([lower_x, upper_x], [lower_y, upper_y], x_length=6.4, y_length=4.4, xlabel=r"exposure", ylabel=r"outcome",
                 xticks=[-4, -2, 0, 2, 4], yticks=[-6, -3, 0, 3, 6], xfmt=lambda v: f"{v:g}", yfmt=lambda v: f"{v:g}", center=[-2.6, 0.1, 0])
        ax = A.ax
        s1 = scatter(ax, x, y, OBSV, 0.045)
        s2 = scatter(ax, w, y, MNC, 0.045)
        b1 = np.polyfit(x, y, 1)
        b2 = np.polyfit(w, y, 1)
        l1 = Line(ax.c2p(-3.4, np.polyval(b1, -3.4)), ax.c2p(3.4, np.polyval(b1, 3.4)), color=OBSV, stroke_width=4)
        l2 = Line(ax.c2p(-3.9, np.polyval(b2, -3.9)), ax.c2p(3.9, np.polyval(b2, 3.9)), color=MNC, stroke_width=4)
        side = fit_rows(VGroup(
            label(rf"blue: \ the true exposure, \ slope {b1[0]:.2f}", font_size=22, color=OBSV),
            label(rf"orange: \ measured with error \ (reliability 1/2), \ slope {b2[0]:.2f}", font_size=22, color=MNC),
            label(r"each point slides sideways: \ the cloud spreads, \ the line flattens", font_size=22, color=GREY_A),
        ), 4.6, 0.45, [4.2, 0.4, 0])
        with self.voiceover(
            "<bookmark mark='a'/> A picture. Two hundred points with a true slope of two, <bookmark mark='b'/> and the same "
            "points with the exposure measured with error of the same variance as the signal. <bookmark mark='c'/> Each "
            "point slides sideways by its error; the cloud stretches horizontally, and the fitted line flattens to about "
            "half the true slope."
        ) as vo:
            self.add(seeded_tag())
            vo.wait_until("a")
            self.play(FadeIn(A), FadeIn(s1), Create(l1), FadeIn(side[0]))
            vo.wait_until("b")
            self.play(Transform(s1, s2), Create(l2), FadeIn(side[1]))
            vo.wait_until("c")
            self.play(FadeIn(side[2]))
        self.clear_scene()

    def nhanes(self):
        d = load("meas")
        tag = nhanes_tag()
        with self.voiceover(
            "<bookmark mark='a'/> Part twenty's real example. NHANES asks about everything eaten in the past twenty-four "
            "hours, twice, on different days. <bookmark mark='b'/> The two days' sodium intakes correlate only "
            + say(d["rel"], 2) + ": low repeatability is consistent with substantial day-to-day variation and reporting error, but does "
            "not establish an independent classical-error model for usual intake, which is what matters for blood "
            "pressure. <bookmark mark='c'/> Regressing systolic pressure on one day's sodium gives "
            + say(d["naive"]["b"], 2) + " millimetres of mercury per gram, indistinguishable from zero. <bookmark mark='d'/> On the average of "
            "two days, the slope roughly doubles, consistent with less dilution, though these unweighted "
            "complete-case associations do not identify a causal sodium effect."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.row(D.burger(1.8), B.pic("clipboard"), B.named(B.pair(B.say_(r"2", "#5AC8FA")), r"days", size=40), buff=0.9), r"what did you eat yesterday?"),
                B.Panel(B.pair(B.say_(rf"r = {d['rel']:.2f}", "#FF7A7A"), B.pic("shuffle"), h=2.6, w=3.6, buff=0.7), r"one day hardly predicts another"),
                B.Panel(B.pair(B.pic("salt"), D.stethoscope(2.0), B.say_(rf"{d['naive']['b']:.2f}", "#4CD98A"), h=2.2, w=3.0, buff=0.6), r"one day's salt: no link to see"),
                B.Panel(B.pair(B.pic("growth_line"), B.say_(r"$\times 2$", "#B79CFF"), h=2.6, w=3.6, buff=0.7), r"two days averaged: double the slope"),
            ], tag=tag)
        self.clear_scene()

    def rc(self):
        d = load("meas")
        rows = [
            cmath(r"E[X \mid W_1, Z]", r"=", r"E[W_2 \mid W_1, Z]: \ \text{regress the second recall on the first}", font_size=28),
            cmath(r"\text{then}", r":", r"\text{replace } W_1 \text{ by its prediction, \ and refit}", font_size=30),
            cmath(r"\text{NHANES}", r":", rf"\hat\lambda = {d['rc']['lam']:.2f}, \ \ \hat\beta_{{\text{{RC}}}} = {d['rc']['b']:.2f} \text{{ mm Hg per g}}", font_size=30),
            cmath(r"\text{SEs}", r":", r"\text{joint bootstrap or analytic two-stage uncertainty}", font_size=30),
        ]
        rows[2][-1].set_color(MIC)
        whys = [why(r"replicates as instruments"), why(r"regression calibration"), why(r"Carroll et al.\ (2006)"), why(r"the calibration is estimated too")]
        with self.voiceover(
            "<bookmark mark='a'/> Regression calibration replaces the error-prone exposure by its best prediction of "
            "the truth. With a replicate, that prediction comes from regressing the second recall on the first and "
            "the covariates, under the assumption that the second error has conditional mean zero given the true "
            "exposure, the first measurement and covariates. Shared reporting bias can violate it. <bookmark "
            "mark='b'/> Then refit with the prediction in place of the raw value. <bookmark mark='c'/> In NHANES the "
            "attenuation factor given age and sex is " + say(d["rc"]["lam"], 2) + ", and the corrected slope is " + say(d["rc"]["b"], 2) + " millimetres per gram, still uncertain but four times the naive one. <bookmark mark='d'/> Its "
            "uncertainty must account for both stages, by a joint bootstrap or an appropriate analytic calculation, "
            "because the calibration is itself estimated."
        ) as vo:
            heading = label('Regression calibration needs valid replicate-error assumptions', font_size=36).move_to([0,3.3,0])
            if heading.width > 12.5: heading.width = 12.5
            self.play(FadeIn(heading))
            step = ladder(self, rows, whys, keep=4, top=2.6, x=-0.6, buff=0.85, edge=6.9)
            for k, m_ in enumerate("abcd"):
                vo.wait_until(m_)
                step(k, transform=False)
        self.clear_scene()

    def simex_idea(self):
        rows = [
            cmath(r"W_\lambda", r"=", r"W + \sqrt{\lambda}\, \sigma_U Z^*: \ \text{error variance } (1 + \lambda)\sigma_U^2", font_size=30),
            cmath(r"\hat\beta(\lambda)", r":", r"\text{refit, \ average over many } Z^*", font_size=30),
            cmath(r"\text{extrapolate}", r":", r"\lambda \to -1: \ \text{no error at all}", font_size=30),
            cmath(r"\text{needs}", r":", r"\sigma_U^2 \text{ (from replicates) \ and an extrapolant}", font_size=30),
        ]
        rows[2][-1].set_color(TAUC)
        whys = [why(r"simulate more error"), why(r"watch the slope fall"), why(r"Cook \& Stefanski (1994)"), why(r"quadratic, \ usually")]
        with self.voiceover(
            "<bookmark mark='a'/> SIMEX, John Cook and Leonard Stefanski's simulation-extrapolation of 1994, runs the problem "
            "backwards. Add extra noise to the exposure, lambda times the error variance. <bookmark mark='b'/> Refit, many "
            "times, and watch the slope fall as the noise grows. <bookmark mark='c'/> Then extrapolate the curve back to "
            "lambda equal minus one, where the total error variance would be zero. <bookmark mark='d'/> It needs the error "
            "variance, again from replicates, and a guess at the curve's shape, usually a quadratic."
        ) as vo:
            heading = label('SIMEX extrapolates beyond the simulated error levels', font_size=36).move_to([0,3.3,0])
            if heading.width > 12.5: heading.width = 12.5
            self.play(FadeIn(heading))
            step = ladder(self, rows, whys, keep=4, top=2.6, x=-0.6, buff=0.85, edge=6.9)
            for k, m_ in enumerate("abcd"):
                vo.wait_until(m_)
                step(k, transform=False)
        self.clear_scene()

    def simex_plot(self):
        d = load("meas")["seeded"]
        s = d["simex"]
        lam, sl = np.asarray(s["lambda"], float), np.asarray(s["slope"], float)
        A = axes([-1, 2], [0, 2.4], x_length=7.4, y_length=4.2, xlabel=r"$\lambda$: \ extra error, \ in units of $\sigma_U^2$",
                 ylabel=r"fitted slope", xticks=[-1, 0, 1, 2], yticks=[0, 1, 2], xfmt=lambda v: f"{v:g}", yfmt=lambda v: f"{v:g}", center=[-2.5, 0.2, 0])
        ax = A.ax
        dots = VGroup(*[Dot(ax.c2p(a, b), radius=0.08, color=MNC) for a, b in zip(lam, sl)])
        xs = np.linspace(-1, 2, 100)
        c = polyline(ax, xs, np.polyval(s["coef"], xs), TAUC, 3)
        end = Dot(ax.c2p(-1, s["simex"]), radius=0.11, color=MIC)
        truth = DashedLine(ax.c2p(-1, d["truth"]), ax.c2p(2, d["truth"]), color=TRUEC, stroke_width=2.5)
        side = fit_rows(VGroup(
            label(r"seeded: \ 20,000 people, \ true slope 2, \ reliability 0.39", font_size=22),
            label(rf"orange: \ the slope at each $\lambda$ \ ($\lambda = 0$: \ naive {d['naive']:.2f})", font_size=22, color=MNC),
            label(rf"gold: \ the quadratic, \ extrapolated to $-1$: \ {s['simex']:.2f}", font_size=22, color=TAUC),
            label(rf"regression calibration: \ {d['rc']:.2f}", font_size=22, color=MIC),
            label(r"SIMEX's quadratic can undershoot at low reliability", font_size=22, color=GREY_A),
        ), 4.6, 0.42, [4.45, 0.4, 0])
        with self.voiceover(
            "<bookmark mark='a'/> A seeded check with twenty thousand people, a true slope of two and a reliability of "
            "point three nine. <bookmark mark='b'/> The naive slope is " + say(d["naive"], 2) + ", and adding more error "
            "pushes it lower. <bookmark mark='c'/> Extrapolating the quadratic back to minus one gives " + say(s["simex"], 2)
            + ": better, but short, because the true curve, a ratio with the total error variance in its denominator, is not a "
            "quadratic, and bends sharply near minus one. <bookmark mark='d'/> Regression calibration, with its replicate, "
            "gives " + say(d["rc"], 2) + ". <bookmark mark='e'/> SIMEX is most useful when the error is modest; with low "
            "reliability, its extrapolation is a long way out."
        ) as vo:
            self.add(seeded_tag())
            vo.wait_until("a")
            self.play(FadeIn(A), Create(truth), FadeIn(side[0]))
            vo.wait_until("b")
            self.play(FadeIn(dots), FadeIn(side[1]))
            vo.wait_until("c")
            self.play(Create(c), FadeIn(end), FadeIn(side[2]))
            vo.wait_until("d")
            self.play(FadeIn(side[3]))
            vo.wait_until("e")
            self.play(FadeIn(side[4]))
        self.clear_scene()

    def seeded(self):
        with self.voiceover(
            "<bookmark mark='a'/> Not all error is classical. In Berkson error, the recorded value is fixed, a dose "
            "of radiation assigned to a district, and each person's true exposure scatters around it; a correctly "
            "specified exogenous linear slope remains unbiased when the Berkson deviation has conditional mean zero "
            "given the recorded exposure. <bookmark mark='b'/> Errors correlated with the truth, or different for "
            "cases and controls, can bias in either direction. <bookmark mark='c'/> With several mismeasured "
            "covariates, a confounder measured badly leaves residual confounding, and signs can flip. <bookmark "
            "mark='d'/> A broader modelling approach treats true values as latent variables, but identification still"
            " needs validation information or defensible restrictions and priors: Part twenty-six's tools."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.then(B.pair(B.pic("target")), B.pair(B.pic("scatter"))), r"or the truth scatters round the record"),
                B.Panel(B.pair(B.pic("shuffle"), B.pic("links"), B.say_("?", "#FF7A7A"), h=2.2, w=3.0, buff=0.6), r"errors tied to the truth: any direction"),
                B.Panel(B.pair(B.pic("two_paths"), B.pic("outage"), h=2.6, w=3.6, buff=0.7), r"several at once: signs can flip"),
                B.Panel(B.pair(B.pic("latent"), B.pic("lock"), h=2.6, w=3.6, buff=0.7), r"treat the truth as hidden, with care"),
            ])
        self.clear_scene()

    def other(self):
        with self.voiceover(
            "<bookmark mark='a'/> The consequence most often forgotten: adjusting for a confounder measured with "
            "error removes only part of its confounding. <bookmark mark='b'/> Propensity scores built from noisy "
            "covariates inherit the problem. <bookmark mark='c'/> So measure key exposures and confounders twice, at "
            "least on a subsample, <bookmark mark='d'/> because a validation study is to measurement error what a "
            "follow-up of non-respondents is to missing data: a direct source of information about the mechanism, "
            "alongside replicates and other defensible identifying information."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.pair(B.pic("ruler"), B.say_("?", "#5AC8FA"), B.pic("lever"), h=2.2, w=3.0, buff=0.6), r"a blurred confounder adjusts only partly"),
                B.Panel(B.pair(B.pic("links"), B.pic("mask"), h=2.6, w=3.6, buff=0.7), r"propensity scores inherit it"),
                B.Panel(B.pair(B.pic("ruler"), B.pic("ruler"), h=2.6, w=3.6, buff=0.7), r"so measure twice, at least for some"),
                B.Panel(B.pair(D.magnifier(), B.pic("shield_check"), h=2.6, w=3.6, buff=0.7), r"the check tells you how wrong"),
            ])
        self.clear_scene()

    def board(self):
        rows = board_rows("error-prone", "regression calibration")
        text = (
            "<bookmark mark='a'/> The Board. Five hundred people, an exposure with reliability point six one. The naive "
            "slope's ninety percent interval never covers the truth: it is precise about the wrong number. <bookmark "
            "mark='b'/> Regression calibration with a replicate, and a bootstrap of both stages, keeps the promise."
        )
        show_board(self, rows, text, [("a", [0]), ("b", [1])])

    def instruments(self):
        rows = [
            cmath(r"W_2", r":", r"\text{a second, \ independent measurement of } X", font_size=30),
            cmath(r"\hat\beta_{\text{IV}}", r"=", r"\text{Cov}(W_2, Y) / \text{Cov}(W_2, W_1)", font_size=32),
            cmath(r"\text{why}", r":", r"W_2\text{'s error is independent of } W_1\text{'s and of } Y", font_size=30),
            cmath(r"\text{same population target}", r":", r"\text{under classical linear assumptions; finite-sample estimates differ}", font_size=30),
        ]
        rows[1][-1].set_color(TAUC)
        whys = [why(r"a replicate"), why(r"Part 37's instrument"), why(r"exclusion"), why(r"two views of one idea")]
        with self.voiceover(
            "<bookmark mark='a'/> A replicate can also serve as an instrument, in the sense of Part thirty-seven. "
            "<bookmark mark='b'/> The slope of y on the first measurement, instrumented by the second, is the "
            "covariance of the second with y over its covariance with the first. <bookmark mark='c'/> It works "
            "because the second measurement's error is independent of the first's and of the outcome, an exclusion "
            "assumption that must be justified; routine repeat dietary recalls do not guarantee it. <bookmark "
            "mark='d'/> In the linear model the two can target the same population slope under classical-error "
            "assumptions, but they generally differ in finite samples. Calibration uses covariance of W one with Y "
            "divided by covariance of the replicates, while this IV estimator uses covariance of W two with Y in the "
            "numerator: two views of one idea."
        ) as vo:
            heading = label('Replicate IV and calibration can share a population target', font_size=36).move_to([0,3.3,0])
            if heading.width > 12.5: heading.width = 12.5
            self.play(FadeIn(heading))
            step = ladder(self, rows, whys, keep=4, top=2.6, x=-0.6, buff=0.85, edge=6.9)
            for k, m_ in enumerate("abcd"):
                vo.wait_until(m_)
                step(k, transform=False)
        self.clear_scene()


    def deming(self):
        rows = [
            cmath(r"\text{both } X \text{ and } Y \text{ noisy}", r":", r"\text{errors-in-variables}", font_size=30),
            cmath(r"\text{Deming}", r":", r"\text{minimize distances weighted by } \delta = \sigma_V^2 / \sigma_U^2", font_size=30),
            cmath(r"\delta = 1", r":", r"\text{orthogonal regression: \ the first principal component}", font_size=30),
            cmath(r"\text{needs}", r":", r"\text{the error-variance ratio: \ otherwise not identified}", font_size=30),
        ]
        rows[1][-1].set_color(TAUC)
        whys = [why(r"method comparison studies"), why(r"Deming (1943)"), why(r"Part 31's PCA"), why(r"Reiers\o l (1950)")]
        with self.voiceover(
            "<bookmark mark='a'/> When both variables are measured with error, as when two laboratory methods are compared, "
            "<bookmark mark='b'/> W. Edwards Deming's regression minimizes distances to the line weighted by the ratio of "
            "the two error variances, the errors-in-variables model of Part twenty-three. <bookmark mark='c'/> With equal "
            "error variances it is orthogonal regression, the first principal component of Part thirty-one. <bookmark "
            "mark='d'/> Without knowing the ratio, the slope is not identified for normal data at all, as Olav Reiersøl "
            "proved in 1950."
        ) as vo:
            heading = label('Errors-in-variables identification needs additional information', font_size=36).move_to([0,3.3,0])
            if heading.width > 12.5: heading.width = 12.5
            self.play(FadeIn(heading))
            step = ladder(self, rows, whys, keep=4, top=2.6, x=-0.6, buff=0.85, edge=6.9)
            for k, m_ in enumerate("abcd"):
                vo.wait_until(m_)
                step(k, transform=False)
        self.clear_scene()

