from __future__ import annotations

from videos.industry.industry46.common import *  # noqa: F403


class Index(VoiceoverScene):
    def construct(self):
        card(self, 4, "Indexing: scale and a fee near zero", "How do you make money selling the market for three hundredths of a per cent?",
             "Chapter four. Indexing: the product that costs almost nothing, and the few firms that make money selling it.",
             lit=("make", "moat", "change"))
        self.share()
        self.fees()
        self.scale()
        self.channels()
        self.classes()
        self.lending()
        self.concentration()
        self.lesson()

    def share(self):
        I = R["index"]
        items = [(str(y), v, INDEX, f"{v}%") for y, v in I["share"].items()]
        bars = vbars(items, base_y=-2.2, height=3.8, width=1.3, gap=0.9, size=20, max_value=60, x0=-5.1)
        tot = VGroup(*[tx(tn(I["lt"][y], 1), 13, GREY_B).next_to(b[2], DOWN, buff=0.08) for b, y in zip(bars, I["share"])])
        half = DashedLine([-5.9, -2.2 + 3.8 * 50 / 60, 0], [2.2, -2.2 + 3.8 * 50 / 60, 0], color=GREY_B, stroke_width=1.5)
        hl = tx("half", 14, GREY_B).next_to(half, RIGHT, buff=0.1)
        note = VGroup(tx("index funds' share of", 17, INDEX, bold=True), tx("American long-term funds", 17, INDEX, bold=True),
                      tx("(mutual funds and ETFs, excluding", 14, GREY_A), tx("money market funds; total assets below)", 14, GREY_A)
                      ).arrange(DOWN, aligned_edge=LEFT, buff=0.08).move_to([4.2, 0.6, 0])
        src = source("Investment Company Institute, 2025 Investment Company Fact Book (Figure 2.5)", size=12)
        beat(self,
             "<bookmark mark='a'/> In 2010, index funds held about a fifth of the money in America's long-term mutual funds "
             "and ETFs. <bookmark mark='b'/> Five years later, more than a quarter. <bookmark mark='c'/> By 2020, two fifths. "
             f"<bookmark mark='d'/> At the end of 2024, {I['share'][2024]} per cent: for the first time, more than half, of a "
             f"pool that had itself grown more than {I['lt'][2024] / I['lt'][2010]:.0f} times over. Bogle's eleven million "
             "dollars had become the larger part of the industry.",
             base=[half, hl, note, src], steps=[VGroup(bars[i], tot[i]) for i in range(4)])

    def fees(self):
        I = R["index"]
        er = I["er"]
        d = dumbbell([("active equity funds", er["active"][2000], er["active"][2024]),
                      ("index equity funds", er["index"][2000], er["index"][2024]),
                      ("Vanguard 500 Index Fund", I["vg0"], I["vg_etf"])], x=(0, 1.2), center=(1.2, -0.5), width=8.0, height=3.6,
                     xticks=[0, 0.25, 0.5, 0.75, 1.0], xfmt=lambda v: f"{v:.2f}%")
        for row in d.rows:
            row[2].set_color(IN)
            row[3].set_color(IN)
        for row, ic in zip(d.rows, (draw.fund_jar(0.5, color=ACTIVE), draw.basket(0.8, color=INDEX), draw.basket(0.8, color=FEE))):
            ic.scale_to_fit_height(0.55).move_to([-6.3, row.get_y(), 0])
            row.add(ic)
        vals = VGroup(*[tx(t, 15, c, bold=True).next_to(d.ax.c2p(b, len(d.rows) - 0.5 - i), UP, buff=0.12) for i, (t, b, c) in enumerate([
            (f"{er['active'][2000]:.2f}% to {er['active'][2024]:.2f}%", er["active"][2024], ACTIVE),
            (f"{er['index'][2000]:.2f}% to {er['index'][2024]:.2f}%", er["index"][2024] + 0.12, INDEX),
            (f"{I['vg0']:.2f}% to {I['vg_etf']:.2f}%", I["vg_etf"] + 0.12, FEE)])])
        hd = tx("Yearly fees, asset-weighted: 2000 (grey) to 2024; Vanguard 500 from 1976 to today", 20, WHITE, bold=True).to_edge(UP, buff=0.6)
        src = source("ICI, 2025 Fact Book (Figure 6.4); Vanguard, 50 years, 50 facts (the 500 fund's first and current expense ratios)", size=12)
        beat(self,
             "And the price has fallen. <bookmark mark='a'/> In 2000, the average dollar in an actively managed American stock "
             f"fund paid about one per cent a year; by 2024, {er['active'][2024]:.2f}. <bookmark mark='b'/> In an index stock "
             f"fund the fall was steeper, from about a quarter of a per cent to {er['index'][2024]:.2f}: five cents on a "
             "hundred dollars. <bookmark mark='c'/> Bogle's own fund now charges three hundredths for its ETF shares. Part of "
             "the fall, the funds' association says, is investors moving to the cheapest funds, exactly as the Run it's "
             "customers did. The price of owning the whole market has fallen close to the cost of keeping the records.",
             base=[d.frame, hd, src], steps=[VGroup(d.rows[i], vals[i]) for i in range(3)])

    def scale(self):
        I = R["index"]
        big = Circle(radius=1.6, stroke_width=0, fill_color=INDEX, fill_opacity=0.8).move_to([-3.2, 0.2, 0])
        small = Circle(radius=1.6 * (I["act_size"] / I["idx_size"]) ** 0.5, stroke_width=0, fill_color=ACTIVE, fill_opacity=0.8).move_to([0.4, 0.2, 0])
        bl = VGroup(tx(bn(I["idx_size"], 1), 24, "#0E1117", bold=True)).move_to(big)
        sl = tx(bn(I["act_size"], 1), 15, "#0E1117", bold=True).move_to(small)
        c1 = tx("the average index equity fund", 15, INDEX, bold=True).next_to(big, DOWN, buff=0.2)
        c2 = tx("the average active equity fund", 15, ACTIVE, bold=True).next_to(small, DOWN, buff=0.2)
        costs = bullets(["no analysts to pay", "few trades: it buys and holds", "an index licence, and the plumbing",
                         "costs barely grow with size"], size=17, head="An index fund's costs", head_color=INDEX).move_to([4.4, 0.3, 0])
        src = source("ICI, 2025 Fact Book (average fund sizes, year-end 2024); this series' reading of costs", size=12)
        beat(self,
             f"<bookmark mark='a'/> The secret is size. At the end of 2024 the average index stock fund held {I['idx_size']:.1f} "
             f"billion dollars, <bookmark mark='b'/> the average active one {I['act_size']:.1f} billion. <bookmark mark='c'/> An "
             "index fund needs no analysts and trades little; its costs are an index licence, custody and the computers that "
             "keep its holdings matched to the index, and they barely grow as the fund does. Spread over a hundred billion "
             "dollars, three hundredths of a per cent is thirty million dollars a year: plenty to run one fund.",
             base=[src], steps=[VGroup(big, bl, c1), VGroup(small, sl, c2), costs])

    def channels(self):
        I = R["index"]
        sh = I["channels"]
        order = ["institutional index", "ETFs", "institutional active", "retail"]
        col = {"institutional index": INDEX, "ETFs": ETF, "institutional active": ACTIVE, "retail": WEALTH}
        g = VGroup()
        for i, k in enumerate(order):
            y = 1.5 - 1.05 * i
            nm = tx(k, 17, col[k], bold=True).move_to([-4.4, y, 0], aligned_edge=RIGHT)
            a = Rectangle(width=6.0 * sh[k]["aum"] / 50, height=0.32, stroke_width=0, fill_color=col[k], fill_opacity=0.45).move_to(
                [-4.2 + 6.0 * sh[k]["aum"] / 100, y + 0.19, 0])
            f_ = Rectangle(width=6.0 * sh[k]["fees"] / 50, height=0.32, stroke_width=0, fill_color=col[k], fill_opacity=0.95).move_to(
                [-4.2 + 6.0 * sh[k]["fees"] / 100, y - 0.19, 0])
            al = tx(f"{sh[k]['aum']}% of assets", 13, GREY_A).next_to(a, RIGHT, buff=0.1)
            fl = tx(f"{sh[k]['fees']}% of fees", 13, col[k], bold=True).next_to(f_, RIGHT, buff=0.1)
            bp = tx(f"about {I['channel_bp'][k]:.0f}bp", 18, col[k], bold=True).move_to([5.4, y, 0])
            g.add(VGroup(nm, a, al, f_, fl, bp))
        hb = tx("fee per dollar", 14, GREY_B).move_to([5.4, 2.3, 0])
        hd = tx("BlackRock, 2025: each kind of client's share of assets, and of fees", 22, WHITE, bold=True).to_edge(UP, buff=0.4)
        src = source("BlackRock, Form 10-K for 2025; fee per dollar: this series' calculation (fee share / asset share x the average)", size=12)
        beat(self,
             "BlackRock's annual report shows how unequal the money is. <bookmark mark='a'/> Big institutions' index accounts, "
             "pension funds and the like, were nearly three tenths of its long-term assets and brought in just six per cent "
             "of its fees, which works out at about three hundredths of a per cent. <bookmark mark='b'/> ETFs earned roughly "
             "in proportion to their assets, <bookmark mark='c'/> and the institutions' active mandates a little more. "
             "<bookmark mark='d'/> And retail funds, sold to individuals through advisers: a tenth of the assets, a quarter of "
             "the fees, about a third of a per cent. The giant's revenue comes disproportionately from its smallest clients, "
             "who are the least able to haggle and the least likely to move.",
             base=[hd, hb, src], steps=list(g))

    def classes(self):
        sh = R["index"]["assets"]
        order = ["equity", "fixed income", "multi-asset", "alternatives"]
        col = {"equity": ETF, "fixed income": INDEX, "multi-asset": MARKET, "alternatives": HEDGE}
        items = [(k, sh[k]["aum"], sh[k]["fees"]) for k in order]
        a = viz.bar_split([(k, sh[k]["aum"], col[k]) for k in order], total=100, width=10.4, height=0.8).move_to([0.2, 0.9, 0])
        f_ = viz.bar_split([(k, sh[k]["fees"], col[k]) for k in order], total=100, width=10.4, height=0.8).move_to([0.2, -0.9, 0])
        la = tx("assets", 17, GREY_A, bold=True).next_to(a, LEFT, buff=0.2)
        lf = tx("fees", 17, GREY_A, bold=True).next_to(f_, LEFT, buff=0.2)
        labs = VGroup()
        for bar, key in ((a, "aum"), (f_, "fees")):
            for i, k in enumerate(order):
                t = tx(f"{k} {sh[k][key]}%", 13, "#0E1117" if sh[k][key] > 12 else col[k], bold=True)
                if sh[k][key] > 12:
                    t.move_to(bar[i])
                elif k == "alternatives":
                    t.next_to(bar[i], RIGHT, buff=0.1)
                else:
                    t.next_to(bar[i], UP if key == "aum" else DOWN, buff=0.1)
                labs.add(t)
        hd = tx("BlackRock, 2025: asset classes' share of long-term assets and of fees", 22, WHITE, bold=True).to_edge(UP, buff=0.6)
        note = tx("alternatives: 3% of the assets, 17% of the fees", 19, HEDGE, bold=True).to_edge(DOWN, buff=1.1)
        src = source("BlackRock, Form 10-K for 2025 (acquisitions: GIP in October 2024, HPS Investment Partners in July 2025)", size=12)
        beat(self,
             "<bookmark mark='a'/> By asset class the same pattern. Shares were 61 per cent of its long-term assets, "
             "<bookmark mark='b'/> and half its fees. <bookmark mark='c'/> Alternatives, private credit, infrastructure and "
             "hedge funds, were three per cent of the assets and seventeen per cent of the fees. That helps explain why "
             "BlackRock bought an infrastructure investor, GIP, in 2024 and a private credit firm, HPS, in 2025: the cheap "
             "business brings the scale; the dear one brings the margin.",
             base=[hd, src], steps=[VGroup(a, la, labs[:4]), VGroup(f_, lf, labs[4:]), note])

    def lending(self):
        I = R["index"]
        basket = draw.basket(2.4, color=INDEX).move_to([-4.2, 0.4, 0])
        arrow = Arrow([-2.6, 0.6, 0], [0.6, 0.6, 0], color=GREY_B, stroke_width=4, buff=0)
        lent = tx("shares lent for a while", 16, GREY_A).next_to(arrow, UP, buff=0.1)
        borrower = VGroup(draw.person(0.9, color=HEDGE), tx("a short-seller", 15, HEDGE, bold=True)).arrange(DOWN, buff=0.1).move_to([1.6, 0.5, 0])
        back = Arrow([0.6, -0.2, 0], [-2.6, -0.2, 0], color=FEE, stroke_width=4, buff=0)
        fee_t = tx("a lending fee, shared with the fund", 16, FEE).next_to(back, DOWN, buff=0.1)
        c = VGroup(tx(bn(I["seclend"], 2), 36, FEE, bold=True), tx("BlackRock's securities lending revenue, 2025", 14, GREY_A)).arrange(DOWN, buff=0.08).move_to([4.8, 0.2, 0])
        src = source("BlackRock, Form 10-K for 2025", size=12)
        beat(self,
             "Index funds have one more source of income. <bookmark mark='a'/> A fund that holds every share in the index, and "
             "rarely sells, <bookmark mark='b'/> can lend those shares for a while to traders who want to bet that a price will "
             "fall, <bookmark mark='c'/> for a fee, which the fund and its manager share. <bookmark mark='d'/> For BlackRock that "
             f"came to {1000 * I['seclend']:.0f} million dollars in 2025. Some index funds earn enough from lending to cover "
             "much of their own costs.",
             base=[src], steps=[basket, VGroup(arrow, lent, borrower), VGroup(back, fee_t), c])

    def concentration(self):
        T = R["index"]["top"]
        ser = {"largest 25": (T[25], MARKET), "largest 10": (T[10], ETF), "largest 5": (T[5], INDEX)}
        ch = line_chart(ser, x=(2005, 2024), y=(0, 100), xticks=[2005, 2010, 2015, 2020, 2024], yticks=[0, 25, 50, 75, 100],
                        xfmt=lambda v: f"{int(v)}", yfmt=lambda v: f"{v:.0f}%", ylabel="share of American mutual fund and ETF assets",
                        width=8.4, height=4.2, center=(-1.2, -0.45))
        L, Lb = ch.lines, ch.labels
        src = source("ICI, 2025 Fact Book (Figure 2.10)", size=12)
        beat(self,
             "<bookmark mark='a'/> Scale wins, so the industry concentrates. In 2005 the five largest fund families managed "
             f"about a third of America's mutual fund and ETF assets; by 2024, {T[5][2024]} per cent. <bookmark mark='b'/> Add "
             f"the next five, <bookmark mark='c'/> and the next fifteen, and twenty-five firms hold {T[25][2024]} per cent. "
             "The families squeezed are the middle-sized ones, too big to be a boutique and too small to be cheap.",
             base=[ch.frame, src], steps=[VGroup(L["largest 5"], Lb["largest 5"]), VGroup(L["largest 10"], Lb["largest 10"]),
                                          VGroup(L["largest 25"], Lb["largest 25"])])

    def lesson(self):
        lines = [("index funds now hold more than half of America's long-term fund money", INDEX),
                 ("their costs barely grow with size, so the biggest is the cheapest", ETF),
                 ("the cheapest clients bring scale; the dearest bring the profit", WEALTH),
                 ("so the industry concentrates in a few giant firms", MARKET)]
        g = VGroup(*[tx(t, 20, c, bold=True) for t, c in lines]).arrange(DOWN, aligned_edge=LEFT, buff=0.42).move_to([0, -0.1, 0])
        tag = estimate_tag("this series' reading", size=12)
        beat(self,
             "In short. <bookmark mark='a'/> Index funds now hold more than half of America's long-term fund money. "
             "<bookmark mark='b'/> Their costs barely grow with size, so the biggest fund can be the cheapest. "
             "<bookmark mark='c'/> The cheapest clients bring the scale; the dearest bring the profit. <bookmark mark='d'/> And "
             "the industry concentrates in a few giant firms.",
             base=[head("Indexing: scale and a fee near zero"), tag], steps=list(g))
