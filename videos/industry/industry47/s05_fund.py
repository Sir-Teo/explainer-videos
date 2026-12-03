from __future__ import annotations

from videos.industry.industry47.common import *  # noqa: F403


class Fund(VoiceoverScene):
    def construct(self):
        card(self, 4, "The fund: commitments, fees and carry", "Who puts up the money, and how is the profit split?",
             "Chapter four. The fund: the investors behind a buyout, the fees they pay, and how the profit is divided.",
             lit=("dollar", "make"))
        self.structure()
        self.terms()
        self.jcurve()
        self.split()
        self.gross_net()
        self.lesson()

    def structure(self):
        lps = VGroup(*[VGroup(draw.bank_building(0.9, color=c, sign=s), tx(n, 13, c, bold=True)).arrange(DOWN, buff=0.06)
                       for n, c, s in (("pension funds", LP, "PENSION"), ("endowments", STOCK, "UNIV"), ("sovereign funds", CREDIT, "STATE"),
                                       ("insurers", CARRY, "INS"))]).arrange(DOWN, buff=0.18).move_to([-5.0, 0.0, 0])
        fund = VGroup(RoundedRectangle(width=2.4, height=1.8, corner_radius=0.15, stroke_color=EQUITY, stroke_width=3, fill_color=EQUITY,
                                       fill_opacity=0.12), tx("the fund", 19, EQUITY, bold=True), tx("ten years", 14, GREY_A)).move_to([-0.6, 0.0, 0])
        fund[1].move_to(fund[0].get_center() + UP * 0.2)
        fund[2].move_to(fund[0].get_center() + DOWN * 0.3)
        gp = VGroup(draw.person(0.8, color=STOCK), tx("the manager (general partner)", 13, STOCK, bold=True)).arrange(DOWN, buff=0.06).next_to(fund, UP, buff=0.3)
        cos = VGroup(*[draw.factory(1.0) for _ in range(3)]).arrange(DOWN, buff=0.3).move_to([4.6, 0.0, 0])
        a1 = Arrow(lps.get_right(), fund.get_left(), buff=0.2, color=GREY_B)
        a2 = Arrow(fund.get_right(), cos.get_left(), buff=0.2, color=GREY_B)
        l1 = tx("commitments, drawn when needed", 14, GREY_A).next_to(a1, DOWN, buff=0.1)
        l2 = tx("ten or so companies", 14, GREY_A).next_to(a2, DOWN, buff=0.1)
        tag = estimate_tag("this series' explanation", size=12)
        beat(self,
             "<bookmark mark='a'/> The money in a buyout fund comes mostly from institutions: pension funds, university "
             "endowments, the investment funds of states, insurers. They are the limited partners. <bookmark mark='b'/> They "
             "promise, or commit, a sum to a fund that lives about ten years, <bookmark mark='c'/> run by the firm, the general "
             "partner, <bookmark mark='d'/> which draws the money only when it finds companies to buy, and pays it back as it "
             "sells them.",
             base=[tag], steps=[lps, VGroup(fund, a1, l1), gp, VGroup(cos, a2, l2)])

    def terms(self):
        Fd = R["fund"]
        g = VGroup(tx(f"management fee: {100 * Fd['fee_invest']:.0f}% of commitments a year while investing, {100 * Fd['fee_after']:.0f}% after", 19, FEE, bold=True),
                   tx(f"carried interest: {100 * Fd['carry']:.0f}% of the profit, to the manager", 19, CARRY, bold=True),
                   tx(f"but only after the investors get their money back plus {100 * Fd['hurdle']:.0f}% a year (the hurdle)", 19, LP, bold=True),
                   tx("then a catch-up, until the manager has its 20% of all the profit", 19, STOCK, bold=True)
                   ).arrange(DOWN, aligned_edge=LEFT, buff=0.38).move_to([0, 0.1, 0])
        tag = estimate_tag("the Works' terms: this series' assumption, typical of the 'two and twenty' structure", size=12)
        beat(self,
             f"The terms. <bookmark mark='a'/> A management fee, here {100 * Fd['fee_invest']:.0f} per cent of the commitments a "
             "year while the fund invests, and less afterwards. <bookmark mark='b'/> Carried interest: a fifth of the profit, to "
             "the manager. <bookmark mark='c'/> But only after the investors have their money back plus eight per cent a year, "
             "the hurdle. <bookmark mark='d'/> After that the manager catches up, taking the next dollars until it has its fifth "
             "of all the profit. This is chapter seven of Part 46, two and twenty, in its private equity form.",
             base=[tag], steps=list(g))

    def jcurve(self):
        Fd = R["fund"]
        Fr = Fd["run"]
        cum = {t: v for t, v in enumerate(Fr["cum"])}
        ch = line_chart({"the investors' cash, cumulative": (cum, LP)}, x=(0, Fd["life"]), y=(-1100, 700), xticks=list(range(0, Fd["life"] + 1)),
                        yticks=[-1000, -500, 0, 500], xfmt=lambda v: f"yr {int(v)}", yfmt=lambda v: mn(v), ylabel="paid in (below zero) and back out",
                        width=8.6, height=4.3, center=(-1.0, -0.45))
        zero = DashedLine(ch.ax.c2p(0, 0), ch.ax.c2p(Fd["life"], 0), color=GREY_B, stroke_width=1.5)
        low = marker(ch.ax, Fr["trough_year"], Fr["trough"], f"the bottom: {mn(Fr['trough'])}", OUT, side=DOWN)
        L, Lb = ch.lines, ch.labels
        tag = estimate_tag("the Works: $1bn committed; deals bought in years 1-4, sold five years later at 2x", size=12)
        beat(self,
             "<bookmark mark='a'/> Follow one investor's billion-dollar commitment. For four years the fund draws money for deals "
             "and fees, and returns nothing. <bookmark mark='b'/> By year five the investor is "
             f"{-Fr['trough']:,.0f} million dollars out of pocket. Then the sales begin, and the curve climbs back above zero in "
             f"year eight, ending {mn(Fr['cum'][-1])} ahead. Its shape gives it its name: the J-curve.",
             base=[ch.frame, zero, tag], steps=[VGroup(L["the investors' cash, cumulative"], Lb["the investors' cash, cumulative"]), low])

    def split(self):
        Fr = R["fund"]["run"]
        contrib = sum(Fr["contrib"])
        lp_total = sum(Fr["to_lp"])
        items = [("investors' money back", contrib, LP), ("investors' profit", lp_total - contrib, EQUITY), ("manager's carry", Fr["carry_total"], CARRY)]
        tot = sum(Fr["proceeds"])
        bar = viz.bar_split(items, total=tot, width=12.0, height=0.9).move_to([0, 0.6, 0])
        labs = VGroup()
        x = -6.0
        for n, v, c in items:
            w = 12.0 * v / tot
            labs.add(VGroup(tx(n, 16, c, bold=True), tx(mn(v), 17, c, bold=True)).arrange(DOWN, buff=0.05).move_to([x + w / 2, -0.55, 0]))
            x += w
        fees = tx(f"and before any of this, {mn(Fr['fee_total'])} of management fees, inside the investors' money", 17, FEE, bold=True).to_edge(DOWN, buff=1.1)
        hd = tx(f"Where the deals' {mn(tot)} of proceeds went", 22, WHITE, bold=True).to_edge(UP, buff=0.7)
        tag = estimate_tag("the Works", size=12)
        beat(self,
             "<bookmark mark='a'/> Now the deals are sold, and the money is divided in a fixed order, which the industry calls "
             "the waterfall. <bookmark mark='b'/> First the investors get back everything they paid in, then their hurdle, then "
             f"the manager catches up; in the end the investors' profit is about {lp_total - contrib:,.0f} million, and the "
             f"manager's carry about a quarter of that. <bookmark mark='c'/> And the management fees, {Fr['fee_total']:.0f} "
             "million over the fund's life, were paid out of the investors' money all along.",
             base=[hd, tag], steps=[bar, labs, fees])

    def gross_net(self):
        Fr = R["fund"]["run"]
        items = [("the deals: gross", 100 * Fr["gross_irr"], EQUITY, f"{100 * Fr['gross_irr']:.1f}% a year, {Fr['gross']:.2f}x"),
                 ("the investors: net", 100 * Fr["net_irr"], LP, f"{100 * Fr['net_irr']:.1f}% a year, {Fr['tvpi']:.2f}x")]
        rows = hbars(items, max_value=18, x0=-0.6, top=1.0, row=1.1, length=5.6, size=19, bar_h=0.6)
        hd = tx("Gross and net: the same fund, two returns", 22, WHITE, bold=True).to_edge(UP, buff=0.7)
        note = tx(f"fees and carry took {mn(Fr['fee_total'] + Fr['carry_total'])} of the deals' {mn(sum(Fr['proceeds']) - sum(Fr['invest']))} of profit", 18,
                  STOCK, bold=True).to_edge(DOWN, buff=1.1)
        tag = estimate_tag("the Works", size=12)
        gp = sum(Fr["proceeds"]) - sum(Fr["invest"])
        beat(self,
             f"<bookmark mark='a'/> So a fund has two returns. The deals made about {100 * Fr['gross_irr']:.0f} per cent a year, "
             f"doubling their money. <bookmark mark='b'/> The investors made about {100 * Fr['net_irr']:.0f}. "
             "<bookmark mark='c'/> Fees and carry took about a third of the profit. Every number a buyout firm advertises should "
             "be read with that gap in mind: ask whether it is gross or net.",
             base=[rows.axis, hd, tag], steps=list(rows) + [note])

    def lesson(self):
        lines = [("institutions commit; the manager draws and returns the money", LP),
                 ("a fee every year, and a fifth of the profit above a hurdle", CARRY),
                 ("investors are out of pocket for years: the J-curve", OUT),
                 ("the gross and net returns differ by about a third of the profit", STOCK)]
        g = VGroup(*[tx(t, 20, c, bold=True) for t, c in lines]).arrange(DOWN, aligned_edge=LEFT, buff=0.42).move_to([0, -0.1, 0])
        tag = estimate_tag("this series' reading of the Works", size=12)
        beat(self,
             "The fund, then, in four lines. <bookmark mark='a'/> Institutions commit; the manager draws the money and returns "
             "it. <bookmark mark='b'/> It earns a fee every year and a fifth of the profit above a hurdle. <bookmark mark='c'/> "
             "Investors are out of pocket for years: the J-curve. <bookmark mark='d'/> And what the deals make and what the "
             "investors keep differ by about a third of the profit.",
             base=[head("The fund: commitments, fees and carry"), tag], steps=list(g))
