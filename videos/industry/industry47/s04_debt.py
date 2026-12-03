from __future__ import annotations

from videos.industry.industry47.common import *  # noqa: F403


class Debt(VoiceoverScene):
    def construct(self):
        card(self, 3, "The debt", "Who lends to a buyout, and what happens when it cannot pay?",
             "Chapter three. The debt: who lends, in what order they are paid, and what happens in a default.", lit=("make", "change"))
        self.stack()
        self.lenders()
        self.default()
        self.rjr()
        self.rates()
        self.lesson()

    def stack(self):
        layers = [("senior secured loans", "banks arrange them; loan funds and private credit funds hold them", 2.3, LP),
                  ("junior debt: bonds, second-lien loans", "higher interest, paid after the senior lenders", 1.1, CREDIT),
                  ("equity: the buyout fund", "paid last, keeps everything above the debt", 1.3, EQUITY)]
        g = VGroup()
        y = -2.4
        for name, sub, h, col in layers:
            r_ = Rectangle(width=3.0, height=h, stroke_width=0, fill_color=col, fill_opacity=0.85).move_to([-3.6, y + h / 2, 0])
            t = VGroup(tx(name, 18, col, bold=True), tx(sub, 14, GREY_A)).arrange(DOWN, aligned_edge=LEFT, buff=0.06).next_to(r_, RIGHT, buff=0.4)
            g.add(VGroup(r_, t))
            y += h
        ar = Arrow([-5.6, -2.3, 0], [-5.6, 2.3, 0], color=GREY_B, stroke_width=3, buff=0)
        al = tx("paid first", 13, GREY_B).next_to([-5.6, -2.3, 0], LEFT, buff=0.1)
        al2 = tx("paid last", 13, GREY_B).next_to([-5.6, 2.3, 0], LEFT, buff=0.1)
        tag = estimate_tag("this series' explanation of a buyout's capital structure", size=12)
        beat(self,
             "A buyout's money comes in layers. <bookmark mark='a'/> At the bottom, the largest layer: senior loans, secured on "
             "the company's assets and paid first. Banks arrange them and sell them on to funds that hold loans. "
             "<bookmark mark='b'/> Above them, junior debt: bonds or second loans, paid only after the seniors, and so at higher "
             "interest. <bookmark mark='c'/> On top, the buyout fund's equity: paid last, and entitled to everything that is "
             "left.",
             base=[ar, al, al2, tag], steps=list(g))

    def lenders(self):
        items = [("banks", "arrange the loans, keep the revolving credit line, sell most of the rest", MARKET),
                 ("loan funds (CLOs)", "pools of hundreds of loans, financed with layered bonds", LP),
                 ("bond investors", "insurers and mutual funds buy the high-yield bonds", CREDIT),
                 ("private credit funds", "lend directly, and hold the loan to the end (chapter eight)", CARRY)]
        g = VGroup(*[VGroup(tx(n, 19, c, bold=True), tx(d, 15, GREY_A)).arrange(RIGHT, buff=0.35) for n, d, c in items]
                   ).arrange(DOWN, aligned_edge=LEFT, buff=0.42).move_to([0.2, 0.0, 0])
        for row in g:
            if row.width > 12.6:
                row.scale_to_fit_width(12.6)
        tag = estimate_tag("this series' reading", size=12)
        beat(self,
             "Who are the lenders? <bookmark mark='a'/> Banks arrange the loans and keep the credit line the company draws on "
             "day to day, but sell most of the rest. <bookmark mark='b'/> Funds that pool hundreds of loans buy much of it. "
             "<bookmark mark='c'/> Insurers and mutual funds buy the bonds. <bookmark mark='d'/> And, more and more, private "
             "credit funds run by the same firms that do buyouts lend directly and hold the loan to the end.",
             base=[tag], steps=list(g))

    def default(self):
        U = R["run"]
        s7 = U["runs"][7.0]["storm"]
        e3 = s7["path"]["ebitda"][3]
        d3 = s7["path"]["debt"][-1]
        worth = e3 * 9
        items = [("what the company is worth (9x EBITDA)", worth, MARKET, mn(worth)), ("what it owes", d3, DEBT, mn(d3)),
                 ("the owners' stake, before", s7["equity"], EQUITY, mn(s7["equity"])), ("the owners' stake, after", 0.02, EQUITY, "$0")]
        rows = hbars(items, max_value=900, x0=0.2, top=1.6, row=0.85, length=5.4, size=17, bar_h=0.45)
        hd = tx("The seven-turn deal, year three of the recession", 22, WHITE, bold=True).to_edge(UP, buff=0.6)
        note = tx("the covenant gives the lenders control before the money runs out", 18, STOCK, bold=True).to_edge(DOWN, buff=1.0)
        tag = estimate_tag("the Works", size=12)
        beat(self,
             "<bookmark mark='a'/> Go back to the seven-turn deal in its recession year. The company is still worth about "
             f"{worth:,.0f} million dollars <bookmark mark='b'/> and owes {d3:,.0f}. <bookmark mark='c'/> Its owners put in "
             f"{s7['equity']:.0f}. <bookmark mark='d'/> But the covenant is broken, and the lenders take the company: they swap "
             "their loans for its shares, or sell it, and the old owners' stake is wiped out. <bookmark mark='e'/> The covenant "
             "is a tripwire. It hands the lenders control while there is still value to protect.",
             base=[rows.axis, hd, tag], steps=list(rows) + [note])

    def rjr(self):
        Dt = R["debt"]
        items = [("1991 (this series' arithmetic)", Dt["int91"], DEBT, bn(Dt["int91"], 2)), ("1992", Dt["int92"], DEBT, bn(Dt["int92"], 2)),
                 ("1993", Dt["int93"], DEBT, bn(Dt["int93"], 2))]
        rows = hbars(items, max_value=2.5, x0=0.4, top=1.5, row=0.85, length=5.0, size=17, bar_h=0.45)
        hd = tx("RJR Nabisco's interest expense", 22, WHITE, bold=True).to_edge(UP, buff=0.6)
        note = VGroup(tx(f"debt at the end of 1993: {bn(Dt['debt93'], 1)}, 1.4 times its equity (1.7 a year before)", 16, GREY_A),
                      tx(f"free cash flow in 1993: {bn(Dt['fcf93'], 1)}, after investment and sales of businesses", 16, GREY_A)
                      ).arrange(DOWN, aligned_edge=LEFT, buff=0.08).to_edge(DOWN, buff=1.0)
        src = source("RJR Nabisco Holdings, Form 10-K for 1993", size=12)
        beat(self,
             "The real thing, at RJR Nabisco. <bookmark mark='a'/> Its interest bill, which we met at the start, "
             "<bookmark mark='b'/> fell by almost a third after it refinanced, <bookmark mark='c'/> and fell again in 1993. "
             "<bookmark mark='d'/> It had cut its debt by selling businesses, issuing new shares and paying down loans out of "
             f"cash, about {Dt['fcf93']:.0f} billion dollars of free cash flow in 1993 alone. That is what a buyout's lenders "
             "watch: whether the cash keeps coming.",
             base=[rows.axis, hd, src], steps=list(rows) + [note])

    def rates(self):
        Dt = R["debt"]
        ser = {"Moody's Baa corporate bonds": (Dt["baa"], CREDIT), "the federal funds rate": (Dt["ff"], LP)}
        ch = line_chart(ser, x=(1980, 2027), y=(0, 20), xticks=[1980, 1990, 2000, 2010, 2020], yticks=[0, 5, 10, 15, 20],
                        xfmt=lambda v: f"{int(v)}", yfmt=lambda v: f"{v:.0f}%", ylabel="interest rates, monthly", width=8.6, height=4.2,
                        center=(-1.2, -0.45))
        L, Lb = ch.lines, ch.labels
        src = source("Federal Reserve and Moody's, via FRED", size=12)
        beat(self,
             f"<bookmark mark='a'/> And the price of borrowing moves. A solid company's bonds yielded more than fifteen per cent "
             f"in the early nineteen-eighties; <bookmark mark='b'/> the Federal Reserve's own rate fell from double figures to "
             f"almost nothing by 2021, and came back to about {Dt['ff_now']:.1f} per cent. The run's arithmetic says what that "
             "does: cheap borrowing lets buyers borrow more and pay higher multiples, and dearer borrowing works the other way, "
             "on both counts at once.",
             base=[ch.frame, src], steps=[VGroup(L["Moody's Baa corporate bonds"], Lb["Moody's Baa corporate bonds"]),
                                          VGroup(L["the federal funds rate"], Lb["the federal funds rate"])])

    def lesson(self):
        lines = [("debt comes in layers, paid in order: senior, junior, equity last", LP),
                 ("banks arrange it; funds, insurers and private lenders hold it", CREDIT),
                 ("covenants hand lenders control before the cash runs out", DEBT),
                 ("cheap money makes bigger debts and higher prices", STOCK)]
        g = VGroup(*[tx(t, 20, c, bold=True) for t, c in lines]).arrange(DOWN, aligned_edge=LEFT, buff=0.42).move_to([0, -0.1, 0])
        tag = estimate_tag("this series' reading", size=12)
        beat(self,
             "Four rules of the debt. <bookmark mark='a'/> It comes in layers, paid in order, equity last. "
             "<bookmark mark='b'/> Banks arrange it; funds, insurers and private lenders hold it. <bookmark mark='c'/> Covenants "
             "hand the lenders control before the cash runs out. <bookmark mark='d'/> And cheap money makes bigger debts and "
             "higher prices.",
             base=[head("The debt"), tag], steps=list(g))
