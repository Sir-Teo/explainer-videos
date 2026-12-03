from __future__ import annotations

from videos.industry.industry47.common import *  # noqa: F403


class Venture(VoiceoverScene):
    def construct(self):
        card(self, 7, "Venture capital: the power law", "Why do most venture investments fail, and the funds still work?",
             "Chapter seven. Venture capital: buying small pieces of young companies, most of which will fail.", lit=("unit", "change"))
        self.what()
        self.one_fund()
        self.many()
        self.best()
        self.dilution()
        self.preference()
        self.lesson()

    def what(self):
        V = R["venture"]
        rockets = VGroup(*[draw.rocket(1.0 + 0.25 * (k % 3), color="#E8EAED", accent=VC) for k in range(5)]).arrange(RIGHT, buff=0.5).move_to([-2.6, 0.6, 0])
        g = bullets(["a minority stake, not control", "no debt: young companies have no cash to pay it",
                     "rounds of money as the company grows", "most fail; a few return the fund"], size=17,
                    head="Venture capital", head_color=VC).move_to([3.6, 0.4, 0])
        c = tx(f"{V['vc_n']:,} venture funds on Form PF, holding {bn(V['vc_nav'], 0)} of investors' money", 17, GREY_A).to_edge(DOWN, buff=1.0)
        src = source("SEC, Private Funds Statistics, 2025 Q3; the description is this series' explanation", size=12)
        beat(self,
             "<bookmark mark='a'/> Venture capital is the other end of the same industry. A venture fund buys a minority stake "
             "in young companies, with no debt, because a start-up has no cash to pay interest. <bookmark mark='b'/> It invests "
             "in rounds as the company grows, and expects most of its companies to fail. <bookmark mark='c'/> In the SEC's count, "
             f"{V['vc_n']:,} venture funds held {V['vc_nav']:.0f} billion dollars.",
             base=[src], steps=[rockets, g, c])

    def one_fund(self):
        V = R["venture"]
        one = V["one"]
        items = [(f"#{i + 1}", min(v, 8), VC if v >= 1 else (OUT if v == 0 else STOCK), f"{v:.1f}x") for i, v in enumerate(one)]
        bars = vbars(items, base_y=-2.2, height=3.8, width=0.32, gap=0.12, size=10, max_value=8, x0=-5.4)
        n0 = sum(1 for v in one if v == 0)
        hd = tx("One simulated fund: 25 companies, best to worst, multiple of the money put in", 20, WHITE, bold=True).to_edge(UP, buff=0.5)
        tag = estimate_tag("the Works: one draw from this series' power law (explainer/industry/works/buyout.py, venture)", size=12)
        beat(self,
             "<bookmark mark='a'/> Here is one simulated fund of twenty-five companies, each given the same amount. "
             f"<bookmark mark='b'/> A handful return several times their money; the best, {one[0]:.1f} times. "
             f"<bookmark mark='c'/> {n0} of the twenty-five return nothing at all. The fund as a whole got back "
             f"{sum(one) / len(one):.2f} times its money, a loss, and {100 * sum(one[:3]) / sum(one):.0f} per cent of what it did get "
             "came from its best three companies.",
             base=[hd, tag], steps=[bars[:3], bars[3:8], bars[8:]])

    def many(self):
        V = R["venture"]
        h, e = V["hist"], V["edges"]
        tot = sum(h)
        ax = viz.plot_axes([0, 6], [0, max(h) / tot * 100 * 1.15], x_length=8.6, y_length=4.0, xticks=[0, 1, 2, 3, 4, 5, 6],
                           yticks=[0, 5, 10, 15], xfmt=lambda v: f"{v:.0f}x", yfmt=lambda v: f"{v:.0f}%", xlabel="the fund's multiple (gross)",
                           ylabel="share of 20,000 funds", size=13).move_to([-0.6, -0.4, 0])
        bars = VGroup()
        for k, c in enumerate(h):
            x0_, x1_ = e[k], e[k + 1]
            p0, p1 = ax.ax.c2p(x0_, 0), ax.ax.c2p(x1_, c / tot * 100)
            bars.add(Rectangle(width=p1[0] - p0[0] - 0.02, height=max(p1[1] - p0[1], 0.01), stroke_width=0,
                               fill_color=OUT if x1_ <= 1 else (VC if x0_ < 3 else IN), fill_opacity=0.85).move_to([(p0[0] + p1[0]) / 2, (p0[1] + p1[1]) / 2, 0]))
        med = DashedLine(ax.ax.c2p(V["median"], 0), ax.ax.c2p(V["median"], max(h) / tot * 100), color=STOCK, stroke_width=2)
        ml = tx(f"median {V['median']:.2f}x", 14, STOCK, bold=True).next_to(med, UP, buff=0.05)
        mean = DashedLine(ax.ax.c2p(V["mean"], 0), ax.ax.c2p(V["mean"], max(h) / tot * 100 * 0.8), color=WHITE, stroke_width=2)
        mnl = tx(f"mean {V['mean']:.2f}x", 14, WHITE, bold=True).next_to(mean, UP, buff=0.05)
        note = tx(f"{100 * V['below_1']:.0f}% of funds lose money; {100 * V['above_3']:.0f}% make more than 3x (before fees)", 17, GREY_A).to_edge(DOWN, buff=0.75)
        tag = estimate_tag("the Works: 20,000 simulated funds", size=12)
        beat(self,
             "<bookmark mark='a'/> Now run twenty thousand such funds. <bookmark mark='b'/> The typical fund, the median, makes "
             f"{V['median']:.2f} times its money before fees: <bookmark mark='c'/> barely ahead, while the average is "
             f"{V['mean']:.2f} times, pulled up by a few spectacular funds. <bookmark mark='d'/> {100 * V['below_1']:.0f} per cent "
             f"of funds lose money; one in ten makes more than three times. That is a power law: the average is made by the few.",
             base=[ax, tag], steps=[bars, VGroup(med, ml), VGroup(mean, mnl), note])

    def best(self):
        V = R["venture"]
        pie = VGroup(Circle(radius=1.6, stroke_width=0, fill_color=VC, fill_opacity=0.25),
                     Sector(radius=1.6, angle=TAU * V["best_share"], start_angle=PI / 2, stroke_width=0, fill_color=VC, fill_opacity=0.95)).move_to([-3.2, 0.2, 0])
        ang = PI / 2 + TAU * V["best_share"] / 2
        lab = tx(f"{100 * V['best_share']:.0f}%", 30, "#0E1117", bold=True).move_to(pie.get_center() + 0.85 * np.array([np.cos(ang), np.sin(ang), 0]))
        g = VGroup(tx("the best single company's share", 18, VC, bold=True), tx("of a typical fund's whole return", 18, VC, bold=True),
                   tx("so a venture firm cannot afford to miss", 16, GREY_A), tx("the winner: it chases access, not price", 16, GREY_A)
                   ).arrange(DOWN, aligned_edge=LEFT, buff=0.1).move_to([2.6, 0.2, 0])
        tag = estimate_tag("the Works; the consequence is this series' reading", size=12)
        beat(self,
             f"<bookmark mark='a'/> In the typical simulated fund, the single best company provides {100 * V['best_share']:.0f} per "
             "cent of everything the fund makes. <bookmark mark='b'/> So a venture firm's whole business is getting into the "
             "winners. Paying a little too much for a company that becomes huge costs almost nothing; missing it costs the fund.",
             base=[tag], steps=[VGroup(pie, lab), g])

    def dilution(self):
        V = R["venture"]
        D = V["dilution"]
        g = VGroup()
        for i, (name, f, inv, pool) in enumerate(D):
            x = -5.2 + 2.6 * i
            h = 3.6
            fr = Rectangle(width=1.2, height=h * f, stroke_width=0, fill_color=STOCK, fill_opacity=0.9).move_to([x, -2.0 + h * f / 2, 0])
            pr = Rectangle(width=1.2, height=max(h * pool, 0.01), stroke_width=0, fill_color=MARKET, fill_opacity=0.9).move_to([x, -2.0 + h * f + h * pool / 2, 0])
            ir = Rectangle(width=1.2, height=max(h * inv, 0.01), stroke_width=0, fill_color=VC, fill_opacity=0.9).move_to([x, -2.0 + h * (f + pool) + h * inv / 2, 0])
            t = tx(f"{100 * f:.0f}%", 15, "#0E1117", bold=True).move_to(fr)
            n = tx(name, 14, GREY_A).next_to([x, -2.0, 0], DOWN, buff=0.12)
            g.add(VGroup(fr, pr, ir, t, n))
        key = VGroup(*[VGroup(Square(0.18, stroke_width=0, fill_color=c, fill_opacity=0.9), tx(k, 13, c)).arrange(RIGHT, buff=0.08)
                       for k, c in (("founders", STOCK), ("staff option pool", MARKET), ("investors", VC))]).arrange(RIGHT, buff=0.4).to_edge(UP, buff=0.5)
        tag = estimate_tag("the Works: each round sells 12-20% of the company and tops up the option pool", size=12)
        beat(self,
             "Now the start-up's side. <bookmark mark='a'/> The founders begin with everything. <bookmark mark='b'/> A seed round "
             "sells a fifth to investors and sets aside a tenth for future staff. <bookmark mark='c'/> A Series A sells another "
             "fifth, <bookmark mark='d'/> a Series B fifteen per cent, <bookmark mark='e'/> a Series C twelve. By then the founders "
             f"own {100 * D[-1][1]:.0f} per cent and the investors {100 * D[-1][2]:.0f}: each round shrinks the founders' share, "
             "but of a company worth more.",
             base=[key, tag], steps=list(g))

    def preference(self):
        V = R["venture"]
        P = V["pref"]
        items = []
        for ex, pv in P.items():
            items.append((f"sold for {mn(ex)}", ex, VC, f"investor {mn(pv['investor'])}, everyone else {mn(pv['others'])}"))
        rows = hbars(items, max_value=1100, x0=-2.6, top=1.4, row=0.9, length=3.6, size=16, bar_h=0.5)
        hd = tx("An investor puts in $100m for 20%, with a 1x preference", 22, WHITE, bold=True).to_edge(UP, buff=0.6)
        note = tx("the preference: its money back first, or its 20% if that is worth more", 17, STOCK, bold=True).to_edge(DOWN, buff=1.0)
        tag = estimate_tag("the Works (buyout.preference)", size=12)
        beat(self,
             "And the small print. Venture investors usually buy preferred shares: if the company is sold, they get their money "
             "back first, or their percentage if that is worth more. Say an investor put in a hundred million for a fifth. "
             "<bookmark mark='a'/> Sold for sixty million, the investor takes all of it and the founders and staff get nothing. "
             "<bookmark mark='b'/> Sold for a hundred and fifty, the investor takes a hundred. <bookmark mark='c'/> At five hundred, "
             "still a hundred. <bookmark mark='d'/> Only above five hundred does the investor's fifth become worth more. "
             "<bookmark mark='e'/> A headline valuation says little about what founders and staff will actually receive.",
             base=[rows.axis, hd, tag], steps=list(rows) + [note])

    def lesson(self):
        lines = [("venture buys minority stakes in young companies, without debt", VC),
                 ("most investments fail; a few make the fund", OUT),
                 ("the median fund barely makes its money back; the mean is pulled up by a few", STOCK),
                 ("founders are diluted each round, and paid after the preferences", MARKET)]
        g = VGroup(*[tx(t, 20, c, bold=True) for t, c in lines]).arrange(DOWN, aligned_edge=LEFT, buff=0.42).move_to([0, -0.1, 0])
        tag = estimate_tag("this series' reading of the Works", size=12)
        beat(self,
             "Venture, in short, is the mirror image of a buyout. <bookmark mark='a'/> Minority stakes in young companies, "
             "without debt. <bookmark mark='b'/> Most investments fail, and a few make the fund. <bookmark mark='c'/> The "
             "typical fund barely makes its money back; the average is pulled up by a few. <bookmark mark='d'/> And founders are "
             "diluted in each round, and paid after the investors' preferences.",
             base=[head("Venture capital: the power law"), tag], steps=list(g))
