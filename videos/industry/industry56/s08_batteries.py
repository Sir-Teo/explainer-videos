from __future__ import annotations

from videos.industry.industry56.common import *  # noqa: F403


class Batteries(VoiceoverScene):
    def construct(self):
        card(self, 6, "Batteries and cars", "How did the battery become the transition's second engine?",
             "Chapter six. Batteries and cars. The same learning curve that made solar cheap made batteries cheap, and the "
             "electric car is the biggest buyer of them. That pulls the whole chain behind it, from lithium mines to the grid.",
             lit=("unit", "change"))
        self.pack()
        self.share()
        self.lithium()
        self.makers()
        self.storage()
        self.lesson_()

    def pack(self):
        B = R["batteries"]
        car = draw.car(2.6).move_to([-4.2, 0.4, 0])
        bp = draw.battery_pack(2.0).move_to([-4.2, -1.2, 0])
        c = stat_cards([(f"${B['bat'][2008] * 60 / 1000:,.0f}k", "a 60 kWh pack at 2008's cost (2023 dollars)", COST),
                        (f"${B['pack_ev']:,.1f}k", "the same pack at 2023's", BATT)], y=0.4, size=44, span=8.0)
        c.shift(RIGHT * 1.8)
        tag = estimate_tag("DOE's pack costs (Fact of the Week #1354) times a 60 kWh pack: this series' arithmetic", size=12)
        beat(self,
             "<bookmark mark='a'/> A typical electric car carries a battery of about sixty kilowatt-hours. At 2008's cost, in "
             f"today's money, that pack alone would have cost about {B['bat'][2008] * 60 / 1000:,.0f} thousand dollars, a sum "
             "that would have put the car beyond almost every buyer. <bookmark mark='b'/> At 2023's cost, about a tenth as much. "
             "That fall, more than anything, is what made the electric car something ordinary buyers could consider.",
             base=[car, bp, tag], steps=list(c))

    def share(self):
        B = R["batteries"]
        ev = R["batteries"]["share"]
        ser = {"world": ({float(y): v for y, v in ev.items()}, BATT)}
        ch = line_chart(ser, x=(2012, 2025), y=(0, 60), xticks=[2013, 2016, 2019, 2022, 2025], yticks=[0, 20, 40, 60],
                        xfmt=lambda v: f"{int(v)}", yfmt=lambda v: f"{v:.0f}%", ylabel="electric cars' share of new car sales",
                        width=7.6, height=4.0, center=(-1.8, -0.45))
        pts = VGroup(marker(ch.ax, 2025, B["share_cn"], f"China {B['share_cn']:.0f}%", CN, side=LEFT),
                     marker(ch.ax, 2025, B["share_eu"], f"Europe {B['share_eu']:.0f}%", EU, side=LEFT),
                     marker(ch.ax, 2025, B["share_us"], f"United States {B['share_us']:.0f}%", US, side=LEFT))
        src = source("IEA, Global EV Outlook 2026, via Our World in Data (electric-car-sales-share), CC BY 4.0", size=12)
        beat(self,
             "<bookmark mark='a'/> Cheaper packs made the cars sell. Electric cars, counting plug-in hybrids, were about one "
             f"new car in forty sold worldwide in 2018, and one in four by {B['ev_year']}. <bookmark mark='b'/> The split by "
             "country is stark: more than half of new cars in China, more than a quarter in Europe, one in ten in the United "
             f"States. There were about {B['stock'] / 1e6:.0f} million on the world's roads, and each one is a battery, a set of "
             "motors and a charging cable that did not exist in the old car's chain.",
             base=[ch.frame, src], steps=[ch.lines["world"], pts])

    def lithium(self):
        B = R["batteries"]
        ser = {"Albemarle": ({float(y): v for y, v in B["alb"].items()}, "#C9D3E0"),
               "SQM": ({float(y): v for y, v in B["sqm"].items()}, BATT)}
        ch = line_chart(ser, x=(2019, 2025), y=(0, 12), xticks=[2019, 2021, 2023, 2025], yticks=[0, 4, 8, 12],
                        xfmt=lambda v: f"{int(v)}", yfmt=lambda v: f"${v:.0f}bn", ylabel="revenue, US$ billion",
                        width=7.6, height=4.0, center=(-1.6, -0.45))
        src = source("SEC company facts (Albemarle's Forms 10-K; SQM's Forms 20-F, to 2024)", size=12)
        beat(self,
             "<bookmark mark='a'/> Upstream, the miners rode a boom and a bust. Lithium is the metal the cells cannot do "
             "without, and when every car maker wanted it at once its price soared. Albemarle, a large American producer, almost "
             "tripled its revenue between 2021 and 2023, then lost almost half of it by 2025. <bookmark mark='b'/> Chile's SQM, "
             "one of the world's largest, rode the same wave up and down. Albemarle's own report says its lithium sales depend "
             "'strongly' on the price of lithium, which no single miner sets: the price is the business.",
             base=[ch.frame, src], steps=[VGroup(ch.lines[n], ch.labels[n]) for n in ser])

    def makers(self):
        B = R["batteries"]
        items = [(str(y), v, WIND if y < 2025 else COST, bn(v, 1)) for y, v in B["tsla"].items() if y >= 2020]
        rows = hbars(items, max_value=110, x0=-0.4, top=1.8, row=0.62, length=5.6, size=17, bar_h=0.38)
        hd = tx("Tesla's revenue (cars, energy storage, services)", 21, WHITE, bold=True).to_edge(UP, buff=0.5)
        src = source("SEC company facts (Tesla's Forms 10-K)", size=12)
        beat(self,
             "<bookmark mark='a'/> The best-known maker of electric cars grew fast and then stopped. Tesla's revenue tripled "
             "from 2020 to 2023 and has slipped a little since. Electric cars now compete on price, as the panels did before "
             "them, and Part 17 showed where the cheapest are made.",
             base=[rows.axis, hd, src], steps=[rows])

    def storage(self):
        B = R["batteries"]
        cap = R["system"]["cap"]
        c = stat_cards([(f"{cap.get('Hydroelectric Pumped Storage', 0):.0f} GW", "America's pumped hydro storage, 2025", HYDRO),
                        (bn(B["flnc"][max(B["flnc"])], 2), f"Fluence's revenue, fiscal {max(B['flnc'])} (grid batteries)", BATT)],
                       y=0.6, size=40, span=10.0)
        bp = draw.battery(1.2, BATT, 0.8).move_to([0, -1.6, 0])
        src = source("EIA, Electric Power Annual 2025; SEC company facts (Fluence's Forms 10-K)", size=12)
        beat(self,
             "<bookmark mark='a'/> The same cells now go onto the grid. For a century the grid's storage was water: pumped "
             "uphill into a reservoir when power was cheap, and let down through turbines when it was dear. America has about "
             f"{cap.get('Hydroelectric Pumped Storage', 0):.0f} gigawatts of it. <bookmark mark='b'/> Batteries in shipping "
             "containers are the new kind; Fluence, which builds them, took in "
             f"{B['flnc'][max(B['flnc'])]:.1f} billion dollars in its latest year. They hold a few hours of power, enough to "
             "move the midday sun into the evening, which is exactly the gap that solar opens.",
             base=[bp, src], steps=list(c))

    def lesson_(self):
        lesson(self, "Batteries and cars",
               [("a battery pack fell ninety per cent in fifteen years", BATT),
                ("cheaper packs sold the cars: a quarter of new cars worldwide", WIND),
                ("lithium boomed and bust with them", "#C9D3E0"),
                ("and the same cells now store the grid's sunshine for the evening", SOLAR)],
               "<bookmark mark='a'/> The battery repeated solar's story: a pack fell ninety per cent in fifteen years, "
               "<bookmark mark='b'/> the cheaper packs sold the cars, <bookmark mark='c'/> the metal behind them boomed and "
               "bust, <bookmark mark='d'/> and the same cells now carry the grid's midday sunshine into the evening. Which raises "
               "the question the next chapter asks: how much of a whole power system can run on sun, wind and a few hours of "
               "storage?")
