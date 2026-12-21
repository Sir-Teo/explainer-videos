from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B

from videos.economics.econ28.common import *  # noqa: F403


class Islands(VoiceoverScene):
    def construct(self):
        card(self, 7, r"Lucas's islands", r"Why would a surprise move output at all?", "Chapter seven. Lucas's "
             "islands.", lit={1972: r"Lucas", 1975: r"Sargent and Wallace"}, scale=("market", "nation"),
             horizon=("a year",))
        self.story()
        self.weight()
        self.ineffective()

    def story(self):
        tag = published_tag(r"Lucas, \ ``Expectations and the neutrality of money'', \ JET 4(2) (1972): \ 103--124",
                            corner=DR, font_size=16)
        with self.voiceover(
            "If people forecast rationally, why would a surprise ever move output? Robert Lucas answered in 1972 "
            "with a parable. <bookmark mark='a'/> Producers live on separate islands. Each sees only the price of "
            "its own good. <bookmark mark='b'/> When that price rises, it might mean more people want this good. "
            "Then it pays to work harder and produce more. <bookmark mark='c'/> Or it might mean that there is "
            "more money everywhere, every price is up, and nothing real has changed. Then producing more is a "
            "mistake. <bookmark mark='d'/> Each producer has to guess which, from a single price. Economists call it "
            "a signal-extraction problem."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.row(D.person(2.4, color=OUTPUT), label("!", font_size=180, color=SURPRISE), label("?", font_size=180, color=E.ACCENT), buff=0.7), r"if all are rational, why do surprises work?", E.ACCENT),
                B.Panel(B.row(*[VGroup(D.person(1.3, color=c), Ellipse(2.6, 0.7, stroke_width=0, fill_color="#C9A15A", fill_opacity=0.9)).arrange(DOWN, buff=-0.1) for c in (ANA, BO, DARA)], buff=0.8), r"Lucas, 1972: each sees only their own price", OUTPUT),
                B.Panel(B.row(D.price_tag("$ UP", 2.6), B.arrow(), B.people(5, OUTPUT, 1.4), B.arrow(), D.wrench(1.8), buff=0.6), r"more people want this? then work harder", OUTPUT),
                B.Panel(B.row(D.price_tag("$ UP", 2.6), B.arrow(), B.many(lambda j: D.price_tag("$ UP", 1.3), 9, 3, 0.15), buff=0.8), r"or every price is up? then nothing changed", INFL),
                B.Panel(B.row(D.person(2.4, color=EXPECT), D.price_tag("$ UP", 2.4), label("?", font_size=170, color=EXPECT), buff=0.8), r"one price, and a guess: signal extraction", EXPECT),
            ], tag=tag)
        self.clear_scene()

    def weight(self):
        I = load("islands")
        ax = plane([0, 4], [0, 1], center=LEFT * 2.2 + DOWN * 0.3, x_length=7.0, y_length=4.8,
                   xticks=[0, 1, 2, 3, 4], yticks=[0, 0.25, 0.5, 0.75, 1], xlabel=r"how volatile money is, "
                   r"$\sigma_m$", ylabel=r"output's response to a money surprise", xfmt=lambda v: f"{v:.0f}",
                   yfmt=lambda v: f"{v:g}", font_size=15)
        th = path(ax, I["sigma_m"], I["theta"], color=EXPECT, width=4)
        c, w = I["calm"], I["wild"]
        d0 = dot(ax, I["sigma_m_calm"], c["slope"], color=OUTPUT, r=0.09)
        d1 = dot(ax, I["sigma_m_wild"], w["slope"], color=INFL, r=0.09)
        side = VGroup(
            MathTex(r"\theta = \frac{\sigma_z^2}{\sigma_z^2 + \sigma_m^2}", font_size=36, color=EXPECT),
            label(r"the share of a price rise \\ a producer reads as real", font_size=19, color=GREY_A),
            label(rf"calm money ($\sigma_m = {I['sigma_m_calm']}$): \\ output responds {c['slope']:.2f}", font_size=19,
                  color=OUTPUT),
            label(rf"wild money ($\sigma_m = {I['sigma_m_wild']:.0f}$): \\ only {w['slope']:.2f}", font_size=19,
                  color=INFL),
            label(r"the trade-off is steepest \\ where inflation is volatile: \\ Lucas, \ 1973, \ across countries",
                  font_size=19, color=E.ACCENT),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.32).to_edge(RIGHT, buff=0.3)
        tag = island_tag(corner=DR, font_size=14)
        with self.voiceover(
            "The answer depends on how noisy each kind of news is. <bookmark mark='a'/> A rational producer treats a "
            "share theta of any price surprise as real, where theta compares the variance of relative prices with "
            "the variance of money. <bookmark mark='b'/> On the Island, with two hundred producers and sixty years: "
            f"when money is calm, output responds {c['slope']:.2f} to a money surprise, because a price rise usually "
            f"means real demand. <bookmark mark='c'/> When money is wild, output responds only {w['slope']:.2f}, "
            "because producers have learned that most price rises are just inflation. <bookmark mark='d'/> So the "
            "trade-off should be steepest where inflation is most volatile, and Lucas found that pattern across "
            "eighteen countries in 1973: in Argentina, with its wild inflation, demand moved prices and barely "
            "moved output."
        ) as vo:
            self.play(FadeIn(ax), FadeIn(tag), Create(th), FadeIn(side[0]), FadeIn(side[1]), run_time=1.5)
            vo.wait_until("b")
            self.play(GrowFromCenter(d0), FadeIn(side[2]))
            vo.wait_until("c")
            self.play(GrowFromCenter(d1), FadeIn(side[3]))
            vo.wait_until("d")
            self.play(FadeIn(side[4]))
        self.clear_scene()

    def ineffective(self):
        tag = published_tag(r"Sargent and Wallace, \ JPE 83(2) (1975): \ 241--254", corner=DR, font_size=16)
        with self.voiceover(
            "Thomas Sargent and Neil Wallace drew the startling conclusion in 1975. <bookmark mark='a'/> If only "
            "surprises move output, <bookmark mark='b'/> then a monetary rule that eases after a bad year is "
            "foreseen, built into expectations, and surprises nobody. <bookmark mark='c'/> Systematic monetary "
            "policy cannot steady output at all; only random policy moves it, and that only adds noise. "
            "<bookmark mark='d'/> The result needs prices that adjust freely. Part thirty shows what happens when "
            "prices are set in advance, and policy works again."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.row(label(r"1975", font_size=130, color=E.ACCENT), B.pic("light_bulb", 2.4), buff=1.0), r"Sargent and Wallace's startling conclusion", E.ACCENT),
                B.Panel(B.then(B.note_(r"surprise", SURPRISE, 58), B.note_(r"output", OUTPUT, 58)), r"if only surprises move output", SURPRISE),
                B.Panel(B.row(D.bank_building(2.4), D.person(2.2, color=EXPECT), B.bubble(r"we saw that coming", EXPECT, 46), buff=0.5), r"then a rule everyone foresees moves nothing", CB),
                B.Panel(B.row(D.bank_building(2.4), B.pic("dice", 2.0), B.arrow(), B.plot((lambda x: 0.5 + 0.35 * np.sin(31 * x) * np.cos(11 * x), OUTPUT), w=3.6, h=2.2), buff=0.6), r"only random policy does, and that's noise", HOLD),
                B.Panel(B.row(D.price_tag("$", 2.4), B.pic("lock", 2.0), B.arrow(), D.bank_building(2.4), buff=0.7), r"unless prices are set in advance: Part 30", GREY_B),
            ], tag=tag)
        self.clear_scene()
