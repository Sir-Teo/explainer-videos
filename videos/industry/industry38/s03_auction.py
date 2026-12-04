from __future__ import annotations

from videos.industry.industry38.common import *  # noqa: F403


class Auction(VoiceoverScene):
    def construct(self):
        card(self, 2, "The auction", "How is an ad slot priced, and why does the highest bidder not always win?",
             "Chapter two. The auction. Every ad on a search page or a feed is placed by an auction, and its rules decide who "
             "wins and what they pay.", lit=("unit", "moat"))
        self.bids()
        self.rank()
        self.prices()
        self.competition()
        self.reserve()
        self.google()

    def _table(self):
        E = R["auction"]["example"]
        rows = [["advertiser", "bid per click", "quality", "bid x quality"]]
        for i, n in enumerate(E["names"]):
            rows.append([n, f"${E['bid'][i]:.2f}", f"{E['quality'][i]:.1f}", f"{E['score'][i]:.2f}"])
        return table(rows, col_x=[-5.4, -2.8, -0.4, 1.8], top=2.0, row_h=0.62, size=18)

    def bids(self):
        t = self._table()
        hd = tx("Five advertisers, one search page", 22, WHITE, bold=True).to_edge(UP, buff=0.4)
        tag = estimate_tag("this series' illustration", size=12)
        cols = VGroup(*[VGroup(*[t[i][j] for i in range(len(t))]) for j in range(4)])
        beat(self,
             "Five advertisers want the same search page. <bookmark mark='a'/> Each bids what a click is worth to it. "
             "<bookmark mark='b'/> The search engine also scores each ad's quality: how likely people are to click it, from "
             "its history and its relevance. <bookmark mark='c'/> And it ranks the ads not by bid alone but by bid times "
             "quality: the money it expects from showing each one.",
             base=[hd, tag, VGroup(t[0][0], *[t[i][0] for i in range(1, len(t))])], steps=[VGroup(t[0][1], cols[1][1:]), VGroup(t[0][2], cols[2][1:]),
                                                                                          VGroup(t[0][3], cols[3][1:])])

    def rank(self):
        E = R["auction"]["example"]
        order = sorted(range(5), key=lambda i: -E["score"][i])
        bars = VGroup()
        for k, i in enumerate(order):
            won = i in E["wins"]
            col = BID if won else GREY_B
            b = Rectangle(width=2.2 * E["score"][i], height=0.5, stroke_width=0, fill_color=col, fill_opacity=0.85)
            b.move_to([-3.0 + b.width / 2, 1.6 - 0.8 * k, 0])
            lab = tx(E["names"][i], 20, col, bold=True).next_to(b, LEFT, buff=0.2)
            val = tx(f"{E['score'][i]:.2f}" + (f"  slot {E['wins'].index(i) + 1}" if won else "  no slot"), 16, col, bold=True).next_to(b, RIGHT, buff=0.15)
            bars.add(VGroup(lab, b, val))
        hd = tx("Ranked by bid x quality: three slots", 22, WHITE, bold=True).to_edge(UP, buff=0.4)
        note = tx("B bid the most, $3.00, but its ad is clicked least: it comes third", 18, STOCK, bold=True).to_edge(DOWN, buff=0.7)
        tag = estimate_tag("this series' illustration", size=12)
        beat(self,
             f"Rank them. <bookmark mark='a'/> A comes first, with {E['score'][0]:.2f}. <bookmark mark='b'/> D second. "
             "<bookmark mark='c'/> B third. <bookmark mark='d'/> C and E get nothing. <bookmark mark='e'/> B bid the most, "
             "three dollars a click, but its ad is so rarely clicked that the engine expects less money from it. A good ad "
             "can beat a big budget, which keeps the page useful, and a useful page keeps people searching.",
             base=[hd, tag], steps=[bars[0], bars[1], bars[2], VGroup(bars[3], bars[4]), note])

    def prices(self):
        E = R["auction"]["example"]
        w = E["wins"]
        nxt = [E["score"][w[1]], E["score"][w[2]], sorted(E["score"], reverse=True)[3]]
        lines = VGroup(*[tx(f"{E['names'][i]} pays {nxt[k]:.2f} / {E['quality'][i]:.1f} = ${E['price'][k]:.2f} a click (it bid ${E['bid'][i]:.2f})",
                            20, BID, bold=True) for k, i in enumerate(w)]).arrange(DOWN, aligned_edge=LEFT, buff=0.4).move_to([0, 0.2, 0])
        rule = tx("price = the next ad's score, divided by your quality: the least you could have bid to keep your place", 18, WHITE).to_edge(UP, buff=0.8)
        tag = estimate_tag("the generalized second price, as described in the search engines' help pages and the economics literature", size=12)
        beat(self,
             "And the price? <bookmark mark='a'/> Not the bid. Each winner pays the least it could have bid and still kept "
             f"its place: the next ad's score divided by its own quality. <bookmark mark='b'/> A pays {E['price'][0]:.2f} dollars "
             f"a click, though it bid {E['bid'][0]:.2f}. <bookmark mark='c'/> D pays {E['price'][1]:.2f}. "
             f"<bookmark mark='d'/> B pays {E['price'][2]:.2f}, the most, for the lowest slot, because its ad is weak. This rule, "
             "the generalized second price, means bidders need not guess what others will bid; they can bid near what a "
             "click is worth to them.",
             base=[tag], steps=[rule, lines[0], lines[1], lines[2]])

    def competition(self):
        Cc = R["auction"]["competition"]
        items = [(f"{n} advertisers", 1000 * v, PROFIT, f"${1000 * v:.0f} per 1,000 pages") for n, v in Cc.items()]
        rows = hbars(items, max_value=200, x0=0.0, top=1.4, row=0.95, length=5.0, size=17, bar_h=0.55)
        hd = tx("What a page with three slots earns, by the number of bidders", 21, WHITE, bold=True).to_edge(UP, buff=0.7)
        tag = estimate_tag("the Works", size=12)
        ns = list(Cc)
        beat(self,
             "What makes the prices high is competition. <bookmark mark='a'/> With only two advertisers for a page, a thousand "
             f"pages earn {1000 * Cc[ns[0]]:.0f} dollars in the Works. <bookmark mark='b'/> Four, {1000 * Cc[ns[1]]:.0f}. "
             f"<bookmark mark='c'/> Ten, {1000 * Cc[ns[2]]:.0f}. <bookmark mark='d'/> Twenty, {1000 * Cc[ns[3]]:.0f}. That is one "
             "reason the platforms court millions of small advertisers with self-service tools, pages where anyone with a "
             "card can buy an ad in minutes: every extra bidder raises the price for all the others.",
             base=[rows.axis, hd, tag], steps=list(rows))

    def reserve(self):
        Rv = R["auction"]["reserve"]
        items = [("no reserve" if r_ == 0 else f"reserve ${r_:.2f} a click", 1000 * v["revenue"], STOCK if r_ == 0.6 else PROFIT,
                  f"${1000 * v['revenue']:.1f}; {100 * v['empty']:.0f}% of slots empty") for r_, v in Rv.items()]
        rows = hbars(items, max_value=50, x0=0.4, top=1.6, row=0.85, length=4.0, size=16, bar_h=0.5)
        hd = tx("A thin market: three advertisers, two slots; revenue per 1,000 pages", 21, WHITE, bold=True).to_edge(UP, buff=0.6)
        tag = estimate_tag("the Works", size=12)
        rs = list(Rv)
        beat(self,
             "When bidders are few, the seller can set a reserve: a lowest price per click. Take a page that only three "
             f"advertisers want. <bookmark mark='a'/> With no reserve, a thousand pages earn {1000 * Rv[0.0]['revenue']:.1f} "
             f"dollars. <bookmark mark='b'/> A reserve of thirty cents a click adds a little, {1000 * Rv[0.3]['revenue']:.1f}. "
             f"<bookmark mark='c'/> Sixty cents lifts it to "
             f"{1000 * Rv[0.6]['revenue']:.1f}, though {100 * Rv[0.6]['empty']:.0f} per cent of slots go unsold. "
             f"<bookmark mark='d'/> At ninety cents revenue starts to fall, to {1000 * Rv[0.9]['revenue']:.1f}. <bookmark mark='e'/> "
             f"Set it at a dollar fifty and revenue falls to "
             f"{1000 * Rv[1.5]['revenue']:.1f}, with most slots empty. A reserve only pays where competition is thin.",
             base=[rows.axis, hd, tag], steps=[rows[0], rows[1], rows[2], rows[3], rows[4]])

    def google(self):
        A = R["auction"]
        c = stat_cards([(f"+{A['clicks']}%", "paid clicks on Google Search, 2025", GOOG),
                        (f"+{A['cpc']}%", "average cost per click", BID)], y=0.4, size=44, span=10)
        src = source("Alphabet, Form 10-K for 2025", size=12)
        beat(self,
             "The real auctions report only averages. <bookmark mark='a'/> In 2025 Google sold six per cent more clicks on its "
             "search pages than the year before, <bookmark mark='b'/> at an average price seven per cent higher. More searches with "
             "ads, and more competition for each, compound.",
             base=[src], steps=list(c))
