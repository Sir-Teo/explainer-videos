from __future__ import annotations

from videos.industry.industry42.common import *  # noqa: F403


class Called(VoiceoverScene):
    def construct(self):
        card(self, 15, "Called it?", "How well does the chip maker forecast its own boom, and how much further does it run?",
             "Chapter fifteen. Called it? Nvidia's own forecasts of each quarter's revenue, scored against what it then reported; "
             "and our call on next year.", lit=("change",))
        self.table_()
        self.verdict()
        self.ours()
        self.path()
        self.watch()

    def table_(self):
        G = R["called"]["guide"]
        rows = [["quarter", "forecast", "actual", "beat by"]]
        rows += [[q, bn(g, 1), bn(a, 1), f"+{100 * (a / g - 1):.1f}%"] for q, g, a in G]
        cols = [None] + [[GREY_A, GREY_A, CHIP, PROFIT]] * len(G)
        t = table(rows, col_x=[-5.0, -1.8, 1.0, 3.8], top=1.9, row_h=0.72, size=18, colors=cols)
        src = source("NVIDIA, press releases from 27 August 2025 to 17 November 2026 (Forms 8-K): each quarter's outlook and result", size=12)
        beat(self,
             "Every quarter Nvidia forecasts the next quarter's revenue, give or take two per cent. <bookmark mark='a'/> For the "
             f"quarter to October 2025 it said {G[0][1]:.0f} billion dollars and reported {G[0][2]:.0f}. <bookmark mark='b'/> "
             "The next quarter it beat again, <bookmark mark='c'/> and the next, <bookmark mark='d'/> and the next. "
             f"<bookmark mark='e'/> Last quarter it forecast {G[4][1]:.0f} billion and reported nearly {G[4][2]:.0f}.",
             base=[src, t[0]], steps=list(t[1:]))

    def verdict(self):
        G = R["called"]["guide"]
        lo = min(100 * (a / g - 1) for _, g, a in G)
        hi = max(100 * (a / g - 1) for _, g, a in G)
        c = stat_cards([(f"5 of 5", "forecasts beaten, every one above the top of its range", PROFIT),
                        (f"+{lo:.1f}% to +{hi:.1f}%", "by how much", CHIP)], y=0.4, size=44, span=10)
        tag = estimate_tag("this series' scoring", size=12)
        beat(self,
             "<bookmark mark='a'/> Scored: five forecasts, five beaten, every one by more than the two per cent margin the company "
             f"gave itself. <bookmark mark='b'/> By between {lo:.1f} and {hi:.1f} per cent. A forecaster that is always too low "
             "is not being careless: it is telling you a floor, and in a boom the floor rises every quarter.",
             base=[tag], steps=list(c))

    def ours(self):
        C = R["called"]
        claim = VGroup(tx("Our call, 29 November 2026", 20, CHIP, bold=True),
                       tx(f"Nvidia's revenue for fiscal 2028 (the year to January 2028) will be at least ${C['target']:.0f} billion.", 20, WHITE, bold=True),
                       tx(f"Probability: {100 * C['prob']:.0f}%", 21, CHIP, bold=True)).arrange(DOWN, aligned_edge=LEFT, buff=0.12).move_to([0, 1.7, 0])
        why = bullets([f"for: fiscal 2027 near ${C['fy27']:.0f}bn, with the last quarter forecast at ${C['g6']:.0f}bn and beaten five times running",
                       "for: $2.5 trillion of contracted cloud revenue, and the clouds' spending still rising",
                       f"against: four quarters at the last one's pace, less its extra week, make only about ${C['flat']:.0f}bn",
                       "against: no China, power and memory shortages, customers designing their own chips"], size=15).move_to([0, -0.9, 0])
        rule = tx(f"scored on Nvidia's Form 10-K for fiscal 2028: total revenue as reported; true if ${C['target']:.0f}bn or more", 15, GREY_B).to_edge(DOWN, buff=0.7)
        tag = estimate_tag("this series' call, logged in explainer/industry/calls.py", size=12)
        beat(self,
             f"Our own forecast goes on the record too. <bookmark mark='a'/> Nvidia's revenue for the year to January 2028 "
             f"will be at least {C['target']:.0f} billion dollars: a {100 * C['prob']:.0f} per cent chance, in our judgement. "
             f"<bookmark mark='b'/> For: this year "
             f"comes to about {C['fy27']:.0f} billion with the company's own forecast for the last quarter, a forecast it has beaten "
             "five times running, and its customers have trillions of dollars of contracts to fill. Against: four quarters at "
             f"the last quarter's pace, without its extra week, come to only about {C['flat']:.0f} billion; the call needs the "
             "boom to keep growing. <bookmark mark='c'/> The verdict arrives with Nvidia's annual report, early in 2028.",
             base=[tag], steps=[claim, why, rule])

    def path(self):
        C = R["called"]
        nv = R["chips"]["nv"]
        ser = {y: nv[y]["rev"] for y in sorted(nv) if y >= 2022}
        ser[2027] = C["fy27"]
        ch = line_chart({"Nvidia's revenue": (ser, CHIP)}, x=(2022, 2028), y=(0, 650), xticks=list(range(2022, 2029)),
                        yticks=[0, 200, 400, 600], xfmt=lambda v: f"FY{int(v)}", yfmt=lambda v: f"${v:.0f}bn",
                        ylabel="fiscal years to January (FY2027: three quarters reported and the fourth forecast)", width=8.4, height=4.2,
                        center=(-1.0, -0.45))
        tgt = DashedLine(ch.ax.c2p(2022, C["target"]), ch.ax.c2p(2028, C["target"]), color=STOCK, stroke_width=2)
        tl = tx(f"our call for FY2028: ${C['target']:.0f}bn", 15, STOCK, bold=True).next_to(ch.ax.c2p(2028, C["target"]), UP, buff=0.1).shift(LEFT * 1.2)
        src = source("NVIDIA, Forms 10-K via SEC company facts and its fiscal 2027 releases; this series' call", size=12)
        L, Lb = ch.lines, ch.labels
        beat(self,
             f"<bookmark mark='a'/> Here is the path: {ser[2022]:.0f} billion dollars four years ago, {ser[2027]:.0f} billion "
             f"this year. <bookmark mark='b'/> The call needs another {100 * (C['target'] / C['fy27'] - 1):.0f} per cent next year.",
             base=[ch.frame, src], steps=[VGroup(L["Nvidia's revenue"], Lb["Nvidia's revenue"]), VGroup(tgt, tl)])

    def watch(self):
        g = VGroup(tx("What to watch", 22, WHITE, bold=True),
                   tx("the labs' revenue: whether their customers pay enough to cover the bills", 18, LAB),
                   tx("depreciation: whether the chips' assumed lives hold", 18, LOSS),
                   tx("the price of a token at the frontier, and the rivals' price", 18, CHIP)
                   ).arrange(DOWN, aligned_edge=LEFT, buff=0.34).move_to([0, 0.2, 0])
        tag = estimate_tag("this series' reading", size=12)
        beat(self,
             "Three things to watch. <bookmark mark='a'/> The labs' revenue: whether their customers pay enough to cover the "
             "bills they have promised the clouds. <bookmark mark='b'/> Depreciation: whether the chips' assumed lives hold. "
             "<bookmark mark='c'/> And the price of a token, at the frontier and from the cheap rivals.",
             base=[tag], steps=[g[:2], g[2], g[3]])
