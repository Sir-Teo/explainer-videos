from __future__ import annotations

from videos.industry.industry60.common import *  # noqa: F403


class Endgame(VoiceoverScene):
    def construct(self):
        card(self, 8, "The endgame", "In a shrinking market, who should leave first?",
             "Chapter eight. The endgame. When a market can no longer carry everyone, somebody has to go. Who?",
             lit=("moat", "change"))
        self.strategies()
        self.three()
        self.horizons()
        self.order()
        self.other()
        self.evidence()
        self.consolidators()
        self.lesson_()

    def strategies(self):
        lines = [("leadership: buy rivals' capacity and be the last one standing", LIVE),
                 ("niche: keep the corner of the market that will last longest", CORE),
                 ("harvest: cut investment, raise prices, collect the cash", CASH),
                 ("divest early: sell while buyers still believe in the market", NEW)]
        lines_beat(self,
                   "<bookmark mark='a'/> Kathryn Harrigan and Michael Porter named four ways to play a declining industry. "
                   "Leadership: buy up rivals' capacity and be the last one standing. <bookmark mark='b'/> A niche: keep the "
                   "corner of the market that will last longest. <bookmark mark='c'/> Harvest: cut investment, raise prices "
                   "and collect the cash. <bookmark mark='d'/> Or divest early, while buyers still believe in the market. "
                   "Which one fits depends on the industry, and on who else is still in it.",
                   lines, "this series' summary, after Harrigan and Porter, 'End-game strategies for declining industries' (1983)")

    def three(self):
        E = R["endgame"]
        items = [(n, k, c, f"{k:.0f}m units") for (n, k, _, _), c in zip(E["firms"], (DEAD, NEW, LIVE))]
        rows = hbars(items, max_value=35, x0=0.0, top=1.4, row=0.95, length=5.0, size=19, bar_h=0.55)
        hd = tx("Three producers, the same costs, one shrinking market", 21, WHITE, bold=True).to_edge(UP, buff=0.6)
        tag = estimate_tag("the Works (decline.exit_order): every figure this series' assumption", size=12)
        beat(self,
             "<bookmark mark='a'/> The Works' version. Three producers with the same costs: Ajax, with capacity for "
             f"{E['firms'][0][1]:.0f} million units a year, Brill with {E['firms'][1][1]:.0f} million and Cole with "
             f"{E['firms'][2][1]:.0f}. Each pays a dollar a year for every unit of capacity it keeps, whether it uses it or "
             f"not. Demand shrinks {100 * E['decline']:.0f} per cent a year, and the price is whatever clears the market. <bookmark mark='b'/> Soon the market cannot pay all three. Who should leave first? Pause, and "
             "guess.",
             base=[rows.axis, hd, tag], steps=[VGroup(*rows), VGroup()])

    def horizons(self):
        E = R["endgame"]
        A = E["gn"]["alone"]
        items = [(f"{n}, if it were the only producer", A[n], c, f"until year {A[n]}")
                 for (n, *_), c in zip(E["firms"], (DEAD, NEW, LIVE))]
        rows = hbars(items, max_value=1.1 * max(A.values()), x0=0.8, top=1.4, row=0.95, length=4.0, size=17, bar_h=0.55)
        hd = tx("How long each could last alone", 21, WHITE, bold=True).to_edge(UP, buff=0.6)
        tag = estimate_tag("the Works", size=12)
        beat(self,
             "<bookmark mark='a'/> Ghemawat and Nalebuff's insight: ask how long each could last if it were alone. A big "
             "producer pays to keep a lot of capacity, so it needs a big market to cover its costs, and its time runs out "
             "first: Ajax alone would be profitable "
             f"until year {A['Ajax']}, Brill until year {A['Brill']}, and little Cole until year {A['Cole']}. "
             "<bookmark mark='b'/> So in a war of attrition Cole can always outlast Ajax, and Ajax knows it.",
             base=[rows.axis, hd, tag], steps=[VGroup(*rows), VGroup()])

    def order(self):
        E = R["endgame"]
        X = E["gn"]["exit"]
        c = stat_cards([(f"year {X['Ajax']}", "Ajax, the largest, leaves first", DEAD),
                        (f"year {X['Brill']}", "then Brill", NEW),
                        (f"year {X['Cole']}", "and Cole, the smallest, last", LIVE)], y=0.6, size=36, span=12.4)
        tag = estimate_tag("the Works; after Ghemawat and Nalebuff (1985), abstract via RePEc", size=12)
        beat(self,
             "<bookmark mark='a'/> So the largest leaves first, as soon as the market cannot carry everyone: Ajax in year "
             f"{X['Ajax']}. <bookmark mark='b'/> Brill goes in year {X['Brill']}, <bookmark mark='c'/> and Cole, the "
             f"smallest, keeps the market to itself until year {X['Cole']}. In their words, survivability is inversely "
             f"related to size. Only a large enough cost advantage reverses it: give Ajax costs a fifth of Cole's, and Cole "
             f"leaves first, in year {E['cheap']['exit'][E['firms'][2][0]]}.",
             base=[tag], steps=list(c))

    def other(self):
        E = R["endgame"]
        g, s = E["gn"]["pv"], E["small"]["pv"]
        items = [("largest first: total profit", E["total_gn"], LIVE, f"{E['total_gn']:,.0f}"),
                 ("smallest first: total profit", E["total_small"], DEAD, f"{E['total_small']:,.0f}"),
                 ("Ajax, if the smallest leave first", s["Ajax"], NEW, f"{s['Ajax']:,.0f}"),
                 ("Ajax, if it leaves first", g["Ajax"], OLD, f"{g['Ajax']:,.0f}")]
        rows = hbars(items, max_value=1.15 * max(v for _, v, _, _ in items), x0=1.0, top=1.6, row=0.85, length=4.8, size=17,
                     bar_h=0.5)
        hd = tx("Discounted profits, $ million: two exit orders", 21, WHITE, bold=True).to_edge(UP, buff=0.6)
        tag = estimate_tag("the Works", size=12)
        beat(self,
             "<bookmark mark='a'/> Compare the order most people guess, smallest first. The industry as a whole earns less: "
             f"about {E['total_small']:,.0f} million dollars against {E['total_gn']:,.0f}, because the survivor is a firm "
             "too big for the market that is left. <bookmark mark='b'/> But Ajax would do far better: "
             f"{s['Ajax']:,.0f} million instead of {g['Ajax']:,.0f}. In this series' reading, that is why large incumbents "
             "try to make the small leave first, by price wars or by buying them.",
             base=[rows.axis, hd, tag], steps=[VGroup(rows[0], rows[1]), VGroup(rows[2], rows[3])])

    def evidence(self):
        lines = [(f"{get('lb60.chem'):.0f} declining chemical products: small plants closed more often", COAL),
                 ("most of the firms that left entirely were small", OLD),
                 ("but large firms with many plants closed individual plants", NEW),
                 ("with many plants, no simple rule holds (Whinston)", CORE)]
        lines_beat(self,
                   f"<bookmark mark='a'/> The evidence is mixed. Marvin Lieberman studied {get('lb60.chem'):.0f} declining "
                   "chemical products: small plants were more likely to close, <bookmark mark='b'/> and most of the firms that "
                   "left the industry entirely were small. <bookmark mark='c'/> But, holding plant size constant, large firms "
                   "with many plants were more likely to close individual plants: the big shrink, the small exit. "
                   "<bookmark mark='d'/> Michael Whinston showed that once firms own several plants, no simple rule about who "
                   "leaves first survives.",
                   lines, "Lieberman (1990) and Whinston (1988), abstracts via RePEc")

    def consolidators(self):
        lines = [("consolidators: Gannett's 261 dailies after 2019; Lee's purchases", CORE),
                 ("harvesters: owners who cut costs and collect the cash", CASH),
                 ("the last one standing: Altria, earning more on a shrinking volume", TOB),
                 ("and the state, when no one else will: pensions and clean-up", OLD)]
        lines_beat(self,
                   "<bookmark mark='a'/> Who buys a declining business? Consolidators, who can cut the costs that two "
                   f"companies duplicate: New Media bought Gannett and ran {int(get('gci60.dailies'))} daily papers. "
                   "<bookmark mark='b'/> Harvesters, who buy to cut and collect. <bookmark mark='c'/> And the last one standing, "
                   "who prices the decline, as Altria has. <bookmark mark='d'/> When nobody will buy, what is left falls to "
                   "the state, as the next chapter shows.",
                   lines, "this series' reading; Gannett's Form 10-K for 2019")

    def lesson_(self):
        lesson(self, "The endgame",
               [("four plays: leadership, a niche, harvest, divest early", NEW),
                ("with equal costs the largest firm should leave first", DEAD),
                ("in practice the big shrink plant by plant and the small exit", COAL),
                ("consolidators and last-ones-standing can make decline pay", LIVE)],
               "So: <bookmark mark='a'/> there are four ways to play a declining industry. <bookmark mark='b'/> With equal "
               "costs, theory says the largest firm should leave first, because the smallest can always outlast it. "
               "<bookmark mark='c'/> In practice the big shrink plant by plant and the small exit. <bookmark mark='d'/> And "
               "consolidators and the last one standing can make decline pay.")
