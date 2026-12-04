from __future__ import annotations

from videos.industry.industry45.common import *  # noqa: F403


class Float(VoiceoverScene):
    def construct(self):
        card(self, 5, "The combined ratio and the float", "How can an insurer make money even when it pays out nearly everything?",
             "Chapter five. The combined ratio and the float: the two numbers an insurer lives by.", lit=("dollar", "moat"))
        self.dollar()
        self.ratio()
        self.float_()
        self.progressive()
        self.cost()
        self.yield_()
        self.lesson()

    def yield_(self):
        H = R["hook"]
        assert H["float25"] * 0.01 < 2   # 'less than two billion'
        rates = (0.01, 0.02, 0.04, 0.05)
        items = [(f"invested at {100 * r:.0f}%", H["float25"] * r, FLOAT, bn(H["float25"] * r, 1)) for r in rates]
        rows = hbars(items, max_value=10, x0=0.4, top=1.6, row=0.85, length=5.2, size=17, bar_h=0.5)
        hd = tx(f"A year's income on {bn(H['float25'], 0)} of float, before tax", 22, WHITE, bold=True).to_edge(UP, buff=0.7)
        tag = estimate_tag("our arithmetic: float times a yield", size=12)
        beat(self,
             "The arithmetic is simple and large. <bookmark mark='a'/> Invested at one per cent, as when interest rates were "
             "near zero, Berkshire's float earns less than two billion dollars a year. "
             "<bookmark mark='b'/> At two per cent, twice that. <bookmark mark='c'/> At four, four times. "
             f"<bookmark mark='d'/> At five, about {H['float25'] * 0.05:.0f} billion. That is why insurers' profits rise and fall with "
             "interest rates as well as with storms, and why an insurer can sometimes afford to lose a little on its policies.",
             base=[rows.axis, hd, tag], steps=list(rows))

    def dollar(self):
        G = R["float"]["geico"]
        parts = [("claims", G["lr"], CLAIM), ("costs", G["er"], EXP), ("underwriting profit", 100 - G["cr"], PROFIT)]
        bar = viz.bar_split(parts, 100, width=10.0, height=0.9).move_to([0, 0.3, 0])
        labs = VGroup(tx(f"claims and handling {G['lr']:.1f} cents", 16, CLAIM, bold=True).next_to(bar[0], DOWN, buff=0.2),
                      tx(f"costs {G['er']:.1f}", 16, EXP, bold=True).next_to(bar[1], UP, buff=0.2),
                      tx(f"profit {100 - G['cr']:.1f}", 16, PROFIT, bold=True).next_to(bar[2], DOWN, buff=0.2))
        hd = tx(f"A dollar of GEICO's premium, 2025 (premiums earned: {bn(G['prem'])})", 21, WHITE, bold=True).to_edge(UP, buff=0.7)
        car = draw.car(1.8, color=PREM).move_to([0, 2.0, 0])
        src = source("Berkshire Hathaway, Form 10-K for 2025 (GEICO)", size=12)
        beat(self,
             f"Follow a dollar of car insurance premium at GEICO, Berkshire's motor insurer, in 2025. <bookmark mark='a'/> "
             f"{G['lr']:.1f} cents went to claims and the cost of handling them. <bookmark mark='b'/> {G['er']:.1f} cents to "
             f"everything else: advertising, staff, systems. <bookmark mark='c'/> {100 - G['cr']:.1f} cents were left over: an "
             "underwriting profit.",
             base=[hd, src, car], steps=[VGroup(bar[0], labs[0]), VGroup(bar[1], labs[1]), VGroup(bar[2], labs[2])])

    def ratio(self):
        G = R["float"]["geico"]
        eq = VGroup(VGroup(tx(f"{G['lr']:.1f}", 46, CLAIM, bold=True), tx("loss ratio", 15, GREY_A)).arrange(DOWN, buff=0.1),
                    tx("+", 40, GREY_B),
                    VGroup(tx(f"{G['er']:.1f}", 46, EXP, bold=True), tx("expense ratio", 15, GREY_A)).arrange(DOWN, buff=0.1),
                    tx("=", 40, GREY_B),
                    VGroup(tx(f"{G['cr']:.1f}", 46, STOCK, bold=True), tx("combined ratio", 15, GREY_A)).arrange(DOWN, buff=0.1)
                    ).arrange(RIGHT, buff=0.5).move_to([0, 1.9, 0])
        L, x0, yb = 10.0, -5.0, -0.2
        k = L / max(100.0, G["cr"])
        prem = Rectangle(width=100 * k, height=0.55, stroke_width=2, stroke_color=GREY_B, fill_opacity=0).move_to([x0 + 50 * k, yb + 0.75, 0])
        pl = tx("$100 of premiums", 14, GREY_A).next_to(prem, UP, buff=0.08).align_to(prem, LEFT)
        lr = Rectangle(width=G["lr"] * k, height=0.55, stroke_width=0, fill_color=CLAIM, fill_opacity=0.9).move_to([x0 + G["lr"] * k / 2, yb, 0])
        lr.grow = LEFT
        er = Rectangle(width=G["er"] * k, height=0.55, stroke_width=0, fill_color=EXP, fill_opacity=0.9)
        er.move_to([x0 + G["lr"] * k + G["er"] * k / 2, yb, 0])
        er.grow = LEFT
        labs = VGroup(tx(f"${G['lr']:.0f} of claims", 14, CLAIM, bold=True).next_to(lr, DOWN, buff=0.1),
                      tx(f"${G['er']:.0f} of costs", 14, EXP, bold=True).next_to(er, DOWN, buff=0.1))
        left = 100 - G["cr"]
        hundred = DashedLine([x0 + 100 * k, yb - 0.6, 0], [x0 + 100 * k, yb + 1.15, 0], stroke_color=WHITE, stroke_width=2)
        res = tx((f"${left:.0f} left over: an underwriting profit" if left >= 0 else f"${-left:.0f} short: an underwriting loss"),
                 16, PROFIT if left >= 0 else CLAIM, bold=True).next_to(hundred, DOWN, buff=0.1)
        note = tx("below 100, the policies make money; above 100, they lose it, and only the float can make up the difference", 18,
                  PROFIT, bold=True).move_to([0, -2.4, 0])
        src = source("Berkshire Hathaway, Form 10-K for 2025 (GEICO)", size=12)
        beat(self,
             "<bookmark mark='a'/> Insurers add those up into one number. Claims over premiums is the loss ratio. "
             "<bookmark mark='b'/> Costs over premiums is the expense ratio. <bookmark mark='c'/> Together they make the combined "
             f"ratio: {G['cr']:.1f} for GEICO in 2025. <bookmark mark='d'/> Below 100, the policies themselves make money. "
             "Above 100, they lose it, and only the investment income can make up the difference.",
             base=[src, prem, pl], steps=[[eq[0], lr, labs[0]], [VGroup(eq[1], eq[2]), er, labs[1]], [VGroup(eq[3], eq[4]), hundred, res], note])

    def float_(self):
        timeline = NumberLine(x_range=[0, 3, 1], length=9, include_numbers=False, color=GREY_B).move_to([0, -0.4, 0])
        ticks = VGroup(*[tx(t, 14, GREY_A).next_to(timeline.n2p(i), DOWN, buff=0.25) for i, t in enumerate(["premium paid", "year 1", "year 2",
                                                                                                         "claims finally settled"])])
        prem = Arrow(timeline.n2p(0) + UP * 1.6, timeline.n2p(0) + UP * 0.1, color=PREM, buff=0)
        pl = tx("premium in", 15, PREM, bold=True).next_to(prem, UP, buff=0.1)
        claims = VGroup(*[Arrow(timeline.n2p(x) + UP * 0.1, timeline.n2p(x) + DOWN * 0.0 + DOWN * 1.2, color=CLAIM, buff=0)
                          for x in (0.6, 1.2, 1.9, 2.8)])
        cl = tx("claims out, over years", 15, CLAIM, bold=True).next_to(claims, DOWN, buff=0.1)
        band = Rectangle(width=timeline.n2p(2.8)[0] - timeline.n2p(0)[0], height=0.5, stroke_width=0, fill_color=FLOAT, fill_opacity=0.35
                         ).move_to([(timeline.n2p(2.8)[0] + timeline.n2p(0)[0]) / 2, 0.6, 0])
        fl = tx("the float: invested in between", 17, FLOAT, bold=True).next_to(band, UP, buff=0.15)
        tag = estimate_tag("an illustration", size=12)
        beat(self,
             "<bookmark mark='a'/> The second number is the float. The customer pays in advance. <bookmark mark='b'/> The claims "
             "go out over months and years. <bookmark mark='c'/> In between, the insurer holds the money and invests it. If the "
             "combined ratio is 100, the insurer has borrowed that money for free; below 100, it was paid to borrow it.",
             base=[timeline, ticks, tag], steps=[VGroup(prem, pl), VGroup(claims, cl), VGroup(band, fl)])

    def progressive(self):
        F = R["float"]
        cr = F["pgr_cr"]
        items = [(y, v, (CLAIM if v > F["goal"] else PREM)) for y, v in cr.items()]
        pa = viz.plot_axes([1995.5, 2025.5], [80, 106], x_length=10.0, y_length=4.4, xticks=[1996, 2000, 2005, 2010, 2015, 2020, 2025],
                           yticks=[80, 85, 90, 95, 100, 105], xfmt=lambda v: f"{int(v)}", yfmt=lambda v: f"{v:.0f}",
                           ylabel="Progressive's companywide combined ratio", size=13).move_to([-0.3, -0.5, 0])
        bars = VGroup()
        for x, v, col in items:
            top = pa.ax.c2p(x, v)
            bot = pa.ax.c2p(x, 80)
            bars.add(Rectangle(width=0.22, height=top[1] - bot[1], stroke_width=0, fill_color=col, fill_opacity=0.9).move_to([top[0], (top[1] + bot[1]) / 2, 0]))
        goal = DashedLine(pa.ax.c2p(1995.5, F["goal"]), pa.ax.c2p(2025.5, F["goal"]), color=STOCK, stroke_width=2)
        gl = tx(f"its goal: {F['goal']} or better", 15, STOCK, bold=True).next_to(pa.ax.c2p(2025.4, F["goal"]), UP, buff=0.08, aligned_edge=RIGHT)
        src = source("The Progressive Corporation, Annual Reports for 2005, 2010, 2015, 2020 and 2025", size=12)
        assert [y for y, v in cr.items() if v > F["goal"]] == [1999, 2000]   # 'only twice, around the turn of the century'
        beat(self,
             "<bookmark mark='a'/> Progressive, the car insurer whose reserves we followed in chapter four, "
             f"has run on one rule for decades: grow as fast as it can, at a combined ratio of {F['goal']} or better. <bookmark mark='b'/> Look back "
             "thirty years. It broke its rule only twice, in the two years around the turn of the century. In 2025 it was "
             f"{cr[2025]:.1f}. At least four cents of profit on nearly every premium dollar for thirty years, plus the float.",
             base=[pa, src, goal, gl], steps=[VGroup(*bars[:3]), VGroup(*bars[3:])])

    def cost(self):
        H = R["hook"]
        uw = H["uw"]
        items = [(str(y), v, PROFIT, bn(v, 1)) for y, v in uw.items()]
        bars = vbars(items, base_y=-2.0, height=3.2, width=1.4, gap=1.0, size=18, max_value=13)
        bars.move_to([-2.8, -0.4, 0])
        c = VGroup(tx(bn(H["float25"], 0), 40, FLOAT, bold=True), tx("of float, end of 2025", 15, GREY_A),
                   tx("negative", 40, PROFIT, bold=True), tx("its cost: the insurers made an underwriting profit each year", 15, GREY_A)
                   ).arrange(DOWN, aligned_edge=LEFT, buff=0.1).move_to([3.4, 0.0, 0])
        hd = tx("Berkshire Hathaway's insurers: pre-tax underwriting profit", 22, WHITE, bold=True).to_edge(UP, buff=0.7)
        get("bk45.negcost")
        src = source("Berkshire Hathaway, Form 10-K for 2025", size=12)
        beat(self,
             "<bookmark mark='a'/> Berkshire's insurers made underwriting profits in each of the last three years, "
             f"{uw[2025]:.1f} billion dollars in the latest. <bookmark mark='b'/> So the "
             f"{H['float25']:.0f} billion of float cost them less than nothing; the firm says the cost of float was negative in "
             "each year. That is the business model in one sentence: be paid to borrow other people's money, and invest it for "
             "the long run.",
             base=[hd, src], steps=[bars, c])

    def lesson(self):
        lines = [("combined ratio = claims + costs, per 100 of premium", STOCK),
                 ("below 100, the policies make money", PROFIT),
                 ("the float is premium held until claims are paid", FLOAT),
                 ("at or below 100, the float is free money to invest", PREM)]
        g = VGroup(*[tx(t, 20, c, bold=True) for t, c in lines]).arrange(DOWN, aligned_edge=LEFT, buff=0.42).move_to([0, -0.1, 0])
        tag = estimate_tag("our reading", size=12)
        beat(self,
             "Two numbers to keep. <bookmark mark='a'/> The combined ratio is claims plus costs per hundred of premium. <bookmark mark='b'/> "
             "Below 100, the policies make money. <bookmark mark='c'/> The float is premium held until claims are paid. "
             "<bookmark mark='d'/> And at or below 100, the float is free money to invest.",
             base=[head("The combined ratio and the float"), tag], steps=list(g))
