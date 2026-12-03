from __future__ import annotations

from videos.industry.industry51.common import *  # noqa: F403


class Run(VoiceoverScene):
    def construct(self):
        card(self, 1, "Run it: price a health plan", "One premium for everyone. Who buys?",
             "Chapter one. Run it. You run a health plan in a town of twenty thousand people. The law says you must charge them all "
             "the same premium and take anyone who applies. Price the plan.", lit=("dollar", "change"))
        self.town()
        self.first()
        self.spiral()
        self.curves()
        self.levers()
        self.ends()
        self.lesson()

    def town(self):
        U = R["run"]
        C = U["conc"]
        people = draw.crowd(60, h=0.32, color=PATIENT, cols=20).move_to([0, 1.9, 0])
        for i in (3, 17, 41):
            people[i].set_color(OUT)
        items = [("the costliest 1% of people", 100 * C["top1"], OUT, f"{100 * C['top1']:.0f}% of the year's claims"),
                 ("the costliest 5%", 100 * C["top5"], OUT, f"{100 * C['top5']:.0f}%"),
                 ("the cheapest half", 100 * C["bottom50"], IN, f"{100 * C['bottom50']:.0f}%")]
        rows = hbars(items, max_value=40, x0=0.4, top=0.0, row=0.8, length=5.0, size=17, bar_h=0.45)
        tag = estimate_tag("the Works: a simulated town (explainer/industry/works/healthplan.py)", size=12)
        beat(self,
             f"<bookmark mark='a'/> Your town has {U['n']:,} people. Each expects to spend, on average, about "
             f"{U['mean']:,.0f} dollars a year on care, but they differ enormously. <bookmark mark='b'/> In a year, the costliest one "
             f"per cent run up about {100 * U['conc']['top1']:.0f} per cent of all the claims, <bookmark mark='c'/> the costliest five per "
             f"cent about {100 * U['conc']['top5']:.0f} per cent, <bookmark mark='d'/> and the cheapest half only "
             f"{100 * U['conc']['bottom50']:.0f} per cent. And each person knows something about which group they are likely to be in.",
             base=[tag, rows.axis], steps=[people, rows[0], rows[1], rows[2]])

    def first(self):
        U = R["run"]
        p0, p1 = U["plain"][0], U["plain"][1]
        c = stat_cards([(usd(p0["premium"]), "your premium: the town's average cost, with administration", PLAN),
                        (f"{100 * p0['share']:.0f}%", "of the town buys", PATIENT),
                        (usd(p0["avg_cost"]), "what the buyers actually cost", OUT)], y=0.6, size=40, span=12.4)
        loss = tx(f"a loss of {usd(p0['avg_cost'] - p0['premium'])} on every member", 22, OUT, bold=True).move_to([0, -1.4, 0])
        tag = estimate_tag("the Works", size=12)
        beat(self,
             f"<bookmark mark='a'/> Start by charging the town's average cost, claims plus {U['admin']:.0f} dollars of administration: "
             f"{p0['premium']:,.0f} dollars a year. <bookmark mark='b'/> At that price {100 * p0['share']:.0f} per cent of the town "
             "buys. Who? The people who expect to need it. <bookmark mark='c'/> Their average cost is "
             f"{p0['avg_cost']:,.0f} dollars, <bookmark mark='d'/> so you lose {p0['avg_cost'] - p0['premium']:,.0f} dollars on every "
             "member. The healthy stayed away.",
             base=[tag], steps=[c[0], c[1], c[2], loss])

    def spiral(self):
        U = R["run"]
        path = U["plain"]
        n = len(path) - 1
        prem = {i: x["premium"] / 1000 for i, x in enumerate(path)}
        share = {i: 100 * x["share"] for i, x in enumerate(path)}
        c1 = line_chart({"premium": (prem, PLAN)}, x=(0, n), y=(0, 14), xticks=[0, 4, 8], yticks=[0, 4, 8, 12],
                        xfmt=lambda v: f"yr {int(v)}", yfmt=lambda v: f"${v:.0f}k", ylabel="premium a year", width=4.6, height=3.4,
                        center=(-3.6, -0.6))
        c2 = line_chart({"insured": (share, PATIENT)}, x=(0, n), y=(0, 70), xticks=[0, 4, 8], yticks=[0, 20, 40, 60],
                        xfmt=lambda v: f"yr {int(v)}", yfmt=lambda v: f"{v:.0f}%", ylabel="share of the town insured", width=4.6, height=3.4,
                        center=(3.0, -0.6))
        m1 = marker(c1.ax, n, prem[n], usd(path[-1]["premium"]), PLAN, side=DOWN)
        m2 = marker(c2.ax, n, share[n], f"{share[n]:.0f}%", PATIENT, side=UP)
        tag = estimate_tag("the Works: each year's premium is last year's average cost of the buyers", size=12)
        beat(self,
             "<bookmark mark='a'/> So next year you charge what your members cost. <bookmark mark='b'/> The price goes up, the "
             "healthiest of your members leave, and the ones who stay cost more again. Year after year: "
             f"{path[0]['premium']:,.0f}, {path[1]['premium']:,.0f}, {path[2]['premium']:,.0f} dollars. <bookmark mark='c'/> Here it "
             f"settles at about {path[-1]['premium']:,.0f} dollars, with {100 * path[-1]['share']:.0f} per cent of the town insured. "
             "Economists call this adverse selection; with less to hold the healthy in, the spiral can run all the way down.",
             base=[c1.frame, c2.frame, tag], steps=[VGroup(c1.lines["premium"], c1.labels["premium"]),
                                                    VGroup(c2.lines["insured"], c2.labels["insured"]), VGroup(m1, m2)])

    def curves(self):
        U = R["run"]
        cv = U["curves"]
        dem = {100 * r["share"]: p / 1000 for p, r in cv.items() if r["share"] > 0.02}
        ac = {100 * r["share"]: r["avg_cost"] / 1000 for p, r in cv.items() if r["avg_cost"] and r["share"] > 0.02}
        ch = line_chart({"demand: the price at which this share buys": (dem, PATIENT), "average cost of those who buy": (ac, OUT)},
                        x=(0, 100), y=(0, 25), xticks=[0, 25, 50, 75, 100], yticks=[0, 5, 10, 15, 20, 25], xfmt=lambda v: f"{v:.0f}%",
                        yfmt=lambda v: f"${v:.0f}k", ylabel="$ thousand a year", xlabel="share of the town that buys", width=7.6, height=4.0,
                        center=(-1.9, -0.4), nudge={"average cost of those who buy": 0.25})
        e = U["plain"][-1]
        eq = marker(ch.ax, 100 * e["share"], e["premium"] / 1000, f"where they cross: {usd(e['premium'])}, {100 * e['share']:.0f}%", STOCK, side=RIGHT)
        L, Lb = ch.lines, ch.labels
        src = source("After Einav and Finkelstein's picture of adverse selection; the curves are the Works'", size=12)
        beat(self,
             "<bookmark mark='a'/> Here is the whole market in one picture. The blue curve is demand: lower the price and more of the "
             "town buys. <bookmark mark='b'/> The red curve is what those buyers cost on average. It slopes the same way, because "
             "the first to buy are the sickest. <bookmark mark='c'/> A market where premiums follow costs settles where the curves "
             "cross: a high price and a small, sick pool, even though most of the town would happily pay what an average person "
             "costs.",
             base=[ch.frame, src], steps=[VGroup(L["demand: the price at which this share buys"], Lb["demand: the price at which this share buys"]),
                                          VGroup(L["average cost of those who buy"], Lb["average cost of those who buy"]), eq])

    def levers(self):
        U = R["run"]
        Lv = U["levers"]
        names = {"nothing": ("do nothing", MARKET), "subsidy": (f"a subsidy of {usd(U['subsidy'])} a member", IN),
                 "mandate penalty $1,000": ("a $1,000 penalty for going without", PLAN),
                 "deductible $2,000": ("a $2,000 deductible", OUT), "narrow network": ("a narrow network", OUT),
                 "narrow network and subsidy": ("a narrow network and the subsidy", IN)}
        order = ["nothing", "mandate penalty $1,000", "subsidy", "narrow network and subsidy", "deductible $2,000", "narrow network"]
        items = [(names[k][0], 100 * Lv[k]["share"], names[k][1], f"{100 * Lv[k]['share']:.0f}% at {usd(Lv[k]['premium'])}") for k in order]
        rows = hbars(items, max_value=100, x0=0.2, top=1.9, row=0.66, length=5.0, size=16, bar_h=0.4)
        hd = tx("Where the market settles: share of the town insured, at what premium", 21, WHITE, bold=True).to_edge(UP, buff=0.4)
        tag = estimate_tag("the Works", size=12)
        beat(self,
             "<bookmark mark='a'/> What holds the healthy in? <bookmark mark='b'/> A penalty for going without helps a little. "
             f"<bookmark mark='c'/> A subsidy of {U['subsidy']:,.0f} dollars a member helps a lot: {100 * Lv['subsidy']['share']:.0f} per "
             f"cent insured at a premium of {Lv['subsidy']['premium']:,.0f}. <bookmark mark='d'/> Add a narrow network of cheaper "
             "hospitals and the premium falls further. <bookmark mark='e'/> But a high deductible, <bookmark mark='f'/> or a narrow "
             "network alone, drives the healthy away: they lose value, and the sick still buy.",
             base=[rows.axis, hd, tag], steps=[rows[0], rows[1], rows[2], rows[3], rows[4], rows[5]])

    def ends(self):
        U = R["run"]
        a = U["after"]
        T = R["traffic"]
        c = stat_cards([(f"{100 * U['helped'][-1]['share']:.0f}% to {100 * a[-1]['share']:.0f}%", "insured, when the subsidy ends", OUT),
                        (f"{usd(U['helped'][-1]['premium'])} to {usd(a[-1]['premium'])}", "the premium", PLAN)], y=1.2, size=34, span=10)
        real = VGroup(tx("2026, the real market: enhanced federal subsidies expired at the end of 2025", 17, WHITE, bold=True),
                      tx(f"average premium before the tax credit: ${T['prem25']:.0f} a month in 2025, ${T['prem']:.0f} in 2026", 16, PLAN),
                      tx(f"plan selections: {T['sel25']:.1f} million in 2025, {T['sel']:.1f} million in 2026", 16, PATIENT)
                      ).arrange(DOWN, aligned_edge=LEFT, buff=0.15).move_to([0, -1.3, 0])
        src = source("The Works; CMS, Health Insurance Exchanges 2026 Open Enrollment Report (Table 5 and key findings); Centene, Form 10-K for 2025", size=12)
        beat(self,
             "<bookmark mark='a'/> Now take the subsidy away. In the Works, the share insured falls from "
             f"{100 * U['helped'][-1]['share']:.0f} to {100 * a[-1]['share']:.0f} per cent, and the premium of those who remain rises "
             f"from {U['helped'][-1]['premium']:,.0f} to {a[-1]['premium']:,.0f} dollars. <bookmark mark='b'/> This is not only a "
             "model. America's enhanced subsidies for individual plans expired at the end of 2025. The average premium before the tax "
             f"credit rose from {T['prem25']:.0f} to {T['prem']:.0f} dollars a month, and sign-ups fell from {T['sel25']:.1f} to "
             f"{T['sel']:.1f} million; insurers warned that the people left would be sicker.",
             base=[src], steps=[c, real])

    def lesson(self):
        lines = [("one premium for everyone attracts the people who need it most", OUT),
                 ("so premiums follow the sick, and the healthy leave", PLAN),
                 ("subsidies and penalties hold the healthy in", IN),
                 ("an insurer's real product is the pool it manages to keep", PATIENT)]
        g = VGroup(*[tx(t, 20, c, bold=True) for t, c in lines]).arrange(DOWN, aligned_edge=LEFT, buff=0.42).move_to([0, -0.1, 0])
        tag = estimate_tag("this series' reading of the Works", size=12)
        beat(self,
             "So: <bookmark mark='a'/> one premium for everyone attracts the people who need it most. <bookmark mark='b'/> Premiums "
             "follow the sick, and the healthy leave. <bookmark mark='c'/> Subsidies and penalties hold the healthy in. "
             "<bookmark mark='d'/> And an insurer's real product, in this series' reading, is the pool it manages to keep.",
             base=[head("Run it: price a health plan"), tag], steps=list(g))
