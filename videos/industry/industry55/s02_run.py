from __future__ import annotations

from videos.industry.industry55.common import *  # noqa: F403


class Run(VoiceoverScene):
    def construct(self):
        card(self, 1, "Run it: be the commissioner", "If you ran the league, which rules would you choose?",
             "Chapter one. Run it. You are the commissioner of a league of thirty clubs. A few play in huge cities, most in "
             "small ones. You can split the television money, make the clubs share their ticket money, cap what they pay "
             "players, and hand the best young players to the worst teams. Watch what each rule does.", lit=("moat", "dollar"))
        self.markets()
        self.free()
        self.sharing()
        self.merit()
        self.cap()
        self.draft()
        self.lesson_()

    def markets(self):
        U = R["run"]
        m = U["markets"]
        items = [(("biggest market" if i == 0 else "median" if i == 15 else "smallest market" if i == 29 else f"club {i + 1}"),
                  v, BIG if i < 5 else SMALL if i > 24 else CLUB, mn(v)) for i, v in enumerate(m) if i in (0, 1, 2, 4, 9, 15, 20, 25, 29)]
        rows = hbars(items, max_value=450, x0=-1.2, top=2.3, row=0.52, length=6.6, size=15, bar_h=0.34)
        tag = estimate_tag("the Works' league (explainer/industry/works/league.py): this series' assumptions", size=12)
        hd = tx("Local revenue a season at a .500 record", 20, WHITE, bold=True).to_edge(UP, buff=0.35)
        beat(self,
             f"<bookmark mark='a'/> The Works' league has thirty clubs. The biggest city would bring its club about {m[0]:.0f} "
             f"million dollars a season in tickets, sponsors and local television if it won half its games; <bookmark mark='b'/> "
             f"the median club about {m[15]:.0f} million; the smallest only {m[-1]:.0f}. <bookmark mark='c'/> On top, a national "
             f"television deal pays {U['tv']:.0f} million a club. Every club decides how much to spend on players; better players "
             "win more often, and winning brings in more local money, but ever more slowly.",
             base=[rows.axis, hd, tag], steps=[rows[:3], rows[3:], VGroup()])

    def free(self):
        r = R["run"]["reports"]["none"]
        st = league_strip(r["w"])
        cards = stat_cards([(f"{r['noll_scully']:.2f}", "spread of records over pure luck's", CLUB),
                            (f"{100 * r['players_share']:.0f}%", "of revenue paid to players", PLAYER),
                            (mn(r["big"]["profit"]), "the biggest club's profit", BIG),
                            (mn(r["small"]["profit"]), "the smallest club's", SMALL)], y=2.2, size=30, span=12.6)
        tag = estimate_tag("the Works: each club's best response to the others", size=12)
        beat(self,
             "<bookmark mark='a'/> First, no rules at all. Each owner buys the players that maximize profit, given what every "
             "other owner does. <bookmark mark='b'/> The big-city club buys the most talent and wins about "
             f"{100 * r['big']['w']:.0f} per cent of its games; the smallest wins about {100 * r['small']['w']:.0f}. "
             "<bookmark mark='c'/> Economists measure balance against luck: if every game were a coin toss, records would still "
             f"spread out a little. Here they spread {r['noll_scully']:.2f} times as much as luck alone would make them. "
             f"<bookmark mark='d'/> Owners pay players about {100 * r['players_share']:.0f} per cent of revenue, and every club "
             f"makes money: about {r['big']['profit']:.0f} million in the big city, {r['small']['profit']:.0f} million in the smallest.",
             base=[st.half, tag], steps=[VGroup(), st, cards[0], VGroup(*cards[1:])])

    def sharing(self):
        a, b = R["run"]["reports"]["none"], R["run"]["reports"]["share"]
        rows = [["", "no rules", f"share {R['run']['share']:.0f}% of local revenue"],
                ["spread of records over luck's", f"{a['noll_scully']:.2f}", f"{b['noll_scully']:.2f}"],
                ["league payroll", mn(a["payroll"]), mn(b["payroll"])],
                ["league profit", mn(a["profit"]), mn(b["profit"])],
                ["smallest club's profit", mn(a["small"]["profit"]), mn(b["small"]["profit"])]]
        t = ctable(rows, col_x=[-6.0, -0.4, 2.6], top=1.8, row_h=0.72, size=19, colors=[WHITE, GREY_A, GATE])
        tag = estimate_tag("the Works", size=12)
        beat(self,
             f"<bookmark mark='a'/> Now make every club pay {R['run']['share']:.0f} per cent of its local revenue into a pool "
             "split thirty ways, as several leagues do with gate and local money. <bookmark mark='b'/> Surprisingly, the table "
             f"hardly moves: the spread goes from {a['noll_scully']:.2f} to {b['noll_scully']:.2f} times luck's. "
             f"<bookmark mark='c'/> What does move is pay. Every club now keeps less of each extra dollar a win brings in, so "
             f"every club buys less talent: the league's payroll falls from {a['payroll']:,.0f} to {b['payroll']:,.0f} million "
             f"dollars. <bookmark mark='d'/> Profits rise <bookmark mark='e'/> and the smallest club's nearly triples. Sharing "
             "moved money from players to owners, and from big owners to small ones. It did not make the games closer.",
             base=[t[0], tag], steps=list(t[1:]))

    def merit(self):
        a, m = R["run"]["reports"]["none"], R["run"]["reports"]["merit"]
        st0, st1 = league_strip(a["w"]), league_strip(m["w"])
        hd = tx("Half the television money paid by results", 21, WHITE, bold=True).to_edge(UP, buff=0.5)
        note = tx(f"spread {a['noll_scully']:.2f} → {m['noll_scully']:.2f} times luck's; payroll {mn(a['payroll'])} → "
                  f"{mn(m['payroll'])}", 18, TV, bold=True).move_to([0, 1.6, 0])
        tag = estimate_tag("the Works", size=12)
        beat(self,
             "<bookmark mark='a'/> Try the opposite: pay half the television money by results, as some European leagues and "
             "Formula One do. <bookmark mark='b'/> Now a win is worth more to every club, and most of all to the small ones, "
             "for whom the national money is a bigger share of the total. <bookmark mark='c'/> The table tightens to "
             f"{m['noll_scully']:.2f} times luck's, and payrolls rise to {m['payroll']:,.0f} million: players gain, owners lose.",
             base=[hd, st0.half, tag], steps=[ghost(st0), st1, note])

    def cap(self):
        U = R["run"]
        a, c = U["reports"]["none"], U["reports"]["cap"]
        st = league_strip(c["w"])
        cards = stat_cards([(f"{c['noll_scully']:.2f}", "spread over luck's, with a cap and a floor", CLUB),
                            (f"{100 * c['players_share']:.0f}%", "of revenue to players", PLAYER),
                            (mn(c["small"]["profit"]), "the smallest club's profit", SMALL)], y=2.2, size=32, span=11.0)
        tag = estimate_tag(f"the Works: no club may spend over {mn(U['cap'])} or under {mn(U['floor'])} on players", size=12)
        beat(self,
             f"<bookmark mark='a'/> Now a hard cap: no club may spend more than {U['cap']:.0f} million on players, and none less "
             f"than {U['floor']:.0f}. <bookmark mark='b'/> The big clubs are held back and the small ones pushed forward. "
             f"The spread falls to {c['noll_scully']:.2f} times luck's, closer than many real leagues. "
             f"<bookmark mark='c'/> Players get {100 * c['players_share']:.0f} per cent of revenue. <bookmark mark='d'/> But "
             f"the smallest club, forced to spend at least the floor, now makes only {c['small']['profit']:.0f} million. A cap "
             "works on balance precisely because it stops the rich from using their money.",
             base=[st.half, tag], steps=[VGroup(), st, VGroup(cards[0], cards[1]), cards[2]])

    def draft(self):
        S = R["run"]["seasons"]
        items = [("no draft", S["free"]["distinct"], BIG, f"{S['free']['distinct']} different champions"),
                 ("with a draft", S["draft"]["distinct"], CLUB, f"{S['draft']['distinct']} different champions")]
        rows = hbars(items, max_value=14, x0=0.4, top=1.6, row=1.0, length=4.6, size=17, bar_h=0.55)
        big = stat_cards([(f"{100 * S['free']['big5']:.0f}%", "titles won by the five biggest markets, no draft", BIG),
                          (f"{100 * S['draft']['big5']:.0f}%", "with a draft", CLUB)], y=-1.5, size=34, span=10.0)
        hd = tx("Forty simulated seasons of a thirty-club league", 21, WHITE, bold=True).to_edge(UP, buff=0.6)
        tag = estimate_tag("the Works: a quarter of the talent arrives each season as new players", size=12)
        beat(self,
             "<bookmark mark='a'/> Last, the draft. Each season a quarter of the league's talent is new players. Without a "
             "draft they sign where the money is; with one, the worst team picks first. Play forty seasons each way. "
             f"<bookmark mark='b'/> Without a draft, {S['free']['distinct']} different clubs win a title; with one, "
             f"{S['draft']['distinct']}. <bookmark mark='c'/> And the five biggest markets' share of titles falls from "
             f"{100 * S['free']['big5']:.0f} to {100 * S['draft']['big5']:.0f} per cent. A draft moves hope around, but only "
             "slowly, and only if the players it hands out stay.",
             base=[rows.axis, hd, tag], steps=[VGroup(), rows, big])

    def lesson_(self):
        lesson(self, "Run it: be the commissioner",
               [("sharing money raises owners' profits; it barely changes the table", GATE),
                ("paying by results tightens the table and raises pay", TV),
                ("a cap and a floor make the closest league, and the poorest small clubs", CLUB),
                ("a draft spreads the titles, slowly", SMALL)],
               "So: <bookmark mark='a'/> sharing money raises owners' profits and barely changes the table. "
               "<bookmark mark='b'/> Paying by results tightens the table and raises pay. <bookmark mark='c'/> A cap with a "
               "floor makes the closest league of all, and squeezes the small clubs that must spend up to the floor. "
               "<bookmark mark='d'/> A draft spreads titles, slowly. Every rule moves money between owners, players and "
               "fans; that is why the rules are fought over.", tag="this series' reading of the Works")
