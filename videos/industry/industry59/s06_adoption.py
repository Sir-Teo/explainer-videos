from __future__ import annotations

from videos.industry.industry59.common import *  # noqa: F403


class Adoption(VoiceoverScene):
    def construct(self):
        card(self, 5, "Adoption and the cost curve", "What turns a curiosity into a market?",
             "Chapter five. Adoption and the cost curve. A new product spreads along an S-curve, Part 7's subject, and the "
             "curve is bent by cost, Part 4's.", lit=("unit", "cost"))
        self.scurve()
        self.costs()
        self.mass()
        self.chasm()
        self.lesson_()

    def scurve(self):
        from explainer.industry.works import lifecycle as L
        from videos.industry.industry59.compute import market
        m = market()
        ser = {"market size": ({float(t): 100 * L.demand_scale(m, t) / m.a_max for t in range(0, 41)}, CORE)}
        ch = line_chart(ser, x=(0, 40), y=(0, 100), xticks=[0, 10, 20, 30, 40], yticks=[0, 25, 50, 75, 100],
                        xfmt=lambda v: f"year {v:.0f}", yfmt=lambda v: f"{v:.0f}%", ylabel="the Works' market, share of its full size",
                        width=8.2, height=4.2, center=(-1.0, -0.4))
        tag = estimate_tag("the Works' S-curve (lifecycle.demand_scale); Part 7 on diffusion", size=12)
        beat(self,
             "<bookmark mark='a'/> In the Works, demand follows an S-curve: slow at first, while the product is crude and "
             "dear and only enthusiasts buy, then fast, then levelling off as most of the people who will ever want it have "
             "it. The crowd of entrants arrives on the steep part, and the shakeout comes as the curve flattens.",
             base=[ch.frame, tag], steps=[ch.lines["market size"]])

    def costs(self):
        A = R["adoption"]["cost"]
        pick = ["Space Shuttle", "Atlas V", "Electron", "Falcon 9", "Falcon Heavy"]
        cols = {"Space Shuttle": OLD, "Atlas V": OLD, "Electron": NEW, "Falcon 9": SPX, "Falcon Heavy": SPX}
        items = [(f"{v} ({A[v][0]})", A[v][1], cols[v], f"${A[v][1]:,.0f}") for v in pick if v in A]
        rows = hbars(items, max_value=70000, x0=0.4, top=1.7, row=0.78, length=5.4, size=17, bar_h=0.45)
        hd = tx("Cost of a launch to low Earth orbit per kilogram of capacity (first-launch year)", 20, WHITE, bold=True).to_edge(UP, buff=0.6)
        fit(hd)
        src = source("Roberts, CSIS Aerospace Security (2022), via Our World in Data (inflation-adjusted dollars)", size=12)
        beat(self,
             f"<bookmark mark='a'/> Space shows the cost curve at work. The Space Shuttle cost about "
             f"${A['Space Shuttle'][1]:,.0f} for each kilogram it could lift to low orbit. <bookmark mark='b'/> The Atlas V, a "
             "conventional rocket thrown away after each flight, cost far less. <bookmark mark='c'/> Rocket Lab's small "
             "Electron costs more per kilogram than either big rocket, because a small rocket spreads its fixed costs over "
             "fewer kilograms. <bookmark mark='d'/> And SpaceX's Falcon 9 and Falcon Heavy, rockets whose first stages land "
             f"and fly again, brought it down to ${A['Falcon 9'][1]:,.0f} and then ${A['Falcon Heavy'][1]:,.0f}. Each step down the cost curve opened "
             "the market to customers who could not have paid the step before.",
             base=[rows.axis, hd, src], steps=[rows[0], rows[1], rows[2], VGroup(rows[3], rows[4])])

    def mass(self):
        P = R["adoption"]["pay"]
        S = R["space"]
        last = S["last"]
        ser = {"payload put into orbit": ({float(y): v for y, v in P.items() if y < last}, CORE),
               "of which by SpaceX": ({float(y): S["spx_pay"].get(y, 0) for y in P if y < last}, SPX)}
        ch = line_chart(ser, x=(2000, last - 1), y=(0, 3600), xticks=[2000, 2005, 2010, 2015, 2020, 2025], yticks=[0, 1000, 2000, 3000],
                        xfmt=lambda v: f"{int(v)}", yfmt=lambda v: f"{v:,.0f}t", ylabel="payload mass put into orbit a year, tonnes",
                        width=8.2, height=4.4, center=(-1.0, -0.35), nudge={"of which by SpaceX": -0.15})
        src = source("GCAT (CC BY 4.0): payload mass of orbital attempts by year, and of flights named Starlink; this series' sums", size=12)
        beat(self,
             "<bookmark mark='a'/> And the market followed the cost. For twenty years the world put a few hundred to a "
             f"thousand tonnes a year into orbit. In 2025, about {P[2025]:,.0f} tonnes, <bookmark mark='b'/> "
             + ("most" if S['spx_pay'][2025] > P[2025] / 2 else "many") + " of them by SpaceX, and "
             + ("most" if S['starlink_pay'][2025] > S['spx_pay'][2025] / 2 else "many") + " of those on flights carrying its "
             "own Starlink satellites. Cheaper launch made new customers, and the largest new "
             "customer was the launcher itself.",
             base=[ch.frame, src], steps=[VGroup(ch.lines["payload put into orbit"], ch.labels["payload put into orbit"]),
                                          VGroup(ch.lines["of which by SpaceX"], ch.labels["of which by SpaceX"])])

    def chasm(self):
        lines = [("enthusiasts buy first, whatever it costs", NEW),
                 ("the mass market waits for a product that just works, at a price", CORE),
                 ("between them, many young firms run out of money: 'the chasm'", DEAD),
                 ("the cost curve is how a product crosses it", LIVE)]
        lines_beat(self,
                   "<bookmark mark='a'/> Marketers have a name for the hard part. Enthusiasts buy first, whatever it costs. "
                   "<bookmark mark='b'/> The mass market waits for a product that simply works, at a price it will pay. "
                   "<bookmark mark='c'/> Between them is a gap, Geoffrey Moore's chasm, in which many young firms run out of "
                   "money. <bookmark mark='d'/> The cost curve is how a product crosses it.",
                   lines, "this series' summary, after Moore, Crossing the Chasm (1991), and Parts 4 and 7")

    def lesson_(self):
        lesson(self, "Adoption and the cost curve",
               [("demand follows an S-curve; entrants crowd the steep part", CORE),
                ("the cost curve bends it: launch fell from $65,000 to under $3,000 a kilogram", SPX),
                ("cheaper launch made new customers, the launcher's own above all", NEW),
                ("young firms die in the gap between enthusiasts and the mass market", DEAD)],
               "In short: <bookmark mark='a'/> demand follows an S-curve, and the entrants crowd its steep part. "
               "<bookmark mark='b'/> The cost curve bends it: launch fell from about sixty-five thousand dollars a kilogram to "
               "under three thousand. <bookmark mark='c'/> Cheaper launch made new customers, the launcher's own above all. "
               "<bookmark mark='d'/> And young firms die in the gap between the enthusiasts and the mass market.")
