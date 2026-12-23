from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B

from videos.economics.econ15.common import *  # noqa: F403


class Practice(VoiceoverScene):
    def construct(self):
        card(self, 14, r"In practice: \ regulators, \ markets and charges", r"Where are the prices, \ caps and bargains "
             r"of this part \ in use today?", "Chapter fourteen. In practice: regulators, markets and charges.",
             lit={1959: r"Coase on spectrum", 1975: r"Singapore's road charge", 1991: r"Sweden's carbon tax",
                  2005: r"the EU's carbon market"}, scale=("city", "nation", "world"), horizon=("a decade",))
        self.toolkit()
        self.places()

    def toolkit(self):
        rows = point_cards([
            (r"Pigou's prices", r"carbon taxes: \ Sweden 1991, \\ British Columbia 2008", GOOD, "cloud"),
            (r"Dales's permits", r"sulphur 1995; \ the EU's \\ carbon market 2005", SOCIAL, "ticket"),
            (r"Coase's rights", r"fishing quotas you can sell; \\ spectrum licences", DEMAND, "fish"),
            (r"Vickrey's tolls", r"Singapore, \ London, \\ Stockholm, \ New York", ROAD, "toll_road"),
            (r"Ostrom's rules", r"water boards, \ forest \\ and grazing councils", FISH, "p5"),
            (r"plain rules", r"standards for engines, \\ fuels and chimneys", GREY_A, "clipboard"),
        ], width=12.6, cols=3, font_size=22, fill=5.5).move_to(DOWN * 0.2)
        head = label(r"the toolkit, \ in use", font_size=32, color=E.ACCENT).to_edge(UP, buff=0.5)
        with self.voiceover(
            "Every remedy in this part is in use somewhere. <bookmark mark='a'/> Pigou's prices: carbon taxes, in "
            "Sweden since 1991 and British Columbia since 2008. Dales's permits: the sulphur market from 1995, and the "
            "European Union's carbon market from 2005, now one of the largest of its kind. Coase's property rights: fishing "
            "quotas that can be bought and sold, and licences to use the radio spectrum, which Coase proposed auctioning "
            "in 1959, decades before governments did. Vickrey's tolls: Singapore from 1975, London, "
            "Stockholm, and New York since 2025. Ostrom's rules: water boards, forest and grazing councils run by "
            "their users. <bookmark mark='b'/> And plain rules, standards for engines, fuels and chimneys, which are "
            "still the commonest tool of all, and often the costliest way to get a given cut."
        ) as vo:
            self.play(FadeIn(head, shift=DOWN * 0.2), FadeIn(rows.cards[0], shift=UP * 0.1))
            vo.wait_until("a")
            self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.1) for c in rows.cards[1:5]], lag_ratio=0.8), run_time=9)
            vo.wait_until("b")
            self.play(FadeIn(rows.cards[5], shift=UP * 0.1))
        self.clear_scene()

    def places(self):
        tag = published_tag(r"Coase, JLE 2 (1959); \ Costello, Gaines and Lynham, Science 321 (2008)", corner=DR,
                            font_size=16)
        with self.voiceover(
            "What does an economist do in this work? <bookmark mark='a'/> The regulator's first question is what a "
            "tonne of a pollutant is worth not emitting. <bookmark mark='b'/> Cost-benefit analysis answers it by "
            "valuing the damage, including the value of the lives that cleaner air saves, which chapter fifteen "
            "measures. <bookmark mark='c'/> Designing a market means choosing the cap, how permits are handed out, "
            "whether they can be banked, and whether the price has a floor and a ceiling. Fisheries that moved to "
            "tradable catch shares were, by one large study, much less likely to collapse. "
            "<bookmark mark='d'/> Designing a charge means choosing where the cordon runs, how the price varies by "
            "the hour, who is exempt, and where the money goes. <bookmark mark='e'/> And there is politics: a tax "
            "is visible on every bill, while a rule's cost hides in prices, which is one reason rules remain popular "
            "with politicians. <bookmark mark='f'/> Part fifty-eight scores a bill, part forty-eight prices carbon, "
            "and part sixteen auctions the spectrum."
        ) as vo:
            B.storyboard(self, vo, "abcdef", [
                B.Panel(B.row(D.person(2.6, color=E.ACCENT), D.briefcase(2.2), D.hardhat(1.6), buff=0.8), r"what does an economist do here?", E.ACCENT),
                B.Panel(B.row(D.coal_plant(2.6), label(r"$1$ tonne $= \$\,?$", font_size=96, color=E.ACCENT), buff=0.9), r"what is a tonne worth not emitting?", E.ACCENT),
                B.Panel(B.row(D.scales(3.2), B.people(4, GOOD, 1.6), buff=1.0), r"weigh the damage, lives included", GREY_A),
                B.Panel(B.row(B.named(D.certificate(2.2, title="CAP"), r"how many", DEMAND, 38), B.named(B.people(3, DEMAND, 1.3), r"to whom", DEMAND, 38), B.named(D.bank_building(1.9), r"banked?", DEMAND, 38), B.named(B.pic("fish", 1.4), r"even for fish", FISH, 38), buff=0.9), r"design the market", DEMAND),
                B.Panel(B.row(B.named(D.toll_road(2.6), r"where", ROAD, 40), B.named(B.pic("clock", 1.9), r"when", ROAD, 40), B.named(D.ambulance(2.0), r"who is exempt", ROAD, 40), buff=1.3), r"design the charge", ROAD),
                B.Panel(B.row(B.named(D.invoice(1.8), r"a tax: on every bill", SOCIAL, 40), B.named(B.pic("eye_crossed", 2.0), r"a rule: hidden", GREY_B, 40), buff=2.0), r"politicians like what doesn't show", SOCIAL),
                B.Panel(B.row(*[B.named(m, t, GREY_B, 40) for m, t in ((D.capitol(2.0), r"Part 58"), (D.coal_plant(1.9), r"Part 48"), (D.gavel(1.9), r"Part 16"))], buff=1.6), r"a bill, carbon, the spectrum", GREY_B),
            ], tag=tag)
        self.clear_scene()
