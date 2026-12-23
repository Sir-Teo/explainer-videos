from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B

import numpy as np

from videos.stats.stats52.common import *  # noqa: F403


class Support(StatsScene):
    def construct(self):
        self.card()
        self.wrong_idea("Small prediction error means the lasso found the right variables",
                        "Prediction and support recovery need different conditions",
                        narration="A natural inference: the lasso predicts well, so it must have found the right "
                                  "variables.",
                        right_narration="No. Correlated designs let wrong variables predict nearly as well as right "
                                        "ones. Prediction needs restricted eigenvalues; finding the support needs "
                                        "irrepresentability and big enough coefficients.")
        self.ask("Exact support recovery by the lasso needs...",
                 ["irrepresentability and large enough coefficients", "only sparsity"], 0,
                 say="A small estimation error isn't the same as finding the right variables. What does exact "
                     "support recovery need?",
                 reveal="The irrepresentable condition, so irrelevant variables can't masquerade as relevant ones, "
                        "and coefficients large enough to see: the beta-min condition.")
        self.condition()
        self.witness()
        self.chart()
        self.failure()
        self.betamin()
        self.answer()

    def card(self):
        self.chapter(2, r"Support recovery", r"Finding the right variables, \ not just a good fit", lit=(2009,), part=PART, said="Chapter two. Support recovery: finding the right variables, not just a good fit.")

    def condition(self):
        rows = [
            cmath(r"\text{goal}", r":", r"\mathrm{sign}(\hat\beta) = \mathrm{sign}(\beta^*): \ \text{exactly the right variables, \ right signs}", font_size=30),
            cmath(r"\text{irrepresentability}", r":", r"\big\|X_{S^c}^\top X_S (X_S^\top X_S)^{-1}\, \mathrm{sign}(\beta^*_S)\big\|_\infty < 1", font_size=30),
            cmath(r"\text{read}", r":", r"\text{no noise variable is well explained by the signal variables}", font_size=30),
            cmath(r"\text{asymptotic caveat}", r":", r"\text{population violation can prevent asymptotic sign consistency}", font_size=30),
        ]
        rows[1][-1].set_color(LASSOC)
        rows[3][-1].set_color(BADC)
        whys = [why(r"model selection consistency"), why(r"Zhao \& Yu (2006); \ Zou (2006)"), why(r"a regression of $X_{S^c}$ on $X_S$"), why(r"not just sufficient")]
        heading = label('Irrepresentability concerns sign-consistency under stated assumptions', font_size=34).move_to([0, 3.3, 0])
        if heading.width > 12.5: heading.width = 12.5
        self.add(heading)
        with self.voiceover(
            "<bookmark mark='a'/> A small estimation error is not the same as finding the right variables. The stronger goal is exact support recovery: the lasso's non-zero coefficients are exactly the true ones, with the right signs. <bookmark mark='b'/> Peng Zhao and Bin Yu, and independently Hui Zou, found the condition in 2006: the irrepresentable condition. <bookmark mark='c'/> Regress each noise variable on the signal variables, and weight the coefficients by the true signs. The result must be less than one in absolute value: no noise variable may be too well explained by the signals. <bookmark mark='d'/> Strict irrepresentability is central to sign-consistency theorems. A population violation can prevent asymptotic sign consistency under their conditions. It does not rule out recovery for every finite noise realization and every penalty."
        ) as vo:
            step = ladder(self, rows, whys, keep=4, top=2.6, x=-0.9, buff=0.85, edge=6.9)
            for k, m_ in enumerate("abcd"):
                vo.wait_until(m_)
                step(k, transform=False)
        self.clear_scene()

    def witness(self):
        rows = [
            cmath(r"\text{step 1}", r":", r"\text{solve the lasso restricted to } S: \ \check\beta_S, \ \check z_S = \mathrm{sign}(\check\beta_S)", font_size=30),
            cmath(r"\text{step 2}", r":", r"\text{set } \check z_{S^c} \text{ from the KKT equations}", font_size=32),
            cmath(r"\text{step 3}", r":", r"\|\check z_{S^c}\|_\infty < 1 \Rightarrow (\check\beta_S, 0) \text{ is the lasso, \ uniquely}", font_size=32),
            cmath(r"\text{Wainwright (2009)}", r":", r"n > 2\,s\log(p - s)\,(1 + o(1)) \text{ suffices; \ fewer fails}", font_size=32),
        ]
        rows[2][-1].set_color(GOODC)
        rows[3][-1].set_color(SPIKEC)
        whys = [why(r"an oracle problem"), why(r"the subgradient off $S$"), why(r"strict dual feasibility"), why(r"isotropic Gaussian; \ asymptotic, beta-min and tuning conditions")]
        heading = label('Strict dual feasibility needs correct restricted signs and uniqueness', font_size=34).move_to([0, 3.3, 0])
        if heading.width > 12.5: heading.width = 12.5
        self.add(heading)
        with self.voiceover(
            "<bookmark mark='a'/> Martin Wainwright's primal–dual witness of 2009 is the standard proof. First solve the lasso as if the support were known, and record the signs. <bookmark mark='b'/> Then construct the subgradient on the other coordinates from the optimality conditions. <bookmark mark='c'/> If every one of those is strictly less than one in absolute value, the witness is the lasso solution, and it is unique if the restricted Gram matrix is nonsingular. Recovering the signed support also requires the restricted coefficients to retain the true nonzero signs. Bounding them needs the irrepresentable condition and a union bound over the noise variables. <bookmark mark='d'/> For Gaussian designs the result is sharp: the leading two s log of p minus s threshold arises in specified growing-dimensional isotropic-Gaussian regimes, with beta-min and penalty conditions. It is not a finite-sample sample-size guarantee by itself."       ) as vo:
            step = ladder(self, rows, whys, keep=4, top=2.6, x=-0.9, buff=0.85, edge=6.9)
            for k, m_ in enumerate("abcd"):
                vo.wait_until(m_)
                step(k, transform=False)
        self.clear_scene()

    def chart(self):
        d = load("support")
        th = np.asarray(d["thetas"])
        A = axes([0.3, 2.1], [0, 1.05], x_length=7.4, y_length=4.4, xlabel=r"$\theta = n \,/\, \big(2s\log(p - s)\big)$", ylabel=r"P(exact signed support on the path)",
                 xticks=[0.5, 1, 1.5, 2], yticks=[0, 0.25, 0.5, 0.75, 1], center=[-2.5, 0.2, 0])
        ax = A.ax
        cols = {"128": GREY_B, "256": BULKC, "512": LASSOC}
        cs = {k: VGroup(polyline(ax, th, v, cols[k], 4), *[Dot(ax.c2p(a, b), radius=0.08, color=cols[k]) for a, b in zip(th, v)])
              for k, v in d["curves"].items()}
        one = DashedLine(ax.c2p(1, 0), ax.c2p(1, 1.05), color=SPIKEC, stroke_width=2.5)
        c = d["curves"]
        side = fit_rows(VGroup(
            label(rf"$s = {d['s']}$, \ $\beta_j = \pm 0.5$, \ $\sigma = 0.5$, \ 30 trials a point", font_size=22),
            label(r"grey, \ teal, \ blue: \ $p = 128$, \ 256, \ 512", font_size=22, color=LASSOC),
            label(r"success: \ some $\lambda$ on the exact LARS path is right", font_size=22),
            label(rf"at $\theta = 1$: \ {100 * c['128'][3]:.0f}\%, \ {100 * c['256'][3]:.0f}\%, \ {100 * c['512'][3]:.0f}\%", font_size=22, color=SPIKEC),
            label(r"30 trials per point; \ full-path oracle criterion", font_size=22, color=GOODC),
        ), 4.6, 0.42, [4.45, 0.4, 0])
        with self.voiceover(
            f"<bookmark mark='a'/> A test of the threshold, with eight true variables. For each problem, we compute the lasso's entire path exactly, by LARS, and ask whether any value of lambda gives exactly the right signed support. <bookmark mark='b'/> Three dimensions, a hundred and twenty-eight, two hundred and fifty-six and five hundred and twelve, plotted against Wainwright's rescaled sample size. <bookmark mark='c'/> At theta one half, success is rare; the observed recovery rates rise near theta two. Thirty successful trials do not establish certainty. <bookmark mark='d'/> At theta one, the three curves are at {100 * c['128'][3]:.0f}, {100 * c['256'][3]:.0f} and {100 * c['512'][3]:.0f} percent. <bookmark mark='e'/> After rescaling, these small experiments illustrate the threshold scale. Searching the full path using the true support is an oracle criterion, not a usable rule for choosing lambda."
        ) as vo:
            self.play(FadeIn(A), FadeIn(simulated_tag(r"simulated")))
            vo.wait_until("a")
            self.play(FadeIn(side[0]))
            vo.wait_until("b")
            self.play(*[Create(v) for v in cs.values()], FadeIn(side[1]))
            vo.wait_until("c")
            self.play(FadeIn(side[2]))
            vo.wait_until("d")
            self.play(Create(one), FadeIn(side[3]))
            vo.wait_until("e")
            self.play(FadeIn(side[4]))
        self.clear_scene()

    def failure(self):
        d = load("support")["irr"]
        rows = [[r"design", r"irrepresentable value", r"recovered, \ some $\lambda$"],
                [r"independent columns", f"{d['irr_good']:.2f}", f"{100 * d['good']:.0f}\\%"],
                [r"column 4 $\approx$ the signals' average", f"{d['irr_bad']:.2f}", f"{100 * d['bad']:.0f}\\%"]]
        tab = table_rows(rows, font_size=30, col_buff=0.8, row_buff=0.45, colors=[GREY_B, GOODC, BADC])
        tab.move_to([0, 0.9, 0])
        foot = label(rf"$n = {d['n']}$, \ $p = {d['p']}$, \ three true variables; \ 30 designs each", font_size=24, color=GREY_A).move_to([0, -1.0, 0])
        foot2 = label(r"population violations obstruct sign consistency; \ finite exceptions can occur", font_size=24, color=BADC).move_to([0, -1.8, 0])
        with self.voiceover(
            f"<bookmark mark='a'/> And when the condition fails? Three true variables among fifty, four hundred observations. With independent columns, the irrepresentable value is {say(d['irr_good'], 2)}, and the right support appears on the path every time. Now make the fourth, irrelevant column nearly the average of the three true ones: the value becomes {say(d['irr_bad'], 2)}, above one, and the right support never appears. <bookmark mark='b'/> Thirty designs of each kind. <bookmark mark='c'/> In this sampled experiment the impostor prevents signed recovery along the path. A population irrepresentability violation is a barrier to asymptotic sign consistency under the relevant conditions. It is not a deterministic statement about every dataset or every lambda. Other penalties require their own assumptions."
        ) as vo:
            vo.wait_until("a")
            self.play(FadeIn(tab), FadeIn(simulated_tag(r"simulated")))
            vo.wait_until("b")
            self.play(FadeIn(foot))
            vo.wait_until("c")
            self.play(FadeIn(foot2))
        self.clear_scene()

    def betamin(self):
        with self.voiceover(
            "<bookmark mark='a'/> Two more requirements stand between the lasso and the right variables. <bookmark mark='b'/> The beta-min condition: every true coefficient must be larger than the noise level, sigma times the root of log p over n, or it is indistinguishable from zero. <bookmark mark='c'/> And whether it holds cannot be checked from the data, because arbitrarily small coefficients can be statistically indistinguishable from zero without an assumed separation. <bookmark mark='d'/> So good prediction and estimation need much less than correct selection. <bookmark mark='e'/> That is why chapter eleven builds confidence intervals that do not depend on selecting the right model."
        ) as vo:
            B.storyboard(self, vo, "bcde", [
                B.Panel(B.pair(B.pic("target"), B.pic("sparse"), h=2.6, w=3.6, buff=0.7), r"finding exactly the right ones"),
                B.Panel(B.pair(B.say_(r"$\beta_j$", "#FF7A7A"), B.say_(r"$>$", "#FF7A7A"), B.say_(r"$\sigma\sqrt{\tfrac{\log p}{n}}$", "#FF7A7A"), h=2.2, w=3.0, buff=0.6), r"too small, and it looks like nothing"),
                B.Panel(B.pair(B.crossed(D.magnifier()), h=3.2, w=6.0), r"and the data can't tell you"),
                B.Panel(B.pair(B.pic("scatter"), B.say_(r"$<$", "#B79CFF"), B.pic("target"), h=2.2, w=3.0, buff=0.6), r"predicting well is far easier"),
                B.Panel(B.pic("intervals"), r"so: intervals that don't need it"),
            ])
        self.clear_scene()
