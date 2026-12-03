from __future__ import annotations

from videos.industry.industry50.common import *  # noqa: F403


class Costs(VoiceoverScene):
    def construct(self):
        card(self, 6, "What a hospital costs", "Where does a hospital's money go?",
             "Chapter six. What a hospital costs: people, supplies, buildings and empty beds.", lit=("make", "dollar"))
        self.dollar()
        self.capacity()
        self.per_bed()
        self.agency()
        self.thin()
        self.lesson()

    def dollar(self):
        C = R["costs"]
        L = C["lines"]
        steps = [("revenue", C["rev"], IN, "total"), ("salaries, benefits", -L["salaries and benefits"], STAFF, "delta"),
                 ("supplies", -L["supplies"], PRIVATE, "delta"), ("other costs", -L["other operating costs"], MARKET, "delta"),
                 ("depreciation", -L["depreciation"], MEDICAID, "delta"), ("interest", -L["interest"], OOP, "delta"),
                 ("pre-tax profit", C["pretax"], STOCK, "total")]
        w = waterfall(steps, lo=0, hi=80, width=11.4, height=3.9, base_y=-2.3, size=14, fmt=lambda v: f"${v:.1f}bn")
        hd = tx("HCA Healthcare's dollar, 2025", 22, WHITE, bold=True).to_edge(UP, buff=0.55)
        src = source("HCA Healthcare, Form 10-K for 2025", size=12)
        beat(self,
             f"<bookmark mark='a'/> Follow HCA's {C['rev']:.1f} billion dollars of revenue in 2025. <bookmark mark='b'/> "
             f"{L['salaries and benefits']:.1f} billion, {100 * L['salaries and benefits'] / C['rev']:.1f} per cent, went to its "
             f"people. <bookmark mark='c'/> {L['supplies']:.1f} billion to supplies: drugs, implants, gloves. <bookmark mark='d'/> "
             f"{L['other operating costs']:.1f} billion to everything else the hospitals buy and pay for. "
             f"<bookmark mark='e'/> The buildings and equipment wore out by {L['depreciation']:.1f} billion; <bookmark mark='f'/> "
             f"interest took {L['interest']:.1f}; <bookmark mark='g'/> {C['pretax']:.1f} billion was left before tax.",
             base=[hd, src], steps=list(w))

    def capacity(self):
        C = R["costs"]
        c = stat_cards([(f"{C['hospitals']:.0f}", "hospitals", HOSP), (f"{C['beds']:,.0f}", "licensed beds", PATIENT),
                        (f"{C['occupancy']:.0f}%", "of beds filled", STOCK), (f"{C['alos']} days", "average stay", MEDICARE)],
                        y=0.8, size=38, span=12.6)
        c2 = stat_cards([(f"{C['admissions']:.1f}m", "admissions", IN), (f"{C['staff']:,.0f}", "employees", STAFF)], y=-1.2, size=38, span=8)
        src = source("HCA Healthcare, Form 10-K for 2025", size=12)
        beat(self,
             f"<bookmark mark='a'/> Its {C['hospitals']:.0f} hospitals <bookmark mark='b'/> held {C['beds']:,.0f} licensed beds. "
             f"<bookmark mark='c'/> On an average day about {C['occupancy']:.0f} per cent of them were filled, <bookmark mark='d'/> by "
             f"patients staying {C['alos']} days on average. <bookmark mark='e'/> That made {C['admissions']:.1f} million admissions, "
             f"<bookmark mark='f'/> cared for by about {C['staff']:,} people. A bed must be staffed and ready whether or not it is "
             "filled, which is why empty beds are so expensive.",
             base=[src], steps=list(c) + list(c2))

    def per_bed(self):
        C = R["costs"]
        filled = C["beds"] * C["occupancy"] / 100
        per = C["staff"] / filled
        pay = 1e9 * C["lines"]["salaries and benefits"] / C["staff"]
        case = 1e9 * C["rev"] / (1e6 * C["eqadm"])
        cost = 1e9 * (C["rev"] - C["pretax"]) / (1e6 * C["eqadm"])
        c = stat_cards([(f"{per:.1f}", "employees per filled bed", STAFF), (f"${pay / 1000:.0f}k", "pay and benefits per employee", STAFF),
                        (f"${case / 1000:.1f}k", "revenue per equivalent admission", IN), (f"${cost / 1000:.1f}k", "cost per equivalent admission", OUT)],
                       y=0.3, size=36, span=12.6)
        note = tx("employees include about 90,000 part-time and as-needed staff; equivalent admissions count outpatient work", 14, GREY_A).to_edge(DOWN, buff=1.0)
        src = source("HCA Healthcare, Form 10-K for 2025; this series' arithmetic", size=12)
        beat(self,
             f"<bookmark mark='a'/> Divide it out. About {per:.1f} employees for every filled bed, part-timers included. "
             f"<bookmark mark='b'/> Pay and benefits of about {pay / 1000:.0f} thousand dollars a head. <bookmark mark='c'/> Counting "
             f"outpatient work as part of an admission, HCA took in about {case / 1000:.1f} thousand dollars a case "
             f"<bookmark mark='d'/> and spent about {cost / 1000:.1f} thousand. That is the whole business in two numbers: about "
             f"{(case - cost) / 1000:.1f} thousand dollars a case before tax, out of a price that each payer sets differently.",
             base=[src, note], steps=list(c))

    def agency(self):
        A = R["costs"]["amn"]
        bars = vbars([(str(y), v, PRIVATE, bn(v, 1)) for y, v in A.items()], base_y=-2.2, height=3.6, width=1.0, gap=0.55, max_value=5.8, size=15)
        hd = tx("AMN Healthcare's revenue: travel nurses and other agency staff", 22, WHITE, bold=True).to_edge(UP, buff=0.6)
        src = source("SEC company facts (AMN Healthcare's Forms 10-K)", size=12)
        beat(self,
             "<bookmark mark='a'/> When a hospital cannot hire enough nurses, it rents them, through agencies. One listed agency, "
             f"AMN Healthcare, took in {A[2019]:.1f} billion dollars in 2019 <bookmark mark='b'/> and {A[2020]:.1f} in 2020. "
             f"<bookmark mark='c'/> In the pandemic years, 2021 <bookmark mark='d'/> and 2022, it reached "
             f"{A[2022]:.1f} billion. <bookmark mark='e'/> Then hospitals hired back their own, <bookmark mark='f'/> and by "
             f"<bookmark mark='g'/> 2025 it was down to {A[2025]:.1f}. Agency nurses cost hospitals far more than their own staff, by "
             "this series' reading, which made those years their most expensive.",
             base=[hd, src], steps=list(bars))

    def thin(self):
        U = R["run"]
        p, c = U["paths"]["3%"], U["cut"]
        ser = {"private prices +3% a year": ({x["year"]: 100 * x["margin"] for x in p}, STOCK),
               "the same, with 5% fewer staff hours per patient-day": ({x["year"]: 100 * x["margin"] for x in c}, OUT)}
        ch = line_chart(ser, x=(0, 5), y=(-6, 8), xticks=[0, 1, 2, 3, 4, 5], yticks=[-4, 0, 4, 8], xfmt=lambda v: f"yr {int(v)}",
                        yfmt=lambda v: f"{v:.0f}%", ylabel="operating margin", width=7.8, height=4.0, center=(-1.8, -0.4))
        zero = DashedLine(ch.ax.c2p(0, 0), ch.ax.c2p(5, 0), color=GREY_B, stroke_width=1.5)
        L, Lb = ch.lines, ch.labels
        tag = estimate_tag("the Works", size=12)
        beat(self,
             "<bookmark mark='a'/> Back in the Works, the third lever is to staff more thinly. <bookmark mark='b'/> Five per cent fewer "
             "staff hours for each patient-day buys about two points of margin, once. Wages keep rising afterwards, and the gap opens "
             "again. In this series' reading, that is why staffing ratios are fought over in every hospital: they are the largest "
             "cost a board can move.",
             base=[ch.frame, zero, tag], steps=[VGroup(L[k], Lb[k]) for k in ser])

    def lesson(self):
        lines = [("over 40 cents of each dollar pays the staff", STAFF),
                 ("supplies take about 15 cents, buildings and interest about 8", PRIVATE),
                 ("a bed costs money whether or not it is filled", HOSP),
                 ("short of staff, hospitals rent them at a premium", OUT)]
        g = VGroup(*[tx(t, 20, c, bold=True) for t, c in lines]).arrange(DOWN, aligned_edge=LEFT, buff=0.42).move_to([0, -0.1, 0])
        tag = estimate_tag("this series' reading", size=12)
        beat(self,
             "So: <bookmark mark='a'/> over forty cents of each hospital dollar pays the staff. <bookmark mark='b'/> Supplies take "
             "about fifteen, buildings and interest about eight. <bookmark mark='c'/> A bed costs money whether or not it is filled. "
             "<bookmark mark='d'/> And when hospitals run short of staff, they rent them, at a premium.",
             base=[head("What a hospital costs"), tag], steps=list(g))
