from __future__ import annotations

from videos.industry.industry59.common import *  # noqa: F403


class Autonomy(VoiceoverScene):
    def construct(self):
        card(self, 8, "Autonomy", "What does a robotaxi mile cost, and how many robotaxis are there?",
             "Chapter eight. Autonomy. Driverless taxis are carrying paying passengers in a growing number of cities. How big "
             "is the business, and does the arithmetic work?", lit=("unit", "cost"))
        self.fleets()
        self.revenue()
        self.mile()
        self.compare()
        self.range_()
        self.lesson_()

    def fleets(self):
        A = R["autonomy"]
        items = [("Pony.ai, March 2026", A["pony_fleet"], NEW, f"{A['pony_fleet']:,.0f}"),
                 ("Pony.ai's aim, end of 2026", A["pony_target"], GREYED, f"{A['pony_target']:,.0f}"),
                 ("WeRide, early 2026", A["wrd_fleet"], CORE, f"{A['wrd_fleet']:,.0f}"),
                 ("WeRide's aim, end of 2026", A["wrd_target"], GREYED, f"{A['wrd_target']:,.0f}")]
        rows = hbars(items, max_value=3300, x0=0.6, top=1.5, row=0.9, length=5.0, size=18, bar_h=0.5)
        hd = tx("Robotaxi fleets, from the companies' annual reports", 21, WHITE, bold=True).to_edge(UP, buff=0.6)
        src = source("Pony AI and WeRide, Forms 20-F for 2025 (filed April 2026)", size=12)
        beat(self,
             f"<bookmark mark='a'/> Two Chinese companies listed in America report their fleets. Pony.ai ran over "
             f"{A['pony_fleet']:,.0f} robotaxis in March 2026 <bookmark mark='b'/> and aimed for over {A['pony_target']:,.0f} "
             f"by the end of the year. <bookmark mark='c'/> WeRide had {A['wrd_fleet']:,.0f}, <bookmark mark='d'/> and "
             f"projected {times(A['wrd_target'] / A['wrd_fleet'])} as many. A few thousand cars in all.",
             base=[rows.axis, hd, src], steps=list(rows))

    def revenue(self):
        A = R["autonomy"]
        c = stat_cards([(f"${A['rt24']:.1f}m", "Pony.ai's revenue from robotaxi services, 2024", OLD),
                        (f"${A['rt25']:.1f}m", "the same, 2025", NEW),
                        (bn(-R["money"]["PONY"]["op25"] if R["money"]["PONY"]["op25"] else 0, 2), "its operating loss, 2025", DEAD)],
                       y=0.6, size=40, span=12.0)
        src = source("Pony AI, Form 20-F for 2025; SEC company facts", size=12)
        beat(self,
             "<bookmark mark='a'/> The revenue is still small. Pony.ai's revenue from robotaxi services <bookmark mark='b'/> "
             f"{'more than doubled' if A['rt25'] > 2 * A['rt24'] else 'grew'} in 2025, to {A['rt25']:.1f} million dollars, "
             f"<bookmark mark='c'/> while it lost about {-R['money']['PONY']['op25'] * 1000:.0f} million from operations. "
             "Waymo, Alphabet's robotaxi company, runs paid services in multiple cities, but Alphabet reports it "
             "inside Other Bets, which lost money in every year since 2020.",
             base=[src], steps=list(c))

    def mile(self):
        A = R["autonomy"]
        P = A["robotaxi"]["parts"]
        cols = {"vehicle": NEW, "remote help": CORE, "insurance": BET, "energy": LIVE, "upkeep and cleaning": CASH, "depot and charging": OLD}
        items = [(k, 100 * v, cols[k], f"{100 * v:.0f}c") for k, v in P.items()]
        rows = hbars(items, max_value=60, x0=0.6, top=1.8, row=0.66, length=5.0, size=17, bar_h=0.4)
        hd = tx(f"A robotaxi's cost per paid mile in the Works: about ${A['robotaxi']['total']:.2f}", 21, WHITE, bold=True).to_edge(UP, buff=0.5)
        tag = estimate_tag("the Works (lifecycle.per_mile): every figure this series' assumption, with ranges in the Register", size=12)
        beat(self,
             "<bookmark mark='a'/> What does a robotaxi mile cost? The Works' arithmetic: a vehicle with its sensors at about "
             f"{get('wk59.vehicle') / 1000:.0f} thousand dollars, spread over {get('wk59.life') / 1000:.0f} thousand paid miles, "
             f"is {100 * P['vehicle']:.0f} cents a mile. <bookmark mark='b'/> Remote helpers, each watching "
             f"{get('wk59.ratio'):.0f} cars, add {100 * P['remote help']:.0f} cents; insurance, energy, cleaning and depots the "
             f"rest. About {A['robotaxi']['total']:.2f} dollars a paid mile in all.",
             base=[rows.axis, hd, tag], steps=[rows[0], VGroup(*rows[1:])])

    def compare(self):
        A = R["autonomy"]
        items = [("a driven ride: the driver's pay", A["driver"], CASH, f"${A['driver']:.2f}"),
                 ("a driven ride: the driver's own car", A["car"], OLD, f"${A['car']:.2f}"),
                 ("a driven ride, in all", A["driven"], DEAD, f"${A['driven']:.2f}"),
                 ("a robotaxi, in the Works", A["robotaxi"]["total"], LIVE, f"${A['robotaxi']['total']:.2f}")]
        rows = hbars(items, max_value=2.0, x0=0.6, top=1.5, row=0.9, length=5.0, size=18, bar_h=0.5)
        hd = tx("Cost per paid mile, before the platform's cut", 21, WHITE, bold=True).to_edge(UP, buff=0.6)
        tag = estimate_tag("this series' assumptions, with ranges in the Register", size=12)
        beat(self,
             "<bookmark mark='a'/> Against that, a driven ride. We assume the driver is paid about "
             f"{A['driver']:.2f} dollars a paid mile, <bookmark mark='b'/> plus the driver's own car, "
             f"<bookmark mark='c'/> about {A['driven']:.2f} in all, <bookmark mark='d'/> against the robotaxi's "
             f"{A['robotaxi']['total']:.2f}. On these assumptions the robotaxi is cheaper per mile; but the vehicle's price, "
             "how many cars one helper can watch and how many miles a car can sell in a day decide it, and each is still "
             "uncertain. The driver's pay matters too: it is an American-style figure, and where drivers earn less, a "
             "robotaxi has further to fall before it wins. That is what an infant industry looks like: a cost curve that has "
             "not yet been proved.",
             base=[rows.axis, hd, tag], steps=list(rows))

    def range_(self):
        A = R["autonomy"]
        items = [("a $250,000 car, one helper per 5 cars", A["dear"], DEAD, f"${A['dear']:.2f}"),
                 ("the Works' middle case", A["robotaxi"]["total"], LIVE, f"${A['robotaxi']['total']:.2f}"),
                 ("an $80,000 car lasting 400,000 miles, one helper per 40 cars", A["cheap"], LIVE, f"${A['cheap']:.2f}"),
                 ("a driven ride", A["driven"], OLD, f"${A['driven']:.2f}")]
        rows = hbars(items, max_value=2.2, x0=1.0, top=1.5, row=0.9, length=4.6, size=17, bar_h=0.5)
        hd = tx("A robotaxi's cost per paid mile, by assumption", 21, WHITE, bold=True).to_edge(UP, buff=0.6)
        tag = estimate_tag("the Works (lifecycle.per_mile): this series' assumptions", size=12)
        beat(self,
             "<bookmark mark='a'/> Change the assumptions and the answer flips. With a quarter-million-dollar car and one "
             f"helper for every five cars, a robotaxi mile costs about {A['dear']:.2f} dollars, dearer than a driven one. "
             f"<bookmark mark='b'/> With an eighty-thousand-dollar car lasting four hundred thousand miles and one helper "
             f"for forty cars, about {A['cheap']:.2f}. The industry's whole future sits between those two numbers.",
             base=[rows.axis, hd, tag], steps=[VGroup(rows[0], rows[3]), VGroup(rows[1], rows[2])])

    def lesson_(self):
        A = R["autonomy"]
        lesson(self, "Autonomy",
               [(f"robotaxi fleets: a few thousand cars, aiming to double in a year", NEW),
                (f"revenue still small: Pony.ai's ${A['rt25']:.0f}m in 2025, with losses", DEAD),
                (f"a robotaxi mile at about ${A['robotaxi']['total']:.2f} against ${A['driven']:.2f} driven, on assumptions", LIVE),
                ("the vehicle's cost and the helpers' ratio decide it", CORE)],
               "Where autonomy stands: <bookmark mark='a'/> robotaxi fleets are a few thousand cars, aiming to double within a "
               "year. "
               f"<bookmark mark='b'/> Revenue is still small, {A['rt25']:.0f} million dollars for Pony.ai in 2025, and the "
               f"losses large. <bookmark mark='c'/> On our assumptions a robotaxi mile costs about "
               f"{A['robotaxi']['total']:.2f} dollars against {A['driven']:.2f} driven, <bookmark mark='d'/> and the vehicle's "
               "cost and how many cars one helper can watch decide whether that holds.")
