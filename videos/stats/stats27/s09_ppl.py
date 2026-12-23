from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B

from videos.stats.stats27.common import *  # noqa: F403

CODE = r"""from explainer.stats.kit import ppl as P

def eight_schools(p):
    theta = p["mu"] + p["tau"] * p["z"]
    return (P.normal_lpdf(p["mu"], 0, 5)
            + P.halfcauchy_lpdf(p["tau"], 5)
            + P.normal_lpdf(p["z"], 0, 1)
            + P.normal_lpdf(y, theta, sigma))

m = P.Model({"mu": (1, "real"), "tau": (1, "positive"),
             "z": (8, "real")}, eight_schools)
fit = P.sample(m, chains=4, iters=1000, warmup=1000)"""


class PPL(StatsScene):
    def construct(self):
        self.card()
        self.ask("A probabilistic programming language needs you to write...",
                 ["the model, as code", "the posterior's formula", "the sampler's tuning"], 0,
                 say="Statkit now has a small probabilistic programming language, like Stan or PyMC. What do you "
                     "have to write?",
                 reveal="Only the model, as code: priors and likelihood. Transforms, gradients, NUTS and its warmup "
                        "do the rest.")
        self.parts()
        self.code()
        self.transforms()
        self.autodiff()
        self.checks()
        self.debugging()
        self.real()
        self.answer()

    def card(self):
        self.chapter(8, r"Built: \ a probabilistic programming language", r"Write the model; \ get the posterior", lit=(2017,), part=PART, said="Chapter eight. Built: a probabilistic programming language.")

    def parts(self):
        with self.voiceover(
            "<bookmark mark='a'/> Everything so far assembles into a probabilistic programming language, the design "
            "of Stan and PyMC, and statkit now has a small one. A model is just a function returning the log density."
            " <bookmark mark='b'/> Its gradient comes from the reverse-mode automatic differentiation that AI, "
            "Built's fourth part wrote: no derivative is ever worked out by hand. <bookmark mark='c'/> Parameters "
            "with constraints, like a positive standard deviation, are transformed to the whole real line, and the "
            "transform's Jacobian is added to the log density. <bookmark mark='d'/> NUTS with a simplified "
            "Stan-inspired warmup runs on the transformed space, with several chains run sequentially here, <bookmark"
            " mark='e'/> and the output supports R-hat, effective sample sizes and divergence checks."
        ) as vo:
            B.storyboard(self, vo, "bcde", [
                B.Panel(B.pair(B.pic("code_page"), B.say_(r"$\log p(\theta)$", "#5AC8FA"), h=2.6, w=3.6, buff=0.7), r"a model is just a function"),
                B.Panel(B.pair(B.say_(r"$\nabla$", "#FF7A7A"), D.gear(), h=2.6, w=3.6, buff=0.7), r"the slopes, worked out for you"),
                B.Panel(B.pair(B.say_(r"$\sigma > 0$", "#4CD98A"), B.say_(r"$\to$", "#4CD98A"), B.say_(r"$\log \sigma$", "#4CD98A"), h=2.2, w=3.0, buff=0.6), r"stretch the walls away"),
                B.Panel(B.pair(B.pic("random_walk"), B.pic("random_walk"), B.pic("random_walk"), h=2.2, w=3.0, buff=0.6), r"several walkers explore"),
                B.Panel(B.pair(B.say_(r"$\hat R$", "#FF9F43"), B.pic("shield_check"), h=2.6, w=3.6, buff=0.7), r"and check that they agree"),
            ])
        self.clear_scene()

    def code(self):
        code = Code(code_string=CODE, language="python", background="rectangle", formatter_style="monokai",
                    add_line_numbers=False, paragraph_config={"font_size": 22})
        code.scale_to_fit_width(min(code.width, 10.5)).move_to([0, 0.3, 0])
        foot = label(r"the eight schools, \ non-centred, \ in twelve lines", font_size=24, color=GREY_A).to_edge(DOWN, buff=0.5)
        with self.voiceover(
            "<bookmark mark='a'/> This is the whole of chapter seven's non-centred eight schools model in statkit. The "
            "function adds up the log densities of the priors and the likelihood, written exactly as the model is written on "
            "paper. <bookmark mark='b'/> The model declares each parameter's size and support: tau is positive, so the "
            "sampler works with its logarithm. <bookmark mark='c'/> One call samples four chains with adaptation."
        ) as vo:
            vo.wait_until("a")
            self.play(FadeIn(code, shift=UP * 0.2))
            vo.wait_until("b")
            self.play(Indicate(code, scale_factor=1.02))
            vo.wait_until("c")
            self.play(FadeIn(foot))
        self.wait(1.0)
        self.clear_scene()

    def transforms(self):
        rows = [
            cmath(r"\tau > 0", r":", r"\tau = e^u, \ \ \log|d\tau/du| = u", font_size=30),
            cmath(r"0 < p < 1", r":", r"p = \tfrac{1}{1 + e^{-u}}, \ \ \log|dp/du| = \log p + \log(1 - p)", font_size=28),
            cmath(r"\log \pi(u)", r"=", r"\log \pi(\tau(u)) + \log|d\tau/du|", font_size=30),
            cmath(r"\text{forget the Jacobian}", r":", r"\text{a different prior, \ silently}", font_size=30),
        ]
        rows[2][2].set_color(SAMPLER)
        whys = [why(r"positive"), why(r"a probability"), why(r"change of variables"), why(r"the commonest home-made bug")]
        with self.voiceover(
            "<bookmark mark='a'/> The transforms deserve a moment. A positive parameter becomes the exponential of an"
            " unconstrained u, <bookmark mark='b'/> a probability the logistic of one. <bookmark mark='c'/> The "
            "sampler works with u, so the log density must include the log of the transform's derivative, the "
            "change-of-variables rule. <bookmark mark='d'/> Forget it, and you have silently changed the prior; it is"
            " a common sampler bug. Part 26's simulation-based calibration can detect many such errors, though a "
            "passing check is not proof of correctness."
        ) as vo:
            intro = label('Constrained coordinates require the change-of-variables Jacobian', font_size=36).move_to([0, 3.3, 0])
            if intro.width > 12.5: intro.width = 12.5
            self.play(FadeIn(intro))
            step = ladder(self, rows, whys, keep=4, top=2.6, x=-0.9, buff=0.85, edge=6.9)
            for k, m_ in enumerate("abcd"):
                vo.wait_until(m_)
                step(k, transform=False)
        self.clear_scene()

    def checks(self):
        d = load("ppl")
        hdr = [r"\textbf{quantity}", r"\textbf{exact}", r"\textbf{statkit NUTS}", r"\textbf{MC SE}"]
        body = [[r[0], f"{r[1]:.4f}", f"{r[2]:.4f}", (f"{r[3]:.4f}" if r[3] is not None else r"")] for r in d["rows"]]
        tb = table_rows([hdr] + body, font_size=24, col_buff=0.7, row_buff=0.28, colors=[GREY_A] + [None] * 6)
        for r in tb[1:]:
            r[1].set_color(EXACTC)
            r[2].set_color(HIT)
        tb.move_to([0, 0.6, 0])
        foot = label(r"numerical comparisons; \ MC SE shown for two means; \ independent tests use explicit tolerances",
                     font_size=22, color=GREY_A).move_to([0, -2.6, 0])
        with self.voiceover(
            "<bookmark mark='a'/> A sampler must be checked against answers known in closed form. A normal mean, a "
            "proportion with its logistic transform, a Poisson rate with its log transform, and the eight schools "
            "against a numerical grid using this chapter's proper priors. <bookmark mark='b'/> The displayed "
            "comparisons are numerical smoke checks; Monte Carlo standard errors are shown for the first and third "
            "means. The test suite independently checks several conjugate posteriors, gradients and diagnostics, with"
            " explicit tolerances."
        ) as vo:
            vo.wait_until("a")
            self.play(FadeIn(tb[0]), LaggedStart(*[FadeIn(r) for r in tb[1:]], lag_ratio=0.3), run_time=3.0)
            vo.wait_until("b")
            self.play(FadeIn(foot))
        self.wait(1.0)
        self.clear_scene()

    def real(self):
        with self.voiceover(
            "<bookmark mark='a'/> The real systems: Stan, with its own modelling language compiled to C++, is the standard. "
            "<bookmark mark='b'/> PyMC, NumPyro and Turing bring the same ideas to Python and Julia. <bookmark mark='c'/> BUGS "
            "and JAGS were the Gibbs-sampling generation before them. <bookmark mark='d'/> Statkit's is about seven hundred lines, slow "
            "and readable: meant for understanding what the real ones do."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.pair(D.laptop(2.4), D.trophy(2.0), h=2.6, w=3.6, buff=0.7), r"Stan: the standard"),
                B.Panel(B.pair(B.pic("code_page"), B.pic("code_page"), B.pic("code_page"), h=2.2, w=3.0, buff=0.6), r"the same ideas, other languages"),
                B.Panel(B.pair(B.pic("hourglass"), B.pic("code_page"), h=2.6, w=3.6, buff=0.7), r"and the generation before"),
                B.Panel(B.row(B.named(B.pair(B.say_(r"700", "#B79CFF")), r"lines", size=40), B.pic("light_bulb"), buff=0.9), r"ours is small, to be understood"),
            ])
        self.clear_scene()

    def debugging(self):
        with self.voiceover(
            "<bookmark mark='a'/> When building or using such a system, a checklist. Simulate fake data from the model, fit "
            "it, and see whether the parameters come back. <bookmark mark='b'/> Check gradients against finite differences, "
            "as statkit's tests do. <bookmark mark='c'/> Compare with an exact answer on a simplified case. "
            "<bookmark mark='d'/> Run simulation-based calibration. <bookmark mark='e'/> And read every warning the sampler "
            "gives."
        ) as vo:
            B.storyboard(self, vo, "abcde", [
                B.Panel(B.pair(B.pic("mask"), D.magnifier(), h=2.6, w=3.6, buff=0.7), r"plant a truth; does it come back?"),
                B.Panel(B.pair(B.pic("ruler"), D.calculator(1.8), h=2.6, w=3.6, buff=0.7), r"check every slope"),
                B.Panel(B.pair(B.say_(r"$2 + 2 = 4$", "#4CD98A"), B.pic("shield_check"), h=2.6, w=3.6, buff=0.7), r"check a case you know"),
                B.Panel(B.pair(B.pic("repeat"), B.pic("hist"), h=2.6, w=3.6, buff=0.7), r"test it over and over"),
                B.Panel(B.pair(B.pic("bell_ring"), B.pic("eye"), h=2.6, w=3.6, buff=0.7), r"and read the warnings"),
            ])
        self.clear_scene()

    def autodiff(self):
        rows = [
            cmath(r"\text{forward pass}", r":", r"\text{compute } \log\pi, \ \text{recording every operation}", font_size=30),
            cmath(r"\text{backward pass}", r":", r"\bar v_i = \textstyle\sum_{j: \, i \to j} \bar v_j\, \partial v_j/\partial v_i", font_size=30),
            cmath(r"\text{cost}", r":", r"\text{a small multiple of one evaluation, \ any } d", font_size=30),
            cmath(r"\text{so}", r":", r"\text{gradients are cheap: \ HMC scales}", font_size=30),
        ]
        rows[2][-1].set_color(HIT)
        whys = [why(r"the computation graph"), why(r"the chain rule, \ run backwards"), why(r"Baur \& Strassen (1983)"),
                why(r"AI, \ Built Part 4")]
        with self.voiceover(
            "<bookmark mark='a'/> Why gradients are affordable. The forward pass computes the log density and records each "
            "operation in a graph. <bookmark mark='b'/> The backward pass runs the chain rule from the output back to every "
            "input, accumulating each parameter's derivative. <bookmark mark='c'/> Its cost is a small constant multiple of "
            "one evaluation of the density, however many parameters there are. <bookmark mark='d'/> That single fact is why "
            "gradient-based samplers scale to thousands of dimensions, and why the same machinery trains neural networks."
        ) as vo:
            intro = label('Reverse mode computes all gradients through the same graph', font_size=36).move_to([0, 3.3, 0])
            if intro.width > 12.5: intro.width = 12.5
            self.play(FadeIn(intro))
            step = ladder(self, rows, whys, keep=4, top=2.6, x=-0.9, buff=0.85, edge=6.9)
            for k, m_ in enumerate("abcd"):
                vo.wait_until(m_)
                step(k, transform=False)
        self.clear_scene()
