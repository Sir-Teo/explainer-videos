from __future__ import annotations

from videos.industry.industry46.common import *  # noqa: F403


class Etf(VoiceoverScene):
    def construct(self):
        card(self, 5, "The ETF: a better wrapper", "What is an exchange-traded fund, and why is the money moving into them?",
             "Chapter five. The ETF: the same index, in a better wrapper.", lit=("make", "change"))
        self.wrapper()
        self.plumbing()
        self.arbitrage()
        self.tax()
        self.growth()
        self.flows()
        self.advisers()
        self.lesson()

    def wrapper(self):
        mf = VGroup(RoundedRectangle(width=3.6, height=2.4, corner_radius=0.15, stroke_color=ACTIVE, stroke_width=3, fill_opacity=0),
                    tx("a mutual fund", 19, ACTIVE, bold=True)).move_to([-3.4, 0.6, 0])
        mf[1].next_to(mf[0], UP, buff=0.1)
        mfn = bullets(["bought from the fund itself", "once a day, at the closing price", "the fund sells shares to pay leavers"],
                      size=15).next_to(mf[0], DOWN, buff=0.25)
        b1 = draw.basket(2.0, color=ACTIVE).move_to(mf[0])
        et = VGroup(RoundedRectangle(width=3.6, height=2.4, corner_radius=0.15, stroke_color=ETF, stroke_width=3, fill_opacity=0),
                    tx("an exchange-traded fund", 19, ETF, bold=True)).move_to([3.4, 0.6, 0])
        et[1].next_to(et[0], UP, buff=0.1)
        etn = bullets(["bought from other investors, on an exchange", "all day, at a price that moves", "big dealers create and redeem shares"],
                      size=15).next_to(et[0], DOWN, buff=0.25)
        b2 = draw.basket(2.0, color=ETF).move_to(et[0])
        tag = estimate_tag("this series' explanation", size=12)
        beat(self,
             "<bookmark mark='a'/> A traditional mutual fund is bought from the fund itself, once a day, at that evening's "
             "price; when you leave, the fund pays you in cash, selling shares if it must. <bookmark mark='b'/> An exchange-"
             "traded fund holds the same kind of basket, <bookmark mark='c'/> but its own shares trade on a stock exchange, all "
             "day, between investors, like the shares of any company. The basket can be the same; the wrapper is different.",
             base=[tag], steps=[VGroup(mf, b1, mfn), VGroup(et[0], b2), VGroup(et[1], etn)])

    def plumbing(self):
        fundb = VGroup(RoundedRectangle(width=2.6, height=1.8, corner_radius=0.12, stroke_color=ETF, stroke_width=3, fill_color=ETF,
                                        fill_opacity=0.12), tx("the ETF", 18, ETF, bold=True)).move_to([4.2, 0.4, 0])
        ap = VGroup(draw.office_tower(1.0, floors=8, cols=3), tx("a big dealer", 16, WEALTH, bold=True)).arrange(DOWN, buff=0.1).move_to([0, 0.4, 0])
        mkt = VGroup(draw.crowd(6, h=0.7, color=MARKET), tx("investors, on the exchange", 15, MARKET, bold=True)).arrange(DOWN, buff=0.1).move_to([-4.4, 0.2, 0])
        a1 = Arrow([0.9, 0.9, 0], [2.8, 0.9, 0], color=INDEX, stroke_width=4, buff=0)
        l1 = tx("a basket of the index's shares", 14, INDEX).next_to(a1, UP, buff=0.08)
        a2 = Arrow([2.8, -0.1, 0], [0.9, -0.1, 0], color=ETF, stroke_width=4, buff=0)
        l2 = tx("a block of new ETF shares", 14, ETF).next_to(a2, DOWN, buff=0.08)
        a3 = Arrow([-0.9, 0.4, 0], [-3.0, 0.4, 0], color=ETF, stroke_width=4, buff=0)
        l3 = tx("sold on the exchange", 14, ETF).next_to(a3, UP, buff=0.08)
        tag = estimate_tag("this series' explanation of creation and redemption", size=12)
        beat(self,
             "How do new shares appear? <bookmark mark='a'/> Through a handful of large dealers the industry calls authorized "
             "participants. <bookmark mark='b'/> When investors want more of an ETF, a dealer buys the shares in the index and "
             "hands that basket to the fund, <bookmark mark='c'/> which gives it a block of new ETF shares in exchange, "
             "<bookmark mark='d'/> which the dealer sells on the exchange. When investors want out, the same happens in reverse: "
             "the dealer hands back ETF shares and takes the basket.",
             base=[fundb, mkt, tag], steps=[ap, VGroup(a1, l1), VGroup(a2, l2), VGroup(a3, l3)])

    def arbitrage(self):
        ax = viz.plot_axes([0, 10], [98, 102], x_length=8.4, y_length=3.6, xticks=[0, 10], yticks=[98, 100, 102],
                           xfmt=lambda v: "", yfmt=lambda v: f"{v:.0f}", ylabel="price per share", size=13).move_to([-0.8, -0.4, 0])
        rng = np.random.default_rng(5)
        nav = 100 + np.cumsum(rng.normal(0, 0.18, 41))
        nav = nav - nav.mean() + 100
        px = nav + rng.normal(0, 0.06, 41)
        ln_nav = poly(ax.ax, list(zip(np.linspace(0, 10, 41), nav)), INDEX, 3)
        ln_px = poly(ax.ax, list(zip(np.linspace(0, 10, 41), px)), ETF, 2)
        lab1 = tx("the basket's value", 14, INDEX, bold=True).next_to(ax.ax.c2p(10, nav[-1]), RIGHT, buff=0.1).shift(UP * 0.15)
        lab2 = tx("the ETF's price", 14, ETF, bold=True).next_to(ax.ax.c2p(10, px[-1]), RIGHT, buff=0.1).shift(DOWN * 0.15)
        note = tx("if the price drifts above the basket, dealers create shares and sell them; below, they buy and redeem", 15,
                  STOCK, bold=True).to_edge(DOWN, buff=1.0)
        tag = estimate_tag("an illustration: invented prices", size=12)
        beat(self,
             "<bookmark mark='a'/> That machinery keeps the price honest. The basket has a value, moment by moment. "
             "<bookmark mark='b'/> The ETF's price, set by trading, hugs it. <bookmark mark='c'/> If the ETF ever trades above "
             "its basket, a dealer can buy the basket, create new shares and sell them for a profit, pushing the price down; "
             "if below, the reverse. That is why a large ETF's price rarely strays far from the value of what it holds.",
             base=[ax, tag], steps=[VGroup(ln_nav, lab1), VGroup(ln_px, lab2), note])

    def tax(self):
        mf = VGroup(tx("mutual fund: a client leaves", 18, ACTIVE, bold=True),
                    tx("the fund sells shares for cash", 16, GREY_A),
                    tx("gains on those sales are paid out", 16, GREY_A),
                    tx("every holder owes tax on them", 16, OUT)).arrange(DOWN, aligned_edge=LEFT, buff=0.12).move_to([-3.4, 0.4, 0])
        et = VGroup(tx("ETF: a dealer redeems", 18, ETF, bold=True),
                    tx("the fund hands over shares, not cash", 16, GREY_A),
                    tx("it picks those bought cheapest", 16, GREY_A),
                    tx("no sale, so usually no gain paid out", 16, IN)).arrange(DOWN, aligned_edge=LEFT, buff=0.12).move_to([3.4, 0.4, 0])
        note = tx("in America the tax falls when you sell your ETF, not when other people leave", 18, STOCK, bold=True).to_edge(DOWN, buff=1.1)
        # each column as a chain, with the wrapper drawn above it
        for col, c_ in ((mf, ACTIVE), (et, ETF)):
            col.shift(DOWN * 0.35)
            x_ = col.get_left()[0] - 0.22
            ys = [ln.get_y() for ln in col[:4]]
            col.add(Line([x_, ys[0], 0], [x_, ys[-1], 0], stroke_color=c_, stroke_width=2),
                    *[Dot([x_, y_, 0], radius=0.06, color=c_) for y_ in ys])
        jar = draw.fund_jar(1.0, color=ACTIVE).next_to(mf, UP, buff=0.3)
        bk = draw.basket(1.5, color=ETF).next_to(et, UP, buff=0.3)
        mf.add(jar)
        et.add(bk)
        tag = estimate_tag("this series' reading of American fund taxation", size=12)
        beat(self,
             "The wrapper has one more advantage, peculiar to America. <bookmark mark='a'/> When clients leave a mutual fund, "
             "it may have to sell shares, and the gains on those sales are paid out to every remaining holder, who owes tax "
             "on them. <bookmark mark='b'/> An ETF pays leavers with shares, not cash, and it can choose to hand over the shares "
             "it bought most cheaply, so it rarely has gains to pay out. <bookmark mark='c'/> The investor pays tax when they "
             "sell their own ETF, not when strangers do.",
             base=[tag], steps=[mf, et, note])

    def growth(self):
        E = R["etf"]
        ser = {"mutual funds": (E["mf"], ACTIVE), "ETFs": (E["etf"], ETF)}
        ch = line_chart(ser, x=(1995, 2025), y=(0, 26), xticks=[1995, 2000, 2005, 2010, 2015, 2020, 2025], yticks=[0, 5, 10, 15, 20, 25],
                        xfmt=lambda v: f"{int(v)}", yfmt=lambda v: f"${v:.0f}tn", ylabel="total financial assets, year-end (excluding money market funds)",
                        width=8.6, height=4.3, center=(-1.2, -0.45))
        L, Lb = ch.lines, ch.labels
        src = source("Federal Reserve, Financial Accounts of the United States (Z.1), via FRED", size=12)
        beat(self,
             f"<bookmark mark='a'/> America's mutual funds held {E['mf'][1995]:.1f} trillion dollars in 1995 and "
             f"{E['mf'][2025]:.1f} trillion at the end of 2025, by the Federal Reserve's count. <bookmark mark='b'/> ETFs, which "
             f"barely existed in 1995, held {E['etf'][2010]:.1f} trillion in 2010 and {E['etf'][2025]:.1f} trillion by the end "
             "of 2025. Since 2020 they have added more than the mutual funds have.",
             base=[ch.frame, src], steps=[VGroup(L["mutual funds"], Lb["mutual funds"]), VGroup(L["ETFs"], Lb["ETFs"])])

    def flows(self):
        E = R["etf"]
        items = [("ETFs", E["flows_etf"], ETF, f"+${E['flows_etf']:.0f}bn"), ("active funds", E["flows_active"], ACTIVE, f"+${E['flows_active']:.0f}bn"),
                 ("index mutual funds and accounts", E["flows_index"], OUT, f"-${-E['flows_index']:.0f}bn")]
        rows = hbars(items, max_value=450, x0=0.6, top=1.3, row=0.95, length=5.2, size=17, bar_h=0.5)
        hd = tx("BlackRock: net new money, nine months to September 2026", 22, WHITE, bold=True).to_edge(UP, buff=0.7)
        note = tx(f"its ETFs held {tn(E['blk26'], 2)} at the end of September 2026, up from {tn(E['blk25'], 2)} nine months before", 16,
                  GREY_A).to_edge(DOWN, buff=1.0)
        src = source("BlackRock, Form 10-Q to September 2026", size=12)
        beat(self,
             f"<bookmark mark='a'/> In the first nine months of 2026, clients put {E['flows_etf']:.0f} billion dollars, net, into "
             f"BlackRock's ETFs. <bookmark mark='b'/> Its active funds took in {E['flows_active']:.0f} billion, some of it into "
             f"active ETFs. <bookmark mark='c'/> Its index mutual funds and institutional index accounts lost "
             f"{-E['flows_index']:.0f} billion. <bookmark mark='d'/> The same index, moving from one wrapper to the other.",
             base=[rows.axis, hd, src], steps=list(rows) + [note])

    def advisers(self):
        q = quote(["'... the ETF generally charges an expense ratio that provides no", "compensation to financial professionals. Compensation to",
                   "financial professionals ... is typically paid directly by the investor.'"], "Investment Company Institute, 2025 Fact Book",
                  size=20).move_to([0, 0.8, 0])
        note = tx("the ETF took the adviser's payment out of the fund and put it on the client's bill", 18, STOCK, bold=True).to_edge(DOWN, buff=1.2)
        src = source("ICI, 2025 Fact Book (Index ETFs)", size=12)
        beat(self,
             "<bookmark mark='a'/> And the ETF changed who pays the salesman. Many mutual funds pay the advisers and brokers "
             "who sell them, out of the fund's fee. An ETF generally pays them nothing; the investor pays the adviser directly. "
             "<bookmark mark='b'/> In this series' reading, that is why advisers who charge their clients a fee for advice "
             "became the ETF's best customers: the fund became the cheap part, and the advice became the product. Which is "
             "chapter six.",
             base=[src], steps=[q, note])

    def lesson(self):
        lines = [("an ETF is a fund whose shares trade on an exchange all day", ETF),
                 ("big dealers create and redeem shares, which keeps the price honest", WEALTH),
                 ("in America it rarely hands its holders a tax bill", IN),
                 ("money is moving from mutual funds into ETFs, index and active", INDEX)]
        g = VGroup(*[tx(t, 20, c, bold=True) for t, c in lines]).arrange(DOWN, aligned_edge=LEFT, buff=0.42).move_to([0, -0.1, 0])
        tag = estimate_tag("this series' reading", size=12)
        beat(self,
             "So: <bookmark mark='a'/> an ETF is a fund whose shares trade on an exchange, all day. <bookmark mark='b'/> Big "
             "dealers create and redeem its shares, which keeps the price close to the basket's value. <bookmark mark='c'/> In "
             "America it rarely hands its holders a tax bill. <bookmark mark='d'/> And money is moving from mutual funds into "
             "ETFs, index and active alike.",
             base=[head("The ETF: a better wrapper"), tag], steps=list(g))
