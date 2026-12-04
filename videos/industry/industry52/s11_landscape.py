from __future__ import annotations

from explainer.industry.board_scene import board_beat
from videos.industry.industry52.common import *  # noqa: F403


class Landscape(VoiceoverScene):
    def construct(self):
        card(self, 9, "The landscape, December 2026", "Who are the education businesses, and how do countries pay for learning?",
             "Chapter nine. The landscape, as of December 2026: the listed education companies, and education abroad.", lit=("moat", "change"))
        self.revenue()
        self.margins()
        self.abroad()
        self.tertiary()
        board_beat(self, PART)
        self.map()

    def revenue(self):
        C = sorted([c for c in R["landscape"]["companies"] if c["revenue"]], key=lambda c: -c["revenue"])
        items = [(c["name"], c["revenue"], GROUP_COL[c["group"]], bn(c["revenue"], 2)) for c in C]
        rows = hbars(items, max_value=6.2, x0=-0.6, top=2.35, row=0.33, length=6.0, size=13, bar_h=0.22)
        hd = tx("Revenue, latest fiscal year", 22, WHITE, bold=True).to_edge(UP, buff=0.25)
        key = VGroup(*[VGroup(Dot(radius=0.07, color=GROUP_COL[k]), tx(GROUP_NAME[k], 13, GROUP_COL[k])).arrange(RIGHT, buff=0.06)
                       for k in GROUP_COL]).arrange(RIGHT, buff=0.35).to_edge(DOWN, buff=0.75)
        src = source("SEC company facts (Forms 10-K and 20-F; fiscal years end in different months); NCES Table 333.10", size=12)
        g = {c["ticker"]: c for c in C}
        tot, pub = sum(c["revenue"] for c in C), R["accounts"]["pub_rev"]["total"]
        beat(self,
             "<bookmark mark='a'/> The listed education companies are small next to the public system. The largest is China's "
             f"New Oriental, with {g['EDU']['revenue']:.1f} billion dollars; then Graham Holdings, which owns Kaplan; then "
             "TAL, also from China; Bright Horizons' childcare centres and Stride's online schools. <bookmark mark='b'/> The "
             "college operators, the apps and McGraw Hill's textbooks take in about two billion each or less. All sixteen "
             f"together come to about {tot:.0f} billion dollars: less than a tenth of what America's public colleges took in.",
             base=[rows.axis, hd, key, src], steps=[rows[:6], rows[6:]])

    def margins(self):
        C = sorted([c for c in R["landscape"]["companies"] if c["margin"] is not None], key=lambda c: -c["margin"])
        items = [(c["name"], c["margin"], GROUP_COL[c["group"]], f"{c['margin']:.1f}%") for c in C]
        rows = hbars(items, max_value=30, x0=-0.2, top=2.35, row=0.34, length=5.0, size=13, bar_h=0.22)
        hd = tx("Pre-tax income over revenue, median of the last five years", 21, WHITE, bold=True).to_edge(UP, buff=0.25)
        src = source("Forms 10-K and 20-F via SEC company facts; this series' medians (Perdoceo: too few comparable years)", size=12)
        g = {c["ticker"]: c for c in C}
        beat(self,
             f"<bookmark mark='a'/> Margins vary widely. Grand Canyon Education kept a median {g['LOPE']['margin']:.0f} cents "
             "of pre-tax profit per revenue dollar, the most here. <bookmark mark='b'/> At the bottom, Coursera lost money, "
             "and Chegg, TAL and McGraw Hill earned almost nothing. The pattern is telling: the most profitable sell degrees "
             "and contracts that customers keep for years; the apps sell subscriptions that are easy to cancel.",
             base=[rows.axis, hd, src], steps=[rows[:7], rows[7:]])

    def abroad(self):
        W = R["landscape"]["world"]
        order = sorted([c for c in W if W[c]["spend"]], key=lambda c: -W[c]["spend"])
        items = [(W[c]["name"], W[c]["spend"], OUT if c == "USA" else STATE, f"{W[c]['spend']:.1f}%") for c in order]
        rows = hbars(items, max_value=8, x0=-0.4, top=2.35, row=0.31, length=5.6, size=13, bar_h=0.2)
        hd = tx("Government spending on education, share of GDP, latest year", 21, WHITE, bold=True).to_edge(UP, buff=0.25)
        src = source("UNESCO Institute for Statistics via the World Bank (latest year, 2021 to 2023)", size=12)
        u, s_, j = W["USA"], W["SWE"], W["JPN"]
        k = order.index("USA") + 1
        beat(self,
             f"<bookmark mark='a'/> Abroad, governments pay for most schooling everywhere. Sweden spends {s_['spend']:.1f} per "
             "cent of its national income, its GDP, on education, Finland and Britain about six. <bookmark mark='b'/> The "
             "United States is in the middle of the pack for public money, and unlike most it adds a great deal of private "
             f"money for college. Japan's public spending is lower, about {j['spend']:.1f} per cent.",
             base=[rows.axis, hd, src], steps=[rows[:k - 1], rows[k - 1:]])

    def tertiary(self):
        W = R["landscape"]["world"]
        order = sorted([c for c in W if W[c]["tertiary"]], key=lambda c: -W[c]["tertiary"])
        items = [(W[c]["name"], W[c]["tertiary"], OUT if c == "USA" else STUDENT, f"{W[c]['tertiary']:.0f}") for c in order]
        rows = hbars(items, max_value=120, x0=-0.4, top=2.35, row=0.31, length=5.6, size=13, bar_h=0.2)
        hd = tx("Students in tertiary education per 100 people of the five years after school age", 20, WHITE, bold=True).to_edge(UP, buff=0.25)
        src = source("UNESCO Institute for Statistics via the World Bank, gross enrolment ratio (latest year, 2022 to 2025)", size=12)
        k, u, i = W["KOR"], W["USA"], W["IND"]
        beat(self,
             "<bookmark mark='a'/> And how many go on to college or university? This ratio counts students of any age against the "
             "five years of people just out of school, so it can pass a hundred when many adults study. South Korea's is "
             f"{k['tertiary']:.0f}, Finland's and Australia's above a hundred too. <bookmark mark='b'/> America's is "
             f"{u['tertiary']:.0f}, near Britain's and China's. <bookmark mark='c'/> India's is {i['tertiary']:.0f}, about a third "
             "of the leaders'.",
             base=[rows.axis, hd, src], steps=[rows[:order.index("USA")], rows[order.index("USA"):-1], rows[-1:]])

    def map(self):
        names = [("Britain's Russell Group, Australia's Group of Eight", "research universities, increasingly paid by foreign students' fees", COLLEGE),
                 ("India's IITs and coaching towns", "public institutes, and a private industry that prepares for their exams", FAMILY),
                 ("China's leading universities", "state-funded, ranked and expanded by national programmes", OUT),
                 ("Pearson, Wiley, Cengage", "publishers and testing companies", MARKET),
                 ("Nelnet, Sallie Mae, Navient", "student lenders and loan servicers", LOAN)]
        g = VGroup(*[VGroup(tx(n, 17, c, bold=True), tx(d, 14, GREY_A)).arrange(RIGHT, buff=0.3) for n, d, c in names]
                   ).arrange(DOWN, aligned_edge=LEFT, buff=0.38).move_to([0, 0.1, 0])
        for row in g:
            fit(row)
        tag = estimate_tag("this series' map: descriptions are this series' reading; no figures shown", size=12)
        beat(self,
             "<bookmark mark='a'/> Each region has its own model. Britain's and Australia's research universities have come "
             "to depend on the fees of foreign students. <bookmark mark='b'/> India has public institutes so selective that a "
             "private industry exists to prepare students for their entrance exams. <bookmark mark='c'/> China's leading "
             "universities are funded and ranked by the state. <bookmark mark='d'/> Publishers and testing companies sell to "
             "all of them, <bookmark mark='e'/> and in America student lenders and servicers manage the debts.",
             base=[tag], steps=list(g))
