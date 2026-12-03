from __future__ import annotations

from videos.industry.industry44.common import *  # noqa: F403


class Market(VoiceoverScene):
    def construct(self):
        card(self, 5, "Making markets", "How does a dealer earn money by always being willing to trade?",
             "Chapter five. Making markets: standing ready to buy from anyone who wants to sell, and to sell to anyone who wants "
             "to buy.", lit=("make", "moat"))
        self.quote_()
        self.inventory()
        self.split()
        self.var()
        self.machines()
        self.lesson()

    def quote_(self):
        board = VGroup(RoundedRectangle(corner_radius=0.12, width=5.6, height=2.4, stroke_color=GREY_B, fill_color="#141922", fill_opacity=1),
                       tx("the dealer's quote", 16, GREY_A),
                       VGroup(tx("we buy at", 15, GREY_A), tx("$99.98", 34, ADV, bold=True)).arrange(DOWN, buff=0.08),
                       VGroup(tx("we sell at", 15, GREY_A), tx("$100.02", 34, EQ, bold=True)).arrange(DOWN, buff=0.08)).move_to([-3.2, 0.4, 0])
        board[1].move_to(board[0].get_top() + DOWN * 0.35)
        board[2].move_to(board[0].get_center() + LEFT * 1.3 + DOWN * 0.2)
        board[3].move_to(board[0].get_center() + RIGHT * 1.3 + DOWN * 0.2)
        sellers = VGroup(draw.crowd(4, h=0.4, color=ADV, cols=4), tx("sellers", 14, ADV, bold=True)).arrange(DOWN, buff=0.1).move_to([2.2, 1.4, 0])
        buyers = VGroup(draw.crowd(4, h=0.4, color=EQ, cols=4), tx("buyers", 14, EQ, bold=True)).arrange(DOWN, buff=0.1).move_to([2.2, -0.8, 0])
        a1 = Arrow(sellers.get_left(), board.get_right() + UP * 0.4, color=ADV, buff=0.15)
        a2 = Arrow(board.get_right() + DOWN * 0.4, buyers.get_left(), color=EQ, buff=0.15)
        note = tx("when buyers and sellers arrive evenly, the dealer keeps 4 cents on every share that passes through", 16, PROFIT,
                  bold=True).move_to([0, -2.4, 0])
        tag = estimate_tag("an illustration", size=12)
        beat(self,
             "<bookmark mark='a'/> A market maker posts two prices at once: the price at which it will buy, and a slightly higher "
             "price at which it will sell. <bookmark mark='b'/> Anyone who wants to sell can sell to it now, <bookmark mark='c'/> "
             "and anyone who wants to buy can buy from it now. <bookmark mark='d'/> If buyers and sellers arrive in equal numbers, "
             "it keeps the difference, the spread, on everything that passes through, and never holds much for long.",
             base=[tag], steps=[board, VGroup(sellers, a1), VGroup(buyers, a2), note])

    def inventory(self):
        t = np.arange(0, 41)
        rng = np.random.default_rng(7)
        inv = np.cumsum(rng.choice([-1, 1], size=41) * rng.integers(1, 4, size=41))
        inv = inv - inv[0]
        ch = line_chart({"shares the dealer holds": ({int(a): float(b) for a, b in zip(t, inv)}, FICC)}, x=(0, 40), y=(-15, 15),
                        xticks=[0, 10, 20, 30, 40], yticks=[-15, -10, -5, 0, 5, 10, 15], xfmt=lambda v: f"{int(v)}",
                        yfmt=lambda v: f"{v:+.0f}", ylabel="the dealer's position as orders arrive (thousands of shares, illustration)",
                        width=8.6, height=4.3, center=(-1.2, -0.45))
        zero = DashedLine(ch.ax.c2p(0, 0), ch.ax.c2p(40, 0), color=GREY_B, stroke_width=1.5)
        tag = estimate_tag("an illustration: random orders", size=12)
        L, Lb = ch.lines, ch.labels
        beat(self,
             "<bookmark mark='a'/> But orders do not arrive evenly. A run of sellers leaves the dealer holding shares; a run of "
             "buyers leaves it short. In between, the price can move against it. So the dealer's real job is managing what it is "
             "left holding: leaning its prices to attract the other side, hedging, and knowing which clients tend to be right. "
             "That is the block trade of chapter one, a thousand times a day.",
             base=[ch.frame, zero, tag], steps=[VGroup(L["shares the dealer holds"], Lb["shares the dealer holds"])])

    def split(self):
        M = R["market"]
        items = [("bonds, currencies, commodities: trading", M["ficc_i"], FICC, bn(M["ficc_i"])),
                 ("bonds, currencies, commodities: financing", M["ficc_f"], FIN, bn(M["ficc_f"])),
                 ("shares: trading", M["eq_i"], EQ, bn(M["eq_i"])),
                 ("shares: financing", M["eq_f"], FIN, bn(M["eq_f"]))]
        rows = hbars(items, max_value=12, x0=0.8, top=1.6, row=0.95, length=5.0, size=17, bar_h=0.55)
        hd = tx("Goldman Sachs's markets revenue, 2025", 22, WHITE, bold=True).to_edge(UP, buff=0.7)
        src = source("The Goldman Sachs Group, Form 10-K for 2025 (intermediation and financing)", size=12)
        beat(self,
             f"<bookmark mark='a'/> At Goldman last year, trading bonds, currencies and commodities for clients brought in "
             f"{M['ficc_i']:.1f} billion dollars, <bookmark mark='b'/> and lending to clients against them "
             f"{M['ficc_f']:.1f}. <bookmark mark='c'/> Trading shares, {M['eq_i']:.1f} billion; <bookmark mark='d'/> lending to "
             f"funds that buy shares, {M['eq_f']:.1f}. The lending, which bankers call financing, is now "
             f"{100 * (M['ficc_f'] + M['eq_f']) / (M['ficc_i'] + M['ficc_f'] + M['eq_i'] + M['eq_f']):.0f} per cent of it.",
             base=[rows.axis, hd, src], steps=list(rows))

    def var(self):
        M = R["market"]
        mk = M["ficc_i"] + M["ficc_f"] + M["eq_i"] + M["eq_f"]
        c = stat_cards([(mn(M["var"]), "Goldman's average daily value-at-risk, 2025", LOSS),
                        (f"{M['var_exc']:.0f} days", "on which its trading lost more than that, in 2025", PROFIT),
                        (bn(mk, 1), "its markets revenue for the year", EQ)], y=0.4, size=40, span=12)
        note = tx("value-at-risk: a loss the desk expects to exceed on only one day in twenty", 16, GREY_B).to_edge(DOWN, buff=1.0)
        src = source("The Goldman Sachs Group, Form 10-K for 2025 (95% one-day VaR)", size=12)
        beat(self,
             f"<bookmark mark='a'/> How much risk does that take? Goldman's own measure says that on an average day of 2025 its "
             f"trading positions could lose {M['var']:.0f} million dollars on one day in twenty. <bookmark mark='b'/> In fact, no "
             "day in 2025 lost more than that. <bookmark mark='c'/> Over the year its markets businesses brought in "
             f"{mk:.0f} billion dollars. In this series' reading, a modern trading floor earns mostly from the flow of clients' "
             "trades and loans, not from big bets.",
             base=[src], steps=list(c) + [note])

    def machines(self):
        M = R["market"]
        ph = M["per_head"]
        items = [(k, v, MACHINE if k == "Virtu" else GROUP_COL["bulge"], f"${v:.2f}m") for k, v in sorted(ph.items(), key=lambda kv: -kv[1])]
        rows = hbars(items, max_value=4, x0=0.4, top=0.4, row=0.85, length=5.4, size=18, bar_h=0.5)
        top = VGroup(tx(f"{M['vt_losing']} losing day in {M['vt_days']:,}", 34, MACHINE, bold=True),
                     tx("Virtu Financial's trading, 2009 to 2013, as its listing papers reported", 15, GREY_A)
                     ).arrange(DOWN, buff=0.1).to_edge(UP, buff=0.7)
        hd2 = tx("revenue per employee, 2025", 16, GREY_A).next_to(rows, UP, buff=0.25)
        src = source("Virtu Financial, Form S-1 (March 2014) and Form 10-K for 2025; Goldman Sachs and Morgan Stanley, Forms 10-K for 2025", size=12)
        beat(self,
             "Some of the market-making moved to machines. <bookmark mark='a'/> When the electronic market maker Virtu applied to "
             f"list its shares, it reported that from 2009 to 2013 it had lost money on {M['vt_losing']} trading day out of "
             f"{M['vt_days']:,}: tiny spreads, on millions of trades, hedged within seconds. <bookmark mark='b'/> Last year it took "
             f"in {M['vt_rev']:.1f} billion dollars with about {M['vt_staff']:,} employees, about {ph['Virtu']:.1f} million each, "
             f"against about {ph['Goldman Sachs']:.1f} million at Goldman Sachs and {ph['Morgan Stanley']:.1f} at Morgan Stanley. "
             "In this series' reading, the machines took the small, fast trades in shares and the simplest bonds; the banks "
             "keep the large, awkward and bespoke ones.",
             base=[src], steps=[top, VGroup(rows.axis, hd2, rows)])

    def lesson(self):
        lines = [("a market maker sells immediacy, for the spread", EQ),
                 ("its risk is what it is left holding", FICC),
                 ("the big banks now earn as much from lending to traders", FIN),
                 ("machines took the small, fast trades; banks keep the awkward ones", MACHINE)]
        g = VGroup(*[tx(t, 20, c, bold=True) for t, c in lines]).arrange(DOWN, aligned_edge=LEFT, buff=0.42).move_to([0, -0.1, 0])
        tag = estimate_tag("this series' reading", size=12)
        beat(self,
             "So: <bookmark mark='a'/> a market maker sells immediacy, and is paid the spread. <bookmark mark='b'/> Its risk is "
             "whatever it is left holding. <bookmark mark='c'/> The big banks now earn almost as much from lending to traders as "
             "from trading with them. <bookmark mark='d'/> And machines took the small, fast trades; the banks keep the large and "
             "awkward ones.",
             base=[head("Making markets"), tag], steps=list(g))
