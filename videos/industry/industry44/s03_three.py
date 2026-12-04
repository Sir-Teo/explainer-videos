from __future__ import annotations

from videos.industry.industry44.common import *  # noqa: F403


class Three(VoiceoverScene):
    def construct(self):
        card(self, 2, "Three businesses under one roof", "What does an investment bank actually sell?",
             "Chapter two. Three businesses under one roof: advice, raising money, and making markets.", lit=("unit", "dollar"))
        self.kinds()
        self.goldman()
        self.mix()
        self.then()
        self.morgan()
        self.lesson()

    def kinds(self):
        items = [("Advice", "on buying and selling companies", ADV, "a fee if the deal happens"),
                 ("Underwriting", "selling new shares and bonds for companies and governments", UW, "a cut of the money raised"),
                 ("Markets", "buying and selling securities for clients, and lending to them", EQ, "spreads, commissions and interest")]
        cols = VGroup()
        for name, what, col, paid in items:
            box = RoundedRectangle(corner_radius=0.15, width=3.8, height=3.2, stroke_color=col, stroke_width=2.5, fill_color=col, fill_opacity=0.08)
            t = VGroup(tx(name, 26, col, bold=True), tx(what, 14, WHITE), tx("paid by:", 13, GREY_B), tx(paid, 15, col, bold=True)
                       ).arrange(DOWN, buff=0.18)
            for x in t:
                if x.width > 3.5:
                    x.scale_to_fit_width(3.5)
            t.move_to(box)
            cols.add(VGroup(box, t))
        cols.arrange(RIGHT, buff=0.4).move_to([0, -0.1, 0])
        tag = estimate_tag("our reading", size=12)
        beat(self,
             "An investment bank is three businesses that share a name. <bookmark mark='a'/> It advises companies on buying and "
             "selling each other, for a fee that is mostly paid only if the deal happens. <bookmark mark='b'/> It sells new shares "
             "and bonds for companies and governments, and keeps a cut of the money raised. <bookmark mark='c'/> And it makes "
             "markets: it buys and sells securities for investors, holds them in between, and lends money and shares to them, "
             "earning spreads, commissions and interest.",
             base=[tag], steps=list(cols))

    def goldman(self):
        T = R["three"]
        g = T["gs"]
        items = [("Advisory", g["adv"], ADV, bn(g["adv"])), ("Equity underwriting", g["ecm"], UW, bn(g["ecm"])),
                 ("Debt underwriting", g["dcm"], UW, bn(g["dcm"])), ("FICC trading", g["ficc_i"], FICC, bn(g["ficc_i"])),
                 ("FICC financing", g["ficc_f"], FIN, bn(g["ficc_f"])), ("Equities trading", g["eq_i"], EQ, bn(g["eq_i"])),
                 ("Equities financing", g["eq_f"], FIN, bn(g["eq_f"])), ("Asset & wealth management", g["awm"], AWM, bn(g["awm"]))]
        tm = viz.treemap(items, width=11.6, height=5.0, size=18).move_to([0, -0.55, 0])
        hd = tx(f"Goldman Sachs's net revenues, 2025: {bn(T['nr25'])}", 22, WHITE, bold=True).to_edge(UP, buff=0.45)
        src = source("The Goldman Sachs Group, Form 10-K for 2025 (other items of $1.2bn not shown)", size=12)
        order = [0, 1, 2, 3, 4, 5, 6, 7]
        beat(self,
             f"Take Goldman Sachs's money in 2025, {T['nr25']:.0f} billion dollars, and sort it by what it was paid for. "
             f"<bookmark mark='a'/> Advice on deals, {g['adv']:.1f} billion. <bookmark mark='b'/> Selling new shares "
             "<bookmark mark='c'/> and new bonds for companies: together with the advice, the deals, about "
             f"{T['ib']:.0f} billion. <bookmark mark='d'/> Trading bonds, currencies and commodities, which the firm calls FICC: "
             "fixed income, currencies and commodities. <bookmark mark='e'/> Then lending against them. "
             "<bookmark mark='f'/> Trading shares, <bookmark mark='g'/> and lending to funds that buy shares. "
             "<bookmark mark='h'/> And the largest single piece: managing money for institutions and rich families, "
             f"{g['awm']:.1f} billion.",
             base=[hd, src], steps=[tm[i] for i in order])

    def mix(self):
        T = R["three"]
        g = T["gs"]
        mk = T["markets"]
        bars = viz.bar_split([("advice and underwriting", T["ib"], ADV), ("markets", mk, EQ), ("asset and wealth management", g["awm"], AWM)],
                             T["ib"] + mk + g["awm"], width=11.0, height=0.9).move_to([0, 0.4, 0])
        labs = VGroup(tx(f"advice and underwriting {T['ib_share25']:.0f}%", 16, ADV, bold=True).next_to(bars[0], DOWN, buff=0.2),
                      tx(f"markets {T['mk_share25']:.0f}%", 16, EQ, bold=True).next_to(bars[1], DOWN, buff=0.2),
                      tx(f"wealth {100 * g['awm'] / T['nr25']:.0f}%", 16, AWM, bold=True).next_to(bars[2], DOWN, buff=0.2))
        note = tx("the famous part, the deals, is the smallest", 19, STOCK, bold=True).move_to([0, -2.0, 0])
        src = source("The Goldman Sachs Group, Form 10-K for 2025; this series' shares of net revenues", size=12)
        beat(self,
             f"<bookmark mark='a'/> Grouped: advice and underwriting, the deals that make the newspapers, were "
             f"{T['ib_share25']:.0f} per cent of the firm's revenue. <bookmark mark='b'/> Making markets and lending to the "
             f"people who trade were {T['mk_share25']:.0f} per cent. <bookmark mark='c'/> Managing money, most of the rest. "
             "<bookmark mark='d'/> The famous part of the business is the smallest.",
             base=[src], steps=[VGroup(bars[0], labs[0]), VGroup(bars[1], labs[1]), VGroup(bars[2], labs[2]), note])

    def then(self):
        T = R["three"]
        y = T["y98"]
        rows = [["", "1998", "2025"],
                ["advice and underwriting", f"{100 * y['ib'] / y['nr']:.0f}%", f"{T['ib_share25']:.0f}%"],
                ["trading and investing", f"{100 * y['tpi'] / y['nr']:.0f}%", f"{T['mk_share25']:.0f}%"],
                ["asset management and services", f"{100 * y['amss'] / y['nr']:.0f}%", f"{100 * T['gs']['awm'] / T['nr25']:.0f}%"],
                ["net revenues", bn(y["nr"]), bn(T["nr25"])]]
        cols = [None, [ADV, GREY_A, ADV], [EQ, GREY_A, EQ], [AWM, GREY_A, AWM], [WHITE, WHITE, WHITE]]
        t = table(rows, col_x=[-5.4, 0.6, 3.4], top=1.8, row_h=0.8, size=19, colors=cols)
        note = tx("the segments were drawn differently in 1998, so read the shares as rough", 14, GREY_B).to_edge(DOWN, buff=1.0)
        src = source("The Goldman Sachs Group, prospectus of 3 May 1999 and Form 10-K for 2025; this series' shares", size=12)
        beat(self,
             f"<bookmark mark='a'/> In 1998 the deals were {100 * y['ib'] / y['nr']:.0f} per cent of Goldman's revenue. "
             f"<bookmark mark='b'/> Trading and investing its own money, {100 * y['tpi'] / y['nr']:.0f}. "
             "<bookmark mark='c'/> Asset management and services to investors, the rest. <bookmark mark='d'/> The firm is seven "
             "times bigger now, and its weight has moved from advising companies to trading with, lending to and managing money "
             "for investors.",
             base=[src, t[0], note], steps=[t[1], t[2], t[3], t[4]])

    def morgan(self):
        M = R["three"]["ms"]
        items = [("Morgan Stanley: institutional securities", M["isg"], EQ, bn(M["isg"])),
                 ("Morgan Stanley: wealth management", M["wm"], AWM, bn(M["wm"]))]
        rows = hbars(items, max_value=36, x0=0.4, top=1.0, row=1.2, length=5.6, size=18, bar_h=0.7)
        hd = tx(f"Morgan Stanley's net revenues, 2025: {bn(M['nr'])}", 22, WHITE, bold=True).to_edge(UP, buff=0.7)
        src = source("Morgan Stanley, Form 10-K for 2025 (investment management not shown)", size=12)
        beat(self,
             f"<bookmark mark='a'/> Its old rival, Morgan Stanley, earned {M['isg']:.0f} billion dollars from deals and markets "
             f"in 2025. <bookmark mark='b'/> And almost as much, {M['wm']:.0f} billion, from its financial advisers and the "
             "savings of millions of families. As we read them, both firms have spent the years since 2008 adding businesses "
             "that pay steadily, like managing savings, to the ones that pay in booms.",
             base=[rows.axis, hd, src], steps=list(rows))

    def lesson(self):
        lines = [("advice: a fee, mostly if the deal happens", ADV),
                 ("underwriting: a cut of the money raised", UW),
                 ("markets: spreads and interest on a large balance sheet", EQ),
                 ("today the markets and the money managed are most of the money", AWM)]
        g = VGroup(*[tx(t, 20, c, bold=True) for t, c in lines]).arrange(DOWN, aligned_edge=LEFT, buff=0.42).move_to([0, -0.1, 0])
        tag = estimate_tag("our reading", size=12)
        beat(self,
             "One roof, three ways of being paid. <bookmark mark='a'/> Advice earns a fee, mostly if the deal happens. "
             "<bookmark mark='b'/> Underwriting earns a cut of the money raised. <bookmark mark='c'/> Markets earn spreads and interest on a large balance sheet. "
             "<bookmark mark='d'/> And today the markets and the money managed for others are most of the money.",
             base=[head("Three businesses"), tag], steps=list(g))
