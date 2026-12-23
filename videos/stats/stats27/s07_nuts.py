from __future__ import annotations

import numpy as np

from explainer.boards import board_section
from videos.stats.stats27.common import *  # noqa: F403


class NUTS(StatsScene):
    def construct(self):
        self.card()
        self.ask("NUTS chooses the trajectory's length by...",
                 ["a fixed number of steps", "stopping when the path turns back", "a random draw"], 1,
                 say="The No-U-Turn Sampler removes a tuning parameter. How does it choose how long each trajectory "
                     "runs?",
                 reveal="It stops when the path starts to turn back on itself, building the trajectory both ways in "
                        "doubling steps so the balance is kept.")
        self.uturn()
        self.trajectory()
        self.adaptation()
        self.depths()
        self.divergences()
        self.discrete()
        self.answer()

    def card(self):
        self.chapter(6, r"NUTS", r"Stop when the path turns back", lit=(2014,), part=PART, said="Chapter six. The No-U-Turn Sampler.")

    def uturn(self):
        board_section(self, [
            ("swap steps", r"grow the path both ways: \ 1, 2, 4, 8"),
            ("swap stop_sign", r"stop when it starts to turn back"),
            ("dice random_walk", r"then pick a point along it"),
            ("compass contour", r"the ground decides how far"),
        ], narration=(
            "<bookmark mark='a'/> Matthew Hoffman and Andrew Gelman's No-U-Turn Sampler removes the number of steps. "
            "From the current point it builds a trajectory both forwards and backwards in time, doubling its length "
            "each round: one step, two, four, eight. <bookmark mark='b'/> It stops when the path starts to turn back "
            "on itself, when either end's momentum points back towards the other end. <bookmark mark='c'/> The next "
            "point is then drawn from the trajectory in a way that keeps detailed balance, the subtle part of the "
            "algorithm. <bookmark mark='d'/> The path length responds to local geometry, with a maximum-depth "
            "safeguard. A U-turn is a stopping rule, not proof that an iteration did all the exploration needed."))

    def trajectory(self):
        d = load("nuts")
        rho = d["rho"]
        A = axes([-3, 3], [-3, 3], x_length=5.0, y_length=5.0, xlabel=r"$x_1$", ylabel=r"$x_2$", xticks=[-2, 0, 2], yticks=[-2, 0, 2],
                 center=[-3.0, 0.1, 0])
        ax = A.ax
        L = Landscape(ax, lambda X, Y: np.exp(-0.5 * (X ** 2 - 2 * rho * X * Y + Y ** 2) / (1 - rho ** 2)), (-3, 3), (-3, 3),
                      levels=[0.6, 0.3, 0.1, 0.02], color=EXACTC, stroke_width=1.5)
        groups = []
        cols = [PATH, SAMPLER, HIT]
        for k, t in enumerate(d["trajs"]):
            pts = np.asarray(t["path"])
            dots = VGroup(*[Dot(ax.c2p(*p), radius=0.045, color=cols[k]) for p in pts])
            line = polyline(ax, pts[:, 0], pts[:, 1], cols[k], 1.8, 0.8)
            end = Dot(ax.c2p(*t["end"]), radius=0.1, color=cols[k]).set_stroke(WHITE, 2)
            groups.append((line, dots, end, t))
        rows = fit_rows(VGroup(
            label(rf"a normal with correlation {rho}", font_size=22, color=EXACTC),
            label(rf"iteration 1: \ depth {d['trajs'][0]['depth']}, \ {d['trajs'][0]['n']} leapfrog steps", font_size=22, color=cols[0]),
            label(rf"iteration 2: \ depth {d['trajs'][1]['depth']}, \ {d['trajs'][1]['n']} steps", font_size=22, color=cols[1]),
            label(rf"iteration 3: \ depth {d['trajs'][2]['depth']}, \ {d['trajs'][2]['n']} steps", font_size=22, color=cols[2]),
            label(r"ringed: \ the point chosen", font_size=22, color=GREY_A),
        ), 5.6, 0.42, [3.6, 0.1, 0])
        with self.voiceover(
            "<bookmark mark='a'/> Three NUTS iterations on a correlated normal. <bookmark mark='b'/> The first builds a "
            "trajectory of seven leapfrog steps, both ways from the start, until it has swept along the valley and begun to "
            "turn. <bookmark mark='c'/> The second, starting from the chosen point, needs fifteen, <bookmark mark='d'/> the "
            "third seven again. <bookmark mark='e'/> The ringed dots are the points chosen: each far from where its "
            "iteration began."
        ) as vo:
            self.play(FadeIn(A), FadeIn(L.levels))
            vo.wait_until("a")
            self.play(FadeIn(rows[0]))
            for k, m_ in enumerate("bcd"):
                vo.wait_until(m_)
                line, dots, end, t = groups[k]
                self.play(Create(line), LaggedStart(*[FadeIn(x) for x in dots], lag_ratio=0.05), FadeIn(rows[k + 1]), run_time=1.6)
                self.play(FadeIn(end, scale=1.5))
            vo.wait_until("e")
            self.play(FadeIn(rows[4]))
        self.clear_scene()

    def adaptation(self):
        rows = [
            cmath(r"\epsilon", r":", r"\text{dual averaging to a target acceptance, \ 0.8}", font_size=30),
            cmath(r"M^{-1}", r":", r"\text{the variance of the draws, \ in doubling windows}", font_size=30),
            cmath(r"\text{warmup}", r":", r"\text{initial buffer, \ expanding windows, \ final step-size buffer}", font_size=28),
            cmath(r"\text{after warmup}", r":", r"\text{freeze them: \ a valid Markov chain}", font_size=30),
        ]
        rows[1][2].set_color(SAMPLER)
        whys = [why(r"Nesterov's dual averaging, \ adapted"), why(r"the posterior's scales"),
                why(r"simplified Stan-inspired schedule"), why(r"ongoing adaptation needs additional conditions")]
        with self.voiceover(
            "<bookmark mark='a'/> The step size and mass matrix are learned during warmup. The step size by dual "
            "averaging, an optimization method that adjusts it until the average acceptance probability is point "
            "eight. <bookmark mark='b'/> The inverse mass matrix is estimated from draw variances in expanding "
            "windows. <bookmark mark='c'/> Statkit uses a simplified schedule inspired by Stan, with initial and "
            "terminal buffers proportional to warmup length; it is not Stan's exact production implementation. "
            "<bookmark mark='d'/> Then both are frozen for ordinary Markov-chain sampling. Continuing adaptation "
            "requires additional adaptive-MCMC conditions; it is not automatically invalid. Warmup draws are "
            "discarded."
        ) as vo:
            intro = label('Adapt step size and inverse mass during warmup', font_size=36).move_to([0, 3.3, 0])
            if intro.width > 12.5: intro.width = 12.5
            self.play(FadeIn(intro))
            step = ladder(self, rows, whys, keep=4, top=2.6, x=-0.9, buff=0.85, edge=6.9)
            for k, m_ in enumerate("abcd"):
                vo.wait_until(m_)
                step(k, transform=False)
        self.clear_scene()

    def depths(self):
        d = load("nuts")
        counts = np.asarray(d["depth_counts"], float)
        A = axes([0.4, 7.6], [0, float(counts.max()) * 1.15], x_length=7.2, y_length=4.2, xlabel=r"tree depth",
                 ylabel=r"iterations", xticks=list(range(1, 8)), yticks=[], center=[-2.0, 0.3, 0])
        ax = A.ax
        bars = bars_at(ax, list(range(1, 8)), counts[1:8], 0.7, SAMPLER, 0.85)
        rows = fit_rows(VGroup(
            label(r"eight schools, \ non-centred; \ $\delta=0.9$, \ 4 chains $\times$ 1,000", font_size=22),
            label(rf"mostly depth 3: \ 7 leapfrog steps; \ mean {d['mean_leapfrog']:.1f}", font_size=22, color=SAMPLER),
            label(rf"adapted step {d['eps_final']:.2f}", font_size=22, color=GREY_A),
            label(rf"$\hat R(\log\tau) = {d['rhat_tau']:.3f}$; \ ESS {d['ess_tau']:,.0f}; \ {d['divergent']} divergences", font_size=22, color=HIT),
        ), 4.3, 0.42, [4.5, 0.3, 0])
        with self.voiceover(
            "<bookmark mark='a'/> On the eight schools, written in the non-centred form chapter seven explains, four "
            "chains of a thousand. <bookmark mark='b'/> Most iterations need a tree of depth three, seven leapfrog "
            "steps, about eight on average. <bookmark mark='c'/> The caption reports the average adapted step size of"
            " these four chains. <bookmark mark='d'/> R-hat for log tau is one point oo two, the effective sample "
            "size about eighteen hundred, and there are no divergences: a clean run."
        ) as vo:
            self.add(schools_tag())
            self.play(FadeIn(A))
            vo.wait_until("a")
            self.play(FadeIn(rows[0]))
            vo.wait_until("b")
            self.play(LaggedStart(*[GrowFromEdge(b, DOWN) for b in bars], lag_ratio=0.1), FadeIn(rows[1]))
            vo.wait_until("c")
            self.play(FadeIn(rows[2]))
            vo.wait_until("d")
            self.play(FadeIn(rows[3]))
        self.clear_scene()

    def divergences(self):
        board_section(self, [
            ("explosion gauge_face", r"it reports its own failures"),
            ("contour spike", r"where the ground bends too sharply"),
            ("!maze random_walk", r"places it cannot enter"),
            ("swap compass", r"change the coordinates"),
        ], narration=(
            "<bookmark mark='a'/> HMC has one more gift: it reports its own failures. If the energy along a "
            "trajectory suddenly explodes, the trajectory has diverged. <bookmark mark='b'/> That happens where the "
            "posterior's curvature changes faster than the step size can follow, in a narrow neck or a sharp ridge. "
            "<bookmark mark='c'/> The sampler then can't enter that region properly, and finite-run estimates may be "
            "biased, sometimes without another obvious warning. <bookmark mark='d'/> So a divergence is never to be "
            "ignored. Usually the fix is to change the parametrization, as the next chapter shows."))

    def discrete(self):
        board_section(self, [
            ("contour logistic", r"it needs slopes to follow"),
            ("two_humps ?", r"which bump did it come from? \ no slope there"),
            ("calculator two_humps", r"so add up every possibility"),
            ("dice puzzle", r"and draw the labels afterwards"),
        ], narration=(
            "<bookmark mark='a'/> One limitation of all gradient-based samplers: standard HMC needs differentiable "
            "continuous coordinates in the region it explores, often after transforming constrained parameters. "
            "<bookmark mark='b'/> Discrete unknowns, like which component of a mixture each observation came from, or"
            " the time of a change point, have no gradient. <bookmark mark='c'/> The standard remedy is to sum them "
            "out of the likelihood, which for a mixture gives the familiar weighted sum of densities. <bookmark "
            "mark='d'/> Their posterior can then be recovered afterwards, one draw at a time."))
