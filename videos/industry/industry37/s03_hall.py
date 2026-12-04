from __future__ import annotations

from videos.industry.industry37.common import *  # noqa: F403


class Hall(VoiceoverScene):
    def construct(self):
        card(self, 2, "A data hall and its dollar", "What is inside a data centre, and where does a dollar of cloud revenue go?",
             "Chapter two. A data hall and its dollar: what the building is, what it burns, and where the money a customer "
             "pays for computing ends up.", lit=("unit", "dollar"))
        self.anatomy()
        self.inside()
        self.pue()
        self.office()
        self.dollar()
        self.utilization()
        self.real()

    def anatomy(self):
        hall = draw.data_hall(7.0, halls=5).move_to([-0.6, -0.6, 0])
        lab = lambda t, at, col: tx(t, 15, col, bold=True).move_to(at)  # noqa: E731
        h1 = VGroup(lab("data halls: rows of server racks", [-2.6, -2.2, 0], SERVER),
                    Arrow([-2.6, -1.95, 0], hall.halls[1].get_bottom() + UP * 0.1, buff=0.05, color=SERVER, stroke_width=2))
        h2 = VGroup(lab("chillers and fans on the roof", [-2.8, 1.6, 0], AZURE),
                    Arrow([-2.8, 1.35, 0], hall.fans[2].get_top(), buff=0.05, color=AZURE, stroke_width=2))
        h3 = VGroup(lab("a substation: power at grid voltage", [3.6, 1.6, 0], POWER),
                    Arrow([3.6, 1.35, 0], hall.substation.get_top(), buff=0.05, color=POWER, stroke_width=2))
        tag = estimate_tag("this series' illustration", size=12)
        beat(self,
             "From outside, a data centre is a large windowless shed. <bookmark mark='a'/> Inside are halls of server racks, "
             "tall cabinets of computers in rows. <bookmark mark='b'/> On the roof or beside it, the chillers and fans that "
             "carry their heat away, since nearly every watt a computer draws ends up as heat. <bookmark mark='c'/> And next "
             "to it, a substation taking power from the grid at high voltage, with batteries and diesel generators behind it "
             "so the computers never stop.",
             base=[hall, tag], steps=[h1, h2, h3])

    def inside(self):
        row1 = draw.rack_row(8, 1.5, lit=0.8).move_to([0, 1.0, 0])
        row2 = draw.rack_row(8, 1.5, lit=0.55).move_to([0, -1.4, 0])
        cold = tx("cold aisle: cool air in at the front", 15, AZURE, bold=True).move_to([0, -0.2, 0])
        hot = tx("hot aisle: warm air out at the back", 15, LOSS, bold=True).move_to([0, -2.9, 0])
        hd = tx("A data hall, from above the racks", 21, WHITE, bold=True).to_edge(UP, buff=0.3)
        tag = estimate_tag("this series' illustration", size=12)
        beat(self,
             "Walk into a hall. <bookmark mark='a'/> The racks stand in long rows, each holding a few dozen servers stacked "
             "like drawers. <bookmark mark='b'/> The rows face each other in pairs: cold air is blown up into the aisle at "
             "their fronts, <bookmark mark='c'/> drawn through the machines, and pushed out hot at the back, where it is "
             "collected and cooled again. A data centre is, physically, a machine for turning electricity into computation "
             "and heat, and then throwing the heat away.",
             base=[hd, tag], steps=[row1, VGroup(row2, cold), hot])

    def pue(self):
        G = R["run"]["region"]
        it = 100.0
        over = 100 * (G["pue"] - 1)
        bar = viz.bar_split([("IT", it, SERVER), ("overhead", over, LOSS)], total=it + over, width=10.0, height=0.8).move_to([0, 0.4, 0])
        l1 = tx(f"{it:.0f} watts reach the servers", 17, SERVER, bold=True).next_to(bar[0], DOWN, buff=0.2)
        l2 = tx(f"{over:.0f} more: cooling, fans, losses", 17, LOSS, bold=True).next_to(bar[1], DOWN, buff=0.2)
        eq = tx(f"power usage effectiveness (PUE) = all power ÷ power to the computers = {G['pue']:.2f}", 20, WHITE, bold=True).move_to([0, 2.0, 0])
        note = tx("1.0 would be perfect: every watt into computing", 17, GREY_B).move_to([0, -1.9, 0])
        tag = estimate_tag("the Works' assumption; the Register gives its range (1.1 to 1.6)", size=12)
        beat(self,
             "The industry grades its buildings with one ratio. <bookmark mark='a'/> Power usage effectiveness: all the power "
             "the building takes, divided by the power that reaches the computers. <bookmark mark='b'/> In the Works' region, "
             f"for every hundred watts that reach a server, <bookmark mark='c'/> another {over:.0f} go on cooling, fans and "
             f"losses in the wiring: a ratio of {G['pue']:.2f}. <bookmark mark='d'/> A perfect building would score one. The "
             "cooler the climate and the newer the design, the closer a building can come, because less of its power goes on "
             "carrying heat away.",
             base=[tag], steps=[eq, VGroup(bar[0], l1), VGroup(bar[1], l2), note])

    def office(self):
        tower = draw.office_tower(1.4, floors=12)
        draw.light(tower.windows, 0.8)
        tower.move_to([-3.6, -0.6, 0])
        hall = draw.data_hall(3.6, halls=3).move_to([2.6, -1.2, 0])
        q = quote(["'data centers ... consuming 10 to 50 times more energy per square foot",
                   "than a typical commercial office building'"],
                  "Constellation Energy, Form 10-K for 2025, citing the Department of Energy", size=19).move_to([0, 2.3, 0])
        tag = source("Constellation Energy, Form 10-K for 2025", size=12)
        beat(self,
             "How much power is that? <bookmark mark='a'/> An office building uses electricity for lights, lifts and air "
             "conditioning. <bookmark mark='b'/> A data centre packs computers so densely that, as a power company that runs "
             "nuclear plants put it to its shareholders, quoting the Department of Energy, it uses ten to fifty "
             "times as much energy per square foot. That is why the power company now matters as much as the land.",
             base=[tag], steps=[tower, VGroup(hall, q)])

    def dollar(self):
        D = R["hall"]["dollar"]
        rev = D["revenue"]
        parts = [("servers, written off", D["servers"], SERVER), ("the building, written off", D["hall"], HALL),
                 ("electricity", D["energy"], POWER), ("staff, engineering, sales", D["opex"], OPEX), ("operating profit", D["profit"], PROFIT)]
        items = [(n, 100 * v / rev, c, f"{100 * v / rev:.0f}¢") for n, v, c in parts]
        rows = hbars(items, max_value=45, x0=0.4, top=1.8, row=0.86, length=5.6, size=17, bar_h=0.5)
        hd = tx("A dollar of the Works region's revenue, at three-quarters full", 21, WHITE, bold=True).to_edge(UP, buff=0.6)
        tag = estimate_tag("the Works: a year of one megawatt built, 75% of it in use", size=12)
        beat(self,
             "Now the dollar. Take one megawatt for a year, three-quarters of it rented out. <bookmark mark='a'/> "
             f"{100 * D['servers'] / rev:.0f} cents of each dollar of revenue goes on writing off the servers: their cost "
             "spread over their life. <bookmark mark='b'/> Only "
             f"{100 * D['hall'] / rev:.0f} cents on the building, which lasts for decades. <bookmark mark='c'/> "
             f"{100 * D['energy'] / rev:.0f} cents on electricity. <bookmark mark='d'/> {100 * D['opex'] / rev:.0f} cents on the "
             f"people. <bookmark mark='e'/> And {100 * D['profit'] / rev:.0f} cents of operating profit. A cloud is a business of "
             "buying computers, keeping them busy, and charging for them by the hour until they wear out.",
             base=[rows.axis, hd, tag], steps=list(rows))

    def utilization(self):
        B = R["hall"]["by_util"]
        items = [(f"{100 * u:.0f}% of capacity rented", max(100 * d["profit"] / d["revenue"], 0.4), LOSS if d["profit"] < 0.05 * d["revenue"] else PROFIT,
                  f"{abs(100 * d['profit'] / d['revenue']):.0f}%") for u, d in B.items()]
        rows = hbars(items, max_value=50, x0=0.8, top=1.5, row=0.95, length=5.0, size=17, bar_h=0.55)
        hd = tx("Operating margin of the same megawatt, by how full it is", 21, WHITE, bold=True).to_edge(UP, buff=0.7)
        tag = estimate_tag("the Works", size=12)
        u = list(B)
        beat(self,
             "Everything in that dollar except the electricity is paid whether the computers are busy or not. So the "
             f"margin depends on how full they are. <bookmark mark='a'/> Half full, the megawatt about breaks even. "
             f"<bookmark mark='b'/> At {100 * u[1]:.0f} per cent, {100 * B[u[1]]['profit'] / B[u[1]]['revenue']:.0f} cents in the "
             f"dollar. <bookmark mark='c'/> At three-quarters, {100 * B[u[2]]['profit'] / B[u[2]]['revenue']:.0f}. "
             f"<bookmark mark='d'/> At ninety per cent, {100 * B[u[3]]['profit'] / B[u[3]]['revenue']:.0f}. This is the same "
             "lesson as the airline seat and the hotel room: fixed costs, sold by the hour, reward whoever keeps them full.",
             base=[rows.axis, hd, tag], steps=list(rows))

    def real(self):
        M = R["hall"]["margins"]
        ch = line_chart({"AWS": ({y: 100 * v for y, v in M["aws"].items()}, AWS), "Google Cloud": ({y: 100 * v for y, v in M["gc"].items()}, GCP)},
                        x=(2023, 2025), y=(0, 40), xticks=[2023, 2024, 2025], yticks=[0, 10, 20, 30, 40], xfmt=lambda v: f"{int(v)}",
                        yfmt=lambda v: f"{v:.0f}%", ylabel="segment operating income per dollar of revenue", width=8.0, height=4.2,
                        center=(-1.0, -0.45))
        src = source("Amazon.com and Alphabet, Forms 10-K for 2025", size=12)
        beat(self,
             "The real clouds report their margins as segments. <bookmark mark='a'/> Amazon Web Services kept "
             f"{100 * M['aws'][2023]:.0f} cents of each dollar as operating income in 2023 and {100 * M['aws'][2025]:.0f} in 2025. "
             f"<bookmark mark='b'/> Google Cloud, smaller and later, went from {100 * M['gc'][2023]:.0f} cents to "
             f"{100 * M['gc'][2025]:.0f} in the same two years, as its halls filled. Microsoft does not report its cloud's "
             "operating income on its own.",
             base=[ch.frame, src], steps=[VGroup(ch.lines["AWS"], ch.labels["AWS"]), VGroup(ch.lines["Google Cloud"], ch.labels["Google Cloud"])])
