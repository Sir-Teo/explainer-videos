from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B

from videos.economics.econ68.common import *  # noqa: F403


class Model(VoiceoverScene):
    def construct(self):
        card(self, 7, r"The smallest model", r"What is the least theory needed to turn these estimates into a "
             r"policy answer?", "Chapter seven. The smallest model.", lit={1963: "Vickrey"}, scale=("city",),
             horizon=("a year",))
        self.pieces()
        self.curve()
        self.externality()

    def pieces(self):
        M = load("model")
        tag = published_tag(r"Vickrey (1963); \ Part 15; \ the value of time: \ Part 58 (half the wage, \ DOT)",
                            corner=DL, font_size=16)
        with self.voiceover(
            "The designs say what happened. To ask what a different toll would do, we need a model, and the rule is "
            "to use the smallest one that speaks to the estimates. <bookmark mark='a'/> Two pieces. First, time per "
            "trip rises with traffic, along the curve road engineers have used since the 1960s. <bookmark mark='b'/> "
            f"Its slope comes from the data: miles in the zone fell {say_pct(-M['dlnV'], 1)}, bus travel time fell "
            f"{say_pct(-M['dlnT'], 1)}, so each percent less traffic saves about {M['e_tv']:.2f} percent of time. "
            "<bookmark mark='c'/> Second, demand for trips falls with their full price: the toll, the time, and "
            "everything else a trip costs. The numbers we do not observe are assumptions, written on the screen: "
            f"{ASSUME['miles']:.0f} miles in the zone at {ASSUME['mph']:.0f} miles an hour, time worth "
            f"{ASSUME['vot']:.0f} dollars an hour, half a typical wage as in Part fifty-eight, other costs of "
            f"{ASSUME['other']:.0f} dollars. <bookmark mark='d'/> Then the observed fall in traffic, when the price "
            f"rose by the toll and fell a little with the faster trip, gives the elasticity: {say_num(M['eta'], 2)}. "
            "Driving into Manhattan is very inelastic."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.row(B.crossed(B.many(lambda j: D.gear(0.4), 6, 3, 0.15)), B.arrow(), D.gear(1.0), buff=1.0), r"to ask about another toll: the smallest model that will do", MODEL),
                B.Panel(B.row(D.car(2.2, color=CTRL), D.car(2.2, color=CTRL), D.car(2.2, color=CTRL), B.pic("clock", 1.8), buff=0.4), r"first: more traffic, slower trips", CTRL),
                B.Panel(B.row(B.named(label(r"$-1\%$", font_size=150, color=CTRL), r"traffic", CTRL, 48), B.arrow(), B.named(label(rf"$-{M['e_tv']:.2f}\%$", font_size=170, color=BUS), r"time per trip", BUS, 48), buff=1.0), r"read from the data", BUS),
                B.Panel(B.row(*[B.named(m, t, c, 44) for m, t, c in ((D.price_tag("TOLL", 1.7), r"the toll", TOLL), (B.pic("clock", 1.6), rf"time, at \${ASSUME['vot']:.0f} an hour", BUS), (D.car(2.2, color=CTRL), rf"the rest, \${ASSUME['other']:.0f}", GREY_A))], buff=0.9), r"second: fewer trips, as the full price rises. some of it is assumed", TOLL),
                B.Panel(B.row(B.say_(rf"$\eta = {M['eta']:.2f}$", MODEL, 200)), r"driving into Manhattan is very inelastic", MODEL),
            ], tag=tag)
        self.clear_scene()

    def curve(self):
        M = load("model")
        cv = M["curve"]
        tolls = [c["toll"] for c in cv]
        dv = [100 * (np.exp(c["lnV"]) - 1) for c in cv]
        ax = plane([0, 20], [-10, 0], center=LEFT * 1.4 + DOWN * 0.3, x_length=8.4, y_length=4.8,
                   xticks=[0, 5, 9, 15, 20], yticks=[-10, -8, -6, -4, -2, 0], xlabel=r"toll, \ dollars",
                   ylabel=r"traffic in the zone, \ \% against no toll", xfmt=lambda v: f"{v:.0f}",
                   yfmt=lambda v: f"{v:.0f}".replace("-", "{-}"), font_size=14)
        ln = path(ax, tolls, dv, TOLL, 3.2)
        d9 = dot(ax, 9, 100 * (np.exp(M["dlnV"]) - 1), WHITE, 0.09)
        l9 = label(r"\$9: \ observed", font_size=16, color=WHITE).next_to(d9, UR, buff=0.08)
        d15 = dot(ax, 15, 100 * (np.exp(M["at15"]["lnV"]) - 1), TOLL, 0.09)
        l15 = label(rf"\$15: \ {100 * (np.exp(M['at15']['lnV']) - 1):.1f}\%".replace("-", "{-}"), font_size=16,
                    color=TOLL).next_to(d15, UR, buff=0.08)
        side = VGroup(
            flush(r"the curve passes through the observed \\ point by construction", font_size=17, color=GREY_A),
            flush(r"beyond it, \ the model speaks, \\ not the data", font_size=17, color=TOLL),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.35).next_to(ax.ax, RIGHT, buff=0.5)
        if side.get_right()[0] > 6.9:
            side.scale_to_fit_width(6.9 - side.get_left()[0])
        tag = island_tag(r"computed: \ agora.congestion.equilibrium, \ central assumptions", corner=DL, font_size=12)
        with self.voiceover(
            "With both pieces, the model gives traffic at any toll. <bookmark mark='a'/> It passes through the one "
            "point we observed, nine dollars, by construction. <bookmark mark='b'/> Everywhere else, the model is "
            "speaking, not the data: at fifteen dollars, the original plan, traffic would be about "
            f"{say_pct(-(np.exp(M['at15']['lnV']) - 1), 1)} below its uncharged level at the central assumptions."
        ) as vo:
            self.play(FadeIn(ax), FadeIn(tag))
            vo.wait_until("a")
            self.play(Create(ln), FadeIn(d9), FadeIn(l9), FadeIn(side[0]), run_time=1.8)
            vo.wait_until("b")
            self.play(FadeIn(d15, scale=1.4), FadeIn(l15), FadeIn(side[1]))
        self.clear_scene()

    def externality(self):
        M = load("model")
        with self.voiceover(
            "The model also prices the thing a congestion charge is for. <bookmark mark='a'/> One more car adds a "
            "little delay to every other car. Added up, that is the marginal external cost of a trip: the "
            "time elasticity, times the trip's time, times what time is worth. <bookmark mark='b'/> At the central "
            f"assumptions, about {M['mec_old']:.2f} dollars a trip. <bookmark mark='c'/> That is Pigou's tax of Part "
            "fifteen, for drivers' time alone. <bookmark mark='d'/> It leaves out bus riders, whose time the faster "
            "buses save; pedestrians; safety; noise; emissions; and the peak hour, where one more car costs far "
            "more than the day's average. <bookmark mark='e'/> So the narrow model alone cannot justify nine "
            "dollars. The case rests on what it leaves out, and on the revenue for transit, which the law intended. "
            "Saying so is part of the paper."
        ) as vo:
            B.storyboard(self, vo, "abcde", [
                B.Panel(B.row(D.car(3.0, color=CTRL), D.price_tag("$ ?", 2.0), buff=1.0), r"what does one trip cost everybody else?", E.ACCENT),
                B.Panel(B.row(D.car(2.0, color=TOLL), B.arrow(), B.many(lambda j: VGroup(D.car(1.0, color=CTRL), B.pic("clock", 0.35)).arrange(UP, buff=0.08), 8, 4, 0.25), buff=0.8), r"a little delay, for every other car", CTRL),
                B.Panel(B.row(B.say_(rf"\${M['mec_old']:.2f}", MODEL, 230)), r"a trip, on the central assumptions", MODEL),
                B.Panel(B.row(D.person(2.3), D.price_tag("TAX", 1.9), B.named(D.car(2.4, color=CTRL), r"drivers' time only", CTRL, 46), buff=0.9), r"Pigou's tax, from Part 15", MODEL),
                B.Panel(B.row(*[B.named(m, t, BUS, 40) for m, t in ((B.people(4, BUS, 0.9, 4), r"bus riders"), (D.person(1.6, color=BUS), r"walkers"), (B.pic("shield_check", 1.4), r"safety"), (B.pic("cloud", 1.5), r"the air"), (B.pic("clock", 1.4), r"the peak"))], buff=0.7), r"and here's what it leaves out", BUS),
                B.Panel(B.row(B.named(label(rf"\${M['mec_old']:.2f}", font_size=130, color=MODEL), r"this model", MODEL, 48), label(r"$<$", font_size=120), B.named(label(r"\$9", font_size=170, color=TOLL), r"the toll", TOLL, 48), buff=1.0), r"so the case rests on the rest, and on money for transit", TOLL),
            ])
        self.clear_scene()
