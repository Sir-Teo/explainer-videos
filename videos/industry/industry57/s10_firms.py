from __future__ import annotations

from videos.industry.industry57.common import *  # noqa: F403


class Firms(VoiceoverScene):
    def construct(self):
        card(self, 8, "What firms and states did", "After the shocks, who built the spare capacity?",
             "Chapter eight. What firms and states did. After 2021 the words of the day were resilience, nearshoring and "
             "friend-shoring. Here is what the money did.", lit=("change", "dollar"))
        self.firms()
        self.construction()
        self.intel()
        self.tsmc()
        self.output()
        self.lesson_()

    def firms(self):
        lines = VGroup(tx("more stock of the parts that stopped production", 19, STOCK, bold=True),
                       tx("a second supplier, often in another country", 19, SAFE, bold=True),
                       tx("final assembly moved to Mexico and Vietnam", 19, MX, bold=True),
                       tx("but the first stages, the minerals and chemicals, mostly stayed", 19, SHOCK, bold=True)
                       ).arrange(DOWN, aligned_edge=LEFT, buff=0.38).move_to([0, 0.2, 0])
        for m in lines:
            fit(m)
        tag = estimate_tag("this series' reading; the intermission showed the trade data", size=12)
        beat(self,
             "<bookmark mark='a'/> Firms did three things. They held more stock of the parts that had stopped them. "
             "<bookmark mark='b'/> They found second suppliers, often in another country. <bookmark mark='c'/> And they moved "
             "final assembly, as the intermission showed, towards Mexico and Vietnam. <bookmark mark='d'/> What moved least "
             "were the first stages: the minerals, chemicals and components that the new factories still bought from the old "
             "places.",
             base=[tag], steps=list(lines))

    def construction(self):
        St = R["states"]
        ser = {"factory construction": ({k: v for k, v in St["mc"].items()}, SAFE)}
        ch = line_chart(ser, x=(2015, 2027), y=(0, 270), xticks=[2015, 2017, 2019, 2021, 2023, 2025, 2027], yticks=[0, 50, 100, 150, 200, 250],
                        xfmt=lambda v: f"{int(v)}", yfmt=lambda v: f"${v:.0f}bn", ylabel="US construction spending on manufacturing, annual rate",
                        width=8.2, height=4.2, center=(-1.0, -0.4))
        m = marker(ch.ax, St["mc_peak"][1], St["mc_peak"][0] / 1000, f"{bn(St['mc_peak'][0] / 1000)}", SAFE, side=UP)
        src = source("Census Bureau, construction spending: manufacturing, via FRED (TLMFGCONS)", size=12)
        beat(self,
             "<bookmark mark='a'/> States paid too. America's spending on building factories ran at about "
             f"{St['mc19']:.0f} billion dollars a year in 2019. After the chips and clean-energy subsidies of 2022 <bookmark mark='b'/> "
             f"it tripled, to a peak of about {St['mc_peak'][0] / 1000:.0f} billion in 2024, and was about {St['mc_last']:.0f} "
             "billion in October 2026. Those laws subsidized chip, battery and solar factories, the industries chapters three "
             "and five showed were most concentrated. Since the peak, as projects were finished or slowed, spending has "
             f"fallen back by about {100 * (1 - St['mc_last'] / (St['mc_peak'][0] / 1000)):.0f} per cent.",
             base=[ch.frame, src], steps=[ch.lines["factory construction"], m])

    def intel(self):
        St = R["states"]
        c = stat_cards([(bn(St["ohio"]), "Intel's first two Ohio fabs, announced January 2022", CHIP),
                        (bn(St["ohio_max"]), "what the site 'could grow to', with eight fabs", CHIP),
                        ("2025", "when production was to 'come online'", STOCK)], y=0.6, size=40, span=12.0)
        src = source("Intel press release, 21 January 2022", size=12)
        beat(self,
             "<bookmark mark='a'/> Two projects show the range. In January 2022 Intel announced two leading-edge chip factories "
             f"in Ohio, costing {St['ohio']:.0f} billion dollars, <bookmark mark='b'/> on a site that could hold eight and "
             f"{St['ohio_max']:.0f} billion of investment. <bookmark mark='c'/> Production, it said, would come online at the end "
             "of 2025. Chapter ten checks.",
             base=[src], steps=list(c))

    def tsmc(self):
        St = R["states"]
        c = stat_cards([(bn(St["az"]), "TSMC's first Arizona fab, announced May 2020, for 2021-2029", NODE),
                        (bn(St["az_now"]), "its planned total investment in the United States, 2026", NODE),
                        (bn(St["grant"], 1), "the federal grant agreed for it", SAFE)], y=0.6, size=40, span=12.0)
        src = source("TSMC, Form 6-K of 15 May 2020; Part 15's Register (TSMC's filings and the CHIPS Act award)", size=12)
        beat(self,
             f"<bookmark mark='a'/> TSMC announced its first Arizona factory in 2020: about {St['az']:.0f} billion dollars over "
             f"nine years, with production targeted for 2024. <bookmark mark='b'/> By 2026 its plans for America had grown to "
             f"{St['az_now']:.0f} billion, <bookmark mark='c'/> helped by a federal grant of up to {St['grant']:.1f} billion. "
             "In this series' reading, moving a chokepoint takes tens of billions and most of a decade, and the most advanced "
             "stage stays where it is until the copy is built.",
             base=[src], steps=list(c))

    def output(self):
        St = R["states"]
        Y, (last, lab) = St["chips_y"], St["chips_last"]
        c = stat_cards([(f"{Y[2019]:.0f}", "2019", GREY_A), (f"{Y[2022]:.0f}", "2022", CHIP), (f"{Y[2025]:.0f}", "2025", CHIP),
                        (f"{last:.0f}", lab, SAFE)], y=0.4, size=44, span=12.0)
        hd = tx("American output of chips and electronic components, index, 2017 = 100", 21, WHITE, bold=True).to_edge(UP, buff=0.6)
        fit(hd)
        src = source("Federal Reserve, industrial production: semiconductors and other electronic components, via FRED (IPG3344S); yearly means", size=12)
        beat(self,
             "<bookmark mark='a'/> Did the money make more chips at home? The Federal Reserve's index of American output of "
             f"chips and electronic components averaged about {Y[2019]:.0f} in 2019, <bookmark mark='b'/> {Y[2022]:.0f} in "
             f"2022, <bookmark mark='c'/> {Y[2025]:.0f} in 2025, <bookmark mark='d'/> and reached {last:.0f} in {lab}. Output "
             "has risen by about a third since the subsidies began, though the index counts every kind of component, not only "
             "the leading-edge chips the laws were written for.",
             base=[hd, src], steps=list(c))

    def lesson_(self):
        lesson(self, "What firms and states did",
               [("firms held more stock and found second suppliers", STOCK),
                ("assembly moved to Mexico and Vietnam; the first stages less", MX),
                ("America's factory building tripled with subsidy", SAFE),
                ("and the boldest promise, Intel's in Ohio, was slowed", CHIP)],
               "So: <bookmark mark='a'/> firms held more stock and found second suppliers. <bookmark mark='b'/> Assembly moved to "
               "Mexico and Vietnam, the first stages much less. <bookmark mark='c'/> America's factory building tripled with "
               "subsidy. <bookmark mark='d'/> And the boldest promise, Intel's in Ohio, was slowed, as chapter ten shows.")
