from __future__ import annotations

from videos.industry.industry57.common import *  # noqa: F403


class Shocks(VoiceoverScene):
    def construct(self):
        card(self, 6, "Shocks traced", "What do real shocks look like in the data?",
             "Chapter six. Shocks traced. Fires, floods, a pandemic, a ship aground, a war: each tested a different link.",
             lit=("change",))
        self.evergiven()
        self.redsea()
        self.cape()
        self.panama()
        self.gas()
        self.lesson_()

    def evergiven(self):
        D = R["shocks"]["daily"]
        days = sorted(D)
        ser = {"ships through the Suez Canal": ({float(i): D[d] for i, d in enumerate(days)}, SEA)}
        ch = line_chart(ser, x=(0, len(days) - 1), y=(0, 100), xticks=[0, 7, 14, 21, 28], yticks=[0, 25, 50, 75, 100],
                        xfmt=lambda v: days[int(v)][5:], yfmt=lambda v: f"{v:.0f}", ylabel="transit calls a day, March-April 2021",
                        width=8.2, height=4.2, center=(-1.0, -0.4))
        i25 = days.index("2021-03-25")
        m = marker(ch.ax, i25, D["2021-03-25"], f"25 March: {D['2021-03-25']:.0f}", SHOCK, side=RIGHT)
        src = source("IMF PortWatch, daily chokepoint transit calls (estimates from ship positions); Part 27's Register", size=12)
        beat(self,
             "<bookmark mark='a'/> In March 2021 a container ship, the Ever Given, ran aground across the Suez Canal. About "
             "fifty to sixty ships a day had been passing. <bookmark mark='b'/> On 25 March, two. The canal was blocked for "
             f"{R['shocks']['eg']} days; when it reopened, the queue poured through at nearly ninety a day. A week's blockage "
             "of one channel delayed goods worldwide for weeks, but it was over in days.",
             base=[ch.frame, src], steps=[ch.lines["ships through the Suez Canal"], m])

    def redsea(self):
        M = R["shocks"]["monthly"]
        ser = {"Suez Canal": ({k: v for k, v in M["Suez Canal"].items() if k >= 2021}, SEA),
               "Bab el-Mandeb": ({k: v for k, v in M["Bab el-Mandeb Strait"].items() if k >= 2021}, STOCK),
               "Cape of Good Hope": ({k: v for k, v in M["Cape of Good Hope"].items() if k >= 2021}, SAFE)}
        ch = line_chart(ser, x=(2021, 2027), y=(0, 110), xticks=[2021, 2022, 2023, 2024, 2025, 2026, 2027], yticks=[0, 25, 50, 75, 100],
                        xfmt=lambda v: f"{int(v)}", yfmt=lambda v: f"{v:.0f}", ylabel="transit calls a day, monthly average",
                        width=8.2, height=4.2, center=(-1.4, -0.4), nudge={"Bab el-Mandeb": -0.12})
        S = R["shocks"]
        src = source("IMF PortWatch, monthly means of daily chokepoint transit calls", size=12)
        beat(self,
             "<bookmark mark='a'/> A longer test began at the end of 2023, when ships in the Red Sea came under attack. "
             f"Suez traffic fell from about {S['suez23']:.0f} ships a day in 2023 to {S['suez25']:.0f} in 2025. "
             "<bookmark mark='b'/> Through Bab el-Mandeb, the strait at the Red Sea's southern end, it fell by more than half. "
             "<bookmark mark='c'/> And round the Cape of Good Hope, Africa's southern tip, it nearly doubled. The traffic did "
             "not stop; it went the long way. That is the difference between a chokepoint and a wall: a chokepoint has a "
             "way round, at a price.",
             base=[ch.frame, src], steps=[VGroup(ch.lines[n], ch.labels[n]) for n in ser])

    def cape(self):
        S = R["shocks"]
        lines = VGroup(tx("Asia to Europe by Suez: the short way", 19, SEA, bold=True),
                       tx(f"by the Cape: about {get('wk57.cape_nm'):,.0f} nautical miles and {get('wk57.cape_days'):.0f} days more", 19, SAFE, bold=True),
                       tx("more ships needed for the same trade; higher freight rates (Part 27)", 19, STOCK, bold=True),
                       tx(f"in {S['last_label']}, Suez still at {S['suez_last']:.0f} a day", 19, GREY_A, bold=True)
                       ).arrange(DOWN, aligned_edge=LEFT, buff=0.36).move_to([0.6, 0.2, 0])
        for m in lines:
            fit(m, 11)
        tag = estimate_tag("distance and days: this series' assumptions, with ranges in the Register", size=12)
        beat(self,
             "<bookmark mark='a'/> Rerouting is a cost, not a stop. From Asia to northern Europe, Suez is the short way; "
             f"<bookmark mark='b'/> round the Cape is about {get('wk57.cape_nm'):,.0f} nautical miles and some "
             f"{get('wk57.cape_days'):.0f} days longer. <bookmark mark='c'/> So the same trade needs more ships, and freight rates rose, as Part 27 showed. "
             f"<bookmark mark='d'/> Nearly three years on, in {S['last_label']}, Suez was carrying about {S['suez_last']:.0f} ships a "
             "day.",
             base=[tag], steps=list(lines))

    def panama(self):
        S = R["shocks"]
        M = S["monthly"]["Panama Canal"]
        ser = {"Panama Canal": ({k: v for k, v in M.items() if k >= 2021}, SEA)}
        ch = line_chart(ser, x=(2021, 2027), y=(0, 40), xticks=[2021, 2022, 2023, 2024, 2025, 2026, 2027], yticks=[0, 10, 20, 30, 40],
                        xfmt=lambda v: f"{int(v)}", yfmt=lambda v: f"{v:.0f}", ylabel="transit calls a day, monthly average",
                        width=8.2, height=4.0, center=(-1.0, -0.5))
        m = marker(ch.ax, S["pan_low"][1], S["pan_low"][0], f"January 2024: {S['pan_low'][0]:.0f}", SHOCK, side=DOWN)
        src = source("IMF PortWatch; Panama Canal Authority, Advisory to Shipping A-48-2023 (30 October 2023)", size=12)
        beat(self,
             "<bookmark mark='a'/> A chokepoint can also run dry. The Panama Canal lifts ships through locks filled from a lake "
             f"of rainwater, and in 2022 it passed about {S['pan22']:.0f} ships a day. In 2023 the rainy season came late. From "
             "July the canal cut the number of ships it would take each day, and its October rainfall was the lowest on its "
             "records since 1950, so it cut the daily booking slots again and again. <bookmark mark='b'/> By January 2024 "
             f"traffic was down to about {S['pan_low'][0]:.0f} a day. When the rains returned, so did the ships. No one had "
             "attacked the canal or broken it; a dry year had simply narrowed a lane.",
             base=[ch.frame, src], steps=[ch.lines["Panama Canal"], m])

    def gas(self):
        S = R["shocks"]
        ser = {"natural gas in Europe": ({k: v for k, v in S["gas"].items()}, GAS)}
        ch = line_chart(ser, x=(2019, 2027), y=(0, 75), xticks=[2019, 2021, 2023, 2025, 2027], yticks=[0, 20, 40, 60],
                        xfmt=lambda v: f"{int(v)}", yfmt=lambda v: f"${v:.0f}", ylabel="US$ per million British thermal units",
                        width=8.2, height=4.2, center=(-1.0, -0.4))
        m = marker(ch.ax, S["gas_peak"][1], S["gas_peak"][0], f"${S['gas_peak'][0]:.0f}", SHOCK, side=RIGHT)
        src = source("IMF, global price of natural gas, Europe, via FRED (PNGASEUUSDM); Eurostat, production in industry: "
                     "chemicals (C20), Germany", size=12)
        beat(self,
             f"<bookmark mark='a'/> The costliest chokepoint of the decade was a pipeline. Europe paid about {S['gas19']:.1f} "
             "dollars per million British thermal units, the usual unit for gas, in 2019. When Russia cut its pipeline supply "
             f"in 2022, <bookmark mark='b'/> the price reached about {S['gas_peak'][0]:.0f} dollars, more than fifteen times as "
             "much. Gas is both the fuel and the raw material of fertilizer and chemical plants, as Part 12 showed, and they "
             "had no quick substitute. Germany's chemical output, by Eurostat's count, fell by a tenth in 2022 and by a fifth "
             "by 2023, and had not come back by 2025.",
             base=[ch.frame, src], steps=[ch.lines["natural gas in Europe"], m])

    def lesson_(self):
        lesson(self, "Shocks traced",
               [("a blocked or dry canal: days or months of delay, then cleared", SEA),
                ("a dangerous sea: years of longer routes, higher costs", STOCK),
                ("a lost pipeline: a price shock that closed factories", GAS),
                ("the costliest shocks hit inputs with no quick substitute", SHOCK)],
               "Five shocks, one pattern. <bookmark mark='a'/> A blocked canal meant days of delay, a dry one months, and both "
               "cleared. <bookmark mark='b'/> A dangerous sea meant years of longer routes and higher costs. "
               "<bookmark mark='c'/> A lost pipeline meant a price shock that closed factories. <bookmark mark='d'/> The "
               "costliest shocks hit inputs with no quick substitute, which is what the Works found too.")
