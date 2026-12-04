from __future__ import annotations

from videos.industry.industry45.common import *  # noqa: F403

PICK = (0.0, 0.5, 1.0)


class Run(VoiceoverScene):
    def construct(self):
        card(self, 1, "Run it: hold your price", "Rivals are cutting prices: keep your customers or keep your price?",
             "Chapter one. Run it. You run a motor insurer, and your rivals have started cutting prices. Do you follow them? "
             "The insurer lives in the Works, the model companies we build in code, so every number here is an assumption you "
             "can change.", lit=("unit", "make", "change"))
        self.board()
        self.market()
        self.choose()
        self.book()
        self.combined()
        self.capital()
        self.sweep()
        self.lesson()

    def board(self):
        U = R["run"]
        Cy = U["cycle"]
        lines = VGroup(tx(f"premiums of 250 a year, capital of {Cy['capital0']:.0f}", 18, PREM, bold=True),
                       tx(f"claims take {100 * Cy['loss0']:.0f} cents of each fair premium; costs {100 * Cy['expense']:.0f}", 18, CLAIM, bold=True),
                       tx(f"claims costs rise {100 * Cy['inflation']:.0f}% a year", 18, EXP, bold=True),
                       tx(f"premiums may not exceed {Cy['leverage']:.0f} times your capital", 18, STOCK, bold=True),
                       tx("the better customers leave first if you are dearer", 18, MARKET, bold=True)
                       ).arrange(DOWN, aligned_edge=LEFT, buff=0.3).move_to([1.6, 0.0, 0])
        car = draw.car(2.2, color=PREM).move_to([-4.6, 0.3, 0])
        tag = estimate_tag("the Works: every number is our assumption (explainer/industry/works/insurer.py)", size=12)
        beat(self,
             "Meet your insurer. <bookmark mark='a'/> It writes 250 a year of motor premiums on 100 of capital. "
             f"<bookmark mark='b'/> At a fair price, claims take {100 * Cy['loss0']:.0f} cents of each premium dollar and "
             f"commissions and costs another {100 * Cy['expense']:.0f}; the investment income on the float is the rest of the "
             f"profit. <bookmark mark='c'/> Repairs and injuries get dearer by {100 * Cy['inflation']:.0f} per cent a year. "
             f"<bookmark mark='d'/> The regulator lets you write no more than {Cy['leverage']:.0f} dollars of premium for each "
             "dollar of capital. <bookmark mark='e'/> And if you charge more than your rivals, your customers leave, the best "
             "drivers first, because they get the best offers elsewhere.",
             base=[car, tag], steps=list(lines))

    def market(self):
        U = R["run"]
        m = {k + 1: 100 * v for k, v in enumerate(U["market"])}
        ch = line_chart({"the market's price, against a fair price": (m, MARKET)}, x=(1, 10), y=(75, 125), xticks=list(range(1, 11)),
                        yticks=[80, 90, 100, 110, 120], xfmt=lambda v: f"yr {int(v)}", yfmt=lambda v: f"{v:.0f}",
                        ylabel="100 = the price claims and costs need", width=8.6, height=4.3, center=(-1.2, -0.45))
        fair = DashedLine(ch.ax.c2p(1, 100), ch.ax.c2p(10, 100), color=GREY_B, stroke_width=1.5)
        catm = marker(ch.ax, U["cat_year"] + 1, m[U["cat_year"] + 1], "a catastrophe", CAT, side=DOWN)
        soft = tx("soft market", 15, CLAIM, bold=True).move_to(ch.ax.c2p(2.5, 120))
        hard = tx("hard market", 15, FLOAT, bold=True).move_to(ch.ax.c2p(7.5, 122))
        tag = estimate_tag("the Works", size=12)
        L, Lb = ch.lines, ch.labels
        beat(self,
             "<bookmark mark='a'/> Now the market. For three years your rivals cut prices, to fifteen per cent below what the "
             "claims will cost. <bookmark mark='b'/> In the fourth year a catastrophe hits everyone. <bookmark mark='c'/> Then, "
             "with capital scarce, prices overshoot: for four years the market charges more than the claims need. This is the "
             "underwriting cycle, in miniature.",
             base=[ch.frame, fair, tag], steps=[VGroup(L["the market's price, against a fair price"],
                                                       Lb["the market's price, against a fair price"], soft), catm, hard])

    def choose(self):
        opts = [("A", "follow the market", "cut with your rivals; keep every customer", CLAIM),
                ("B", "meet it halfway", "cut by half as much; keep some", STOCK),
                ("C", "hold your price", "charge what claims need; let customers go", FLOAT)]
        cards = VGroup()
        for L_, t, sub, col in opts:
            box = RoundedRectangle(corner_radius=0.12, width=3.8, height=2.6, stroke_color=col, stroke_width=2.5,
                                   fill_color="#1F2633", fill_opacity=1)
            txt = VGroup(tx(L_, 40, col, bold=True), tx(t, 20, WHITE, bold=True), tx(sub, 13, GREY_A)).arrange(DOWN, buff=0.18)
            if txt.width > 3.5:
                txt.scale_to_fit_width(3.5)
            cards.add(VGroup(box, txt.move_to(box)))
        cards.arrange(RIGHT, buff=0.35).move_to([0, 0.2, 0])
        ask = tx("Pause, and choose", 22, STOCK, bold=True).to_edge(DOWN, buff=1.0)
        hd = tx("Rivals price 15% below what claims will cost: your move?", 22, WHITE, bold=True).to_edge(UP, buff=0.6)
        tag = estimate_tag("the Works", size=12)
        beat(self,
             "Now decide, before you see what happens. <bookmark mark='a'/> You could follow your rivals down and keep every "
             "customer. <bookmark mark='b'/> You could meet them halfway, cutting by half as much and keeping some. "
             "<bookmark mark='c'/> Or you could hold a price that covers your claims, and let customers go. "
             "<bookmark mark='d'/> Pause here, and pick one.",
             base=[hd, tag], steps=[cards[0], cards[1], cards[2], ask])

    def book(self):
        U = R["run"]
        ser = {STRAT[d][0]: ({t + 1: v for t, v in enumerate(U["runs"][d]["premium"])}, STRAT[d][1]) for d in PICK}
        ch = line_chart(ser, x=(1, 10), y=(0, 900), xticks=list(range(1, 11)), yticks=[0, 200, 400, 600, 800],
                        xfmt=lambda v: f"yr {int(v)}", yfmt=lambda v: f"{v:.0f}", ylabel="premiums written each year",
                        width=8.6, height=4.3, center=(-1.2, -0.45))
        tag = estimate_tag("the Works", size=12)
        L, Lb = ch.lines, ch.labels
        r0, r1 = U["runs"][0.0], U["runs"][1.0]
        beat(self,
             "Run all three, one insurer each. <bookmark mark='a'/> Option A follows the market down and keeps its customers. "
             "<bookmark mark='b'/> Option B meets it halfway. <bookmark mark='c'/> Option C holds a price that covers its "
             f"claims, and watches its book shrink from 250 to {r1['premium'][3]:.0f} as customers leave. Then the catastrophe, "
             f"and the hard market: C grows to {r1['premium'][-1]:.0f}, B, which gave a little, to "
             f"{U['runs'][0.5]['premium'][-1]:.0f}, while A, which kept everyone, ends at {r0['premium'][-1]:.0f}.",
             base=[ch.frame, tag], steps=[VGroup(L[k], Lb[k]) for k in ser])

    def combined(self):
        U = R["run"]
        r0, r1 = U["runs"][0.0], U["runs"][1.0]
        ser = {STRAT[d][0]: ({t + 1: 100 * v for t, v in enumerate(U["runs"][d]["combined"])}, STRAT[d][1]) for d in (0.0, 1.0)}
        ch = line_chart(ser, x=(1, 10), y=(80, 140), xticks=list(range(1, 11)), yticks=[80, 90, 100, 110, 120, 130, 140],
                        xfmt=lambda v: f"yr {int(v)}", yfmt=lambda v: f"{v:.0f}", ylabel="combined ratio: claims and costs per 100 of premium",
                        width=8.6, height=4.3, center=(-1.2, -0.45), nudge={STRAT[0.0][0]: 0.2, STRAT[1.0][0]: -0.2})
        line100 = DashedLine(ch.ax.c2p(1, 100), ch.ax.c2p(10, 100), color=GREY_B, stroke_width=1.5)
        tag = estimate_tag("the Works; above 100, the insurer pays out more than it takes in premiums", size=12)
        assert r1["combined"][3] < r0["combined"][3]   # 'does better in the catastrophe year too'
        L, Lb = ch.lines, ch.labels
        beat(self,
             "<bookmark mark='a'/> Following the market means paying out more than you take in. By the third soft year option "
             f"A pays {100 * r0['combined'][2]:.0f} for every 100 of premium, and {100 * r0['combined'][3]:.0f} in the "
             "catastrophe. <bookmark mark='b'/> Option C, which held its price, stays near break-even, and does better in the "
             "catastrophe year too. In the hard market both earn well.",
             base=[ch.frame, line100, tag], steps=[VGroup(L[k], Lb[k]) for k in ser])

    def capital(self):
        U = R["run"]
        r0 = U["runs"][0.0]
        ser = {STRAT[d][0]: ({t + 1: v for t, v in enumerate(U["runs"][d]["capital"])}, STRAT[d][1]) for d in PICK}
        ch = line_chart(ser, x=(1, 10), y=(0, 550), xticks=list(range(1, 11)), yticks=[0, 100, 200, 300, 400, 500],
                        xfmt=lambda v: f"yr {int(v)}", yfmt=lambda v: f"{v:.0f}", ylabel="capital at the end of each year",
                        width=8.6, height=4.3, center=(-1.2, -0.45))
        low = min(range(len(r0["capital"])), key=lambda t: r0["capital"][t])
        m = callout(ch.ax, low + 1, r0["capital"][low], f"{r0['capital'][low]:.0f}: too little to grow", CLAIM, at=(4.6, 260))
        tag = estimate_tag("the Works", size=12)
        L, Lb = ch.lines, ch.labels
        beat(self,
             "Why does option A fall behind? <bookmark mark='a'/> Look at its capital. The soft years and the catastrophe "
             f"take it from 100 to {r0['capital'][low]:.0f}. <bookmark mark='b'/> At three to one, it can then write only about "
             f"{3 * r0['capital'][low]:.0f} of premium, so it must turn customers away just when prices are best. "
             "<bookmark mark='c'/> Option C comes into the hard market with capital to spare, and that capital is what lets it "
             "grow.",
             base=[ch.frame, tag], steps=[VGroup(L[STRAT[0.0][0]], Lb[STRAT[0.0][0]], m), VGroup(L[STRAT[0.5][0]], Lb[STRAT[0.5][0]]),
                                          VGroup(L[STRAT[1.0][0]], Lb[STRAT[1.0][0]])])

    def sweep(self):
        U = R["run"]
        sw = {100 * d: v for d, v in U["sweep"].items()}
        ch = line_chart({"ten years' profit": (sw, PROFIT)}, x=(0, 100), y=(0, 500), xticks=[0, 25, 50, 75, 100], yticks=[0, 100, 200, 300, 400, 500],
                        xfmt=lambda v: f"{v:.0f}%", yfmt=lambda v: f"{v:.0f}", ylabel="profit over ten years, by how much of the "
                        "gap to a fair price you keep in the soft market", width=8.6, height=4.3, center=(-1.2, -0.45))
        b = U["best"]
        assert U["runs"][0.5]["cum_profit"] > max(U["runs"][0.0]["cum_profit"], U["runs"][1.0]["cum_profit"])   # 'the best of the three'
        m = marker(ch.ax, 100 * b, U["runs"][b]["cum_profit"], f"best: keep {100 * b:.0f}% of the gap", PROFIT)
        tag = estimate_tag("the Works", size=12)
        L, Lb = ch.lines, ch.labels
        A_, B_, C_ = (U["runs"][k]["cum_profit"] for k in (0.0, 0.5, 1.0))
        assert 0.2 < A_ / B_ < 0.3 and C_ / B_ > 0.85   # 'close behind', 'about a quarter'
        beat(self,
             f"<bookmark mark='a'/> Over the whole cycle, option B earns the most, about {U['runs'][0.5]['cum_profit']:.0f}; "
             "option C comes close behind; and option A earns only about a quarter of what B does. "
             "<bookmark mark='b'/> Try every mix, and the most profitable course is in between: keep about "
             f"{100 * b:.0f} per cent of the gap to a fair price, giving a little to keep some customers, and earn "
             f"{U['runs'][b]['cum_profit']:.0f}.",
             base=[ch.frame, tag], steps=[VGroup(L["ten years' profit"], Lb["ten years' profit"]), m])

    def lesson(self):
        lines = [("an insurer sells a promise whose cost it learns later", CLAIM),
                 ("cutting price to keep customers spends capital", STOCK),
                 ("capital is what lets you grow when prices are best", FLOAT),
                 ("the better customers are the first to leave a dear insurer", MARKET)]
        g = VGroup(*[tx(t, 20, c, bold=True) for t, c in lines]).arrange(DOWN, aligned_edge=LEFT, buff=0.42).move_to([0, -0.1, 0])
        beat(self,
             "What the cycle teaches. <bookmark mark='a'/> An insurer sells a promise whose cost it learns later. <bookmark mark='b'/> Cutting the "
             "price to keep customers spends capital. <bookmark mark='c'/> And capital is what lets you grow when prices are "
             "best. <bookmark mark='d'/> Meanwhile the better customers are the first to leave a dear insurer, so even "
             "discipline has a cost.",
             base=[head("Run it: what the cycle taught")], steps=list(g))
