from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B

from videos.economics.econ34.common import *  # noqa: F403


class IMF(VoiceoverScene):
    def construct(self):
        card(self, 9, r"The IMF and its critics", r"When a country runs out of dollars, who lends, and on what terms?",
             "Chapter nine. The IMF and its critics.", lit={1944: r"Bretton Woods", 1997: r"Asia",
                                                           2012: r"the institutional view"},
             scale=("nation", "world"), horizon=("a year",))
        self.lender()

    def lender(self):
        tag = published_tag(r"IMF Independent Evaluation Office, \ \emph{The IMF and Recent Capital Account Crises} "
                            r"(2003); \ Stiglitz (2002)", corner=DR, font_size=16)
        with self.voiceover(
            "When a country runs out of foreign currency, the lender of last resort is the International Monetary "
            "Fund, set up at Bretton Woods in 1944. <bookmark mark='a'/> Its loans come with conditions: on budgets, "
            "interest rates, banks and reforms, meant to restore confidence and ensure it is repaid. "
            "<bookmark mark='b'/> In Asia in 1997 and 1998 it asked Thailand, Indonesia and Korea for high interest "
            "rates to stop their currencies falling, tighter budgets, and the closure of weak banks. "
            "<bookmark mark='c'/> Critics, Joseph Stiglitz most prominently, argued that this was austerity in the "
            "middle of a collapse, applying the medicine for a first-generation crisis to a third-generation one, "
            "and that closing banks in a panic spread it. <bookmark mark='d'/> The Fund's own Independent Evaluation "
            "Office, in 2003, concluded that Korea's fiscal tightening had been unnecessary in hindsight, and that "
            "the damage from firms' and banks' dollar debts had been underestimated. <bookmark mark='e'/> Since 2012 "
            "the Fund has accepted that controls on capital flows can be a legitimate tool in some circumstances, a "
            "change that would have surprised it in 1997."
        ) as vo:
            B.storyboard(self, vo, "abcde", [
                B.Panel(B.row(D.world_map(4.4, color=GREY_C), B.coins(6, 2.2, color=RES), buff=0.8), r"Bretton Woods, 1944: a lender to countries", RES),
                B.Panel(B.row(B.coins(5, 1.8, color=RES), B.arrow().flip(), D.certificate(2.8, title="CONDITIONS"), buff=0.8), r"loans, with conditions", DEM),
                B.Panel(B.row(*[B.named(m, t, c, 40) for m, t, c in ((B.say_(r"\%\,$\uparrow$", RATE, 110), r"high rates", RATE), (B.crossed(D.capitol(1.9)), r"tight budgets", OUTPUT), (B.crossed(D.bank_building(1.9)), r"weak banks shut", CRISIS))], buff=1.2), r"Asia, 1997--98", CRISIS),
                B.Panel(B.row(B.plot((lambda x: 0.8 - 0.6 * x, CRISIS), w=3.2, h=2.1), D.scales(2.4), D.person(2.2, color=GREY_B), buff=0.8), r"Stiglitz: austerity in the middle of a collapse (schematic)", CRISIS),
                B.Panel(B.row(D.folder(2.4), D.magnifier(1.1), label(r"2003", font_size=120), buff=0.8), r"its own evaluators: Korea's cuts weren't needed", CALM),
                B.Panel(B.row(B.pic("lock", 2.0), B.coins(4, 1.5), label(r"2012", font_size=120, color=CALM), buff=0.8), r"now capital controls can be legitimate", CALM),
            ], tag=tag)
        self.clear_scene()
