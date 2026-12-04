from __future__ import annotations

from explainer.industry.board_scene import board_beat
from videos.industry.industry50.common import *  # noqa: F403


class Landscape(VoiceoverScene):
    def construct(self):
        card(self, 9, "The landscape, December 2026", "Who runs America's hospitals and clinics, and who runs the world's?",
             "Chapter nine. The landscape, as of December 2026: America's listed operators, the hospitals they do not own, the "
             "leading groups abroad, and who owns the hospitals of China and Japan.", lit=("moat", "change"))
        self.revenue()
        self.margins()
        self.people()
        self.nonprofits()
        self.abroad()
        self.owners()
        board_beat(self, PART)
        self.names()

    def revenue(self):
        C = sorted([c for c in R["landscape"]["companies"] if c["revenue"]], key=lambda c: -c["revenue"])
        items = [(c["name"], c["revenue"], GROUP_COL[c["group"]], bn(c["revenue"])) for c in C]
        rows = hbars(items, max_value=80, x0=-1.0, top=2.25, row=0.42, length=6.4, size=14, bar_h=0.27)
        hd = tx("Revenue, 2025", 22, WHITE, bold=True).to_edge(UP, buff=0.3)
        key = VGroup(*[VGroup(Dot(radius=0.07, color=GROUP_COL[k]), tx(GROUP_NAME[k], 13, GROUP_COL[k])).arrange(RIGHT, buff=0.06)
                       for k in GROUP_COL]).arrange(RIGHT, buff=0.35).to_edge(DOWN, buff=0.75)
        src = source("SEC company facts (Forms 10-K)", size=12)
        g = {c["ticker"]: c for c in C}
        beat(self,
             f"<bookmark mark='a'/> Among listed companies HCA stands alone: {g['HCA']['revenue']:.0f} billion dollars of revenue in "
             f"2025, then Tenet at {g['THC']['revenue']:.0f}, Universal Health Services, DaVita and Community Health Systems. "
             "<bookmark mark='b'/> Below them come specialists: rehabilitation hospitals, nursing homes, behavioural health and "
             f"staffing. Even HCA's whole revenue is under {R['landscape']['hca_share'] + 0.4:.0f} per cent of what America spends on "
             f"hospital care, and the five listed hospital systems together come to about one dollar in "
             f"{100 / R['landscape']['listed_share']:.0f}. Hospitals compete town by town, and no company is large nationally.",
             base=[rows.axis, hd, key, src], steps=[rows[:5], rows[5:]])

    def margins(self):
        C = sorted([c for c in R["landscape"]["companies"] if c["margin"] is not None], key=lambda c: -c["margin"])
        items = [(c["name"], c["margin"], GROUP_COL[c["group"]], f"{c['margin']:.0f}%") for c in C]
        rows = hbars(items, max_value=16, x0=-1.0, top=2.25, row=0.42, length=6.2, size=14, bar_h=0.27)
        hd = tx("Pre-tax income over revenue, median of the last five years", 21, WHITE, bold=True).to_edge(UP, buff=0.3)
        src = source("Forms 10-K via SEC company facts; this series' medians", size=12)
        g = {c["ticker"]: c for c in C}
        beat(self,
             f"<bookmark mark='a'/> Margins are thin next to the toll collectors of the last two parts. HCA kept a median "
             f"{g['HCA']['margin']:.0f} cents of pre-tax profit per revenue dollar over five years, with Encompass and Acadia close "
             "behind; <bookmark mark='b'/> DaVita, Tenet, Universal Health and Ensign about a dime; Community Health Systems "
             "about three. A card network or an exchange keeps more than half of each dollar as profit: hospitals are a business of "
             "many people and thin margins.",
             base=[rows.axis, hd, src], steps=[rows[:4], rows[4:]])

    def people(self):
        P = R["landscape"]["pay"]
        grp = {c["name"]: c["group"] for c in R["landscape"]["companies"]}
        items = [(n, v, GROUP_COL[grp[n]], f"{v:.0f}%") for n, v in sorted(P.items(), key=lambda kv: -kv[1])]
        rows = hbars(items, max_value=60, x0=-0.6, top=1.9, row=0.55, length=6.0, size=16, bar_h=0.34)
        hd = tx("Salaries, wages and benefits over revenue, 2025", 22, WHITE, bold=True).to_edge(UP, buff=0.4)
        src = source("Forms 10-K via SEC company facts; this series' ratios", size=12)
        v = sorted(P.values())
        beat(self,
             "<bookmark mark='a'/> Where does the money go? Mostly to people. Every hospital company that reports its pay bill spends "
             f"between {v[0]:.0f} and {v[-1]:.0f} cents of each revenue dollar on salaries, wages and benefits. <bookmark mark='b'/> "
             "The rehabilitation and behavioural hospitals, where care is mostly time with therapists and nurses, spend the most. "
             "A hospital is a labour business before it is anything else, and its prices have to follow wages.",
             base=[rows.axis, hd, src], steps=[rows[:2], rows[2:]])

    def nonprofits(self):
        names = [("Kaiser Permanente", "insurer, hospitals and doctors in one, non-profit", IN),
                 ("CommonSpirit, Ascension, Providence", "large Catholic and other non-profit systems", MEDICAID),
                 ("Mayo Clinic, Cleveland Clinic", "academic centres that draw patients from everywhere", STOCK),
                 ("public and county hospitals", "the safety net for the uninsured", MEDICARE),
                 ("Optum (UnitedHealth)", "an insurer that employs doctors: Part 51", PRIVATE)]
        g = VGroup(*[VGroup(tx(n, 18, c, bold=True), tx(d, 14, GREY_A)).arrange(RIGHT, buff=0.3) for n, d, c in names]
                   ).arrange(DOWN, aligned_edge=LEFT, buff=0.38).move_to([0, 0.1, 0])
        for row in g:
            if row.width > 12.8:
                row.scale_to_fit_width(12.8)
        tag = estimate_tag("our map; descriptions are our reading; these do not file 10-Ks and no figures are shown", size=12)
        beat(self,
             "<bookmark mark='a'/> So most of America's hospital spending goes to hospitals no listed company owns. Kaiser "
             "Permanente is an insurer, a hospital system and a doctors' group in one. <bookmark mark='b'/> Large non-profit systems, "
             "many of them Catholic, run hospitals across dozens of states. <bookmark mark='c'/> Academic centres such as Mayo and the "
             "Cleveland Clinic draw patients from everywhere. <bookmark mark='d'/> Public and county hospitals are the safety net. "
             "<bookmark mark='e'/> And insurers have bought doctors' practices, which Part 51 follows.",
             base=[tag], steps=list(g))

    def abroad(self):
        A = R["landscape"]["abroad"]
        rows = [["", "home", "revenue", "kept", "measure"]] + [
            [a["name"] + (", for scale" if a["name"] == "HCA Healthcare" else ""), a["where"], f"${a['revenue']:.2f}bn",
             f"{a['margin']:.0f}%", a["measure"]] for a in A]
        cl = [[None] * 5] + [[c, None, None, None, None] for c in (HOSP, PRIVATE, IN)]
        t = table(rows, col_x=[-5.6, -1.9, 0.6, 2.9, 4.4], top=1.7, row_h=0.7, size=18, colors=cl)
        hd = tx("Hospital groups abroad, in dollars", 22, WHITE, bold=True).to_edge(UP, buff=0.5)
        note = tx("HCA: pre-tax income, 2025; Helios: EBIT before special items, 2025; Apollo: healthcare services EBITDA, year to "
                  "March 2026", 13, GREY_B).to_edge(DOWN, buff=0.95)
        src = source("Fresenius, full-year release 2025; Apollo Hospitals, Q4 FY2026 results filed with the NSE; HCA, Form 10-K; "
                     "2025 average exchange rates (Federal Reserve, H.10)", size=11)
        O = R["landscape"]["owners"]
        beat(self,
             "<bookmark mark='a'/> Abroad, hospital groups report in their own currencies and their own measures of profit; we "
             "convert at 2025's average rates. <bookmark mark='b'/> HCA is here for scale. <bookmark mark='c'/> Helios, owned by "
             f"Germany's Fresenius, runs about {O['helios_n']:.0f} hospitals in Germany and Spain, and Fresenius calls it the leading "
             "private operator in both. It took in about fifteen billion dollars and kept about a tenth as operating profit before "
             "one-off items. <bookmark mark='d'/> India's Apollo Hospitals is a tenth of that size in dollars, with about eight "
             "thousand beds. It kept about a quarter of its hospital revenue as EBITDA: earnings before interest, tax, depreciation "
             "and amortization, which leaves out the wear on buildings and machines, so it reads higher than the other two. "
             "<bookmark mark='e'/> The measures differ, but the shape holds abroad: nowhere does a hospital group keep the half or "
             "more that a toll collector keeps.",
             base=[hd, src], steps=list(t) + [note])

    def owners(self):
        O = R["landscape"]["owners"]
        cn = O["cn_public"] + O["cn_private"]
        rows = [["", "hospitals", "run by the state or public bodies", "their share of beds"],
                ["China, end of 2024", f"{cn:,.0f}", f"{100 * O['cn_public'] / cn:.0f}%", f"{O['cn_public_beds']:.0f}%"],
                ["Japan, October 2024", f"{O['jp_n']:,.0f}", f"{100 * O['jp_public'] / O['jp_n']:.0f}%", f"{O['jp_public_beds']:.0f}%"]]
        cl = [[None] * 4, [OUT, None, None, None], [MEDICARE, None, None, None]]
        t = table(rows, col_x=[-5.8, -2.4, 0.0, 4.0], top=1.6, row_h=0.8, size=18, colors=cl)
        hd = tx("Who owns the hospitals of China and Japan", 22, WHITE, bold=True).to_edge(UP, buff=0.5)
        note = VGroup(tx(f"China: public hospitals took {O['cn_public_adm']:.0f}% of admissions in 2024", 17, OUT, bold=True),
                      tx(f"Japan: private medical corporations ran {100 * O['jp_mc'] / O['jp_n']:.0f}% of hospitals, with "
                         f"{O['jp_mc_beds']:.0f}% of beds", 17, MEDICARE, bold=True)).arrange(DOWN, buff=0.22).to_edge(DOWN, buff=1.0)
        src = source("National Health Commission of China, statistical bulletin 2024; Japan's Ministry of Health, Labour and Welfare, "
                     "Survey of Medical Institutions 2024", size=11)
        beat(self,
             "<bookmark mark='a'/> Who owns the hospitals elsewhere? China's and Japan's health ministries count them by owner. "
             "<bookmark mark='b'/> China had nearly thirty-nine thousand hospitals at the end of 2024. Fewer than a third were "
             "public, but those are the large ones, with seven in ten of the beds. <bookmark mark='c'/> Japan had about eight "
             "thousand. The state and other public bodies ran about a fifth of them, with three in ten of the beds. "
             "<bookmark mark='d'/> China's public hospitals also took more than four in five admissions; its private hospitals are "
             "many and small. In Japan, most hospitals belong to private medical corporations: seven in ten hospitals and more than "
             "half the beds. Different owners, the same question this part keeps asking: who sets the price, and who pays it.",
             base=[hd, src], steps=list(t) + [note])

    def names(self):
        names = [("NHS trusts", "Britain's hospitals, owned by the state", MEDICARE),
                 ("Ramsay Health Care", "private hospitals in Australia and Europe", PRIVATE),
                 ("Fortis, Narayana", "India's other private hospital chains", IN),
                 ("IHH Healthcare", "hospitals in Malaysia, Singapore, Turkey and India", STOCK)]
        g = VGroup(*[VGroup(tx(n, 18, c, bold=True), tx(d, 14, GREY_A)).arrange(RIGHT, buff=0.3) for n, d, c in names]
                   ).arrange(DOWN, aligned_edge=LEFT, buff=0.45).move_to([0, 0.1, 0])
        for row in g:
            if row.width > 12.8:
                row.scale_to_fit_width(12.8)
        tag = estimate_tag("our map; descriptions are our reading; no figures shown", size=12)
        beat(self,
             "<bookmark mark='a'/> A few more names to know. Britain's hospitals are mostly NHS trusts, owned by the state. "
             "<bookmark mark='b'/> Ramsay runs private hospitals in Australia and Europe. <bookmark mark='c'/> India has other "
             "private chains besides Apollo, Fortis and Narayana among them. <bookmark mark='d'/> And IHH runs hospitals across "
             "Asia and in Turkey. Our reading of all of them: everywhere, the hospital is the costliest part of a health system, "
             "and everywhere someone other than the patient pays most of it.",
             base=[tag], steps=list(g))
