from __future__ import annotations

from videos.industry.industry47.common import *  # noqa: F403
from explainer.industry.works.buyout import irr


class Returns(VoiceoverScene):
    def construct(self):
        card(self, 5, "Measuring returns", "How good are buyout funds, after fees, and how would you know?",
             "Chapter five. Measuring returns: two yardsticks, fifty years of one firm's funds, and the vintage problem.",
             lit=("unit", "change"))
        self.yardsticks()
        self.legacy()
        self.big_fund()
        self.bcp()
        self.modern()
        self.exits()
        self.lesson()

    def yardsticks(self):
        quick = irr([-100, 0, 0, 200])
        slow = irr([-100] + [0] * 7 + [200])
        g = VGroup(VGroup(tx("the multiple: money back over money in", 20, STOCK, bold=True), tx("2.0x is 2.0x, whenever it comes", 16, GREY_A)).arrange(DOWN, aligned_edge=LEFT, buff=0.06),
                   VGroup(tx("the internal rate of return (IRR): the yearly rate", 20, LP, bold=True),
                          tx(f"2.0x in three years is {100 * quick:.0f}% a year; in eight years, {100 * slow:.0f}%", 16, GREY_A)).arrange(DOWN, aligned_edge=LEFT, buff=0.06),
                   VGroup(tx("why IRRs can flatter", 20, OUT, bold=True),
                          tx("an early sale lifts the rate; so does borrowing before calling investors' money", 16, GREY_A)).arrange(DOWN, aligned_edge=LEFT, buff=0.06)
                   ).arrange(DOWN, aligned_edge=LEFT, buff=0.45).move_to([0.2, 0.0, 0])
        tag = estimate_tag("this series' explanation and arithmetic", size=12)
        beat(self,
             "Two yardsticks. <bookmark mark='a'/> The multiple: money back over money in. Two times is two times, whenever it "
             f"arrives. <bookmark mark='b'/> The internal rate of return is the yearly rate: two times in three years is about "
             f"{100 * quick:.0f} per cent a year; in eight years, about {100 * slow:.0f}. <bookmark mark='c'/> Managers like the "
             "rate, and it can be flattered: an early sale lifts it, and so does a fund that borrows for a while before calling "
             "its investors' money, so the money is out for a shorter time.",
             base=[tag], steps=list(g))

    def legacy(self):
        L_ = R["returns"]["legacy"]
        items = [(f"{k.replace(' Fund', '')} fund, ${v['commit']:,}m", v["moic"], LP if k != "1987 Fund" else OUT,
                  f"{v['moic']:.1f}x, {v['net']:.1f}% net") for k, v in L_.items()]
        rows = hbars(items, max_value=18, x0=-0.6, top=2.3, row=0.6, length=5.6, size=15, bar_h=0.36)
        hd = tx("KKR's first eight funds: multiple of money and net IRR", 22, WHITE, bold=True).to_edge(UP, buff=0.4)
        src = source("KKR & Co., Form 10-K for 2025 (private equity fund performance; gross multiples, net IRRs)", size=12)
        f = L_
        beat(self,
             "KKR publishes the record of every fund it has run since 1976. <bookmark mark='a'/> The early ones were small and "
             f"extraordinary: the 1976 fund returned {f['1976 Fund']['moic']:.1f} times its money, the 1986 fund "
             f"{f['1986 Fund']['moic']:.1f} times. <bookmark mark='b'/> Then came the 1987 fund, nine times larger than its "
             f"predecessor at {f['1987 Fund']['commit']:,} million dollars, the fund of the years in which KKR bought RJR Nabisco. "
             f"It returned {f['1987 Fund']['moic']:.1f} times, {f['1987 Fund']['net']:.1f} per cent a year after fees. "
             "<bookmark mark='c'/> The funds of the nineties made a little over two times.",
             base=[rows.axis, hd, src], steps=[rows[:5], rows[5:6], rows[6:]])

    def big_fund(self):
        L_ = R["returns"]["legacy"]
        pts = VGroup()
        ax = viz.plot_axes([0, 6500], [0, 45], x_length=8.0, y_length=4.2, xticks=[0, 2000, 4000, 6000], yticks=[0, 10, 20, 30, 40],
                           xfmt=lambda v: f"${v / 1000:.0f}bn" if v else "0", yfmt=lambda v: f"{v:.0f}%", xlabel="the fund's size",
                           ylabel="net IRR", size=13).move_to([-0.8, -0.4, 0])
        for k, v in L_.items():
            d = Dot(ax.ax.c2p(v["commit"], v["net"]), radius=0.09, color=OUT if k == "1987 Fund" else LP)
            t = tx(k.replace(" Fund", ""), 13, GREY_A).next_to(d, UP if v["net"] < 38 else DOWN, buff=0.08)
            pts.add(VGroup(d, t))
        note = tx("in this series' reading: more money chased bigger, dearer companies", 17, STOCK, bold=True).to_edge(DOWN, buff=0.75)
        src = source("KKR & Co., Form 10-K for 2025", size=12)
        beat(self,
             "<bookmark mark='a'/> Plot the same funds by size. The small early funds earned twenty-five to forty per cent a "
             "year. <bookmark mark='b'/> The big one earned nine. In this series' reading, that is the industry's first lesson "
             "about itself: success brings more money, more money must buy bigger and dearer companies, and returns fall.",
             base=[ax, src], steps=[pts, note])

    def bcp(self):
        B = R["returns"]["bcp"]
        items = [(k, v["net"], (IN if v["net"] >= 15 else (OUT if v["net"] < 10 else STOCK)), f"{v['net']}% net, {v['moic']}x") for k, v in B.items()]
        rows = hbars(items, max_value=40, x0=-0.8, top=2.3, row=0.6, length=5.6, size=15, bar_h=0.36)
        hd = tx("Blackstone Capital Partners: net IRR by fund (investment period start)", 21, WHITE, bold=True).to_edge(UP, buff=0.4)
        src = source("Blackstone, Form 10-K for 2025 (multiple of invested capital before fees; IRR after fees and carry)", size=12)
        beat(self,
             "Blackstone publishes the same kind of record. <bookmark mark='a'/> Its fourth fund, investing from 2002 to 2005, "
             f"earned {B['BCP IV (2002)']['net']} per cent a year after fees. <bookmark mark='b'/> Its fifth, three times as large "
             f"and investing from the end of 2005 into the financial crisis, earned {B['BCP V (2005)']['net']}. "
             "<bookmark mark='c'/> The funds since have earned eleven to twelve per cent. Same firm, same people, a different "
             "year: the industry calls it the vintage, and it matters as much as the manager.",
             base=[rows.axis, hd, src], steps=[rows[:4], rows[4:5], rows[5:]])

    def modern(self):
        K = R["returns"]["kkr"]
        names = ["Millennium Fund", "European Fund II", "2006 Fund", "Asian Fund", "European Fund III", "North America Fund XI", "Asian Fund II",
                 "Americas Fund XII", "North America Fund XIII"]
        items = [(f"{n} ({K[n]['year']})", K[n]["net"], IN if K[n]["net"] >= 15 else (OUT if K[n]["net"] < 5 else STOCK), f"{K[n]['net']:.1f}% net") for n in names]
        rows = hbars(items, max_value=25, x0=0.6, top=2.3, row=0.55, length=5.0, size=15, bar_h=0.34)
        gaps = [R["returns"]["gap"][n] for n in names]
        hd = tx("KKR's funds since 2002: net IRR, inception to 2025", 22, WHITE, bold=True).to_edge(UP, buff=0.4)
        note = tx(f"gross minus net: between {min(gaps):.1f} and {max(gaps):.1f} points a year, fees and carry", 16, GREY_A).to_edge(DOWN, buff=0.75)
        src = source("KKR & Co., Form 10-K for 2025", size=12)
        beat(self,
             f"<bookmark mark='a'/> KKR's funds since 2002 tell the same story. The Millennium fund, investing after the dot-com "
             f"crash, earned {K['Millennium Fund']['net']:.1f} per cent a year; <bookmark mark='b'/> the 2006 fund, the largest, "
             f"bought at the peak, {K['2006 Fund']['net']:.1f}; an Asian fund of 2013 lost money. <bookmark mark='c'/> The "
             f"Americas fund of 2017 is at {K['Americas Fund XII']['net']:.1f} per cent, with much still unsold. And in every fund, "
             "fees and carry take several points a year between what the deals make and what the investors keep.",
             base=[rows.axis, hd, src], steps=[rows[:2], rows[2:7], VGroup(rows[7:], note)])

    def exits(self):
        X = R["returns"]["bx_flows"]
        items = [("new money committed", X["inflows"], LP, bn(X["inflows"], 1)), ("gains in value", X["market"], EQUITY, bn(X["market"], 1)),
                 ("realized: sold and paid out", X["real"], STOCK, bn(X["real"], 1))]
        rows = hbars(items, max_value=75, x0=0.0, top=1.4, row=0.9, length=5.6, size=18, bar_h=0.5)
        hd = tx("Blackstone's private equity business, 2025", 22, WHITE, bold=True).to_edge(UP, buff=0.7)
        note = tx(f"waiting to be invested in its buyout funds at the year's end: {bn(X['dry'], 1)}", 17, GREY_A).to_edge(DOWN, buff=1.0)
        src = source("Blackstone, Form 10-K for 2025 (Private Equity segment; corporate private equity funds' available capital)", size=12)
        beat(self,
             "Finally, the exits. A fund only pays its investors when it sells. <bookmark mark='a'/> In 2025 Blackstone's private "
             f"equity business took in {X['inflows']:.0f} billion dollars of new commitments, <bookmark mark='b'/> its holdings "
             f"rose {X['market']:.0f} billion in value, <bookmark mark='c'/> and it sold and paid out {X['real']:.0f} billion. "
             f"<bookmark mark='d'/> Its buyout funds still had {X['dry']:.0f} billion waiting to be invested. In this series' "
             "reading, when sales slow, as they did after rates rose in 2022, investors get less back and have less to commit "
             "to the next fund.",
             base=[rows.axis, hd, src], steps=list(rows) + [note])

    def lesson(self):
        lines = [("judge a fund by its multiple and its IRR, after fees", STOCK),
                 ("bigger funds and dearer years earn less", OUT),
                 ("the vintage matters as much as the manager", LP),
                 ("investors are paid only when the funds sell", EQUITY)]
        g = VGroup(*[tx(t, 20, c, bold=True) for t, c in lines]).arrange(DOWN, aligned_edge=LEFT, buff=0.42).move_to([0, -0.1, 0])
        tag = estimate_tag("this series' reading", size=12)
        beat(self,
             "So: <bookmark mark='a'/> judge a fund by its multiple and its rate of return, after fees. <bookmark mark='b'/> Bigger "
             "funds and dearer years earn less. <bookmark mark='c'/> The vintage matters as much as the manager. "
             "<bookmark mark='d'/> And investors are paid only when the funds sell.",
             base=[head("Measuring returns"), tag], steps=list(g))
