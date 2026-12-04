from __future__ import annotations

from videos.industry.industry49.common import *  # noqa: F403


class Data(VoiceoverScene):
    def construct(self):
        card(self, 4, "Market data: the feed nobody can trade without", "Why do prices made by traders get sold back to them?",
             "Chapter four. Market data: the feed nobody can trade without.", lit=("unit", "moat"))
        self.why()
        self.cme()
        self.sellers()
        self.factset()
        self.lesson()

    def why(self):
        board = draw.price_board(3.4).move_to([-4.2, 0.3, 0])
        lines = VGroup(tx("trading creates prices", 19, EXCH, bold=True),
                       tx("only the exchange sees all of its own trades first", 19, DATA, bold=True),
                       tx("every trader, bank and fund needs those prices", 19, IN, bold=True),
                       tx("so the exchange sells them back, by the screen and by the feed", 19, STOCK, bold=True)
                       ).arrange(DOWN, aligned_edge=LEFT, buff=0.36).move_to([2.0, 0.3, 0])
        for l_ in lines:
            if l_.width > 7.8:
                l_.scale_to_fit_width(7.8)
        tag = estimate_tag("this series' explanation", size=12)
        beat(self,
             "<bookmark mark='a'/> Every trade makes a price. <bookmark mark='b'/> The exchange where it happens sees it first, and "
             "nobody else has the whole record of its trades. <bookmark mark='c'/> But every trader, bank, fund and broker needs "
             "those prices to do its job. <bookmark mark='d'/> So the exchange sells them back: a fee for each screen that shows "
             "them, and a licence for each program that uses them.",
             base=[tag], steps=[board] + list(lines))

    def cme(self):
        D = R["data"]
        items = [("CME's market data revenue", D["cme_growth"], DATA, f"+{D['cme_growth']:.0f}% in 2025, to {bn(D['cme'], 2)}"),
                 ("its trading volume", D["adv_growth"], EXCH, f"+{D['adv_growth']:.0f}%")]
        rows = hbars(items, max_value=16, x0=0.4, top=1.0, row=1.1, length=4.6, size=18, bar_h=0.6)
        hd = tx("Data grows faster than trading", 22, WHITE, bold=True).to_edge(UP, buff=0.7)
        note = tx("the price is set by the seller, and raised", 18, STOCK, bold=True).to_edge(DOWN, buff=1.2)
        src = source("CME Group, Form 10-K for 2025", size=12)
        beat(self,
             f"<bookmark mark='a'/> At CME, market data revenue rose {D['cme_growth']:.0f} per cent in 2025, to "
             f"{D['cme'] * 1000:.0f} million dollars, <bookmark mark='b'/> while trading volume rose {D['adv_growth']:.0f} per cent. "
             "<bookmark mark='c'/> Data does not need more trading to earn more. It needs more users, or a higher price, and the "
             "exchange is the only seller of its own prices.",
             base=[rows.axis, hd, src], steps=list(rows) + [note])

    def sellers(self):
        D = R["data"]
        items = [("S&P Global Market Intelligence", get("sp49.mi"), DATA, bn(get("sp49.mi"), 2)),
                 ("Moody's Analytics", get("mo49.ma"), DATA, bn(get("mo49.ma"), 2)),
                 ("FactSet (year to August 2026)", D["fds"], DATA, bn(D["fds"], 2)),
                 ("ICE: fixed income and data", D["ice_fids"], EXCH, bn(D["ice_fids"], 2)),
                 ("Nasdaq: data, listings and indexes", D["ndaq_cap"], EXCH, bn(D["ndaq_cap"], 2)),
                 ("CME: market data", D["cme"], EXCH, bn(D["cme"], 2))]
        rows = hbars(items, max_value=5.5, x0=0.4, top=1.9, row=0.72, length=5.2, size=16, bar_h=0.42)
        hd = tx("Selling financial data, 2025", 22, WHITE, bold=True).to_edge(UP, buff=0.5)
        key = VGroup(tx("purple: data and analytics firms", 14, DATA), tx("blue: exchanges", 14, EXCH)).arrange(RIGHT, buff=0.6).to_edge(DOWN, buff=0.9)
        src = source("Forms 10-K of S&P Global, Moody's, ICE, Nasdaq and CME for 2025, and FactSet's for fiscal 2026", size=12)
        beat(self,
             "<bookmark mark='a'/> Data is sold by firms that analyse it as well as by the exchanges that make it. The largest "
             f"here is S&P Global's Market Intelligence, at {get('sp49.mi'):.1f} billion dollars; <bookmark mark='b'/> Moody's "
             "Analytics <bookmark mark='c'/> and FactSet follow. <bookmark mark='d'/> Among the exchanges, ICE's bond prices and "
             "data come first, <bookmark mark='e'/> then Nasdaq's data, listings and indexes, <bookmark mark='f'/> then CME's "
             "data, under a billion. Bloomberg, the best-known terminal maker, is private and publishes no accounts.",
             base=[rows.axis, hd, key, src], steps=list(rows))

    def factset(self):
        D = R["data"]
        ser = {"FactSet: operating income over revenue": (D["fds_margin"], DATA)}
        ch = line_chart(ser, x=(2019, 2026), y=(0, 40), xticks=[2019, 2020, 2021, 2022, 2023, 2024, 2025, 2026], yticks=[0, 10, 20, 30, 40],
                        xfmt=lambda v: f"{int(v)}", yfmt=lambda v: f"{v:.0f}%", ylabel="fiscal years to August", width=8.2, height=4.0,
                        center=(-1.4, -0.4))
        L, Lb = ch.lines, ch.labels
        last = max(D["fds_margin"])
        src = source("SEC company facts (FactSet's Forms 10-K)", size=12)
        beat(self,
             "<bookmark mark='a'/> Not every data seller keeps an exchange's margins. FactSet, which sells research terminals and data "
             "feeds to investment firms, has kept between a quarter and a third of its revenue as operating profit, "
             f"{D['fds_margin'][last]:.0f} per cent in its latest year. The likely reason: much of what FactSet sells, others can "
             "gather and sell too, while an exchange is the only source of its own prices.",
             base=[ch.frame, src], steps=[VGroup(L["FactSet: operating income over revenue"], Lb["FactSet: operating income over revenue"])])

    def lesson(self):
        lines = [("trading makes prices; the exchange sells them back", EXCH),
                 ("data revenue can grow faster than trading", DATA),
                 ("the only seller of its own prices sets their price", STOCK),
                 ("data anyone can gather earns less", MARKET)]
        g = VGroup(*[tx(t, 20, c, bold=True) for t, c in lines]).arrange(DOWN, aligned_edge=LEFT, buff=0.42).move_to([0, -0.1, 0])
        tag = estimate_tag("this series' reading", size=12)
        beat(self,
             "Where does that leave the data business? <bookmark mark='a'/> Every trade makes a price, and its exchange holds it "
             "first. <bookmark mark='b'/> So data revenue can grow faster than the trading behind it, <bookmark mark='c'/> and the "
             "only seller of its own prices sets their price: the Run it feed, in real life. <bookmark mark='d'/> Data that anyone "
             "can gather earns less, because there the customer has somewhere else to go.",
             base=[head("Market data: the feed nobody can trade without"), tag], steps=list(g))
