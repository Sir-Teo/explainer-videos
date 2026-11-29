from __future__ import annotations

from videos.industry.industry47.common import *  # noqa: F403


class Landscape(VoiceoverScene):
    def construct(self):
        card(self, 9, "The landscape, November 2026", "Who are the firms, how large, and how profitable?",
             "Chapter nine. The landscape, as of November 2026: the listed firms, the venture firms, and the investors behind "
             "them.", lit=("moat", "change"))
        self.aum()
        self.margins()
        self.private()
        self.world()

    def aum(self):
        A = R["landscape"]["aum"]
        items = [(k, v, EQUITY if k in ("Blackstone", "KKR", "Carlyle", "TPG") else CREDIT, bn(v, 0)) for k, v in sorted(A.items(), key=lambda kv: -kv[1])]
        rows = hbars(items, max_value=1350, x0=-1.6, top=2.0, row=0.7, length=6.4, size=17, bar_h=0.42)
        hd = tx("Assets under management, 31 December 2025", 22, WHITE, bold=True).to_edge(UP, buff=0.5)
        key = VGroup(*[VGroup(Dot(radius=0.07, color=c), tx(t, 13, c)).arrange(RIGHT, buff=0.06) for t, c in
                       (("buyouts first", EQUITY), ("credit first", CREDIT))]).arrange(RIGHT, buff=0.4).to_edge(DOWN, buff=0.85)
        src = source("Forms 10-K of Blackstone, Apollo, KKR, Ares, Carlyle and TPG for 2025 (each firm's own definition of AUM)", size=12)
        beat(self,
             f"<bookmark mark='a'/> By assets under management, Blackstone leads at {A['Blackstone']:,.0f} billion dollars, "
             f"then Apollo at {A['Apollo']:.0f} and KKR at {A['KKR']:.0f}, both swollen by the insurers they own. "
             f"<bookmark mark='b'/> Then Ares, the credit specialist, at {A['Ares']:.0f}, Carlyle at {A['Carlyle']:.0f} and TPG "
             f"at {A['TPG']:.0f}. Each firm counts its assets its own way, so the order matters more than the gaps.",
             base=[rows.axis, hd, key, src], steps=[rows[:3], rows[3:]])

    def margins(self):
        C = sorted(R["landscape"]["companies"], key=lambda c: -c["margin"])
        items = [(c["name"] + (" (FY to March)" if c["ticker"] in ("HLNE", "STEP") else ""), c["margin"], EQUITY if c["ticker"] in ("BX", "KKR", "CG", "TPG") else
                  (CREDIT if c["ticker"] in ("APO", "ARES") else LP), f"{c['margin']:.0f}%") for c in C]
        rows = hbars(items, max_value=60, x0=-0.4, top=2.0, row=0.55, length=6.0, size=15, bar_h=0.34)
        hd = tx("Pre-tax income over revenue, median of the last five fiscal years", 21, WHITE, bold=True).to_edge(UP, buff=0.5)
        note = tx("KKR's and Apollo's revenue includes their insurers' premiums and investment income", 13, GREY_B).to_edge(DOWN, buff=0.8)
        src = source("Forms 10-K via SEC company facts; this series' medians", size=12)
        g = {c["ticker"]: c for c in C}
        beat(self,
             f"<bookmark mark='a'/> On margins, Blackstone kept a median {g['BX']['margin']:.0f} cents of each revenue dollar as "
             f"pre-tax profit over five years; Hamilton Lane, which advises investors on choosing funds, "
             f"{g['HLNE']['margin']:.0f}. <bookmark mark='b'/> KKR and Apollo look lower because their revenue includes insurance, "
             "where margins are thin, by this series' reading, and TPG's profits swung widely in recent years.",
             base=[rows.axis, hd, note, src], steps=[rows[:4], rows[4:]])

    def private(self):
        names = [("Sequoia Capital, Andreessen Horowitz, Accel", "America's best-known venture firms: private partnerships", VC),
                 ("Tiger Global, SoftBank Vision Fund", "the giant growth funds of 2017-2021", STOCK),
                 ("EQT, CVC, Brookfield", "Europe's and Canada's listed managers, outside the SEC's company facts", EQUITY),
                 ("CalPERS, CalSTRS, university endowments", "the investors: public pension funds and endowments", LP)]
        g = VGroup(*[VGroup(tx(n, 18, c, bold=True), tx(d, 14, GREY_A)).arrange(RIGHT, buff=0.3) for n, d, c in names]
                   ).arrange(DOWN, aligned_edge=LEFT, buff=0.42).move_to([0, 0.1, 0])
        for row in g:
            if row.width > 12.8:
                row.scale_to_fit_width(12.8)
        tag = estimate_tag("this series' map; descriptions are this series' reading; these figures are not shown", size=12)
        beat(self,
             "<bookmark mark='a'/> The best-known venture firms are private partnerships and publish nothing: Sequoia, "
             "Andreessen Horowitz, Accel. <bookmark mark='b'/> The giant growth funds of the boom years, Tiger Global and "
             "SoftBank's Vision Fund, are private too. <bookmark mark='c'/> Europe's EQT and CVC and Canada's Brookfield are "
             "listed, but outside the American filings this film reads. <bookmark mark='d'/> And behind them all stand the "
             "investors: public pension funds such as California's, and university endowments.",
             base=[tag], steps=list(g))

    def world(self):
        names = [("HongShan (formerly Sequoia China)", "China's largest venture firm, separated in 2023-24", VC),
                 ("China's government guidance funds", "state money steered into chosen industries", OUT),
                 ("Temasek, GIC, Abu Dhabi's funds", "sovereign wealth funds investing directly and through funds", LP),
                 ("India's start-up investors", "a fast-growing venture market of its own", STOCK)]
        g = VGroup(*[VGroup(tx(n, 18, c, bold=True), tx(d, 14, GREY_A)).arrange(RIGHT, buff=0.3) for n, d, c in names]
                   ).arrange(DOWN, aligned_edge=LEFT, buff=0.42).move_to([0, 0.1, 0])
        for row in g:
            if row.width > 12.8:
                row.scale_to_fit_width(12.8)
        tag = estimate_tag("this series' map: descriptions are this series' reading; no figures shown", size=12)
        beat(self,
             "<bookmark mark='a'/> Outside the West, the map changes. In China, HongShan, which split from Sequoia, "
             "<bookmark mark='b'/> and government guidance funds that steer state money into chosen industries. "
             "<bookmark mark='c'/> In Singapore and the Gulf, sovereign funds such as Temasek and GIC, which invest both through "
             "funds and directly. <bookmark mark='d'/> And India, with a venture market of its own. These publish little that "
             "this film can check, so it shows their names and not their numbers.",
             base=[tag], steps=list(g))
