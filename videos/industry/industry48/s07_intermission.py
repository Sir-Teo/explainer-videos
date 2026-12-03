from __future__ import annotations

from videos.industry.industry48.common import *  # noqa: F403


class Intermission(VoiceoverScene):
    def construct(self):
        self.revolving()
        self.rate()
        self.delinquency()
        self.cash()
        self.cash_gdp()

    def revolving(self):
        T = R["traffic"]
        d = T["revolving"]
        last = max(d)
        ser = {"revolving consumer credit": (d, ISSUER)}
        ch = line_chart(ser, x=(1980, 2027), y=(0, 1500), xticks=[1980, 1990, 2000, 2010, 2020], yticks=[0, 500, 1000, 1500],
                        xfmt=lambda v: f"{int(v)}", yfmt=lambda v: f"${v:,.0f}bn", ylabel="owed, mostly on credit cards", width=8.6, height=4.2,
                        center=(-1.0, -0.45))
        L, Lb = ch.lines, ch.labels
        hd = tx("Intermission: credit and cash", 22, WHITE, bold=True).to_edge(UP, buff=0.3)
        src = source("Federal Reserve, consumer credit (G.19), via FRED", size=12)
        beat(self,
             "An intermission, with the Federal Reserve's numbers on the other half of a credit card: the credit. "
             f"<bookmark mark='a'/> Americans owed {d[min(d)]:.0f} billion dollars of revolving credit, almost all of it on cards, "
             f"in 1980. By {int(last)} they owed {d[last] / 1000:.2f} trillion.",
             base=[ch.frame, hd, src], steps=[VGroup(L["revolving consumer credit"], Lb["revolving consumer credit"])])

    def rate(self):
        T = R["traffic"]
        d = T["apr"]
        last = max(d)
        ser = {"interest rate on credit card plans": (d, OUT)}
        ch = line_chart(ser, x=(1995, 2027), y=(0, 25), xticks=[1995, 2005, 2015, 2025], yticks=[0, 5, 10, 15, 20, 25],
                        xfmt=lambda v: f"{int(v)}", yfmt=lambda v: f"{v:.0f}%", ylabel="all accounts, commercial banks", width=8.6, height=4.2,
                        center=(-1.0, -0.45))
        L, Lb = ch.lines, ch.labels
        src = source("Federal Reserve, consumer credit (G.19), via FRED", size=12)
        beat(self,
             f"<bookmark mark='a'/> The interest on it has rarely been low: about {d[min(d)]:.0f} per cent in the mid-nineteen-"
             f"nineties, under twelve per cent at its lowest, and {d[last]:.1f} per cent in the latest count. For a bank that "
             "issues cards, this interest is a second income beside interchange: at American Express, as chapter four showed, "
             "net interest was almost half as large as everything the merchants paid.",
             base=[ch.frame, src], steps=[VGroup(L["interest rate on credit card plans"], Lb["interest rate on credit card plans"])])

    def delinquency(self):
        T = R["traffic"]
        d = T["delinq"]
        last = max(d)
        ser = {"credit card loans 30+ days late": (d, STOCK)}
        ch = line_chart(ser, x=(1991, 2027), y=(0, 8), xticks=[1991, 2001, 2011, 2021], yticks=[0, 2, 4, 6, 8],
                        xfmt=lambda v: f"{int(v)}", yfmt=lambda v: f"{v:.0f}%", ylabel="share of balances, commercial banks", width=8.6, height=4.2,
                        center=(-1.0, -0.45))
        hi_y = max(d, key=d.get)
        lo_y = min(d, key=d.get)
        m1 = marker(ch.ax, hi_y, d[hi_y], f"{d[hi_y]:.1f}% in {int(hi_y)}", OUT, side=UP)
        m2 = marker(ch.ax, lo_y, d[lo_y], f"{d[lo_y]:.1f}% in {int(lo_y)}", IN, side=DOWN)
        L, Lb = ch.lines, ch.labels
        src = source("Federal Reserve, charge-off and delinquency rates, via FRED", size=12)
        beat(self,
             "<bookmark mark='a'/> And some of it is never repaid on time. <bookmark mark='b'/> The share of card balances at "
             f"least thirty days late peaked at {d[hi_y]:.1f} per cent in {int(hi_y)}, after the financial crisis; "
             f"<bookmark mark='c'/> fell to {d[lo_y]:.1f} per cent in {int(lo_y)}, during the pandemic; and stood at "
             f"{d[last]:.2f} per cent in the latest quarter.",
             base=[ch.frame, src], steps=[VGroup(L["credit card loans 30+ days late"], Lb["credit card loans 30+ days late"]), m1, m2])

    def cash(self):
        T = R["traffic"]
        d = T["currency"]
        last = max(d)
        ser = {"currency in circulation": (d, CASH)}
        ch = line_chart(ser, x=(1980, 2027), y=(0, 2.8), xticks=[1980, 1990, 2000, 2010, 2020], yticks=[0, 0.5, 1.0, 1.5, 2.0, 2.5],
                        xfmt=lambda v: f"{int(v)}", yfmt=lambda v: f"${v:.1f}tn", ylabel="US dollar notes and coins", width=8.6, height=4.2,
                        center=(-1.0, -0.45))
        L, Lb = ch.lines, ch.labels
        notes = VGroup(*[Rectangle(width=0.9, height=0.42, stroke_color="#6E8B6A", stroke_width=2, fill_color="#33503A", fill_opacity=0.9)
                         .rotate(0.12 * (i - 2)).shift(RIGHT * 0.12 * i + UP * 0.05 * i) for i in range(5)]).move_to([5.0, -1.2, 0])
        src = source("Federal Reserve, monetary base: currency in circulation, via FRED", size=12)
        beat(self,
             "And cash? Surely cards have killed it. <bookmark mark='a'/> Not in the Federal Reserve's count. There were "
             f"{1000 * d[min(d)]:.0f} billion dollars of notes and coins in circulation in 1980, <bookmark mark='b'/> and "
             f"{d[last]:.2f} trillion in the latest month.",
             base=[ch.frame, src], steps=[notes, VGroup(L["currency in circulation"], Lb["currency in circulation"])])

    def cash_gdp(self):
        T = R["traffic"]
        d = T["cur_gdp"]
        last = max(d)
        ser = {"currency over GDP": (d, CASH)}
        ch = line_chart(ser, x=(1980, 2027), y=(0, 10), xticks=[1980, 1990, 2000, 2010, 2020], yticks=[0, 2, 4, 6, 8, 10],
                        xfmt=lambda v: f"{int(v)}", yfmt=lambda v: f"{v:.0f}%", ylabel="currency in circulation over yearly GDP",
                        width=8.6, height=4.2, center=(-1.0, -0.45))
        L, Lb = ch.lines, ch.labels
        tag = source("Federal Reserve and BEA, via FRED; this series' ratio", size=12)
        y21 = 2021.0
        m = marker(ch.ax, y21, d[y21], f"{d[y21]:.1f}% in 2021", STOCK, side=UP)
        beat(self,
             f"<bookmark mark='a'/> Even against the size of the economy, cash grew: from {d[min(d)]:.1f} per cent of a year's GDP "
             f"in 1980 <bookmark mark='b'/> to {d[y21]:.1f} per cent in 2021, before slipping to {d[last]:.1f}. Paying is only "
             "one use of money; keeping it is another. The Federal Reserve's count says how much cash exists, not who holds it "
             "or why, but it shows plainly that cards have not made it disappear.",
             base=[ch.frame, tag], steps=[VGroup(L["currency over GDP"], Lb["currency over GDP"]), m])
