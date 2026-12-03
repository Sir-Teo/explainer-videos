from __future__ import annotations

from videos.industry.industry57.common import *  # noqa: F403


class Firms(VoiceoverScene):
    def construct(self):
        card(self, 8, "What firms and states did", "After the shocks, who built the spare capacity?",
             "Chapter eight. What firms and states did. After 2021 the words of the day were resilience, nearshoring and "
             "friend-shoring: making things closer to home, or in friendly countries. What did the money actually do?",
             lit=("change", "dollar"))
        self.firms()
        self.construction()
        self.intel()
        self.tsmc()
        self.abroad()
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
             "<bookmark mark='a'/> States paid too, and America's figures show it best. Its spending on building factories "
             f"ran at about {St['mc19']:.0f} billion dollars a year in 2019. After the chip and clean-energy subsidy laws of "
             "2022 <bookmark mark='b'/> it tripled, peaking in 2024. Those laws paid for chip, battery and solar factories, the "
             "stages chapter three showed were most concentrated. Since the peak, as projects were finished or slowed, "
             f"spending has fallen back by about {100 * (1 - St['mc_last'] / (St['mc_peak'][0] / 1000)):.0f} per cent.",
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
             "Moving a chokepoint takes tens of billions and most of a decade, and until the copy is built, the most advanced "
             "stage stays where it was.",
             base=[src], steps=list(c))

    def abroad(self):
        A = R["states"]["abroad"]
        c = stat_cards([(bn(A["jp_usd"]), "Japan: chip-plant fund, 2022-2030", NODE),
                        (bn(A["de_usd"], 1), "Germany: aid for TSMC's Dresden fab", STOCK),
                        (bn(A["cn_usd"]), "China: third state chip fund, 2024", CN),
                        (bn(A["in_usd"]), "India: chip and display programme", SAFE)], y=0.6, size=36, span=12.6)
        note = tx("in their own money: 2.2 trillion yen; 5 billion euros; 344 billion yuan; 76,000 crore rupees. "
                  "In dollars at 2025's average exchange rates", 15, GREY_B).move_to([0, -1.5, 0])
        fit(note)
        src = source("NEDO (Japan); TSMC, Form 20-F for 2025; China Construction Bank, HKEX filing, 27 May 2024; India's Press "
                     "Information Bureau, 2021 and 2024; Federal Reserve H.10 (Parts 15 and 56)", size=12)
        beat(self,
             "<bookmark mark='a'/> America was not alone. Japan budgeted the equivalent of about "
             f"{A['jp_usd']:.0f} billion dollars for chip plants through 2030, TSMC's Japanese venture among them. "
             "<bookmark mark='b'/> Germany agreed five billion euros of aid for TSMC's plant in Dresden. "
             "<bookmark mark='c'/> China set up a third state chip fund in 2024, its capital to be paid in over ten years. "
             "<bookmark mark='d'/> And India offered to pay up to half the cost of a fab, and approved one in Gujarat, built "
             "by Tata with a partner, PSMC. Each government looked at the same table as chapter three, and each decided that "
             "a chokepoint abroad was worth paying to copy at home.",
             base=[note, src], steps=list(c))

    def output(self):
        St = R["states"]
        Y, (last, lab) = St["chips_y"], St["chips_last"]
        c = stat_cards([(f"{Y[2019]:.0f}", "2019", GREY_A), (f"{Y[2022]:.0f}", "2022", CHIP), (f"{Y[2025]:.0f}", "2025", CHIP),
                        (f"{last:.0f}", lab, SAFE)], y=0.4, size=44, span=12.0)
        hd = tx("American output of chips and electronic components, index, 2017 = 100", 21, WHITE, bold=True).to_edge(UP, buff=0.6)
        fit(hd)
        src = source("Federal Reserve, industrial production: semiconductors and other electronic components, via FRED (IPG3344S); yearly means", size=12)
        beat(self,
             "<bookmark mark='a'/> Did the money make more chips in America? Take the Federal Reserve's index of the country's "
             "output of chips and electronic components, <bookmark mark='b'/> which averaged "
             f"{Y[2022]:.0f} in 2022, the year of the laws. <bookmark mark='c'/> It kept climbing, <bookmark mark='d'/> to "
             f"{last:.0f} in {lab}: about a third more. But the index counts every kind of component, from the humblest "
             "to the newest, so it cannot say whether the leading-edge chips the laws were written for have moved at all. "
             "That answer will come from the new fabs themselves, as they reach full output.",
             base=[hd, src], steps=list(c))

    def lesson_(self):
        lesson(self, "What firms and states did",
               [("firms held more stock and found second suppliers", STOCK),
                ("assembly moved to Mexico and Vietnam; the first stages less", MX),
                ("states paid for copies at home: America, Japan, Europe, China, India", SAFE),
                ("and the boldest promise, Intel's in Ohio, was slowed", CHIP)],
               "What changed after the shocks? <bookmark mark='a'/> Firms held more stock and found second suppliers. "
               "<bookmark mark='b'/> Assembly moved to Mexico and Vietnam, the first stages much less. <bookmark mark='c'/> "
               "Governments, America's and many others, paid for copies of the chokepoints at home. <bookmark mark='d'/> And "
               "the boldest promise, Intel's in Ohio, was slowed, as chapter ten shows.")
