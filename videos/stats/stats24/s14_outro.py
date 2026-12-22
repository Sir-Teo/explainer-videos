from __future__ import annotations

from explainer import storyboard as B
from explainer.endscreen import end_screen
from explainer.industry import draw as D
from videos.stats.stats24.common import *  # noqa: F403

PROBLEMS = [
    r"Write the gamma density in exponential-dispersion form: \ find $\theta$, \ $b(\theta)$, \ $\phi$ and $V(\mu)$.",
    r"Show that one Fisher-scoring step for a GLM is the weighted regression of $z = \eta + (y - \mu)\,d\eta/d\mu$.",
    r"Poisson deviance: \ show $D = 2\sum y_i \log(y_i/\hat\mu_i)$ when the model has an intercept and the log link.",
    r"Show that complete separation makes $\ell(c\,b)$ increase to 0 as $c \to \infty$.",
    r"NB as a mixture: \ $y \mid \lambda \sim$ Poisson$(\lambda)$, \ $\lambda \sim$ Gamma$(k, k/\mu)$: \ derive $E\,y$ and Var $y$.",
    r"Show that the Brier score is proper: \ $E_p (q - y)^2$ is minimized at $q = p$. \ Is $|q - y|$?",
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
            (B.pic("logistic"), r"beetles and poison", PATH),
            (B.pic("puzzle"), r"three parts", MODEL),
            (label(r"$V(\mu)$", font_size=60), r"variance follows the mean", MODEL),
            (B.pic("steps"), r"seven steps to the fit", MODEL),
            (B.pic("ruler"), r"how far off?", PATH),
            (B.pic("bell_ring"), r"a false alarm", RES),
            (B.pic("separator"), r"perfect, so it breaks", RES),
            (D.umbrella(), r"spread, repaired", HIT),
            (D.trophy(), r"the better count model", NBC),
            (B.pic("matrix"), r"zeros mean apart", TEAL),
            (B.pair(B.pic("steps"), B.pic("clipboard")), r"ordered answers", PATH),
            (B.pair(B.pic("repeat"), D.person()), r"the same people again", HIT),
            (B.pair(B.people(8, h=1.0, cols=4), D.person()), r"the crowd, or you", TEAL),
            (B.pic("target"), r"score the honest", MODEL),
        ]
        CUES = ["Bliss's probits fitted", "A generalized linear", "The exponential dispersion", "IRLS is Fisher",
                "The deviance and", "for binary data", "Separation sends coefficients", "In our experiment",
                "The negative binomial beat", "Graphical log-linear", "Proportional odds share",
                "GEE turned fifty-five", "it estimates marginal", "And probability forecasts"]
        head = label(r"Part 24, \ in fourteen pictures", font_size=42).to_edge(UP, buff=0.3)
        with self.voiceover(
            "Part twenty-four in fourteen lines. <bookmark mark='a'/> Bliss's probits fitted the beetles; the "
            "asymmetric complementary log-log fitted them best. A generalized linear model has a family, a linear "
            "predictor and a link. The exponential dispersion family is defined by its canonical parameter, its "
            "cumulant function and its variance function. IRLS is Fisher scoring written as weighted least squares, "
            "seven steps for the beetles. The deviance and quantile residuals judge fit; for binary data the deviance"
            " alone raised false alarms sixty-three percent of the time. Separation sends coefficients to infinity, "
            "and Firth brings them back. In our experiment quasi-Poisson improves coverage and the sandwich reaches "
            "the Board's tolerance; neither has a universal finite-sample guarantee. The negative binomial beat zero "
            "inflation and hurdles for the doctor visits. Graphical log-linear models encode particular independences"
            " through missing interactions; not every hierarchical model is graphical. Proportional odds share one "
            "slope across cut-points, which must be checked. GEE turned fifty-five percent coverage into ninety-five;"
            " it estimates marginal effects, not conditional ones. And probability forecasts are graded by proper "
            "scores, which accuracy is not."
        ) as vo:
            self.play(FadeIn(head))
            B.mosaic(self, items, cols=5, vo=vo, marks=CUES)
        self.clear_scene()

    def payoffs(self):
        card = payoff_card([
            (r"GLMMs: \ the conditional effects", [25]), (r"Bayesian GLMs; \ priors for separation", [26]),
            (r"AIC, \ cross-validation: \ which link?", [28]), (r"robust GLMs", [30]),
            (r"penalized GLMs: \ the lasso for logistic", [32]), (r"propensity scores are GLMs", [36]),
            (r"Cox regression as a Poisson GLM", [40]), (r"scoring rules for conformal and calibration", [34]),
        ], font_size=22)
        with self.voiceover(
            "Where it comes back. <bookmark mark='a'/> Part 25 fits generalized linear mixed models, the conditional "
            "effects of chapter eleven. Part 26 uses suitable proper priors to regularize GLM coefficients under "
            "separation. Part 28 chooses links and terms by AIC and cross-validation. Part 30 makes GLMs robust. Part"
            " 32 penalizes them, the lasso for logistic regression. Part 34 uses proper scores to grade calibrated "
            "predictions. Part 36's propensity scores are fitted GLMs. And Part 40 fits Cox's survival model as a "
            "Poisson GLM."
        ) as vo:
            self.add(card.head)
            vo.wait_until("a")
            self.play(FadeIn(card.head), LaggedStart(*[FadeIn(r, shift=RIGHT * 0.2) for r in card.rows], lag_ratio=0.3), run_time=6.0)
        self.clear_scene()

    def problems(self):
        ps = problem_set(PROBLEMS, font_size=20)
        with self.voiceover(
            "Six problems, with full solutions in the README. <bookmark mark='a'/> The gamma as an exponential "
            "dispersion family; Fisher scoring as weighted least squares; the Poisson deviance with an intercept; why"
            " separation sends the log likelihood towards its unattained supremum of zero; the negative binomial as a"
            " gamma mixture; and whether the Brier and absolute scores are proper. Pause here if you want to try "
            "them."
        ) as vo:
            self.play(FadeIn(ps.head))
            vo.wait_until("a")
            self.play(LaggedStart(*[FadeIn(r, shift=UP * 0.1) for r in ps.rows], lag_ratio=0.3), run_time=4.0)
        self.wait(4.0)
        self.clear_scene()

    def references(self):
        card = reference_card(
            [r"P. McCullagh \& J. Nelder, \emph{Generalized Linear Models} (2nd ed., 1989)",
             r"A. Agresti, \emph{Categorical Data Analysis} (3rd ed., 2013)",
             r"P. Dunn \& G. Smyth, \emph{Generalized Linear Models with Examples in R} (2018)",
             r"A. Dobson \& A. Barnett, \emph{An Introduction to Generalized Linear Models} (4th ed., 2018)"],
            [r"C. Bliss (1935); \ J. Nelder \& R. Wedderburn (1972); \ R. Wedderburn (1974); \ P. McCullagh (1980)",
             r"A. Albert \& J. Anderson (1984); \ D. Firth (1993); \ P. Dunn \& G. Smyth (1996)",
             r"M. Greenwood \& G. U. Yule (1920); \ J. Mullahy (1986); \ D. Lambert (1992)",
             r"K.-Y. Liang \& S. Zeger (1986); \ S. Zeger, K.-Y. Liang \& P. Albert (1988); \ T. Gneiting \& A. Raftery (2007)"])
        with self.voiceover(
            "The books this part follows: McCullagh and Nelder's Generalized Linear Models, Agresti's Categorical Data "
            "Analysis, Dunn and Smyth's GLMs with examples in R, and Dobson and Barnett's introduction; with the papers from "
            "Bliss to Gneiting and Raftery."
        ):
            self.play(FadeIn(card))
        self.wait(2.0)
        self.clear_scene()

    def transcript(self):
        tr = transcript_card(done=24, current=None)
        nxt = VGroup(label(r"Part 25", font_size=30, color=GREY_B), label(r"Borrowing Strength", font_size=48),
                     label(r"shrinkage, \ empirical Bayes and mixed models", font_size=28, color=GREY_A))
        nxt.arrange(DOWN, buff=0.25)
        tr.to_edge(UP, buff=0.8)
        nxt.next_to(tr, DOWN, buff=1.0)
        with self.voiceover(
            "Twenty-four parts of sixty-five. <bookmark mark='a'/> One family of models now covers proportions, counts, "
            "categories and clusters. <bookmark mark='b'/> Next, estimating many related things at once. In 1975 Bradley "
            "Efron and Carl Morris predicted eighteen baseball players' batting averages, and shrinking each towards the "
            "others beat using each player's own record. Part 25: borrowing strength."
        ) as vo:
            self.play(FadeIn(tr))
            self.play(*[tr.cells[i].animate.set_fill(S.ACCENT, opacity=0.9) for i in range(24)])
            vo.wait_until("b")
            self.play(FadeIn(nxt, shift=UP * 0.2))
        self.wait(1.5)
        self.clear_scene()
