from __future__ import annotations

from videos.industry.industry56.common import *  # noqa: F403


class System(VoiceoverScene):
    def construct(self):
        card(self, 7, "The system", "What does the cost per megawatt-hour leave out?",
             "Chapter seven. The system. A levelized cost prices a power plant on its own. A grid has to match supply to demand "
             "every second, through every night and every still week, and that has its own cost.", lit=("make", "change"))
        self.capacity()
        self.generation()
        self.rooftops()
        self.seasons()
        self.missing()
        self.lesson_()

    def capacity(self):
        cap = R["system"]["cap"]
        items = [("natural gas", cap["Natural Gas"], GAS), ("solar (with rooftops)", cap["Estimated Total Solar"], SOLAR),
                 ("coal", cap["Coal"], COAL), ("wind", cap["Wind"], WIND), ("nuclear", cap["Nuclear"], NUC),
                 ("hydro", cap["Hydroelectric Conventional"], HYDRO)]
        rows = hbars([(n, v, c, f"{v:,.0f} GW") for n, v, c in items], max_value=560, x0=-0.4, top=1.9, row=0.66, length=6.0,
                     size=17, bar_h=0.4)
        hd = tx("America's generating capacity, 2025 (net summer)", 21, WHITE, bold=True).to_edge(UP, buff=0.5)
        src = source("EIA, Electric Power Annual 2025, Table 4.3 (solar includes estimated small-scale capacity)", size=12)
        beat(self,
             "<bookmark mark='a'/> Start with what America has. In 2025 gas plants were still by far the largest kind of "
             f"capacity, about {cap['Natural Gas']:.0f} gigawatts. <bookmark mark='b'/> Solar, counting rooftops, had become the "
             "second: more than coal, more than wind, and about twice nuclear. Fifteen years ago it barely registered.",
             base=[rows.axis, hd, src], steps=[rows[:1], rows[1:]])

    def generation(self):
        g = R["system"]["gen"]
        items = [("natural gas", g["Natural Gas"], GAS), ("nuclear", g["Nuclear"], NUC), ("coal", g["Coal"], COAL),
                 ("wind and other renewables", g["Renewable Sources Excluding Hydroelectric and Solar"], WIND),
                 ("solar (with rooftops)", g["Estimated Total Solar"], SOLAR), ("hydro", g["Hydroelectric Conventional"], HYDRO)]
        rows = hbars([(n, v, c, f"{v:,.0f} TWh") for n, v, c in items], max_value=2000, x0=-0.4, top=1.9, row=0.66, length=6.0,
                     size=17, bar_h=0.4)
        hd = tx("America's electricity generated, 2025", 21, WHITE, bold=True).to_edge(UP, buff=0.5)
        src = source("EIA, Electric Power Annual 2025, Table 3.1.A (thousand MWh, shown in TWh)", size=12)
        beat(self,
             "<bookmark mark='a'/> Now what they produced, which is a different ranking. Gas still made the most, about two-fifths "
             "of the total. <bookmark mark='b'/> Nuclear, with half solar's capacity, made twice as much electricity: the "
             f"capacity factors again. Solar made about {R['system']['solar_share']:.0f} per cent of America's electricity in "
             "2025; wind and the other renewables about a ninth. Capacity is what was built; generation is what the customer "
             "gets.",
             base=[rows.axis, hd, src], steps=[rows[:1], rows[1:]])

    def rooftops(self):
        g, cap = R["system"]["gen"], R["system"]["cap"]
        items = [("utility-scale solar farms", g["Solar"], SOLAR, f"{g['Solar']:.0f} TWh from {cap['Solar Photovoltaic']:.0f} GW"),
                 ("small-scale: roofs and car parks", g["Estimated Solar Photovoltaic"], GAS,
                  f"{g['Estimated Solar Photovoltaic']:.0f} TWh from {cap['Small Scale Photovoltaic']:.0f} GW")]
        rows = hbars(items, max_value=340, x0=0.0, top=1.2, row=1.1, length=4.0, size=18, bar_h=0.6)
        hd = tx("Two kinds of American solar, 2025", 21, WHITE, bold=True).to_edge(UP, buff=0.6)
        src = source("EIA, Electric Power Annual 2025, Tables 3.1.A and 4.3 (small-scale figures are the EIA's estimates)", size=12)
        beat(self,
             "<bookmark mark='a'/> Solar comes in two sizes. Farms owned by utilities and developers made most of it. "
             "<bookmark mark='b'/> Panels on homes, shops and car parks made about a quarter, and each kilowatt on a roof "
             "produced less than a kilowatt in a field, partly because a roof faces wherever the building faces, while many farms "
             "turn their panels to follow the sun across the sky. The EIA has to estimate the rooftops' output, because their "
             "owners do not report it.",
             base=[rows.axis, hd, src], steps=list(rows))

    def seasons(self):
        M = R["system"]["months"]
        names = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
        bars = vbars([(n, v, SOLAR, f"{v:.0f}") for n, v in zip(names, M)], base_y=-2.2, height=3.6, width=0.62, gap=0.32,
                     max_value=48, size=13)
        hd = tx("America's solar generation by month, 2025 (TWh)", 21, WHITE, bold=True).to_edge(UP, buff=0.5)
        sun = draw.sun(0.4).move_to([5.6, 2.2, 0])
        src = source("EIA, Electric Power Annual 2025, Table 3.1.A, estimated total solar", size=12)
        beat(self,
             "<bookmark mark='a'/> And the sun has seasons. American solar made about twice as much in July as in January, "
             "besides nothing at all at night. A grid that leans on solar needs something else for the evening, for winter and "
             "for a cloudy week, and whatever that is must be paid for even in the months it sits idle.",
             base=[hd, sun, src], steps=[bars])

    def missing(self):
        lines = VGroup(tx("firming: batteries for hours, gas or hydro for days and seasons", 19, BATT, bold=True),
                       tx("wires: new lines to bring remote wind and sun to cities", 19, WIND, bold=True),
                       tx("connections: years-long queues to join the grid", 19, GAS, bold=True),
                       tx("value: the more solar a grid has, the less each midday megawatt-hour is worth", 19, SOLAR, bold=True)
                       ).arrange(DOWN, aligned_edge=LEFT, buff=0.38).move_to([0.8, 0.2, 0])
        for m in lines:
            fit(m, 10.6)
        py = draw.pylon(1.6).move_to([-5.6, 0.2, 0])
        tag = estimate_tag("this series' reading: what a plant's levelized cost leaves out", size=12)
        beat(self,
             "<bookmark mark='a'/> So the cost per megawatt-hour of a solar farm leaves things out. The grid must keep power "
             "flowing when the sun does not shine, a job the industry calls firming: batteries for hours, gas plants or dams for "
             "days and seasons. <bookmark mark='b'/> It needs new lines, because the best wind and sun are rarely where people "
             "live. <bookmark mark='c'/> New plants wait years in queues to connect. <bookmark mark='d'/> And when every farm in a "
             "region produces at noon, noon power gets cheap: the more solar a grid has, the less the next panel earns. None of "
             "these costs appears in the levelized cost of the farm itself.",
             base=[py, tag], steps=list(lines))

    def lesson_(self):
        lesson(self, "The system",
               [("solar is America's second-largest capacity, but under a tenth of its power", SOLAR),
                ("the sun sets daily and weakens in winter", GAS),
                ("a grid pays for firming, wires and connections", WIND),
                ("cheap panels make the rest of the system the costly part", BATT)],
               "<bookmark mark='a'/> The system, then: solar is America's second-largest kind of capacity, but makes under a "
               "tenth of its power. <bookmark mark='b'/> The sun sets every day and weakens every winter, <bookmark mark='c'/> so "
               "a grid pays for firming, wires and connections, <bookmark mark='d'/> and the cheaper the panels get, the larger "
               "the share of the bill that is everything else. Wires and batteries can carry a car or a kitchen. The next "
               "chapter turns to what they cannot easily reach.")
