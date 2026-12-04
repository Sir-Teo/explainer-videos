from __future__ import annotations

from videos.industry.industry55.common import *  # noqa: F403


class Cartel(VoiceoverScene):
    def construct(self):
        card(self, 4, "The cartel's rules", "What do the clubs agree among themselves, and how is it legal?",
             "Chapter four. The cartel's rules. Clubs that compete on the field agree on a great deal off it: how to sell "
             "their rights, how to share the money, how much to pay players and who gets the young ones.", lit=("moat",))
        self.toolkit()
        self.sharing()
        self.luxury()
        self.cbt()
        self.why()
        self.legal()
        self.lesson_()

    def toolkit(self):
        rows = [["rule", "what it does", "an example from the filings"],
                ["sell media rights together", "one seller, one price", "the Premier League; the NFL; the NBA"],
                ["share revenue", "rich clubs pay poor ones", "NBA and NHL revenue sharing; MLB's plan"],
                ["cap or tax payrolls", "limits what the rich can spend", "NBA soft cap and luxury tax; MLB's tax"],
                ["a payroll floor", "makes the poor spend", "the NBA's salary floor"],
                ["a draft", "the worst team picks first", "MLB's Rule 4 draft, with extra picks for payees"],
                ["pay by results", "rewards winning", "Premier League merit awards; F1's prize fund"]]
        t = ctable(rows, col_x=[-6.4, -2.6, 0.9], top=2.4, row_h=0.62, size=16, colors=[WHITE, GREY_A, TV])
        src = source("Forms 10-K of MSG Sports (2026), Atlanta Braves Holdings and Liberty Media (2025); Manchester United's Form 20-F (2026)", size=12)
        beat(self,
             "<bookmark mark='a'/> Lay out the commissioner's toolkit, with examples from the clubs' own filings. "
             "<bookmark mark='b'/> Sell the media rights together. <bookmark mark='c'/> Share revenue, so that rich clubs pay "
             "poor ones. <bookmark mark='d'/> Cap payrolls, or tax them above a line. <bookmark mark='e'/> Set a floor, so "
             "the poor must spend. <bookmark mark='f'/> Hold a draft, so the worst team picks first. <bookmark mark='g'/> Or "
             "pay prize money by results, which pushes the other way.",
             base=[t[0], src], steps=list(t[1:]))

    def sharing(self):
        C = R["cartel"]
        c = stat_cards([(mn(C["sharing"], 1), "the Knicks' and Rangers' league revenue sharing expense, net of escrow", GATE),
                        (mn(C["lux"], 1), "and the Knicks' NBA luxury tax", PUBLIC)], y=0.6, size=44, span=11.0)
        src = source("Madison Square Garden Sports Corp., Form 10-K for the year to June 2026", size=12)
        beat(self,
             "<bookmark mark='a'/> In the biggest market in America, sharing is a large bill. Madison Square Garden Sports, "
             f"which owns basketball's Knicks and hockey's Rangers, recorded about {C['sharing']:.1f} million dollars of "
             "league revenue sharing expense in its latest financial year. <bookmark mark='b'/> On top of that, "
             f"{C['lux']:.1f} million dollars of luxury tax, because the Knicks' payroll was over the NBA's line. Both sums go "
             "to other clubs.",
             base=[src], steps=list(c))

    def luxury(self):
        C = R["cartel"]
        P = R["players"]
        rows = [["NBA luxury tax, from 2025-26", "tax on each dollar over the line"],
                [f"first {mn(C['bracket'], 3)} over", f"${P['rate_lo']:.2f}"],
                ["three to four brackets over", f"${P['rate_hi']:.2f}"],
                ["each further bracket", "+$0.50 more"]]
        t = ctable(rows, col_x=[-5.0, 1.6], top=1.6, row_h=0.8, size=21, colors=[WHITE, PUBLIC])
        ex = tx(f"a club {mn(C['bracket'], 3)} over the line pays {mn(P['first'], 3)} in tax", 19, GATE, bold=True).move_to([0, -1.9, 0])
        src = source("Madison Square Garden Sports Corp., Form 10-K for the year to June 2026", size=12)
        beat(self,
             "<bookmark mark='a'/> The NBA's tax rises with the overshoot. Each season has a tax line set from projected "
             f"league revenue, and brackets of about {C['bracket']:.1f} million dollars above it. <bookmark mark='b'/> In the "
             "first bracket a club pays a dollar of tax for every dollar of salary over. <bookmark mark='c'/> Three to four "
             f"brackets over, {P['rate_hi']:.2f} dollars. <bookmark mark='d'/> And more again beyond that. "
             "<bookmark mark='e'/> So a club a whole bracket over pays that much again in tax, on top of the salaries "
             "themselves.",
             base=[t[0], src], steps=list(t[1:]) + [ex])

    def cbt(self):
        C = R["cartel"]
        P = R["players"]
        items = [(f"{n}{'st' if n == 1 else 'nd' if n == 2 else 'rd or later'} year over", r, PUBLIC, f"{r:.0f}%  (${P['cbt_example'][n]:.0f}m on $20m over)")
                 for n, r in zip((1, 2, 3), C["cbt_rates"])]
        rows = hbars(items, max_value=60, x0=-0.6, top=1.2, row=0.9, length=5.0, size=18, bar_h=0.5)
        hd = tx(f"MLB's competitive balance tax: payrolls over ${C['cbt']:.0f}m in 2026", 21, WHITE, bold=True).to_edge(UP, buff=0.6)
        note = tx("plus surcharges for clubs $20m or more over", 16, GREY_A).to_edge(DOWN, buff=1.0)
        src = source("Atlanta Braves Holdings, Form 10-K for 2025 (MLB's agreement with its players for 2022-2026)", size=12)
        beat(self,
             f"<bookmark mark='a'/> Baseball has no cap, but it taxes high payrolls. This year the line is {C['cbt']:.0f} "
             f"million dollars. <bookmark mark='b'/> A club over it for the first time pays {C['cbt_rates'][0]:.0f} per cent "
             f"on the excess; <bookmark mark='c'/> {C['cbt_rates'][1]:.0f} per cent in a second straight year; "
             f"<bookmark mark='d'/> {C['cbt_rates'][2]:.0f} per cent in a third, plus surcharges for clubs far over. A club "
             "twenty million over pays four, six or ten million, depending on its history.",
             base=[rows.axis, hd, note, src], steps=[VGroup()] + list(rows))

    def why(self):
        a, s, c = R["cartel"]["none"], R["cartel"]["share"], R["cartel"]["cap"]
        rows = [["the Works' league", "spread over luck's", "payroll", "owners' profit"],
                ["no rules", f"{a['noll_scully']:.2f}", mn(a["payroll"]), mn(a["profit"])],
                ["share 40% of local revenue", f"{s['noll_scully']:.2f}", mn(s["payroll"]), mn(s["profit"])],
                ["a cap and a floor", f"{c['noll_scully']:.2f}", mn(c["payroll"]), mn(c["profit"])]]
        t = ctable(rows, col_x=[-6.2, -1.4, 1.6, 4.0], top=1.6, row_h=0.8, size=19, colors=[WHITE, CLUB, PLAYER, OWNER])
        tag = estimate_tag("the Works", size=12)
        beat(self,
             "<bookmark mark='a'/> What do the rules achieve? Back to the Works. <bookmark mark='b'/> With no rules the table "
             f"is spread {a['noll_scully']:.2f} times as much as luck's. <bookmark mark='c'/> Sharing revenue leaves it almost "
             "exactly where it was, because every club, rich or poor, loses the same share of what an extra win brings in, and "
             "cuts its spending in proportion. Economists call this the invariance principle. What sharing changes is the "
             f"payroll, down by {100 * (1 - s['payroll'] / a['payroll']):.0f} per cent, and the owners' profits. "
             "<bookmark mark='d'/> Only the cap actually narrows the table, by stopping the rich clubs spending.",
             base=[t[0], tag], steps=[VGroup()] + list(t[1:]))

    def legal(self):
        sc = draw.scales(1.8).move_to([-4.8, 0.4, 0])
        lines = VGroup(tx(f"selling television rights together: exempt by statute since {R['cartel']['law']}", 18, TV, bold=True),
                       tx("rules on players' pay: agreed with the players' unions", 18, PLAYER, bold=True),
                       tx("rules agreed in bargaining are treated mainly as labour matters", 18, GATE, bold=True),
                       tx("each agreement runs for years, and its renewal is the fight", 18, PUBLIC, bold=True)
                       ).arrange(DOWN, aligned_edge=LEFT, buff=0.38).move_to([1.4, 0.3, 0])
        for m in lines:
            fit(m, 8.8)
        tag = estimate_tag("the law in outline: this series' reading, not legal advice", size=12)
        beat(self,
             "<bookmark mark='a'/> And how is it legal? Selling television rights together is exempt by statute. "
             "<bookmark mark='b'/> The rules on players' pay, the cap, the tax, the draft, are written into collective "
             "agreements with the players' unions; the Braves' filing describes baseball's, which covers the 2022 to 2026 "
             "seasons. <bookmark mark='c'/> American courts have generally treated rules reached in that kind of bargaining "
             "as labour matters rather than as a conspiracy among employers. <bookmark mark='d'/> So the fights happen when "
             "the agreements expire, and some of them have stopped seasons.",
             base=[sc, tag], steps=list(lines))

    def lesson_(self):
        lesson(self, "The cartel's rules",
               [("rivals on the field agree how to sell, share and pay", TV),
                ("sharing moves money to owners; it barely moves the table", GATE),
                ("caps and taxes hold back the rich clubs' spending", PUBLIC),
                ("they are legal by statute or by bargaining with the players", PLAYER)],
               "The cartel's rules, then. <bookmark mark='a'/> Rivals on the field agree how to sell, share and pay. <bookmark mark='b'/> Sharing moves "
               "money from players to owners and from rich owners to poor ones, but barely moves the table. "
               "<bookmark mark='c'/> Caps and taxes are what hold back the rich clubs. <bookmark mark='d'/> And the whole "
               "arrangement is legal either by statute or because it was bargained with the players.")
