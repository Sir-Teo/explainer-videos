from __future__ import annotations

from videos.industry.industry55.common import *  # noqa: F403


class Leagues(VoiceoverScene):
    def construct(self):
        card(self, 5, "Closed leagues and open ones", "Why do so many European clubs lose money, and American ones not?",
             "Chapter five. Closed leagues and open ones. America's big leagues are closed: the same clubs every year, and new "
             "ones only when the owners vote them in. Europe's football leagues are open: the worst clubs go down a division "
             "and the best of the division below come up.", lit=("moat", "dollar"))
        self.diagram()
        self.manu()
        self.history()
        self.rules()
        self.packers()
        self.f1()
        self.works()
        self.lesson_()

    def _ladder(self, x, title, open_: bool):
        boxes = VGroup()
        for i, (lab, w) in enumerate((("top division", 3.2), ("second division", 3.6), ("third division", 4.0))):
            b = RoundedRectangle(width=w, height=0.8, corner_radius=0.1, stroke_color=CLUB if i == 0 else GREY_B, stroke_width=2,
                                 fill_color=CLUB if i == 0 else GREYED, fill_opacity=0.25).move_to([x, 1.2 - i * 1.3, 0])
            boxes.add(VGroup(b, tx(lab, 16, WHITE).move_to(b)))
        hd = tx(title, 20, WHITE, bold=True).move_to([x, 2.5, 0])
        arrows = VGroup()
        if open_:
            for i in range(2):
                up = Arrow(boxes[i + 1][0].get_top() + RIGHT * 0.9, boxes[i][0].get_bottom() + RIGHT * 0.9, buff=0.05, color=OWNER,
                           stroke_width=4)
                dn = Arrow(boxes[i][0].get_bottom() + LEFT * 0.9, boxes[i + 1][0].get_top() + LEFT * 0.9, buff=0.05, color=PUBLIC,
                           stroke_width=4)
                arrows.add(up, dn)
            note = tx("bottom three down, top three up, every season", 15, GATE).move_to([x, -2.6, 0])
            return VGroup(hd, boxes, arrows, note)
        wall = VGroup(*[Line(boxes[0][0].get_corner(DL) + DOWN * 0.15 + RIGHT * k, boxes[0][0].get_corner(DL) + DOWN * 0.15 + RIGHT * (k + 0.3),
                             stroke_color=PUBLIC, stroke_width=4) for k in np.arange(0, 3.2, 0.5)])
        note = tx("the same clubs every year; new ones by the owners' vote", 15, GATE).move_to([x, -2.6, 0])
        return VGroup(hd, boxes[:1], wall, note)

    def diagram(self):
        a = self._ladder(-3.4, "closed: the NFL, NBA, MLB, NHL", False)
        b = self._ladder(3.4, "open: Europe's football", True)
        tag = estimate_tag("this series' sketch", size=12)
        beat(self,
             "<bookmark mark='a'/> In a closed league the clubs are fixed. A bad season costs a club money and pride, never "
             "its place, and a losing club may even be rewarded with the first pick of the draft. <bookmark mark='b'/> In an "
             "open league every season ends with clubs moving between divisions. Going down from the Premier League means "
             "giving up much of its television money; staying up is worth a great deal, and so is climbing.",
             base=[tag], steps=[a, b])

    def manu(self):
        L = R["leagues"]
        items = [("revenue", L["mu_rev"], CLUB, gbp(L["mu_rev"], 1)),
                 ("staff costs", L["mu_staff_abs"], PLAYER, f"{gbp(L['mu_staff_abs'], 1)} ({L['mu_staff']:.0f}%)"),
                 ("amortization of transfer fees", L["mu_amort"], PUBLIC, gbp(L["mu_amort"], 1)),
                 ("loss for the year", L["mu_loss"], PUBLIC, gbp(L["mu_loss"], 1))]
        rows = hbars(items, max_value=700, x0=-0.2, top=1.6, row=0.9, length=6.2, size=18, bar_h=0.5)
        hd = tx("Manchester United, year to June 2026", 21, WHITE, bold=True).to_edge(UP, buff=0.6)
        src = source("Manchester United plc, Form 20-F for the year to 30 June 2026", size=12)
        beat(self,
             "<bookmark mark='a'/> Open leagues push clubs to spend. Manchester United "
             f"took in {L['mu_rev']:.0f} million pounds. <bookmark mark='b'/> It spent {L['mu_staff_abs']:.0f} million on staff, "
             f"mostly players' wages, about {L['mu_staff']:.0f} per cent of revenue. <bookmark mark='c'/> And "
             f"{L['mu_amort']:.0f} million more in amortization: transfer fees paid to other clubs for players, spread over their "
             f"contracts. Together, {L['mu_ratio']:.0f} per cent of revenue. <bookmark mark='d'/> It lost "
             f"{-L['mu_loss']:.0f} million pounds.",
             base=[rows.axis, hd, src], steps=list(rows))

    def history(self):
        L = R["leagues"]
        P = L["manu_pre"]
        items = [(str(y), 1000 * v, OWNER if v >= 0 else PUBLIC, gbp(1000 * v)) for y, v in sorted(P.items())]
        rows = hbars(items, max_value=160, x0=0.6, top=2.4, row=0.48, length=4.2, size=15, bar_h=0.3)
        hd = tx("Manchester United's profit or loss before tax, years to June", 20, WHITE, bold=True).to_edge(UP, buff=0.35)
        src = source("SEC company facts from Manchester United's Forms 20-F (the Filing Room's sec_sport extract)", size=12)
        beat(self,
             "<bookmark mark='a'/> It is not one bad year. In the four years to 2019 the club made a profit before tax. "
             "<bookmark mark='b'/> Since 2020 it has lost money every year, in some years more than a hundred million pounds, "
             "even as revenue grew.",
             base=[rows.axis, hd, src], steps=[rows[:4], rows[4:]])

    def rules(self):
        L = R["leagues"]
        c = stat_cards([(f"{L['uefa']:.0f}%", "UEFA's cap on squad costs as a share of revenue", GATE),
                        (f"{L['green']:.0f}%", "the Premier League's green line from 2026/27", OWNER),
                        (f"{L['red']:.0f}%", "its red line: between the two, a levy", PUBLIC)], y=0.4, size=46, span=12.0)
        note = tx("squad costs: wages, transfers and agents' fees", 17, GREY_A).move_to([0, -1.6, 0])
        src = source("Manchester United plc, Form 20-F for the year to 30 June 2026", size=12)
        beat(self,
             "<bookmark mark='a'/> So Europe's football authorities now cap spending as a share of revenue. UEFA allows clubs "
             f"in its competitions to spend at most {L['uefa']:.0f} per cent of revenue on wages, transfers and agents' fees. "
             f"<bookmark mark='b'/> From 2026 the Premier League sets a green line at {L['green']:.0f} per cent, "
             f"<bookmark mark='c'/> and a red line at {L['red']:.0f}: between the two a club pays a levy, and above the red "
             "line it breaks the rules. These caps are shares of each club's own income, so a rich club may still spend far "
             "more than a poor one.",
             base=[note, src], steps=list(c))

    def packers(self):
        L = R["leagues"]
        c = stat_cards([(mn(L["gb_op25"], 1), "the Packers' operating profit, year to March 2025", OWNER),
                        (mn(L["gb_op"], 1), "year to March 2026, after a jump in player costs", PUBLIC),
                        (mn(L["gb_net"], 1), "net income, with investment gains and the ESPN stake", CLUB)], y=0.4, size=38, span=12.4)
        src = source("Green Bay Packers' reports of 2025 and 2026 (packers.com)", size=12)
        beat(self,
             "<bookmark mark='a'/> In a closed league with a cap the picture is calmer. The Packers made an operating profit of "
             f"{L['gb_op25']:.1f} million dollars in the year to March 2025. <bookmark mark='b'/> The next year, new contracts "
             "and the accounting for released and traded players turned that into a small operating loss, which the club calls "
             "an anomaly. <bookmark mark='c'/> Investment gains and the league's equally shared stake in ESPN, received for "
             f"selling it the NFL Network, still left net income of {L['gb_net']:.1f} million.",
             base=[src], steps=list(c))

    def f1(self):
        L = R["leagues"]
        c = stat_cards([(mn(L["f1_teams"]), "Formula 1's team payments from the prize fund, 2025", TV),
                        (f"{L['f1_share']:.0f}%", "of its revenue", GATE)], y=0.6, size=46, span=10.0)
        car = draw.race_car(2.4).move_to([0, -1.8, 0])
        src = source("Liberty Media Corporation, Form 10-K for 2025", size=12)
        beat(self,
             "<bookmark mark='a'/> Formula One is closed too: ten teams in 2025 and an eleventh, Cadillac, from 2026, under an "
             "agreement with the owner and the sport's governing body. "
             f"In 2025 it paid the teams {L['f1_teams']:,.0f} million dollars from a prize fund, <bookmark mark='b'/> "
             f"{L['f1_share']:.0f} per cent of its revenue, shared mainly by their places in earlier constructors' "
             "championships, with something for long success and heritage, under the Concorde Agreement that began in 2026.",
             base=[car, src], steps=list(c))

    def works(self):
        U = R["run"]["reports"]
        rows = [["the Works' league", "payroll / revenue", "clubs expecting a loss", "owners' profit"],
                ["closed, owners maximize profit", f"{100 * U['none']['players_share']:.0f}%", f"{U['none']['losers']}", mn(U["none"]["profit"])],
                ["closed, owners spend to win", f"{100 * U['wins']['players_share']:.0f}%", f"{U['wins']['losers']}", mn(U["wins"]["profit"])],
                ["open, spend to win, three relegated", f"{100 * U['open']['players_share']:.0f}%", f"{U['open']['losers']}", mn(U["open"]["profit"])],
                ["open, with a patron's subsidy", f"{100 * U['patron']['players_share']:.0f}%", f"{U['patron']['losers']}", mn(U["patron"]["profit"])]]
        t = ctable(rows, col_x=[-6.4, -1.4, 1.4, 4.4], top=1.8, row_h=0.75, size=17, colors=[WHITE, PLAYER, PUBLIC, OWNER])
        tag = estimate_tag(f"the Works: relegation costs ${R['run']['relegation']:.0f}m; a patron adds ${R['run']['patron']:.0f}m a season", size=12)
        beat(self,
             "<bookmark mark='a'/> The Works shows why. <bookmark mark='b'/> Owners who maximize profit in a closed league "
             f"pay players about {100 * U['none']['players_share']:.0f} per cent of revenue and all make money. "
             "<bookmark mark='c'/> Owners who care about winning, and spend whatever comes in, pay about half and make nothing. "
             "<bookmark mark='d'/> Add relegation, and the clubs near the bottom must spend to survive, so "
             f"{U['open']['losers']} of thirty expect to lose money once the risk of going down is counted. "
             "<bookmark mark='e'/> Add owners willing to put in money of their own, and every club loses. In this reading, "
             "European football's losses are less a failure of management than the result of the league's design and of what "
             "its owners want.",
             base=[t[0], tag], steps=[VGroup()] + list(t[1:]))

    def lesson_(self):
        lesson(self, "Closed leagues and open ones",
               [("closed leagues protect places, so owners can keep profits", OWNER),
                ("open leagues reward spending, and punish failing to", PUBLIC),
                ("Europe's rules now cap spending against each club's revenue", GATE),
                ("which club wins depends on rules as much as on money", CLUB)],
               "So: <bookmark mark='a'/> closed leagues protect every club's place, so owners can keep profits. "
               "<bookmark mark='b'/> Open leagues reward spending and punish failing to spend. <bookmark mark='c'/> Europe's rules "
               "now cap spending as a share of each club's own revenue, which protects solvency more than balance. "
               "<bookmark mark='d'/> Which kind of league produces closer contests is still argued; which produces profits is not.")
