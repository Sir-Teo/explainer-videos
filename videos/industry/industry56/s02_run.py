from __future__ import annotations

from videos.industry.industry56.common import *  # noqa: F403


class Run(VoiceoverScene):
    def construct(self):
        card(self, 1, "Run it: buy a technology down its curve", "If you had a hundred billion dollars of subsidy, where would it go?",
             "Chapter one. Run it. You have a hundred billion dollars to help new energy technologies down their learning curves. "
             "Each dollar pays the gap between what a technology costs today and the price at which it could compete on its own. "
             "Spend it where it buys the most.", lit=("cost", "change"))
        self.rule()
        self.four()
        self.buydown()
        self.equal()
        self.choose()
        self.nolearn()
        self.history()
        self.lesson_()

    def rule(self):
        T = R["run"]["techs"][2]
        ser = {"cost": ({q: c for q, c in T["curve"]}, H2)}
        qmax = T["curve"][-1][0]
        ch = line_chart(ser, x=(0, 600), y=(0, 2200), xticks=[0, 100, 200, 300, 400, 500, 600], yticks=[0, 500, 1000, 1500, 2000],
                        xfmt=lambda v: f"{v:.0f} GW", yfmt=lambda v: f"${v:,.0f}", ylabel="electrolyser cost, US$ per kW",
                        xlabel="electrolysers built, cumulative", width=8.4, height=4.2, center=(-0.6, -0.35))
        tgt = hline(ch.ax, T["target"], 0, 600, color=GOOD, text=f"competes at ${T['target']:,.0f}")
        par = marker(ch.ax, T["parity"], T["target"], f"parity at {T['parity']:.0f} GW", GOOD, side=UP)
        pts = [ch.ax.c2p(q, c) for q, c in T["curve"] if q <= T["parity"]] + [ch.ax.c2p(T["parity"], T["target"]), ch.ax.c2p(T["cum"], T["target"])]
        area = Polygon(*pts, stroke_width=0, fill_color=COST, fill_opacity=0.35)
        lab = tx(f"the subsidy needed: {bn(T['buydown'])}", 17, COST, bold=True).move_to(ch.ax.c2p(160, 1500))
        tag = estimate_tag("the Works (explainer/industry/works/transition.py): this series' assumptions", size=12)
        _ = qmax
        beat(self,
             f"<bookmark mark='a'/> Take electrolysers, the machines that split water into hydrogen. In the Works one costs "
             f"{T['cost']:,.0f} dollars a kilowatt today, and about {T['cum']:.0f} gigawatts have ever been built. Each doubling "
             f"cuts the cost by {T['rate']:.0f} per cent. <bookmark mark='b'/> Suppose it competes, without help, at "
             f"{T['target']:,.0f} dollars. <bookmark mark='c'/> Then it reaches that price after about {T['parity']:.0f} gigawatts. "
             "<bookmark mark='d'/> Someone has to pay the difference on every machine until then: the shaded area, about "
             f"{T['buydown']:.0f} billion dollars. Economists call it the learning investment.",
             base=[ch.frame, tag], steps=[ch.lines["cost"], tgt, par, VGroup(area, lab)])

    def four(self):
        U = R["run"]
        rows = [["the Works' technology", "cost today", "competes at", "built so far", "learning rate"]]
        for t in U["techs"]:
            u = "kWh" if "kWh" in t["unit"] else "kW"
            rows.append([t["name"], f"${t['cost']:,.0f}/{u}", f"${t['target']:,.0f}/{u}", f"{t['cum']:,g} {'GWh' if u == 'kWh' else 'GW'}",
                         f"{t['rate']:.0f}%"])
        t = ctable(rows, col_x=[-6.2, -2.6, -0.4, 1.9, 4.4], top=1.6, row_h=0.72, size=18, colors=[WHITE, COST, GOOD, WIND, SOLAR])
        tag = estimate_tag("the Works: this series' assumptions, each with a range in the Register", size=12)
        beat(self,
             "<bookmark mark='a'/> The Works offers four candidates; solar and onshore wind already compete in most places and "
             "need nothing. <bookmark mark='b'/> Offshore wind: about twenty-five per cent too expensive, already built at "
             "scale, learning slowly. <bookmark mark='c'/> Grid batteries: a third too expensive, learning fast. "
             "<bookmark mark='d'/> Electrolysers: four times too expensive, but barely started. <bookmark mark='e'/> Small "
             "nuclear reactors: two-thirds too expensive, almost none built, and nobody knows how fast they would learn.",
             base=[t[0], tag], steps=list(t[1:]))

    def buydown(self):
        U = R["run"]
        items = [(t["name"], t["buydown"], TECH_COL[t["name"]], bn(t["buydown"])) for t in U["techs"]]
        rows = hbars(items, max_value=90, x0=-0.4, top=1.6, row=0.9, length=6.0, size=18, bar_h=0.5)
        hd = tx("What it costs to carry each to parity", 21, WHITE, bold=True).to_edge(UP, buff=0.6)
        note = tx(f"all four: {bn(U['total'])}; your budget: {bn(U['budget'], 0)}", 19, COST, bold=True).to_edge(DOWN, buff=1.0)
        tag = estimate_tag("the Works", size=12)
        beat(self,
             f"<bookmark mark='a'/> Here is each learning investment. Offshore wind, about {U['techs'][0]['buydown']:.0f} billion "
             f"dollars; grid batteries {U['techs'][1]['buydown']:.0f}; electrolysers {U['techs'][2]['buydown']:.0f}; small reactors "
             f"{U['techs'][3]['buydown']:.0f}, if they learn as assumed. <bookmark mark='b'/> All four together would take "
             f"{U['total']:.0f} billion. You have {U['budget']:.0f}.",
             base=[rows.axis, hd, tag], steps=[rows, note])

    def equal(self):
        P = R["run"]["plans"]["equal"]
        items = [(o["name"], 100 * o["share"], TECH_COL[o["name"]], f"{100 * o['share']:.0f}% of the way; cost {usd(o['cost'])}") for o in P]
        rows = hbars(items, max_value=110, x0=-0.4, top=1.6, row=0.9, length=5.0, size=17, bar_h=0.5)
        hd = tx("Split evenly: $25bn each", 21, WHITE, bold=True).to_edge(UP, buff=0.6)
        tag = estimate_tag("the Works: share of the gap between today's cost and parity that the money closes", size=12)
        beat(self,
             "<bookmark mark='a'/> Split it evenly and nothing gets there. <bookmark mark='b'/> Small reactors come closest, "
             f"{100 * P[3]['share']:.0f} per cent of the way; electrolysers {100 * P[2]['share']:.0f}; batteries and offshore "
             "wind about a third. Four technologies subsidized, none able to stand alone.",
             base=[rows.axis, hd, tag], steps=[VGroup(), rows])

    def choose(self):
        P = R["run"]["plans"]
        rows = [["your plan", "reaches parity", "left behind"]]
        for k in ("reactors and batteries", "offshore wind and reactors", "all on electrolysers"):
            done = [o["name"] for o in P[k] if o["parity"]]
            rest = [o["name"] for o in P[k] if not o["parity"]]
            rows.append([k, ", ".join(done), ", ".join(rest)])
        t = ctable(rows, col_x=[-6.4, -2.4, 1.6], top=1.4, row_h=0.85, size=17, colors=[WHITE, GOOD, GREY_B])
        tag = estimate_tag("the Works", size=12)
        beat(self,
             "<bookmark mark='a'/> Concentrate instead. <bookmark mark='b'/> Small reactors and batteries together cost about "
             "eighty-four billion and both reach parity. <bookmark mark='c'/> Or offshore wind and small reactors, about "
             "ninety-eight. <bookmark mark='d'/> Or all of it on electrolysers, which reach parity with thirty billion to "
             "spare. With money that cannot buy everything, the cheapest learning investments go first, and those are the "
             "technologies early on steep curves with a small gap to close.",
             base=[t[0], tag], steps=list(t[1:]))

    def nolearn(self):
        U = R["run"]
        c = stat_cards([(bn(U["techs"][3]["buydown"]), "small reactors' learning investment at 8% a doubling", NUC),
                        ("no limit", "if they learn nothing at all", COST)], y=0.6, size=40, span=11.0)
        tag = estimate_tag("the Works", size=12)
        beat(self,
             "<bookmark mark='a'/> But everything depends on the learning rate, which nobody can know in advance. At eight per "
             f"cent a doubling, small reactors need {U['techs'][3]['buydown']:.0f} billion dollars. <bookmark mark='b'/> If they "
             "learn nothing, no amount of money brings them to parity: you only pay the gap forever. Chapter two looks at what "
             "the real curves have been.",
             base=[tag], steps=list(c))

    def history(self):
        U = R["run"]
        c = stat_cards([(bn(U["hist_spend"], 0), "spent on solar modules worldwide, 1975-2025, at each year's price", SOLAR),
                        (bn(U["hist_learn"], 0), "of it above 2025's price: solar's learning investment", COST),
                        (str(U["hist_half"]), "the year by which half of it had been spent", WIND)], y=0.5, size=40, span=12.4)
        tag = estimate_tag("this series' arithmetic on IRENA's and Nemet's prices and capacity (inflation-adjusted, via OWID)", size=12)
        beat(self,
             "<bookmark mark='a'/> Solar has already paid its learning investment, and the data show how much. Multiply each "
             "year's new capacity by that year's module price, and the world has spent about "
             f"{U['hist_spend']:.0f} billion dollars on modules since 1975, in today's money. <bookmark mark='b'/> About "
             f"{U['hist_learn']:.0f} billion of that was paid above the price modules sell for now: the cost of learning. In "
             "this series' reading it was borne by electricity customers, taxpayers and investors in many countries, "
             "Germany, Japan, China and America among them. "
             f"<bookmark mark='c'/> Half of all the money had been spent by {U['hist_half']}, when panels still cost several "
             "times today's price.",
             base=[tag], steps=list(c))

    def lesson_(self):
        lesson(self, "Run it: buy a technology down its curve",
               [("subsidy pays the gap between cost and the price that competes", COST),
                ("the cheapest to buy down: steep curves, early, a small gap", H2),
                ("spread thin, money carries nothing to parity", GREY_A),
                ("and it all rests on a learning rate no one knows in advance", NUC)],
               "So: <bookmark mark='a'/> subsidy pays the gap between today's cost and the price that competes. "
               "<bookmark mark='b'/> The cheapest technologies to carry are early on steep curves, with a small gap to close. "
               "<bookmark mark='c'/> Spread thin, money carries nothing all the way. <bookmark mark='d'/> And every choice rests "
               "on a learning rate nobody knows in advance.", tag="this series' reading of the Works")
