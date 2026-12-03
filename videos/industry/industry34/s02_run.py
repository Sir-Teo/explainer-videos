from __future__ import annotations

from videos.industry.industry34.common import *  # noqa: F403


class Run(VoiceoverScene):
    def construct(self):
        card(self, 1, "Run it: a franchise for a year", "You run one burger restaurant. Then you set the fees for thousands.",
             "Chapter one. Run it. First you are a franchisee: you pay for the kitchen, hire the crew and run one burger "
             "restaurant for a year. Then you switch sides and become the franchisor.", lit=("unit", "dollar"))
        self.store()
        self.dollar()
        self.payback()
        self.bet()
        self.risks()
        self.sales()
        self.fee_choice()
        self.switch()
        self.lesson()

    def store(self):
        U = R["run"]
        b = U["base"]
        rs = draw.restaurant(4.0).move_to([0, 1.2, 0])
        c = stat_cards([(f"${U['auv'] / 1e6:.1f}m", "sales a year", OP), (f"${U['store']['invest'] / 1e6:.1f}m", "your own investment", ALL),
                        (k(b["profit"]), "left for you a year", GOOD)], y=-1.6, size=36, span=11)
        tag = estimate_tag("the Works: a franchised restaurant with the average sales of a U.S. franchised McDonald's (explainer/industry/works/franchise.py)", size=12)
        beat(self,
             "Picture yourself about to sign a franchise agreement. Your restaurant stands in the Works, the model companies "
             "built in code for these films, where every number follows from how the business runs. <bookmark mark='a'/> It "
             "sells about "
             f"{U['auv'] / 1e6:.1f} million dollars a year: McDonald's franchisees' sales in America, divided by their "
             f"restaurants. <bookmark mark='b'/> You put in {U['store']['invest'] / 1e6:.1f} million of your own for the "
             "kitchen, the seats and the signs; the franchisor owns or leases the land and building. "
             f"<bookmark mark='c'/> After a year of running it, {b['profit'] / 1e3:.0f} thousand dollars is yours.",
             base=[rs, tag], steps=[c[0], c[1], c[2]])

    def dollar(self):
        U = R["run"]
        b = U["base"]
        s = b["sales"]
        parts = [("food and paper", b["food"] / s, FOODC), ("crew and managers", b["labour"] / s, LABC), ("rent and royalties", b["fees"] / s, FR),
                 ("advertising fund", b["ad"] / s, ADC), ("utilities, repairs, cards", b["other"] / s, OTHER), ("delivery apps", b["apps"] / s, APPS),
                 ("yours", b["profit"] / s, GOOD)]
        bar = viz.bar_split(parts, 1.0, width=12.6, height=0.9).move_to([0, 0.9, 0])
        labs = VGroup()
        for i, (n, v, c) in enumerate(parts):
            lab = VGroup(tx(f"{100 * v:.0f}c" if v >= 0.06 else f"{100 * v:.1f}c", 18, c, bold=True), tx(n, 11, GREY_A)).arrange(DOWN, buff=0.05)
            lab.next_to(bar[i], DOWN if i % 2 == 0 else UP, buff=0.18)
            labs.add(lab)
        hd = tx("a dollar at your restaurant", 20, WHITE, bold=True).to_edge(UP, buff=0.6)
        tag = estimate_tag("the Works: food and crew are McDonald's company-store shares; rent and royalties its take on franchised sales; "
                           "the rest this series' assumptions", size=12)
        beat(self,
             "Follow a dollar across your counter. <bookmark mark='a'/> Food and paper take nearly a third of it, "
             "<bookmark mark='b'/> and the crew and managers nearly another third. <bookmark mark='c'/> About "
             f"{100 * parts[2][1]:.0f} cents goes to the franchisor as rent and royalties, <bookmark mark='d'/> four into the "
             "shared advertising fund, <bookmark mark='e'/> ten to the power company, the repairer, the card companies and the "
             "insurer, <bookmark mark='f'/> and three to the delivery apps. <bookmark mark='g'/> What is left, about "
             f"{100 * parts[6][1]:.0f} cents, is yours: less than a tenth of everything that crosses the counter.",
             base=[hd, tag], steps=[VGroup(bar[i], labs[i]) for i in range(7)])

    def payback(self):
        U = R["run"]
        b = U["base"]
        years = VGroup(*[RoundedRectangle(corner_radius=0.08, width=1.5, height=1.0, stroke_width=0, fill_color=GOOD, fill_opacity=0.8)
                         for _ in range(4)]).arrange(RIGHT, buff=0.25).move_to([-1.0, 0.6, 0])
        ylab = VGroup(*[tx(f"year {i + 1}", 15, WHITE, bold=True).move_to(years[i]) for i in range(4)])
        inv = tx(f"${U['store']['invest'] / 1e6:.1f}m back after about {b['payback']:.0f} years", 22, GOOD, bold=True).move_to([0, -1.0, 0])
        q = tx(f"Wingstop says it targets a franchisee cash return of about {get('wg34.coc'):.0f}% in a new restaurant's second year", 16, GREY_B).move_to([0, -2.0, 0])
        tag = estimate_tag("the Works; Wingstop, Form 10-K for 2025", size=12)
        beat(self,
             f"<bookmark mark='a'/> At {b['profit'] / 1e3:.0f} thousand dollars a year, your "
             f"{U['store']['invest'] / 1e6:.1f} million comes back in about {b['payback']:.0f} years. <bookmark mark='b'/> "
             "Then the restaurant earns for you, for as long as the franchise lasts. Franchisors compete for good operators "
             f"on exactly this number: <bookmark mark='c'/> Wingstop tells its investors it aims for franchisees to earn about "
             f"{get('wg34.coc'):.0f} per cent of their investment back in cash in a new restaurant's second year.",
             base=[tag], steps=[VGroup(years, ylab), inv, q])

    def risks(self):
        U = R["run"]
        rows = [["", "your profit", "per dollar", "years to pay back"]]
        cols = [None]
        for name, key, col in (("a normal year", "base", GOOD), ("sales 10% lower", "drop10", BAD), ("wages 20% higher", "wage20", BAD),
                               ("twice as much through apps", "apps30", APPS), ("fees of 15% instead of 12.7%", "fee15", FR)):
            r = U[key]
            rows.append([name, k(r["profit"]), f"{100 * r['margin']:.1f}c", f"{r['payback']:.1f}"])
            cols.append([WHITE, col, col, col])
        t = table(rows, col_x=[-6.2, -1.0, 1.6, 3.8], top=1.9, row_h=0.72, size=18, colors=cols)
        tag = estimate_tag("the Works: managers and minimum crews do not shrink with sales", size=12)
        beat(self,
             "Here is what each one does to your year. <bookmark mark='a'/> A normal year, the one you planned for. "
             "<bookmark mark='b'/> Sales ten per cent lower take away about "
             f"{(U['base']['profit'] - U['drop10']['profit']) / 1e3:.0f} thousand dollars, because the managers and the minimum "
             "crew still cost the same. <bookmark mark='c'/> Wages a fifth higher take away "
             f"{(U['base']['profit'] - U['wage20']['profit']) / 1e3:.0f} thousand, nearly two-thirds of your profit, and stretch "
             f"your payback to {U['wage20']['payback']:.0f} years. <bookmark mark='d'/> Twice as many app orders cost you a "
             "little more than the fall in sales, <bookmark mark='e'/> and the higher fee a little less. If you picked wages, "
             "you have seen the shape of the business: labour is nearly a third of every dollar, and because the franchisor "
             "takes its share from sales, not from profit, every rise in costs lands on you alone.",
             base=[t[0], tag], steps=[t[1], t[2], t[3], t[4], t[5]])

    def switch(self):
        U = R["run"]
        Fr = U["franchisor"]
        tot = {100 * t: r["total"] / 1e9 for t, r in Fr.items()}
        st = {100 * t: r["stores"][-1] / 1e3 for t, r in Fr.items()}
        ch = line_chart({"ten years' profit, $bn": (tot, FR), "stores after ten years, thousands": (st, OP)}, x=(6, 18), y=(0, 12),
                        xticks=[6, 8, 10, 12, 14, 16, 18], yticks=[0, 3, 6, 9, 12], xfmt=lambda v: f"{v:.0f}%", yfmt=lambda v: f"{v:.0f}",
                        ylabel="the Works' franchisor, starting with 1,000 restaurants", width=8.0, height=4.3, center=(-1.6, -0.45),
                        nudge={"stores after ten years, thousands": -0.25})
        best = max(tot, key=tot.get)
        kk = near(tot, 100 * U["take"])
        m1 = marker(ch.ax, best, tot[best], f"best: {best:.1f}%", FR, side=UP)
        m2 = marker(ch.ax, kk, st[kk], f"{100 * U['take']:.1f}%: McDonald's take", WHITE, side=DOWN + LEFT)
        tag = estimate_tag(f"the Works: {U['pool']:.0f} would-be franchisees a year; each opens if the store pays back within their own "
                           f"patience (median {U['patience']:.0f} years)", size=12)
        beat(self,
             "<bookmark mark='a'/> Charge more and every restaurant pays you more, but each one pays back its owner more "
             "slowly, and fewer people sign up to open the next. <bookmark mark='b'/> Over ten years the network grows "
             f"fastest at low fees, and your profit is highest at about {best:.1f} per cent. At eight per cent and at sixteen "
             f"you end up with about the same, a quarter less than the best. <bookmark mark='c'/> The best fee sits close to "
             f"the {100 * U['take']:.1f} per cent McDonald's collected from its franchisees' sales in 2025. The Works had to "
             "guess how patient would-be owners are, so the match is a coincidence, not a proof; but it shows the trade. The "
             "fee is bounded by what an owner will accept to open the next store.",
             base=[ch.frame, tag], steps=[VGroup(ch.lines["stores after ten years, thousands"], ch.labels["stores after ten years, thousands"]),
                                         VGroup(ch.lines["ten years' profit, $bn"], ch.labels["ten years' profit, $bn"], m1), m2])

    def lesson(self):
        g = VGroup(tx("What Run it shows", 22, WHITE, bold=True),
                   tx("the franchisee carries the investment, the staff and the risk of a bad year", 18, OP),
                   tx("the franchisor takes a share of sales, good year or bad, on someone else's capital", 18, FR),
                   tx("wages, sales and delivery apps can each take most of an owner's margin", 18, BAD),
                   tx("the fee is bounded by what it takes to persuade the next owner to open", 18, GOOD)
                   ).arrange(DOWN, aligned_edge=LEFT, buff=0.32).move_to([0, 0.2, 0])
        tag = estimate_tag("this series' summary of the Works' franchise", size=12)
        beat(self,
             "A year on both sides of the counter teaches four things. <bookmark mark='a'/> The franchisee carries the "
             "investment, the crew and the risk of a bad year. <bookmark mark='b'/> The franchisor takes a share of sales, good "
             "year or bad, on someone else's capital. <bookmark mark='c'/> The owner's few cents can vanish with a fall in "
             "sales, a rise in wages or a shift to the apps. <bookmark mark='d'/> And the franchisor's fee is limited by one "
             "thing: someone has to want to open the next restaurant.",
             base=[tag], steps=[g[:2], g[2], g[3], g[4]])

    def sales(self):
        U = R["run"]
        bs = {100 * (x - 1): v / 1e3 for x, v in U["by_sales"].items()}
        ch = line_chart({"profit": (bs, GOOD)}, x=(-20, 20), y=(0, 700), xticks=[-20, -10, 0, 10, 20], yticks=[0, 200, 400, 600],
                        xfmt=lambda v: f"{v:+.0f}%", yfmt=lambda v: f"${v:.0f}k", ylabel="the Works' franchisee: a year's profit, by sales against normal",
                        width=8.2, height=4.3, center=(-1.4, -0.45), label_end=False)
        lo, hi = bs[near(bs, -20)], bs[near(bs, 20)]
        m1 = marker(ch.ax, -20, lo, f"20% lower: ${lo:.0f}k", BAD, side=DOWN + RIGHT)
        m2 = marker(ch.ax, 20, hi, f"20% higher: ${hi:.0f}k", GOOD, side=UP + LEFT)
        tag = estimate_tag("the Works: managers and minimum crews do not shrink with sales", size=12)
        beat(self,
             "Sales are the owner's great lever, in both directions. <bookmark mark='a'/> Twenty per cent below normal, the "
             f"restaurant makes {lo:.0f} thousand dollars: more than half the profit is gone. <bookmark mark='b'/> Twenty per cent above, "
             f"{hi:.0f} thousand, half as much again. Food, fees and apps rise and fall with sales; the managers, the minimum "
             "crew and the building do not. That is why franchisees care more than anyone about the brand's advertising and "
             "where the next restaurant opens: a new one too close takes sales from theirs.",
             base=[ch.frame, tag], steps=[VGroup(ch.lines["profit"], m1), m2])

    def bet(self):
        U = R["run"]
        g = VGroup(tx("Before you sign: which would hurt you most?", 22, WHITE, bold=True),
                   tx("A.  sales ten per cent below normal", 18, BAD),
                   tx("B.  wages a fifth higher", 18, LABC),
                   tx("C.  twice as many orders through the delivery apps", 18, APPS),
                   tx(f"D.  a fee of 15% of sales instead of {100 * U['take']:.1f}%", 18, FR)
                   ).arrange(DOWN, aligned_edge=LEFT, buff=0.32).move_to([0, 0.2, 0])
        tag = estimate_tag("the Works: one restaurant, one year", size=12)
        beat(self,
             "Before you sign, a choice. Four things could go wrong in your first year. <bookmark mark='a'/> Sales could "
             "come in ten per cent below normal. <bookmark mark='b'/> Wages could rise by a fifth. <bookmark mark='c'/> Twice "
             "as many of your orders could arrive through the delivery apps, which take a fifth of each one. "
             "<bookmark mark='d'/> Or the franchisor could charge fifteen per cent of sales instead of about thirteen. Which "
             "would hurt you most? Pause the film, pick one, and hold on to it.",
             base=[tag], steps=[g[:2], g[2], g[3], g[4]])

    def fee_choice(self):
        g = VGroup(tx("You own the brand: what fee do you set?", 22, WHITE, bold=True),
                   tx("8% of sales: owners earn their money back fast, and queue to open", 18, OP),
                   tx("12% of sales: each restaurant pays you half as much again", 18, FR),
                   tx("16% of sales: each restaurant pays you double, if anyone opens one", 18, BAD)
                   ).arrange(DOWN, aligned_edge=LEFT, buff=0.32).move_to([0, 0.2, 0])
        tag = estimate_tag("the Works: a franchisor with 1,000 restaurants, for ten years", size=12)
        beat(self,
             "Now switch sides. You own the brand, with a thousand restaurants, and you set the fee every new owner pays, as "
             "a share of sales. <bookmark mark='a'/> At eight per cent, owners earn their money back fast and queue to open. "
             "<bookmark mark='b'/> At twelve, each restaurant pays you half as much again, but fewer people sign. "
             "<bookmark mark='c'/> At sixteen, each one pays you double, if anyone still wants to open one. Which fee earns "
             "you the most over ten years? Choose before the chart appears.",
             base=[tag], steps=[g[:2], g[2], g[3]])
