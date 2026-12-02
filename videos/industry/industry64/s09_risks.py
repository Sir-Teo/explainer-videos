from __future__ import annotations

from videos.industry.industry64.common import *  # noqa: F403


class Risks(VoiceoverScene):
    def construct(self):
        card(self, 7, "The state, the cycle and the risks", "What can go wrong, and who decides the rules?",
             "Chapter seven. The state, the cycle and the risks. What can go wrong, and who decides the rules?",
             lit=("unit", "make", "money", "who", "state"))
        self.state()
        self.cycle()
        self.deaths_not_gdp()
        self.trusts()
        self.risks()
        self.lesson_()

    def state(self):
        ev = [("1994", "the Funeral Rule in its present form: itemized prices, by phone on request", CHECK),
              ("2 Nov 2022", "the FTC asks whether the Rule should change", OLD),
              ("7 Sep 2023", "a public workshop: should price lists be online?", NEW),
              ("2 Dec 2026", "no amended rule in the Federal Register", DEAD)]
        g = VGroup()
        for d, what, col in ev:
            g.add(VGroup(tx(d, 19, col, bold=True), tx(what, 17, WHITE)))
        for row in g:
            row.arrange(RIGHT, buff=0.5, aligned_edge=UP)
        g.arrange(DOWN, aligned_edge=LEFT, buff=0.42).move_to([0, 0.1, 0])
        x = max(row[0].get_right()[0] for row in g) + 0.5
        for row in g:
            row[1].move_to([x + row[1].width / 2, row[1].get_center()[1], 0])
        fit(g)
        hd = tx("The state", 21, WHITE, bold=True).to_edge(UP, buff=0.6)
        src = source("16 CFR Part 453; Federal Register, 2 November 2022 and 23 May 2023; Federal Register search, 2 December 2026", size=12)
        beat(self,
             "<bookmark mark='a'/> The rules come from two places. The states license funeral directors and embalmers, "
             "which this report did not sweep. <bookmark mark='b'/> The federal rule is the FTC's, on prices. "
             "<bookmark mark='c'/> In November 2022 the Commission asked whether it should change, <bookmark mark='d'/> and "
             "in September 2023 it held a workshop on whether funeral homes should have to put their price lists online. "
             "<bookmark mark='e'/> As this report is written, no amended rule has been published.",
             base=[hd, src], steps=[VGroup()] + list(g))

    def cycle(self):
        sc = R["sci"]
        Y = sc["years"]
        ser = {"revenue": ({float(y): v["revenue"] for y, v in Y.items()}, NEW),
               "gross profit": ({float(y): v["gross_profit"] for y, v in Y.items()}, LIVE)}
        ch = line_chart(ser, x=(2009, 2025), y=(0, 5), xticks=[2009, 2013, 2017, 2021, 2025], yticks=[0, 1, 2, 3, 4, 5],
                        xfmt=lambda v: f"{int(v)}", yfmt=lambda v: f"{v:.0f}", ylabel="SCI, $bn a year", width=8.2, height=4.0,
                        center=(-1.0, -0.4))
        mk = marker(ch.ax, 2021, Y[2021]["revenue"], f"+{sc['rev_jump']:.0f}% in two years", DEAD, side=UP)
        mk2 = callout(ch.ax, 2022, Y[2022]["gross_profit"], f"gross profit {sc['gp_fall']:.0f}% in 2022", DEAD, at=(2020.5, 2.1))
        src = source("SCI's company facts (SEC XBRL), 2009-2025", size=12)
        beat(self,
             "<bookmark mark='a'/> The cycle. SCI's revenue grew steadily for a decade, with a step after it bought "
             f"Stewart in 2013. <bookmark mark='b'/> Then the pandemic: revenue up {sc['rev_jump']:.0f} per cent from 2019 "
             f"to 2021. <bookmark mark='c'/> In 2022 revenue slipped {-sc['rev_fall']:.1f} per cent, but gross profit fell "
             f"{-sc['gp_fall']:.0f} per cent: the fixed costs of the last chapter, working in reverse.",
             base=[ch.frame, src], steps=[VGroup(ch.lines["revenue"], ch.labels["revenue"], ch.lines["gross profit"],
                                                 ch.labels["gross profit"]), mk, mk2])

    def deaths_not_gdp(self):
        sc = R["sci"]
        Y = sc["years"]
        c = stat_cards([(f"{100 * (Y[2010]['revenue'] / Y[2009]['revenue'] - 1):+.0f}%", "SCI's revenue, 2010, after the "
                         "financial crisis", OLD),
                        (f"{sc['rev_jump']:+.0f}%", "2019 to 2021, the pandemic", DEAD),
                        (f"{sc['rev_fall']:+.1f}%", "2022, deaths falling back", CHECK)], y=0.4, size=36, span=12.0)
        src = source("SCI's company facts (SEC XBRL)", size=12)
        beat(self,
             "<bookmark mark='a'/> So the cycle here is not the economy's. Through the financial crisis, SCI's revenue "
             f"still grew: {100 * (Y[2010]['revenue'] / Y[2009]['revenue'] - 1):.0f} per cent in 2010. <bookmark mark='b'/> "
             "The great swing came from deaths, in the pandemic, <bookmark mark='c'/> and its reversal from deaths too. "
             "Recessions may change what families spend on a funeral; they do not change how many funerals there are.",
             base=[src], steps=list(c))

    def trusts(self):
        c = stat_cards([(f"${get('sci64.backlog24'):.1f}bn", "SCI's preneed backlog, end of 2024", OLD),
                        (f"${get('sci64.backlog'):.1f}bn", "end of 2025", NEW)], y=1.2, size=38, span=8.0)
        q = quote(["'The fair value of these investments and our earnings and investment gains and losses",
                   "on these securities and funds are affected by financial market conditions",
                   "that are beyond our control'"], "SCI, Form 10-K for 2025, on its preneed trusts", size=16).move_to([0, -1.6, 0])
        beat(self,
             "<bookmark mark='a'/> One part of the business does follow the markets. SCI's backlog of funerals and "
             f"cemetery property sold ahead of need was {get('sci64.backlog24'):.1f} billion dollars at the end of 2024, "
             f"<bookmark mark='b'/> and {get('sci64.backlog'):.1f} billion a year later: about "
             f"{get('sci64.backlog') / R['sci']['revenue']:.0f} years of its revenue, "
             "promised and not yet delivered. <bookmark mark='c'/> Much of the money behind it sits in trusts invested in "
             "securities, and the company warns that their value depends on markets it cannot control. A crash does not "
             "cancel funerals; it can leave less money to pay for the ones already sold.",
             base=[], steps=list(c) + [q])

    def risks(self):
        rows = [["risk", "what it does", "how likely, this report's reading"],
                ["cremation keeps rising", "less revenue per funeral", "near certain"],
                ["prices must go online", "easier comparison, lower prices", "possible; years away"],
                ["markets fall", "trusts worth less than the promises", "it happens"],
                ["fewer deaths than projected", "less volume", "unlikely, except after a surge"],
                ["low-cost cremation firms", "price competition", "already here"]]
        t = ctable(rows, col_x=[-6.3, -2.4, 1.9], top=1.9, row_h=0.68, size=17, colors=[WHITE, OLD, NEW])
        tag = estimate_tag("this series' reading", size=12)
        beat(self,
             "<bookmark mark='a'/> The risks, ranked by this report. <bookmark mark='b'/> Cremation keeps rising and "
             "takes revenue from each funeral: near certain. Online price lists could make comparison easy: possible, and "
             "years away. <bookmark mark='c'/> A market fall hurts the trusts. Fewer deaths than projected is unlikely, "
             "except in the years right after a surge. And firms that sell only simple cremations, many of them online, "
             "already compete on price; SCI itself owns cremation brands, such as the Neptune Society.",
             base=[tag, t[0]], steps=[VGroup(), VGroup(t[1], t[2]), VGroup(t[3], t[4], t[5])])

    def lesson_(self):
        sc = R["sci"]
        lesson(self, "The state, the cycle and the risks",
               [("the federal rule is about prices; online lists are under review", CHECK),
                ("deaths, not recessions, make the cycle", OLD),
                (f"after the surge: gross profit {sc['gp_fall']:.0f}% in one year", DEAD),
                (f"${get('sci64.backlog'):.1f}bn sold ahead, backed partly by invested trusts", NEW)],
               "So: <bookmark mark='a'/> the federal rule is about prices, and online price lists are under review. "
               "<bookmark mark='b'/> Deaths, not recessions, make this industry's cycle. <bookmark mark='c'/> When a surge "
               f"ends, fixed costs cut profit hard: {-sc['gp_fall']:.0f} per cent at SCI in 2022. <bookmark mark='d'/> And "
               f"{get('sci64.backlog'):.0f} billion dollars of funerals and graves sold ahead are backed partly by money "
               "invested in markets.")
