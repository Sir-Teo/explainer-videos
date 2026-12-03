from __future__ import annotations

from videos.industry.industry54.common import *  # noqa: F403


class Run(VoiceoverScene):
    def construct(self):
        card(self, 1, "Run it: bid a fixed price", "How much should you charge for work you can only roughly measure?",
             "Chapter one. Run it. A bank wants a system rebuilt for a fixed price. You and three rivals each estimate the work, "
             "add a markup and bid. The lowest bid wins, and must deliver whatever the work turns out to be.", lit=("dollar", "make"))
        self.project()
        self.example()
        self.markups()
        self.curse()
        self.tm()
        self.uncertainty()
        self.lesson_()

    def project(self):
        U = R["run"]
        lines = VGroup(tx("the true effort: 1,000 person-months, which nobody knows", 19, WHITE, bold=True),
                       tx(f"each firm's estimate is right on average, but off by about {U['sigma']:.0f}% either way", 19, OFFSHORE, bold=True),
                       tx("a person-month costs every firm $5,000", 19, COST, bold=True),
                       tx(f"your {U['bidders'] - 1} rivals each add {U['rivals']:.0f}% to their own estimate", 19, ONSITE, bold=True),
                       tx("the lowest bid wins, and pays for the true effort", 19, CLIENT, bold=True)).arrange(DOWN, aligned_edge=LEFT,
                                                                                                         buff=0.34).move_to([0.6, 0, 0])
        for m in lines:
            fit(m, 11)
        tag = estimate_tag("the Works' bid (explainer/industry/works/services.py): this series' assumptions", size=12)
        beat(self,
             "<bookmark mark='a'/> The project really needs a thousand person-months of work, but nobody knows that. "
             f"<bookmark mark='b'/> Each firm estimates it; the estimates are right on average but wrong by about {U['sigma']:.0f} "
             "per cent either way. <bookmark mark='c'/> A person-month costs everyone five thousand dollars, so the true cost is "
             f"five million. <bookmark mark='d'/> Your rivals add {U['rivals']:.0f} per cent to their estimates. "
             "<bookmark mark='e'/> The cheapest bid wins and lives with the true effort.",
             base=[tag], steps=list(lines))

    def example(self):
        E = R["run"]["example"]
        win = min(E, key=lambda e: e["bid"])
        items = [(f"{e['firm']}: estimate {e['estimate']:,.0f} months", e["bid"], STOCK if e is win else MARKET, f"${e['bid']:.2f}m")
                 for e in E]
        rows = hbars(items, max_value=9, x0=0.2, top=1.6, row=0.85, length=5.6, size=17, bar_h=0.5)
        true = tx("true cost: $5.00m", 18, COST, bold=True).to_edge(DOWN, buff=1.3)
        note = tx(f"{win['firm']} wins at ${win['bid']:.2f}m, having guessed {win['estimate']:,.0f} months: "
                  f"a margin of {100 * (win['bid'] - 5) / win['bid']:.0f}%, not the {100 * 0.3 / 1.3:.0f}% it planned", 17, STOCK).to_edge(DOWN, buff=0.85)
        fit(note)
        tag = estimate_tag("the Works: one simulated contract; you also mark up 30%", size=12)
        beat(self,
             "<bookmark mark='a'/> Take one contract. Four estimates, each marked up. <bookmark mark='b'/> The two rivals who "
             "guessed high bid more than eight million and lose. <bookmark mark='c'/> The winner is the firm that guessed lowest. "
             f"It bid {win['bid']:.2f} million for work that will cost five, and planned on a margin of twenty-three per cent but "
             f"will make {100 * (win['bid'] - 5) / win['bid']:.0f}. The lowest guess wins, and the lowest guess is usually too low.",
             base=[rows.axis, true, tag], steps=[rows, VGroup(), note])

    def markups(self):
        M = R["run"]["by_markup"]
        rows = [["your markup", "contracts won", "margin on wins", "wins that lose money", "profit per bid"]]
        for m in (0.1, 0.3, 0.4, 0.6, 0.8):
            a = M[m]
            rows.append([f"{100 * m:.0f}%", f"{100 * a['win_rate']:.0f}%", f"{100 * a['margin_on_wins']:+.1f}%",
                         f"{100 * a['loss_share']:.0f}%", f"{100 * a['profit_per_bid']:+.1f}%"])
        t = ctable(rows, col_x=[-6.0, -3.4, -0.9, 1.6, 4.4], top=2.0, row_h=0.62, size=16,
                   colors=[WHITE, OFFSHORE, MARGIN, COST, STOCK])
        tag = estimate_tag("the Works: 20,000 simulated contracts; profit per bid as a share of the true cost", size=12)
        a10, a30, a40, a60 = M[0.1], M[0.3], M[0.4], M[0.6]
        beat(self,
             "<bookmark mark='a'/> Now play it twenty thousand times, and the markup is your choice. Ten per cent, to win "
             "often? Thirty, like your rivals? Or forty, sixty, even eighty, to win rarely but well? Pause here, and pick the "
             "markup you would bid. <bookmark mark='b'/> Mark up only ten per cent and you win about half the contracts, and "
             f"lose money on {100 * a10['loss_share']:.0f} per cent of those. <bookmark mark='c'/> Match your rivals' thirty "
             f"per cent: you win a quarter, and keep only {100 * a30['margin_on_wins']:.1f} per cent on them. "
             f"<bookmark mark='d'/> Forty per cent: fewer wins, a {100 * a40['margin_on_wins']:.1f} per cent margin, and the "
             f"best profit per bid. <bookmark mark='e'/> Sixty per cent: you win {100 * a60['win_rate']:.0f} per cent, "
             "<bookmark mark='f'/> and at eighty almost nothing.",
             base=[t[0], tag], steps=[VGroup()] + list(t[1:])[:4] + [t[5]])

    def curse(self):
        B = R["run"]["by_bidders"]
        def err(x):
            return "about right" if abs(x) < 0.005 else f"{100 * x:+.0f}%"
        items = [(f"{b} bidder{'s' if b > 1 else ''}: winner's estimate {err(B[b]['winner_error'])}", 100 * B[b]["margin_on_wins"],
                  MARGIN if B[b]["margin_on_wins"] > 0 else COST, f"{100 * B[b]['margin_on_wins']:+.1f}%") for b in (1, 2, 4, 8)]
        rows = hbars(items, max_value=25, x0=0.8, top=1.6, row=0.85, length=4.6, size=16, bar_h=0.5)
        hd = tx("The winner's margin, everyone marking up 30%", 21, WHITE, bold=True).to_edge(UP, buff=0.6)
        tag = estimate_tag("the Works", size=12)
        beat(self,
             "<bookmark mark='a'/> Economists call this the winner's curse. With no rival, a thirty per cent markup earns "
             f"about {100 * B[1]['margin_on_wins']:.0f} per cent. <bookmark mark='b'/> With one rival, the winner has usually "
             f"underestimated, and earns {100 * B[2]['margin_on_wins']:.0f}. <bookmark mark='c'/> With three, "
             f"{100 * B[4]['margin_on_wins']:.0f}. <bookmark mark='d'/> With seven, the winner loses money on average: the "
             "more firms bid, the more surely the winner is the one who guessed lowest. Winning is itself bad news. It tells "
             "you that every rival thought the work would take longer than you did.",
             base=[rows.axis, hd, tag], steps=list(rows))

    def tm(self):
        U = R["run"]
        c = stat_cards([(f"{100 * U['tm']['margin']:.0f}%", "margin billed by the hour (time and materials), whatever the effort", MARGIN),
                        (f"{100 * U['base']['margin_on_wins']:.1f}%", "margin on fixed-price wins, same 30% markup", COST)], y=0.6, size=44,
                       span=10.4)
        tag = estimate_tag("the Works", size=12)
        beat(self,
             "<bookmark mark='a'/> Bill the same work by the hour, time and materials, and the firm keeps its "
             f"{100 * U['tm']['margin']:.0f} per cent whatever the effort turns out to be: the client carries the risk. "
             f"<bookmark mark='b'/> Promise a fixed price and the same markup yields {100 * U['base']['margin_on_wins']:.1f} per "
             "cent, because the firm now carries the risk, and the auction hands it the worst of it.",
             base=[tag], steps=list(c))

    def uncertainty(self):
        S = R["run"]["by_sigma"]
        items = [(f"estimates off by {100 * s:.0f}%", 100 * m, ONSITE, f"best markup {100 * m:.0f}%") for s, (m, _) in S.items()]
        rows = hbars(items, max_value=90, x0=0.2, top=1.4, row=1.0, length=5.0, size=17, bar_h=0.55)
        hd = tx("Your most profitable markup, rivals adding 30%", 21, WHITE, bold=True).to_edge(UP, buff=0.6)
        tag = estimate_tag("the Works", size=12)
        beat(self,
             "<bookmark mark='a'/> So the less you understand the work, the more you should add. If everyone's estimates are "
             f"within ten per cent, your best markup is about {100 * S[0.1][0]:.0f} per cent; at twenty, "
             f"{100 * S[0.2][0]:.0f}; <bookmark mark='b'/> at thirty, {100 * S[0.3][0]:.0f}. Fixed-price bids on vague projects are "
             "where outsourcing firms make and lose their reputations.",
             base=[rows.axis, hd, tag], steps=[rows[:2], rows[2:]])

    def lesson_(self):
        lesson(self, "Run it: bid a fixed price",
               [("the lowest bid usually comes from the lowest guess", OFFSHORE),
                ("so a fixed-price winner earns less than it planned", COST),
                ("more bidders, worse curse: add more when the work is vague", ONSITE),
                ("billing by the hour hands the risk back to the client", MARGIN)],
               "So: <bookmark mark='a'/> the lowest bid usually comes from the lowest guess, <bookmark mark='b'/> so a "
               "fixed-price winner earns less than it planned. <bookmark mark='c'/> The more bidders, the worse the curse, and the "
               "vaguer the work, the more a sensible firm adds. <bookmark mark='d'/> Billing by the hour hands the risk back to the "
               "client, which is why clients push for fixed prices.", tag="this series' reading of the Works")
