from __future__ import annotations

from videos.industry.industry37.common import *  # noqa: F403


class Called(VoiceoverScene):
    def construct(self):
        card(self, 10, "Called it?", "How well did the government forecast data centres' electricity, and how much will be built next year?",
             "Chapter ten. Called it? Two official forecasts of how much electricity data centres would use, scored against "
             "the later estimates; and our call on the building boom.", lit=("change",))
        self.epa()
        self.lbnl()
        self.lesson()
        self.ours()
        self.watch()

    def epa(self):
        C = R["called"]
        q = quote(["'national energy consumption by servers and data centers could nearly double again",
                   "in another five years (i.e., by 2011) to more than 100 billion kWh'"],
                  "US Environmental Protection Agency, Report to Congress, August 2007", size=19).move_to([0, 2.3, 0])
        items = [("2006, the EPA's estimate", C["epa06"], POWER, f"{C['epa06']}bn kWh"),
                 ("2011, the EPA's forecast", C["epa11"], LOSS, f"more than {C['epa11']}bn"),
                 ("2014, LBNL's later estimate", C["lb14"], PROFIT, f"{C['lb14']}bn kWh")]
        rows = hbars(items, max_value=110, x0=0.4, top=0.6, row=0.9, length=4.4, size=17, bar_h=0.5)
        verdict = tx("scored: use grew about 4% from 2010 to 2014; the forecast was too high by about half", 18, LOSS, bold=True).to_edge(DOWN, buff=0.7)
        src = source("EPA (2007); LBNL, United States Data Center Energy Usage Report (2016)", size=12)
        beat(self,
             "In 2007 the Environmental Protection Agency reported to Congress on the electricity used by servers and data "
             f"centres. <bookmark mark='a'/> They had used {C['epa06']} billion kilowatt-hours in 2006, double the figure six "
             "years before, and on the trend of the day the agency warned they could nearly double again within five years, to more than a "
             f"hundred billion. <bookmark mark='b'/> In 2016 the national laboratory at Berkeley counted again. Its estimate for "
             f"2014 was {C['lb14']} billion. <bookmark mark='c'/> Over the four years before that, use had grown only four per "
             "cent. The forecast was too high by about half.",
             base=[rows.axis, src], steps=[VGroup(q, rows[0], rows[1]), rows[2], verdict])

    def lbnl(self):
        C = R["called"]
        P = R["power"]
        est = {2006: C["epa06"], 2014: C["lb14"], 2017: C["lb17"], 2024: C["lb24"]}
        fc07 = {2006: C["epa06"], 2011: C["epa11"]}
        fc16 = {2014: C["lb14"], 2020: C["lb20"]}
        ch = line_chart({"the estimates": (est, PROFIT), "EPA's 2007 forecast": (fc07, LOSS), "LBNL's 2016 forecast": (fc16, STOCK)},
                        x=(2005, 2025), y=(0, 220), xticks=[2006, 2010, 2014, 2018, 2022], yticks=[0, 50, 100, 150, 200],
                        xfmt=lambda v: f"{int(v)}", yfmt=lambda v: f"{v:.0f}", ylabel="US data centres' electricity use, billion kWh a year",
                        width=8.6, height=4.3, center=(-1.0, -0.45))
        verdict = tx(f"scored: 'roughly 60-80 TWh around 2017', then about 150-200 by 2023; {C['lb24']} in 2024", 17, LOSS, bold=True).to_edge(UP, buff=0.45)
        src = source("EPA (2007); LBNL (2016; 2025 Update, June 2026)", size=12)
        L, Lb = ch.lines, ch.labels
        beat(self,
             "The laboratory then made its own forecast. <bookmark mark='a'/> The EPA's had overshot. <bookmark mark='b'/> "
             "Berkeley's 2016 report expected the plateau to last: about "
             f"{C['lb20']} billion kilowatt-hours in 2020, as efficiency and the move to big, efficient cloud halls offset "
             "the growth in computing. <bookmark mark='c'/> It held for a few years. Then, as the laboratory's latest report "
             "tells it, use began to climb steeply, <bookmark mark='d'/> "
             f"to {C['lb24']} billion in 2024: more than two and a half times what the report had expected "
             "for 2020.",
             base=[ch.frame, src], steps=[VGroup(L["EPA's 2007 forecast"], Lb["EPA's 2007 forecast"]),
                                          VGroup(L["LBNL's 2016 forecast"], Lb["LBNL's 2016 forecast"]),
                                          VGroup(L["the estimates"], Lb["the estimates"]), verdict])

    def lesson(self):
        lines = [("2007: the boom of 2000-06 extended, and efficiency arrived instead", LOSS),
                 ("2016: the plateau of 2010-14 extended, and AI arrived instead", STOCK),
                 ("both drew the last trend forward; both missed the turn", WHITE)]
        g = VGroup(*[tx(t, 20, c, bold=True) for t, c in lines]).arrange(DOWN, aligned_edge=LEFT, buff=0.45).move_to([0, -0.1, 0])
        tag = estimate_tag("this series' reading", size=12)
        beat(self,
             "As we read them, the two misses are the same mistake. <bookmark mark='a'/> In 2007 the forecasters drew "
             "the boom of the early 2000s forward, and the industry got more efficient instead: virtualization, pooling, "
             "better buildings. <bookmark mark='b'/> In 2016 they drew the plateau forward, and artificial intelligence arrived. "
             "<bookmark mark='c'/> Both extended the last trend and missed the turn. That is worth remembering when reading the "
             "laboratory's newest forecast, for the end of this decade.",
             base=[head("What the misses share"), tag], steps=list(g))

    def ours(self):
        C = R["called"]
        H = {int(m[:4]): v for m, v in C["dc_hist"].items()}
        ch = line_chart({"September of each year": (H, SERVER)}, x=(2014, 2027), y=(0, 140), xticks=[2014, 2017, 2020, 2023, 2026, 2027],
                        yticks=[0, 40, 80, 120], xfmt=lambda v: f"{int(v)}", yfmt=lambda v: f"${v:.0f}bn",
                        ylabel="US data-centre construction, $bn a year (seasonally adjusted rate)", width=7.4, height=2.9, center=(-1.4, -1.1))
        goal = DashedLine(ch.ax.c2p(2026, C["target"]), ch.ax.c2p(2027, C["target"]), color=STOCK, stroke_width=2.5)
        gl = tx(f"${C['target']:.0f}bn?", 15, STOCK, bold=True).next_to(ch.ax.c2p(2027, C["target"]), RIGHT, buff=0.1)
        claim = VGroup(tx("Our call, 29 November 2026", 20, SERVER, bold=True),
                       tx(f"The Census Bureau's first estimate of data-centre construction for September 2027 will be at least ${C['target']:.0f}bn.",
                          19, WHITE, bold=True),
                       tx(f"Probability: {100 * C['prob']:.0f}%", 20, SERVER, bold=True)).arrange(DOWN, aligned_edge=LEFT, buff=0.12).move_to([0, 2.4, 0])
        for t in claim:
            if t.width > 12.8:
                t.scale_to_fit_width(12.8)
        tag = estimate_tag("this series' call, logged in explainer/industry/calls.py; scored on the Census release of November 2027", size=12)
        beat(self,
             "Forecasting is easy to mock afterwards, so here is one of ours, logged before the answer is known. "
             "<bookmark mark='a'/> The Census Bureau's first estimate of data-centre construction for September 2027 will be "
             f"at least {C['target']:.0f} billion dollars a year. We rate it {100 * C['prob']:.0f} per cent likely. "
             f"<bookmark mark='b'/> It was {C['dc_last']:.0f} billion this September, against {C['dc_yago']:.0f} billion a year "
             f"before. The mark needs only another {100 * (C['target'] / C['dc_last'] - 1):.0f} per cent, far less than the "
             "last year's growth, and the clouds' backlogs and spending plans point up. <bookmark mark='c'/> Against it: "
             "power, which the building cannot outrun, and the chance that the AI build pauses. The Bureau's release in "
             "November 2027 will tell us whether we were right.",
             base=[tag], steps=[claim, VGroup(ch.frame, *ch.lines.values(), *ch.labels.values()), VGroup(goal, gl)])

    def watch(self):
        g = VGroup(tx("What to watch", 22, WHITE, bold=True),
                   tx("the chips' life: any cloud that shortens its servers' assumed life again", 18, AI),
                   tx("the grid: connections and power contracts, not buildings, as the limit", 18, POWER),
                   tx("the customers: whether AI's revenue grows into the halls built for it", 18, PROFIT)
                   ).arrange(DOWN, aligned_edge=LEFT, buff=0.34).move_to([0, 0.2, 0])
        tag = estimate_tag("this series' reading", size=12)
        beat(self,
             "Three things to watch. <bookmark mark='a'/> The chips' life: whether any cloud shortens its servers' assumed "
             "life again, as Amazon did in 2025. <bookmark mark='b'/> The grid: whether power contracts and connections, not "
             "buildings, set the pace. <bookmark mark='c'/> And the customers: whether the revenue from artificial intelligence "
             "grows into the halls being built for it.",
             base=[tag], steps=[g[:2], g[2], g[3]])
