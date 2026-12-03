from __future__ import annotations

from videos.industry.industry56.common import *  # noqa: F403


class Hook(VoiceoverScene):
    def construct(self):
        self.curve()
        self.fit_()
        self.forecasts()
        self.system()
        self.title()

    def _chart(self):
        H = R["hook"]
        ser = {"solar modules": ({math.log10(H["cum"][y]) + 1: math.log10(H["price"][y]) + 1 for y in H["years"]}, SOLAR)}
        ch = line_chart(ser, x=(0, 8), y=(0, 3.3), xticks=[0, 2, 4, 6, 8], yticks=[0, 1, 2, 3], xfmt=lambda v: mw_fmt(v - 1),
                        yfmt=lambda v: price_fmt(v - 1),
                        ylabel="module price, US$ per watt (inflation-adjusted, log scale)",
                        xlabel="solar capacity ever installed (log scale)", width=8.6, height=4.4, center=(-0.6, -0.35))
        return ch

    def curve(self):
        H = R["hook"]
        ch = self._chart()
        m0 = marker(ch.ax, math.log10(H["c0"]) + 1, math.log10(H["p0"]) + 1, f"{H['y0']}: ${H['p0']:.0f} a watt, {H['c0']:.2f} MW", SOLAR, side=RIGHT)
        m1 = marker(ch.ax, math.log10(H["c1"]) + 1, math.log10(H["p1"]) + 1, f"{H['y1']}: ${H['p1']:.2f}, {H['c1'] / 1e6:.1f} TW", GOOD, side=LEFT)
        src = source("IRENA and Nemet via Our World in Data (solar-pv-prices-vs-cumulative-capacity), CC BY 4.0", size=12)
        beat(self,
             "Look at the solar panels on a neighbour's roof. They are the end of one of the steepest price falls in the "
             "history of manufacturing. "
             f"<bookmark mark='a'/> In {H['y0']} a solar module, the glass-fronted panel that turns light into current, cost "
             f"about {H['p0']:.0f} dollars a watt in today's money, and the whole world had installed about half a megawatt, "
             "less than one small solar farm today. <bookmark mark='b'/> Fifty years later a module costs about a tenth of a "
             "dollar a watt, and the world has installed millions of times as much. <bookmark mark='c'/> On scales like these, "
             "where each step is ten times the last, the path is almost a straight line: the more panels the world had built, "
             "the cheaper the next one was.",
             base=[ch.frame, src], steps=[m0, m1, ch.lines["solar modules"]])

    def fit_(self):
        H = R["hook"]
        c = stat_cards([(f"{H['lr']:.0f}%", "fall in price for each doubling of capacity, fitted 1975-2025", SOLAR),
                        (f"{H['doublings']:.0f}", "doublings of capacity since 1975", WIND),
                        (f"{H['fall']:.1f}%", "fall in price", GOOD)], y=0.6, size=44, span=12.0)
        note = tx(f"the rule is often called Swanson's law, after the founder of SunPower; Wright found the same for aircraft in {get('wright56.year')}",
                  15, GREY_A).move_to([0, -1.4, 0])
        fit(note)
        tag = estimate_tag(f"this series' least-squares fit of log price on log capacity (R² {H['r2']:.2f})", size=12)
        beat(self,
             "<bookmark mark='a'/> Fit a line through those points and it says something simple: every time the world's solar "
             f"capacity doubled, the price of a module fell by about a quarter, {H['lr']:.0f} per cent. <bookmark mark='b'/> And "
             "capacity has doubled again and again, about twenty-two times in fifty years. <bookmark mark='c'/> Take a quarter "
             "off twenty-two times and almost nothing is left: the price has fallen by more than ninety-nine per cent. The "
             "pattern is called a learning curve. The more a whole industry makes, the better its factories get at making it: "
             "bigger plants, thinner slices of silicon, fewer wasted steps and a thousand small fixes. An American engineer, "
             "Theodore Wright, found the same rule in aircraft factories in the nineteen-thirties.",
             base=[note, tag], steps=list(c))

    def forecasts(self):
        C = R["called"]
        items = [(f"projected in the {e} outlook", v, GREYED if e < 2016 else WIND, f"{v:.0f} billion kWh") for e, v in C["f25"].items() if e in (2010, 2014, 2017, 2020)]
        items.append(("what happened", C["a25"], SOLAR, f"{C['a25']:.0f} billion kWh"))
        rows = hbars(items, max_value=420, x0=-0.6, top=1.6, row=0.75, length=6.2, size=17, bar_h=0.46)
        hd = tx("America's solar generation in 2025, as the EIA projected it", 21, WHITE, bold=True).to_edge(UP, buff=0.6)
        src = source("EIA, Annual Energy Outlooks 2010-2020 (Table 16) and Electric Power Annual 2025", size=12)
        beat(self,
             "<bookmark mark='a'/> The rule was known for decades, and the experts kept expecting it to stop. In "
             f"{list(C['f25'])[0]}, America's Energy Information Administration, the government's own statisticians of energy, "
             "projected how much electricity the country would make from the sun in 2025. <bookmark mark='b'/> Each later "
             "outlook raised the figure, and each was still too low. <bookmark mark='c'/> What came was about twenty times the "
             "first projection. Why careful forecasters missed by so much, in the same direction, year after year, is a question "
             "this film comes back to at the end.",
             base=[rows.axis, hd, src], steps=[rows[:1], rows[1:4], rows[4:]])

    def system(self):
        icons = VGroup(draw.solar_farm(3, 0.7), draw.wind_turbine(1.6), draw.battery_pack(1.6), draw.car(1.6), draw.pylon(1.4)
                       ).arrange(RIGHT, buff=0.55).move_to([0, 1.5, 0])
        fit(icons, 12)
        lines = VGroup(tx("Part 8's oil and gas, Part 9's metals, Part 13's power, Part 15's chips, Part 17's cars", 18, GREY_A, bold=True),
                       tx("read here as one machine being rebuilt at once", 19, SOLAR, bold=True),
                       tx("by makers in a few countries, paid for with borrowed money and public subsidy", 19, WIND, bold=True)
                       ).arrange(DOWN, aligned_edge=LEFT, buff=0.34).move_to([0, -1.2, 0])
        for m in lines:
            fit(m, 12)
        tag = estimate_tag("this series' reading", size=12)
        beat(self,
             "<bookmark mark='a'/> This part opens the series' tenth act, which reads earlier industries as one system. Oil and "
             "gas, metals, electricity, chips and cars are being rebuilt at the same time, <bookmark mark='b'/> as one "
             "machine: panels, turbines, batteries, wires and electric motors. <bookmark mark='c'/> It is built by a handful of "
             "makers in a few countries, with borrowed money and public subsidy, and this part follows the money through it.",
             base=[icons, tag], steps=list(lines))

    def title(self):
        card_ = part_title(PART, ASK)
        if card_.width > 13:
            card_.scale_to_fit_width(13)
        with self.voiceover("Industry, Built. Part fifty-six: the energy transition. What does it cost to rebuild the energy "
                            "system, and who is making the equipment?"):
            self.play(FadeIn(card_[0]), FadeIn(card_[1:3], shift=UP * 0.15), run_time=1.0)
            self.play(Create(card_[3]), Write(card_[4]), run_time=2)
        self.clear_scene()
