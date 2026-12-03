from __future__ import annotations

from videos.industry.industry44.common import *  # noqa: F403


class Run(VoiceoverScene):
    def construct(self):
        card(self, 1, "Run it: buy a block", "A client must sell $500 million of shares today: what do you bid?",
             "Chapter one. Run it. A fund calls your trading desk. It wants to sell a large block of one company's shares, today, "
             "all at once. You quote a price.", lit=("unit", "make"))
        self.call()
        self.rivals()
        self.after()
        self.speed()
        self.bid()
        self.risk()
        self.lesson()

    def call(self):
        U = R["run"]
        Bk = U["block"]
        ph = draw.phone(1.6).move_to([-5.2, 0.4, 0])
        blk = VGroup(Rectangle(width=2.6, height=1.6, stroke_color=EQ, stroke_width=2, fill_color=EQ, fill_opacity=0.25),
                     tx(f"${Bk['value']:.0f}m", 26, WHITE, bold=True), tx("of one company's shares", 13, GREY_A))
        blk[2].next_to(blk[1], DOWN, buff=0.1)
        VGroup(blk[1], blk[2]).move_to(blk[0])
        blk.move_to([-1.6, 0.4, 0])
        lines = VGroup(tx(f"the block is {Bk['days_volume']:.0f} days of the stock's normal trading", 17, EQ, bold=True),
                       tx(f"rival desks bid about {100 * Bk['rival']:.0f}% below today's price", 17, STAFF, bold=True),
                       tx(f"some sellers know bad news: {100 * Bk['informed']:.0f}% of them, here", 17, LOSS, bold=True),
                       tx(f"you sell it back {100 * Bk['participation']:.0f}% of each day's trading at a time", 17, FIN, bold=True)
                       ).arrange(DOWN, aligned_edge=LEFT, buff=0.3).move_to([3.6, 0.3, 0])
        tag = estimate_tag("the Works: every number is this series' assumption (explainer/industry/works/dealer.py)", size=12)
        beat(self,
             f"<bookmark mark='a'/> The fund wants to sell {Bk['value']:.0f} million dollars of shares, now. "
             f"<bookmark mark='b'/> That is {Bk['days_volume']:.0f} days of everything that normally trades in the stock: sell it "
             "on the market and the price would collapse. So it asks dealers for a single price for the lot. "
             f"<bookmark mark='c'/> Your rivals will bid around {100 * Bk['rival']:.0f} per cent below the market. "
             "<bookmark mark='d'/> Some sellers are selling because they know something the market does not. "
             f"<bookmark mark='e'/> And if you win, you must sell the shares back slowly, about {100 * Bk['participation']:.0f} "
             f"per cent of each day's trading, which takes {U['days']} days.",
             base=[ph, blk, tag], steps=list(lines))

    def rivals(self):
        U = R["run"]
        w = {100 * d: 100 * v for d, v in U["win"].items()}
        ch = line_chart({"chance the client picks you": (w, ADV)}, x=(0, 6), y=(0, 100), xticks=[0, 1, 2, 3, 4, 5, 6],
                        yticks=[0, 25, 50, 75, 100], xfmt=lambda v: f"{v:.0f}%", yfmt=lambda v: f"{v:.0f}%",
                        ylabel="chance of winning the block, by your discount to today's price", width=8.6, height=4.3, center=(-1.2, -0.45))
        m = marker(ch.ax, 100 * U["block"]["rival"], 50, "rivals' average", STAFF)
        tag = estimate_tag("the Works: the best rival's discount is normal, mean 3%, spread 1 point", size=12)
        L, Lb = ch.lines, ch.labels
        beat(self,
             "<bookmark mark='a'/> The client takes the best price. Bid at a small discount and you nearly always win; bid at a "
             "large one and you nearly never do. <bookmark mark='b'/> Bid what your rivals bid on average and you win half the time.",
             base=[ch.frame, tag], steps=[VGroup(L["chance the client picks you"], Lb["chance the client picks you"]), m])

    def after(self):
        U = R["run"]
        days = U["days"]
        ser = {}
        for k, p in enumerate(U["paths"]):
            ser[f"seller {k + 1}{' (knew)' if p['informed'] else ''}"] = ({t: 100 * x for t, x in enumerate(p["path"])}, LOSS if p["informed"] else GREY_B)
        lo = 4 * np.floor(min(min(v[0].values()) for v in ser.values()) / 4)
        hi = 4 * np.ceil(max(max(v[0].values()) for v in ser.values()) / 4)
        ch = line_chart(ser, x=(0, days), y=(lo, hi), xticks=[0, 5, 10, 15], yticks=list(np.arange(lo, hi + 0.1, 4)), xfmt=lambda v: f"day {int(v)}",
                        yfmt=lambda v: f"{v:+.0f}%", ylabel="the stock after you buy, against your price (ten simulated sellers)",
                        width=8.6, height=4.3, center=(-0.6, -0.45))
        for lab in ch.labels:
            ch.labels[lab].set_opacity(0)
        inf = VGroup(*[ch.lines[k] for k in ser if "knew" in k])
        un = VGroup(*[ch.lines[k] for k in ser if "knew" not in k])
        key = VGroup(tx("grey: sellers who knew nothing", 15, GREY_B, bold=True),
                     tx("red: sellers who knew bad news", 15, LOSS, bold=True)).arrange(DOWN, aligned_edge=LEFT, buff=0.1).to_corner(UR, buff=0.6)
        tag = estimate_tag("the Works: daily moves of 2%, and a 4% fall over five days when the seller knew", size=12)
        beat(self,
             "Now suppose you win. <bookmark mark='a'/> Most of the time the stock just wanders: up some days, down others, "
             "and you sell your shares back into it. <bookmark mark='b'/> But a seller in a hurry may know something. Then the "
             "price slides as the news comes out, and you lose on every share you still hold. The blocks you win most easily are "
             "disproportionately the ones you should not have wanted.",
             base=[ch.frame, tag], steps=[VGroup(un, key[0]), VGroup(inf, key[1])])

    def speed(self):
        U = R["run"]
        sp = U["speed"]
        cost = {100 * p: 100 * o["cost"] for p, o in sp.items()}
        risk = {100 * p: 100 * o["sd_mkt"] for p, o in sp.items()}
        ch = line_chart({"expected cost": (cost, STAFF), "risk (one standard deviation)": (risk, LOSS)}, x=(0, 100), y=(0, 10),
                        xticks=[5, 20, 50, 100], yticks=[0, 2, 4, 6, 8, 10], xfmt=lambda v: f"{v:.0f}%", yfmt=lambda v: f"{v:.0f}%",
                        ylabel="per cent of the block, by the share of each day's trading you sell", width=8.6, height=4.3, center=(-1.2, -0.45),
                        nudge={"expected cost": -0.25, "risk (one standard deviation)": 0.25})
        tag = estimate_tag("the Works: price impact of 2% per unit of participation; capital at a 15% cost", size=12)
        L, Lb = ch.lines, ch.labels
        f, s = sp[1.0], sp[0.05]
        beat(self,
             "How fast should you sell? <bookmark mark='a'/> Sell everything in a few days and you push the price down yourself: "
             f"selling all of each day's trading costs about {100 * f['cost']:.1f} per cent of the block. Sell slowly and the "
             "price pressure fades, but you hold the shares longer. <bookmark mark='b'/> And the longer you hold them, the "
             f"further the market can move against you: about {100 * s['sd_mkt']:.0f} per cent either way if you take "
             f"{s['days']} days. The cheapest pace, here, is about a fifth of each day's trading.",
             base=[ch.frame, tag], steps=[VGroup(L["expected cost"], Lb["expected cost"]),
                                          VGroup(L["risk (one standard deviation)"], Lb["risk (one standard deviation)"])])

    def bid(self):
        U = R["run"]
        sw = {100 * d: v for d, v in U["sweep"].items()}
        b = U["best"]
        lo = 2 * np.floor(min(sw.values()) / 2)
        ch = line_chart({"expected profit per call": (sw, PROFIT)}, x=(0, 6.5), y=(lo, 5), xticks=[0, 1, 2, 3, 4, 5, 6],
                        yticks=list(np.arange(lo, 4.1, 2)), xfmt=lambda v: f"{v:.0f}%", yfmt=lambda v: f"${v:.0f}m",
                        ylabel="expected profit on the $500m block, counting the calls you lose, by your discount", width=8.6, height=4.3,
                        center=(-1.2, -0.45))
        zero = DashedLine(ch.ax.c2p(0, 0), ch.ax.c2p(6.5, 0), color=GREY_B, stroke_width=1.5)
        m = marker(ch.ax, 100 * b["discount"], b["expected_m"], f"best: {100 * b['discount']:.1f}%, ${b['expected_m']:.1f}m", PROFIT)
        tag = estimate_tag("the Works", size=12)
        L, Lb = ch.lines, ch.labels
        beat(self,
             f"<bookmark mark='a'/> Put it together. Bid at one per cent and you win almost every block and lose money on them: "
             "the costs of selling and the sellers who knew more eat the discount. Bid at five and you almost never win. "
             f"<bookmark mark='b'/> The best bid here is about {100 * b['discount']:.1f} per cent: you win "
             f"{100 * b['win']:.0f} per cent of the calls and expect about {b['expected_m']:.1f} million dollars a call.",
             base=[ch.frame, zero, tag], steps=[VGroup(L["expected profit per call"], Lb["expected profit per call"]), m])

    def risk(self):
        b = R["run"]["best"]
        c = stat_cards([(mn(b["mean_if_win_m"], 1), "expected profit when you win the block", PROFIT),
                        (f"±{mn(b['sd_m'], 0)}", "one standard deviation around it", LOSS),
                        (f"{100 * b['lose']:.0f}%", "of the blocks you win lose money", LOSS)], y=0.4, size=40, span=12)
        note = tx("a trading desk is paid a little for carrying a lot of risk, for days", 18, STOCK, bold=True).to_edge(DOWN, buff=1.0)
        tag = estimate_tag("the Works", size=12)
        beat(self,
             f"<bookmark mark='a'/> When you do win, you expect to make about {b['mean_if_win_m']:.1f} million dollars, "
             f"<bookmark mark='b'/> give or take {b['sd_m']:.0f} million. <bookmark mark='c'/> About {100 * b['lose']:.0f} per "
             "cent of the blocks you win lose money. <bookmark mark='d'/> That is the trade at the heart of a markets business: a "
             "small, steady edge on a great deal of risk, repeated thousands of times a year so that the luck averages out.",
             base=[tag], steps=list(c) + [note])

    def lesson(self):
        lines = [("a dealer sells immediacy: it buys now what the client cannot sell now", EQ),
                 ("its price is a discount that must cover impact, risk and capital", STAFF),
                 ("the clients keenest to trade may know more than the dealer", LOSS),
                 ("bid too keenly and you win the blocks you should not want", PROFIT)]
        g = VGroup(*[tx(t, 20, c, bold=True) for t, c in lines]).arrange(DOWN, aligned_edge=LEFT, buff=0.42).move_to([0, -0.1, 0])
        beat(self,
             "So: <bookmark mark='a'/> a dealer sells immediacy: it buys now what the client cannot sell now. "
             "<bookmark mark='b'/> Its price is a discount, and the discount must pay for moving the price, for the risk and for "
             "the capital. <bookmark mark='c'/> The clients keenest to trade may know more than the dealer does. "
             "<bookmark mark='d'/> And a dealer who bids too keenly wins exactly the trades it should not want.",
             base=[head("Run it: what the block taught")], steps=list(g))
