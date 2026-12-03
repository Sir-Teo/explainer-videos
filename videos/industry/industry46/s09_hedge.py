from __future__ import annotations

from videos.industry.industry46.common import *  # noqa: F403


class Hedge(VoiceoverScene):
    def construct(self):
        card(self, 7, "Hedge funds and alternatives", "What does 'two and twenty' cost, and who still pays it?",
             "Chapter seven. Hedge funds and the other alternatives: the dear end of the business.", lit=("unit", "dollar"))
        self.what()
        self.two_twenty()
        self.take()
        self.layers()
        self.formpf()
        self.leverage()
        self.alts()
        self.lesson()

    def what(self):
        g = bullets(["a private fund, for institutions and the wealthy", "it can bet on falls as well as rises (short selling)",
                     "it can borrow to enlarge its bets", "it can trade almost anything", "it charges a fee on assets and a share of the gains"],
                    size=19, head="A hedge fund", head_color=HEDGE).move_to([0.6, 0.0, 0])
        tag = estimate_tag("this series' description", size=12)
        beat(self,
             "<bookmark mark='a'/> A hedge fund is a private fund, sold only to institutions and the wealthy, and so lightly "
             "regulated. <bookmark mark='b'/> It can bet on prices falling as well as rising, <bookmark mark='c'/> borrow to "
             "make its bets bigger, <bookmark mark='d'/> and trade almost anything. <bookmark mark='e'/> And it is paid twice: "
             "a fee on the assets, and a share of the gains.",
             base=[tag], steps=list(g))

    def two_twenty(self):
        H = R["hedge"]
        g = H["gross"]
        steps = [("the fund earns", 100 * g, MARKET, "total"), ("2% of assets", -2.0, OUT, "delta"),
                 ("20% of the gain", -100 * (g - 0.02) * 0.2, HEDGE, "delta"), ("the investor keeps", 100 * H["net"], IN, "total")]
        wf = waterfall(steps, lo=0, hi=9, width=9.0, height=3.8, base_y=-2.2, size=17, fmt=lambda v: f"{v:.1f}%")
        hd = tx("'Two and twenty' on a year in which the fund earns 8%", 22, WHITE, bold=True).to_edge(UP, buff=0.6)
        tag = estimate_tag("this series' arithmetic (no hurdle, no high-water mark)", size=12)
        beat(self,
             "The classic price is two and twenty. <bookmark mark='a'/> Say the fund earns eight per cent in a year, before fees. "
             "<bookmark mark='b'/> Two per cent of the assets goes to the manager as a management fee. <bookmark mark='c'/> Then "
             "twenty per cent of the remaining six per cent of gain goes as a performance fee: another 1.2. "
             f"<bookmark mark='d'/> The investor keeps {100 * H['net']:.1f} per cent.",
             base=[hd, tag], steps=list(wf))

    def take(self):
        H = R["hedge"]
        items = [(f"a {int(100 * g)}% year", v, HEDGE, f"{v:.0f}% of it") for g, v in H["take"].items()]
        rows = hbars(items, max_value=70, x0=0.2, top=1.3, row=0.95, length=5.6, size=18, bar_h=0.5)
        hd = tx("How much of the fund's gross return goes in fees, at two and twenty", 22, WHITE, bold=True).to_edge(UP, buff=0.7)
        tag = estimate_tag("this series' arithmetic", size=12)
        beat(self,
             "<bookmark mark='a'/> Because the two per cent is charged whatever happens, the fees take more of a poor year. In a "
             f"four per cent year they take {H['take'][0.04]:.0f} per cent of what the fund earned; <bookmark mark='b'/> in an "
             f"eight per cent year, {H['take'][0.08]:.0f}; <bookmark mark='c'/> in a twelve per cent year, "
             f"{H['take'][0.12]:.0f}. The manager shares the good years and is paid through the bad.",
             base=[rows.axis, hd, tag], steps=list(rows))

    def layers(self):
        H = R["hedge"]
        a = VGroup(RoundedRectangle(width=3.2, height=1.0, corner_radius=0.1, stroke_color=HEDGE, stroke_width=3, fill_opacity=0.1, fill_color=HEDGE),
                   tx("hedge funds: 2 and 20", 17, HEDGE, bold=True)).move_to([-4.6, 0.8, 0])
        a[1].move_to(a[0])
        b = VGroup(RoundedRectangle(width=3.2, height=1.0, corner_radius=0.1, stroke_color=WEALTH, stroke_width=3, fill_opacity=0.1, fill_color=WEALTH),
                   tx("a fund of funds: 1 and 10", 17, WEALTH, bold=True)).move_to([-0.3, 0.8, 0])
        b[1].move_to(b[0])
        c_ = VGroup(draw.person(0.9, color=GREY_A), tx("the investor", 15, GREY_A)).arrange(DOWN, buff=0.08).move_to([3.6, 0.8, 0])
        ar = VGroup(Arrow(a.get_right(), b.get_left(), buff=0.1, color=GREY_B), Arrow(b.get_right(), c_.get_left(), buff=0.1, color=GREY_B))
        res = stat_cards([(f"{100 * H['gross']:.1f}%", "earned by the hedge funds", MARKET), (f"{100 * H['net']:.1f}%", "after their fees", HEDGE),
                          (f"{100 * H['fof']:.1f}%", "after the second layer", OUT)], y=-1.4, size=34, span=10)
        tag = estimate_tag("this series' arithmetic: illustrative fee layers", size=12)
        beat(self,
             "<bookmark mark='a'/> Many investors do not pick hedge funds themselves. <bookmark mark='b'/> They buy a fund of "
             "funds, which picks them, and charges its own fee on top: say one per cent and ten per cent of gains. "
             f"<bookmark mark='c'/> Then eight per cent earned becomes {100 * H['net']:.1f} after the first layer and "
             f"{100 * H['fof']:.1f} after the second: <bookmark mark='d'/> less than half of what the money earned. Remember "
             "that structure; chapter ten scores a famous bet against it.",
             base=[tag], steps=[a, VGroup(b, ar[0]), VGroup(c_, ar[1], res[0], res[1]), res[2]])

    def formpf(self):
        H = R["hedge"]
        c = stat_cards([(f"{H['n']:,}", "hedge funds reporting", HEDGE), (tn(H["nav"], 2), "their investors' money (net assets)", HEDGE),
                        (tn(H["gav"], 1), "what they hold (gross assets)", OUT)], y=0.4, size=40, span=12)
        hd = tx("Hedge funds advised by SEC-registered advisers, third quarter of 2025", 21, WHITE, bold=True).to_edge(UP, buff=0.8)
        src = source("SEC Division of Investment Management, Private Funds Statistics, 2025 Q3 (from Form PF)", size=12)
        beat(self,
             "How big is the business? Hedge funds publish little, but larger American advisers must report to the SEC on a "
             "confidential form, Form PF, and the SEC publishes the totals. <bookmark mark='a'/> In the third quarter of 2025 "
             f"there were {H['n']:,} hedge funds in its count. <bookmark mark='b'/> Their investors' money came to "
             f"{H['nav']:.1f} trillion dollars. <bookmark mark='c'/> What they held came to {H['gav']:.1f} trillion.",
             base=[hd, src], steps=list(c))

    def leverage(self):
        H = R["hedge"]
        nav = Rectangle(width=2.0, height=1.6, stroke_width=0, fill_color=HEDGE, fill_opacity=0.9).move_to([-3.4, -1.0, 0])
        gav = Rectangle(width=2.0, height=1.6 * H["lev"], stroke_width=0, fill_color=OUT, fill_opacity=0.7).align_to(nav, DOWN).move_to([0.2, 0, 0], coor_mask=[1, 0, 0])
        l1 = tx("$1 of investors' money", 16, HEDGE, bold=True).next_to(nav, DOWN, buff=0.2)
        l2 = tx(f"${H['lev']:.1f} of positions", 16, OUT, bold=True).next_to(gav, DOWN, buff=0.2)
        note = bullets(["borrowing from banks and brokers", "derivatives that need little cash up front", "short positions alongside long ones"],
                       size=16, head="how a fund holds more than it has", head_color=GREY_A).move_to([4.2, 0.2, 0])
        src = source("SEC, Private Funds Statistics, 2025 Q3; the ratio is this series' calculation", size=12)
        beat(self,
             f"<bookmark mark='a'/> Divide one by the other: <bookmark mark='b'/> for each dollar of their investors' money, "
             f"hedge funds held about {H['lev']:.1f} dollars of assets. <bookmark mark='c'/> They borrow, they use derivatives "
             "that need little cash down, and they sell short. In this series' reading, that is why the regulators collect these "
             "numbers: when borrowed bets go wrong together, the lenders lose too.",
             base=[src], steps=[VGroup(nav, l1), VGroup(gav, l2), note])

    def alts(self):
        H = R["hedge"]
        c = stat_cards([(f"{H['alts']['aum']}% / {H['alts']['fees']}%", "alternatives: BlackRock's assets / its base fees", HEDGE),
                        (bn(H["pm_fees"], 2), "its private markets fees, 2025", HEDGE),
                        (bn(H["perf"], 2), "its performance fees, 2025", FEE)], y=0.9, size=36, span=12.4)
        names = tx("private hedge fund firms such as Bridgewater, Citadel and Millennium publish no accounts: only regulators' totals", 15,
                   GREY_A).move_to([0, -1.0, 0])
        pe = tx(f"and {H['pe_n']:,} private equity funds reported on Form PF: Part 47", 18, STOCK, bold=True).to_edge(DOWN, buff=1.1)
        src = source("BlackRock, Form 10-K for 2025; SEC, Private Funds Statistics, 2025 Q3", size=12)
        beat(self,
             "The big public managers want this business. <bookmark mark='a'/> At BlackRock, alternatives were three per cent "
             "of long-term assets and seventeen per cent of base fees, <bookmark mark='b'/> private markets alone "
             f"{H['pm_fees']:.2f} billion dollars of fees, <bookmark mark='c'/> and performance fees another {H['perf']:.2f} "
             "billion. <bookmark mark='d'/> The best-known hedge fund firms, Bridgewater, Citadel, Millennium, are private, and "
             f"show up only in the regulators' totals. <bookmark mark='e'/> And there are {H['pe_n']:,} private equity funds in "
             "the same count: the subject of Part 47.",
             base=[src], steps=list(c) + [names, pe])

    def lesson(self):
        lines = [("hedge funds charge on assets and on gains: two and twenty", HEDGE),
                 ("the fixed fee takes most of a poor year's return", OUT),
                 ("layers of fees compound: a fund of funds halves the return", WEALTH),
                 ("alternatives are a small share of assets and a large share of fees", FEE)]
        g = VGroup(*[tx(t, 20, c, bold=True) for t, c in lines]).arrange(DOWN, aligned_edge=LEFT, buff=0.42).move_to([0, -0.1, 0])
        tag = estimate_tag("this series' reading", size=12)
        beat(self,
             "So: <bookmark mark='a'/> hedge funds charge on assets and on gains. <bookmark mark='b'/> The fixed fee takes most of "
             "a poor year's return. <bookmark mark='c'/> Layers of fees compound, and a fund of funds can halve what the money "
             "earned. <bookmark mark='d'/> And alternatives are a small share of the industry's assets and a large share of its "
             "fees.",
             base=[head("Hedge funds and alternatives"), tag], steps=list(g))
