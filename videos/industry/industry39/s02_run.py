from __future__ import annotations

from videos.industry.industry39.common import *  # noqa: F403


class Run(VoiceoverScene):
    def construct(self):
        card(self, 1, "Run it: green-light a slate", "Thirty pitches, money for ten. Which do you make?",
             "Chapter one. Run it. You run a film and television studio. Thirty projects are pitched to you this year, and you "
             "have the money to make ten.", lit=("unit", "dollar"))
        self.pitches()
        self.spread()
        self.random()
        self.judgment()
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
             f"<bookmark mark='a'/> Here are the {Sl['pitches']} pitches: films and series, each with a script, a director, "
             f"perhaps a star. <bookmark mark='b'/> Each costs about {Sl['budget'] / 1e6:.0f} million dollars to make and to "
             f"market, and you can afford {Sl['n']}. You must choose before anyone has seen a frame.",
             base=[tag], steps=[cards, c])

    def spread(self):
        D = R["run"]["dist"]
        Sl = R["run"]["slate"]
        bands = [("earns under half its cost", D["0-0.5"], FLOP), ("half to all of it", D["0.5-1"], CABLE),
                 ("one to two times", D["1-2"], PROFIT), ("two to five times", D["2-5"], HIT), ("over five times", D["5-1000000000.0"], STOCK)]
        items = [(n, 100 * v, c, f"{100 * v:.0f}%") for n, v, c in bands]
        rows = hbars(items, max_value=50, x0=0.4, top=1.6, row=0.85, length=5.0, size=16, bar_h=0.5)
        hd = tx("What a title earns, as a multiple of its cost: shares of all titles", 21, WHITE, bold=True).to_edge(UP, buff=0.6)
        tag = estimate_tag("the Works: lognormal multiples; the median title earns 0.55x, the average about 1x", size=12)
        beat(self,
             "First, what a title earns, as a multiple of what it cost. <bookmark mark='a'/> Almost half earn back less than "
             f"half their cost. <bookmark mark='b'/> A quarter earn back some of it. <bookmark mark='c'/> One in six earns up to "
             f"double. <bookmark mark='d'/> One in ten earns two to five times. <bookmark mark='e'/> And about {100 * D['5-1000000000.0']:.0f} "
             f"in a hundred earn more than five times. The median title earns {Sl['median']:.2f} times its cost; the average, "
             "pulled up by the few hits, about one.",
             base=[rows.axis, hd, tag], steps=list(rows))

    def _slate_bars(self, avg, col, y):
        bars = VGroup()
        for k, m in enumerate(avg):
            h = min(m, 6.5) * 0.45
            b = Rectangle(width=0.6, height=max(h, 0.03), stroke_width=0, fill_color=col if m >= 1 else FLOP, fill_opacity=0.9)
            b.move_to([-3.4 + 0.75 * k, y + b.height / 2, 0])
            bars.add(b)
        line = DashedLine([-3.9, y + 0.45, 0], [4.0, y + 0.45, 0], color=GREY_B, stroke_width=1.5)
        lab = tx("break-even", 13, GREY_B).next_to(line, RIGHT, buff=0.1)
        return VGroup(bars, line, lab)

    def random(self):
        r = R["run"]["rules"]["random"]
        g = self._slate_bars(r["avg_sorted"], PROFIT, -2.2)
        hd = tx("Ten titles picked at random, best to worst (average over 4,000 years)", 20, WHITE, bold=True).to_edge(UP, buff=0.6)
        st = tx(f"return {100 * r['ret']:+.0f}% a year; a losing year {100 * r['p_loss']:.0f} times in 100", 20, LOSS, bold=True).move_to([0, 2.0, 0])
        tag = estimate_tag("the Works", size=12)
        beat(self,
             "Suppose you chose at random. <bookmark mark='a'/> Line the ten titles up from best to worst, averaged over four "
             f"thousand years of luck: the best earns about {r['avg_sorted'][0]:.1f} times its cost, and seven of the ten lose "
             f"money. <bookmark mark='b'/> The slate about breaks even, and {100 * r['p_loss']:.0f} years in a hundred you lose "
             "money overall.",
             base=[hd, tag], steps=[g, st])

    def judgment(self):
        r = R["run"]["rules"]["judgment"]
        g = self._slate_bars(r["avg_sorted"], PROFIT, -2.2)
        hd = tx("Ten titles picked by your judgment, best to worst", 20, WHITE, bold=True).to_edge(UP, buff=0.6)
        st = tx(f"return {100 * r['ret']:+.0f}% a year; a losing year {100 * r['p_loss']:.0f} times in 100; "
                f"{100 * r['losers']:.0f}% of titles still lose", 19, PROFIT, bold=True).move_to([0, 2.0, 0])
        tag = estimate_tag("the Works: you rate each pitch with an error as large as the spread of outcomes", size=12)
        beat(self,
             "Now use your judgment. You rate every pitch, with errors as large as the differences between them, and make "
             f"the ten you like best. <bookmark mark='a'/> The best title now earns about {r['avg_sorted'][0]:.1f} times its cost. "
             f"<bookmark mark='b'/> The slate returns {100 * r['ret']:.0f} per cent a year and loses money only "
             f"{100 * r['p_loss']:.0f} years in a hundred. But half of the titles you chose still lose money. Good judgment "
             "does not avoid flops; it raises the odds that the slate contains a hit.",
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
             f"{100 * Nz[ks[0]]['ret']:.0f} per cent a year. <bookmark mark='b'/> With half the Works' error, "
             f"{100 * Nz[1.0]['ret']:.0f}. <bookmark mark='c'/> With the Works' error, {100 * Nz[2.0]['ret']:.0f}. <bookmark mark='d'/> "
             f"With more, {100 * Nz[3.0]['ret']:.0f}. <bookmark mark='e'/> With judgment that is nearly a coin toss, "
             f"{100 * Nz[ks[-1]]['ret']:.0f}. "
             "In this series' reading, this is why studios pay so much for the few producers and executives with a record of "
             "hits, and why the record is so hard to tell from luck.",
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
             "cent of the money. The hit pays for the slate, and the studio's real product is the portfolio.",
             base=[tag], steps=list(c))

    def lesson(self):
        lines = [("most titles lose money; a few earn many times their cost", HIT),
                 ("judgment raises the odds of a hit; it cannot remove the flops", PROFIT),
                 ("so a studio sells a portfolio, not a film", STOCK),
                 ("and needs enough titles for the hits to arrive", DIS)]
        g = VGroup(*[tx(t, 20, c, bold=True) for t, c in lines]).arrange(DOWN, aligned_edge=LEFT, buff=0.42).move_to([0, -0.1, 0])
        beat(self,
             "So: <bookmark mark='a'/> most titles lose money, and a few earn many times their cost. <bookmark mark='b'/> "
             "Judgment raises the odds of a hit, but cannot remove the flops. <bookmark mark='c'/> A studio's product is its "
             "portfolio, <bookmark mark='d'/> and it needs enough titles each year for the hits to arrive. Scale, again.",
             base=[head("Run it: what the slate taught")], steps=list(g))
