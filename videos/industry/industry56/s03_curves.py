from __future__ import annotations

from videos.industry.industry56.common import *  # noqa: F403


class Curves(VoiceoverScene):
    def construct(self):
        card(self, 2, "Learning curves, measured", "Which technologies have learned, and which have not?",
             "Chapter two. Learning curves, measured. The Works assumed learning rates; the real ones can be measured, for the "
             "technologies that have been built in large numbers.", lit=("cost", "change"))
        self.lcoe()
        self.batteries()
        self.battery_rate()
        self.nuclear()
        self.compare()
        self.lesson_()

    def lcoe(self):
        L = R["curves"]["lcoe"]
        names = {"solar_photovoltaic": ("solar", SOLAR), "onshore_wind": ("onshore wind", WIND), "offshore_wind": ("offshore wind", OFFSHORE)}
        ser = {names[k][0]: ({float(y): v for y, v in s.items()}, names[k][1]) for k, s in L.items()}
        ch = line_chart(ser, x=(2010, 2025), y=(0, 450), xticks=[2010, 2013, 2016, 2019, 2022, 2025], yticks=[0, 100, 200, 300, 400],
                        xfmt=lambda v: f"{int(v)}", yfmt=lambda v: f"${v:.0f}", ylabel="levelized cost, US$ per MWh (world average of new projects)",
                        width=8.2, height=4.2, center=(-1.2, -0.4), nudge={"onshore wind": -0.12, "solar": 0.1})
        s, o, f = L["solar_photovoltaic"], L["onshore_wind"], L["offshore_wind"]
        src = source("IRENA, Renewable Power Generation Costs, via Our World in Data (levelized-cost-of-energy), CC BY 4.0", size=12)
        beat(self,
             "<bookmark mark='a'/> First, whole power plants. The International Renewable Energy Agency tracks the levelized cost "
             "of new projects: the price each megawatt-hour would have to fetch, over the plant's whole life, to repay building "
             "it, running it and the money borrowed for it. It is the industry's standard yardstick. <bookmark mark='b'/> For a "
             f"new solar farm it fell from about {s[2010]:.0f} dollars a megawatt-hour in 2010 to {s[max(s)]:.0f} in {max(s)}, "
             "by almost nine-tenths. <bookmark mark='c'/> Onshore wind fell by more than two-thirds, <bookmark mark='d'/> and "
             "offshore wind by about three-fifths. Then all three stopped falling, around 2022. The factories did not forget "
             "how to make panels; something else got more expensive, and chapter three shows what.",
             base=[ch.frame, src], steps=[VGroup()] + [VGroup(ch.lines[n], ch.labels[n]) for n in ("solar", "onshore wind", "offshore wind")])

    def batteries(self):
        C = R["curves"]
        ser = {"battery pack": ({float(y): v for y, v in C["bat"].items()}, BATT)}
        ch = line_chart(ser, x=(2008, 2023), y=(0, 1500), xticks=[2008, 2011, 2014, 2017, 2020, 2023], yticks=[0, 500, 1000, 1500],
                        xfmt=lambda v: f"{int(v)}", yfmt=lambda v: f"${v:,.0f}", ylabel="US$ per kWh of usable capacity, 2023 dollars",
                        width=8.2, height=4.2, center=(-1.0, -0.4))
        m0 = marker(ch.ax, 2008, C["bat"][2008], f"2008: ${C['bat'][2008]:,.0f}", BATT, side=RIGHT)
        m1 = marker(ch.ax, 2023, C["bat"][2023], f"2023: ${C['bat'][2023]:,.0f}", GOOD, side=UP)
        pack = draw.battery_pack(1.8).move_to([4.6, 1.6, 0])
        src = source("US DOE Vehicle Technologies Office, Fact of the Week #1354 (August 2024): light-duty EV pack cost at scale", size=12)
        beat(self,
             "<bookmark mark='a'/> Batteries next. America's Department of Energy estimates what an electric car's lithium-ion "
             "battery pack costs to make at scale, for each kilowatt-hour of energy it can hold. In 2008 that was about "
             f"{C['bat'][2008]:,.0f} dollars, in today's money. <bookmark mark='b'/> <bookmark mark='c'/> By 2023 it was about a "
             "tenth as much: better chemistry, so each cell holds more; bigger and better-run factories; and far more of them, "
             "built first for phones and laptops and then for cars.",
             base=[ch.frame, pack, src], steps=[m0, ch.lines["battery pack"], m1])

    def battery_rate(self):
        C = R["curves"]
        ce = C["cum_ev"]
        ys = [y for y in sorted(C["bat"]) if y in ce]
        ser = {"pack cost": ({math.log10(ce[y]): math.log10(C["bat"][y]) for y in ys}, BATT)}
        ch = line_chart(ser, x=(5, 8), y=(2, 3.2), xticks=[5, 6, 7, 8], yticks=[2, math.log10(200), math.log10(500), 3],
                        xfmt=lambda v: f"{10 ** v / 1e6:g}m", yfmt=lambda v: f"${10 ** v:,.0f}",
                        ylabel="pack cost, US$ per kWh (log scale)", xlabel="electric cars ever sold, worldwide (log scale)",
                        width=8.0, height=4.0, center=(-1.0, -0.45))
        note = tx(f"about {C['bat_lr']:.0f}% cheaper for each doubling of cars sold", 19, BATT, bold=True).move_to([2.0, 2.4, 0])
        tag = estimate_tag(f"this series' fit; cars sold stand in for batteries made, which are not published (R² {C['bat_r2']:.2f})", size=12)
        beat(self,
             "<bookmark mark='a'/> Plot the same costs against the number of electric cars ever sold, a stand-in for the "
             "batteries ever made, and they too fall along a line. <bookmark mark='b'/> Fitted the same way as solar's, about "
             f"{C['bat_lr']:.0f} per cent cheaper for every doubling: slower than solar, but a steady curve with no sign yet of "
             "flattening.",
             base=[ch.frame, tag], steps=[ch.lines["pack cost"], note])

    def nuclear(self):
        C = R["curves"]
        ct = draw.cooling_tower(1.8).move_to([-4.8, 0.3, 0])
        c = stat_cards([(bn(C["vog"], 2), "Georgia Power's final investment in Vogtle Units 3 and 4", NUC),
                        (f"{C['vog_mw']:,.0f} MW", "its share of the two units", WIND),
                        (f"${C['vog_kw']:,.0f}", "per kilowatt", COST)], y=0.4, size=36, span=9.2)
        c.shift(RIGHT * 1.4)
        note = tx(f"against about ${C['sol_capex']:,.0f} a kilowatt for a solar farm in the Works", 17, GREY_A).move_to([1.4, -1.5, 0])
        src = source("The Southern Company, Form 10-K for 2025 (excludes about $0.44bn of capitalized financing costs)", size=12)
        beat(self,
             "<bookmark mark='a'/> Nuclear power has no such curve to fit. America's newest reactors are the two new units at "
             "Plant Vogtle in Georgia, placed in service in 2023 and 2024. Georgia Power, which owns not quite half of them, put "
             f"about {C['vog']:.1f} billion dollars into its share <bookmark mark='b'/> of {C['vog_mw']:,.0f} megawatts: "
             f"<bookmark mark='c'/> about {C['vog_kw']:,.0f} dollars a kilowatt, nearly nine times the Works' solar farm. Two "
             "reactors are far too few to learn from, and each new design starts its curve again.",
             base=[ct, note, src], steps=list(c))

    def compare(self):
        C = R["curves"]
        items = [("solar modules, 1975-2025", C["solar_lr"], SOLAR, f"{C['solar_lr']:.0f}% a doubling"),
                 ("battery packs, 2010-2023 (cars as the measure)", C["bat_lr"], BATT, f"{C['bat_lr']:.0f}% a doubling"),
                 ("new American nuclear", 0.0, NUC, "too few built to measure")]
        rows = hbars(items, max_value=30, x0=0.6, top=1.4, row=1.0, length=4.6, size=18, bar_h=0.55)
        hd = tx("Learning rates, measured", 21, WHITE, bold=True).to_edge(UP, buff=0.6)
        tag = estimate_tag("this series' fits to OWID's and DOE's data", size=12)
        beat(self,
             "<bookmark mark='a'/> So the measured curves sort the technologies. <bookmark mark='b'/> Small, identical units "
             "made by the million in factories, like solar cells and battery cells, learn fast: a factory can try a change on "
             "Monday, see the result on Friday, and copy it to every line. <bookmark mark='c'/> Huge projects built one at a "
             "time on site, like nuclear plants, learn slowly or not at all: a builder may finish one a decade, with different "
             "crews, different regulators and a different design each time. Offshore wind and electrolysers sit between the "
             "two.",
             base=[rows.axis, hd, tag], steps=[rows[0], rows[1], rows[2]])

    def lesson_(self):
        lesson(self, "Learning curves, measured",
               [("solar: a quarter cheaper each doubling, for fifty years", SOLAR),
                ("batteries: about a sixth cheaper each doubling of cars", BATT),
                ("the curve belongs to the factory, not the building site", WIND),
                ("nuclear's few new plants have not learned", NUC)],
               "<bookmark mark='a'/> The curves give a rough rule. Solar has learned by about a quarter a doubling for half a "
               "century, <bookmark mark='b'/> and batteries by about a sixth a doubling of cars. <bookmark mark='c'/> What learns "
               "is the factory, not the building site, <bookmark mark='d'/> which is why nuclear's few new plants have not. But a "
               "cheap panel is not yet cheap power, because the panel has to be paid for long before it makes anything. That is "
               "the next chapter.")
