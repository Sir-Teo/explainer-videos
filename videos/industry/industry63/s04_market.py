from __future__ import annotations

from videos.industry.industry63.common import *  # noqa: F403


class Market(VoiceoverScene):
    def construct(self):
        card(self, 3, "The market", "How big is the market, really, and is it growing?",
             "Chapter three. The market. How big is it, really, and is it growing?", lit=("unit", "moat"))
        self.deck_tam()
        self.offices()
        self.bottom_up()
        self.share()
        self.growth()
        self.dsos()
        self.lesson_()

    def deck_tam(self):
        M = R["market"]
        c = stat_cards([(f"{M['all']['estab']:,}", "health offices of every kind (ambulatory care, 2022)", SELLER),
                        (f"${get('wk63.list'):.0f}k", "a year each, at the list price", SELLER),
                        (f"${M['deck']:.1f}bn", "the deck's 'addressable market'", SELLER)], y=0.4, size=34, span=12.4)
        src = source("US Census Bureau, Statistics of US Businesses 2022 (NAICS 621); the Works' deck", size=12)
        beat(self,
             "<bookmark mark='a'/> Start with the deck's market: every office in America that gives health care outside a "
             "hospital, what the Census Bureau calls ambulatory care, close to seven hundred thousand of them, from "
             "physicians to physiotherapists. <bookmark mark='b'/> Each is assumed to pay the full list price, "
             f"{get('wk63.list'):.0f} thousand dollars a year, <bookmark mark='c'/> for an addressable market, the most "
             f"the product could ever sell, of {M['deck']:.0f} billion dollars. On that market the company has about one "
             "per cent, and room to grow for ever.",
             base=[src], steps=list(c))

    def offices(self):
        M = R["market"]
        items = [("offices of physicians", M["physicians"]["estab"] / 1000, OLD, f"{M['physicians']['estab'] / 1000:,.0f}k"),
                 ("offices of other practitioners", M["other"]["estab"] / 1000, OLD, f"{M['other']['estab'] / 1000:,.0f}k"),
                 ("offices of dentists", M["dental"]["estab"] / 1000, CHECK, f"{M['dental']['estab'] / 1000:,.0f}k"),
                 ("everything else in ambulatory care", (M["all"]["estab"] - M["physicians"]["estab"] - M["other"]["estab"]
                                                         - M["dental"]["estab"]) / 1000, GREYED,
                  f"{(M['all']['estab'] - M['physicians']['estab'] - M['other']['estab'] - M['dental']['estab']) / 1000:,.0f}k")]
        rows = hbars(items, max_value=230, x0=0.4, top=1.4, row=0.8, length=5.4, size=17, bar_h=0.48)
        hd = tx("America's ambulatory health care establishments, 2022 (thousands)", 21, WHITE, bold=True).to_edge(UP, buff=0.6)
        src = source("US Census Bureau, Statistics of US Businesses 2022", size=12)
        beat(self,
             "<bookmark mark='a'/> But dental software is sold to dentists. Physicians' offices, therapists, laboratories "
             "and home-care agencies use different systems, sold by different companies, for different work. "
             f"<bookmark mark='b'/> The offices that could actually buy this product number {M['dental']['estab']:,}: about "
             f"a fifth of the deck's count.",
             base=[hd, src, rows.axis], steps=[VGroup(rows[0], rows[1], rows[3]), rows[2]])

    def bottom_up(self):
        M = R["market"]
        eq = VGroup(VGroup(tx(f"{M['dental']['estab']:,}", 34, CHECK, bold=True), tx("dental offices", 15, CHECK)).arrange(DOWN, buff=0.1),
                    tx("×", 34, WHITE),
                    VGroup(tx(f"${M['spend']:.0f}k", 34, NEW, bold=True), tx("a year on such software", 15, NEW)).arrange(DOWN, buff=0.1),
                    tx("=", 34, WHITE),
                    VGroup(tx(f"${M['bottom_up']:.2f}bn", 34, LIVE, bold=True), tx("the market", 15, LIVE)).arrange(DOWN, buff=0.1)
                    ).arrange(RIGHT, buff=0.45).move_to([0, 2.1, 0])
        rows = hbars([("the deck's market", M["deck"], OLD, f"${M['deck']:.1f}bn"),
                      ("bottom up", M["bottom_up"], LIVE, f"${M['bottom_up']:.2f}bn")],
                     max_value=M["deck"] * 1.05, x0=-2.2, top=0.5, row=0.62, length=7.4, size=16, bar_h=0.42)
        L, x0, yb = 9.6, -4.8, -1.75
        whole = Rectangle(width=L, height=0.42, stroke_width=0, fill_color=OLD, fill_opacity=0.35).move_to([x0 + L / 2, yb, 0])
        sliver = Rectangle(width=max(L * M["it_share"] / 100, 0.05), height=0.42, stroke_width=0, fill_color=LIVE,
                           fill_opacity=1).move_to([x0 + max(L * M["it_share"] / 100, 0.05) / 2, yb, 0])
        sliver.grow = LEFT
        wl = tx(f"America's dental offices took in ${M['dental']['receipts']:.0f}bn", 14, GREY_A).next_to(whole, UP, buff=0.12).align_to(whole, LEFT)
        sl = tx(f"{M['it_share']:.1f}%: practice software", 14, LIVE, bold=True).next_to(sliver, DOWN, buff=0.12).align_to(whole, LEFT)
        check = tx(f"cross-check: {M['it_share']:.1f}% of dentists' revenue of ${M['dental']['receipts']:.0f}bn", 16, OLD).move_to([0, -2.75, 0])
        tag = estimate_tag("our arithmetic; spending per office is an assumption with a range (wk63.spend)", size=12)
        beat(self,
             "<bookmark mark='a'/> So size it yourself, from the bottom up, as Part 7 did. Count the buyers: about "
             f"{M['dental']['estab'] / 1000:.0f} thousand dental offices. <bookmark mark='b'/> Multiply by what one really "
             f"spends a year on practice software, about {M['spend']:.0f} thousand dollars, an assumption with a range. "
             f"<bookmark mark='c'/> The market is about {M['bottom_up']:.1f} billion dollars, a tenth of the deck's. "
             "<bookmark mark='d'/> Then cross-check it from the top. That is about half of one per cent of everything "
             "America's dental offices took in, a plausible share for one piece of software. Two roads, one answer: that "
             "is when a market size starts to deserve belief.",
             base=[tag, rows.axis], steps=[eq[:2], eq[2:4], [eq[4], rows[0], rows[1]], [whole, wl, sliver, sl, check]])

    def share(self):
        M = R["market"]
        items = [("on the deck's market", M["deck_share"], SELLER, f"{M['deck_share']:.1f}%"),
                 ("on the real one", M["share"], FOUND, f"{M['share']:.0f}%")]
        rows = hbars(items, max_value=14, x0=0.4, top=0.9, row=1.0, length=5.0, size=19, bar_h=0.55)
        hd = tx("Cusp Software's share of its market, 2025", 21, WHITE, bold=True).to_edge(UP, buff=0.6)
        tag = estimate_tag("the Works; our arithmetic", size=12)
        beat(self,
             f"<bookmark mark='a'/> The difference matters. On the deck's market the company has {M['deck_share']:.1f} per "
             "cent and endless room. <bookmark mark='b'/> On the real one it already has about "
             f"{M['share']:.0f} per cent, against incumbents with far more. Growing from here means taking customers from "
             "them, which is slower and dearer than finding customers nobody serves.",
             base=[hd, tag, rows.axis], steps=[rows[0], rows[1]])

    def growth(self):
        M = R["market"]
        rv = M["revenue"]
        ser = {"revenue of America's dental offices": ({float(y): v for y, v in rv.items()}, CHECK)}
        ch = line_chart(ser, x=(1998, 2022), y=(0, 180), xticks=[1998, 2002, 2006, 2010, 2014, 2018, 2022],
                        yticks=[0, 60, 120, 180], xfmt=lambda v: f"{int(v)}", yfmt=lambda v: f"{v:.0f}", ylabel="$bn a year",
                        width=8.2, height=4.0, center=(-1.0, -0.4))
        src = source("US Census Bureau, Services Annual Survey, via FRED (REVEF6212ALLEST)", size=12)
        beat(self,
             f"<bookmark mark='a'/> Is the market growing? Dentists' revenue roughly tripled between {min(rv)} and "
             f"{max(rv)}, about {M['growth']:.0f} per cent a year over the last decade, with a dip in 2020. A steady market, growing with the economy and with prices. Not one that "
             "will lift a software company by itself.",
             base=[ch.frame, src], steps=[VGroup(ch.lines["revenue of America's dental offices"])])

    def dsos(self):
        M = R["market"]
        c = stat_cards([(f"{M['dso']['firms']}", "dental firms with 500 or more employees", FOUND),
                        (f"{M['dso']['estab']:,}", f"offices they own: {M['dso_estab']:.0f}% of all", FOUND),
                        (f"{M['dso_share']:.0f}%", "of dentists' revenue", FOUND)], y=0.4, size=34, span=12.4)
        src = source("US Census Bureau, Statistics of US Businesses 2022 (NAICS 621210, by enterprise size)", size=12)
        beat(self,
             "<bookmark mark='a'/> One more thing the Census tables show. Most dental firms are small: one or two offices. "
             f"But {M['dso']['firms']} firms have five hundred or more employees. <bookmark mark='b'/> Between them they own "
             "about one dental office in seventeen, <bookmark mark='c'/> and take about a tenth of dentists' revenue. These are the dental service organizations, the kind of customer that is now a fifth of "
             "this company's revenue: large, growing, and able to bargain or to build their own systems.",
             base=[src], steps=list(c))

    def lesson_(self):
        M = R["market"]
        lesson(self, "The market",
               [("the deck counted every health office; the buyers are dentists", SELLER),
                (f"bottom up: about ${M['bottom_up']:.1f}bn, a tenth of the deck's", CHECK),
                (f"the company already has about {M['share']:.0f}% of it", FOUND),
                ("the growth must come from rivals, and from big buyers", NEW)],
               "<bookmark mark='a'/> The deck's market counted every health office; the buyers are dentists. "
               f"<bookmark mark='b'/> Sized from the bottom up, the market is about {M['bottom_up']:.1f} billion dollars, a "
               f"tenth of the deck's. <bookmark mark='c'/> The company already has about {M['share']:.0f} per cent of it. "
               "<bookmark mark='d'/> So its growth must come from rivals' customers, and from a few large buyers.")
