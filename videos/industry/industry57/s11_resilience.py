from __future__ import annotations

from videos.industry.industry57.common import *  # noqa: F403


class Resilience(VoiceoverScene):
    def construct(self):
        card(self, 9, "Who pays for the spare", "Why does the market buy less resilience than society wants?",
             "Chapter nine. Who pays for the spare. Chapter four showed why chokepoints form. This chapter shows why, left "
             "alone, they stay.", lit=("dollar", "moat"))
        self.private()
        self.social()
        self.odds()
        self.answers()
        self.table_()
        self.lesson_()

    def private(self):
        F = R["firms"]
        lines = VGroup(tx(f"a {F['p']:.0f}% chance a year that the plant stops for {R['run']['days']} days", 19, SHOCK, bold=True),
                       tx(f"the fuel-line maker loses about ${F['own']:.1f}bn a day of its own margin", 19, STOCK, bold=True),
                       tx(f"so a second source saves it {bn(F['res']['private'], 1)} a year on average", 19, STOCK, bold=True),
                       tx(f"and costs {bn(F['cost'])} a year: it does without", 19, GREY_A, bold=True)
                       ).arrange(DOWN, aligned_edge=LEFT, buff=0.38).move_to([0, 0.2, 0])
        for m in lines:
            fit(m)
        tag = estimate_tag("the Works (world.resilience): this series' assumptions", size=12)
        beat(self,
             f"<bookmark mark='a'/> Take the fuel-line maker in the Works. There is a {F['p']:.0f} per cent chance each year that "
             "its resin supplier stops for ninety days. <bookmark mark='b'/> If it does, the fuel-line maker loses its own "
             f"margin, the profit on the lines it cannot make: about {F['own']:.1f} billion dollars a day. <bookmark mark='c'/> "
             "Multiply the chance by the loss, and a second supplier would save it, on average, a little under a billion a "
             f"year. <bookmark mark='d'/> It costs {F['cost']:.0f} billion. A sensible manager does without, and would be "
             "right to, by the only sums the firm is asked to do.",
             base=[tag], steps=list(lines))

    def social(self):
        F = R["firms"]
        items = [("the cost of a second source", F["cost"], STOCK, bn(F["cost"], 1)),
                 ("what it saves the fuel-line maker", F["res"]["private"], SHOCK, bn(F["res"]["private"], 1)),
                 ("what it saves everyone, car makers included", F["res"]["social"], SAFE, bn(F["res"]["social"], 1))]
        rows = hbars(items, max_value=17, x0=0.6, top=1.4, row=1.0, length=5.0, size=18, bar_h=0.55)
        hd = tx("A second source, a year, in the Works", 21, WHITE, bold=True).to_edge(UP, buff=0.6)
        tag = estimate_tag("the Works; car makers' loss taken as 40% of a day's car sales", size=12)
        beat(self,
             "<bookmark mark='a'/> Now count everyone. <bookmark mark='b'/> The fuel-line maker's own saving is small. "
             "<bookmark mark='c'/> But when it runs out of fuel lines, the car makers downstream stop too, and they lose far "
             f"more: counting them, the spare saves about {F['res']['social']:.0f} billion dollars a year on average. The "
             "second source is worth buying for the economy and not for the firm that has to buy it. Economists call a cost "
             "that falls on people outside the deal an externality; here it is the car makers' lost output, and nobody sends "
             "the fuel-line maker the bill.",
             base=[rows.axis, hd, tag], steps=list(rows))

    def odds(self):
        F = R["firms"]
        c = stat_cards([(f"{F['p_firm']:.1f}%", "the yearly chance of an outage at which the fuel-line maker would buy the spare", SHOCK),
                        (f"{F['p_all']:.2f}%", "the chance at which it is worth buying for everyone", SAFE)], y=0.6, size=44, span=11.0)
        tag = estimate_tag("the Works: cost / (days x daily loss); this series' assumptions", size=12)
        beat(self,
             "<bookmark mark='a'/> Turn it round. At what chance of an outage does the spare pay? For the fuel-line maker, "
             f"only if its supplier has more than about a {F['p_firm']:.1f} per cent chance a year of a ninety-day stop. "
             f"<bookmark mark='b'/> For everyone together, at about {F['p_all']:.2f} per cent: once in three centuries. Between "
             "those two numbers lies every risk the market leaves uncovered, and nobody can estimate the chance of a fire or a "
             "war to the nearest per cent.",
             base=[tag], steps=list(c))

    def answers(self):
        lines = VGroup(tx("contracts: car makers pay suppliers to hold stock or dual-source", 19, SAFE, bold=True),
                       tx("visibility: map the tiers, so buyers know what they share", 19, NODE, bold=True),
                       tx("stockpiles: states hold reserves, as they already do of oil", 19, STOCK, bold=True),
                       tx("subsidy: pay for the second plant, as the chip and battery laws did", 19, CHIP, bold=True)
                       ).arrange(DOWN, aligned_edge=LEFT, buff=0.38).move_to([0, 0.2, 0])
        for m in lines:
            fit(m)
        tag = estimate_tag("this series' reading, after Elliott, Golub and Leduc (2022)", size=12)
        beat(self,
             "<bookmark mark='a'/> There are four ways to close the gap. Contracts: the car maker, who bears the loss, pays the "
             "supplier to keep stock or a second source. <bookmark mark='b'/> Visibility: map the tiers, so buyers know which "
             "plants they share. <bookmark mark='c'/> Stockpiles: governments already keep reserves of oil, and could keep "
             "critical minerals the same way. <bookmark mark='d'/> And subsidy: pay for the second plant outright, which is what America's chip and "
             "battery laws did, at a price chapter eight measured.",
             base=[tag], steps=list(lines))

    def table_(self):
        T = R["table"]
        rows = [["stage", "product", "where", "share", "source"],
                ["mining", "gallium (primary)", "China", f"{T['ga']:.0f}%", "USGS, 2025"],
                ["mining", "natural graphite", "China", f"{T['gr']:.0f}%", "USGS, 2025"],
                ["mining", "cobalt", "Congo (Kinshasa)", f"{T['co']:.0f}%", "USGS, 2025"],
                ["mining", "rare earths", "China", f"{T['ree']:.0f}%", "USGS, 2025"],
                ["manufacturing", "solar panels, every stage", "China", f"{T['pv']:.0f}%+", "IEA, 2021"],
                ["tools", "EUV lithography", "ASML (Netherlands)", "100%", "ASML 20-F, 2025"],
                ["ingredients", "active drug ingredients for the US", "abroad", f"{get('fda57.abroad'):.0f}% of plants", "FDA, 2019"]]
        t = ctable(rows, col_x=[-5.8, -3.8, -0.2, 2.4, 4.2], top=2.4, row_h=0.6, size=15, colors=[GREY_A, WHITE, SHOCK, STOCK, GREY_B])
        hd = tx("The chokepoint table", 21, WHITE, bold=True).to_edge(UP, buff=0.25)
        src = source("USGS Mineral Commodity Summaries 2026; IEA and ASML via Parts 56 and 15; FDA testimony, 2019", size=12)
        beat(self,
             "<bookmark mark='a'/> Gather the film's evidence into one table: the stage, the product, where it is concentrated, "
             "the share and the source. <bookmark mark='b'/> It is not complete; no public source maps every "
             "stage, and the companies that know their own tiers rarely publish them. Read it with chapter one's lesson: a "
             "share says how big the hole would be; the stocks and the substitutes behind it say how long anyone would have to "
             "fill it.",
             base=[hd, src], steps=[t[0], t[1:]])

    def lesson_(self):
        lesson(self, "Who pays for the spare",
               [("a second source is worth more to the economy than to its buyer", SAFE),
                ("so markets build fewer spares than society would", SHOCK),
                ("contracts, maps, stockpiles and subsidies close the gap", NODE),
                ("each at a cost someone has to choose to pay", STOCK)],
               "So: <bookmark mark='a'/> a second source is worth more to the economy than to the firm that buys it. "
               "<bookmark mark='b'/> So markets build fewer spares than society would choose. <bookmark mark='c'/> Contracts, "
               "maps, stockpiles and subsidies close the gap, <bookmark mark='d'/> each at a cost that somebody has to decide "
               "to pay.")
