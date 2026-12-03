from __future__ import annotations

from videos.industry.industry46.common import *  # noqa: F403


class Run(VoiceoverScene):
    def construct(self):
        card(self, 1, "Run it: keep your fee", "An index rival halves its fee: cut yours, or keep it and lose customers?",
             "Chapter one. Run it. You run an active fund manager, and an index fund that already costs a sixth of yours has "
             "just halved its fee. What do you do?", lit=("unit", "make", "change"))
        self.board()
        self.rival()
        self.year_one()
        self.assets()
        self.profits()
        self.totals()
        self.crash()
        self.investor()
        self.lesson()

    def board(self):
        Fm = R["run"]["family"]
        jar = draw.fund_jar(1.7, fill=0.75, color=ACTIVE).move_to([-4.6, 0.2, 0])
        jl = tx(f"${Fm['aum0']:.0f}bn of savings", 16, ACTIVE, bold=True).next_to(jar, DOWN, buff=0.3)
        lines = VGroup(tx(f"your fee: {pct(Fm['fee'])} of the assets, every year", 18, FEE, bold=True),
                       tx(f"costs: ${Fm['fixed']:.2f}bn a year whatever the size, plus {pct(Fm['variable'])} of assets", 18, OUT, bold=True),
                       tx(f"your funds earn the market's {100 * Fm['market']:.0f}% a year, before your fee", 18, MARKET, bold=True),
                       tx(f"new money: {100 * Fm['pull']:.0f}% of assets a year, if your fee matched the index's", 18, IN, bold=True),
                       tx(f"each 0.1 point of fee above the index's drives away {Fm['sensitivity'] / 10:.1f}% a year", 18, ACTIVE, bold=True)
                       ).arrange(DOWN, aligned_edge=LEFT, buff=0.3).move_to([1.4, 0.0, 0])
        for l_ in lines:
            if l_.width > 9.0:
                l_.scale_to_fit_width(9.0)
        tag = estimate_tag("the Works: every number is this series' assumption (explainer/industry/works/fund.py)", size=12)
        beat(self,
             "Your firm is one of the Works: model companies built in code for these films, each run from its own operations, "
             "so that every number it reports can be traced to a rule you can see. "
             f"<bookmark mark='a'/> It manages {Fm['aum0']:.0f} billion dollars of other people's savings and "
             f"charges {pct(Fm['fee'])} of it every year: six dollars on each thousand. <bookmark mark='b'/> Its costs are "
             f"portfolio managers, analysts and systems, about {1000 * Fm['fixed']:.0f} million dollars a year however much it "
             f"manages, plus {pct(Fm['variable'])} of the assets for administration and the platforms that sell its funds. "
             f"<bookmark mark='c'/> Its funds earn what the market earns, {100 * Fm['market']:.0f} per cent a year before its fee: "
             "as chapter three will show, that is what active funds do on average. <bookmark mark='d'/> New money arrives "
             f"steadily, {100 * Fm['pull']:.0f} per cent of the assets a year, <bookmark mark='e'/> but customers leave faster the "
             "more you charge than the index fund down the road.",
             base=[jar, jl, tag], steps=list(lines))

    def rival(self):
        U = R["run"]
        Fm = U["family"]
        idx_ = draw.basket(2.4, color=INDEX).move_to([-4.0, 0.6, 0])
        old = tx(f"{pct(Fm['rival'])}", 34, GREY_B, bold=True).move_to([-4.6, -1.3, 0])
        cross = Line(old.get_left(), old.get_right(), color=OUT, stroke_width=4)
        new = tx(f"{pct(Fm['rival_cut'])}", 40, INDEX, bold=True).next_to(old, RIGHT, buff=0.5)
        rows = []
        for fe in U["fees"]:
            name, col = CHOICE[fe]
            o = U["outs"][10][fe]
            rows.append((name, 100 * o["flow_rate"], col, f"{100 * o['flow_rate']:+.1f}% a year"))
        bars = hbars(rows, max_value=4.5, x0=3.0, top=1.2, row=0.85, length=3.0, size=17, bar_h=0.45)
        hd = tx("net new money, as a share of your assets", 18, WHITE, bold=True).move_to([2.6, 2.2, 0])
        tag = estimate_tag("the Works", size=12)
        beat(self,
             f"<bookmark mark='a'/> The rival is an index fund. It charged {pct(Fm['rival'])}; this year it halves that to "
             f"{pct(Fm['rival_cut'])}. <bookmark mark='b'/> You have three choices, and each has a price in customers. Keep your "
             f"fee, and lose {-100 * U['outs'][10][0.006]['flow_rate']:.1f} per cent of your assets a year to the gap. "
             "<bookmark mark='c'/> Trim it to 0.45 per cent, and lose half as many. <bookmark mark='d'/> Or cut it to 0.30 per "
             "cent, and the outflow stops: the new money just balances the customers who still leave. Your board wants profit, "
             "and it will judge you over ten years. Which do you choose? Pause here, and pick one before the years run.",
             base=[idx_, old, hd, bars.axis, tag], steps=[VGroup(cross, new)] + list(bars))

    def year_one(self):
        U = R["run"]
        Fm = U["family"]
        rows = [["", "revenue", "costs", "profit", "margin"]]
        cols = [[None] * 5]
        for fe in U["fees"]:
            p = U["runs"][10][fe]
            name, col = CHOICE[fe]
            rows.append([name, f"${1000 * p['revenue'][0]:.0f}m", f"${1000 * p['costs'][0]:.0f}m", f"{'+' if p['profit'][0] >= 0 else '-'}${abs(1000 * p['profit'][0]):.0f}m",
                         f"{100 * p['margin'][0]:.0f}%"])
            cols.append([col, WHITE, WHITE, (IN if p["profit"][0] > 0 else OUT), WHITE])
        t = table(rows, col_x=[-5.6, -1.6, 0.6, 2.8, 5.0], top=1.6, row_h=0.75, size=19, colors=cols)
        note = tx(f"the fee that just covers your costs today: {pct(U['lowest'])}", 19, STOCK, bold=True).move_to([0, -1.9, 0])
        hd = tx("The first year: the same $100bn, three prices", 22, WHITE, bold=True).to_edge(UP, buff=0.6)
        tag = estimate_tag("the Works", size=12)
        beat(self,
             "Start with the first year, on the same hundred billion. <bookmark mark='a'/> At 0.60 per cent you take in 600 "
             "million dollars and keep 250 of it. <bookmark mark='b'/> At 0.45, the revenue falls by a quarter but the costs do "
             "not move, so the profit falls by three fifths. <bookmark mark='c'/> At 0.30, you lose money: the cut gives away "
             "more than the whole profit. <bookmark mark='d'/> At this size the lowest fee that covers your costs is "
             f"{pct(U['lowest'])}, seven times the index fund's new price. You cannot match the index fund, whatever you choose; "
             "the only question is how much to give up, and for what.",
             base=[hd, t[0], tag], steps=[t[1], t[2], t[3], note])

    def assets(self):
        U = R["run"]
        ser = {CHOICE[fe][0]: ({t + 1: v for t, v in enumerate(U["runs"][20][fe]["aum"])} | {21: U["runs"][20][fe]["end"]}, CHOICE[fe][1])
               for fe in U["fees"]}
        ch = line_chart(ser, x=(1, 21), y=(0, 320), xticks=[1, 6, 11, 16, 21], yticks=[0, 100, 200, 300],
                        xfmt=lambda v: f"yr {int(v) - 1}", yfmt=lambda v: f"${v:.0f}bn", ylabel="assets under management",
                        width=8.4, height=4.3, center=(-1.3, -0.45))
        tag = estimate_tag("the Works", size=12)
        L, Lb = ch.lines, ch.labels
        o = U["outs"][20]
        beat(self,
             "Now let twenty years run. <bookmark mark='a'/> Keep your fee and your assets still grow, slowly, to "
             f"{o[0.006]['aum']:.0f} billion: the market adds more each year than your customers take away. "
             "<bookmark mark='b'/> Trim it and you end in between. <bookmark mark='c'/> Cut it and you have "
             f"{o[0.003]['aum']:.0f} billion, three times where you started. If you chose to cut, this is your moment: on size, "
             "cutting wins easily, and the league tables of fund managers rank by size.",
             base=[ch.frame, tag], steps=[VGroup(L[k], Lb[k]) for k in ser])

    def profits(self):
        U = R["run"]
        ser = {CHOICE[fe][0]: ({t + 1: 1000 * v for t, v in enumerate(U["runs"][20][fe]["profit"])}, CHOICE[fe][1]) for fe in U["fees"]}
        ch = line_chart(ser, x=(1, 20), y=(-100, 500), xticks=[1, 5, 10, 15, 20], yticks=[-100, 0, 100, 200, 300, 400, 500],
                        xfmt=lambda v: f"yr {int(v)}", yfmt=lambda v: f"${v:.0f}m", ylabel="profit each year",
                        width=8.4, height=4.3, center=(-1.3, -0.45), nudge={CHOICE[0.0045][0]: -0.12})
        zero = DashedLine(ch.ax.c2p(1, 0), ch.ax.c2p(20, 0), color=GREY_B, stroke_width=1.5)
        tag = estimate_tag("the Works", size=12)
        L, Lb = ch.lines, ch.labels
        o = U["outs"][20]
        beat(self,
             "But you are paid on profit, not size. <bookmark mark='a'/> Keeping the fee earns the most every single year, "
             f"rising to {1000 * o[0.006]['last']:.0f} million in year twenty. <bookmark mark='b'/> Trimming starts far lower and "
             "catches up only slowly. <bookmark mark='c'/> Cutting loses money at first and, even at the end, earns about half "
             "what keeping does. Why does the shrinking firm earn the most? Because the fee is charged on the whole stock of "
             "savings every year, while the customers who leave take only a few per cent of it a year. A slow leak from a "
             "full jar still leaves a full jar for a long time.",
             base=[ch.frame, zero, tag], steps=[VGroup(L[k], Lb[k]) for k in ser])

    def totals(self):
        U = R["run"]
        items = []
        for fe in U["fees"]:
            name, col = CHOICE[fe]
            items.append((name.split(":")[0], U["outs"][10][fe]["profit"], col, bn(U["outs"][10][fe]["profit"], 2)))
        b10 = vbars(items, base_y=-2.2, height=3.4, width=1.1, gap=0.4, size=16, max_value=7, x0=-4.9)
        items20 = []
        for fe in U["fees"]:
            name, col = CHOICE[fe]
            items20.append((name.split(":")[0], U["outs"][20][fe]["profit"], col, bn(U["outs"][20][fe]["profit"], 2)))
        b20 = vbars(items20, base_y=-2.2, height=3.4, width=1.1, gap=0.4, size=16, max_value=7, x0=1.9)
        h1 = tx("profit over 10 years", 19, WHITE, bold=True).move_to([-3.4, 2.0, 0])
        h2 = tx("profit over 20 years", 19, WHITE, bold=True).move_to([3.4, 2.0, 0])
        tag = estimate_tag("the Works (no discounting: a dollar in year twenty counts as much as one today)", size=12)
        o10, o20 = U["outs"][10], U["outs"][20]
        beat(self,
             f"<bookmark mark='a'/> Add it up. Over ten years, keeping the fee makes {o10[0.006]['profit']:.1f} billion dollars, "
             "nearly twice what trimming makes, and cutting loses money. <bookmark mark='b'/> Over twenty years the gap narrows, "
             "but it does not close. Keeping wins over any horizon a board looks at, even though it ends with the smallest "
             "firm. If you kept your fee, you chose what most of the industry has chosen.",
             base=[tag], steps=[VGroup(b10, h1), VGroup(b20, h2)])

    def crash(self):
        U = R["run"]
        C = U["crash"]
        items = []
        for fe in U["fees"]:
            name, col = CHOICE[fe]
            items.append((name, C["outs"][fe]["profit"], col, bn(C["outs"][fe]["profit"], 2)))
        rows = hbars(items, max_value=3.0, x0=0.4, top=1.3, row=0.9, length=5.0, size=18, bar_h=0.5)
        hd = tx("Ten years with a 30% fall in year three: total profit", 22, WHITE, bold=True).to_edge(UP, buff=0.7)
        note = tx("revenue falls with the market; most costs do not", 18, STOCK, bold=True).to_edge(DOWN, buff=1.0)
        tag = estimate_tag("the Works", size=12)
        beat(self,
             "One more test. <bookmark mark='a'/> Let the market fall thirty per cent in the third year. Keeping the fee still "
             f"makes {C['outs'][0.006]['profit']:.1f} billion over the decade, <bookmark mark='b'/> trimming less than half as "
             "much, <bookmark mark='c'/> and cutting loses money. <bookmark mark='d'/> A fall in the market cuts every firm's "
             "revenue at once, because the fee is a share of the assets, while the analysts and the systems cost what they "
             "cost. The lower your fee, the closer you already are to that edge.",
             base=[rows.axis, hd, tag], steps=list(rows) + [note])

    def investor(self):
        U = R["run"]
        inv = U["investor"]
        Fm = U["family"]
        items = [("no fee at all", inv[0.0], MARKET, f"${inv[0.0]:,.0f}"),
                 (f"the index fund, {pct(Fm['rival_cut'])}", inv[Fm["rival_cut"]], INDEX, f"${inv[Fm['rival_cut']]:,.0f}"),
                 (f"your fund, {pct(Fm['fee'])}", inv[Fm["fee"]], ACTIVE, f"${inv[Fm['fee']]:,.0f}")]
        rows = hbars(items, max_value=60000, x0=-0.4, top=1.3, row=0.9, length=5.6, size=18, bar_h=0.5)
        hd = tx("Your customer's side: $10,000 for 30 years at 6% a year, before fees", 21, WHITE, bold=True).to_edge(UP, buff=0.7)
        gap = inv[Fm["rival_cut"]] - inv[Fm["fee"]]
        note = tx(f"the difference: ${gap:,.0f}, for the same market", 19, STOCK, bold=True).to_edge(DOWN, buff=1.0)
        tag = estimate_tag("this series' calculation", size=12)
        beat(self,
             "Now look from the other side of the table. <bookmark mark='a'/> Ten thousand dollars earning six per cent a year "
             f"for thirty years, with no fee at all, becomes about {round(inv[0.0], -3):,.0f} dollars. <bookmark mark='b'/> The "
             "index fund's fee barely dents it. <bookmark mark='c'/> Yours takes a visible slice. <bookmark mark='d'/> Your "
             f"customer pays {gap:,.0f} dollars more than the index fund's customer, for exactly the same market: about "
             f"{100 * gap / inv[Fm['rival_cut']]:.0f} per cent of their savings. That is the money your firm keeps by keeping its "
             "fee, and the reason your customers keep leaving.",
             base=[rows.axis, hd, tag], steps=list(rows) + [note])

    def lesson(self):
        lines = [("the fee is charged on the whole stock of savings, every year", FEE),
                 ("customers leave a few per cent a year, so keeping the fee pays", ACTIVE),
                 ("an active manager's costs are above the index fund's whole fee", OUT),
                 ("so average fees fall as customers move to cheaper funds, more than as managers cut", INDEX)]
        g = VGroup(*[tx(t, 20, c, bold=True) for t, c in lines]).arrange(DOWN, aligned_edge=LEFT, buff=0.42).move_to([0, -0.1, 0])
        tag = estimate_tag("this series' reading of the Works", size=12)
        beat(self,
             "What the run teaches. <bookmark mark='a'/> A fund manager's fee is charged on the whole stock of savings, "
             "every year. <bookmark mark='b'/> Its customers leave only a few per cent a year, so keeping the fee pays for a long "
             "time. <bookmark mark='c'/> And an active manager cannot match an index fund anyway: its costs alone are more than "
             "the index fund's whole fee. <bookmark mark='d'/> So the industry's average fee falls less because managers cut "
             "than because customers, slowly, move to cheaper funds; the fund industry's own association, in chapter four, "
             "puts the decline partly down to exactly that.",
             base=[head("Run it: keep your fee"), tag], steps=list(g))
