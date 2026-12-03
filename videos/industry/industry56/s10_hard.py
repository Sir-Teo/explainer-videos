from __future__ import annotations

from videos.industry.industry56.common import *  # noqa: F403


class Hard(VoiceoverScene):
    def construct(self):
        card(self, 8, "Hard cases: hydrogen and nuclear", "What about the parts of the economy a wire cannot reach?",
             "Chapter eight. Hard cases. Cars and homes can plug into a cleaner grid. Steel mills, fertilizer plants, ships and "
             "aircraft are harder, and so is power that must run all night, all winter. Two technologies are offered for them: "
             "hydrogen and nuclear.", lit=("cost", "change"))
        self.h2()
        self.h2cases()
        self.plug()
        self.nuke()
        self.average()
        self.nukecos()
        self.lesson_()

    def h2(self):
        H = R["hard"]
        h = H["h"]
        ely = draw.electrolyser(2.2).move_to([-4.6, 0.4, 0])
        lines = VGroup(tx(f"electricity: {H['kwh']:.0f} kWh a kilogram at ${get('wk56.h2_power'):.0f} a MWh = ${h['electricity']:.2f}", 19, SOLAR, bold=True),
                       tx(f"the machine: ${get('wk56.h2_capex'):,.0f} a kW, run {get('wk56.h2_util'):.0f}% of the time = ${h['capital']:.2f}", 19, H2, bold=True),
                       tx(f"a kilogram of electrolytic hydrogen: ${h['total']:.2f}", 21, WHITE, bold=True),
                       tx(f"from natural gas, without capturing the carbon: about ${H['grey']:.2f}", 19, GAS, bold=True)
                       ).arrange(DOWN, aligned_edge=LEFT, buff=0.36).move_to([1.4, 0.2, 0])
        for m in lines:
            fit(m, 8.6)
        tag = estimate_tag("the Works (transition.hydrogen): this series' assumptions", size=12)
        beat(self,
             "<bookmark mark='a'/> Hydrogen made by splitting water with clean electricity is the hope for steel, fertilizer and "
             f"fuels. Making a kilogram takes about {H['kwh']:.0f} kilowatt-hours of electricity; at "
             f"{get('wk56.h2_power'):.0f} dollars a megawatt-hour, that is about two dollars of power. <bookmark mark='b'/> The "
             "electrolyser itself, paid off over its life and run half the time, adds about three more. <bookmark mark='c'/> "
             f"About {h['total']:.2f} dollars a kilogram in all. <bookmark mark='d'/> Hydrogen made the usual way, from natural "
             f"gas, costs about {H['grey']:.2f} in the Works, as long as nobody pays for the carbon it releases.",
             base=[ely, tag], steps=list(lines))

    def h2cases(self):
        H = R["hard"]
        items = [("the Works' base case", H["h"]["total"], H2, f"${H['h']['total']:.2f}"),
                 ("cheap midday power, machine idle 70% of the time", H["h_cheap"]["total"], SOLAR, f"${H['h_cheap']['total']:.2f}"),
                 ("cheap power and a cheap machine run 80% of the time", H["h_ideal"]["total"], GOOD, f"${H['h_ideal']['total']:.2f}"),
                 ("from natural gas", H["grey"], GAS, f"${H['grey']:.2f}")]
        rows = hbars(items, max_value=6, x0=0.8, top=1.6, row=0.9, length=4.8, size=17, bar_h=0.5)
        hd = tx("US$ per kilogram of hydrogen", 21, WHITE, bold=True).to_edge(UP, buff=0.6)
        tag = estimate_tag("the Works: power at $20 a MWh and a $1,000/kW electrolyser in the cheaper cases", size=12)
        beat(self,
             "<bookmark mark='a'/> The trap is in the two halves. <bookmark mark='b'/> Run the machine only on cheap midday "
             "solar, and the power is cheap but the machine sits idle most of the day, so each kilogram carries more of its "
             f"cost: {H['h_cheap']['total']:.2f} dollars. <bookmark mark='c'/> Only cheap power and a cheap machine running most "
             f"of the time get near {H['h_ideal']['total']:.0f} dollars, <bookmark mark='d'/> and that is still above hydrogen "
             "from gas. This is why the Run it chapter's electrolysers needed so large a learning investment.",
             base=[rows.axis, hd, tag], steps=list(rows))

    def plug(self):
        H = R["hard"]
        items = [(str(y), v, COST, bn(v, 2)) for y, v in H["plug_pre"].items() if y >= 2020]
        rows = hbars(items, max_value=2.4, x0=1.0, top=1.8, row=0.62, length=4.4, size=17, bar_h=0.38)
        hd = tx("Plug Power's profit or loss before tax", 21, WHITE, bold=True).to_edge(UP, buff=0.5)
        src = source("SEC company facts (Plug Power's Forms 10-K)", size=12)
        beat(self,
             "<bookmark mark='a'/> The companies betting on hydrogen show how far away that is. Plug Power, an American maker of "
             f"fuel cells and electrolysers, lost money before tax every year, {-H['plug_pre'][2024]:.1f} billion dollars in 2024 "
             f"alone, on revenue of well under a billion.",
             base=[rows.axis, hd, src], steps=[rows])

    def nuke(self):
        H = R["hard"]
        re_ = draw.reactor(2.2).move_to([-4.4, 0.4, 0])
        ct = draw.cooling_tower(1.6).move_to([-2.6, 0.2, 0])
        c = stat_cards([(f"{100 * H['nuc_cf']:.0f}%", "American nuclear plants' capacity factor, 2025", NUC),
                        (f"${H['vog_kw']:,.0f}", "Vogtle's cost per kilowatt (Georgia Power's share)", COST)], y=0.6, size=40, span=7.6)
        c.shift(RIGHT * 2.4)
        src = source("EIA, Electric Power Annual 2025; The Southern Company, Form 10-K for 2025", size=12)
        beat(self,
             "<bookmark mark='a'/> Nuclear is the other answer: power that runs day and night, in every season, without "
             f"carbon. America's plants ran at {100 * H['nuc_cf']:.0f} per cent of their capacity in 2025, better than any "
             "other kind of plant. <bookmark mark='b'/> But new ones are very expensive: Vogtle, as chapter two showed, cost "
             "almost ten thousand dollars for each kilowatt.",
             base=[re_, ct, src], steps=list(c))

    def average(self):
        H = R["hard"]
        items = [("solar farm, per kW of capacity", get("wk56.sol_capex"), SOLAR, usd(get("wk56.sol_capex"))),
                 (f"solar farm, per kW of average output ({100 * H['sol_cf']:.0f}%)", H["per_avg_sol"], SOLAR, usd(H["per_avg_sol"])),
                 ("Vogtle, per kW of capacity", H["vog_kw"], NUC, usd(H["vog_kw"])),
                 (f"Vogtle, per kW of average output ({100 * H['nuc_cf']:.0f}%)", H["per_avg_nuc"], NUC, usd(H["per_avg_nuc"]))]
        rows = hbars(items, max_value=12000, x0=1.2, top=1.6, row=0.85, length=4.6, size=16, bar_h=0.5)
        hd = tx("What it costs to build a kilowatt that is actually produced", 21, WHITE, bold=True).to_edge(UP, buff=0.6)
        tag = estimate_tag("this series' arithmetic: build cost over capacity factor; solar's cost is the Works'", size=12)
        beat(self,
             "<bookmark mark='a'/> Compare like with like. A solar farm in the Works costs "
             f"{get('wk56.sol_capex'):,.0f} dollars per kilowatt of capacity, <bookmark mark='b'/> but since it runs at full "
             "power only about a quarter of the time, it costs about four times that per kilowatt it actually delivers on "
             "average. <bookmark mark='c'/> Vogtle cost almost ten thousand per kilowatt, <bookmark mark='d'/> and, running "
             "nine-tenths of the time, a little over ten thousand per kilowatt delivered. Still more than twice as much, though "
             "its power comes at night and in winter, which the solar farm's does not. Which is worth more depends on what else "
             "the grid has: the system chapter's point again.",
             base=[rows.axis, hd, tag], steps=list(rows))

    def nukecos(self):
        H = R["hard"]
        rows = [["", "2023", "2024", "2025"],
                ["Constellation (owns and runs nuclear plants), pre-tax, US$bn"] +
                [f"{H['ceg_pre'][y]:+.2f}" for y in (2023, 2024, 2025)],
                ["NuScale (small reactor designer), pre-tax, US$bn"] + [f"{H['smr_pre'][y]:+.2f}" for y in (2023, 2024, 2025)],
                ["Oklo (small reactor developer), pre-tax, US$bn"] + [f"{H['oklo_pre'][y]:+.2f}" for y in (2023, 2024, 2025)]]
        t = ctable(rows, col_x=[-6.4, 1.6, 3.2, 4.8], top=1.4, row_h=0.85, size=17, colors=[WHITE, NUC, NUC, NUC])
        src = source("SEC company facts (Forms 10-K)", size=12)
        beat(self,
             "<bookmark mark='a'/> In the industry today, the money is in the old plants. <bookmark mark='b'/> Constellation, "
             "which owns and runs many of America's existing reactors, earned between two and a half and four and a half "
             "billion dollars before tax in each year from 2023 to 2025. Its reactors were built decades ago, and they make, day and "
             "night, the steady power the system chapter showed a grid needs. <bookmark mark='c'/> The designers of small reactors, "
             "NuScale <bookmark mark='d'/> and Oklo, have so far mostly spent money: their revenues are tiny and their losses "
             "have grown every year. Their bet is the learning curve from chapter two: that reactors built in factories, many "
             "of the same design, will learn as panels did.",
             base=[t[0], src], steps=list(t[1:]))

    def lesson_(self):
        lesson(self, "Hard cases: hydrogen and nuclear",
               [("electrolytic hydrogen: two to five dollars a kilogram, against one and a half from gas", H2),
                ("cheap power and a busy machine cannot both come from the sun", SOLAR),
                ("new nuclear: steady and clean, and twice solar's cost per kilowatt delivered", NUC),
                ("the profitable reactors today are the old ones", GAS)],
               "<bookmark mark='a'/> The hard cases are hard for a reason. Hydrogen from water costs two to five dollars a "
               "kilogram in the Works, against about one and a half from gas, <bookmark mark='b'/> because cheap power and a "
               "busy machine are hard to have together. <bookmark mark='c'/> New nuclear is steady and clean, and costs more "
               "than twice as much per kilowatt delivered. <bookmark mark='d'/> The profitable reactors today are the old ones. "
               "Which of these get built is, in the end, decided less by engineers than by governments, and that is where the "
               "next chapter starts.")
