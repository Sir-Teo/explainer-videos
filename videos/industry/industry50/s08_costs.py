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
             f"<bookmark mark='a'/> Follow HCA's {C['rev']:.1f} billion dollars of revenue in 2025. <bookmark mark='b'/> More than "
             "two fifths went to its people. <bookmark mark='c'/> About fifteen cents of each dollar went to supplies: drugs, "
             "implants, gloves. <bookmark mark='d'/> About a fifth went to everything else the hospitals buy and pay for. "
             "<bookmark mark='e'/> The wear on buildings and equipment <bookmark mark='f'/> and the interest on its debts took "
             "about eight cents more, <bookmark mark='g'/> and about thirteen cents was left before tax.",
             base=[hd, src], steps=list(w))

    def capacity(self):
        C = R["costs"]
        c = stat_cards([(f"{C['hospitals']:.0f}", "hospitals", HOSP), (f"{C['beds']:,.0f}", "licensed beds", PATIENT),
                        (f"{C['occupancy']:.0f}%", "of beds filled", STOCK), (f"{C['alos']} days", "average stay", MEDICARE)],
                        y=0.8, size=38, span=12.6)
        c2 = stat_cards([(f"{C['admissions']:.1f}m", "admissions", IN), (f"{C['staff']:,.0f}", "employees", STAFF)], y=-1.2, size=38, span=8)
        src = source("HCA Healthcare, Form 10-K for 2025", size=12)
        beat(self,
             "What does that money buy? <bookmark mark='a'/> HCA's hospitals, nearly two hundred of them, <bookmark mark='b'/> held "
             "some fifty thousand licensed beds. <bookmark mark='c'/> On an average day about a quarter of those beds stood empty, "
             "<bookmark mark='d'/> and the patients in the rest stayed under five days. <bookmark mark='e'/> That made more than two "
             "million admissions in the year, <bookmark mark='f'/> cared for by some three hundred and twenty thousand people. A bed "
             "must be staffed and ready whether or not it is filled, which is why empty beds are so expensive.",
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
             "<bookmark mark='a'/> Divide it out. Nearly nine employees for every filled bed, part-timers included. "
             "<bookmark mark='b'/> Pay and benefits of about a hundred thousand dollars a head. <bookmark mark='c'/> Counting "
             f"outpatient work as part of an admission, HCA took in about {case / 1000:.1f} thousand dollars a case "
             f"<bookmark mark='d'/> and spent about {cost / 1000:.1f} thousand. That is the whole business in two numbers. What was "
             "left, a little over two thousand dollars a case before tax, came out of a price that each payer sets differently.",
             base=[src, note], steps=list(c))

    def agency(self):
        A = R["costs"]["amn"]
        bars = vbars([(str(y), v, PRIVATE, bn(v, 1)) for y, v in A.items()], base_y=-2.2, height=3.6, width=1.0, gap=0.55, max_value=5.8, size=15)
        hd = tx("AMN Healthcare's revenue: travel nurses and other agency staff", 22, WHITE, bold=True).to_edge(UP, buff=0.6)
        src = source("SEC company facts (AMN Healthcare's Forms 10-K)", size=12)
        beat(self,
             "<bookmark mark='a'/> When a hospital cannot hire enough nurses, it rents them, through agencies. One listed agency, "
             "AMN Healthcare, took in a little over two billion dollars in 2019, <bookmark mark='b'/> and about as much in 2020. "
             "<bookmark mark='c'/> In the pandemic years it climbed, <bookmark mark='d'/> and by 2022 it had more than doubled. "
             "<bookmark mark='e'/> Then hospitals hired back their own, <bookmark mark='f'/> and by <bookmark mark='g'/> 2025 it "
             "had fallen almost by half from the peak. A hospital that rents a nurse pays the nurse's wage and the agency's cut on top, "
             "which made those years expensive ones.",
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
             "<bookmark mark='a'/> Now the third lever from Run it, back in the Works: staff more thinly. If you chose it, here is "
             "your result. <bookmark mark='b'/> Five per cent fewer staff hours for each patient-day buys about two points of "
             "margin, once. Wages keep rising afterwards, and the gap opens again. That, in our reading, is why staffing ratios are "
             "fought over in hospitals: staff are the largest cost a board can move.",
             base=[ch.frame, zero, tag], steps=[VGroup(L[k], Lb[k]) for k in ser])

    def lesson(self):
        lines = [("over 40 cents of each dollar pays the staff", STAFF),
                 ("supplies take about 15 cents, buildings and interest about 8", PRIVATE),
                 ("a bed costs money whether or not it is filled", HOSP),
                 ("short of staff, hospitals rent them at a premium", OUT)]
        g = VGroup(*[tx(t, 20, c, bold=True) for t, c in lines]).arrange(DOWN, aligned_edge=LEFT, buff=0.42).move_to([0, -0.1, 0])
        tag = estimate_tag("this series' reading", size=12)
        beat(self,
             "Where the money goes, in four lines. <bookmark mark='a'/> Over forty cents of each hospital dollar pays the staff. <bookmark mark='b'/> Supplies take "
             "about fifteen, buildings and interest about eight. <bookmark mark='c'/> A bed costs money whether or not it is filled. "
             "<bookmark mark='d'/> And when hospitals run short of staff, they rent them, at a premium.",
             base=[head("What a hospital costs"), tag], steps=list(g))
