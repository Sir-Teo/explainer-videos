from __future__ import annotations

from videos.industry.industry50.common import *  # noqa: F403


class Landscape(VoiceoverScene):
    def construct(self):
        card(self, 9, "The landscape, December 2026", "Who runs America's hospitals and clinics, and who runs the world's?",
             "Chapter nine. The landscape, as of December 2026: the listed operators, the non-profits that run most hospitals, and "
             "the rest of the world.", lit=("moat", "change"))
        self.revenue()
        self.margins()
        self.people()
        self.nonprofits()
        self.world()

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
             "hospital care. Hospitals compete town by town, and no company is large nationally.",
             base=[rows.axis, hd, key, src], steps=[rows[:5], rows[5:]])

    def margins(self):
        C = sorted([c for c in R["landscape"]["companies"] if c["margin"] is not None], key=lambda c: -c["margin"])
        items = [(c["name"], c["margin"], GROUP_COL[c["group"]], f"{c['margin']:.0f}%") for c in C]
        rows = hbars(items, max_value=16, x0=-1.0, top=2.25, row=0.42, length=6.2, size=14, bar_h=0.27)
        hd = tx("Pre-tax income over revenue, median of the last five years", 21, WHITE, bold=True).to_edge(UP, buff=0.3)
        src = source("Forms 10-K via SEC company facts; this series' medians", size=12)
        g = {c["ticker"]: c for c in C}
        beat(self,
             f"<bookmark mark='a'/> Margins are modest by the standards of this series. HCA kept a median {g['HCA']['margin']:.0f} "
             f"cents of pre-tax profit per revenue dollar over five years, with Encompass and Acadia close behind; <bookmark mark='b'/> "
             f"DaVita, Tenet, Universal Health and Ensign around nine or ten; Community Health Systems {g['CYH']['margin']:.0f}. Compare the "
             "sixty-odd cents of a card network or an exchange in Parts 48 and 49: hospitals are a business of many people and thin "
             "margins.",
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
        tag = estimate_tag("this series' map; descriptions are this series' reading; these do not file 10-Ks and no figures are shown", size=12)
        beat(self,
             "<bookmark mark='a'/> Most American hospitals are not owned by listed companies at all, by this series' reading. Kaiser "
             "Permanente is an insurer, a hospital system and a doctors' group in one. <bookmark mark='b'/> Large non-profit systems, "
             "many of them Catholic, run hospitals across dozens of states. <bookmark mark='c'/> Academic centres such as Mayo and the "
             "Cleveland Clinic draw patients from everywhere. <bookmark mark='d'/> Public and county hospitals are the safety net. "
             "<bookmark mark='e'/> And insurers have bought doctors' practices, which Part 51 follows.",
             base=[tag], steps=list(g))

    def world(self):
        names = [("NHS trusts", "Britain's state hospitals", MEDICARE),
                 ("Helios (Fresenius), Ramsay", "private hospital groups in Germany, Europe and Australia", PRIVATE),
                 ("Apollo, Fortis, Narayana", "India's private hospital chains", IN),
                 ("IHH Healthcare", "hospitals across Malaysia, Singapore, Turkey and India", STOCK),
                 ("China's public hospitals", "most of the country's beds, owned by the state", OUT)]
        g = VGroup(*[VGroup(tx(n, 18, c, bold=True), tx(d, 14, GREY_A)).arrange(RIGHT, buff=0.3) for n, d, c in names]
                   ).arrange(DOWN, aligned_edge=LEFT, buff=0.38).move_to([0, 0.1, 0])
        for row in g:
            if row.width > 12.8:
                row.scale_to_fit_width(12.8)
        tag = estimate_tag("this series' map: descriptions are this series' reading; no figures shown", size=12)
        beat(self,
             "<bookmark mark='a'/> Abroad, Britain's hospitals are mostly NHS trusts, owned by the state. <bookmark mark='b'/> Private "
             "groups such as Helios and Ramsay run hospitals in Germany, across Europe and in Australia. <bookmark mark='c'/> India "
             "has fast-growing private chains, Apollo, Fortis and Narayana among them. <bookmark mark='d'/> IHH runs hospitals across "
             "Asia and Turkey. <bookmark mark='e'/> And China's hospitals are mostly public. By this series' reading, everywhere the "
             "hospital is the most expensive part of a health system, and everywhere someone other than the patient pays most of it.",
             base=[tag], steps=list(g))
