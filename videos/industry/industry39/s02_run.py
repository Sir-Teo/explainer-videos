from __future__ import annotations

from videos.industry.industry39.common import *  # noqa: F403


class Run(VoiceoverScene):
    def construct(self):
        card(self, 1, "Run it: green-light a slate", "Thirty pitches, money for ten. Which do you make?",
             "Chapter one. Run it. You run a film and television studio. Thirty projects are pitched to you this year, and you "
             "have the money to make ten.", lit=("unit", "dollar"))
        self.pitches()
        self.spread()
        self.choose()
        self.random()
        self.judgment()
        self.half()
        self.skill()
        self.hits()
        self.lesson()

    def pitches(self):
        Sl = R["run"]["slate"]
        cards = VGroup(*[RoundedRectangle(corner_radius=0.06, width=0.75, height=1.0, stroke_color=GREY_B, stroke_width=1.5,
                                          fill_color="#1F2633", fill_opacity=1) for _ in range(30)]).arrange_in_grid(rows=3, cols=10, buff=0.15)
        cards.move_to([0, 0.6, 0])
        c = tx(f"each costs about ${Sl['budget'] / 1e6:.0f}m to make and market; the budget makes {Sl['n']}", 20, WHITE, bold=True).move_to([0, -1.6, 0])
        tag = estimate_tag("the Works: a studio's slate; every input is this series' assumption (explainer/industry/works/studio.py)", size=12)
        beat(self,
             "<bookmark mark='a'/> Here are the thirty pitches: films and series, each with a script, a director, perhaps a "
             f"star. <bookmark mark='b'/> Each costs about {Sl['budget'] / 1e6:.0f} million dollars to make and to market, and "
             "you can afford ten. You must choose before anyone has seen a frame, as every studio must, every year. Your "
             "studio lives in the Works, the model companies this series builds in code, where every assumption is written "
             "down and every result can be run again.",
             base=[tag], steps=[cards, c])

    def spread(self):
        D = R["run"]["dist"]
        bands = [("earns under half its cost", D["0-0.5"], FLOP), ("half to all of it", D["0.5-1"], CABLE),
                 ("one to two times", D["1-2"], PROFIT), ("two to five times", D["2-5"], HIT), ("over five times", D["5-1000000000.0"], STOCK)]
        items = [(n, 100 * v, c, f"{100 * v:.0f}%") for n, v, c in bands]
        rows = hbars(items, max_value=50, x0=0.4, top=1.6, row=0.85, length=5.0, size=16, bar_h=0.5)
        hd = tx("What a title earns, as a multiple of its cost: shares of all titles", 21, WHITE, bold=True).to_edge(UP, buff=0.6)
        tag = estimate_tag("the Works: lognormal multiples; the median title earns 0.55x, the average about 1x", size=12)
        beat(self,
             "First, what a title earns, as a multiple of what it cost. <bookmark mark='a'/> Almost half earn back less than "
             "half their cost. <bookmark mark='b'/> A quarter earn back some of it. <bookmark mark='c'/> One in six earns up to "
             "double. <bookmark mark='d'/> One in ten earns two to five times. <bookmark mark='e'/> And about "
             f"{100 * D['5-1000000000.0']:.0f} in a hundred earn more than five times. So the typical title loses money, and "
             "the average title only just breaks even, because a rare giant pulls the average up. Hollywood has a saying for "
             "it: nobody knows anything.",
             base=[rows.axis, hd, tag], steps=list(rows))

    def choose(self):
        opts = [("A", "Make any ten", "if nobody knows anything, why pretend?", CABLE),
                ("B", "Make the ten you rate best", "read every script; your ratings will often be wrong", PROFIT),
                ("C", "Make only the five you rate best", "the surest bets; keep half the money", HIT)]
        cards = VGroup()
        for k, (L, t, sub, col) in enumerate(opts):
            box = RoundedRectangle(corner_radius=0.12, width=3.8, height=2.6, stroke_color=col, stroke_width=2.5,
                                   fill_color="#1F2633", fill_opacity=1)
            txt = VGroup(tx(L, 40, col, bold=True), tx(t, 18, WHITE, bold=True), tx(sub, 13, GREY_A)).arrange(DOWN, buff=0.18)
            if txt.width > 3.5:
                txt.scale_to_fit_width(3.5)
            cards.add(VGroup(box, txt.move_to(box)))
        cards.arrange(RIGHT, buff=0.35).move_to([0, 0.2, 0])
        ask = tx("Pause, and choose", 22, STOCK, bold=True).to_edge(DOWN, buff=1.0)
        hd = tx("Thirty pitches, money for ten: how will you choose?", 22, WHITE, bold=True).to_edge(UP, buff=0.6)
        tag = estimate_tag("the Works", size=12)
        beat(self,
             "Now decide, before you see what happens. <bookmark mark='a'/> You could make any ten: if nobody knows anything, "
             "why pretend? <bookmark mark='b'/> You could read every script, rate them all, and make the ten you like best, "
             "knowing that your ratings will often be wrong. <bookmark mark='c'/> Or you could make only the five you like "
             "most, the surest bets, and keep the other half of the money. <bookmark mark='d'/> Spread the risk, trust your "
             "judgment, or concentrate it. Pause here, and pick one.",
             base=[hd, tag], steps=[cards[0], cards[1], cards[2], ask])

    def _slate_bars(self, avg, col, y, x0: float = -3.4):
        bars = VGroup()
        for k, m in enumerate(avg):
            h = min(m, 6.5) * 0.45
            b = Rectangle(width=0.6, height=max(h, 0.03), stroke_width=0, fill_color=col if m >= 1 else FLOP, fill_opacity=0.9)
            b.move_to([x0 + 0.75 * k, y + b.height / 2, 0])
            bars.add(b)
        line = DashedLine([-3.9, y + 0.45, 0], [4.0, y + 0.45, 0], color=GREY_B, stroke_width=1.5)
        lab = tx("break-even", 13, GREY_B).next_to(line, RIGHT, buff=0.1)
        return VGroup(bars, line, lab)

    def random(self):
        r = R["run"]["rules"]["random"]
        g = self._slate_bars(r["avg_sorted"], PROFIT, -2.2)
        hd = tx("A: any ten titles, best to worst (average over 4,000 years)", 20, WHITE, bold=True).to_edge(UP, buff=0.6)
        st = tx(f"return {100 * r['ret']:+.0f}% a year; a losing year {100 * r['p_loss']:.0f} times in 100", 20, LOSS, bold=True).move_to([0, 2.0, 0])
        tag = estimate_tag("the Works", size=12)
        beat(self,
             "Here is what each choice does, averaged over four thousand years of luck. First, any ten. <bookmark mark='a'/> "
             "Line the ten titles up from best to worst: the best earns a few times its cost, and seven of the ten lose money. "
             f"<bookmark mark='b'/> The slate about breaks even, and in {100 * r['p_loss']:.0f} years out of a hundred you lose "
             "money overall. Spreading the risk is not enough when most of what you spread it over loses.",
             base=[hd, tag], steps=[g, st])

    def judgment(self):
        r = R["run"]["rules"]["judgment"]
        g = self._slate_bars(r["avg_sorted"], PROFIT, -2.2)
        hd = tx("B: the ten you rate best, best to worst", 20, WHITE, bold=True).to_edge(UP, buff=0.6)
        st = tx(f"return {100 * r['ret']:+.0f}% a year; a losing year {100 * r['p_loss']:.0f} times in 100; "
                f"{100 * r['losers']:.0f}% of titles still lose", 19, PROFIT, bold=True).move_to([0, 2.0, 0])
        tag = estimate_tag("the Works: you rate each pitch with an error as large as the spread of outcomes", size=12)
        beat(self,
             "Second, the ten you rate best, with errors in your ratings as large as the real differences between the "
             f"pitches. <bookmark mark='a'/> The best title now earns about {r['avg_sorted'][0]:.1f} times its cost. "
             f"<bookmark mark='b'/> The slate returns {100 * r['ret']:.0f} per cent a year and loses money only "
             f"{100 * r['p_loss']:.0f} years in a hundred. Yet half of the titles you chose still lose money. Good judgment does "
             "not avoid flops; it raises the odds that the slate contains a hit.",
             base=[hd, tag], steps=[g, st])

    def half(self):
        h = R["run"]["half"]
        r = R["run"]["rules"]["judgment"]
        g = self._slate_bars(h["avg_sorted"], HIT, -2.2, x0=-1.6)
        hd = tx("C: only the five you rate best", 20, WHITE, bold=True).to_edge(UP, buff=0.6)
        st = tx(f"return {100 * h['ret']:+.0f}% on the money spent; profit ${h['profit'] / 1e6:.0f}m a year against "
                f"${r['profit'] / 1e6:.0f}m for ten", 19, HIT, bold=True).move_to([0, 2.0, 0])
        tag = estimate_tag("the Works: the same judgment, half the slate; the other half of the budget earns nothing", size=12)
        beat(self,
             "Third, only the five you like most. <bookmark mark='a'/> Each title you make is, on average, a better one, and "
             f"the slate returns {100 * h['ret']:.0f} per cent on the money it uses. <bookmark mark='b'/> But in dollars it "
             f"earns less: about {h['profit'] / 1e6:.0f} million a year, against {r['profit'] / 1e6:.0f} million for ten, "
             "because the pitches you rated sixth to tenth still earn more than they cost, on average, and you left them "
             "unmade. If you chose B, the arithmetic is on your side: make every project you can afford that should, on "
             "average, earn back its cost.",
             base=[hd, tag], steps=[g, st])

    def skill(self):
        Nz = R["run"]["noise"]
        items = [(f"judgment error {k:.1f}" + (" (nearly random)" if k >= 5 else ""), 100 * v["ret"], PROFIT if v["ret"] > 0.5 else CABLE,
                  f"{100 * v['ret']:+.0f}% a year; loses {100 * v['p_loss']:.0f}% of years") for k, v in Nz.items()]
        rows = hbars(items, max_value=130, x0=0.6, top=1.6, row=0.85, length=4.2, size=15, bar_h=0.5)
        hd = tx("The slate's return by how good your judgment is", 21, WHITE, bold=True).to_edge(UP, buff=0.6)
        tag = estimate_tag("the Works: judgment error as a log standard deviation; outcomes spread 1.1", size=12)
        ks = list(Nz)
        beat(self,
             "How much is judgment worth? <bookmark mark='a'/> A studio that could judge pitches almost perfectly would return "
             f"about {100 * Nz[ks[0]]['ret']:.0f} per cent a year. <bookmark mark='b'/> As its errors grow, <bookmark mark='c'/> "
             "to yours, <bookmark mark='d'/> and beyond, the return falls, <bookmark mark='e'/> and with judgment that is nearly "
             f"a coin toss it is about {100 * Nz[ks[-1]]['ret']:.0f}. That gap is why studios pay so much for the few producers "
             "and executives with a record of hits, and why such a record is so hard to tell from luck, when even a good "
             "judge's slate is full of flops.",
             base=[rows.axis, hd, tag], steps=list(rows))

    def hits(self):
        r = R["run"]["rules"]["judgment"]
        D = R["run"]["dist"]
        c = stat_cards([(f"{100 * r['top_share']:.0f}%", "of a year's revenue from its single biggest title (median year)", HIT),
                        (f"{100 * D['top10_share']:.0f}%", "of all revenue from the top tenth of titles", STOCK)], y=0.4, size=44, span=11)
        tag = estimate_tag("the Works", size=12)
        beat(self,
             f"<bookmark mark='a'/> In a typical year, the single biggest title brings in {100 * r['top_share']:.0f} per cent of "
             f"the slate's revenue. <bookmark mark='b'/> Across all titles, the top tenth earn {100 * D['top10_share']:.0f} per "
             "cent of the money. The hit pays for the slate. What a studio really sells is the portfolio.",
             base=[tag], steps=list(c))

    def lesson(self):
        lines = [("most titles lose money; a few earn many times their cost", HIT),
                 ("judgment raises the odds of a hit; it cannot remove the flops", PROFIT),
                 ("so a studio sells a portfolio, not a film", STOCK),
                 ("and needs enough titles for the hits to arrive", DIS)]
        g = VGroup(*[tx(t, 20, c, bold=True) for t, c in lines]).arrange(DOWN, aligned_edge=LEFT, buff=0.42).move_to([0, -0.1, 0])
        beat(self,
             "<bookmark mark='a'/> Most titles lose money, and a few earn many times their cost. <bookmark mark='b'/> "
             "Judgment raises the odds of a hit, but cannot remove the flops. <bookmark mark='c'/> A studio's product is its "
             "portfolio, <bookmark mark='d'/> and it needs enough titles each year for the hits to arrive. Hold on to that "
             "last point: scale comes back in every chapter of this film.",
             base=[head("Run it: what the slate taught")], steps=list(g))
