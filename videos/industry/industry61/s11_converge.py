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
             "<bookmark mark='a'/> Has any of this made the countries more alike? Start with incomes. In 1990 South Korea's "
             "output per person was about a third of America's; in 2025, almost three-quarters. China's went from a "
             f"twenty-fifth to a third; India's from a twentieth to about an eighth. <bookmark mark='b'/> Japan's fell from "
             "four-fifths of America's to under two-thirds, and Germany's slipped too. The two countries whose states built "
             "heavy industry on purpose caught up fastest, and Japan, which built first, stalled. Whether the policies "
             "caused the catching up is a harder question, and chapter eight showed how hard.",
             base=[rows.axis, hd, src], steps=[VGroup(*rows[4:]), VGroup(*rows[:4])])

    def catch(self):
        C = R["converge"]
        c = stat_cards([(f"x{C['korea']['r25'] / C['korea']['r90']:.1f}", "Korea's income against America's, 1990 to 2025", KR),
                        (f"x{C['china']['r25'] / C['china']['r90']:.1f}", "China's", CN),
                        (f"x{C['india']['r25'] / C['india']['r90']:.1f}", "India's", IN)], y=0.6, size=40, span=12.0)
        src = source("World Bank, World Development Indicators; this series' ratios", size=12)
        beat(self,
             "<bookmark mark='a'/> Measured against where they started, Korea's income relative to America's more than "
             f"doubled, <bookmark mark='b'/> China's rose about {C['china']['r25'] / C['china']['r90']:.0f}-fold, "
             "<bookmark mark='c'/> and India's more than doubled. And steel follows incomes: a country that is building "
             "roads, railways and flats uses a great deal of it, and once it has built them, it needs less. That is the "
             "arc China is on now, and India is at the start of.",
             base=[src], steps=list(c))

    def factories(self):
        F = R["finance"]
        items = [(f"{NAME[k]}", F[k]["jobs"][1], COL[k], f"{F[k]['jobs91']:.0f}% → {F[k]['jobs'][1]:.0f}%") for k in ORDER]
        rows = hbars(items, max_value=45, x0=0.6, top=1.9, row=0.66, length=5.0, size=17, bar_h=0.42)
        hd = tx("Industry's share of jobs, 1991 → latest", 21, WHITE, bold=True).to_edge(UP, buff=0.5)
        src = source("World Bank, World Development Indicators (modelled ILO estimates)", size=12)
        beat(self,
             "<bookmark mark='a'/> On jobs, the countries are converging: industry's share has fallen towards a quarter or "
             "less in the rich ones <bookmark mark='b'/> and risen towards it in China and India. It looks like a phase "
             "that countries pass through on the way to getting rich, and out the other side.",
             base=[rows.axis, hd, src], steps=[VGroup(*rows[:3]), VGroup(*rows[3:])])

    def rules(self):
        lines = [("Japan: its largest steelmaker now buys abroad (U. S. Steel)", JP),
                 ("Korea: the state sold most of POSCO after 1988", KR),
                 ("India: licences gone, markets for money growing", IN),
                 ("America: tariffs, and a golden share in U. S. Steel", US)]
        lines_beat(self,
                   "<bookmark mark='a'/> The rule books are moving too. Japan's largest steelmaker now owns an American one. "
                   "<bookmark mark='b'/> Korea's government sold most of POSCO after 1988. <bookmark mark='c'/> India "
                   "scrapped its licences. <bookmark mark='d'/> And America, the model market economy, put tariffs back at "
                   "its border and took a golden share in a steelmaker: a tool closer to Korea's old rule book than to "
                   "its own.",
                   lines, "POSCO's Form 20-F; the Federal Register")

    def not_(self):
        F = R["finance"]
        lines = [(f"credit: {F['india']['credit'][1]:.0f}% of GDP in India, {F['china']['credit'][1]:.0f}% in China", CASH),
                 (f"exports: {F['us']['exports'][1]:.0f}% of output in America, {F['korea']['exports'][1]:.0f}% in Korea", NEW),
                 ("half the board seats for workers in Germany's large companies", LIVE),
                 ("convergence in incomes, not in institutions", OLD)]
        lines_beat(self,
                   "<bookmark mark='a'/> But the institutions underneath do not converge. Lending is still a fraction of "
                   "output in India and twice output in China. <bookmark mark='b'/> America still sells about a tenth of "
                   "what it makes abroad, Korea nearly half. <bookmark mark='c'/> Germany's large companies still give "
                   "their workers half the seats on the board. <bookmark mark='d'/> Incomes converge; the ways countries "
                   "own, finance and staff their industries, so far, do not. The same furnace will keep sitting inside "
                   "different industries.",
                   lines, "World Bank, World Development Indicators; a reading")

    def lesson_(self):
        C = R["converge"]
        lesson(self, "Convergence, or not",
               [(f"incomes: Korea {C['korea']['r90']:.0f}% → {C['korea']['r25']:.0f}% of America's; China {C['china']['r90']:.0f}% → {C['china']['r25']:.0f}%", KR),
                ("steel follows building: up as countries build, down as they finish", CN),
                ("industry's share of jobs: down in the rich four, up in China and India", LIVE),
                ("institutions do not converge", OLD)],
               "<bookmark mark='a'/> Incomes converge, fastest here in the two countries whose states built industry on "
               "purpose, though this film cannot say how much of that the policy did. <bookmark mark='b'/> Steel follows "
               "building: up as countries build, down as they finish. <bookmark mark='c'/> Industry's share of jobs falls in "
               "the four rich countries and rises in China and India, towards somewhere between a fifth and a third. "
               "<bookmark mark='d'/> And the rule books themselves stay stubbornly different.")
