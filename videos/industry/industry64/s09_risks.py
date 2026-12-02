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
                        (f"{sc['rev_fall']:+.1f}%", "2022, deaths falling back", CHECK)], y=1.6, size=32, span=12.0)
        yrs = [y for y in sorted(Y) if y > 2009]
        ch = {y: 100 * (Y[y]["revenue"] / Y[y - 1]["revenue"] - 1) for y in yrs}
        hi = {2010: OLD, 2020: DEAD, 2021: DEAD, 2022: CHECK}
        bars = VGroup()
        top = max(abs(v) for v in ch.values())
        for i, y in enumerate(yrs):
            v = ch[y]
            h = 1.9 * abs(v) / top
            x = -5.6 + i * 0.75
            col = hi.get(y, "#3A4252")
            r_ = Rectangle(width=0.5, height=max(h, 0.03), stroke_width=0, fill_color=col, fill_opacity=0.95)
            r_.move_to([x, -1.2 + (h / 2 if v >= 0 else -h / 2), 0])
            r_.grow = DOWN if v >= 0 else UP
            bars.add(VGroup(r_, tx(f"{y % 100:02d}", 11, GREY_B).move_to([x, -1.2 - 1.9 * max(0, -min(ch.values())) / top - 0.25, 0])))
        axis = Line([-6.0, -1.2, 0], [-5.6 + (len(yrs) - 1) * 0.75 + 0.4, -1.2, 0], stroke_color=GREY_B, stroke_width=1.5)
        cap = tx("SCI's revenue, change on the year before, 2010-2025", 13, GREY_A).next_to(axis, UP, buff=2.05).align_to(axis, LEFT)
        src = source("SCI's company facts (SEC XBRL)", size=12)
        beat(self,
             "<bookmark mark='a'/> So the cycle here is not the economy's. Through the financial crisis, SCI's revenue "
             f"still grew: {100 * (Y[2010]['revenue'] / Y[2009]['revenue'] - 1):.0f} per cent in 2010. <bookmark mark='b'/> "
             "The great swing came from deaths, in the pandemic, <bookmark mark='c'/> and its reversal from deaths too. "
             "Recessions may change what families spend on a funeral; they do not change how many funerals there are.",
             base=[src, axis, cap, VGroup(*[b[1] for b in bars])],
             steps=[[c[0], bars[0][0]], [c[1]] + [b[0] for b in bars[1:12]], [c[2]] + [b[0] for b in bars[12:]]])

    def trusts(self):
        c = stat_cards([(f"${get('sci64.backlog24'):.1f}bn", "SCI's preneed backlog, end of 2024", OLD),
                        (f"${get('sci64.backlog'):.1f}bn", "end of 2025", NEW)], y=2.0, size=34, span=8.0)
        rev = R["sci"]["revenue"]
        yrs = get("sci64.backlog") / rev
        blocks = VGroup()
        for k in range(int(yrs) + 1):
            frac = min(1.0, yrs - k)
            b = Rectangle(width=2.2 * frac, height=0.42, stroke_width=0, fill_color=NEW, fill_opacity=0.85 - 0.12 * k)
            blocks.add(b)
        blocks.arrange(RIGHT, buff=0.06, aligned_edge=LEFT).move_to([-1.6, 0.35, 0])
        labs = VGroup(*[tx(f"year {k + 1}", 11, "#0E1117", bold=True).move_to(b) for k, b in enumerate(blocks) if b.width > 0.8])
        cap = tx(f"the backlog, in years of SCI's {R['sci']['last']} revenue (${rev:.1f}bn a year): about {yrs:.1f}", 14,
                 GREY_A).next_to(blocks, UP, buff=0.15).align_to(blocks, LEFT)
        for b in blocks:
            b.grow = LEFT
        q = quote(["'The fair value of these investments and our earnings and investment gains and losses",
                   "on these securities and funds are affected by financial market conditions",
                   "that are beyond our control'"], "SCI, Form 10-K for 2025, on its preneed trusts", size=16).move_to([0, -1.75, 0])
        beat(self,
             "<bookmark mark='a'/> One part of the business does follow the markets. SCI's backlog of funerals and "
             f"cemetery property sold ahead of need was {get('sci64.backlog24'):.1f} billion dollars at the end of 2024, "
             f"<bookmark mark='b'/> and {get('sci64.backlog'):.1f} billion a year later: about "
             f"{get('sci64.backlog') / R['sci']['revenue']:.0f} years of its revenue, "
             "promised and not yet delivered. <bookmark mark='c'/> Much of the money behind it sits in trusts invested in "
             "securities, and the company warns that their value depends on markets it cannot control. A crash does not "
             "cancel funerals; it can leave less money to pay for the ones already sold.",
             base=[cap], steps=[c[0], [c[1], blocks, labs], q])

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
