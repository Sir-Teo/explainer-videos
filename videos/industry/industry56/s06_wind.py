from __future__ import annotations

from videos.industry.industry56.common import *  # noqa: F403


class Wind(VoiceoverScene):
    def construct(self):
        card(self, 5, "Wind, and the grid's equipment", "Why do the makers of wind turbines lose money while the makers of transformers boom?",
             "Chapter five. Wind, and the grid's equipment. Wind turbines are among the largest machines people build, and the "
             "largest American maker has struggled to make money doing it. The equipment that connects them to the grid is "
             "another story.", lit=("make", "dollar"))
        self.capacity()
        self.gev()
        self.offshore()
        self.grid()
        self.factors()
        self.lesson_()

    def capacity(self):
        W = R["wind"]
        ser = {"wind capacity": ({float(y): v for y, v in W["wcap"].items()}, WIND)}
        ch = line_chart(ser, x=(2000, 2025), y=(0, 1400), xticks=[2000, 2005, 2010, 2015, 2020, 2025], yticks=[0, 400, 800, 1200],
                        xfmt=lambda v: f"{int(v)}", yfmt=lambda v: f"{v:,.0f} GW", ylabel="installed wind capacity, world",
                        width=8.0, height=4.2, center=(-1.0, -0.4))
        t = draw.wind_turbine(2.0).move_to([4.8, 1.0, 0])
        m = marker(ch.ax, 2025, W["wcap"][2025], f"2025: {W['wcap'][2025]:,.0f} GW", WIND, side=LEFT)
        src = source("IRENA and the Energy Institute via Our World in Data (cumulative-installed-wind-energy-capacity-gigawatts)", size=12)
        beat(self,
             f"<bookmark mark='a'/> The world had about {W['wcap'][2000]:.0f} gigawatts of wind turbines in 2000. "
             f"<bookmark mark='b'/> By 2025, {W['wcap'][2025]:,.0f}. Onshore wind became, with solar, the cheapest new "
             f"electricity in many places: IRENA puts its average at {W['lcoe_on'][2025] * 1000:.0f} dollars a megawatt-hour in 2025.",
             base=[ch.frame, t, src], steps=[ch.lines["wind capacity"], m])

    def gev(self):
        W = R["wind"]
        rows = [["GE Vernova's Wind segment", "2023", "2024", "2025"],
                ["revenue, US$ million", f"{W['wind'][2023]:,.0f}", f"{W['wind'][2024]:,.0f}", f"{W['wind'][2025]:,.0f}"],
                ["segment EBITDA, US$ million", f"{W['windeb'][2023]:,.0f}", f"{W['windeb'][2024]:,.0f}", f"{W['windeb'][2025]:,.0f}"],
                ["EBITDA margin", f"{100 * W['windeb'][2023] / W['wind'][2023]:.1f}%", f"{100 * W['windeb'][2024] / W['wind'][2024]:.1f}%",
                 f"{100 * W['windeb'][2025] / W['wind'][2025]:.1f}%"]]
        t = ctable(rows, col_x=[-6.0, 0.4, 2.4, 4.4], top=1.6, row_h=0.8, size=19, colors=[WHITE, WIND, COST, COST])
        src = source("GE Vernova Inc., Form 10-K for 2025", size=12)
        beat(self,
             "<bookmark mark='a'/> Yet look at the largest American maker. GE Vernova's wind business took in about nine to "
             f"ten billion dollars a year from 2023 to 2025. <bookmark mark='b'/> Before interest, tax and depreciation it lost "
             f"{-W['windeb'][2023]:,.0f} million dollars in 2023 and about {-W['windeb'][2025]:,.0f} million in 2025: "
             "<bookmark mark='c'/> a margin of minus six to minus ten per cent. In this series' reading, turbines are sold years "
             "before they are built, at prices fixed before the steel and the interest rate are known.",
             base=[t[0], src], steps=list(t[1:]))

    def offshore(self):
        W = R["wind"]
        ot = draw.offshore_turbine(1.8).move_to([-4.8, 0.2, 0])
        c = stat_cards([(mn(W["offshore23"]), "GE Vernova's offshore wind revenue, 2023", OFFSHORE),
                        (mn(W["offshore25"]), "in 2025", COST)], y=0.6, size=44, span=8.0)
        c.shift(RIGHT * 1.6)
        note = tx("it cites project delays and fewer nacelles produced", 17, GREY_A).move_to([1.6, -1.2, 0])
        src = source("GE Vernova Inc., Form 10-K for 2025", size=12)
        beat(self,
             "<bookmark mark='a'/> Offshore wind, the largest and most expensive turbines, set in the sea, shrank fastest. "
             f"GE Vernova's offshore revenue was {W['offshore23']:,.0f} million dollars in 2023 <bookmark mark='b'/> and "
             f"{W['offshore25']:,.0f} million in 2025, as projects were delayed and it built fewer machines. Offshore wind's "
             "costs, the second chapter showed, stopped falling, just as the money to build it grew dearer.",
             base=[ot, note, src], steps=list(c))

    def grid(self):
        W = R["wind"]
        items = [("Grid Solutions revenue, 2023", W["grid23"], GOOD, mn(W["grid23"])),
                 ("Grid Solutions revenue, 2025", W["grid25"], GOOD, mn(W["grid25"])),
                 ("Power segment EBITDA, 2025 (gas turbines, nuclear, hydro)", W["poweb"], GAS, mn(W["poweb"])),
                 ("Electrification segment EBITDA, 2025", W["eleceb"], WIND, mn(W["eleceb"])),
                 ("Wind segment EBITDA, 2025", W["windeb"][2025], COST, mn(W["windeb"][2025]))]
        rows = hbars(items, max_value=7000, x0=0.6, top=1.8, row=0.8, length=5.0, size=16, bar_h=0.45)
        py = draw.pylon(1.4).move_to([-5.6, -2.4, 0])
        hd = tx("The rest of GE Vernova", 21, WHITE, bold=True).to_edge(UP, buff=0.5)
        src = source("GE Vernova Inc., Form 10-K for 2025", size=12)
        beat(self,
             "<bookmark mark='a'/> Meanwhile the same company's grid business, transformers, switchgear and high-voltage links, "
             f"grew from {W['grid23']:,.0f} million dollars of revenue in 2023 <bookmark mark='b'/> to {W['grid25']:,.0f} "
             f"million in 2025. <bookmark mark='c'/> Its gas turbine and power business earned {W['poweb']:,.0f} million "
             f"<bookmark mark='d'/> and its electrification arm {W['eleceb']:,.0f} million, <bookmark mark='e'/> while wind lost "
             "money. Every new solar farm, wind farm and data centre needs a connection, and in this series' reading the "
             "equipment to make one has become the scarce part.",
             base=[rows.axis, hd, py, src], steps=list(rows))

    def factors(self):
        cf = R["capital"]["cf"]
        items = [("nuclear", 100 * cf["nuclear"]["cf"], NUC, f"{100 * cf['nuclear']['cf']:.0f}%"),
                 ("wind", 100 * cf["wind"]["cf"], WIND, f"{100 * cf['wind']['cf']:.0f}%"),
                 ("hydro", 100 * cf["hydro"]["cf"], HYDRO, f"{100 * cf['hydro']['cf']:.0f}%"),
                 ("solar (utility scale)", 100 * cf["solar"]["cf"], SOLAR, f"{100 * cf['solar']['cf']:.0f}%")]
        rows = hbars(items, max_value=100, x0=-0.4, top=1.6, row=0.85, length=5.6, size=18, bar_h=0.5)
        hd = tx("Capacity factors in America, 2025: output over what full power all year would give", 20, WHITE, bold=True).to_edge(UP, buff=0.5)
        fit(hd)
        src = source("EIA, Electric Power Annual 2025, Table 4.8.B", size=12)
        beat(self,
             "<bookmark mark='a'/> One more number explains much of the rest. A kilowatt of capacity is not a kilowatt of "
             f"output. American nuclear plants ran at {100 * cf['nuclear']['cf']:.0f} per cent of their full power over 2025, "
             f"wind farms at {100 * cf['wind']['cf']:.0f} per cent, solar farms at {100 * cf['solar']['cf']:.0f}: the wind drops "
             "and the sun sets. So a gigawatt of solar delivers about a quarter of what a gigawatt of nuclear does, and the "
             "grid must find the rest elsewhere.",
             base=[rows.axis, hd, src], steps=[rows])

    def lesson_(self):
        lesson(self, "Wind, and the grid's equipment",
               [("onshore wind is among the cheapest new power", WIND),
                ("but its Western makers have lost money, offshore most of all", COST),
                ("the scarce, profitable equipment is the grid's", GOOD),
                ("and a kilowatt of wind or sun is far less than a kilowatt of output", SOLAR)],
               "So: <bookmark mark='a'/> onshore wind is among the cheapest new power. <bookmark mark='b'/> Its largest American "
               "maker has still lost money on it, offshore most of all. <bookmark mark='c'/> The scarce and profitable equipment "
               "is the grid's: transformers and connections. <bookmark mark='d'/> And a kilowatt of wind or sun is far less than "
               "a kilowatt of steady output.")
