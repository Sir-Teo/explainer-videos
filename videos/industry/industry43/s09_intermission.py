from __future__ import annotations

from videos.industry.industry43.common import *  # noqa: F403


class Intermission(VoiceoverScene):
    def construct(self):
        self.money()
        self.rate()
        self.flow()

    def money(self):
        T = R["traffic"]
        dep = {k: v for k, v in T["dep"].items()}
        ln = {k: v for k, v in T["loans"].items()}
        ch = line_chart({"deposits": (dep, DEP), "loans": (ln, LOAN)}, x=(1973, 2027), y=(0, 21), xticks=[1975, 1985, 1995, 2005, 2015, 2025],
                        yticks=[0, 5, 10, 15, 20], xfmt=lambda v: f"{int(v)}", yfmt=lambda v: f"${v:.0f}tn",
                        ylabel="all American commercial banks, $ trillion (seasonally adjusted, not adjusted for inflation)",
                        width=8.6, height=4.3, center=(-1.2, -0.45))
        hd = tx("Intermission: banking in the economy", 22, WHITE, bold=True).to_edge(UP, buff=0.3)
        src = source("Federal Reserve, H.8 Assets and Liabilities of Commercial Banks (deposits; loans and leases), via FRED", size=12)
        L, Lb = ch.lines, ch.labels
        d0, d1 = dep[min(dep)], dep[max(dep)]
        l0, l1 = ln[min(ln)], ln[max(ln)]
        beat(self,
             "An intermission, with the Federal Reserve's weekly count of what American banks hold. <bookmark mark='a'/> In 1973 "
             f"their deposits came to about {1000 * d0:.0f} billion dollars; now, {d1:.1f} trillion. <bookmark mark='b'/> Their "
             f"loans grew from about {1000 * l0:.0f} billion to {l1:.1f} trillion. Look at 2020: deposits jumped by trillions in "
             "a few months, as government payments and savings poured in, while loans barely moved. Banks then had far more "
             "money than they could lend, and bought bonds with it.",
             base=[ch.frame, hd, src], steps=[VGroup(L["deposits"], Lb["deposits"]), VGroup(L["loans"], Lb["loans"])])

    def rate(self):
        T = R["traffic"]
        ff = {k: v for k, v in T["ff"].items()}
        ch = line_chart({"the federal funds rate": (ff, RATE)}, x=(1954, 2027), y=(0, 20), xticks=[1955, 1965, 1975, 1985, 1995, 2005, 2015, 2025],
                        yticks=[0, 5, 10, 15, 20], xfmt=lambda v: f"{int(v)}", yfmt=lambda v: f"{v:.0f}%", ylabel="percent a year, monthly average",
                        width=8.6, height=4.3, center=(-1.2, -0.45))
        pk = max(ff, key=ff.get)
        m = marker(ch.ax, pk, ff[pk], f"{ff[pk]:.1f}%, 1981", LOSS)
        zero = VGroup(callout(ch.ax, 2012.0, ff[min(ff, key=lambda k: abs(k - 2012.0))], "near zero", DEP, at=(2005, 7.5)),
                      callout(ch.ax, 2021.0, ff[min(ff, key=lambda k: abs(k - 2021.0))], "near zero again", DEP, at=(2023, 9.0)))
        src = source("Federal Reserve, effective federal funds rate (FEDFUNDS), via FRED", size=12)
        L, Lb = ch.lines, ch.labels
        beat(self,
             "<bookmark mark='a'/> And the price of money itself, the rate at which American banks lend to each other overnight, "
             f"which the Federal Reserve steers. It peaked at {ff[pk]:.0f} per cent in 1981. <bookmark mark='b'/> For most of "
             "2009 to 2015, and again in 2020 and 2021, it sat near zero. Every bank's spread, and the value of every bond it "
             f"owns, moves with this line. It is {ff[max(ff)]:.2f} per cent now.",
             base=[ch.frame, src], steps=[VGroup(L["the federal funds rate"], Lb["the federal funds rate"], m), zero])

    def flow(self):
        savers = draw.crowd(8, h=0.45, color=DEP, cols=4).move_to([-5.0, 0.2, 0])
        bk = draw.bank_building(2.2).move_to([0, 0.2, 0])
        borrowers = VGroup(draw.house(0.9, color=LOAN), draw.house(0.9, color=LOAN), draw.house(0.9, color=LOAN)).arrange(RIGHT, buff=0.2).move_to([5.0, 0.2, 0])
        la = VGroup(tx("depositors: money they can take back any day", 15, DEP, bold=True).next_to(savers, DOWN, buff=0.3),
                    tx("borrowers: money repaid over years", 15, LOAN, bold=True).next_to(borrowers, DOWN, buff=0.3))
        a1 = Arrow(savers.get_right(), bk.get_left(), color=DEP, buff=0.2)
        a2 = Arrow(bk.get_right(), borrowers.get_left(), color=LOAN, buff=0.2)
        note = tx("a bank turns money that can leave today into loans that cannot", 19, STOCK, bold=True).to_edge(DOWN, buff=1.0)
        tag = estimate_tag("this series' reading", size=12)
        beat(self,
             "Step back, and the whole business fits in one picture. <bookmark mark='a'/> On one side, depositors, whose "
             "money can leave any day. <bookmark mark='b'/> On the other, loans to families and businesses, which come back "
             "only over years. <bookmark mark='c'/> The bank is paid for standing in between, and for the risk that its "
             "depositors all want their money at the same moment.",
             base=[tag, bk], steps=[VGroup(savers, la[0], a1), VGroup(borrowers, la[1], a2), note])
