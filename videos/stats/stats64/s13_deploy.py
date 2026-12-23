from __future__ import annotations


from explainer.boards import board_section
from videos.stats.stats64.common import *  # noqa: F403


class Deployment(LectureMixin, StatsScene):
    def construct(self):
        self.card_voiceover("Chapter twelve. Causal questions about deployed AI systems.", 12,
                            r"Causal questions about deployments", r"When users share a world")
        self.ask("Teams share a market. Randomizing individual users to the assistant can...",
                 ["estimate the market-wide effect", "be biased by spillovers"], 1,
                 say="A causal question about deployment: does giving workers an AI assistant change their "
                     "earnings, when they compete in one market? What can randomizing individual users do?",
                 reveal="Be biased by spillovers: treated users take business from controls, so the difference "
                        "overstates the effect of giving it to everyone. Randomize whole markets.")
        self.questions()
        self.market()
        self.chart()
        self.designs()
        self.longterm()
        self.observational()
        self.answer()

    def questions(self):
        board_section(self, [
            ("clipboard ? world", r"out of the lab"),
            ("code_page growth_line ?", r"does it make people faster, \ or better?"),
            ("dice p10/5", r"that takes an experiment"),
            ("hubs hourglass", r"people interact, \ and it takes time"),
        ], narration=(
            "<bookmark mark='a'/> Benchmarks measure a model in isolation. The questions people care about are causal. "
            "<bookmark mark='b'/> Does deploying the assistant make programmers more productive? Do students who use it "
            "learn more, or less? Does a new recommender increase sales, or move them from one seller to another? <bookmark "
            "mark='c'/> These are Part thirty-five's potential outcomes, and randomized experiments answer them, when they "
            "are run. <bookmark mark='d'/> Two complications from Part sixty-two come with them: users interact, and the "
            "outcomes that matter take a long time to observe."))

    def market(self):
        d = load("market")
        self.lad_voiceover(
            f"<bookmark mark='a'/> Interference in a marketplace, simulated. <bookmark mark='b'/> {d['n']:,} buyers and "
            f"{d['supply']:,} items. Each buyer wants an item with probability {d['base']}; a new recommender raises that by "
            f"half. <bookmark mark='c'/> When more buyers want items than there are items, the items go to wanting buyers "
            f"by weighted random sampling, proportional to their treatment-specific demand weights. Supply binds: the recommender cannot create items, only decide who gets them. <bookmark mark='d'/> "
            f"Run an ordinary A/B test, half the buyers treated, and compare purchase rates.",
            [(r"\text{buyers}", r":", rf"{d['n']:,}, \ \text{{want w.p. }} {d['base']}".replace(",", "{,}", 1), 40),
             (r"\text{treatment}", r":", rf"\times (1 + {d['lift']}) \ \text{{demand}}", 40),
             (r"\text{supply}", r":", rf"{d['supply']:,} \ \text{{items, \ shared}}".replace(",", "{,}"), 40),
             (r"\text{A/B test}", r":", r"\text{half the buyers treated}", 40)],
            [r"a two-sided market", r"a stronger nudge", r"a binding constraint", r"the usual design"],
            colors=[(2, NAIVEC)])

    def chart(self):
        d = load("market")
        vals = [(d["naive"], d["naive_sd"], NAIVEC, r"A/B test,", r"buyers randomized"),
                (d["global"], d["global_sd"], WHITE, r"the global effect:", r"everyone vs no one"),
                (d["markets"], d["markets_sd"], HONC, rf"{d['n_markets']} markets", r"randomized whole")]
        A = axes([-0.6, 2.6], [0, 0.26], x_length=6.4, y_length=4.2, xlabel=r"", ylabel=r"mean effect; bars $\pm1.96$ experiment SD",
                 xticks=None, yticks=[0, 0.05, 0.1, 0.15, 0.2, 0.25], center=[-2.8, 0.3, 0])
        ax = A.ax
        bars = VGroup()
        for k, (v, s, c, n1, n2) in enumerate(vals):
            b = Rectangle(width=0.8, height=ax.c2p(0, v)[1] - ax.c2p(0, 0)[1], stroke_width=0, fill_color=c, fill_opacity=0.85)
            b.move_to(ax.c2p(k, 0), aligned_edge=DOWN)
            err = Line(ax.c2p(k, v - 1.96 * s), ax.c2p(k, v + 1.96 * s), color=GREY_A, stroke_width=3)
            nm = VGroup(label(n1, font_size=20, color=c), label(n2, font_size=20, color=c)).arrange(DOWN, buff=0.06)
            bars.add(VGroup(b, err, label(rf"{v:.3f}", font_size=22, color=c).next_to(ax.c2p(k, v + 1.96 * s), UP, buff=0.08), nm.next_to(ax.c2p(k, 0), DOWN, buff=0.15)))
        side = side_groups([
            [(rf"red: \ the A/B test says {d['naive']:.3f}", NAIVEC), (r"treated buyers take control buyers' items", NAIVEC)],
            [(rf"white: \ the real effect, \ {d['global']:.3f}", WHITE), (r"supply caps it", WHITE)],
            [(rf"green: \ market-level randomization", HONC), (rf"{d['markets']:.3f}, \ unbiased", HONC)],
        ], pos=(3.5, 0.3, 0))
        with self.voiceover(
            f"<bookmark mark='a'/> Over three hundred simulated tests, the A/B comparison says the recommender raises purchases by {100 * d['naive']:.1f} points. But treated buyers win items that control buyers would otherwise have bought: the control group is harmed by the treatment group, a spillover. <bookmark mark='b'/> The effect of switching everyone on, against everyone off, is {100 * d['global']:.1f} points: supply caps it. The A/B test overstated it more than fourfold. <bookmark mark='c'/> Randomize whole markets instead, {d['n_markets']} separate ones, half fully treated, and the estimate is {100 * d['markets']:.1f} points, targeting the same global intervention contrast because each of the twenty independent markets has the same buyer count and supply as the original market. The bars show plus or minus 1.96 repeated-experiment standard deviations, not confidence intervals for the Monte Carlo means. Twenty markets here involve eighty thousand buyers, compared with four thousand in the single-market A/B experiment, so their precision is not a fixed-budget design comparison. Valid inference would use its own assignment design and market-level variance. Part sixty-two's cluster design, and its price."
        ) as vo:
            self.play(FadeIn(A), FadeIn(seeded_tag()))
            vo.wait_until("a")
            self.play(FadeIn(bars[0]), FadeIn(side[0]))
            vo.wait_until("b")
            self.play(FadeIn(bars[1]), FadeIn(side[1]))
            vo.wait_until("c")
            self.play(FadeIn(bars[2]), FadeIn(side[2]))
        self.wait(1.0)
        self.clear_scene()

    def designs(self):
        board_section(self, [
            ("hubs wrench", r"designs that cope"),
            ("city dice city", r"by city or by school"),
            ("swap clock", r"the whole market, \ on and off"),
            ("cart shop", r"or both sides at once"),
        ], narration=(
            "<bookmark mark='a'/> The designs that handle it. <bookmark mark='b'/> Cluster randomization by market, city or "
            "school, Part thirteen. <bookmark mark='c'/> Switchback experiments, which alternate a whole market between "
            "treatment and control over time, a crossover design, used by ride-hailing and delivery platforms. <bookmark "
            "mark='d'/> And two-sided randomization, of both buyers and sellers, whose combinations let the spillover "
            "itself be estimated, as Ramesh Johari and colleagues analysed in 2022."))

    def longterm(self):
        board_section(self, [
            ("hourglass", r"long-term effects"),
            ("mortarboard ? calendar", r"learning shows only years later"),
            ("growth_line links hourglass", r"a quick signal can stand in, \ if it holds"),
            ("robot_head quill", r"homework up, \ learning flat"),
        ], narration=(
            "<bookmark mark='a'/> Long-term effects create another measurement problem. <bookmark mark='b'/> Whether students learn more may be visible only much later; homework scores and engagement are faster but can change meaning when an assistant is introduced. <bookmark mark='c'/> A surrogate index learned from older data needs conditional-mean comparability across samples and an appropriate surrogacy condition, together with the relevant causal design, overlap and estimation assumptions. A graph with no bypass is not a complete substitute for those conditions. <bookmark mark='d'/> An assistant could raise homework scores by writing the answers while learning stays unchanged. That can invalidate the older conditional outcome mapping. Short-term metric gains alone do not identify long-term benefits."))

    def observational(self):
        board_section(self, [
            ("!dice", r"and with no experiment?"),
            ("p5 ? p5", r"users differ from the rest"),
            ("diff_in_diff", r"a staggered rollout can help"),
            ("clipboard capitol", r"it is policy evaluation, \ as before"),
        ], narration=(
            "<bookmark mark='a'/> And when no experiment was run. <bookmark mark='b'/> People who choose to use an assistant "
            "differ from those who do not, so comparing them is Part thirty-six's confounded comparison. <bookmark "
            "mark='c'/> The staggered rollout of a tool across teams or countries is Part thirty-seven's difference in "
            "differences, with its modern estimators for staggered adoption. <bookmark mark='d'/> The statistics of AI "
            "deployment is the statistics of policy evaluation: the same designs, the same assumptions, stated as clearly."))
