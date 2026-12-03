from __future__ import annotations

from videos.industry.industry42.common import *  # noqa: F403


class Power(VoiceoverScene):
    def construct(self):
        card(self, 8, "Power", "How much electricity does AI need, and is power the bill or the limit?",
             "Chapter eight. Power: what the machines draw from the grid, and whether electricity is the bill or the "
             "bottleneck.", lit=("make", "change"))
        self.one()
        self.gigawatt()
        self.bill()
        self.training()
        self.nation()
        self.limit()
        self.lesson()

    def one(self):
        P = R["power"]
        bd = draw.gpu_board(2.4).move_to([-4.4, 0.6, 0])
        c = stat_cards([(f"{1000 * P['tdp']:.0f} watts", "one accelerator, at full power", CHIP),
                        (f"x {P['pue']:.2f}", "the building: cooling, power supplies, lights", POWER),
                        (f"about {P['kw']:.1f} kW", "drawn from the grid, per accelerator", LOSS)], y=0.6, size=34, span=8.6)
        c.shift(RIGHT * 2.2)
        cmp = tx("about as much as a household kettle, running all day and all night", 17, GREY_B).to_edge(DOWN, buff=0.9)
        src = source("Llama 3.1 model card (H100, 700 W); LBNL, US data centre energy report, 2025 update (average PUE, 2024)", size=12)
        beat(self,
             "Start with one chip. <bookmark mark='a'/> A top accelerator draws about seven hundred watts when it is working "
             "hard. <bookmark mark='b'/> The building around it uses more: fans and chillers to carry the heat away, power "
             "supplies, lights. The industry measures this overhead with a ratio it calls power usage effectiveness: the "
             "building's whole draw over its computers' draw. Across American data centres in 2024 it averaged one point four "
             "five. <bookmark mark='c'/> So each accelerator takes about a kilowatt from the grid, <bookmark mark='d'/> "
             "about as much as a kettle, boiling day and night, for years.",
             base=[bd, src], steps=[c[0], c[1], c[2], cmp])

    def gigawatt(self):
        P = R["power"]
        plants = VGroup(draw.gas_plant(1.5), draw.cooling_tower(1.6), draw.pylon(1.5)).arrange(RIGHT, buff=0.5).move_to([-3.8, 0.5, 0])
        halls = draw.data_hall(3.6, halls=3).move_to([3.4, 0.6, 0])
        a = tx(f"one gigawatt: a large power station's output, about {P['per_gw'] / 1e6:.0f} million accelerators", 18, POWER,
               bold=True).move_to([0, -1.7, 0])
        b = tx(f"the Works' cluster of chapter ten: {R['cluster']['gpus']:,} accelerators, about {P['cluster_mw']:.0f} megawatts",
               17, CLOUD, bold=True).move_to([0, -2.4, 0])
        tag = estimate_tag("this film's arithmetic: 0.7 kW times the 2024 average overhead", size=12)
        beat(self,
             "Now scale it up. The industry plans its buildings in megawatts and gigawatts, a gigawatt being about the output "
             "of one large power station. <bookmark mark='a'/> At a kilowatt each, a gigawatt runs about a million "
             "accelerators. <bookmark mark='b'/> The model cluster this film uses in chapter ten, a hundred thousand "
             "accelerators, needs about a hundred megawatts: a small power station of its own. When companies announce "
             "campuses of several gigawatts, they mean several million chips, and several power stations.",
             base=[plants, halls, tag], steps=[a, b])

    def bill(self):
        P = R["power"]
        items = [("the rent a customer pays", P["rent"], CLOUD, f"${P['rent']:.2f}"),
                 ("the chip wearing out: its cost over five years", P["dep_hour"], LOSS, f"${P['dep_hour']:.2f}"),
                 ("the electricity, at September 2026's industrial price", P["per_hour"], POWER, f"${P['per_hour']:.2f}")]
        rows = hbars(items, max_value=2.8, x0=1.6, top=1.3, row=1.15, length=4.4, size=16, bar_h=0.6)
        hd = tx("One accelerator for one hour, US$", 22, WHITE, bold=True).to_edge(UP, buff=0.8)
        src = source(f"EIA, Electric Power Monthly, table 5.6.A ({P['price']:.2f} cents a kWh); the Works' cluster; this film's arithmetic", size=12)
        beat(self,
             "Is power the big cost? <bookmark mark='a'/> A customer renting an accelerator in the Works pays two and a half "
             "dollars an hour. <bookmark mark='b'/> The chip itself, wearing out over five years, costs more than a dollar of "
             "that. <bookmark mark='c'/> The electricity, at what American factories paid for power in September, is about "
             "ten cents. Power is a small part of the bill. The chips are the cost; the power is something else.",
             base=[rows.axis, hd, src], steps=list(rows))

    def training(self):
        P = R["power"]
        homes = VGroup(*[draw.house(0.42, GREY_A) for _ in range(20)]).arrange_in_grid(rows=2, cols=10, buff=0.18).move_to([0, -1.2, 0])
        c = stat_cards([(f"{P['train_gwh']:.0f} GWh", "to train Meta's largest Llama 3.1, at its chips' rated power", CHIP),
                        (f"{P['train_homes']:,.0f}", "American homes' electricity for a year", POWER)], y=1.4, size=38, span=10)
        note = tx("each house: a hundred homes", 14, GREY_B).next_to(homes, DOWN, buff=0.2)
        src = source("Llama 3.1 model card (30.84 million H100-hours, 700 W); EIA, average US home, 2022", size=12)
        beat(self,
             "What does one model take? <bookmark mark='a'/> Meta's largest Llama ran its chips for about thirty-one million "
             "hours. At their rated seven hundred watts, that is about twenty-two gigawatt-hours, before the building's "
             "overhead. <bookmark mark='b'/> An average American home uses about eleven thousand kilowatt-hours a year, so "
             "the training took about what two thousand homes use in a year. <bookmark mark='c'/> A small town. One model is "
             "not what strains the grid. Millions of chips, serving all day, are.",
             base=[src], steps=[c[0], c[1], VGroup(homes, note)])

    def nation(self):
        P = R["power"]
        lo, hi = P["span30"]
        items = [("2024", P["twh24"], POWER, f"{P['twh24']:.0f} TWh"), ("2030, the middle case", P["twh30"], LOSS, f"{P['twh30']:.0f} TWh")]
        bars = vbars(items, base_y=-2.3, height=3.9, width=1.9, gap=1.6, size=17, max_value=860)
        bars.move_to([-2.6, -0.3, 0])
        top = bars[1][0].get_top()
        whisk = VGroup(Line([top[0], -2.3 + 3.9 * lo / 860, 0], [top[0], -2.3 + 3.9 * hi / 860, 0], stroke_color=GREY_A, stroke_width=3),
                       tx(f"range {lo}-{hi} TWh", 14, GREY_A).next_to([top[0], -2.3 + 3.9 * hi / 860, 0], RIGHT, buff=0.15))
        side = VGroup(tx(f"{P['share24']}% of America's electricity in 2024", 18, POWER, bold=True),
                      tx(f"about {P['homes24'] / 1e6:.0f} million homes' worth", 16, GREY_A),
                      tx(f"{P['share30']}% in 2030 on the middle case", 18, LOSS, bold=True),
                      tx("AI servers, more than half of data centres' use by then", 16, GREY_A)
                      ).arrange(DOWN, aligned_edge=LEFT, buff=0.12).move_to([3.7, 0.3, 0])
        hd = tx("Electricity used by America's data centres", 22, WHITE, bold=True).to_edge(UP, buff=0.7)
        src = source("Lawrence Berkeley National Laboratory, United States Data Center Energy Usage Report: 2025 Update (June 2026)", size=12)
        beat(self,
             "And the whole country? The Department of Energy's Lawrence Berkeley laboratory counts it. <bookmark mark='a'/> "
             "In 2024 America's data centres used about four point seven per cent of the nation's electricity: as much as "
             "eighteen million homes. <bookmark mark='b'/> Its middle case for 2030 is more than three times as much, close to "
             "twelve per cent of the country's power, with servers for AI using more than half of it. <bookmark mark='c'/> "
             "But look at the range. Its scenarios run from about nine and a half to fifteen per cent, because nobody knows "
             "how many chips will be bought, or how hard they will be worked.",
             base=[hd, src], steps=[VGroup(bars[0], side[:2]), VGroup(bars[1], side[2:]), whisk])

    def limit(self):
        P = R["power"]
        pyl = VGroup(*[draw.pylon(1.3) for _ in range(4)]).arrange(RIGHT, buff=0.9).move_to([-1.6, 1.4, 0])
        wires = VGroup(*[Line(pyl[i].get_top() + DOWN * 0.25, pyl[i + 1].get_top() + DOWN * 0.25, stroke_color=GREY_B, stroke_width=1.5)
                         for i in range(3)])
        hall = draw.data_hall(2.6, halls=2).move_to([4.6, 1.2, 0])
        c = stat_cards([(f"{P['gw30']:.0f} GW", "of grid connections needed by 2030, the middle case", LOSS),
                        ("half", "how much of its connection a data centre uses, on average", GREY_A)], y=-1.4, size=38, span=10)
        src = source("LBNL, 2025 Update: interconnection capacity at 50% average utilization", size=12)
        beat(self,
             "So electricity is cheap, but getting it is not. <bookmark mark='a'/> A new data centre needs a connection to "
             "the grid, and a utility may need new lines, substations and power stations to supply it, which take years "
             "to approve and build. <bookmark mark='b'/> The laboratory reckons that its middle case needs about a hundred "
             "and fifty gigawatts of grid connections by 2030, <bookmark mark='c'/> partly because a data centre, built with "
             "spare capacity for safety, uses only about half of what it is connected for. The binding question for a "
             "cloud is often not the price of power but the date it arrives, which is why the clouds now sign for power "
             "stations as they once signed for buildings.",
             base=[src], steps=[VGroup(pyl, wires, hall), c[0], c[1]])

    def lesson(self):
        lines = [("an accelerator draws about a kilowatt, building included", CHIP),
                 ("power is a few per cent of an accelerator's cost", POWER),
                 ("data centres may use a tenth of America's power by 2030", LOSS),
                 ("the limit is connecting to the grid, not paying for it", CLOUD)]
        g = VGroup(*[tx(t, 20, c, bold=True) for t, c in lines]).arrange(DOWN, aligned_edge=LEFT, buff=0.42).move_to([0, -0.1, 0])
        beat(self,
             "In short: <bookmark mark='a'/> each accelerator draws about a kilowatt, with its building. "
             "<bookmark mark='b'/> Its electricity is a few per cent of what it costs. <bookmark mark='c'/> Together they "
             "may use a tenth of America's power by the end of the decade, or more. <bookmark mark='d'/> And the "
             "constraint is the connection to the grid, which takes years. Parts 13 and 37 follow the power stations and "
             "the buildings.",
             base=[head("Power")], steps=list(g))
