from __future__ import annotations

from videos.industry.industry54.common import *  # noqa: F403


class Machine(VoiceoverScene):
    def construct(self):
        card(self, 3, "The delivery machine", "How do you run a company of three hundred thousand people billed by the month?",
             "Chapter three. The delivery machine: utilization, the bench, onsite and offshore, and a workforce that turns over "
             "constantly.", lit=("make",))
        self.people()
        self.util()
        self.point()
        self.unit()
        self.costs()
        self.where()
        self.churn()
        self.compare()
        self.lesson_()

    def people(self):
        D = R["delivery"]
        c = stat_cards([(f"{D['people']:,.0f}", "Infosys employees, 31 March 2026", OFFSHORE),
                        (f"{D['delivery']:,.0f}", "of them delivering services, trainees included", ONSITE),
                        (f"${D['rev_per'] / 1000:,.0f}k", "revenue per employee, fiscal 2026", CLIENT)], y=0.6, size=38, span=12.4)
        src = source("Infosys, Form 20-F for fiscal 2026; this series' division", size=12)
        beat(self,
             f"<bookmark mark='a'/> Infosys employed {D['people']:,.0f} people in March 2026. <bookmark mark='b'/> About "
             "nineteen in twenty were engineers and trainees who do the work clients pay for; the rest sell, manage and keep "
             f"the lights on. <bookmark mark='c'/> It took in about {D['rev_per'] / 1000:,.0f} thousand dollars a year for "
             "each person: less than a tenth of what a top law firm bills for each lawyer, earned on the scale of a city.",
             base=[src], steps=list(c))

    def util(self):
        D = R["delivery"]
        items = [("utilization, trainees excluded", D["util"], OFFSHORE, f"{D['util']:.1f}%"),
                 ("utilization, trainees included", D["util_tr"], TEMP, f"{D['util_tr']:.1f}%"),
                 ("onsite share of effort", D["onsite"], ONSITE, f"{D['onsite']:.1f}%")]
        rows = hbars(items, max_value=100, x0=0.6, top=1.4, row=1.0, length=5.2, size=17, bar_h=0.55)
        hd = tx("Infosys, fiscal 2026", 21, WHITE, bold=True).to_edge(UP, buff=0.6)
        note = tx("utilization: billed person-months over available person-months, as Infosys defines it", 15, GREY_B).to_edge(DOWN, buff=1.0)
        src = source("Infosys, Form 20-F for fiscal 2026 (85.5%, 83.4% and 23.9% in fiscal 2025)", size=12)
        beat(self,
             f"<bookmark mark='a'/> Utilization is the machine's pulse. In fiscal 2026, {D['util']:.1f} per cent of Infosys's "
             "available engineer-months were billed; the rest sat on the bench between projects, or in training. "
             f"<bookmark mark='b'/> Count the trainees and it is {D['util_tr']:.1f} per cent. <bookmark mark='c'/> And "
             f"{D['onsite']:.0f} per cent of the effort was spent onsite, at clients' offices, mostly abroad.",
             base=[rows.axis, hd, src], steps=list(rows[:2]) + [VGroup(rows[2], note)])

    def point(self):
        E = R["extra"]
        D = R["delivery"]
        c = stat_cards([(f"{D['util']:.1f}%", "utilization, fiscal 2026 (85.5% a year earlier)", OFFSHORE),
                        (f"${E['util_point'] / 1e6:,.0f}m", "revenue riding on each point of it, at fiscal 2026's scale", CLIENT)],
                       y=0.6, size=44, span=10)
        src = source("Infosys, Form 20-F for fiscal 2026; this series' arithmetic, assuming revenue moves with billed months", size=12)
        beat(self,
             "<bookmark mark='a'/> Utilization slipped about a point in the latest year. <bookmark mark='b'/> At Infosys's "
             f"scale, if revenue moves with billed months, each point is worth about {E['util_point'] / 1e6:,.0f} million "
             "dollars a year. That is why these firms watch the bench, the engineers paid but not billed, as closely as they "
             "watch their order book.",
             base=[src], steps=list(c))

    def unit(self):
        d = R["arbitrage"]["d"]
        items = [("billed per delivery person a year", d["revenue"], CLIENT, usd(d["revenue"])),
                 ("cost per delivery person", d["cost"], COST, usd(d["cost"])),
                 ("gross margin", d["revenue"] - d["cost"], MARGIN, f"{usd(d['revenue'] - d['cost'])} ({100 * d['margin']:.0f}%)")]
        rows = hbars(items, max_value=72000, x0=0.4, top=1.4, row=1.0, length=5.4, size=17, bar_h=0.55)
        hd = tx("The Works' delivery firm: one person, one year", 21, WHITE, bold=True).to_edge(UP, buff=0.6)
        tag = estimate_tag("the Works: Infosys's onsite share and utilization; rates and costs are this series' assumptions", size=12)
        beat(self,
             f"<bookmark mark='a'/> In the Works' firm, one delivery person bills about {usd(d['revenue'])} a year, at a "
             "blended rate of about forty-four dollars an hour. <bookmark mark='b'/> They cost the firm about three-quarters "
             f"of that. <bookmark mark='c'/> That leaves a gross margin of {100 * d['margin']:.0f} per cent: what is left "
             "after paying the people who do the work, before the managers, offices and sales. Infosys's own cost of sales "
             f"was {R['delivery']['cos']:.0f} per cent of revenue, a gross margin of about thirty.",
             base=[rows.axis, hd, tag], steps=list(rows))

    def costs(self):
        D = R["delivery"]
        items = [("employee costs", D["staff"], OFFSHORE, bn(D["staff"] / 1000, 2)),
                 ("sub-contractors", D["subcon"], ONSITE, bn(D["subcon"] / 1000, 2)),
                 ("travel", D["travel"], CLIENT, bn(D["travel"] / 1000, 2))]
        rows = hbars(items, max_value=10500, x0=0.2, top=1.4, row=1.0, length=5.6, size=17, bar_h=0.55)
        hd = tx("Inside Infosys's cost of sales, fiscal 2026", 21, WHITE, bold=True).to_edge(UP, buff=0.6)
        src = source("Infosys, Form 20-F for fiscal 2026", size=12)
        beat(self,
             f"<bookmark mark='a'/> Inside Infosys's costs, people dominate: {D['staff'] / 1000:.1f} billion dollars of employee "
             f"costs. <bookmark mark='b'/> Then {D['subcon'] / 1000:.1f} billion paid to sub-contractors, other people's people, "
             f"hired for skills or places it lacks. <bookmark mark='c'/> Travel, once a big line, was only "
             f"{D['travel']:.0f} million.",
             base=[rows.axis, hd, src], steps=list(rows))

    def where(self):
        D = R["delivery"]
        items = [(k, v / 1000, ONSITE if k != "India" else OFFSHORE, f"{v:,.0f}") for k, v in D["ct"].items()]
        rows = hbars(items, max_value=270, x0=0.2, top=1.8, row=0.8, length=5.6, size=17, bar_h=0.48)
        hd = tx(f"Where Cognizant's {D['ct_people']:,.0f} people work, December 2025", 21, WHITE, bold=True).to_edge(UP, buff=0.6)
        src = source("Cognizant, Form 10-K for 2025", size=12)
        beat(self,
             f"<bookmark mark='a'/> Cognizant is headquartered in New Jersey. But {D['ct']['India']:,.0f} of its people work in "
             f"India, <bookmark mark='b'/> {D['ct']['North America']:,.0f} in North America, near its clients, and the rest in "
             "Europe and elsewhere. American in ownership, Indian in production.",
             base=[rows.axis, hd, src], steps=[rows[0], rows[1:]])

    def churn(self):
        D = R["delivery"]
        c = stat_cards([(f"{D['ct_attr']:.1f}%", "Cognizant's voluntary attrition in tech services, 2025", OUT),
                        (f"{D['ct_promoted']:,.0f}", "of its people promoted in 2025", STOCK),
                        (f"{D['ct_people']:,.0f}", "its people, December 2025", OFFSHORE)], y=0.6, size=38, span=12.4)
        src = source("Cognizant, Form 10-K for 2025 (15.9% attrition in 2024)", size=12)
        beat(self,
             f"<bookmark mark='a'/> The machine churns. {D['ct_attr']:.1f} per cent of Cognizant's technology staff left of "
             f"their own accord in a year. <bookmark mark='b'/> It promoted about {D['ct_promoted']:,.0f} people. "
             "<bookmark mark='c'/> A firm of this size must hire tens of thousands a year, many straight from college, just "
             "to stay the same size: the pyramid of Part 53, a hundred times larger.",
             base=[src], steps=list(c))

    def compare(self):
        E = R["extra"]
        D = R["delivery"]
        items = [("Accenture: revenue per person, fiscal 2026", E["acn_per"], ONSITE, usd(E["acn_per"])),
                 ("Infosys: revenue per employee, fiscal 2026", D["rev_per"], OFFSHORE, usd(D["rev_per"]))]
        rows = hbars(items, max_value=100000, x0=0.8, top=1.2, row=1.1, length=5.0, size=17, bar_h=0.6)
        hd = tx("Two pyramids compared", 21, WHITE, bold=True).to_edge(UP, buff=0.6)
        src = source("Accenture, Form 10-K for fiscal 2026 (average of people at the start and end of the year); Infosys, Form 20-F "
                     "for fiscal 2026; this series' division", size=12)
        beat(self,
             f"<bookmark mark='a'/> Compare Accenture, from Part 53: about {usd(E['acn_per'])} of revenue per person. "
             f"<bookmark mark='b'/> Infosys, {usd(D['rev_per'])}. Accenture sells more of its work onsite and at consulting "
             "prices; Infosys more of it offshore. The two pyramids have the same shape and different price tags.",
             base=[rows.axis, hd, src], steps=list(rows))

    def lesson_(self):
        lesson(self, "The delivery machine",
               [("a delivery firm sells billed person-months", OFFSHORE),
                ("utilization is the pulse: the bench is pure cost", TEMP),
                ("about a quarter of the work is done onsite, the rest offshore", ONSITE),
                ("and the workforce turns over by tens of thousands a year", OUT)],
               "So: <bookmark mark='a'/> a delivery firm sells billed person-months. <bookmark mark='b'/> Utilization is its pulse, "
               "and everyone on the bench is cost without revenue. <bookmark mark='c'/> About a quarter of the work is done at the "
               "client, the rest offshore. <bookmark mark='d'/> And its workforce turns over by tens of thousands a year.")
