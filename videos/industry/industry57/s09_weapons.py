from __future__ import annotations

from videos.industry.industry57.common import *  # noqa: F403


class Weapons(VoiceoverScene):
    def construct(self):
        card(self, 7, "Chokepoints as weapons", "What happens when a government decides to use one?",
             "Chapter seven. Chokepoints as weapons. A chokepoint that an accident can close, a government can close on "
             "purpose. Since 2022 both America and China have done so.", lit=("moat", "change"))
        self.timeline()
        self.gallium()
        self.chips()
        self.logic()
        self.lanes()
        self.lesson_()

    def timeline(self):
        W = R["weapons"]
        rows = [["year", "who", "what"],
                [f"{W['bis22']}", "United States", "controls on advanced computing chips and chipmaking equipment for China"],
                [f"{W['bis23']}", "United States", "the controls widened to more chips and the computers that use them"],
                [f"{W['ga_year']}", "China", "export licences for gallium and germanium"],
                ["2024", "China", "a ban on gallium and germanium exports to the United States (December)"],
                ["2025", "China", "the gallium ban lifted for one year (November)"]]
        t = ctable(rows, col_x=[-6.2, -5.0, -2.6], top=1.8, row_h=0.72, size=16, colors=[STOCK, NODE, WHITE])
        src = source("Federal Register rules via Part 15's Register; USGS, Mineral Commodity Summaries 2026 (gallium, germanium)", size=12)
        beat(self,
             "<bookmark mark='a'/> In October 2022 America's Commerce Department restricted exports to China of advanced "
             "computing chips and the equipment to make them. <bookmark mark='b'/> In 2023 it widened the rules. "
             "<bookmark mark='c'/> That summer China required licences to export gallium and germanium. <bookmark mark='d'/> "
             "In December 2024 it banned their export to the United States, <bookmark mark='e'/> and in November 2025 it lifted "
             "the gallium ban for a year.",
             base=[t[0], src], steps=list(t[1:]))

    def gallium(self):
        W = R["weapons"]
        c = stat_cards([(f"{W['ga']:.0f}%", "China's share of the world's primary gallium, 2025", SHOCK),
                        (f"{W['ree_imp']:.0f}%", "China's share of America's imports of rare-earth compounds and metals, 2021-24", SHOCK)],
                       y=0.6, size=46, span=11.0)
        src = source("USGS, Mineral Commodity Summaries 2026 (gallium; rare earths via Part 9's Register)", size=12)
        beat(self,
             "<bookmark mark='a'/> The choice of target is the table from chapter three read as a weapon. China makes "
             f"{W['ga']:.0f} per cent of the world's primary gallium. <bookmark mark='b'/> And it supplied {W['ree_imp']:.0f} per "
             "cent of America's imports of rare-earth compounds and metals, the material for the magnets in motors and turbines.",
             base=[src], steps=list(c))

    def chips(self):
        lines = VGroup(tx("America's lever: the tools, the designs and the software for the newest chips", 19, US, bold=True),
                       tx("China's lever: the refined minerals and magnets that many factories need", 19, CN, bold=True),
                       tx("each side's control works only while the other cannot make the thing itself", 19, STOCK, bold=True),
                       tx("so every use of a chokepoint is also a reason for the other side to build its own", 19, SAFE, bold=True)
                       ).arrange(DOWN, aligned_edge=LEFT, buff=0.38).move_to([0, 0.2, 0])
        for m in lines:
            fit(m)
        tag = estimate_tag("this series' reading, after Farrell and Newman's 'weaponized interdependence'", size=12)
        beat(self,
             "<bookmark mark='a'/> The two sides hold different levers. America's: the tools, designs and software for the "
             "newest chips, which it and its allies make. <bookmark mark='b'/> China's: refined minerals and magnets that "
             "many factories need. <bookmark mark='c'/> Each lever works only while the other side cannot make the thing "
             "itself, <bookmark mark='d'/> so every time a chokepoint is used, it gives the other side a reason, and often a "
             "subsidy, to build its own.",
             base=[tag], steps=list(lines))

    def logic(self):
        ree = next(r for r in R["run"]["r90"] if r["node"] == "rare-earth separation")
        ree180 = next(r for r in R["run"]["by_days"][180] if r["node"] == "rare-earth separation")
        c = stat_cards([(bn(ree["loss"]), "cars lost in the Works when rare-earth separation stops for 90 days", SHOCK),
                        (bn(ree180["loss"]), "for 180 days", SHOCK)], y=0.6, size=44, span=10.0)
        tag = estimate_tag("the Works", size=12)
        beat(self,
             "<bookmark mark='a'/> In the Works, stopping rare-earth separation for ninety days costs about "
             f"{ree['loss']:.0f} billion dollars of cars: the magnet makers' month of stock softens the first weeks. "
             f"<bookmark mark='b'/> For half a year, about {ree180['loss']:.0f} billion, more than five times as much, because "
             "the stock is long gone and few other sources can be found. In the model it is a slow weapon but a heavy "
             "one: buyers have weeks to bargain before it bites, and dread what happens if they fail. That is why the threat "
             "can work as well as the ban.",
             base=[tag], steps=list(c))

    def lanes(self):
        L = R["shocks"]["lanes"]
        names = {"Malacca Strait": "Strait of Malacca", "Strait of Hormuz": "Strait of Hormuz", "Cape of Good Hope": "Cape of Good Hope",
                 "Suez Canal": "Suez Canal", "Bab el-Mandeb Strait": "Bab el-Mandeb", "Panama Canal": "Panama Canal"}
        cols = {"Malacca Strait": SEA, "Strait of Hormuz": GAS, "Cape of Good Hope": SAFE, "Suez Canal": SEA,
                "Bab el-Mandeb Strait": STOCK, "Panama Canal": SEA}
        items = [(names[c], v, cols[c], f"{v:.0f}") for c, v in sorted(L.items(), key=lambda kv: -kv[1])]
        rows = hbars(items, max_value=260, x0=-0.6, top=1.9, row=0.62, length=5.4, size=17, bar_h=0.4)
        hd = tx("Ships a day through the sea's chokepoints, 2025", 21, WHITE, bold=True).to_edge(UP, buff=0.6)
        src = source("IMF PortWatch, monthly means of daily transit calls (estimates from ship positions), averaged over 2025", size=12)
        beat(self,
             "<bookmark mark='a'/> The sea has its own table. Busiest of all is the Strait of Malacca, between Malaysia and "
             f"Sumatra: about {L['Malacca Strait']:.0f} ships a day in 2025, on the shortest sea route between the Indian Ocean "
             "and the South China Sea. <bookmark mark='b'/> Next comes the Cape, swollen by the ships avoiding the Red Sea. "
             "<bookmark mark='c'/> Then the Strait of Hormuz, the only way out of the Persian Gulf by sea. "
             "<bookmark mark='d'/> And Suez, Bab el-Mandeb and Panama, each carrying a fraction of Malacca's traffic. A count "
             "of ships is a rough measure, since a giant tanker and a small coaster each count as one. But a state that "
             "could close one of these lanes would hold a weapon far larger than a mineral licence.",
             base=[rows.axis, hd, src], steps=[rows[0], rows[1], rows[2], VGroup(*rows[3:])])

    def lesson_(self):
        lesson(self, "Chokepoints as weapons",
               [("since 2022, both America and China have closed chokepoints on purpose", SHOCK),
                ("America holds the newest chip tools; China the refined minerals", STOCK),
                ("controls are often eased as bargaining chips", NODE),
                ("and each use speeds the other side's own supply", SAFE)],
               "The weapons, in short. <bookmark mark='a'/> Since 2022, both America and China have closed chokepoints on "
               "purpose. <bookmark mark='b'/> America holds the newest chip tools; China the refined minerals. "
               "<bookmark mark='c'/> Controls are tightened and eased as bargaining chips. <bookmark mark='d'/> And each use "
               "speeds the other side's effort to supply itself, so every weapon of this kind wears out with use.")
