from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B

from videos.economics.econ41.common import *  # noqa: F403


class ETI(VoiceoverScene):
    def construct(self):
        card(self, 8, r"Measuring the elasticity", r"How much do top incomes respond to the rate?",
             "Chapter eight. Measuring the elasticity.", lit={1995: r"Feldstein", 2002: r"Gruber and Saez",
                                                              2012: r"Saez, \ Slemrod and Giertz"},
             scale=("person", "nation"), horizon=("a year", "a decade"))
        self.century()
        self.tra86()
        self.choice()

    def century(self):
        Et = load("eti")
        ys = np.array(Et["years"])
        ax = plane([1913, 2026], [0, 100], center=LEFT * 1.6 + DOWN * 0.4, x_length=8.8, y_length=4.8,
                   xticks=[1920, 1940, 1960, 1980, 2000, 2020], yticks=[0, 25, 50, 75, 100],
                   ylabel=r"percent", xfmt=lambda v: f"{v:.0f}", yfmt=lambda v: f"{v:.0f}", font_size=14)
        rate = path(ax, ys, Et["rate"], RATE, 3.0, smooth=False)
        share = path(ax, ys, 4 * np.array(Et["top1"]), TOP, 3.2, smooth=False)
        side = VGroup(
            label(r"pink: \ the top statutory rate", font_size=18, color=RATE),
            flush(r"gold: \ the top 1\% share \\ of income, \ times 4", font_size=18, color=TOP),
            flush(r"when the top rate fell, \\ the top share rose", font_size=18, color=WHITE),
            flush(r"but rates are not \\ the only thing that \\ changed", font_size=18, color=GREY_A),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.35).to_edge(RIGHT, buff=0.35)
        tag = data_tag(r"IRS via FRED; \ Piketty and Saez, \ updated to 2022", corner=DR, font_size=12)
        with self.voiceover(
            "The elasticity of taxable income is the key number, so how is it measured? Start with the long view. "
            "<bookmark mark='a'/> The top rate of the American income tax: seven percent in 1913, ninety-four at the "
            "end of the Second World War, ninety-one through the 1950s, seventy until 1981, twenty-eight in 1988, "
            "thirty-seven today. <bookmark mark='b'/> And the top one percent's share of income, magnified four "
            "times to share the scale. <bookmark mark='c'/> They move in opposite directions: high rates, low top "
            "shares; low rates, high ones. <bookmark mark='d'/> But a century brings wars, unions, technology and "
            "globalization, so the picture alone cannot say how much is the rate. Better evidence comes from sharp "
            "reforms."
        ) as vo:
            self.play(FadeIn(ax), FadeIn(tag), run_time=1.0)
            vo.wait_until("a")
            self.play(Create(rate), FadeIn(side[0]), run_time=2.5)
            vo.wait_until("b")
            self.play(Create(share), FadeIn(side[1]), run_time=2.5)
            vo.wait_until("c")
            self.play(FadeIn(side[2]))
            vo.wait_until("d")
            self.play(FadeIn(side[3]))
        self.clear_scene()

    def tra86(self):
        Et = load("eti")
        tag = data_tag(r"IRS via FRED; \ Piketty and Saez; \ " + tables.ETI_STUDIES.tag, corner=DR, font_size=10)
        with self.voiceover(
            "The sharpest American reform cut the top rate from fifty percent in 1986 to twenty-eight in 1988. "
            "<bookmark mark='a'/> The share of each extra dollar a top earner kept rose by "
            f"{100 * ((100 - Et['r1988']) / (100 - Et['r1986']) - 1):.0f} percent. <bookmark mark='b'/> The top one "
            f"percent's share of income rose by {100 * (Et['s1988'] / Et['s1986'] - 1):.0f} percent, "
            f"<bookmark mark='c'/> an elasticity of about {Et['tra86']:.1f}. In 1995 Martin Feldstein, following the "
            "same taxpayers in a Treasury panel, found an elasticity of at least one. With more reforms and more "
            "years, Jonathan Gruber and Emmanuel Saez found about 0.4. <bookmark mark='d'/> Why so large in 1986? "
            "Much of the response was relabelling: the reform made it cheaper to run a business through a personal "
            "return than a corporate one, so income moved onto the personal returns the series counts. And some was "
            "timing: realized capital gains surged in 1986, before a higher capital-gains rate began."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.bars([(Et["r1986"], rf"{Et['r1986']:.0f}\%", r"1986", GREY_B), (Et["r1988"], rf"{Et['r1988']:.0f}\%", r"1988", RATE)], width=1.8, buff=2.8), r"America's top rate: the sharpest cut", RATE),
                B.Panel(B.row(D.coin(0.9), B.say_(rf"$+{100 * ((100 - Et['r1988']) / (100 - Et['r1986']) - 1):.0f}\%$", GAIN, 190), buff=1.0), r"kept, of each extra dollar at the top", GAIN),
                B.Panel(B.row(D.person(2.4, color=TOP), B.say_(rf"$+{100 * (Et['s1988'] / Et['s1986'] - 1):.0f}\%$", TOP, 190), buff=1.0), r"the top one percent's share of income", TOP),
                B.Panel(B.bars([(Et["tra86"], f"{Et['tra86']:.1f}", r"this reform", GREY_B), (1.0, r"1 or more", r"Feldstein, 1995", RATE), (0.4, r"0.4", r"Gruber and Saez", GAIN)], width=1.5, buff=2.0), r"an elasticity. and then, with more years, smaller", RATE),
                B.Panel(B.row(B.named(D.folder(1.7), r"the firm's return", GREY_A, 46), B.arrow(), B.named(D.folder(1.7), r"your own", TOP, 46), B.pic("clock", 1.6), buff=0.8), r"much was only relabelling, and timing", LOSS),
            ], tag=tag)
        self.clear_scene()

    def choice(self):
        cards = point_cards([
            (r"real responses", r"working, \ saving \\ and investing less: \\ a true cost", LOSS, "clock"),
            (r"relabelling", r"the same income \\ in another form, \\ or another year", RATE, "price_tag"),
            (r"avoidance and evasion", r"deductions, \\ shelters, \\ hiding", CAPITAL, "mask"),
            (r"a policy choice", r"a broad base with \\ few escape routes \\ makes $e$ small", GAIN, "door"),
        ], width=12.8, cols=4, font_size=19, fill=5.3).move_to(DOWN * 0.1)
        head = label(r"why the elasticity is not a law of nature", font_size=28, color=E.ACCENT).to_edge(UP,
                                                                                                buff=0.6)
        tag = published_tag(tables.ETI_STUDIES.tag, corner=DR, font_size=10)
        with self.voiceover(
            "Emmanuel Saez, Joel Slemrod and Seth Giertz reviewed the whole literature in 2012, and drew a lesson "
            "that changes the question. <bookmark mark='a'/> Some of the response is real: people work, save or "
            "invest less. <bookmark mark='b'/> Some is relabelling income into a lighter-taxed form, or shifting it "
            "in time. <bookmark mark='c'/> Some is deductions, shelters and evasion. <bookmark mark='d'/> Only the "
            "first is a fixed feature of preferences. The rest depends on the tax law itself: a broad base with few "
            "escape routes makes the elasticity small, which raises the best top rate. The elasticity is partly a "
            "policy choice."
        ) as vo:
            self.play(FadeIn(head), FadeIn(tag))
            for mk, c in zip("abcd", cards.cards):
                vo.wait_until(mk)
                self.play(FadeIn(c, shift=UP * 0.1))
        self.clear_scene()
