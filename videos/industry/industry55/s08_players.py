from __future__ import annotations

from videos.industry.industry55.common import *  # noqa: F403


class Players(VoiceoverScene):
    def construct(self):
        card(self, 6, "The players' share", "How much of a league's money goes to the people on the field?",
             "Chapter six. The players' share. The workers in this industry are unusual: a few hundred people in each league "
             "whom nobody else can replace, watched by millions. Most of the cartel's rules are, in the end, about what they "
             "are paid.", lit=("dollar", "make"))
        self.scarce()
        self.rules()
        self.manu()
        self.transfers()
        self.braves()
        self.lesson_()

    def scarce(self):
        j = VGroup(draw.jersey(1.0, CLUB, "9"), draw.jersey(1.0, BIG, "10"), draw.jersey(1.0, PLAYER, "23")).arrange(RIGHT, buff=0.4)
        j.move_to([-4.4, 0.4, 0])
        lines = VGroup(tx("once: players bound to one club for their careers", 18, GREY_A, bold=True),
                       tx("then: free agency, and players sold to the highest bidder", 18, PLAYER, bold=True),
                       tx("now: unions bargain the rules; agents bargain each contract", 18, GATE, bold=True),
                       tx("and the best are worth far more than the merely very good", 18, BIG, bold=True)
                       ).arrange(DOWN, aligned_edge=LEFT, buff=0.38).move_to([1.8, 0.3, 0])
        for m in lines:
            fit(m, 8.4)
        tag = estimate_tag("this series' reading", size=12)
        beat(self,
             "<bookmark mark='a'/> For most of the last century, players in the big American leagues were bound to their "
             "club, which could keep or trade them as it liked, and European footballers could be held by a club even when "
             "their contracts ended. <bookmark mark='b'/> Courts, arbitrators and strikes broke those rules, and free agency "
             "let players go to the highest bidder. <bookmark mark='c'/> Today the unions bargain the rules for everyone, and "
             "agents bargain each contract within them. <bookmark mark='d'/> And because millions watch the best and few "
             "watch the merely very good, the best are paid far more than the difference in their skill.",
             base=[j, tag], steps=list(lines))

    def rules(self):
        P = R["players"]["shares"]
        order = [("none", "no rules"), ("share", "revenue sharing"), ("cap", "cap and floor"), ("merit", "merit TV money"),
                 ("wins", "spend to win"), ("open", "open league")]
        cols = {"none": GREY_B, "share": GATE, "cap": CLUB, "merit": TV, "wins": PLAYER, "open": PUBLIC}
        bars = vbars([(lab, P[k], cols[k], f"{P[k]:.0f}%") for k, lab in order], base_y=-2.4, height=3.8, width=1.2, gap=0.55,
                     max_value=60)
        hd = tx("The Works: players' pay as a share of revenue, by the league's rules", 20, WHITE, bold=True).to_edge(UP, buff=0.5)
        tag = estimate_tag("the Works", size=12)
        beat(self,
             "<bookmark mark='a'/> In the Works, the rules decide the players' share. With no rules, profit-seeking owners pay "
             f"them about {P['none']:.0f} per cent of revenue. <bookmark mark='b'/> Revenue sharing cuts that to "
             f"{P['share']:.0f}. <bookmark mark='c'/> A cap with a floor lifts it to {P['cap']:.0f}, because the floor makes "
             f"poor clubs spend; <bookmark mark='d'/> paying television money by results, to {P['merit']:.0f}. "
             f"<bookmark mark='e'/> Owners who spend to win pay about {P['wins']:.0f}, <bookmark mark='f'/> and an open league "
             f"with relegation {P['open']:.0f}. That is why players' unions fight revenue sharing and owners fight free "
             "spending: the rules are a negotiation over this bar.",
             base=[hd, tag], steps=list(bars))

    def manu(self):
        P = R["players"]
        items = [(f"year to June {y}", v, PLAYER, gbp(v, 1)) for y, v in P["mu_staff"].items()]
        rows = hbars(items, max_value=400, x0=-0.6, top=1.3, row=1.0, length=6.0, size=18, bar_h=0.55)
        hd = tx("Manchester United's staff costs", 21, WHITE, bold=True).to_edge(UP, buff=0.6)
        src = source("Manchester United plc, Form 20-F for the year to 30 June 2026", size=12)
        beat(self,
             "<bookmark mark='a'/> Real clubs move this bar too. Manchester United's staff costs were "
             f"{P['mu_staff'][2024]:.0f} million pounds in the year to June 2024, <bookmark mark='b'/> "
             f"{P['mu_staff'][2025]:.0f} million the next year <bookmark mark='c'/> and {P['mu_staff'][2026]:.0f} million in "
             "2026, which the club puts down to a changed first-team squad and two years of cutting other jobs.",
             base=[rows.axis, hd, src], steps=list(rows))

    def transfers(self):
        L = R["leagues"]
        steps = VGroup(tx("a club buys a player for a £60m fee, on a five-year contract", 19, WHITE, bold=True),
                       tx("the fee is booked as an asset: the player's registration", 19, CLUB, bold=True),
                       tx("and written off at £12m a year, as amortization", 19, PUBLIC, bold=True),
                       tx(f"Manchester United's amortization, 2026: {gbp(L['mu_amort'], 1)}", 19, GATE, bold=True)
                       ).arrange(DOWN, aligned_edge=LEFT, buff=0.4).move_to([0.8, 0.2, 0])
        for m in steps:
            fit(m, 11)
        ball = draw.soccer_ball(0.6).move_to([-5.6, 1.6, 0])
        tag = estimate_tag("the £60m example: this series' arithmetic", size=12)
        src = source("Manchester United plc, Form 20-F for the year to 30 June 2026", size=12)
        beat(self,
             "<bookmark mark='a'/> In football, clubs also pay each other for players. Suppose a club pays a sixty-million-pound "
             "fee for a player on a five-year contract. <bookmark mark='b'/> The fee goes on the balance sheet as an asset, the "
             "player's registration, <bookmark mark='c'/> and is written off evenly, twelve million a year, until the contract "
             "ends. <bookmark mark='d'/> Manchester United's write-off of such fees came to "
             f"{L['mu_amort']:.0f} million pounds in 2026. Clubs that sell players well can book a profit; clubs that buy "
             "expensively carry the cost for years.",
             base=[ball, tag, src], steps=list(steps))

    def braves(self):
        c = stat_cards([(mn(get("br55.salaries_down"), 1), "the fall in the Braves' major league salaries, 2025", PLAYER),
                        (mn(get("br55.opcost"), 1), "baseball operating costs, players included", GATE),
                        (mn(get("br55.baseball"), 1), "baseball revenue", CLUB)], y=0.6, size=38, span=12.0)
        note = tx("'the overall cost of player salaries ... generally remains within the Annual Player Salary Budget'", 17, GREY_A).move_to([0, -1.6, 0])
        fit(note)
        src = source("Atlanta Braves Holdings, Form 10-K for 2025", size=12)
        beat(self,
             "<bookmark mark='a'/> In American baseball, with no cap, the club sets its own limit. The Braves describe an annual "
             "player salary budget: when contracts expire there is room to sign new players; when it is full, there is not. "
             f"In 2025 their major league salaries fell by {get('br55.salaries_down'):.1f} million dollars. "
             f"<bookmark mark='b'/> Baseball operating costs, players included, were {get('br55.opcost'):.0f} million "
             f"<bookmark mark='c'/> against {get('br55.baseball'):.0f} million of baseball revenue.",
             base=[note, src], steps=list(c))

    def lesson_(self):
        lesson(self, "The players' share",
               [("the workers are few, scarce and famous", PLAYER),
                ("the league's rules decide how much of the money they get", GATE),
                ("in football, clubs also buy players from each other", PUBLIC),
                ("so labour peace is the cartel's most valuable agreement", CLUB)],
               "So: <bookmark mark='a'/> this industry's workers are few, scarce and famous. <bookmark mark='b'/> The league's "
               "rules decide how much of the money reaches them. <bookmark mark='c'/> In football clubs also buy players from "
               "each other, and carry the fees for years. <bookmark mark='d'/> Labour peace, a long agreement with the players, "
               "may be the most valuable thing a league owns.")
