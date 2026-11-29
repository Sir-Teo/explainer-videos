from __future__ import annotations

from videos.industry.industry46.common import *  # noqa: F403


class Beat(VoiceoverScene):
    def construct(self):
        card(self, 3, "Beating the market", "Can active managers, as a group, beat the market? Can any one of them?",
             "Chapter three. Beating the market: what active managers sell, and how often they deliver it.", lit=("unit", "moat"))
        self.arithmetic()
        self.costs()
        self.thirty()
        self.scorecard()
        self.medians()
        self.luck()
        self.why()
        self.lesson()

    def arithmetic(self):
        mkt = Rectangle(width=10.0, height=1.1, stroke_width=0, fill_color=MARKET, fill_opacity=0.6).move_to([0, 1.5, 0])
        ml = tx("the market: every share, owned by someone", 18, WHITE, bold=True).move_to(mkt)
        ix = Rectangle(width=4.0, height=1.1, stroke_width=0, fill_color=INDEX, fill_opacity=0.85).move_to([-3.0, -0.2, 0])
        ac = Rectangle(width=6.0, height=1.1, stroke_width=0, fill_color=ACTIVE, fill_opacity=0.85).move_to([2.0, -0.2, 0])
        il = tx("index investors: hold the market", 16, "#0E1117", bold=True).move_to(ix)
        al = tx("active investors: hold the rest, which is also the market", 16, "#0E1117", bold=True).move_to(ac)
        if al.width > 5.8:
            al.scale_to_fit_width(5.8)
        eq = tx("before costs, the average active dollar earns exactly the market's return", 19, STOCK, bold=True).move_to([0, -1.8, 0])
        tag = estimate_tag("William Sharpe, 'The Arithmetic of Active Management' (1991): an identity, not a finding", size=12)
        beat(self,
             "Start with a piece of arithmetic the economist William Sharpe published in 1991. <bookmark mark='a'/> Every share "
             "in the market is owned by someone. <bookmark mark='b'/> Some owners hold the whole market in proportion: the index "
             "investors. <bookmark mark='c'/> Everyone else holds the rest, and since the index investors hold the market, the "
             "rest is the market too. <bookmark mark='d'/> So before costs, the average dollar managed actively must earn "
             "exactly the market's return. For every manager who beats it, another, somewhere, falls short by the same amount.",
             base=[tag], steps=[VGroup(mkt, ml), VGroup(ix, il), VGroup(ac, al), eq])

    def costs(self):
        B = R["beat"]
        Sh = B["sharpe"]
        er = R["index"]["er"]
        items = [("the market, before costs", 100 * Sh["market"], MARKET, f"{100 * Sh['market']:.2f}%"),
                 (f"index funds, after {er['index'][2024]:.2f}%", 100 * Sh["index"], INDEX, f"{100 * Sh['index']:.2f}%"),
                 (f"active funds, after {er['active'][2024]:.2f}%", 100 * Sh["active"], ACTIVE, f"{100 * Sh['active']:.2f}%")]
        rows = hbars(items, max_value=6.5, x0=-0.2, top=1.3, row=0.95, length=6.0, size=18, bar_h=0.5)
        hd = tx("A year in a market that returns 6%, after the average fee", 22, WHITE, bold=True).to_edge(UP, buff=0.7)
        note = tx("average fees: asset-weighted expense ratios of American equity mutual funds, 2024", 14, GREY_B).to_edge(DOWN, buff=1.0)
        src = source("Investment Company Institute, 2025 Fact Book (Figure 6.4); this series' arithmetic", size=12)
        beat(self,
             "<bookmark mark='a'/> After costs, the arithmetic turns against the active side. Say the market returns six per "
             f"cent. <bookmark mark='b'/> The average dollar in an American index stock fund paid {er['index'][2024]:.2f} per cent "
             f"in 2024, according to the Investment Company Institute, the funds' own association, and kept "
             f"{100 * Sh['index']:.2f}. <bookmark mark='c'/> The average dollar in an actively managed stock fund paid "
             f"{er['active'][2024]:.2f} per cent and kept {100 * Sh['active']:.2f}. The gap is the fee, and it is there every year, "
             "in every market.",
             base=[rows.axis, hd, src, note], steps=list(rows))

    def thirty(self):
        B = R["beat"]
        er = R["index"]["er"]
        gap = er["active"][2024] - er["index"][2024]
        yrs = list(range(0, 31))
        ser = {"index fund": ({y: 10_000 * (1 + R["beat"]["sharpe"]["index"]) ** y for y in yrs}, INDEX),
               "average active fund": ({y: 10_000 * (1 + R["beat"]["sharpe"]["active"]) ** y for y in yrs}, ACTIVE)}
        ch = line_chart(ser, x=(0, 30), y=(0, 60000), xticks=[0, 10, 20, 30], yticks=[0, 20000, 40000, 60000],
                        xfmt=lambda v: f"yr {int(v)}", yfmt=lambda v: f"${v / 1000:.0f}k", ylabel="$10,000 at 6% a year, less the fee",
                        width=8.4, height=4.2, center=(-1.2, -0.45), nudge={"average active fund": -0.15})
        L, Lb = ch.lines, ch.labels
        gap_t = tx(f"${B['take']:,.0f} apart", 20, STOCK, bold=True).move_to(ch.ax.c2p(22, 52000))
        tag = estimate_tag("this series' calculation", size=12)
        beat(self,
             f"<bookmark mark='a'/> {gap:.2f} of a percentage point sounds like nothing. <bookmark mark='b'/> Compounded over a "
             f"working life of thirty years, on ten thousand dollars, it is {B['take']:,.0f} dollars: about a sixth of the "
             "final sum, paid for the average active fund's attempt to beat a market it cannot, on average, beat.",
             base=[ch.frame, tag], steps=[VGroup(L["index fund"], Lb["index fund"]),
                                           VGroup(L["average active fund"], Lb["average active fund"], gap_t)])

    def scorecard(self):
        sc = R["beat"]["score"]["passive_eq"]
        items = [(f"over {k} year{'s' if k > 1 else ''}", v, ACTIVE if v < 50 else IN, f"{v}%") for k, v in sc.items()]
        bars = vbars(items, base_y=-2.2, height=3.6, width=1.3, gap=0.8, size=19, max_value=100, x0=-3.75)
        half = DashedLine([-4.6, -2.2 + 1.8, 0], [3.0, -2.2 + 1.8, 0], color=GREY_B, stroke_width=1.5)
        hl = tx("half", 14, GREY_B).next_to(half, LEFT, buff=0.1)
        hd = tx("T. Rowe Price's U.S. equity funds that beat the median index fund of their kind", 21, WHITE, bold=True).to_edge(UP, buff=0.6)
        src = source("T. Rowe Price Group, Form 10-K for 2025 (Morningstar data, periods to December 2025)", size=12)
        beat(self,
             "What about one manager? T. Rowe Price publishes its own scorecard in its annual report, which few firms do. "
             f"<bookmark mark='a'/> Over one year, {sc[1]} per cent of its American stock funds beat the median index fund of the "
             f"same kind. <bookmark mark='b'/> Over three years, {sc[3]}. <bookmark mark='c'/> Over five, {sc[5]}. "
             f"<bookmark mark='d'/> Over ten, {sc[10]}. A well-regarded firm with a long record, publishing its own numbers: "
             "fewer than half of its stock funds beat a cheap index fund over any of these periods.",
             base=[half, hl, hd, src], steps=list(bars))

    def medians(self):
        S = R["beat"]["score"]
        rows = [["share of funds beating ...", "1 year", "3 years", "5 years", "10 years"],
                ["the median index fund (equity)"] + [f"{S['passive_eq'][k]}%" for k in (1, 3, 5, 10)],
                ["the median fund of any kind (equity)"] + [f"{S['median_eq'][k]}%" for k in (1, 3, 5, 10)],
                ["the benchmark itself (equity composites)"] + [f"{S['bench_eq'][k]}%" for k in (1, 3, 5, 10)]]
        cols = [[None] * 5, [INDEX] + [WHITE] * 4, [ACTIVE] + [WHITE] * 4, [STOCK] + [WHITE] * 4]
        t = table(rows, col_x=[-6.2, -0.4, 1.4, 3.2, 5.0], top=1.4, row_h=0.85, size=18, colors=cols)
        note = tx("it beats other active managers more often than not; it beats the index less often than not", 17, STOCK, bold=True).to_edge(DOWN, buff=1.1)
        src = source("T. Rowe Price Group, Form 10-K for 2025", size=12)
        beat(self,
             "The same report shows why both sides can claim victory. <bookmark mark='a'/> Against index funds, under half. "
             f"<bookmark mark='b'/> Against the median of all funds, which includes the expensive active ones, "
             f"{S['median_eq'][10]} per cent of its stock funds came out ahead over ten years: better than a coin. "
             f"<bookmark mark='c'/> Against the bare benchmark index, which pays no fees at all, its stock portfolios won "
             f"{S['bench_eq'][1]} per cent of the time over one year and {S['bench_eq'][10]} over ten. <bookmark mark='d'/> A good "
             "active manager beats other active managers. Beating the index after fees is the hard part.",
             base=[t[0], src], steps=[t[1], t[2], t[3], note])

    def luck(self):
        Lk = R["beat"]["luck"]
        ks = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
        items = [(f"{k}", Lk["streak"][k], HEDGE, f"{Lk['streak'][k]}") for k in ks]
        bars = vbars(items, base_y=-2.2, height=3.6, width=0.7, gap=0.35, size=15, max_value=550).move_to([0.2, -0.4, 0])
        xl = tx("years in a row beating the market", 15, GREY_A).next_to(bars, DOWN, buff=0.2)
        hd = tx("1,000 managers with no skill at all: each year a coin toss", 22, WHITE, bold=True).to_edge(UP, buff=0.6)
        coins = VGroup(*[draw.coin(0.16) for _ in range(12)]).arrange_in_grid(rows=2, cols=6, buff=0.12).move_to([4.6, 1.6, 0])
        tag = estimate_tag("the Works: one simulated draw (explainer/industry/works/fund.py, luck)", size=12)
        beat(self,
             "And the managers who do beat the market for years on end? <bookmark mark='a'/> Give a thousand managers no skill "
             "whatever: each year, each has an even chance of beating the market, like a coin toss. <bookmark mark='b'/> After "
             f"one year, {Lk['streak'][1]} have beaten it. <bookmark mark='c'/> After five years in a row, {Lk['streak'][5]} "
             f"still have, by luck alone, and each has a five-year record to advertise. <bookmark mark='d'/> After seven, "
             f"{Lk['streak'][7]}; after nine, {Lk['streak'][9]}. In a field of thousands of funds, a run of good years proves "
             "very little.",
             base=[hd, tag, xl], steps=[coins, bars[0], VGroup(*bars[1:5]), VGroup(*bars[5:])])

    def why(self):
        g = bullets(["the chance of finding the manager who does beat it",
                     "advice: the adviser who sells the fund is often paid by it (chapter six)",
                     "habit: most savers never move their money (the Run it)",
                     "markets that indexes cover poorly: small firms, credit, private assets",
                     "a manager who calms you down in a crash is worth something too"], size=19,
                    head="Why money still pays for active management", head_color=ACTIVE).move_to([0, 0.1, 0])
        tag = estimate_tag("this series' reading", size=12)
        beat(self,
             "So why do people still pay? <bookmark mark='a'/> In this series' reading there are five reasons. "
             "<bookmark mark='b'/> Some managers do have skill, and the hope of finding one is worth paying for. "
             "<bookmark mark='c'/> Many funds are sold by advisers who are paid, one way or another, by the funds they sell. "
             "<bookmark mark='d'/> Most savers never move their money, as the Run it assumed. <bookmark mark='e'/> Some markets "
             "are hard to index: small companies, loans, private businesses. <bookmark mark='f'/> And a manager who keeps a "
             "client from selling at the bottom of a crash may be worth the fee on its own.",
             base=[tag], steps=list(g))

    def lesson(self):
        lines = [("before costs, active managers as a group earn the market", MARKET),
                 ("after costs, they must earn less, by the fee", ACTIVE),
                 ("even good managers beat the index less than half the time", STOCK),
                 ("long winning streaks are what luck alone produces", HEDGE)]
        g = VGroup(*[tx(t, 20, c, bold=True) for t, c in lines]).arrange(DOWN, aligned_edge=LEFT, buff=0.42).move_to([0, -0.1, 0])
        tag = estimate_tag("this series' reading", size=12)
        beat(self,
             "So: <bookmark mark='a'/> before costs, active managers as a group earn the market's return. "
             "<bookmark mark='b'/> After costs they must earn less, by the fee. <bookmark mark='c'/> Even a good manager, on its "
             "own count, beats a cheap index fund less than half the time. <bookmark mark='d'/> And long winning streaks are "
             "exactly what luck alone produces.",
             base=[head("Beating the market"), tag], steps=list(g))
