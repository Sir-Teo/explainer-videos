from __future__ import annotations

from videos.industry.industry57.common import *  # noqa: F403


class Table(VoiceoverScene):
    def construct(self):
        card(self, 3, "The chokepoint table", "Where is the world's supply concentrated, stage by stage?",
             "Chapter three. The chokepoint table. Earlier parts of this series drew a map of each industry. Read along the "
             "chains instead, and certain stages are held by one country or one firm.", lit=("moat", "make"))
        self.bars()
        self.euv()
        self.drugs()
        self.lesson_()

    def bars(self):
        T = R["table"]
        items = [("gallium (primary, low purity): China", T["ga"], SHOCK, f"{T['ga']:.0f}%"),
                 ("natural graphite: China", T["gr"], SHOCK, f"{T['gr']:.0f}%"),
                 ("solar manufacturing, every main stage: China", T["pv"], SHOCK, f"at least {T['pv']:.0f}%"),
                 ("cobalt mining: Congo (Kinshasa)", T["co"], STOCK, f"{T['co']:.0f}%"),
                 ("rare-earth mining: China", T["ree"], SHOCK, f"{T['ree']:.0f}%")]
        rows = hbars(items, max_value=110, x0=0.6, top=1.8, row=0.8, length=5.0, size=16, bar_h=0.46)
        hd = tx("One country's share of world supply", 21, WHITE, bold=True).to_edge(UP, buff=0.5)
        src = source("USGS, Mineral Commodity Summaries 2026 (2025 estimates); IEA via Part 56's Register (solar)", size=12)
        beat(self,
             f"<bookmark mark='a'/> Gallium, a metal used in some chips and radar: China made {T['ga']:.0f} per cent of the "
             f"world's primary supply in 2025. <bookmark mark='b'/> Natural graphite, for battery anodes: {T['gr']:.0f} per cent. "
             "<bookmark mark='c'/> Solar manufacturing, at every main stage: at least eighty. <bookmark mark='d'/> Cobalt: "
             f"{T['co']:.0f} per cent from one country's mines, Congo's. <bookmark mark='e'/> Rare earths: {T['ree']:.0f} per cent "
             "of the mining.",
             base=[rows.axis, hd, src], steps=list(rows))

    def euv(self):
        c = stat_cards([("1", "maker of EUV lithography systems, the tools for the most advanced chips: ASML", CHIP),
                        (f"{get('tsm.top1'):.0f}%", "of TSMC's revenue from its largest customer, 2025", NODE)], y=0.6, size=46, span=10.4)
        note = tx("'ASML is currently the world's only manufacturer of EUV lithography systems'", 17, GREY_A).move_to([0, -1.4, 0])
        src = source("ASML Holding, Form 20-F for 2025; TSMC, Form 20-F for 2025 (Part 15's Register)", size=12)
        beat(self,
             "<bookmark mark='a'/> Some stages belong to one company. The most advanced chips are printed with extreme "
             "ultraviolet light, and ASML, in the Netherlands, is the only company that makes the machines. "
             "<bookmark mark='b'/> In this series' reading, many of those chips come from one foundry, TSMC, mostly in Taiwan, "
             "and the dependence runs both ways: its largest customer alone brought it about a fifth of its revenue.",
             base=[note, src], steps=list(c))

    def drugs(self):
        items = [("in the United States", get("fda57.us"), US, f"{get('fda57.us'):.0f}%"),
                 ("overseas", get("fda57.abroad"), STOCK, f"{get('fda57.abroad'):.0f}%"),
                 ("of which in China", get("fda57.china"), CN, f"{get('fda57.china'):.0f}%")]
        rows = hbars(items, max_value=85, x0=0.4, top=1.4, row=1.0, length=5.0, size=18, bar_h=0.55)
        hd = tx("Plants making active ingredients for American medicines, August 2019", 20, WHITE, bold=True).to_edge(UP, buff=0.5)
        src = source("FDA testimony to Congress, 30 October 2019", size=12)
        beat(self,
             "<bookmark mark='a'/> Medicines too. In 2019 America's drug regulator counted the plants making the active "
             f"ingredients of the country's medicines: {get('fda57.us'):.0f} per cent were in America, <bookmark mark='b'/> "
             f"{get('fda57.abroad'):.0f} per cent abroad, <bookmark mark='c'/> {get('fda57.china'):.0f} per cent in China, where "
             "the number had more than doubled since 2010. It said it could count the plants but not how much each one made, "
             "so a count of plants may understate, or overstate, how much of a given medicine comes from one country.",
             base=[rows.axis, hd, src], steps=list(rows))

    def lesson_(self):
        lesson(self, "The chokepoint table",
               [("critical minerals: often one country above two-thirds", SHOCK),
                ("the newest chip tools: one company", CHIP),
                ("medicines' ingredients: mostly made abroad, more and more in China", STOCK),
                ("and the counts are of plants, not of how much each one makes", GREY_A)],
               "So: <bookmark mark='a'/> for critical minerals, one country often holds more than two-thirds. "
               "<bookmark mark='b'/> For the newest chip tools, one company. <bookmark mark='c'/> For medicines' ingredients, "
               "most plants are abroad. <bookmark mark='d'/> And even regulators count the plants, not how much each one makes: "
               "the map of chokepoints is itself incomplete.")
