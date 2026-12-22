from __future__ import annotations

from explainer import storyboard as B
from explainer.endscreen import end_screen
from explainer.industry import draw as D
from videos.stats.stats27.common import *  # noqa: F403

PROBLEMS = [
    r"Show that the Metropolis--Hastings kernel satisfies detailed balance with respect to $\pi$.",
    r"Show that the self-normalized importance estimator is consistent, \ and that $\mathrm{ESS} = n$ when $q = \pi$.",
    r"Gibbs for $N_2(0, [[1, \rho], [\rho, 1]])$: \ show $x_1^{(t+1)}$ is AR(1) with coefficient $\rho^2$; \ find its ESS.",
    r"Show that a leapfrog step preserves volume and is reversible (negate $p$, \ step, \ negate again).",
    r"Show that $\log p(y) = \text{ELBO}(q) + \mathrm{KL}(q \,\|\, p(\theta \mid y))$.",
    r"Show that if $\tau = e^u$ and $\tau \sim p$, \ then $u$ has density $p(e^u)\, e^u$.",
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
            (B.pic("billiard"), r"hard disks", PATH),
            (B.pic("weights"), r"a few weights rule", RES),
            (B.pic("random_walk"), r"try a step, keep it?", SAMPLER),
            (B.pic("steps"), r"one at a time", SAMPLER),
            (B.pic("chain_break"), r"chains that disagree", RES),
            (D.rocket(), r"glide, do not stumble", HIT),
            (B.pic("repeat"), r"stop at the U-turn", HIT),
            (B.pic("funnel"), r"open up the funnel", HIT),
            (B.pic("code_page"), r"write the model down", SAMPLER),
            (B.pic("crowd_dots"), r"a cloud of guesses", SAMPLER),
            (B.pic("puzzle"), r"a fast stand-in", VIC),
            (B.pic("bell"), r"a bell at the peak", HIT),
            (B.pair(B.pic("mask"), B.pic("dice")), r"simulate and compare", RES),
            (B.pic("two_paths"), r"two chains, one end", PATH),
        ]
        CUES = ["A random walk", "Importance sampling reweights", "Metropolis–Hastings needs only",
                "Gibbs updates one", "R-hat and effective", "Hamiltonian Monte Carlo", "NUTS stops each",
                "Neal's funnel defeats", "Statkit's probabilistic programming", "Particle filters track",
                "Variational inference can", "Laplace and INLA", "ABC needs only", "And coupling from"]
        head = label(r"Part 27, \ in fourteen pictures", font_size=42).to_edge(UP, buff=0.3)
        with self.voiceover(
            "Part twenty-seven in fourteen lines. <bookmark mark='a'/> A random walk over hard disks integrated what "
            "no grid could. Importance sampling reweights a proposal, and Pareto's k-hat says when not to trust it. "
            "Metropolis–Hastings needs only density ratios, with a quarter-acceptance guideline in a specific smooth "
            "high-dimensional product-target limit. Gibbs updates one coordinate at a time, helped by latent "
            "variables. R-hat and effective sample sizes caught stuck chains. Hamiltonian Monte Carlo follows the "
            "gradient, a hundred and forty times more efficient in a hundred dimensions. NUTS stops each trajectory "
            "at its U-turn and tunes itself. Neal's funnel defeats it until the model is non-centred. Statkit's "
            "probabilistic programming language reproduces exact answers. Particle filters track hidden states, and "
            "tempered SMC found the evidence. Variational inference can scale well but may understate uncertainty. "
            "Laplace and INLA put normals at the mode. ABC needs only a simulator, and lives or dies by its "
            "summaries. And coupling from the past samples exactly."
        ) as vo:
            self.play(FadeIn(head))
            B.mosaic(self, items, cols=5, vo=vo, marks=CUES)
        self.clear_scene()

    def payoffs(self):
        card = payoff_card([
            (r"PSIS-LOO and WAIC", [28]), (r"Bayesian lasso and horseshoe by NUTS", [32]),
            (r"state-space models and Kalman", [38]), (r"Gaussian processes, \ INLA", [39]),
            (r"multiple imputation by MCMC", [41]), (r"Markov chains and mixing times", [44]),
            (r"stochastic approximation", [50]), (r"BvM and posterior contraction", [53]),
        ], font_size=22)
        self.play(FadeIn(card.head))
        with self.voiceover(
            "Where it comes back. <bookmark mark='a'/> Part 28 uses Pareto-smoothed importance sampling for leave-one-out "
            "cross-validation. Part 32 fits sparsity priors with NUTS. Part 38 builds the Kalman filter the particles "
            "matched. Part 39 fits Gaussian processes and spatial models with INLA. Part 41 imputes missing data by MCMC. "
            "Part 44 proves when Markov chains converge and how fast. Part 50 studies stochastic approximation, the theory "
            "behind adaptation. And Part 53 proves Bernstein–von Mises."
        ) as vo:
            vo.wait_until("a")
            self.play(LaggedStart(*[FadeIn(r, shift=RIGHT * 0.2) for r in card.rows], lag_ratio=0.3), run_time=6.0)
        self.clear_scene()

    def problems(self):
        ps = problem_set(PROBLEMS, font_size=20)
        with self.voiceover(
            "Six problems, with full solutions in the README. <bookmark mark='a'/> Detailed balance for Metropolis–Hastings; "
            "consistency of self-normalized importance sampling; the Gibbs sampler on a correlated normal as an "
            "autoregression; why leapfrog preserves volume and reverses; the ELBO identity; and the Jacobian of the log "
            "transform. Pause here if you want to try them."
        ) as vo:
            self.play(FadeIn(ps.head))
            vo.wait_until("a")
            self.play(LaggedStart(*[FadeIn(r, shift=UP * 0.1) for r in ps.rows], lag_ratio=0.3), run_time=4.0)
        self.wait(4.0)
        self.clear_scene()

    def references(self):
        card = reference_card(
            [r"C. Robert \& G. Casella, \emph{Monte Carlo Statistical Methods} (2nd ed., 2004)",
             r"S. Brooks, A. Gelman, G. Jones \& X.-L. Meng (eds.), \emph{Handbook of Markov Chain Monte Carlo} (2011)",
             r"A. Gelman et al., \emph{Bayesian Data Analysis} (3rd ed., 2013), \ Part III",
             r"A. Doucet, N. de Freitas \& N. Gordon (eds.), \emph{Sequential Monte Carlo Methods in Practice} (2001)"],
            [r"N. Metropolis et al.\ (1953); \ W. Hastings (1970); \ S. \& D. Geman (1984); \ A. Gelfand \& A. Smith (1990)",
             r"S. Duane et al.\ (1987); \ R. Neal (2003, 2011); \ M. Hoffman \& A. Gelman (2014); \ A. Vehtari et al.\ (2021, 2024)",
             r"N. Gordon, D. Salmond \& A. Smith (1993); \ M. Jordan et al.\ (1999); \ A. Kucukelbir et al.\ (2017)",
             r"H. Rue, S. Martino \& N. Chopin (2009); \ M. Beaumont et al.\ (2002); \ J. Propp \& D. Wilson (1996)"])
        with self.voiceover(
            "The books this part follows: Robert and Casella's Monte Carlo Statistical Methods, the Handbook of Markov Chain "
            "Monte Carlo, the computational chapters of Bayesian Data Analysis, and Doucet, de Freitas and Gordon on "
            "sequential Monte Carlo; with the papers from Metropolis to Propp and Wilson."
        ):
            self.play(FadeIn(card))
        self.wait(2.0)
        self.clear_scene()

    def transcript(self):
        tr = transcript_card(done=27, current=None)
        nxt = VGroup(label(r"Part 28", font_size=30, color=GREY_B), label(r"Which Model?", font_size=48),
                     label(r"optimism, \ AIC, \ BIC, \ cross-validation, \ LOO and WAIC", font_size=28, color=GREY_A))
        nxt.arrange(DOWN, buff=0.25)
        tr.to_edge(UP, buff=0.8)
        nxt.next_to(tr, DOWN, buff=1.0)
        with self.voiceover(
            "Twenty-seven parts of sixty-five. <bookmark mark='a'/> We now have tools to fit and check many models, "
            "alongside limits from geometry, identifiability and computational cost. <bookmark mark='b'/> Which makes"
            " the next question unavoidable: which model should we believe? In 1983 David Freedman regressed pure "
            "noise on fifty columns of noise, kept the columns that looked significant, refitted, and found a highly "
            "significant regression. Part 28: which model?"
        ) as vo:
            self.play(FadeIn(tr))
            self.play(*[tr.cells[i].animate.set_fill(S.ACCENT, opacity=0.9) for i in range(27)])
            vo.wait_until("b")
            self.play(FadeIn(nxt, shift=UP * 0.2))
        self.wait(1.5)
        self.clear_scene()
