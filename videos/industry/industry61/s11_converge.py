from __future__ import annotations

from videos.industry.industry61.common import *  # noqa: F403

ORDER = ("us", "germany", "japan", "korea", "china", "india")


class Converge(VoiceoverScene):
    def construct(self):
        card(self, 9, "Convergence, or not", "Are the five countries' industries becoming alike?",
             "Chapter nine. Convergence, or not. Are the rule books, and the countries, becoming alike?", lit=("change",))
        self.incomes()
        self.catch()
        self.factories()
        self.rules()
        self.not_()
        self.lesson_()

    def incomes(self):
        C = R["converge"]
        items = []
        for k in ORDER[1:]:
            items.append((f"{NAME[k]}, 1990", C[k]["r90"], OLD, f"{C[k]['r90']:.0f}%"))
            items.append((f"{NAME[k]}, 2025", C[k]["r25"], COL[k], f"{C[k]['r25']:.0f}%"))
        rows = hbars(items, max_value=110, x0=0.6, top=2.4, row=0.44, length=5.0, size=15, bar_h=0.3)
        hd = tx("GDP per person as a share of America's (PPP)", 21, WHITE, bold=True).to_edge(UP, buff=0.3)
        src = source("World Bank, World Development Indicators (NY.GDP.PCAP.PP.KD, constant 2021 international dollars)", size=12)
        beat(self,
             f"<bookmark mark='a'/> Start with incomes. In 1990 South Korea's output per person was {C['korea']['r90']:.0f} "
             f"per cent of America's; in 2025, {C['korea']['r25']:.0f}. China's went from {C['china']['r90']:.0f} to "
             f"{C['china']['r25']:.0f}; India's from {C['india']['r90']:.0f} to {C['india']['r25']:.0f}. "
             f"<bookmark mark='b'/> Japan's fell from {C['japan']['r90']:.0f} to {C['japan']['r25']:.0f}, and Germany's from "
             f"{C['germany']['r90']:.0f} to {C['germany']['r25']:.0f}. In this series' reading, the countries that built "
             "heavy industry on purpose caught up fastest, and Japan, which built first, stalled.",
             base=[rows.axis, hd, src], steps=[VGroup(*rows[4:]), VGroup(*rows[:4])])

    def catch(self):
        C = R["converge"]
        c = stat_cards([(f"x{C['korea']['r25'] / C['korea']['r90']:.1f}", "Korea's income against America's, 1990 to 2025", KR),
                        (f"x{C['china']['r25'] / C['china']['r90']:.1f}", "China's", CN),
                        (f"x{C['india']['r25'] / C['india']['r90']:.1f}", "India's", IN)], y=0.6, size=40, span=12.0)
        src = source("World Bank, World Development Indicators; this series' ratios", size=12)
        beat(self,
             "<bookmark mark='a'/> Measured as a multiple of where they started: Korea's income relative to America's more "
             f"than doubled, <bookmark mark='b'/> China's rose about {C['china']['r25'] / C['china']['r90']:.0f}-fold, "
             f"<bookmark mark='c'/> India's {C['india']['r25'] / C['india']['r90']:.1f}-fold. In this series' reading, "
             "steel follows incomes: a country building roads, rail and flats uses a great deal of it, and then needs less.",
             base=[src], steps=list(c))

    def factories(self):
        F = R["finance"]
        items = [(f"{NAME[k]}", F[k]["jobs"][1], COL[k], f"{F[k]['jobs91']:.0f}% → {F[k]['jobs'][1]:.0f}%") for k in ORDER]
        rows = hbars(items, max_value=45, x0=0.6, top=1.9, row=0.66, length=5.0, size=17, bar_h=0.42)
        hd = tx("Industry's share of jobs, 1991 → latest", 21, WHITE, bold=True).to_edge(UP, buff=0.5)
        src = source("World Bank, World Development Indicators (modelled ILO estimates)", size=12)
        beat(self,
             "<bookmark mark='a'/> On jobs, the countries are converging: industry's share has fallen towards a quarter "
             "or less in the rich ones and risen towards it in China and India. <bookmark mark='b'/> In this series' "
             "reading, countries pass through a factory phase on the way to getting rich, and out the other side.",
             base=[rows.axis, hd, src], steps=[VGroup(*rows[:3]), VGroup(*rows[3:])])

    def rules(self):
        lines = [("Japan: its largest steelmaker now buys abroad (U. S. Steel)", JP),
                 ("Korea: the state sold most of POSCO after 1988", KR),
                 ("India: licences gone, markets for money growing", IN),
                 ("America: tariffs and subsidies back in the rule book", US)]
        lines_beat(self,
                   "<bookmark mark='a'/> The rule books are moving too, in this series' reading. Japan's largest steelmaker "
                   "now buys abroad. <bookmark mark='b'/> Korea's government sold most of POSCO after 1988. "
                   "<bookmark mark='c'/> India scrapped its licences. <bookmark mark='d'/> And America, the model market "
                   "economy, has put tariffs and factory subsidies back into its own rule book.",
                   lines, "this series' reading; POSCO's Form 20-F")

    def not_(self):
        F = R["finance"]
        lines = [(f"credit: {F['india']['credit'][1]:.0f}% of GDP in India, {F['china']['credit'][1]:.0f}% in China", CASH),
                 (f"exports: {F['us']['exports'][1]:.0f}% of output in America, {F['korea']['exports'][1]:.0f}% in Korea", NEW),
                 ("half the board seats for workers in Germany's large companies", LIVE),
                 ("convergence in incomes, not in institutions", OLD)]
        lines_beat(self,
                   f"<bookmark mark='a'/> But not everything converges. Credit is {F['india']['credit'][1]:.0f} per cent of "
                   f"output in India and {F['china']['credit'][1]:.0f} in China. <bookmark mark='b'/> America exports "
                   f"{F['us']['exports'][1]:.0f} per cent of what it makes, Korea {F['korea']['exports'][1]:.0f}. "
                   "<bookmark mark='c'/> Germany's large companies still give workers half their board seats. <bookmark mark='d'/> Incomes converge; "
                   "institutions, so far, do not. The same furnace will keep sitting inside different industries.",
                   lines, "World Bank, World Development Indicators; this series' reading")

    def lesson_(self):
        C = R["converge"]
        lesson(self, "Convergence, or not",
               [(f"incomes: Korea {C['korea']['r90']:.0f}% → {C['korea']['r25']:.0f}% of America's; China {C['china']['r90']:.0f}% → {C['china']['r25']:.0f}%", KR),
                ("steel follows building: up as countries build, down as they finish", CN),
                ("industry's share of jobs: down in the rich four, up in China and India", LIVE),
                ("institutions do not converge", OLD)],
               "So: <bookmark mark='a'/> incomes converge, and fastest here in the two countries whose states built "
               "industry on purpose; this film cannot say how much of that the policy did. "
               "<bookmark mark='b'/> Steel follows building: up as countries build, down as they finish. "
               "<bookmark mark='c'/> Industry's share of jobs falls in the four rich countries and rises in China and "
               "India, towards between a fifth and a third. <bookmark mark='d'/> And "
               "institutions, the rule books themselves, do not converge.")
