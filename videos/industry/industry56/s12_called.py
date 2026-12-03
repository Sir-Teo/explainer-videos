from __future__ import annotations

from videos.industry.industry56.common import *  # noqa: F403


class Called(VoiceoverScene):
    def construct(self):
        card(self, 10, "Called it?", "How well did the official forecasts see solar coming?",
             "Chapter ten. Called it? Every year America's Energy Information Administration publishes an outlook of the "
             "country's energy to decades ahead. Here is what each outlook from 2010 to 2020 said American solar would generate "
             "in 2025.", lit=("change",))
        self.fan()
        self.table_()
        self.verdict()
        self.ours()
        self.watch()

    def fan(self):
        C = R["called"]
        ser = {}
        for e in (2010, 2013, 2015, 2016, 2020):
            ser[f"{e} outlook"] = ({float(y): v for y, v in C["aeo"][e].items() if 2010 <= y <= 2030},
                                   GREYED if e < 2016 else WIND)
        ser["what happened"] = ({float(y): v for y, v in C["actual"].items()}, SOLAR)
        ch = line_chart(ser, x=(2010, 2030), y=(0, 500), xticks=[2010, 2015, 2020, 2025, 2030], yticks=[0, 100, 200, 300, 400, 500],
                        xfmt=lambda v: f"{int(v)}", yfmt=lambda v: f"{v:.0f}", ylabel="US solar generation, billion kWh",
                        width=8.2, height=4.4, center=(-1.4, -0.35),
                        nudge={"2010 outlook": -0.12, "2013 outlook": 0.0, "2015 outlook": 0.12})
        src = source("EIA, Annual Energy Outlooks 2010-2020, Reference case, Table 16; EIA, Electric Power Annual 2025 (estimated total solar)", size=12)
        names = list(ser)
        beat(self,
             "<bookmark mark='a'/> Each grey line is one outlook's path for American solar. The 2010 outlook saw it levelling "
             "off almost at once, at a small fraction of what came. <bookmark mark='b'/> Each later outlook started higher, and "
             "each again bent towards a plateau, as if the growth of the last few years would be the last. "
             "<bookmark mark='c'/> Even the later outlooks, which expected a boom, expected less than came. "
             "<bookmark mark='d'/> What happened is the gold line, still rising steeply in 2025.",
             base=[ch.frame, src], steps=[VGroup(*[VGroup(ch.lines[n], ch.labels[n]) for n in names[:1]]),
                                          VGroup(*[VGroup(ch.lines[n], ch.labels[n]) for n in names[1:3]]),
                                          VGroup(*[VGroup(ch.lines[n], ch.labels[n]) for n in names[3:5]]),
                                          VGroup(ch.lines[names[5]], ch.labels[names[5]])])

    def table_(self):
        C = R["called"]
        rows = [["outlook", "projected for 2025", "outcome over projection"]]
        for e, v in C["f25"].items():
            rows.append([f"AEO {e}", f"{v:.0f} billion kWh", f"{C['a25'] / v:.1f} times"])
        t = ctable(rows, col_x=[-4.6, -1.6, 2.2], top=2.5, row_h=0.44, size=16, colors=[WHITE, GREY_A, SOLAR])
        foot = tx(f"what happened: {C['a25']:.0f} billion kWh", 18, SOLAR, bold=True).to_edge(DOWN, buff=0.75)
        src = source("EIA Annual Energy Outlooks (Reference case); this series' ratios", size=12)
        beat(self,
             "<bookmark mark='a'/> Outlook by outlook: the 2010 edition's figure for 2025 was out by a factor of "
             f"{C['ratio10']:.0f}. <bookmark mark='b'/> The 2015 edition's by a factor of almost seven. <bookmark mark='c'/> The "
             f"2020 edition, five years before the date, was still {100 * (1 - 1 / C['ratio20']):.0f} per cent short. None of them "
             "was ever too high.",
             base=[t[0], src], steps=[VGroup(*t[1:3]), VGroup(*t[3:6]), VGroup(*t[6:], foot)])

    def verdict(self):
        g = VGroup(tx("Verdict: wrong every time, always in the same direction", 24, COST, bold=True),
                   tx("the outlooks assume the laws in force when they are written", 18, GREY_A),
                   tx("costs fell faster than the modellers assumed, and capacity followed the costs", 18, GREY_A),
                   tx("a forecast that misses one way ten years running is underweighting something: here, learning", 18, GREY_A)
                   ).arrange(DOWN, aligned_edge=LEFT, buff=0.3).move_to([0, 0.2, 0])
        for m in g:
            fit(m)
        tag = estimate_tag("this series' verdict", size=12)
        beat(self,
             "<bookmark mark='a'/> The verdict: wrong every time, and always in the same direction. <bookmark mark='b'/> To be "
             "fair, the outlooks are not meant as bets; they assume the laws in force when they are written, and new subsidies "
             "came along. <bookmark mark='c'/> But costs also kept falling faster than the modellers assumed, and capacity "
             "followed the costs. <bookmark mark='d'/> A forecast that misses in one direction for ten years running is "
             "underweighting something, and here it was the learning curve from the opening of this film: each outlook treated "
             "the price as something that would settle, when the price kept falling because people kept buying.",
             base=[tag], steps=list(g))

    def ours(self):
        C = R["called"]
        claim = VGroup(tx("Our call, 1 December 2026", 20, SOLAR, bold=True),
                       tx(f"America's solar generation in 2026, utility-scale and small-scale together, will exceed {C['threshold']:.0f} "
                          f"billion kWh ({C['need']:.0f}% more than 2025's {C['a25']:.0f}).", 18, WHITE, bold=True),
                       tx(f"Probability: {100 * C['prob']:.0f}%", 21, SOLAR, bold=True)).arrange(DOWN, aligned_edge=LEFT, buff=0.12).move_to([0, 1.7, 0])
        for m in claim:
            fit(m)
        why = bullets([f"for: it grew {C['grow'][2024]:.0f}% in 2024 and {C['grow'][2025]:.0f}% in 2025",
                       "for: developers are racing to finish projects before the credits end",
                       f"against: it grew only {C['grow'][2023]:.0f}% in 2023; a cloudy year or curtailment can cut output",
                       "against: tariffs and the new foreign-entity rules slow some projects"], size=15).move_to([0, -0.9, 0])
        rule = tx("scored on the EIA's estimated total solar generation for 2026 (Electric Power Monthly, early 2027)", 15, GREY_B).to_edge(DOWN, buff=0.7)
        fit(rule)
        tag = estimate_tag("this series' call, logged in explainer/industry/calls.py", size=12)
        beat(self,
             "Then a forecast of our own, with its date on it, so that it can be scored like the EIA's. <bookmark mark='a'/> "
             f"American solar will generate more than {C['threshold']:.0f} billion kilowatt-hours in 2026, about a fifth more "
             f"than in 2025. We put the chance at {100 * C['prob']:.0f} per cent. <bookmark mark='b'/> In its favour: output grew "
             "by more than a quarter in each of the last two years, and developers are racing to finish projects before the "
             "credits end. Against it: growth was slower in 2023, and weather, trade rules and curtailment, when grid operators "
             "order farms to switch off because the wires are full, can all hold it back. <bookmark mark='c'/> When the EIA "
             "publishes its estimate for the year, early in 2027, we will mark it right or wrong here.",
             base=[tag], steps=[claim, why, rule])

    def watch(self):
        items = [("prices", "module, cell and polysilicon prices, and whether Chinese makers cut capacity", SOLAR),
                 ("money", "long-term interest rates, which set the cost of every project", WIND),
                 ("wires", "grid connection queues and transformer lead times", GAS),
                 ("law", "the credit deadlines of 2027 and the rules on foreign entities", COST)]
        g = VGroup(*[VGroup(tx(n, 18, c, bold=True), tx(d, 14, GREY_A)).arrange(RIGHT, buff=0.3) for n, d, c in items]
                   ).arrange(DOWN, aligned_edge=LEFT, buff=0.42).move_to([0, 0.0, 0])
        for row in g:
            fit(row)
        hd = tx("What to watch", 22, WHITE, bold=True).to_edge(UP, buff=0.6)
        tag = estimate_tag("this series' watch list", size=12)
        beat(self,
             "What to watch? <bookmark mark='a'/> The prices of modules, cells and polysilicon, and whether Chinese makers cut "
             "capacity. <bookmark mark='b'/> Long-term interest rates. <bookmark mark='c'/> The queues to connect to the grid. "
             "<bookmark mark='d'/> And the law's deadlines.",
             base=[hd, tag], steps=list(g))
