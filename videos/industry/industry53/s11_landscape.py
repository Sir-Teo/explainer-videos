from __future__ import annotations

from explainer.industry.board_scene import board_beat
from videos.industry.industry53.common import *  # noqa: F403


class Landscape(VoiceoverScene):
    def construct(self):
        card(self, 9, "The landscape, December 2026", "Who are the biggest professional firms, and how profitable are the listed ones?",
             "Chapter nine. The landscape, as of December 2026: the Big Four, the listed firms, and the partnerships that publish "
             "nothing.", lit=("moat", "change"))
        self.big4()
        self.people()
        self.revenue()
        self.margins()
        self.world()
        board_beat(self, PART)
        self.map()

    def big4(self):
        L = R["landscape"]
        items = [(f"{k} ({v[2]})", v[0], BIG4_COL[k], bn(v[0], 1)) for k, v in sorted(L["big4"].items(), key=lambda kv: -kv[1][0])]
        rows = hbars(items, max_value=80, x0=0.2, top=1.6, row=0.85, length=5.6, size=17, bar_h=0.5)
        hd = tx(f"The Big Four's aggregated revenue: {bn(L['big4_rev'], 0)} together", 21, WHITE, bold=True).to_edge(UP, buff=0.6)
        src = source("Deloitte (24 September 2026), PwC (Global Annual Review 2026), EY (October 2026) and KPMG (16 December 2025) "
                     "releases: networks' unaudited sums", size=12)
        b = L["big4"]
        beat(self,
             f"<bookmark mark='a'/> The Big Four took in about {L['big4_rev']:.0f} billion dollars in their latest years. "
             f"Deloitte is the largest, {b['Deloitte'][0]:.1f} billion; <bookmark mark='b'/> then PwC and EY, close together; "
             "<bookmark mark='c'/> and KPMG, the smallest of the four, whose fiscal 2026 figures, by its usual timing, come "
             "out this month.",
             base=[rows.axis, hd, src], steps=[rows[0], rows[1:3], rows[3]])

    def people(self):
        L = R["landscape"]
        items = [(k, v[1] / 1000, BIG4_COL[k], f"{v[1]:,.0f}") for k, v in sorted(L["big4"].items(), key=lambda kv: -kv[1][1])]
        rows = hbars(items, max_value=560, x0=0.2, top=1.6, row=0.85, length=5.6, size=17, bar_h=0.5)
        hd = tx(f"Their people: about {L['big4_people'] / 1e6:.1f} million together", 21, WHITE, bold=True).to_edge(UP, buff=0.6)
        note = tx("Deloitte: 'nearly 500,000'", 14, GREY_B).to_edge(DOWN, buff=1.0)
        src = source("the same releases (headcount at the year end)", size=12)
        beat(self,
             f"<bookmark mark='a'/> Together they employ about {L['big4_people'] / 1e6:.1f} million people: nearly half a "
             "million at Deloitte, four hundred and fifteen thousand at EY, three hundred and seventy thousand at PwC and two "
             "hundred and seventy-six thousand at KPMG. Each is a pyramid of the kind we have been drawing, repeated country by "
             "country: PwC alone counts a hundred and thirty-six.",
             base=[rows.axis, hd, src], steps=[VGroup(rows, note)])

    def revenue(self):
        C = sorted([c for c in R["landscape"]["companies"] if c["revenue"]], key=lambda c: -c["revenue"])
        items = [(c["name"], c["revenue"], GROUP_COL[c["group"]], bn(c["revenue"], 2)) for c in C]
        rows = hbars(items, max_value=80, x0=-0.6, top=2.35, row=0.33, length=6.0, size=13, bar_h=0.22)
        hd = tx("Listed professional firms: revenue, latest fiscal year", 22, WHITE, bold=True).to_edge(UP, buff=0.25)
        key = VGroup(*[VGroup(Dot(radius=0.07, color=GROUP_COL[k]), tx(GROUP_NAME[k], 13, GROUP_COL[k])).arrange(RIGHT, buff=0.06)
                       for k in GROUP_COL]).arrange(RIGHT, buff=0.35).to_edge(DOWN, buff=0.75)
        src = source("SEC company facts (Forms 10-K; fiscal years end in different months)", size=12)
        beat(self,
             f"<bookmark mark='a'/> Among listed firms, Accenture, at {C[0]['revenue']:.0f} billion dollars, is nearly as large "
             "as everything else on this chart put together. <bookmark mark='b'/> Then the engineers and designers, Jacobs and "
             "AECOM, the government consultants, Booz Allen and Parsons, and the specialists: Gartner's research, FTI's crisis and "
             "litigation advice, H&R Block's tax returns, Korn Ferry's executive search.",
             base=[rows.axis, hd, key, src], steps=[rows[0], rows[1:]])

    def margins(self):
        C = sorted([c for c in R["landscape"]["companies"] if c["margin"] is not None], key=lambda c: -c["margin"])
        items = [(c["name"], c["margin"], GROUP_COL[c["group"]], f"{c['margin']:.1f}%") for c in C]
        rows = hbars(items, max_value=30, x0=-0.2, top=2.35, row=0.34, length=5.0, size=13, bar_h=0.22)
        hd = tx("Pre-tax income over revenue, median of the last five years", 21, WHITE, bold=True).to_edge(UP, buff=0.25)
        src = source("Forms 10-K via SEC company facts; this series' medians", size=12)
        g = {c["ticker"]: c for c in C}
        beat(self,
             f"<bookmark mark='a'/> Margins split the trade. Exponent keeps about {g['EXPO']['margin']:.0f} cents of each "
             f"dollar before tax; H&R Block and Gartner about a fifth; Accenture about {g['ACN']['margin']:.0f} cents. "
             "<bookmark mark='b'/> The engineers keep around five cents on the dollar, Jacobs and AECOM among them. The "
             "pattern: the more a firm sells many people's time on large contracts, the thinner the margin; the more it sells "
             "scarce expertise or a brand, the thicker.",
             base=[rows.axis, hd, src], steps=[rows[:5], rows[5:]])

    def world(self):
        W = R["world"]
        col = {"Europe": "#7EC8F5", "Japan": "#FF8FB1", "China": "#E8554E"}
        items = [(n, v, col[g], bn(v, 1) if v >= 1 else bn(v, 2)) for n, v, g in W["rows"]]
        rows = hbars(items, max_value=28, x0=0.9, top=1.95, row=0.72, length=5.2, size=16, bar_h=0.42)
        hd = tx("Beyond America: revenue of leading firms, US$ billion", 21, WHITE, bold=True).to_edge(UP, buff=0.6)
        fine = tx(f"2024: PwC's Chinese firm fined {W['pwc_fine']:.0f} million yuan and suspended for six months over Evergrande",
                  14, "#E8554E").next_to(rows, DOWN, buff=0.35)
        india = tx("India: where Accenture has more of its people than in any other country (Part 54)", 15, "#F6C453",
                   bold=True).next_to(fine, DOWN, buff=0.25)
        for m in (fine, india):
            fit(m)
        src = source("Capgemini (13 Feb 2026); Clifford Chance LLP accounts; NRI results (24 Apr 2026); CICPA ranking for 2023; "
                     "CSRC and Ministry of Finance (13 Sep 2024); Accenture 10-K; at H.10 rates averaged over each fiscal year",
                     size=11)
        beat(self,
             "<bookmark mark='a'/> Outside America the trade has the same shape and its own leaders. In Europe, France's "
             "Capgemini consults and runs clients' systems, much as Accenture does, at about a third of the size; two-thirds of "
             "its people work in what it calls offshore centres, in cheaper countries. <bookmark mark='b'/> And London's law "
             "firms, Clifford Chance among them, sell judgement to the whole world. <bookmark mark='c'/> In Japan, Nomura Research "
             "Institute earns about half its revenue building and running systems for banks, brokers and insurers. In its latest "
             f"year its margin fell from {W['nri_margin24']:.0f} to {W['nri_margin']:.0f} per cent, after it wrote down firms it had "
             "bought in Australia and North America. <bookmark mark='d'/> In China, the profession's own ranking for 2023 put "
             "EY's Chinese firm first, with Lixin, the largest firm outside the Big Four's networks, about level with Deloitte's "
             "and KPMG's. And in 2024 the regulators fined PwC's Chinese firm, suspended it for six months and closed its "
             "Guangzhou office, over its audits of Evergrande's property arm. <bookmark mark='e'/> India sells less of this kind "
             "of advice under its own names; it is where much of the work is done. Accenture has more of its people in India "
             "than in any other country, and Part 54 follows that trade.",
             base=[rows.axis, hd, src], steps=[rows[0], rows[1], rows[2], VGroup(rows[3], rows[4], fine), india])

    def map(self):
        names = [("Law", "Kirkland & Ellis, Latham & Watkins; London's Magic Circle; King & Wood Mallesons in China", CLIENT),
                 ("Strategy", "McKinsey, Boston Consulting Group, Bain: private partnerships that publish no accounts", PARTNER),
                 ("Audit beyond the four", "BDO, Grant Thornton, RSM, Crowe, Forvis Mazars: networks for mid-sized companies", AUDIT),
                 ("Engineering and design", "Jacobs, AECOM, WSP, Arup: infrastructure's thinking end", ADVICE),
                 ("Search", "Korn Ferry, Heidrick & Struggles, Spencer Stuart, Egon Zehnder: hiring the bosses", ASSOC)]
        g = VGroup(*[VGroup(tx(n, 17, c, bold=True), tx(d, 14, GREY_A)).arrange(RIGHT, buff=0.3) for n, d, c in names]
                   ).arrange(DOWN, aligned_edge=LEFT, buff=0.38).move_to([0, 0.1, 0])
        for row in g:
            fit(row)
        tag = estimate_tag("this series' map: names and descriptions are this series' reading; no figures shown", size=12)
        beat(self,
             "<bookmark mark='a'/> Last, the firms that publish little or nothing. The largest law firms are American, with "
             "London's Magic Circle and China's King and Wood Mallesons among their peers. <bookmark mark='b'/> The strategy "
             "consultancies are private partnerships. <bookmark mark='c'/> Behind the Big Four come networks that audit "
             "mid-sized companies. <bookmark mark='d'/> Engineers design what the contractors of Part 24 build, "
             "<bookmark mark='e'/> and search firms hire the people who hire everyone else.",
             base=[tag], steps=list(g))
