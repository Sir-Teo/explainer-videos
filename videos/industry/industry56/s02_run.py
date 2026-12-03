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
             "<bookmark mark='a'/> Take electrolysers, the machines that split water into hydrogen. To keep the arithmetic "
             "honest, this film runs it on the Works: the series' model companies and technologies, built in code, with every "
             f"assumption written down and given a range. In the Works an electrolyser costs {T['cost']:,.0f} dollars a kilowatt "
             f"today, about {T['cum']:.0f} gigawatts have ever been built, and each doubling of that total cuts the cost by "
             f"{T['rate']:.0f} per cent. <bookmark mark='b'/> Suppose hydrogen from it could compete, without help, once the "
             f"machine costs {T['target']:,.0f} dollars. <bookmark mark='c'/> On that curve it gets there after about "
             f"{T['parity']:.0f} gigawatts, more than a hundred times what exists. <bookmark mark='d'/> Until then someone has to "
             f"pay the difference on every machine sold: the shaded area, about {T['buydown']:.0f} billion dollars. Economists "
             "call it the learning investment, the price of buying a technology down its curve until it can stand alone.",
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
             "<bookmark mark='a'/> Work out the shaded area for each, and the four bills differ less than the technologies do. "
             f"Small reactors are the cheapest to carry, about {U['techs'][3]['buydown']:.0f} billion dollars, if they learn as "
             "assumed; the other three cost between "
             f"{min(t['buydown'] for t in U['techs'][:3]):.0f} and {max(t['buydown'] for t in U['techs'][:3]):.0f} billion "
             f"each. <bookmark mark='b'/> All four together would take about {U['total']:.0f} billion, and you have "
             f"{U['budget']:.0f}. So you must choose. Spread the money across all four, so that each moves some way down its "
             "curve? Or back one or two, and if so, which? Pause the film here and make your choice; the next minute shows what "
             "each plan buys.",
             base=[rows.axis, hd, tag], steps=[rows, note])

    def equal(self):
        P = R["run"]["plans"]["equal"]
        items = [(o["name"], 100 * o["share"], TECH_COL[o["name"]], f"{100 * o['share']:.0f}% of the way; cost {usd(o['cost'])}") for o in P]
        rows = hbars(items, max_value=110, x0=-0.4, top=1.6, row=0.9, length=5.0, size=17, bar_h=0.5)
        hd = tx("Split evenly: $25bn each", 21, WHITE, bold=True).to_edge(UP, buff=0.6)
        tag = estimate_tag("the Works: share of the gap between today's cost and parity that the money closes", size=12)
        beat(self,
             "<bookmark mark='a'/> If you spread it evenly, a quarter to each, nothing gets there. <bookmark mark='b'/> Small "
             "reactors come closest, almost all the way; electrolysers about two-thirds; batteries and offshore wind about a "
             "third. Four technologies are subsidized and none of them can stand alone yet, so next year the bill starts again, "
             "and every machine sold in the meantime still needs its gap paid.",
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
             "<bookmark mark='a'/> If you backed one or two, your money did something. <bookmark mark='b'/> Small reactors and "
             "batteries together cost about eighty-four billion, and both reach parity, the point where they compete with no "
             "help. <bookmark mark='c'/> Offshore wind and small reactors, about ninety-eight. <bookmark mark='d'/> Or all of it "
             "on electrolysers, which reach parity with thirty billion to spare. With money that cannot buy everything, the "
             "cheapest learning investments go first, and those are the technologies early on steep curves with a small gap to "
             "close. A curve that is steep but long, like offshore wind's slow one, eats the budget.",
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
             "<bookmark mark='a'/> Solar has already paid its learning investment, and the data show roughly how much. Multiply "
             "each year's new capacity by that year's module price, and the world has spent about "
             f"{U['hist_spend']:.0f} billion dollars on modules since 1975, in today's money. <bookmark mark='b'/> About "
             "two-thirds of it was paid above the price modules sell for now: that was the cost of learning, and it was paid by "
             "electricity customers, taxpayers and investors in many countries, Germany, Japan, China and America among them. "
             f"<bookmark mark='c'/> Half of all the money had been spent by {U['hist_half']}, when panels still cost several "
             "times today's price. The first buyers paid the most and got the least; everyone after them got the curve.",
             base=[tag], steps=list(c))

    def lesson_(self):
        lesson(self, "Run it: buy a technology down its curve",
               [("subsidy pays the gap between cost and the price that competes", COST),
                ("the cheapest to buy down: steep curves, early, a small gap", H2),
                ("spread thin, money carries nothing to parity", GREY_A),
                ("and it all rests on a learning rate no one knows in advance", NUC)],
               "What the game teaches: <bookmark mark='a'/> a subsidy pays the gap between today's cost and the price that "
               "competes, <bookmark mark='b'/> so the cheapest technologies to carry are early on steep curves, with a small gap "
               "to close. <bookmark mark='c'/> Spread thin, money carries nothing all the way. <bookmark mark='d'/> And every "
               "choice rests on a learning rate nobody knows in advance, which is why the next chapter measures the real ones.",
               tag="this series' reading of the Works")
