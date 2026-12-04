from __future__ import annotations

from videos.industry.industry43.common import *  # noqa: F403


class Rates(VoiceoverScene):
    def construct(self):
        card(self, 8, "Rates: the bonds that lost their value", "How can a bank lose money on the safest bonds in the world?",
             "Chapter eight. Rates. How a bank can lose money on bonds that will certainly be repaid.", lit=("change",))
        self.bond()
        self.prices()
        self.yields()
        self.svb()
        self.hidden()
        self.lesson()

    def bond(self):
        Ra = R["rates"]
        cpn = 100 * Ra["coupon"]
        paper = VGroup(RoundedRectangle(corner_radius=0.1, width=4.2, height=2.1, stroke_color=BOND, stroke_width=2, fill_color="#1A1F2B", fill_opacity=1),
                       tx("TEN-YEAR BOND", 18, BOND, bold=True), tx(f"pays ${cpn:g} a year for ten years", 15, WHITE),
                       tx("then $100 back", 15, WHITE)).move_to([-3.4, 0.3, 0])
        paper[1].move_to(paper[0].get_top() + DOWN * 0.5)
        paper[2].next_to(paper[1], DOWN, buff=0.35)
        paper[3].next_to(paper[2], DOWN, buff=0.15)
        new = VGroup(tx("a new bond, issued when rates are 4.5%", 17, RATE, bold=True), tx("pays $4.50 a year", 17, RATE)
                     ).arrange(DOWN, aligned_edge=LEFT, buff=0.12).move_to([3.0, 1.0, 0])
        q = tx("who would pay $100 for the old one?", 19, LOSS, bold=True).move_to([3.0, -0.8, 0])
        tag = estimate_tag(f"an illustration: a {cpn:g}% coupon, as on bonds bought when rates were low", size=12)
        beat(self,
             f"<bookmark mark='a'/> Here is a ten-year government bond, bought for a hundred dollars when rates were low. It pays "
             f"{cpn:g} dollars a year, and the hundred back at the end. It will certainly be repaid. <bookmark mark='b'/> Now "
             "rates rise, and new bonds pay four and a half dollars a year. <bookmark mark='c'/> Nobody will pay a hundred dollars "
             "for the old one any more.",
             base=[tag], steps=[paper, new, q])

    def prices(self):
        Ra = R["rates"]
        items = [(f"{y:g}%", v, (EQUITY if y == 1.5 else LOSS), f"${v:.0f}") for y, v in Ra["prices"].items()]
        bars = vbars(items, base_y=-2.0, height=3.6, width=1.1, gap=0.6, size=17, max_value=110)
        bars.move_to([0, -0.4, 0])
        hd = tx("What the old bond is worth, by the interest rate on new bonds", 22, WHITE, bold=True).to_edge(UP, buff=0.7)
        tag = estimate_tag(f"this series' calculation: the bond's payments discounted at each rate; its duration is {Ra['loss']['duration']:.1f} years", size=12)
        beat(self,
             "<bookmark mark='a'/> Its price falls until its small payments give a buyer the going rate. "
             f"<bookmark mark='b'/> At four and a half per cent it is worth about {Ra['prices'][4.5]:.0f} dollars: a loss of "
             f"{100 - Ra['prices'][4.5]:.0f} per cent on the safest asset there is. A rule of thumb: a bond's price falls by "
             "about its duration, roughly the average wait in years for its payments, times the rise in rates. The longer the "
             "bond, the larger the loss.",
             base=[hd, tag], steps=[VGroup(*bars[:1]), VGroup(*bars[1:])])

    def yields(self):
        Ra = R["rates"]
        g = {k: v for k, v in Ra["gs10"].items()}
        ch = line_chart({"ten-year Treasury yield": (g, RATE)}, x=(2019, 2027), y=(0, 5.5), xticks=list(range(2019, 2027)),
                        yticks=[0, 1, 2, 3, 4, 5], xfmt=lambda v: f"{int(v)}", yfmt=lambda v: f"{v:.0f}%", ylabel="percent a year, monthly",
                        width=8.6, height=4.3, center=(-1.2, -0.45))
        lo = min(g, key=g.get)
        hi = max((k for k in g if k < 2024), key=g.get)
        now = max(g)
        m1 = marker(ch.ax, lo, g[lo], f"{g[lo]:.2f}%, {month(lo)}", EQUITY, side=DOWN)
        m2 = marker(ch.ax, hi, g[hi], f"{g[hi]:.2f}%, {month(hi)}", LOSS)
        m3 = marker(ch.ax, now, g[now], f"{g[now]:.2f}%", RATE, side=DOWN)
        src = source("Federal Reserve, market yield on ten-year US Treasury securities (GS10), via FRED", size=12)
        L, Lb = ch.lines, ch.labels
        beat(self,
             f"<bookmark mark='a'/> That is what happened. In {int(lo)} the ten-year yield fell to {g[lo]:.2f} per cent, and banks full "
             f"of new deposits bought bonds at those prices. <bookmark mark='b'/> By {month(hi)} it was "
             f"{g[hi]:.2f} per cent. Every bank holding long bonds bought in 2020 and 2021 was sitting on a loss. "
             f"<bookmark mark='c'/> In {month(now)} it was {g[now]:.2f} per cent: the losses on those bonds have not gone "
             "away; they shrink only as the bonds approach repayment.",
             base=[ch.frame, src], steps=[VGroup(L["ten-year Treasury yield"], Lb["ten-year Treasury yield"], m1), m2, m3])

    def svb(self):
        Ra = R["rates"]
        items = [("unrealized loss, end of 2021", Ra["htm_loss21"], STOCK, bn(Ra["htm_loss21"], 1)),
                 ("unrealized loss, end of 2022", Ra["htm_loss"], LOSS, bn(Ra["htm_loss"], 1)),
                 ("all the owners' equity", Ra["equity"], EQUITY, bn(Ra["equity"], 1))]
        rows = hbars(items, max_value=18, x0=0.2, top=1.4, row=1.0, length=5.6, size=18, bar_h=0.6)
        hd = tx("Silicon Valley Bank's held-to-maturity bonds", 22, WHITE, bold=True).to_edge(UP, buff=0.7)
        sub = tx(f"${Ra['htm']:.0f}bn of them at cost, with a duration of {Ra['duration']:g} years", 16, GREY_A).next_to(hd, DOWN, buff=0.15)
        src = source("SVB Financial Group, Form 10-K for 2022; Federal Reserve review of 28 April 2023", size=12)
        beat(self,
             f"Silicon Valley Bank had put much of its deposit boom into such bonds: {Ra['htm']:.0f} billion dollars of them, "
             f"mostly long mortgage bonds guaranteed by government agencies. <bookmark mark='a'/> At the end of 2021 they "
             f"showed a loss of {Ra['htm_loss21']:.1f} billion. <bookmark mark='b'/> A year later, {Ra['htm_loss']:.1f} "
             f"billion. <bookmark mark='c'/> The whole of the owners' money in the bank was {Ra['equity']:.1f} billion.",
             base=[rows.axis, hd, sub, src], steps=list(rows))

    def hidden(self):
        q = quote(["'While unrealized losses must be disclosed in financial statements,", "they do not change the assets' value on the balance sheet itself.'"],
                  "Federal Reserve, review of the supervision of Silicon Valley Bank, 28 April 2023", size=20).move_to([0, 1.2, 0])
        get("fr43.htm_note")
        bs = draw.balance_sheet([("bonds at cost", 9, BOND), ("loans and cash", 11, LOAN)], [("deposits", 18.5, DEP), ("equity", 1.5, EQUITY)],
                                w=4.2, h=2.6).move_to([0, -1.6, 0])
        note = tx("the loss was in the footnotes, not on the page", 17, LOSS, bold=True).next_to(bs, RIGHT, buff=0.4)
        tag = estimate_tag("illustration, not to scale", size=12)
        beat(self,
             "<bookmark mark='a'/> Bonds a bank says it will hold until they are repaid are carried at what it paid for them. "
             "The loss is reported in the notes to the accounts, but the balance sheet does not change. <bookmark mark='b'/> So "
             "on paper Silicon Valley Bank was solid. Marked at market prices, its equity had nearly gone. And the moment it "
             "had to sell those bonds to pay depositors, the loss would become real.",
             base=[tag], steps=[q, VGroup(bs, note)])

    def lesson(self):
        lines = [("when rates rise, old bonds fall in price", RATE),
                 ("the longer the bond, the larger the fall", BOND),
                 ("bonds held to maturity are carried at cost", GREY_A),
                 ("the loss is real the moment the bank must sell", LOSS)]
        g = VGroup(*[tx(t, 20, c, bold=True) for t, c in lines]).arrange(DOWN, aligned_edge=LEFT, buff=0.42).move_to([0, -0.1, 0])
        tag = estimate_tag("this series' reading", size=12)
        beat(self,
             "So: <bookmark mark='a'/> when rates rise, old bonds fall in price. <bookmark mark='b'/> The longer the bond, the "
             "larger the fall. <bookmark mark='c'/> A bank can carry bonds it means to keep at what it paid. <bookmark mark='d'/> "
             "But the loss is real the moment it must sell them.",
             base=[head("Rates"), tag], steps=list(g))
