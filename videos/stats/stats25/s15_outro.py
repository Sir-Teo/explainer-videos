from __future__ import annotations

from explainer import storyboard as B
from explainer.endscreen import end_screen
from explainer.industry import draw as D
from videos.stats.stats25.common import *  # noqa: F403

PROBLEMS = [
    r"Prove Stein's lemma $E(X - \theta)h(X) = E\,h'(X)$ for $X \sim N(\theta, 1)$, \ and use it to derive SURE for $X + g(X)$.",
    r"Show that $E\{(p - 2)/\|X\|^2\} = 1/(1 + \tau^2)$ when $X_i \sim N(0, 1 + \tau^2)$ independently, \ $p \ge 3$.",
    r"Random intercept: \ show that the BLUP is $\hat u_g = \lambda_g(\bar y_g - \bar x_g^\top\hat\beta)$, \ $\lambda_g = \tau^2/(\tau^2 + \sigma^2/n_g)$.",
    r"One sample: \ show that REML gives $\hat\sigma^2 = \sum(y_i - \bar y)^2/(n - 1)$.",
    r"For one variance with regular identifiable nuisance parameters and many groups, show that the limiting LR law at $\tau^2=0$ is $\tfrac12\chi^2_0 + \tfrac12\chi^2_1$ in large samples; \ what is the 5\% cut-off?",
    r"Mundlak: \ under common within-group variance, show that adding all group predictor means gives the within slope.",
]


