from __future__ import annotations

from videos.industry.industry57.common import *  # noqa: F403


class Shortage(VoiceoverScene):
    def construct(self):
        card(self, 5, "Lean, and the chip shortage", "What did keeping no stock cost when chips ran out?",
             "Chapter five. Lean, and the chip shortage. Toyota taught the world's factories to keep almost no stock: parts "
             "arrive just in time, and any problem shows at once. It is efficient, and it is a bet that supply will not fail.",
             lit=("make", "change"))
        self.assemblies()
        self.inventory()
        self.prices()
        self.chips()
        self.bet()
        self.lesson_()

    def assemblies(self):
        S = R["shortage"]
        ser = {"cars and light trucks assembled": ({k: v for k, v in S["asm"].items()}, CAR)}
        ch = line_chart(ser, x=(2018, 2027), y=(0, 14), xticks=[2018, 2020, 2022, 2024, 2026], yticks=[0, 4, 8, 12],
                        xfmt=lambda v: f"{int(v)}", yfmt=lambda v: f"{v:.0f}m", ylabel="American vehicle assemblies, million a year (annual rate)",
                        width=8.2, height=4.2, center=(-1.0, -0.4))
        m = marker(ch.ax, S["asm_low"][1], S["asm_low"][0], f"{S['asm_low'][0]:.1f}m", SHOCK, side=DOWN)
        src = source("Federal Reserve, industrial production: motor vehicle assemblies, via FRED (MVAAUTLTTS)", size=12)
        beat(self,
             f"<bookmark mark='a'/> American factories assembled cars and light trucks at about {S['asm19']:.1f} million a year in "
             "2019. In spring 2020 the pandemic shut them. <bookmark mark='b'/> They reopened, and then, through 2021, they "
             f"could not get chips: assemblies averaged {S['asm21']:.1f} million and fell to an annual rate of "
             f"{S['asm_low'][0]:.1f} million in the autumn, while buyers queued for cars.",
             base=[ch.frame, src], steps=[ch.lines["cars and light trucks assembled"], m])

    def inventory(self):
        S = R["shortage"]
        ser = {"cars in stock over monthly sales": ({k: v for k, v in S["inv"].items()}, STOCK)}
        ch = line_chart(ser, x=(2018, 2027), y=(0, 4.5), xticks=[2018, 2020, 2022, 2024, 2026], yticks=[0, 1, 2, 3, 4],
                        xfmt=lambda v: f"{int(v)}", yfmt=lambda v: f"{v:.1f}", ylabel="months of sales in dealers' stock",
                        width=8.2, height=4.2, center=(-1.0, -0.4))
        m = marker(ch.ax, S["inv_low"][1], S["inv_low"][0], f"{S['inv_low'][0]:.2f} months", SHOCK, side=DOWN)
        src = source("BEA, auto inventory/sales ratio, via FRED (AISRSA)", size=12)
        beat(self,
             f"<bookmark mark='a'/> Dealers' lots emptied. In 2019 they held about {S['inv19']:.1f} months of sales in stock. "
             f"<bookmark mark='b'/> By early 2022 it was {S['inv_low'][0]:.2f}: less than two weeks. Prices for new and used "
             f"cars rose. In late 2026 the ratio was back to {S['inv_last']:.1f}.",
             base=[ch.frame, src], steps=[ch.lines["cars in stock over monthly sales"], m])

    def prices(self):
        S = R["shortage"]
        ser = {"used cars and trucks": ({k: v for k, v in S["used"].items()}, CAR)}
        ch = line_chart(ser, x=(2018, 2027), y=(0, 240), xticks=[2018, 2020, 2022, 2024, 2026], yticks=[0, 50, 100, 150, 200],
                        xfmt=lambda v: f"{int(v)}", yfmt=lambda v: f"{v:.0f}", ylabel="consumer prices of used cars and trucks, 1982-84 = 100",
                        width=8.2, height=4.0, center=(-1.0, -0.45))
        pk, when = S["used_peak"]
        rise = 100 * (pk / S["used_jan21"] - 1)
        m = marker(ch.ax, when, pk, f"+{rise:.0f}%", SHOCK, side=UP)
        src = source("BLS, CPI-U: used cars and trucks (CUUR0000SETA02), via FRED; Part 17's Filing Room extract", size=12)
        beat(self,
             "<bookmark mark='a'/> With few new cars to sell, buyers turned to used ones, and used cars became scarce too. "
             f"<bookmark mark='b'/> Their consumer prices rose about {rise:.0f} per cent between January 2021 and "
             "the peak in mid-2022, and never fell back to where they had been. A chip worth a few dollars had moved the price "
             "of every second-hand car in America.",
             base=[ch.frame, src], steps=[ch.lines["used cars and trucks"], m])

    def chips(self):
        S = R["shortage"]
        ser = {"chips and electronic components": ({k: v for k, v in S["chips"].items()}, CHIP)}
        ch = line_chart(ser, x=(2018, 2027), y=(0, 160), xticks=[2018, 2020, 2022, 2024, 2026], yticks=[0, 50, 100, 150],
                        xfmt=lambda v: f"{int(v)}", yfmt=lambda v: f"{v:.0f}", ylabel="American output index, 2017 = 100",
                        width=8.2, height=4.0, center=(-1.0, -0.45))
        src = source("Federal Reserve, industrial production: semiconductors and other electronic components (IPG3344S)", size=12)
        beat(self,
             "<bookmark mark='a'/> Chip output did not collapse: America's own output of chips and components kept "
             "rising through the shortage. In this series' reading, car makers had cut their orders when sales collapsed in 2020, "
             "chipmakers sold the capacity to makers of laptops and phones, and when car makers came back the lines were "
             "full: lean ordering, more than a lost factory, made the shortage.",
             base=[ch.frame, src], steps=[ch.lines["chips and electronic components"]])

    def bet(self):
        U = R["run"]
        c = stat_cards([(bn(U["lean"]), "cars lost in the Works with 5 days of resin in stock", SHOCK),
                        (bn(U["pa_loss"]), "with 10 days", STOCK),
                        (bn(U["full"]), "with 40 days", SAFE)], y=0.6, size=40, span=11.0)
        tag = estimate_tag(f"the Works: the resin plant stops for {U['days']} days", size=12)
        beat(self,
             "<bookmark mark='a'/> Back in the Works, the bet is plain. With five days of stock, the resin plant's ninety-day "
             f"outage costs {U['lean']:.0f} billion dollars of cars; <bookmark mark='b'/> with ten, {U['pa_loss']:.0f}; "
             "<bookmark mark='c'/> with forty, nothing. Lean production saves the cost of the stock every year, and loses it "
             "all, and more, in the year the supply fails.",
             base=[tag], steps=list(c))

    def lesson_(self):
        lesson(self, "Lean, and the chip shortage",
               [("lean production keeps days of stock, not weeks", STOCK),
                ("in 2021 American car assembly fell by a sixth for want of chips", CAR),
                ("chip output kept rising; car makers had given up their place in line", CHIP),
                ("a little stock is cheap insurance against a long outage", SAFE)],
               "So: <bookmark mark='a'/> lean production keeps days of stock, not weeks. <bookmark mark='b'/> In 2021 American car "
               "assembly fell by about a sixth for want of chips. <bookmark mark='c'/> Chip output kept rising; car makers, in "
               "this series' reading, had given up their place in line. <bookmark mark='d'/> A little stock is cheap insurance against a long outage, and "
               "lean factories had sold their insurance.")
