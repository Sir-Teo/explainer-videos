from __future__ import annotations

from videos.industry.industry49.common import *  # noqa: F403


class Exchanges(VoiceoverScene):
    def construct(self):
        card(self, 2, "Exchanges", "What does an exchange sell, and why does trading stay where it is?",
             "Chapter two. Exchanges: what they sell, how much they keep, and why trading is so hard to lure away.",
             lit=("unit", "dollar", "moat"))
        self.sells()
        self.cme()
        self.volume()
        self.rate()
        self.nasdaq()
        self.ice()
        self.liquidity()
        self.lesson()

    def sells(self):
        board = draw.price_board(3.6).move_to([-4.0, 0.2, 0])
        lines = VGroup(tx("listing: a company pays to have its shares traded there", 18, EXCH, bold=True),
                       tx("trading: a fee on every share or contract that changes hands", 18, IN, bold=True),
                       tx("clearing: standing between buyer and seller until the deal settles", 18, CLEAR, bold=True),
                       tx("data: selling the prices that trading produces", 18, DATA, bold=True)
                       ).arrange(DOWN, aligned_edge=LEFT, buff=0.34).move_to([2.2, 0.2, 0])
        for l_ in lines:
            if l_.width > 7.6:
                l_.scale_to_fit_width(7.6)
        tag = estimate_tag("this series' explanation", size=12)
        beat(self,
             "<bookmark mark='a'/> An exchange is a meeting place with rules, and it sells four things. <bookmark mark='b'/> "
             "Listing: companies pay to have their shares traded there. <bookmark mark='c'/> Trading: a small fee on every share "
             "or contract that changes hands. <bookmark mark='d'/> Clearing: standing between buyer and seller until the deal "
             "settles. <bookmark mark='e'/> And data: the prices that all that trading produces, sold back to the traders.",
             base=[tag], steps=[board] + list(lines))

    def cme(self):
        E = R["exchanges"]
        items = [("clearing and transaction fees", E["clear"], EXCH, bn(E["clear"], 2)), ("market data", E["data"], DATA, bn(E["data"], 2)),
                 ("other", E["other"], MARKET, bn(E["other"], 2))]
        rows = hbars(items, max_value=6, x0=0.2, top=1.4, row=0.95, length=5.4, size=17, bar_h=0.5)
        hd = tx(f"CME Group's revenue, 2025: {bn(E['rev'], 2)}", 22, WHITE, bold=True).to_edge(UP, buff=0.6)
        note = tx(f"operating margin {E['margin']:.1f}%, with about {E['staff']:,} employees", 19, STOCK, bold=True).to_edge(DOWN, buff=1.1)
        src = source("CME Group, Form 10-K for 2025", size=12)
        beat(self,
             "Take CME Group, which owns the Chicago Mercantile Exchange, the Chicago Board of Trade and New York's NYMEX and COMEX, "
             "and runs one of the world's leading clearing houses. "
             f"<bookmark mark='a'/> In 2025 it took {E['clear']:.1f} billion dollars in fees for trading and clearing, "
             f"<bookmark mark='b'/> {E['data'] * 1000:.0f} million for its market data, <bookmark mark='c'/> and a little more "
             f"besides. <bookmark mark='d'/> It kept {E['margin']:.0f} per cent of its revenue as operating profit, with about "
             f"{E['staff']:,} people.",
             base=[rows.axis, hd, src], steps=list(rows) + [note])

    def volume(self):
        A = R["exchanges"]["by_product"]
        order = ["interest rates", "equity indexes", "energy", "agricultural commodities", "metals", "foreign exchange"]
        short = {"agricultural commodities": "farm goods", "foreign exchange": "currencies", "equity indexes": "stock indexes"}
        cols = [EXCH, IN, STOCK, ALT, DATA, INDEX]
        bars = vbars([(short.get(k, k), A[k][2025] / 1000, c, f"{A[k][2025] / 1000:.1f}m") for k, c in zip(order, cols)], base_y=-2.3, height=3.8,
                     width=1.2, gap=0.55, max_value=15, size=15)
        hd = tx(f"CME's average daily volume, 2025: {A['total'][2025] / 1000:.1f} million contracts", 22, WHITE, bold=True).to_edge(UP, buff=0.6)
        src = source("CME Group, Form 10-K for 2025", size=12)
        beat(self,
             f"<bookmark mark='a'/> What trades there? On an average day of 2025, {A['interest rates'][2025] / 1000:.1f} million "
             "contracts on interest rates, the bets and hedges on where borrowing costs go; <bookmark mark='b'/> "
             "about half as many on stock indexes; <bookmark mark='c'/> then energy, "
             "<bookmark mark='d'/> farm goods, <bookmark mark='e'/> metals <bookmark mark='f'/> and currencies: "
             f"{A['total'][2025] / 1000:.1f} million contracts a day in all.",
             base=[hd, src], steps=list(bars))

    def rate(self):
        E = R["exchanges"]
        eq = VGroup(tx(f"{E['adv']:.1f} million contracts a day", 24, EXCH, bold=True), tx("x", 24, GREY_B),
                    tx(f"${E['rpc']:.3f} a contract", 24, IN, bold=True), tx("x", 24, GREY_B), tx(f"about {E['days']:.0f} trading days", 24, MARKET, bold=True)
                    ).arrange(RIGHT, buff=0.45).move_to([0, 2.3, 0])
        if eq.width > 12.8:
            eq.scale_to_fit_width(12.8)
        day = pictogram(round(E["adv"]), total=round(E["adv"]), cols=8, cell=0.3, color=EXCH)
        tag_ = draw.price_tag(f"${E['rpc']:.2f}", 1.3, IN)
        cal = pictogram(round(E["days"]), total=round(E["days"]), cols=21, cell=0.1, color=MARKET)
        pics = [day, tag_, cal]
        for p_, i in zip(pics, (0, 2, 4)):
            p_.scale_to_fit_height(min(p_.height, 1.3))
            p_.next_to(eq[i], DOWN, buff=0.35).set_x(eq[i].get_x())
        caps = VGroup(tx("one square: a million contracts", 12, GREY_B).next_to(day, DOWN, buff=0.08),
                      tx("one square: a trading day", 12, GREY_B).next_to(cal, DOWN, buff=0.08))
        res = tx(f"= {bn(E['ffo'], 2)} of futures and options fees in 2025", 26, STOCK, bold=True).move_to([0, -1.1, 0])
        note = tx("a toll of about seventy cents, on contracts that can control millions of dollars each", 17, GREY_A).to_edge(DOWN, buff=1.0)
        src = source("CME Group, Form 10-K for 2025; trading days are this series' arithmetic", size=12)
        beat(self,
             f"<bookmark mark='a'/> The arithmetic is simple. About {E['adv']:.0f} million contracts a day, at an average of "
             f"{100 * E['rpc']:.0f} cents each, for about {E['days']:.0f} trading days, <bookmark mark='b'/> is {E['ffo']:.1f} billion "
             "dollars of fees. <bookmark mark='c'/> Seventy cents is a small toll on a contract that may stand for millions of dollars "
             "of bonds or oil; it is the number of contracts that makes it a fortune.",
             base=[src], steps=[[eq, day, tag_, cal, caps], res, note])

    def nasdaq(self):
        n = R["exchanges"]["ndaq"]
        steps = [("total revenue", n["total"], EXCH, "total"), ("rebates to traders", -n["rebates"], OUT, "delta"),
                 ("other fees passed on", -(n["total"] - n["rebates"] - n["net"]), OUT, "delta"), ("net revenue", n["net"], IN, "total")]
        w = waterfall(steps, lo=0, hi=9, width=9.0, height=3.8, base_y=-2.3, size=15, fmt=lambda v: f"${v:.2f}bn")
        hd = tx("Nasdaq, 2025: what it keeps", 22, WHITE, bold=True).to_edge(UP, buff=0.6)
        note = tx(f"{n['non_trading']:.0f}% of the net now comes from data, listings, indexes and software", 18, STOCK, bold=True).to_edge(DOWN, buff=0.55)
        src = source("Nasdaq, Form 10-K for 2025", size=12)
        beat(self,
             f"<bookmark mark='a'/> Stock exchanges keep less of what they collect. Nasdaq's revenue was {n['total']:.1f} billion "
             "dollars in 2025, <bookmark mark='b'/> but it paid almost a third of that back to the trading firms that post "
             "orders on its books, to keep them coming, <bookmark mark='c'/> and passed on other fees. <bookmark mark='d'/> Of "
             f"what it kept, {n['non_trading']:.0f} per cent came not from trading but from data, listings, indexes and software "
             "sold to banks.",
             base=[hd, src], steps=list(w[:3]) + [VGroup(w[3], note)])

    def ice(self):
        I_ = R["exchanges"]["ice"]
        items = [("Exchanges (NYSE, ICE futures, clearing, data)", I_["exch"], EXCH, f"{bn(I_['exch'], 2)}: {100 * I_['exch_op'] / I_['exch']:.0f}% margin"),
                 ("Fixed income and data", I_["fids"], DATA, bn(I_["fids"], 2)),
                 ("Mortgage technology", I_["mort"], INDEX, bn(I_["mort"], 2))]
        rows = hbars(items, max_value=6, x0=0.6, top=1.2, row=1.0, length=4.6, size=16, bar_h=0.55)
        hd = tx(f"Intercontinental Exchange, 2025: net revenue {bn(I_['net'], 2)}", 22, WHITE, bold=True).to_edge(UP, buff=0.6)
        note = tx(f"recurring revenue {bn(I_['recur'], 2)}: more than half, by its own count", 18, STOCK, bold=True).to_edge(DOWN, buff=1.1)
        src = source("Intercontinental Exchange, Form 10-K for 2025", size=12)
        beat(self,
             "<bookmark mark='a'/> Intercontinental Exchange, which owns the New York Stock Exchange, made "
             f"{I_['exch']:.1f} billion dollars net in its exchanges and kept {100 * I_['exch_op'] / I_['exch']:.0f} per cent of it. "
             "<bookmark mark='b'/> It also sells bond prices and data, <bookmark mark='c'/> and software for American mortgages, "
             "which barely broke even. <bookmark mark='d'/> More than half its "
             "revenue now recurs every year, like a subscription.",
             base=[rows.axis, hd, src], steps=list(rows) + [note])

    def liquidity(self):
        V = R["exchanges"]["venues"]
        ser = {"incumbent: 0.30 fee, entrant free": ({t: 100 * v for t, v in enumerate(V["small cut"])}, IN),
               "incumbent: 0.60 fee, entrant free": ({t: 100 * v for t, v in enumerate(V["big cut"])}, OUT),
               "the same 0.30 gap from an even start": ({t: 100 * v for t, v in enumerate(V["even start"])}, STOCK)}
        ch = line_chart(ser, x=(0, 40), y=(0, 100), xticks=[0, 10, 20, 30, 40], yticks=[0, 25, 50, 75, 100], xfmt=lambda v: f"{int(v)}",
                        yfmt=lambda v: f"{v:.0f}%", ylabel="incumbent's share of trading", xlabel="rounds", width=7.6, height=4.0,
                        center=(-1.8, -0.3), nudge={"incumbent: 0.60 fee, entrant free": 0.25, "the same 0.30 gap from an even start": -0.25})
        L, Lb = ch.lines, ch.labels
        tag = estimate_tag("the Works: cost = fee + spread; the spread narrows with a venue's share of trading", size=12)
        beat(self,
             "Why does trading stay where it is? <bookmark mark='a'/> In the Works, a trader's cost is the fee plus the spread, "
             "the gap between buying and selling prices, and the spread is narrower where more people trade. A new exchange that "
             "charges nothing still loses to an incumbent that charges a fee, because its prices are worse. <bookmark mark='b'/> "
             "Only if the incumbent charges much more does the trading move, and then all at once. <bookmark mark='c'/> From an "
             "even start, the same small fee gap decides everything. Liquidity attracts liquidity.",
             base=[ch.frame, tag], steps=[VGroup(L[k], Lb[k]) for k in ser])

    def lesson(self):
        lines = [("exchanges sell listing, trading, clearing and data", EXCH),
                 ("a futures exchange keeps about 65 cents of each revenue dollar", IN),
                 ("stock exchanges pay much of their fees back to traders", OUT),
                 ("liquidity attracts liquidity, so trading stays put", STOCK)]
        g = VGroup(*[tx(t, 20, c, bold=True) for t, c in lines]).arrange(DOWN, aligned_edge=LEFT, buff=0.42).move_to([0, -0.1, 0])
        tag = estimate_tag("this series' reading", size=12)
        beat(self,
             "What, then, does an exchange really own? <bookmark mark='a'/> Not its four products: a rival can list, match, clear "
             "and sell data too. <bookmark mark='b'/> A futures exchange like CME turns its crowd of traders into about "
             "sixty-five cents of profit on each revenue dollar. <bookmark mark='c'/> A stock exchange, where rivals fight for "
             "every order, pays much of its fees back to the traders and looks for growth in data and software. "
             "<bookmark mark='d'/> What it owns is the crowd itself, and a crowd stays where the crowd already is.",
             base=[head("Exchanges"), tag], steps=list(g))
