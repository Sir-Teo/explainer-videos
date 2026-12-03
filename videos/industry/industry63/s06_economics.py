from __future__ import annotations

from videos.industry.industry63.common import *  # noqa: F403


class Economics(VoiceoverScene):
    def construct(self):
        card(self, 5, "Competitors and unit economics", "Who else sells this, and does winning a customer pay?",
             "Chapter five. Competitors, and the economics of one customer.", lit=("moat", "dollar"))
        self.map_()
        self.winloss()
        self.unit_()
        self.ltv()
        self.lesson_()

    def map_(self):
        M = R["market"]
        hs = get("hs63.users")
        items = [("Henry Schein's systems (Dentrix and others), worldwide", hs / 1000, OLD, f"{hs / 1000:,.0f}k practices"),
                 ("Cusp Software (invented)", R["deck"]["practices"] / 1000, NEW, f"{R['deck']['practices'] / 1000:,.1f}k offices"),
                 ("dental offices in America, 2022", M["dental"]["estab"] / 1000, CHECK, f"{M['dental']['estab'] / 1000:,.0f}k")]
        rows = hbars(items, max_value=150, x0=0.6, top=1.2, row=0.85, length=5.0, size=16, bar_h=0.5)
        note = tx("Patterson's Eaglesoft is the other long-standing system; cloud products are the newcomers", 16, OLD).move_to([0, -1.9, 0])
        fit(note)
        hd = tx("The niche's map, roughly", 21, WHITE, bold=True).to_edge(UP, buff=0.6)
        src = source("Henry Schein, Form 10-K for 2025; Patterson Companies, Form 10-K for fiscal 2024; Census SUSB 2022", size=12)
        beat(self,
             "<bookmark mark='a'/> Who else sells this? In the real market the two largest dental distributors own the "
             "longest-standing systems. Henry Schein reports an active user base of about "
             f"{hs:,.0f} practices for its practice-management products, Dentrix among them, worldwide. "
             "<bookmark mark='b'/> The invented company has about eleven thousand. <bookmark mark='c'/> Set both against "
             "America's dental offices, about a hundred and thirty-six thousand, and the picture is plain: the incumbents "
             "are large, and the room left over is small. "
             "Patterson's Eaglesoft is the other incumbent, and cloud-based products are the newcomers.",
             base=[hd, src, rows.axis, note], steps=[rows[0], rows[1], rows[2]])

    def winloss(self):
        rows = [["deals the company bid for, 2025", "won", "lost to", "why, per the sales notes"],
                ["offices moving off paper or old systems", "most", "incumbents", "price and training"],
                ["offices switching from an incumbent", "some", "incumbents", "migration risk"],
                ["offices choosing a cloud product", "few", "cloud newcomers", "online booking, price"],
                ["groups of practices", "one", "their own systems", "control and integration"]]
        t = ctable(rows, col_x=[-6.3, -1.4, 0.2, 2.9], top=2.0, row_h=0.72, size=16, colors=[WHITE, NEW, FOUND, OLD])
        tag = estimate_tag("the Works: an invented win-loss review", size=12)
        beat(self,
             "<bookmark mark='a'/> A win-loss review reads the sales team's records of every deal bid for: who won, and "
             "why. In the invented ledger the company wins offices moving off paper or old software, on price and "
             "training. <bookmark mark='b'/> It wins fewer when an office must migrate from an incumbent, and few against "
             "the cloud newcomers, which offer online booking. And the one large group of practices it won is the kind "
             "of customer that can decide to run its own system.",
             base=[tag, t[0]], steps=[VGroup(t[1], t[2]), VGroup(t[3], t[4])])

    def unit_(self):
        t = R["target"]["truth"]
        U = R["checks"]["unit_new"]
        c = stat_cards([(f"${t.cac:.0f}k", "of sales and marketing to win one office", CASH),
                        (f"${t.arpa:.0f}k", "a year from it at first", NEW),
                        (f"{100 * t.gross_margin:.0f}%", "gross margin on it", LIVE),
                        (f"{U['payback']:.1f} years", "to earn back the cost of winning it", CHECK)], y=0.4, size=32, span=12.6)
        tag = estimate_tag("the Works: the ledger's sales and marketing divided by offices won", size=12)
        beat(self,
             "<bookmark mark='a'/> Now the economics of one customer, rebuilt from the ledger rather than the deck. The "
             f"company spends about {t.cac:.0f} thousand dollars on sales and marketing for each office it wins: its "
             f"sales and marketing costs divided by the offices won. <bookmark mark='b'/> An office pays about "
             f"{t.arpa:.0f} thousand a year at first, <bookmark mark='c'/> at a gross margin of "
             f"{100 * t.gross_margin:.0f} per cent, <bookmark mark='d'/> so it takes a little over two years of margin to "
             "earn back what winning it cost. Everything after that depends on how long it stays.",
             base=[tag], steps=list(c))

    def ltv(self):
        Ud, Un = R["checks"]["unit_deck"], R["checks"]["unit_new"]
        items = [("at the deck's pooled churn", Ud["ratio"], SELLER, f"{Ud['ratio']:.1f}x  ({Ud['life']:.0f}-year life)"),
                 ("at the newest cohort's churn", Un["ratio"], FOUND, f"{Un['ratio']:.1f}x  ({Un['life']:.1f}-year life)")]
        rows = hbars(items, max_value=8, x0=0.4, top=0.9, row=1.0, length=5.0, size=19, bar_h=0.55)
        hd = tx("A customer's lifetime margin, in multiples of what it cost to win", 21, WHITE, bold=True).to_edge(UP, buff=0.6)
        tag = estimate_tag("the Works: lifetime = 1 / yearly churn, before price rises and discounting", size=12)
        beat(self,
             "<bookmark mark='a'/> How long does it stay? At the deck's churn, an office stays about fourteen years and "
             "returns more than six times the cost of winning it: a wonderful business. <bookmark mark='b'/> At the newest "
             "cohort's churn, it stays about four and a half years and returns about twice the cost. Still worth winning, "
             "but the growth the deck promises would cost far more to buy than the deck implies.",
             base=[hd, tag, rows.axis], steps=[rows[0], rows[1]])

    def lesson_(self):
        lesson(self, "Competitors and unit economics",
               [("map the niche: incumbents far larger, newcomers in the cloud", OLD),
                ("read the win-loss notes: where it wins, and where it does not", CHECK),
                ("rebuild the cost of a customer from the ledger", CASH),
                ("value a customer at the newest cohort's churn", FOUND)],
               "So: <bookmark mark='a'/> map the niche: here the incumbents are far larger and the newcomers are in the "
               "cloud. <bookmark mark='b'/> Read the win-loss notes for where the company wins and where it does not. "
               "<bookmark mark='c'/> Rebuild the cost of winning a customer from the ledger. <bookmark mark='d'/> And value "
               "a customer at the churn of the newest cohort, because that is who the future customers will be.")
