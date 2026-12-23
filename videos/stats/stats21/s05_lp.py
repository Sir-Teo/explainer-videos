from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B

import numpy as np

from videos.stats.stats21.common import *  # noqa: F403


class LinearProgramming(StatsScene):
    def construct(self):
        self.card()
        self.ask("Least absolute deviations regression is solved by...",
                 ["a closed formula", "linear programming", "Newton's method"], 1,
                 say="Boscovich fitted lines by least absolute deviations in 1757. How is that problem solved?",
                 reveal="By linear programming: split each residual into positive and negative parts, and the "
                        "absolute values become linear. Quantile regression works the same way.")
        self.boscovich()
        self.arcs()
        self.as_lp()
        self.interior()
        self.check()
        self.engel()
        self.summary()
        self.answer()
        self.checkpoint([("Convex: a local minimum is?", "global"),
                         ("Least absolute deviations is solved by?", "linear programming")],
                        narration="Checkpoint. Convexity and duality.",
                        answers_narration="Global. And linear programming.")

    def card(self):
        self.chapter(4, r"Linear programming", r"Absolute deviations and quantiles", part=PART, said="Chapter four. Linear programming in statistics.")

    def boscovich(self):
        hc = history_card(1757, r"Roger Boscovich, \ Rome",
                          r"is the Earth flattened at the poles, \ as Newton said? \ Five measurements of the length of a degree "
                          r"of meridian, \ from Quito to Lapland, \ a historical absolute-error fit with zero-sum signed errors; \ below: modern unconstrained LAD",
                          color=PATH, width=11.0, font_size=23, pic="world").move_to([0, 1.0, 0])
        rows = fit_rows(VGroup(
            label(r"half a century before least squares (Legendre 1805)", font_size=24),
            label(r"least absolute deviations: \ robust, \ but with no formula", font_size=24, color=RES),
            label(r"its algorithm is a linear program", font_size=24, color=PATH),
        ), 12.0, 0.35, [0, -1.8, 0])
        with self.voiceover(
            "<bookmark mark='a'/> An early statistical optimization problem predates least squares. In 1757 Roger "
            "Boscovich, a Jesuit astronomer in Rome, wanted to know whether the Earth is flattened at the poles, as "
            "Newton predicted. If it is, a degree of latitude is longer near the poles. He had five measurements, "
            "from Quito to Lapland. His method minimized absolute errors with an additional balancing condition that "
            "their signed sum be zero. We will fit a modern unconstrained LAD line to these historical measurements, "
            "a different optimization problem. <bookmark mark='b'/> That was nearly fifty years before Legendre "
            "published least squares. <bookmark mark='c'/> Least absolute deviations resists outliers, but has no "
            "formula. <bookmark mark='d'/> Its solution is a linear program."
        ) as vo:
            vo.wait_until("a")
            self.play(FadeIn(hc, shift=UP * 0.2))
            for k, m_ in enumerate("bcd"):
                vo.wait_until(m_)
                self.play(FadeIn(rows[k], shift=RIGHT * 0.2))
        self.clear_scene()

    def arcs(self):
        d = load("lad")
        s2, arc = np.asarray(d["s2"]), np.asarray(d["arc"])
        A = axes([-0.05, 0.95], [56600, 57500], x_length=7.4, y_length=4.4, xlabel=r"$\sin^2(\text{latitude})$",
                 ylabel=r"toises per degree", xticks=[0, 0.25, 0.5, 0.75], yticks=[56600, 56900, 57200, 57500],
                 center=[-2.0, 0.3, 0], yfmt=lambda v: f"{v:,.0f}".replace(",", "{,}"))
        ax = A.ax
        dots = VGroup(*[Dot(ax.c2p(a, b), radius=0.09, color=PATH) for a, b in zip(s2, arc)])
        names = VGroup(*[label(n, font_size=18, color=GREY_A).next_to(dt, UP if k != 2 else DOWN, buff=0.12) for k, (n, dt) in enumerate(zip(d["names"], dots))])
        ls, lad = d["ls"], d["lad"]
        lsl = Line(ax.c2p(-0.05, ls[0] - 0.05 * ls[1]), ax.c2p(0.95, ls[0] + 0.95 * ls[1]), color=NEWT, stroke_width=3)
        ladl = Line(ax.c2p(-0.05, lad[0] - 0.05 * lad[1]), ax.c2p(0.95, lad[0] + 0.95 * lad[1]), color=RES, stroke_width=3.5)
        rows = fit_rows(VGroup(
            label(r"model: \ arc $= a + b \sin^2(\text{lat})$", font_size=22),
            label(rf"blue: \ least squares, \ $b = {ls[1]:.0f}$", font_size=22, color=NEWT),
            label(rf"red: \ least absolute deviations, \ $b = {lad[1]:.0f}$", font_size=22, color=RES),
            label(r"the LAD line passes through two points: \ Quito and Lapland", font_size=22, color=PATH),
            label(rf"absolute errors: \ {d['lad_sum']:.0f} vs {d['ls_sum']:.0f}", font_size=22),
            label(r"$b > 0$: \ longer degrees toward the poles: \ flattened", font_size=22, color=HIT),
        ), 4.4, 0.36, [4.6, 0.3, 0])
        with self.voiceover(
            "<bookmark mark='a'/> Here are Boscovich's five arcs, in toises per degree, against the squared sine of "
            "the latitude, which makes the theory a straight line. <bookmark mark='b'/> The least-squares line, in "
            "blue, has slope seven hundred and twenty-five. <bookmark mark='c'/> The least-absolute-deviations line, "
            "in red, has slope eight hundred, <bookmark mark='d'/> and it passes exactly through two of the five "
            "points, Quito and Lapland. That's no accident: <bookmark mark='e'/> with full column rank, a basic "
            "optimal LAD solution can interpolate two independent design rows. Not every optimum must do so when "
            "solutions are nonunique. Here its total absolute error, three hundred and twenty-seven, beats least "
            "squares' three hundred and forty-nine. <bookmark mark='f'/> Either way, the degrees lengthen toward the "
            "poles. Newton was right."
        ) as vo:
            self.add(historical_tag(r"Boscovich (1757), \ via Stigler (1986)", corner=DR))
            self.play(FadeIn(A), LaggedStart(*[FadeIn(x, scale=1.5) for x in dots], lag_ratio=0.2), FadeIn(names), FadeIn(rows[0]))
            vo.wait_until("a")
            vo.wait_until("b")
            self.play(Create(lsl), FadeIn(rows[1]))
            vo.wait_until("c")
            self.play(Create(ladl), FadeIn(rows[2]))
            vo.wait_until("d")
            self.play(Indicate(dots[0], color=RES, scale_factor=1.8), Indicate(dots[4], color=RES, scale_factor=1.8), FadeIn(rows[3]))
            vo.wait_until("e")
            self.play(FadeIn(rows[4]))
            vo.wait_until("f")
            self.play(FadeIn(rows[5]))
        self.clear_scene()

    def as_lp(self):
        rows = [
            cmath(r"\min_{b}", r"", r"\textstyle\sum_i |y_i - x_i'b|", font_size=30),
            cmath(r"\text{as an LP}", r":", r"\min_{b, u, v} \textstyle\sum_i (u_i + v_i) \ \ \text{s.t.} \ \ y - Xb = u - v, \ u, v \ge 0", font_size=28),
            cmath(r"\text{vertices}", r":", r"\text{a basic optimum can interpolate }p\text{ independent rows}", font_size=28),
            cmath(r"\text{algorithms}", r":", r"\text{Laplace (1793), \ Edgeworth (1887), \ Barrodale \& Roberts (1973)}", font_size=26),
        ]
        rows[1][2].set_color(PATH)
        whys = [why(r"not differentiable"), why(r"split each residual into its positive and negative parts"),
                why(r"so the simplex method visits fits through points"), why(r"a simplex for LAD; \ interior points today")]
        intro = label('Split positive and negative residuals to obtain a linear program', font_size=36).move_to([0, 3.35, 0])
        if intro.width > 12.5:
            intro.width = 12.5
        with self.voiceover(
            "<bookmark mark='a'/> Why a linear program? The sum of absolute residuals has a kink at every data point,"
            " so ordinary differentiability fails, though subgradients still characterize an optimum. <bookmark "
            "mark='b'/> But split each residual into a positive part u and a negative part v: the problem becomes "
            "minimizing the sum of u plus v, subject to linear equalities and signs, which is linear. <bookmark "
            "mark='c'/> The vertices of this LP are fits passing through p of the data points, which explains why our"
            " modern LAD line hits two observations. Boscovich's original method also imposed a zero-sum residual "
            "constraint. <bookmark mark='d'/> Laplace found an algorithm for the two-parameter case in 1793, "
            "Edgeworth generalized it, and Barrodale and Roberts built a fast simplex method for it in 1973; modern "
            "solvers use both simplex and interior-point methods. Our SciPy HiGHS call can select dual simplex."
        ) as vo:
            self.play(FadeIn(intro))
            step = ladder(self, rows, whys, keep=4, top=2.6, x=-0.4, buff=0.78, edge=6.9)
            for k, m_ in enumerate("abcd"):
                vo.wait_until(m_)
                step(k, transform=False)
        self.clear_scene()

    def interior(self):
        rows = [
            cmath(r"\text{simplex}", r":", r"\text{fast in practice; \ exponential in the worst case}", font_size=28),
            cmath(r"\text{Klee--Minty (1972)}", r":", r"\text{a squashed cube: \ all } 2^n \text{ corners visited}", font_size=28),
            cmath(r"\text{Karmarkar (1984)}", r":", r"\text{interior points: \ polynomial time}", font_size=28),
            cmath(r"\text{quantile regression}", r":", r"\text{Portnoy \& Koenker (1997): \ interior points win for large } n", font_size=26),
        ]
        rows[2][2].set_color(PATH)
        whys = [why(r"it walks the edges"), why(r"a polytope built to fool Dantzig's rule"),
                why(r"cut through the middle, \ following a central path"), why(r"the method in modern software")]
        intro = label('Algorithmic guarantees depend on the optimization method', font_size=36).move_to([0, 3.35, 0])
        if intro.width > 12.5:
            intro.width = 12.5
        with self.voiceover(
            "<bookmark mark='a'/> A curious fact about the simplex method: it's fast on almost every problem anyone "
            "meets, yet it can be exponentially slow. <bookmark mark='b'/> Victor Klee and George Minty built a "
            "squashed cube in 1972 on which Dantzig's rule visits every one of its two to the n corners. <bookmark "
            "mark='c'/> In 1984 Narendra Karmarkar found a method guaranteed to take polynomial time, which travels "
            "through the interior of the polytope instead of along its edges. <bookmark mark='d'/> For large quantile"
            " regressions, Stephen Portnoy and Roger Koenker showed in 1997 that interior-point methods beat the "
            "simplex handily, and interior-point algorithms are important in modern quantile software, alongside "
            "simplex and specialized methods."
        ) as vo:
            self.play(FadeIn(intro))
            step = ladder(self, rows, whys, keep=4, top=2.6, x=-0.4, buff=0.78, edge=6.9)
            for k, m_ in enumerate("abcd"):
                vo.wait_until(m_)
                step(k, transform=False)
        self.clear_scene()

    def check(self):
        A = axes([-2, 2], [0, 1.8], x_length=6.0, y_length=3.6, xlabel=r"residual $r$", ylabel=r"$\rho_\tau(r)$",
                 xticks=[-2, -1, 0, 1, 2], yticks=[0, 1], center=[-2.6, 0.4, 0])
        ax = A.ax
        cols = {0.5: RES, 0.9: PATH, 0.1: NEWT}
        lines = VGroup()
        for tau, c in cols.items():
            lines.add(polyline(ax, [-2, 0, 2], [2 * (1 - tau), 0, 2 * tau], c, 3.5))
        rows = fit_rows(VGroup(
            label(r"$\rho_\tau(r) = r\,(\tau - 1\{r < 0\})$", font_size=26),
            label(r"red: \ $\tau = 0.5$, \ the absolute value (halved)", font_size=22, color=RES),
            label(r"gold: \ $\tau = 0.9$: \ under-predicting costs 9 times more; \ blue: \ $\tau = 0.1$", font_size=22, color=PATH),
            label(r"$\arg\min_\theta \sum_i \rho_\tau(x_i - \theta)$ \ = \ the $\tau$ quantile", font_size=22, color=TRUE),
            label(r"Koenker \& Bassett (1978): \ quantile regression", font_size=22, color=GREY_A),
        ), 5.4, 0.42, [3.6, 0.4, 0])
        with self.voiceover(
            "<bookmark mark='a'/> Tilt the absolute value and you get every quantile. The check function charges tau "
            "times a positive residual and one minus tau times a negative one. <bookmark mark='b'/> At tau one half "
            "it's half the absolute value, and its minimizer is the median. <bookmark mark='c'/> At tau point nine, "
            "under-predicting costs nine times as much as over-predicting, so the minimizer moves up toward the "
            "ninetieth percentile. With finite samples or ties, the fraction strictly below need not be exactly "
            "ninety percent. <bookmark mark='d'/> Minimizing the check loss gives the tau quantile, <bookmark "
            "mark='e'/> and minimizing it over regression lines gives Roger Koenker and Gilbert Bassett's quantile "
            "regression, from 1978, still a linear program."
        ) as vo:
            self.play(FadeIn(A))
            vo.wait_until("a")
            self.play(FadeIn(rows[0]))
            vo.wait_until("b")
            self.play(Create(lines[0]), FadeIn(rows[1]))
            vo.wait_until("c")
            self.play(Create(lines[1]), Create(lines[2]), FadeIn(rows[2]))
            vo.wait_until("d")
            self.play(FadeIn(rows[3]))
            vo.wait_until("e")
            self.play(FadeIn(rows[4]))
        self.clear_scene()

    def engel(self):
        d = load("lad")
        inc, food = np.asarray(d["income"]) / 1000, np.asarray(d["food"]) / 1000
        A = axes([0, 3.2], [0, 2.4], x_length=7.4, y_length=4.6, xlabel=r"household income, \ 1,000 francs",
                 ylabel=r"food spending, \ 1,000 francs", xticks=[0, 1, 2, 3], yticks=[0, 0.5, 1, 1.5, 2], center=[-2.0, 0.2, 0])
        ax = A.ax
        m = (inc < 3.2) & (food < 2)
        dots = VGroup(*[Dot(ax.c2p(a, b), radius=0.04, color=GREY_A, fill_opacity=0.7) for a, b in zip(inc[m], food[m])])
        cols = [NEWT, TEAL, RES, PATH, HIT]
        qls = VGroup()
        for tau, c in zip(d["taus"], cols):
            b = d["qr"][str(tau)]
            qls.add(Line(ax.c2p(0.2, (b[0] + 0.2 * b[1]) / 1000), ax.c2p(3.2, (b[0] + 3.2 * b[1]) / 1000), color=c, stroke_width=3))
        ob = d["ols"]
        oll = DashedLine(ax.c2p(0.2, (ob[0] + 0.2 * ob[1]) / 1000), ax.c2p(3.2, (ob[0] + 3.2 * ob[1]) / 1000), color=WHITE, stroke_width=2)
        sl = [d["qr"][str(t)][1] / 1000 for t in d["taus"]]
        rows = fit_rows(VGroup(
            label(r"Engel (1857): \ 235 Belgian households", font_size=22),
            label(r"lines: \ quantiles 0.1, \ 0.25, \ 0.5, \ 0.75, \ 0.9", font_size=22, color=PATH),
            label(rf"slopes: \ {sl[0]:.2f} to {sl[-1]:.2f} per franc of income", font_size=22),
            label(r"they fan out: \ spread grows with income", font_size=22, color=RES),
            label(r"positive intercepts: \ fitted food share falls as income rises", font_size=22, color=HIT),
            label(r"dashed: \ least squares, \ pulled by the rich", font_size=20, color=GREY_A),
        ), 4.4, 0.4, [4.6, 0.2, 0])
        with self.voiceover(
            "<bookmark mark='a'/> The classic example: Ernst Engel's two hundred and thirty-five Belgian "
            "working-class households of 1857, their income and what they spent on food. <bookmark mark='b'/> Five "
            "quantile regression lines, each a linear program: the tenth, twenty-fifth, fiftieth, seventy-fifth and "
            "ninetieth percentiles of food spending at each income. <bookmark mark='c'/> Their slopes rise from point"
            " four zero to point six nine: <bookmark mark='d'/> the lines fan out, because spending varies more among"
            " richer households, something a single least-squares line hides. <bookmark mark='e'/> These fitted lines"
            " have positive intercepts. Dividing a plus b times income by income gives a over income plus b, which "
            "decreases with income when a is positive. That is the food-share pattern associated with Engel's law; a "
            "slope below one alone would not imply it. <bookmark mark='f'/> The least-squares line, dashed, is pulled"
            " toward the few richest households."
        ) as vo:
            self.add(historical_tag(r"Engel (1857), \ via Koenker \& Bassett", corner=DR))
            self.play(FadeIn(A), LaggedStart(*[FadeIn(x) for x in dots], lag_ratio=0.005), run_time=2.0)
            vo.wait_until("a")
            self.play(FadeIn(rows[0]))
            vo.wait_until("b")
            self.play(LaggedStart(*[Create(q) for q in qls], lag_ratio=0.3), FadeIn(rows[1]), run_time=2.5)
            for k, m_ in enumerate("cde"):
                vo.wait_until(m_)
                self.play(FadeIn(rows[k + 2]))
            vo.wait_until("f")
            self.play(Create(oll), FadeIn(rows[5]))
        self.clear_scene()

    def summary(self):
        with self.voiceover(
            "<bookmark mark='a'/> So least absolute deviations and quantile regression are linear programs, <bookmark"
            " mark='b'/> for which a basic optimum can interpolate p independent rows under full-rank regular "
            "conditions; nonunique optimal fits can behave differently. <bookmark mark='c'/> They resist outliers in "
            "the response, though not in the predictors, which is Part 30's subject. <bookmark mark='d'/> Together, "
            "quantile regressions describe the whole conditional distribution, not just its mean. <bookmark "
            "mark='e'/> Their standard errors involve the density at the quantile, which Part 47's asymptotics will "
            "explain."
        ) as vo:
            B.storyboard(self, vo, "abcde", [
                B.Panel(B.pic("polytope"), r"least absolute errors: a linear program"),
                B.Panel(B.pair(B.pic("straight"), B.pic("pin"), B.pic("pin"), h=2.2, w=3.0, buff=0.6), r"the best line passes through a few points exactly"),
                B.Panel(B.pair(B.pic("outlier"), B.pic("shield_check"), h=2.6, w=3.6, buff=0.7), r"outliers in $y$ hardly move it"),
                B.Panel(B.pic("fan"), r"quantiles: the whole spread, not just the middle"),
                B.Panel(B.pair(B.say_("?", "#FF9F43"), D.book(), h=2.6, w=3.6, buff=0.7), r"and the standard errors: Part 47"),
            ])
        self.clear_scene()
