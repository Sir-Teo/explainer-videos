from __future__ import annotations

from explainer.industry.board_scene import board_beat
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
        self.abroad()
        board_beat(self, PART)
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
             "<bookmark mark='a'/> The margins split the industry in two. At the top, keeping a fifth or more of each dollar "
             "as profit before tax: Chile's SQM over its lithium boom years, First Solar with its credits, NextEra, which owns "
             "a regulated utility and farms sold under long contracts, and the tracker maker Nextpower, with the nuclear "
             "operators and suppliers close behind. <bookmark mark='b'/> Below the line: Canadian Solar and the polysilicon "
             "maker Daqo, SolarEdge, Albemarle in the lithium bust, the rooftop installer Sunrun, and the makers of chargers, "
             "fuel cells and small reactors, several of them losing more than they sell. The pattern is plain: the money is in "
             "owning regulated assets and protected factories, not in making the parts that anyone can buy from China.",
             base=[rows.axis, hd, src], steps=[rows[:9], rows[9:]])

    def abroad(self):
        L = R["landscape"]
        A = L["abroad"]
        rows = [["region", "company", "what it makes", "revenue", "kept before tax"]]
        for c in A:
            m = f"{c['margin']:.0f}%" if c["margin"] is not None else "n/a"
            rows.append([c["region"], c["name"], c["makes"], f"${c['rev']:.1f}bn", m + (" *" if c["name"] == "Panasonic Energy" else "")])
        t = ctable(rows, col_x=[-6.5, -4.6, -1.7, 2.6, 4.6], top=2.3, row_h=0.52, size=15,
                   colors=[GREY_A, WHITE, GREY_A, SOLAR, GOOD])
        hd = tx("The leaders outside America, latest fiscal year, in US dollars", 20, WHITE, bold=True).to_edge(UP, buff=0.35)
        foot = tx("* Panasonic's Energy segment reports operating profit, not profit before tax; converted at 2025's average exchange rates",
                  12, GREY_B).to_edge(DOWN, buff=0.62)
        fit(foot)
        src = source("CATL and Vestas Annual Reports 2025; Siemens Energy results FY2025; LG Energy Solution 2025 accounts; Panasonic "
                     "results FY2026; JinkoSolar and ReNew Forms 20-F; FRED H.10 annual averages", size=11)
        cat, jks, enr, vws, lg, pan, rnw = A
        beat(self,
             "<bookmark mark='a'/> None of that covers most of the world's equipment, because most of its makers are not "
             "listed in America. So here are the leaders of the other regions, from their own reports, in dollars. In China, "
             f"CATL, the largest maker of battery cells, took in about {cat['rev']:.0f} billion dollars in 2025 and kept about a "
             "fifth of it as profit before tax, <bookmark mark='b'/> while JinkoSolar, like the rest of China's solar makers, "
             "lost money. Both make the kind of product that learns fastest, by the million in factories; but the battery "
             "leader keeps a fifth of what it sells, while the panel makers have handed their savings on to their customers. "
             "<bookmark mark='c'/> In "
             "Europe, Siemens Energy, whose grid business grew while its wind arm lost money, <bookmark mark='d'/> and Vestas, "
             "which calls itself the market leader in onshore wind, each kept five or six cents in the dollar. <bookmark mark='e'/> In Korea, "
             "LG Energy Solution kept less than two. Its operating profit was smaller than the American manufacturing credit it "
             "booked for cells made in its American plants: without that subsidy it would have lost money making batteries. "
             "<bookmark mark='f'/> In Japan, Panasonic's battery business kept about seven. <bookmark mark='g'/> And in India, "
             f"ReNew, which owns about {L['rnw_gw']:.0f} gigawatts of wind and solar farms and now makes its own panels, kept "
             "about ten cents in the dollar, after almost half of its revenue went on finance costs, the interest and charges "
             "on its debt: chapter three's cost of capital, in one company's accounts.",
             base=[t[0], hd, foot, src], steps=list(t[1:]))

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
             "<bookmark mark='a'/> Put the leading names on one page, listed or not, and the geography is plain. Solar's "
             "largest makers are nearly all Chinese, with First Solar the American exception. <bookmark mark='b'/> Wind's are "
             "European and Chinese. <bookmark mark='c'/> Batteries are led by China's CATL and BYD, with Korea's and Japan's "
             "makers behind them. <bookmark mark='d'/> The grid's equipment comes from Europe, Japan and America. "
             "<bookmark mark='e'/> The developers who own the farms are spread across every region, from "
             "Spain's Iberdrola to India's Adani Green. <bookmark mark='f'/> And reactors are designed and built by a few state-backed champions in France, "
             "Russia and Korea, with America's Westinghouse.",
             base=[tag], steps=list(g))
