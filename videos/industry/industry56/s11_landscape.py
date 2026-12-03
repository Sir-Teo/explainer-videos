from __future__ import annotations

from videos.industry.industry56.common import *  # noqa: F403


def _cur(c) -> str:
    return {"CNY": "RMB ", "CAD": "C$"}.get(c["currency"], "$")


class Landscape(VoiceoverScene):
    def construct(self):
        card(self, 9, "Policy and the landscape, December 2026", "Who pays, and who is building the equipment?",
             "Chapter nine. Policy and the landscape, as of December 2026. Almost every part of this industry has been shaped by "
             "a government: its subsidies, its tariffs or its plans.", lit=("moat", "change"))
        self.law()
        self.revenue()
        self.margins()
        self.map()

    def law(self):
        L = R["landscape"]
        lines = VGroup(tx(f"{L['ira']}: the Inflation Reduction Act's credits: for clean power produced, and for parts made in America", 18, GOOD, bold=True),
                       tx("July 2025: Congress ends the power credit for new wind and solar", 18, COST, bold=True),
                       tx(f"projects started after 4 July 2026 must be in service by the end of {L['term']}", 18, SOLAR, bold=True),
                       tx("the credit for American-made parts continues, with new limits on foreign entities", 18, WIND, bold=True)
                       ).arrange(DOWN, aligned_edge=LEFT, buff=0.38).move_to([0.6, 0.2, 0])
        for m in lines:
            fit(m, 11.6)
        sc = draw.scales(1.4).move_to([-5.8, 1.8, 0])
        src = source("26 U.S.C. 45Y and its notes (Cornell's Legal Information Institute); First Solar, Form 10-K for 2025", size=12)
        beat(self,
             f"<bookmark mark='a'/> In America the Inflation Reduction Act of {L['ira']} paid for clean electricity by the "
             "kilowatt-hour and for American-made parts by the watt. <bookmark mark='b'/> In July 2025 Congress changed course: "
             "the law it passed ends the production credit for new wind and solar farms. <bookmark mark='c'/> Projects whose "
             f"construction begins after 4 July 2026 get it only if they are in service by the end of {L['term']}. "
             "<bookmark mark='d'/> The credit for parts made in America continues, with new limits on foreign entities.",
             base=[sc, src], steps=list(lines))

    def revenue(self):
        C = sorted([c for c in R["landscape"]["companies"] if c["revenue"] and c["currency"] == "USD"], key=lambda c: -c["revenue"])
        items = [(c["name"], c["revenue"], GROUP_COL[c["group"]], f"{_cur(c)}{c['revenue']:,.1f}bn") for c in C]
        rows = hbars(items, max_value=100, x0=-0.4, top=2.7, row=0.215, length=6.0, size=11, bar_h=0.15)
        hd = tx("Revenue, latest fiscal year (US$)", 21, WHITE, bold=True).to_edge(UP, buff=0.2)
        key = VGroup(*[VGroup(Dot(radius=0.07, color=GROUP_COL[k]), tx(GROUP_NAME[k], 12, GROUP_COL[k])).arrange(RIGHT, buff=0.06)
                       for k in GROUP_COL]).arrange(RIGHT, buff=0.25).to_edge(DOWN, buff=0.7)
        fit(key)
        src = source("SEC company facts (Forms 10-K, 20-F and 40-F); Cameco reports in Canadian dollars and is not shown", size=12)
        g = {c["ticker"]: c for c in C}
        beat(self,
             f"<bookmark mark='a'/> By revenue, Tesla, {g['TSLA']['revenue']:.0f} billion dollars, and GE Vernova, "
             f"{g['GEV']['revenue']:.0f} billion, lead the listed American companies, with the utilities Southern, NextEra and "
             "Constellation and the developer AES. <bookmark mark='b'/> The specialists, solar makers, trackers, storage, "
             "lithium, hydrogen and small reactors, are a few billion or less each.",
             base=[rows.axis, hd, key, src], steps=[rows[:6], rows[6:]])

    def margins(self):
        C = sorted([c for c in R["landscape"]["companies"] if c["margin"] is not None], key=lambda c: -c["margin"])
        items = [(c["name"], max(min(c["margin"], 45), -45), GROUP_COL[c["group"]], f"{c['margin']:+.0f}%") for c in C]
        rows = hbars(items, max_value=48, x0=-0.4, top=2.7, row=0.215, length=4.4, size=11, bar_h=0.15)
        hd = tx("Pre-tax income over revenue, median of the last three years (bars capped at 45%)", 20, WHITE, bold=True).to_edge(UP, buff=0.2)
        fit(hd)
        src = source("Forms 10-K, 20-F and 40-F via SEC company facts; this series' medians", size=12)
        g = {c["ticker"]: c for c in C}
        beat(self,
             f"<bookmark mark='a'/> The margins split the industry in two. Chile's SQM, over its lithium boom years, kept "
             f"{g['SQM']['margin']:.0f} cents of pre-tax profit on the dollar; First Solar, with its credits, "
             f"{g['FSLR']['margin']:.0f}; NextEra {g['NEE']['margin']:.0f}; the tracker maker {g['NXT']['margin']:.0f}; the "
             "nuclear operators and suppliers fourteen to nineteen. <bookmark mark='b'/> Below the line: Canadian Solar and the "
             "polysilicon maker Daqo, SolarEdge, Albemarle in the lithium bust, the rooftop installer Sunrun, and the makers of "
             "chargers, fuel cells and small reactors, several of them losing more than they sell. In this "
             "series' reading, the money is in owning regulated assets and protected factories, not in making the commodity "
             "parts.",
             base=[rows.axis, hd, src], steps=[rows[:9], rows[9:]])

    def map(self):
        names = [("Solar", "LONGi, Tongwei, JinkoSolar, Trina, JA Solar, Canadian Solar, First Solar", SOLAR),
                 ("Wind", "Vestas, Siemens Gamesa, Goldwind, Envision, Mingyang, GE Vernova", WIND),
                 ("Batteries", "CATL, BYD, LG Energy Solution, Panasonic, Samsung SDI, Tesla", BATT),
                 ("Grid", "Hitachi Energy, Siemens Energy, GE Vernova, Schneider Electric, Eaton", GAS),
                 ("Developers", "NextEra, Iberdrola, Enel, Ørsted, Brookfield, Adani Green, AES", "#9FE0D0"),
                 ("Nuclear", "EDF, Rosatom, KHNP, Westinghouse, Constellation, Cameco, NuScale", NUC)]
        g = VGroup(*[VGroup(tx(n, 17, c, bold=True), tx(d, 14, GREY_A)).arrange(RIGHT, buff=0.3) for n, d, c in names]
                   ).arrange(DOWN, aligned_edge=LEFT, buff=0.36).move_to([0, 0.1, 0])
        for row in g:
            fit(row)
        tag = estimate_tag("this series' map: names are this series' selection; no figures shown", size=12)
        beat(self,
             "<bookmark mark='a'/> And the map, including the many makers not listed in America. Solar's largest makers, most "
             "of them Chinese. <bookmark mark='b'/> Wind's, European and Chinese. <bookmark mark='c'/> Batteries', led by "
             "China's CATL and BYD and Korea's and Japan's makers. <bookmark mark='d'/> The grid's equipment makers. "
             "<bookmark mark='e'/> The developers who own the farms. <bookmark mark='f'/> And the builders and operators of "
             "reactors.",
             base=[tag], steps=list(g))
