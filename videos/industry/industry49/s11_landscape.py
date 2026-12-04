from __future__ import annotations

from explainer.industry.board_scene import board_beat
from videos.industry.industry49.common import *  # noqa: F403


class Landscape(VoiceoverScene):
    def construct(self):
        card(self, 9, "The landscape, December 2026", "Who are the toll collectors, how large, and how profitable?",
             "Chapter nine. The landscape, as of December 2026: America's listed toll collectors, the exchange groups abroad, and "
             "the names that publish no figures we can use.", lit=("moat", "change"))
        self.revenue()
        self.margins()
        self.abroad()
        board_beat(self, PART)
        self.names()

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

    def abroad(self):
        W = R["landscape"]["world"]
        hdr = ["", "home", "revenue", "kept before tax"]
        rows = [hdr] + [[w["name"] + (", for scale" if w["name"] == "CME Group" else ""), w["where"], f"${w['revenue']:.2f}bn",
                         f"{w['margin']:.0f}%"] for w in W]
        cl = [[None] * 4] + [[EXCH, None, None, None] for _ in W]
        t = table(rows, col_x=[-4.9, -1.2, 1.5, 4.2], top=2.0, row_h=0.62, size=18, colors=cl)
        hd = tx("Exchange groups abroad, in dollars", 22, WHITE, bold=True).to_edge(UP, buff=0.5)
        note = tx("revenue: LSEG's total income, Deutsche Börse's net revenue, HKEX's revenue and other income, NSE's total income; "
                  "JPX and NSE: years to March 2026", 12, GREY_B).to_edge(DOWN, buff=0.95)
        src = source("LSEG, preliminary results 2025; Deutsche Börse, full-year release 2025; HKEX, financial statements 2025; JPX, results "
                     "to March 2026; NSE, Q4 FY2026 release; CME, Form 10-K; 2025 average exchange rates (Federal Reserve, H.10)", size=11)
        g = {w["name"]: w for w in W}
        beat(self,
             "<bookmark mark='a'/> Abroad, the exchange groups report in their own currencies; we convert at 2025's average rates "
             "and compare what each kept before tax. <bookmark mark='b'/> CME is here for scale. <bookmark mark='c'/> London's "
             "LSEG is the largest by revenue, because three fifths of its income now comes from data, indexes and risk services. "
             "It bought much of that data business, and the charge for writing off what it paid leaves it about a fifth of its "
             "income before tax; "
             f"before that charge, more than a third. <bookmark mark='d'/> Deutsche Börse, whose businesses run from trading and "
             "clearing to holding securities and processing funds, kept nearly half. <bookmark mark='e'/> Hong Kong's exchange, "
             "whose Stock Connect links run to Shanghai and Shenzhen, kept nearly three quarters. <bookmark mark='f'/> Japan "
             "Exchange Group, which runs the Tokyo Stock Exchange, nearly three fifths. <bookmark mark='g'/> And India's National "
             "Stock Exchange, which says it was the world's largest derivatives exchange by contracts traded in 2025, kept about "
             f"three quarters of {g['NSE']['revenue']:.1f} billion dollars. <bookmark mark='h'/> The pattern of this part holds "
             "abroad: where one exchange carries a market's crowd of traders, it keeps most of what it collects.",
             base=[hd, src], steps=list(t) + [note])

    def names(self):
        names = [("Bloomberg", "the terminal on traders' desks, privately owned", DATA),
                 ("Fitch Ratings", "the third agency, privately owned", RATE),
                 ("Experian", "the third credit bureau, listed in London", BUREAU),
                 ("DTCC", "America's central securities depository, owned by its users", CLEAR),
                 ("Shanghai and Shenzhen stock exchanges", "mainland China's own exchanges, linked to Hong Kong by Stock Connect", EXCH),
                 ("China's own rating agencies", "a domestic market the big three entered late", RATE)]
        g = VGroup(*[VGroup(tx(n, 18, c, bold=True), tx(d, 14, GREY_A)).arrange(RIGHT, buff=0.3) for n, d, c in names]
                   ).arrange(DOWN, aligned_edge=LEFT, buff=0.34).move_to([0, 0.1, 0])
        for row in g:
            if row.width > 12.8:
                row.scale_to_fit_width(12.8)
        tag = estimate_tag("names only, no figures; the descriptions are ours", size=12)
        beat(self,
             "<bookmark mark='a'/> Some of the biggest toll collectors publish no accounts we can set beside these. Bloomberg, whose "
             "terminal sits on traders' desks, is private. <bookmark mark='b'/> Fitch, the third rating agency, is privately owned. "
             "<bookmark mark='c'/> Experian, the third bureau, is listed in London. <bookmark mark='d'/> DTCC, America's central "
             "securities depository, is owned by the firms that use it. <bookmark mark='e'/> Mainland China's exchanges in "
             "Shanghai and Shenzhen can be reached from abroad through Hong Kong's Stock Connect. <bookmark mark='f'/> And China "
             "grew its own "
             "rating agencies, which the big three entered late.",
             base=[tag], steps=list(g))