class Outro(StatsScene):
    def construct(self):
        self.recap()
        self.payoffs()
        self.problems()
        self.references()
        self.transcript()
        end_screen(self)

    def recap(self):
        items = [
            (B.pic("shrink"), r"18 hitters, shrunk", PATH),
            (D.trophy(), r"three beat one", SHRUNK),
            (B.pair(B.pic("dice"), D.trophy()), r"the winner's curse", PRIOR),
            (B.pic("blocks_tower"), r"two kinds of spread", SHRUNK),
            (B.pic("lever"), r"lean on the group", SHRUNK),
            (B.pic("bucket"), r"pay for what you fit", HIT),
            (B.pic("intervals"), r"a fairer interval", HIT),
            (B.pic("fan"), r"a line for each child", SHRUNK),
            (B.pic("matrix"), r"raters and rated", PATH),
            (B.pic("two_paths"), r"two ways to compare", RES),
            (B.pair(D.hospital(), D.trophy()), r"league tables, shrunk", POOLED),
            (B.pic("map_dots"), r"small towns borrow", SHRUNK),
            (B.pic("forest"), r"a few trials, combined", HIT),
            (B.pic("exam"), r"an exam is a model", PATH),
        ]
        CUES = ["Shrinking eighteen hitters", "For known equal-variance", "It is empirical",
                "Variance components split", "The linear mixed", "REML adjusts", "Satterthwaite's t",
                "Random slopes model", "Nested and crossed", "Mundlak's model and", "Mixed logistic models",
                "Fay–Herriot cut small-area", "Hartung–Knapp kept meta-analysis", "And an exam"]
        head = label(r"Part 25, \ in fourteen pictures", font_size=42).to_edge(UP, buff=0.3)
        with self.voiceover(
            "Part twenty-five in fourteen lines. <bookmark mark='a'/> Shrinking eighteen hitters' averages towards "
            "each other cut the error three and a half times. For known equal-variance normal observations and at "
            "least three means, James–Stein improves expected total risk, and SURE estimates its risk. It is "
            "empirical Bayes, and Tweedie's formula corrects the winner's curse without assuming a normal prior. "
            "Variance components split the World's scores: eighteen percent between schools. The linear mixed model "
            "is GLS with an estimated covariance, and Henderson's equations give its BLUPs. REML adjusts for "
            "estimated fixed effects and can reduce variance-component bias; it is not universally unbiased. "
            "Satterthwaite's t restored coverage to ninety-four percent, and a regular one-component boundary test "
            "uses a limiting fifty-fifty mixture. Random slopes model growth. Nested and crossed effects corrected "
            "the essays for their raters. Mundlak's model and Hausman's test handle school effects correlated with "
            "SES. Mixed logistic models give conditional effects, and shrinkage reduces rate error in this example "
            "while the hospital rankings remain uncertain. Fay–Herriot cut small-area error from three hundred and "
            "eighty-three to twenty-one. Hartung–Knapp kept meta-analysis coverage at ninety-four percent. And an "
            "exam is a mixed model, Rasch's."       ) as vo:
            self.play(FadeIn(head))
            B.mosaic(self, items, cols=5, vo=vo, marks=CUES)
        self.clear_scene()

    def payoffs(self):
        card = payoff_card([
            (r"hierarchical Bayes: \ the eight schools", [26]), (r"MCMC for mixed models; \ the funnel", [27]),
            (r"mixed models in model selection", [28]), (r"false discovery rates as empirical Bayes", [33]),
            (r"fixed effects for panels", [37]), (r"spatial random effects", [39]),
            (r"frailty: \ random effects in survival", [40]), (r"admissibility, \ proved", [45]),
        ], font_size=22)
        with self.voiceover(
            "Where it comes back. <bookmark mark='a'/> Part 26 makes the hierarchy fully Bayesian with the eight schools, and "
            "Part 27 computes it, meeting Neal's funnel, the shape of a variance near zero. Part 28 asks how to choose among "
            "mixed models. Part 33 reads false discovery rates as empirical Bayes. Part 37 uses fixed effects for panel "
            "data. Part 39's spatial models are random effects that vary smoothly over a map. Part 40's frailties are random "
            "effects in survival. And Part 45 proves the theory of admissibility that Stein's paradox began."
        ) as vo:
            self.add(card.head)
            vo.wait_until("a")
            self.play(FadeIn(card.head), LaggedStart(*[FadeIn(r, shift=RIGHT * 0.2) for r in card.rows], lag_ratio=0.3), run_time=6.0)
        self.clear_scene()

    def problems(self):
        ps = problem_set(PROBLEMS, font_size=20)
        with self.voiceover(
            "Six problems, with full solutions in the README. <bookmark mark='a'/> Stein's lemma and SURE; why James–Stein's "
            "shrinkage estimates the empirical Bayes factor; the BLUP of a random intercept; REML's n minus one; the boundary "
            "mixture and its cut-off; and Mundlak's equivalence with fixed effects. Pause here if you want to try them."
        ) as vo:
            self.play(FadeIn(ps.head))
            vo.wait_until("a")
            self.play(LaggedStart(*[FadeIn(r, shift=UP * 0.1) for r in ps.rows], lag_ratio=0.3), run_time=4.0)
        self.wait(4.0)
        self.clear_scene()

    def references(self):
        card = reference_card(
            [r"B. Efron, \emph{Large-Scale Inference} (2010)",
             r"A. Gelman \& J. Hill, \emph{Data Analysis Using Regression and Multilevel/Hierarchical Models} (2007)",
             r"J. Pinheiro \& D. Bates, \emph{Mixed-Effects Models in S and S-PLUS} (2000)",
             r"J. N. K. Rao \& I. Molina, \emph{Small Area Estimation} (2nd ed., 2015)"],
            [r"C. Stein (1956); \ W. James \& C. Stein (1961); \ H. Robbins (1956); \ B. Efron \& C. Morris (1973, 1975)",
             r"C. Henderson (1950); \ H. Patterson \& R. Thompson (1971); \ N. Laird \& J. Ware (1982); \ S. Self \& K.-Y. Liang (1987)",
             r"Y. Mundlak (1978); \ J. Hausman (1978); \ N. Breslow \& D. Clayton (1993); \ R. Fay \& R. Herriot (1979)",
             r"R. DerSimonian \& N. Laird (1986); \ J. Hartung \& G. Knapp (2001); \ G. Rasch (1960); \ B. Efron (2011)"])
        with self.voiceover(
            "The books this part follows: Efron's Large-Scale Inference, Gelman and Hill's multilevel models, Pinheiro and "
            "Bates on mixed-effects models, and Rao and Molina on small areas; with the papers from Stein to Efron's "
            "Tweedie's formula."
        ):
            self.play(FadeIn(card))
        self.wait(2.0)
        self.clear_scene()

    def transcript(self):
        tr = transcript_card(done=25, current=None)
        nxt = VGroup(label(r"Part 26", font_size=30, color=GREY_B), label(r"Bayesian Data Analysis", font_size=48),
                     label(r"hierarchies, \ priors, \ Bayes factors and model checking", font_size=28, color=GREY_A))
        nxt.arrange(DOWN, buff=0.25)
        tr.to_edge(UP, buff=0.8)
        nxt.next_to(tr, DOWN, buff=1.0)
        with self.voiceover(
            "Twenty-five parts of sixty-five. <bookmark mark='a'/> Many related estimates are now made together, each "
            "borrowing strength from the rest. <bookmark mark='b'/> But the shrinkage target and its variance were "
            "estimated, then treated as known. In 1981 Donald Rubin analysed coaching programmes in eight schools, and "
            "treated the variance itself as uncertain, with a prior. Part 26: Bayesian data analysis."
        ) as vo:
            self.play(FadeIn(tr))
            self.play(*[tr.cells[i].animate.set_fill(S.ACCENT, opacity=0.9) for i in range(25)])
            vo.wait_until("b")
            self.play(FadeIn(nxt, shift=UP * 0.2))
        self.wait(1.5)
        self.clear_scene()
