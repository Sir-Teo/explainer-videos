from __future__ import annotations

from videos.industry.industry49.common import *  # noqa: F403


class Landscape(VoiceoverScene):
    def construct(self):
        card(self, 9, "The landscape, December 2026", "Who are the toll collectors, how large, and how profitable?",
             "Chapter nine. The landscape, as of December 2026: the listed toll collectors, and the ones elsewhere.", lit=("moat", "change"))
        self.revenue()
        self.margins()
        self.private()
        self.world()

    def revenue(self):
        C = sorted([c for c in R["landscape"]["companies"] if c["revenue"]], key=lambda c: -c["revenue"])
        items = [(c["name"], c["revenue"], GROUP_COL[c["group"]], bn(c["revenue"])) for c in C]
        rows = hbars(items, max_value=22, x0=-1.4, top=2.4, row=0.36, length=6.6, size=14, bar_h=0.24)
        hd = tx("Revenue in the latest fiscal year", 22, WHITE, bold=True).to_edge(UP, buff=0.25)
        key = VGroup(*[VGroup(Dot(radius=0.07, color=GROUP_COL[k]), tx(GROUP_NAME[k], 13, GROUP_COL[k])).arrange(RIGHT, buff=0.06)
                       for k in GROUP_COL]).arrange(RIGHT, buff=0.35).to_edge(DOWN, buff=0.7)
        src = source("SEC company facts; ICE's, Nasdaq's and Cboe's revenue net of rebates and fees passed on, from their Forms 10-K", size=12)
        g = {c["ticker"]: c for c in C}
        beat(self,
             f"<bookmark mark='a'/> By revenue, BNY is largest, at {g['BK']['revenue']:.0f} billion dollars, because a custodian is also "
             f"a bank; then S&P Global at {g['SPGI']['revenue']:.0f} billion, State Street at {g['STT']['revenue']:.0f} and ICE. "
             "<bookmark mark='b'/> Then a long run of firms between two and eight billion: the exchanges, Moody's, the bureaus, MSCI, "
             "FICO and the data sellers.",
             base=[rows.axis, hd, key, src], steps=[rows[:4], rows[4:]])

    def margins(self):
        C = sorted([c for c in R["landscape"]["companies"] if c["margin"] is not None], key=lambda c: -c["margin"])
        items = [(c["name"], c["margin"], GROUP_COL[c["group"]], f"{c['margin']:.0f}%") for c in C]
        rows = hbars(items, max_value=80, x0=-1.0, top=2.3, row=0.4, length=6.0, size=14, bar_h=0.26)
        hd = tx("Pre-tax income over revenue, median of the last five fiscal years", 21, WHITE, bold=True).to_edge(UP, buff=0.25)
        note = tx("ICE's and Nasdaq's on revenue before rebates and fees passed on, which understates them; CME's includes its interest income", 12,
                  GREY_B).to_edge(DOWN, buff=0.7)
        src = source("Forms 10-K via SEC company facts; this series' medians", size=12)
        g = {c["ticker"]: c for c in C}
        beat(self,
             f"<bookmark mark='a'/> On margins, CME leads at a median {g['CME']['margin']:.0f} cents of pre-tax profit on each revenue "
             f"dollar over five years, its interest on margin included; then MSCI at {g['MSCI']['margin']:.0f}, S&P Global and "
             f"Moody's near forty and FICO at {g['FICO']['margin']:.0f}. <bookmark mark='b'/> Lower down are the firms that gather data "
             "anyone could gather, or run large operations: the bureaus, Morningstar, FactSet and the custodians.",
             base=[rows.axis, hd, note, src], steps=[rows[:6], rows[6:]])

    def private(self):
        names = [("Bloomberg", "the terminal on traders' desks, privately owned", DATA),
                 ("Fitch Ratings", "the third agency, privately owned", RATE),
                 ("Experian", "the third credit bureau, listed in London", BUREAU),
                 ("LSEG, Deutsche Börse, Euronext", "Europe's exchange groups, with their own clearing and data", EXCH),
                 ("DTCC", "America's central securities depository, owned by its users", CLEAR)]
        g = VGroup(*[VGroup(tx(n, 18, c, bold=True), tx(d, 14, GREY_A)).arrange(RIGHT, buff=0.3) for n, d, c in names]
                   ).arrange(DOWN, aligned_edge=LEFT, buff=0.38).move_to([0, 0.1, 0])
        for row in g:
            if row.width > 12.8:
                row.scale_to_fit_width(12.8)
        tag = estimate_tag("this series' map; descriptions are this series' reading; no figures shown", size=12)
        beat(self,
             "<bookmark mark='a'/> Some of the biggest toll collectors file no American accounts. Bloomberg, whose terminal sits on "
             "traders' desks, is private. <bookmark mark='b'/> Fitch, the third rating agency, is privately owned. "
             "<bookmark mark='c'/> Experian, the third bureau, is listed in London. <bookmark mark='d'/> London's LSEG, Deutsche "
             "Börse and Euronext run Europe's exchanges, clearing and data. <bookmark mark='e'/> And DTCC, America's central securities "
             "depository, is owned by the firms that use it.",
             base=[tag], steps=list(g))

    def world(self):
        names = [("HKEX", "Hong Kong's exchange, and the link into China's markets", EXCH),
                 ("Shanghai and Shenzhen stock exchanges", "owned by the state, overseen by China's securities regulator", OUT),
                 ("NSE and BSE", "India's exchanges, among the busiest in options", EXCH),
                 ("Japan Exchange Group", "Tokyo's stocks and Osaka's derivatives", EXCH),
                 ("China's own rating agencies", "a domestic market the big three entered late", RATE)]
        g = VGroup(*[VGroup(tx(n, 18, c, bold=True), tx(d, 14, GREY_A)).arrange(RIGHT, buff=0.3) for n, d, c in names]
                   ).arrange(DOWN, aligned_edge=LEFT, buff=0.38).move_to([0, 0.1, 0])
        for row in g:
            if row.width > 12.8:
                row.scale_to_fit_width(12.8)
        tag = estimate_tag("this series' map: descriptions are this series' reading; no figures shown", size=12)
        beat(self,
             "<bookmark mark='a'/> In Asia the tolls are collected closer to the state. Hong Kong's exchange is the main gate into "
             "China's markets. <bookmark mark='b'/> Shanghai's and Shenzhen's exchanges belong to the state. <bookmark mark='c'/> "
             "India's NSE and BSE have become very busy markets in options. <bookmark mark='d'/> Japan Exchange Group runs Tokyo's "
             "stocks and Osaka's derivatives. <bookmark mark='e'/> And China grew its own rating agencies, which the big three "
             "entered late. By this series' reading, wherever a state builds the standard, the toll goes to the state's champion.",
             base=[tag], steps=list(g))
