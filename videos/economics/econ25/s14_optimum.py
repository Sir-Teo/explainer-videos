from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B

from videos.economics.econ25.common import *  # noqa: F403


class Optimum(VoiceoverScene):
    def construct(self):
        card(self, 12, r"The optimum quantity of money", r"What rate of inflation is best?",
             "Chapter twelve. The optimum quantity of money.", lit={1969: r"Friedman", 2000: r"Lucas"},
             scale=("nation",), horizon=("years",))
        self.rule()
        self.cost()
        self.practice()

    def rule(self):
        tag = published_tag(r"Friedman, \emph{The Optimum Quantity of Money and Other Essays} (1969)", corner=DR,
                            font_size=16)
        with self.voiceover(
            "How much money should there be? <bookmark mark='a'/> Milton Friedman's answer, in 1969, starts from a "
            "gap. <bookmark mark='b'/> Printing money costs society almost nothing, but holding it costs each of us "
            "the interest we give up. <bookmark mark='c'/> So people make extra trips to the bank and keep balances "
            "too thin, economizing on something the economy could provide for free. <bookmark mark='d'/> Close the "
            "gap: make the nominal interest rate zero. By Fisher's equation that means inflation equal to minus the "
            "real rate. <bookmark mark='e'/> The Friedman rule: a gentle, steady deflation."
        ) as vo:
            B.storyboard(self, vo, "abcde", [
                B.Panel(B.row(B.many(lambda k: D.note_bill(1.3), 6, 3, 0.15), label("?", font_size=170, color=E.ACCENT), buff=1.0), r"how much money should there be?", E.ACCENT),
                B.Panel(B.row(D.person(2.8, color=E.ACCENT), label(r"1969", font_size=120, color=E.ACCENT), buff=1.0), r"Friedman's answer starts from a gap", E.ACCENT),
                B.Panel(B.bars([(0.05, r"about 0", r"to print it", GREY_B), (3, r"$i$", r"to hold it", RATE)], width=1.8, buff=2.6), r"costs society nothing; costs you interest", GREY_A),
                B.Panel(B.row(D.person(2.0, color=PRICE), *[D.bank_building(1.6) for _ in range(4)], buff=0.5), r"so people save on something free: a waste", PRICE),
                B.Panel(MathTex(r"i = r + \pi = 0 \;\Rightarrow\; \pi = -r", font_size=130, color=MONEY), r"close the gap", MONEY),
                B.Panel(B.plot((lambda x: 0.85 - 0.45 * x, MONEY)), r"the Friedman rule: prices drift gently down", MONEY),
            ], tag=tag)
        self.clear_scene()

    def cost(self):
        c = load("cia")
        mu = np.array(c["mu"])
        ax = plane([-0.05, 0.5], [0, 0.09], center=LEFT * 2.2 + DOWN * 0.3, x_length=7.2, y_length=4.8,
                   xticks=[0, 0.1, 0.2, 0.3, 0.4, 0.5], yticks=[0, 0.02, 0.04, 0.06, 0.08],
                   xlabel=r"money growth \ $=$ inflation, \ a year", ylabel=r"welfare cost, \ share of consumption",
                   xfmt=lambda v: f"{100 * v:.0f}\\%", yfmt=lambda v: f"{100 * v:.0f}\\%", font_size=16)
        line_ = path(ax, mu, c["loss"], color=PRICE, width=4, yr=(0, 0.09))
        fr = dot(ax, c["friedman_mu"], 0, color=MONEY, r=0.1)
        ten = dot(ax, 0.10, c["at"]["10"], color=E.ACCENT, r=0.09)
        side = VGroup(
            label(r"the Island with cash in advance: \\ consumption bought with money \\ carried from the day "
                  r"before", font_size=19, color=GREY_A),
            label(rf"the Friedman rule: \ ${100 * c['friedman_mu']:.0f}\%$ a year, \\ no cost", font_size=20,
                  color=MONEY),
            label(rf"10\% inflation: \ {100 * c['at']['10']:.2f}\% \\ of consumption, \ for ever", font_size=21,
                  color=E.ACCENT),
            label(rf"50\%: \ {100 * c['at']['50']:.1f}\%", font_size=20, color=PRICE),
            label(r"Lucas, \ 2000, \ on US data: \\ 10\% to zero is worth \\ slightly less than 1\% of income",
                  font_size=19, color=GREY_B),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.32).to_edge(RIGHT, buff=0.3)
        tag = published_tag(r"Lucas, Econometrica 68(2) (2000): \ 247--274", corner=DR, font_size=12)
        with self.voiceover(
            "How much does the gap cost? Agora gives the Island cash in advance: islanders must buy today's "
            "consumption with money carried from yesterday. Inflation taxes that money, so they work and consume a "
            "little less. <bookmark mark='a'/> At the Friedman rule, a deflation of four percent a year here, the "
            f"cost is zero. <bookmark mark='b'/> At ten percent inflation it is about {100 * c['at']['10']:.1f} "
            "percent of consumption, every year, for ever. <bookmark mark='c'/> At fifty percent, about "
            f"{100 * c['at']['50']:.0f}. <bookmark mark='d'/> Robert Lucas estimated in 2000, from a century of "
            "American money demand, that bringing inflation from ten percent to zero is worth slightly less than "
            "one percent of income. Small each year, large over a lifetime."
        ) as vo:
            self.play(FadeIn(ax), FadeIn(tag), Create(line_), FadeIn(side[0]), run_time=1.5)
            vo.wait_until("a")
            self.play(GrowFromCenter(fr), FadeIn(side[1]))
            vo.wait_until("b")
            self.play(GrowFromCenter(ten), FadeIn(side[2]))
            vo.wait_until("c")
            self.play(FadeIn(side[3]))
            vo.wait_until("d")
            self.play(FadeIn(side[4]))
        self.clear_scene()

    def practice(self):
        with self.voiceover(
            "Yet no central bank follows the Friedman rule. <bookmark mark='a'/> When prices adjust slowly, a "
            "steady price level avoids other costs, which Part thirty measures. <bookmark mark='b'/> Interest rates "
            "kept near zero leave no room to cut them in a slump. <bookmark mark='c'/> And measured inflation "
            "slightly overstates the true rise in the cost of living, as Part three showed. "
            "<bookmark mark='d'/> So most central banks aim for about two percent a year, an inflation target, a "
            "practice New Zealand began in 1990. Part thirty-one asks why two."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.row(*[B.crossed(D.bank_building(2.2)) for _ in range(3)], buff=0.8), r"no central bank follows it", E.ACCENT),
                B.Panel(B.row(D.price_tag("$2", 2.2), label("=", font_size=110), D.price_tag("$2", 2.2), buff=0.8), r"steady prices avoid other costs", GREY_A),
                B.Panel(VGroup(Line(LEFT * 4, RIGHT * 4, stroke_width=10, color=GREY_B), label(r"0\%", font_size=60, color=GREY_B).move_to([4.8, 0, 0]), Arrow(UP * 2.0, UP * 0.15, buff=0, stroke_width=16, color=RATE)), r"near zero there is no room to cut", RATE),
                B.Panel(B.bars([(2.0, "", r"true inflation", GREY_B), (2.5, "", r"measured", PRICE)], width=1.8, buff=2.6), r"and we overstate it a little (schematic)", GREY_A),
                B.Panel(B.row(label(r"2\%", font_size=200, color=MONEY), B.named(D.bank_building(2.6), r"New Zealand, 1990", GREY_A, 40), buff=1.4), r"so most aim for about this", MONEY),
            ])
        self.clear_scene()
