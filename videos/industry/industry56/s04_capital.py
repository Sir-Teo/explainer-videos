from __future__ import annotations

from videos.industry.industry56.common import *  # noqa: F403


class Capital(VoiceoverScene):
    def construct(self):
        card(self, 3, "The cost of capital", "Why does the same solar farm cost twice as much in one place as in another?",
             "Chapter three. The cost of capital. A solar farm has no fuel bill. Almost all its cost is paid before it makes a "
             "single kilowatt-hour, so the price of the money borrowed to build it matters more than almost anything else.",
             lit=("cost", "dollar"))
        self.farm()
        self.curves()
        self.split_()
        self.rates()
        self.places()
        self.lesson_()

    def farm(self):
        K = R["capital"]
        lc = K["lc"][0.06]["solar"]
        sf = draw.solar_farm(4, 0.8).move_to([-4.4, 1.2, 0])
        lines = VGroup(tx(f"build: ${get('wk56.sol_capex'):,.0f} a kilowatt, paid up front", 19, COST, bold=True),
                       tx(f"run: ${get('wk56.sol_om'):.0f} a kilowatt a year; no fuel", 19, GOOD, bold=True),
                       tx(f"produce: {100 * K['cf']['solar']['cf']:.0f}% of the time at full power, for {get('wk56.life'):.0f} years", 19, SOLAR, bold=True),
                       tx(f"at 6% a year: ${lc['total']:.0f} a megawatt-hour, {100 * lc['capital_share']:.0f}% of it paying for capital", 19, WIND, bold=True)
                       ).arrange(DOWN, aligned_edge=LEFT, buff=0.36).move_to([1.4, 0.1, 0])
        for m in lines:
            fit(m, 8.6)
        tag = estimate_tag("the Works' solar farm: this series' assumptions; capacity factor from the EIA (US solar, 2025)", size=12)
        beat(self,
             f"<bookmark mark='a'/> Take the Works' solar farm. It costs {get('wk56.sol_capex'):,.0f} dollars a kilowatt to build. "
             f"<bookmark mark='b'/> It costs about {get('wk56.sol_om'):.0f} dollars a kilowatt a year to run, and needs no fuel. "
             f"<bookmark mark='c'/> It produces {100 * K['cf']['solar']['cf']:.0f} per cent of what it would at full power all "
             "the time, the average for American solar in 2025. <bookmark mark='d'/> If its owners must pay six per cent a year "
             f"for their money, its power costs about {lc['total']:.0f} dollars a megawatt-hour, and "
             f"{100 * lc['capital_share']:.0f} per cent of that is the cost of capital.",
             base=[sf, tag], steps=list(lines))

    def curves(self):
        K = R["capital"]
        ser = {"solar farm": ({100 * r: K["lc"][r]["solar"]["total"] for r in K["rates"]}, SOLAR),
               "gas plant": ({100 * r: K["lc"][r]["gas"]["total"] for r in K["rates"]}, GAS),
               "nuclear plant": ({100 * r: K["lc"][r]["nuclear"]["total"] for r in K["rates"]}, NUC)}
        ch = line_chart(ser, x=(2, 12), y=(0, 180), xticks=[2, 4, 6, 8, 10, 12], yticks=[0, 50, 100, 150],
                        xfmt=lambda v: f"{v:.0f}%", yfmt=lambda v: f"${v:.0f}", ylabel="levelized cost, US$ per MWh",
                        xlabel="cost of capital, a year", width=8.0, height=4.2, center=(-1.2, -0.4))
        tag = estimate_tag("the Works: solar and gas plants assumed; nuclear at Vogtle's cost per kW; capacity factors from the EIA", size=12)
        s4, s12 = K["lc"][0.04]["solar"]["total"], K["lc"][0.12]["solar"]["total"]
        g4, g12 = K["lc"][0.04]["gas"]["total"], K["lc"][0.12]["gas"]["total"]
        beat(self,
             "<bookmark mark='a'/> Now change only the cost of capital: the yearly return that lenders and owners demand for "
             "tying up their money in the farm. <bookmark mark='b'/> At four per cent a year the solar farm's power costs about "
             f"{s4:.0f} dollars a megawatt-hour; at twelve, almost twice as much. <bookmark mark='c'/> A gas plant, which spends "
             "more on fuel than on concrete, rises by only about two-fifths. <bookmark mark='d'/> And a nuclear plant at "
             "Vogtle's price is the most sensitive of all: from a much higher start, its power doubles in cost too.",
             base=[ch.frame, tag], steps=[VGroup()] + [VGroup(ch.lines[n], ch.labels[n]) for n in ser])

    def split_(self):
        K = R["capital"]
        rows = [["US$ per MWh", "capital", "running", "fuel", "total"]]
        for r_ in (0.04, 0.12):
            for k, nm in (("solar", "solar"), ("gas", "gas")):
                d = K["lc"][r_][k]
                rows.append([f"{nm} at {100 * r_:.0f}%", f"{d['capital']:.0f}", f"{d['om']:.0f}", f"{d['fuel']:.0f}", f"{d['total']:.0f}"])
        t = ctable(rows, col_x=[-5.6, -1.8, 0.4, 2.4, 4.4], top=1.6, row_h=0.72, size=19, colors=[WHITE, COST, GOOD, GAS, SOLAR])
        tag = estimate_tag(f"the Works; gas at ${get('wk56.gas_price'):.1f} per MMBtu and {get('wk56.gas_heat'):.1f} MMBtu per MWh", size=12)
        beat(self,
             "<bookmark mark='a'/> Split the cost into its parts and the reason is plain. <bookmark mark='b'/> At four per cent, "
             "paying back the capital is already most of solar's cost; <bookmark mark='c'/> for gas it is a fraction, and fuel "
             "is the larger part. <bookmark mark='d'/> Triple the interest rate and solar's capital cost more than doubles, "
             "<bookmark mark='e'/> while gas barely notices. Think of it as buying thirty years of electricity in advance, with "
             "borrowed money: the more of the price you pay on day one, the more the interest rate matters. Cheap money favours "
             "the technologies that cost the most up front.",
             base=[t[0], tag], steps=list(t[1:]))

    def rates(self):
        K = R["capital"]
        ser = {"10-year Treasury": ({k: v for k, v in K["gs10"].items()}, WIND),
               "Baa corporate bonds": ({k: v for k, v in K["baa"].items()}, GAS)}
        ch = line_chart(ser, x=(2015, 2027), y=(0, 8), xticks=[2015, 2017, 2019, 2021, 2023, 2025, 2027], yticks=[0, 2, 4, 6, 8],
                        xfmt=lambda v: f"{int(v)}", yfmt=lambda v: f"{v:.0f}%", ylabel="yield, percent a year (monthly)",
                        width=8.0, height=4.0, center=(-1.2, -0.45))
        src = source("Federal Reserve H.15 and Moody's via FRED (GS10, BAA)", size=12)
        beat(self,
             "<bookmark mark='a'/> And money stopped being cheap. America's ten-year government bond, the benchmark for long "
             f"loans, paid under one per cent in 2020 and close to {K['gs_high']:.0f} per cent by 2023. <bookmark mark='b'/> "
             "Companies that borrow at investment grade, the safer end of the corporate market, paid more again. Projects whose "
             "selling prices had been fixed in contracts while money was cheap, offshore wind farms above all, now had to be "
             "built with dear money, and for some of them the sums stopped adding up.",
             base=[ch.frame, src], steps=[VGroup(ch.lines[n], ch.labels[n]) for n in ser])

    def places(self):
        K = R["capital"]
        items = [(f"cost of capital {100 * r:.0f}%", K["lc"][r]["solar"]["total"], SOLAR if r <= 0.06 else COST,
                  f"${K['lc'][r]['solar']['total']:.0f} a MWh") for r in (0.04, 0.08, 0.12)]
        rows = hbars(items, max_value=90, x0=-0.4, top=1.4, row=1.0, length=5.6, size=18, bar_h=0.55)
        hd = tx("The same solar farm, the same sun, three costs of money", 21, WHITE, bold=True).to_edge(UP, buff=0.6)
        tag = estimate_tag("the Works; which country pays which rate is this series' illustration, not a measurement", size=12)
        beat(self,
             "<bookmark mark='a'/> That is why the same farm can cost twice as much in one country as in another. A government "
             "that borrows cheaply and a developer with long contracts may finance it near four per cent; <bookmark mark='b'/> "
             "where currencies are weak and contracts uncertain, investors ask for twelve or more, and the power costs nearly "
             "twice as much from the same panels under the same sun.",
             base=[rows.axis, hd, tag], steps=[rows[0], rows[1:]])

    def lesson_(self):
        lesson(self, "The cost of capital",
               [("solar, wind and nuclear are paid for before they produce", COST),
                ("so their costs move with interest rates; gas's move with fuel", GAS),
                ("tripling the rate nearly doubles solar's cost", SOLAR),
                ("cheap money, as much as cheap panels, built the boom", WIND)],
               "In short: <bookmark mark='a'/> solar, wind and nuclear are paid for before they produce anything, "
               "<bookmark mark='b'/> so their costs move with interest rates, while gas's move with the price of fuel. "
               "<bookmark mark='c'/> Tripling the rate nearly doubles solar's cost. <bookmark mark='d'/> Our own judgement is "
               "that cheap money did as much as cheap panels to build the boom of the 2010s, and that its end explains much of "
               "what went wrong for the makers in the next two chapters.")
