from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B

from videos.economics.econ53.common import *  # noqa: F403


class Bargaining(VoiceoverScene):
    def construct(self):
        card(self, 12, r"Bargaining", r"How is a surplus split, \ and why do talks drag on?",
             "Chapter twelve. Bargaining.", lit={1950: r"Nash", 1982: r"Rubinstein", 1972: r"Coase"},
             scale=("person", "firm"), horizon=("a day",))
        self.nash()
        self.rubinstein()
        self.coase()

    def nash(self):
        Bg = load("bargain")
        x = np.array(Bg["frontier_x"])
        y = np.array(Bg["frontier_y"])
        ax = plane([0, 1.05], [0, 1.05], center=LEFT * 2.6 + DOWN * 0.3, x_length=5.0, y_length=5.0,
                   xticks=[0, 0.5, 1.0], yticks=[0, 0.5, 1.0], xlabel=r"what Ann gets", ylabel=r"what Bob gets",
                   xfmt=lambda v: f"{v:.1f}", yfmt=lambda v: f"{v:.1f}", font_size=14)
        fr = path(ax, x, y, THEORY, 3.0)
        hyp = path(ax, np.linspace(0.3, 1.0, 50), Bg["nash"]["product"] / np.linspace(0.3, 1.0, 50), GREY_B, 1.6,
                   yr=(0, 1.05))
        nb = dot(ax, Bg["nash"]["x"], Bg["nash"]["y"], SENDER, 0.12)
        axioms = VGroup(
            label(r"Nash's four axioms:", font_size=22, color=E.ACCENT),
            label(r"efficiency: \ nothing left on the table", font_size=19, color=WHITE),
            label(r"symmetry: \ equal players, \ equal shares", font_size=19, color=WHITE),
            label(r"scale: \ units of utility do not matter", font_size=19, color=WHITE),
            flush(r"irrelevant alternatives: \ removing unchosen \\ deals does not change the choice", font_size=19,
                  color=WHITE),
            flush(r"only one rule satisfies all four: \\ maximize the product of the gains", font_size=21,
                  color=SENDER),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.25).to_edge(RIGHT, buff=0.4)
        tag = published_tag(r"Nash, \ Econometrica 18(2) (1950)", corner=DR, font_size=12)
        with self.voiceover(
            "Bargaining is where private information hurts most. Start with the case without it. In 1950 John Nash "
            "asked what any sensible rule for splitting a surplus must satisfy. <bookmark mark='a'/> The curve is "
            "the set of deals that leave nothing on the table. <bookmark mark='b'/> Nash's axioms: efficiency; "
            "symmetry; independence of the units in which utility is measured; and that removing deals nobody "
            "chose should not change the choice. <bookmark mark='c'/> Only one rule satisfies all four: choose the "
            "deal that maximizes the product of the two gains, where the frontier touches the highest of these "
            "hyperbolas. Elegant, but it says nothing about how people actually get there."
        ) as vo:
            self.play(FadeIn(ax), FadeIn(tag))
            vo.wait_until("a")
            self.play(Create(fr), run_time=1.4)
            vo.wait_until("b")
            self.play(LaggedStart(*[FadeIn(r_) for r_ in axioms[:5]], lag_ratio=0.4), run_time=3.0)
            vo.wait_until("c")
            self.play(Create(hyp), FadeIn(nb, scale=1.5), FadeIn(axioms[5]))
        self.clear_scene()

    def rubinstein(self):
        tag = published_tag(r"Rubinstein, \ Econometrica 50(1) (1982)", corner=DR, font_size=16)
        with self.voiceover(
            "Ariel Rubinstein modelled the haggling itself, in 1982. <bookmark mark='a'/> Ann makes an offer; Bob "
            "accepts or makes a counter-offer next round; every round of delay shrinks what is left. "
            "<bookmark mark='b'/> The game has exactly one subgame-perfect equilibrium, and in it the first offer is "
            "accepted at once. The first proposer's share depends only on the two players' patience. "
            "<bookmark mark='c'/> With equal patience it is one over one plus delta: two thirds when the discount is a half, "
            "and approaching one half as the delay between offers shrinks, which is where Nash's rule would put "
            "it. With complete information, there is no delay at all."
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(B.row(D.person(2.4, color=SENDER), B.donut(0.5, SENDER, says=r"\$"), D.person(2.4, color=RECEIVER), buff=0.8), r"Ariel Rubinstein, 1982: the haggling itself", E.ACCENT),
                B.Panel(B.row(*[Circle(radius=x, stroke_width=0, fill_color=GAIN, fill_opacity=0.9) for x in (1.25, 1.0, 0.78, 0.58, 0.42)], buff=0.6), r"offer, counter-offer: each delay shrinks the pie", LOSS),
                B.Panel(B.row(D.person(2.3, color=SENDER), B.bubble(r"take this", SENDER, 58), D.person(2.3, color=RECEIVER), B.bubble(r"done", RECEIVER, 58), buff=0.35), r"one equilibrium: the first offer is taken at once", GAIN),
                B.Panel(B.row(MathTex(r"\frac{1}{1 + \delta}", font_size=170), B.bars([(2 / 3, r"$\tfrac23$", r"$\delta = \tfrac12$", SENDER), (1 / 2, r"$\to \tfrac12$", r"$\delta \to 1$", GREY_B)], height=1.9, width=1.1, buff=1.0), buff=1.6), r"the first share: patience is all", SENDER),
            ], tag=tag)
        self.clear_scene()

    def coase(self):
        Bg = load("bargain")
        co = Bg["coase"]
        s, p1 = co["best"], co["best"]["p1"]
        tag = published_tag(r"Coase, \ JLE 15(1) (1972); \ Fudenberg and Tirole (1991), \ ch. 10", corner=DR,
                            font_size=16)
        with self.voiceover(
            "Add private information, and delay appears. <bookmark mark='a'/> A seller faces a buyer who values "
            f"the good at {Bg['v_high']:.0f} or {Bg['v_low']:.1f}, equally likely, over two periods. "
            f"<bookmark mark='b'/> If the seller could commit, he would charge {Bg['v_high']:.0f} and never cut the price. "
            "<bookmark mark='c'/> But he cannot: once the high-value buyer has bought, the only buyer left values "
            "the good at less, and the seller will cut the price. <bookmark mark='d'/> The high-value buyer "
            f"foresees the cut and will pay only {p1:.2f} today. <bookmark mark='e'/> The seller's best plan is to "
            f"charge {p1:.2f} now and {s['p2']:.1f} later, <bookmark mark='f'/> and the low-value buyer waits: "
            "a deal that both want is delayed, purely because of what the seller does not know. Ronald Coase "
            "argued that a monopolist selling a durable good, unable to commit, competes with its own future self."
        ) as vo:
            B.storyboard(self, vo, "abcdef", [
                B.Panel(B.row(B.pic("mask", 2.2), B.arrow(), B.pic("hourglass", 2.4), buff=0.9), r"add a secret, and delay appears", E.ACCENT),
                B.Panel(B.row(D.person(2.3, color=SENDER), label("?", font_size=140, color=E.ACCENT), B.named(D.person(1.9, color=STRONG), rf"values it at {Bg['v_high']:.0f}", STRONG, 44), label(r"or", font_size=60), B.named(D.person(1.9, color=WEAK), rf"at {Bg['v_low']:.1f}", WEAK, 44), buff=0.7), r"which buyer is it?", E.ACCENT),
                B.Panel(B.row(D.price_tag(f"{Bg['v_high']:.0f}", 2.8), B.pic("lock", 2.0), buff=1.0), rf"able to commit: charge {Bg['v_high']:.0f}, never cut", SENDER),
                B.Panel(B.row(B.crossed(B.pic("lock", 1.8)), B.arrow(), D.price_tag(f"{s['p2']:.1f}", 2.2), D.person(2.0, color=WEAK), buff=0.8), r"but he will cut, once only the low one is left", LOSS),
                B.Panel(B.row(D.person(2.4, color=STRONG), B.bubble(rf"then only {p1:.2f} today", STRONG, 56), buff=0.4), r"and the high one sees it coming", STRONG),
                B.Panel(B.row(B.named(label(f"{p1:.2f}", font_size=140, color=STRONG), r"now", GREY_A, 48), B.arrow(), B.named(label(f"{s['p2']:.1f}", font_size=140, color=WEAK), r"later", GREY_A, 48), buff=1.0), r"the seller's best plan", SENDER),
                B.Panel(B.row(D.person(2.3, color=WEAK), B.pic("hourglass", 2.2), buff=0.9), r"a deal both want, delayed by a secret", LOSS),
            ], tag=tag)
        self.clear_scene()
