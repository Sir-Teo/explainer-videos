from __future__ import annotations

from videos.industry.industry47.common import *  # noqa: F403


class Arith(VoiceoverScene):
    def construct(self):
        card(self, 2, "The buyout's arithmetic", "Where does a buyout's profit come from?",
             "Chapter two. The buyout's arithmetic: three sources of profit, and a model in a few rows.", lit=("unit", "dollar"))
        self.three()
        self.bridge()
        self.model()
        self.multiple()
        self.leverage()

    def three(self):
        g = VGroup(VGroup(tx("1. the company earns more", 22, EQUITY, bold=True), tx("growth in EBITDA, at the same price per dollar of it", 16, GREY_A)
                          ).arrange(DOWN, aligned_edge=LEFT, buff=0.08),
                   VGroup(tx("2. buyers pay more per dollar", 22, STOCK, bold=True), tx("a higher multiple of EBITDA at the sale than at the purchase", 16, GREY_A)
                          ).arrange(DOWN, aligned_edge=LEFT, buff=0.08),
                   VGroup(tx("3. the company repays its debt", 22, LP, bold=True), tx("cash from the business goes to the lenders, so more of the value is the owners'", 16, GREY_A)
                          ).arrange(DOWN, aligned_edge=LEFT, buff=0.08)).arrange(DOWN, aligned_edge=LEFT, buff=0.45).move_to([0.4, 0.0, 0])
        tag = estimate_tag("this series' explanation", size=12)
        beat(self,
             "A buyout makes money in three ways. <bookmark mark='a'/> The company earns more: if its EBITDA grows and buyers "
             "pay the same multiple, it is worth more. <bookmark mark='b'/> Buyers pay more for each dollar of earnings: the "
             "multiple at the sale is higher than at the purchase. <bookmark mark='c'/> And the company repays its debt out of "
             "its own cash, so that at the sale more of its value belongs to the owners.",
             base=[tag], steps=list(g))

    def bridge(self):
        A = R["arith"]
        b = A["bridge"]
        rr = A["run"]
        steps = [("your money in", rr["equity"], EQUITY, "total"), ("EBITDA growth", b["growth"], EQUITY, "delta"),
                 ("multiple", b["multiple"], STOCK, "delta"), ("debt repaid", b["paydown"], LP, "delta"), ("fees", b["fees"], OUT, "delta"),
                 ("your money out", rr["value"], EQUITY, "total")]
        wf = waterfall(steps, lo=0, hi=1400, width=10.6, height=3.9, base_y=-2.2, size=15, fmt=lambda v: f"${v:,.0f}m")
        hd = tx("The four-turn buyout, five calm years", 22, WHITE, bold=True).to_edge(UP, buff=0.6)
        tag = estimate_tag("the Works", size=12)
        beat(self,
             "<bookmark mark='a'/> Take the four-turn deal through its five calm years, and split the gain by source. "
             "<bookmark mark='b'/> The biggest piece is growth: forty million more of EBITDA, worth ten times that at the sale. "
             "<bookmark mark='c'/> The multiple did not change, so nothing from that. <bookmark mark='d'/> The next piece is "
             "the debt the company repaid out of its own cash. <bookmark mark='e'/> The fees take a small slice. "
             f"<bookmark mark='f'/> What you take out is about {rr['moic']:.0f} times what you put in, and about three fifths of "
             "the gain came from the company simply earning more.",
             base=[hd, tag], steps=list(wf))

    def model(self):
        rr = R["arith"]["run"]
        P = rr["path"]
        rows = [["", "EBITDA", "interest", "cash left to repay debt", "debt at year-end"]]
        for t in range(0, 6):
            if t == 0:
                rows.append(["purchase", f"{P['ebitda'][0]:.0f}", "", "", f"{P['debt'][0]:.0f}"])
            else:
                cash = 0.6 * P["ebitda"][t] - 0.75 * P["interest"][t - 1]
                rows.append([f"year {t}", f"{P['ebitda'][t]:.1f}", f"{P['interest'][t - 1]:.1f}", f"{cash:.1f}", f"{P['debt'][t]:.1f}"])
        cols = [[None] * 5] + [[GREY_A, EQUITY, DEBT, LP, WHITE] for _ in range(6)]
        t_ = table(rows, col_x=[-6.0, -3.0, -0.9, 1.2, 4.4], top=2.0, row_h=0.6, size=17, colors=cols)
        note = tx("cash = 60% of EBITDA, less interest after its tax saving; $m", 14, GREY_B).to_edge(DOWN, buff=1.0)
        tag = estimate_tag("the Works", size=12)
        beat(self,
             "Here is the model, in a few rows. <bookmark mark='a'/> At the purchase, a hundred of EBITDA and four hundred of "
             "debt. <bookmark mark='b'/> Each year EBITDA grows, interest is paid, <bookmark mark='c'/> and what is left goes to "
             f"the lenders, until by year five the debt is down to {P['debt'][5]:.0f} million. Every buyout model, however "
             "large, is these rows, with more detail.",
             base=[t_[0], tag, note], steps=[t_[1], VGroup(*t_[2:4]), VGroup(*t_[4:])])

    def multiple(self):
        rr = R["arith"]["run"]
        e5 = rr["exit_ebitda"]
        vals = {m: (e5 * m - rr["exit_debt"]) / rr["equity"] for m in (8, 9, 10, 11, 12)}
        items = [(f"sold at {m}x", v, STOCK if m > 10 else (OUT if m < 10 else EQUITY), f"{v:.2f}x your money") for m, v in vals.items()]
        rows = hbars(items, max_value=3.0, x0=-1.2, top=1.8, row=0.75, length=5.6, size=17, bar_h=0.42)
        hd = tx("The same company, sold at different multiples", 22, WHITE, bold=True).to_edge(UP, buff=0.6)
        tag = estimate_tag("the Works: four turns of debt, five calm years", size=12)
        beat(self,
             "The second source is the one owners control least. <bookmark mark='a'/> Sell the same company at a lower "
             "multiple and the return shrinks; <bookmark mark='b'/> at the purchase multiple you get the run's result; "
             "<bookmark mark='c'/> at a higher one it swells. Each turn of the multiple is worth a whole year's EBITDA at the "
             "sale, about a third of five years' growth. So buyout returns rise and fall with what stock markets and interest "
             "rates make buyers willing to pay, which no owner controls.",
             base=[rows.axis, hd, tag], steps=[rows[:2], rows[2:3], rows[3:]])

    def leverage(self):
        U = R["run"]
        b2, b6 = R["arith"]["bridge"], R["arith"]["bridge6"]
        r2, r6 = U["runs"][2.0]["calm"], U["runs"][6.0]["calm"]
        items = [("2 turns: gain", r2["value"] - r2["equity"], LEV_COL[2.0], f"{mn(r2['value'] - r2['equity'])} on {mn(r2['equity'])}"),
                 ("6 turns: gain", r6["value"] - r6["equity"], LEV_COL[6.0], f"{mn(r6['value'] - r6['equity'])} on {mn(r6['equity'])}")]
        rows = hbars(items, max_value=700, x0=-1.0, top=1.0, row=1.0, length=5.0, size=18, bar_h=0.55)
        note = tx("a smaller gain on a much smaller stake: the multiple rises from 1.89x to 2.36x", 18, STOCK, bold=True).to_edge(DOWN, buff=1.1)
        hd = tx("Why borrowing raises the return", 22, WHITE, bold=True).to_edge(UP, buff=0.7)
        tag = estimate_tag("the Works", size=12)
        _ = (b2, b6)
        beat(self,
             "<bookmark mark='a'/> Debt does not make the company more valuable. With two turns the owners make a large gain on "
             "a large stake. <bookmark mark='b'/> With six turns they gain less, because they pay more interest, but on only "
             "half as much of their own money. <bookmark mark='c'/> A smaller gain on a much smaller stake is a bigger multiple. "
             "The lenders take the steady part of the return; the owners keep the rest, and the risk.",
             base=[rows.axis, hd, tag], steps=list(rows) + [note])
