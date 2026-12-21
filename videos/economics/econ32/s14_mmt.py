from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B

from videos.economics.econ32.common import *  # noqa: F403


class MMT(VoiceoverScene):
    def construct(self):
        card(self, 12, r"Modern monetary theory", r"What does it claim, \ and where does the mainstream agree?",
             "Chapter twelve. Modern monetary theory.", lit={2020: r"Kelton; \ Mankiw"}, scale=("nation",),
             horizon=("a year", "decades"))
        self.claims()

    def claims(self):
        tag = published_tag(r"Kelton, \ \emph{The Deficit Myth} (2020); \ Mankiw, \ \emph{AEA Papers and "
                            r"Proceedings} 110 (2020)", corner=DR, font_size=16)
        with self.voiceover(
            "Modern monetary theory became famous after 2019. <bookmark mark='a'/> Its claims, in Stephanie "
            "Kelton's book The Deficit Myth: a government that borrows in a currency it issues cannot be forced to "
            "default; its real limit is inflation, not the size of the deficit; taxes, rather than interest rates, "
            "should be the brake when inflation rises; and a public job guarantee should keep employment full. "
            "<bookmark mark='b'/> Much of the first part the mainstream accepts: Part 31 showed why Britain could "
            "not be forced into default and Spain could. With r below g, some deficits need never be repaid, and at "
            "the zero bound the budget has to do the work. <bookmark mark='c'/> Where it parts company, as critics "
            "such as "
            "Gregory Mankiw have argued: deficits paid for with new money become inflation once the economy is "
            "fully employed, as Part 25 showed; raising taxes in time is slow and political, which is why "
            "countries gave the brake to independent central banks; and the fiscal theory says that if surpluses "
            "are never expected, the price level does the adjusting."
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(B.row(D.book(2.4), label(r"2019", font_size=130), buff=1.0), r"modern monetary theory", E.ACCENT),
                B.Panel(B.row(*[B.named(m, t, c, 38) for m, t, c in ((D.note_bill(1.9), r"no forced default", DEBT), (D.price_tag("$ UP", 1.7), r"the limit: inflation", INFL), (D.invoice(1.3), r"the brake: taxes", TAX), (D.hardhat(1.5), r"a job for all", OUTPUT))], buff=0.9), r"the claims", E.ACCENT),
                B.Panel(B.row(*[B.named(m, t, c, 38) for m, t, c in ((B.pic("shield_check", 1.6), r"Britain, not Spain", DEBT), (B.say_(r"$r < g$", OUTPUT, 74), r"some never repaid", OUTPUT), (B.say_(r"0\%", RATE, 90), r"budgets must work", RATE))], buff=1.4), r"what the mainstream accepts", OUTPUT),
                B.Panel(B.row(*[B.named(m, t, c, 38) for m, t, c in ((B.many(lambda j: D.note_bill(0.8), 6, 2, 0.1), r"money, at full work: inflation", INFL), (B.pic("hourglass", 1.7), r"taxes rise too slowly", TAX), (D.price_tag("$ UP", 1.7), r"no surplus? prices adjust", PRICE))], buff=0.9), r"where they part company", HOLD),
            ], tag=tag)
        self.clear_scene()
