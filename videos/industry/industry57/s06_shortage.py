from __future__ import annotations

from videos.industry.industry57.common import *  # noqa: F403


class Shortage(VoiceoverScene):
    def construct(self):
        card(self, 5, "Lean, and the chip shortage", "What did keeping no stock cost when chips ran out?",
             "Chapter five. Lean, and the chip shortage. Toyota taught the world's factories to keep almost no stock: parts "
             "arrive just in time, and any problem shows at once. It is efficient, and it is a bet that supply will not fail.",
             lit=("make", "change"))
        self.assemblies()
        self.europe()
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
             "could not get chips, and by the autumn assembly had "
             f"fallen to an annual rate of {S['asm_low'][0]:.1f} million, while buyers queued for cars.",
             base=[ch.frame, src], steps=[ch.lines["cars and light trucks assembled"], m])

    def europe(self):
        F = R["shortage"]["fall"]
        items = [("United States: vehicles assembled", F["United States"], US, f"-{F['United States']:.0f}%"),
                 ("European Union: motor vehicles made", F["European Union"], STOCK, f"-{F['European Union']:.0f}%"),
                 ("Germany: motor vehicles made", F["Germany"], SHOCK, f"-{F['Germany']:.0f}%")]
        rows = hbars(items, max_value=40, x0=0.8, top=1.5, row=1.0, length=5.0, size=18, bar_h=0.55)
        hd = tx("How far car output fell, 2019 to 2021", 21, WHITE, bold=True).to_edge(UP, buff=0.6)
        note = tx("in Europe, 2021 was a worse year for car making than the pandemic year 2020", 17, GREY_A).move_to([0, -1.9, 0])
        fit(note)
        src = source("Federal Reserve via FRED (MVAAUTLTTS, yearly means); Eurostat, production in industry (sts_inpr_a): "
                     "motor vehicles (C29.1), volume index", size=12)
        beat(self,
             "<bookmark mark='a'/> It was not only America. Measured against 2019, America's assemblies fell by about a sixth "
             "in 2021. <bookmark mark='b'/> The European Union's output of motor vehicles, by the count of Eurostat, its "
             "statistics office, fell by more than a quarter, <bookmark mark='c'/> and Germany's by more still. Europe's car "
             "output had already been sliding before the pandemic, so not all of that fall was chips. <bookmark mark='d'/> But in Europe, 2021 "
             "was a worse year for car making than even the pandemic year before it: the factories were open, and the chips "
             "were not there.",
             base=[rows.axis, hd, src], steps=list(rows) + [note])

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
             f"<bookmark mark='b'/> By early 2022 it was {S['inv_low'][0]:.2f}: less than two weeks of sales. A "
             "dealer that sells a car a day would have had about a dozen on its lot. Prices for new and used cars rose. By "
             f"{S['inv_last_label']} the ratio had climbed back to {S['inv_last']:.1f}.",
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
             "the peak in mid-2022, and never fell back to where they had been. A shortage of chips had moved the price "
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
             "rising through the shortage. Our reading of it: car makers cut their orders when sales collapsed in 2020; "
             "chipmakers sold the freed capacity to makers of laptops and phones; and when car makers came back, the lines were "
             "full. Lean ordering, "
             "more than a lost factory, made the shortage.",
             base=[ch.frame, src], steps=[ch.lines["chips and electronic components"]])

    def bet(self):
        U = R["run"]
        c = stat_cards([(bn(U["lean"]), "cars lost in the Works with 5 days of resin in stock", SHOCK),
                        (bn(U["pa_loss"]), "with 10 days", STOCK),
                        (bn(U["full"]), "with 40 days", SAFE)], y=0.6, size=40, span=11.0)
        tag = estimate_tag(f"the Works: the resin plant stops for {U['days']} days", size=12)
        beat(self,
             "<bookmark mark='a'/> Back in the Works, the bet is plain. With five days of stock, chapter one's resin plant, "
             f"stopped for ninety days, costs {U['lean']:.0f} billion dollars of cars; <bookmark mark='b'/> with ten, a "
             "little less; <bookmark mark='c'/> with forty, nothing. Lean production saves the cost of the stock every year, "
             "and loses all of it, and more, in the year the supply fails. It is a good bet in most years, which is exactly "
             "why it is easy to forget that it is a bet.",
             base=[tag], steps=list(c))

    def lesson_(self):
        lesson(self, "Lean, and the chip shortage",
               [("lean production keeps days of stock, not weeks", STOCK),
                ("in 2021 car output fell by a sixth in America, by more in Europe", CAR),
                ("chip output kept rising; car makers had given up their place in line", CHIP),
                ("a little stock is cheap insurance against a long outage", SAFE)],
               "So: <bookmark mark='a'/> lean production keeps days of stock, not weeks. <bookmark mark='b'/> In 2021 car output "
               "fell by about a sixth in America and by more than a quarter in Europe for want of chips. <bookmark mark='c'/> "
               "Chip output kept rising; car makers had given up their place in line. <bookmark mark='d'/> A little stock is "
               "cheap insurance against a long outage, and lean factories had sold their insurance.")
