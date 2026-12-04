from __future__ import annotations

from videos.industry.industry50.common import *  # noqa: F403


class Run(VoiceoverScene):
    def construct(self):
        card(self, 1, "Run it: balance the hospital's budget", "Wages rise faster than public prices. What does the board do?",
             "Chapter one. Run it. You chair the board of a three-hundred-bed hospital. Your wage bill grows faster than the prices "
             "the government pays you. Balance the budget.", lit=("make", "dollar", "change"))
        self.hospital()
        self.payers()
        self.squeeze()
        self.choose()
        self.raise_()
        self.close()
        self.lesson()

    def hospital(self):
        U = R["run"]
        b = U["base"]
        P_ = U["params"]
        h = draw.hospital(2.6).move_to([-4.2, 0.4, 0])
        lines = VGroup(tx(f"{P_['beds']} beds, {100 * P_['occupancy']:.0f}% full, stays of {P_['alos']} days", 18, HOSP, bold=True),
                       tx(f"{b['cases']:,.0f} admissions a year", 18, PATIENT, bold=True),
                       tx(f"each costs about ${b['cost_case']:,.0f}: staff, supplies, buildings", 18, STAFF, bold=True),
                       tx(f"revenue {mn(b['revenue'] / 1e6)}, margin {100 * b['margin']:.1f}%", 18, IN, bold=True)
                       ).arrange(DOWN, aligned_edge=LEFT, buff=0.34).move_to([2.0, 0.4, 0])
        tag = estimate_tag("the Works: every number is this series' assumption (explainer/industry/works/hospital.py)", size=12)
        beat(self,
             "The hospital lives in the Works: a made-up hospital whose every number is written into this film's code, so any of "
             "them can be changed and the game run again. <bookmark mark='a'/> Its three hundred beds are nearly three quarters "
             "full, and patients stay about five days. <bookmark mark='b'/> That makes some sixteen and a half thousand admissions "
             "a year. <bookmark mark='c'/> Each costs a little over eighteen thousand dollars once staff, supplies and the "
             "buildings are counted. <bookmark mark='d'/> You take in over three hundred million dollars a year and keep under "
             "three cents of each.",
             base=[h, tag], steps=list(lines))

    def payers(self):
        U = R["run"]
        b = U["base"]
        P_ = U["params"]
        rows = [["payer", "share of patients", "pays per case", "profit or loss"]]
        cols = [[None] * 4]
        for k in ("Medicare", "Medicaid", "commercial", "uninsured"):
            m = b["by_payer"][k]["margin"] / 1e6
            rows.append([k if k != "commercial" else "private insurers", f"{100 * P_['mix'][k]:.0f}%", f"${P_['price'][k]:,.0f}", mn(m, 1)])
            cols.append([PAYER_COL[k], None, None, IN if m > 0 else OUT])
        t = table(rows, col_x=[-5.6, -2.2, 0.8, 3.6], top=1.6, row_h=0.75, size=19, colors=cols)
        note = tx(f"against a cost of about ${b['cost_case']:,.0f} a case", 17, GREY_A).to_edge(DOWN, buff=1.2)
        tag = estimate_tag("the Works", size=12)
        beat(self,
             "<bookmark mark='a'/> Who pays? <bookmark mark='b'/> Medicare, for the elderly, sets its price by rule, below your average "
             "cost. <bookmark mark='c'/> Medicaid, for the poor, pays less. <bookmark mark='d'/> Private insurers negotiate, and pay "
             "far more: they cover all the losses. <bookmark mark='e'/> And the uninsured pay little at all.",
             base=[t[0], note, tag], steps=list(t[1:]))

    def squeeze(self):
        U = R["run"]
        p = U["paths"]["nothing"]
        ser = {"margin, if you do nothing": ({x["year"]: 100 * x["margin"] for x in p}, OUT)}
        ch = line_chart(ser, x=(0, 5), y=(-12, 8), xticks=[0, 1, 2, 3, 4, 5], yticks=[-12, -8, -4, 0, 4, 8], xfmt=lambda v: f"yr {int(v)}",
                        yfmt=lambda v: f"{v:.0f}%", ylabel="operating margin", width=8.2, height=4.0, center=(-1.2, -0.4))
        zero = DashedLine(ch.ax.c2p(0, 0), ch.ax.c2p(5, 0), color=GREY_B, stroke_width=1.5)
        L, Lb = ch.lines, ch.labels
        tag = estimate_tag(f"the Works: wages +{100 * U['wages']:.0f}% a year, Medicare's price +2.6%, Medicaid's +1%", size=12)
        beat(self,
             f"<bookmark mark='a'/> Now the squeeze. Your staff cost rises {100 * U['wages']:.0f} per cent a year; Medicare raises its "
             "price about two and a half, Medicaid one. Do nothing, and your margin falls below zero in year two, and by year five "
             f"you lose about {-100 * p[-1]['margin']:.0f} cents on every dollar you take in.",
             base=[ch.frame, zero, tag], steps=[VGroup(L["margin, if you do nothing"], Lb["margin, if you do nothing"])])

    def choose(self):
        b = R["run"]["best"]
        lines = VGroup(tx(f"raise private insurers' prices: 3%, {100 * b:.0f}% or 10% a year", 21, PRIVATE, bold=True),
                       tx("close the maternity unit, which loses money", 21, MEDICAID, bold=True),
                       tx("staff more thinly: fewer staff hours for each patient-day", 21, STAFF, bold=True),
                       tx("pause, and pick one", 21, STOCK, bold=True)).arrange(DOWN, aligned_edge=LEFT, buff=0.5).move_to([0, -0.1, 0])
        hd = tx("Your levers", 24, WHITE, bold=True).to_edge(UP, buff=0.7)
        tag = estimate_tag("the Works", size=12)
        beat(self,
             "You have three levers. <bookmark mark='a'/> Raise the one price you negotiate, private insurers': by three per cent "
             f"a year, by {100 * b:.0f}, or by ten. <bookmark mark='b'/> Close the maternity unit, which loses money. "
             "<bookmark mark='c'/> Or staff more thinly, with fewer staff hours for each patient in a bed. <bookmark mark='d'/> "
             "Which would you pull? Pause here and choose before the board runs them. The first two come now; the third waits "
             "for chapter six, where the costs are.",
             base=[hd, tag], steps=list(lines))

    def raise_(self):
        U = R["run"]
        P = U["paths"]
        b = U["best"]
        ser = {"private prices +3% a year": ({x["year"]: 100 * x["margin"] for x in P["3%"]}, STOCK),
               f"+{100 * b:.0f}% a year": ({x["year"]: 100 * x["margin"] for x in P["best"]}, IN),
               "+10% a year: insurers steer patients away": ({x["year"]: 100 * x["margin"] for x in P["10%"]}, OUT)}
        ch = line_chart(ser, x=(0, 5), y=(-12, 8), xticks=[0, 1, 2, 3, 4, 5], yticks=[-12, -8, -4, 0, 4, 8], xfmt=lambda v: f"yr {int(v)}",
                        yfmt=lambda v: f"{v:.0f}%", ylabel="operating margin", width=7.8, height=4.0, center=(-1.8, -0.4),
                        nudge={"private prices +3% a year": -0.1, f"+{100 * b:.0f}% a year": 0.2, "+10% a year: insurers steer patients away": -0.3})
        zero = DashedLine(ch.ax.c2p(0, 0), ch.ax.c2p(5, 0), color=GREY_B, stroke_width=1.5)
        L, Lb = ch.lines, ch.labels
        tag = estimate_tag("the Works: above a 6% yearly rise, insurers move patients to cheaper hospitals", size=12)
        beat(self,
             "First, the price. <bookmark mark='a'/> Raise private insurers' prices three per cent a year and you still slide into "
             f"loss. <bookmark mark='b'/> {100 * b:.0f} per cent a year holds the margin and lifts it. <bookmark mark='c'/> Ten per "
             "cent, and insurers start steering their members to cheaper hospitals: you lose the very patients who pay. We think "
             "this sum lies behind the steady rise in private hospital prices.",
             base=[ch.frame, zero, tag], steps=[VGroup(L[k], Lb[k]) for k in ser])

    def close(self):
        U = R["run"]
        ln = U["line"]
        items = [("maternity's revenue", ln["revenue"] / 1e6, IN, mn(ln["revenue"] / 1e6, 1)),
                 ("the costs it alone causes", ln["cost"] / 1e6, OUT, mn(ln["cost"] / 1e6, 1)),
                 ("margin with maternity", 100 * U["base"]["margin"], STOCK, f"{100 * U['base']['margin']:.1f}%"),
                 ("margin without it", 100 * U["closed"]["margin"], STOCK, f"{100 * U['closed']['margin']:.1f}%")]
        rows = VGroup(*hbars(items[:2], max_value=45, x0=0.4, top=1.8, row=0.85, length=4.6, size=17, bar_h=0.45),
                      *hbars(items[2:], max_value=9, x0=0.4, top=-0.2, row=0.85, length=4.6, size=17, bar_h=0.45))
        axis = VGroup(Line([0.4, 2.3, 0], [0.4, 0.6, 0], stroke_color=GREY_B, stroke_width=2), Line([0.4, 0.3, 0], [0.4, -1.4, 0], stroke_color=GREY_B, stroke_width=2))
        hd = tx("The other lever: close the unit that loses money", 22, WHITE, bold=True).to_edge(UP, buff=0.5)
        note = tx("the margin recovers; the town's mothers drive to the next county", 18, STOCK, bold=True).to_edge(DOWN, buff=0.8)
        tag = estimate_tag("the Works: maternity is mostly Medicaid and needs staff on call around the clock", size=12)
        beat(self,
             "<bookmark mark='a'/> Second, stop doing something. Your maternity unit brings in "
             f"{ln['revenue'] / 1e6:.0f} million dollars, mostly from Medicaid, <bookmark mark='b'/> but costs about "
             f"{-ln['loss'] / 1e6:.0f} million more than that, because babies arrive at any hour and the unit must be staffed around "
             "the clock. <bookmark mark='c'/> With it, you keep under three cents on the dollar; <bookmark mark='d'/> without it, "
             "about seven. <bookmark mark='e'/> Close it, and the margin recovers while the town's mothers drive to the next "
             "county. In the Works, that is how a service leaves a town: not because nobody needs it, but because it does not "
             "pay.",
             base=[axis, hd, tag], steps=list(rows) + [note])

    def lesson(self):
        lines = [("costs are mostly people, and wages rise every year", STAFF),
                 ("public payers set prices below the average cost", MEDICARE),
                 ("private insurers pay the difference, and more", PRIVATE),
                 ("so boards raise private prices, or close what loses money", OUT)]
        g = VGroup(*[tx(t, 20, c, bold=True) for t, c in lines]).arrange(DOWN, aligned_edge=LEFT, buff=0.42).move_to([0, -0.1, 0])
        tag = estimate_tag("this series' reading of the Works", size=12)
        beat(self,
             "If you raised private prices, the insurers paid, and through them the employers who buy their cover. If you closed "
             "maternity, the town paid. Either way, four things to keep. <bookmark mark='a'/> A hospital's costs are mostly "
             "people, and wages rise every year. <bookmark mark='b'/> Public payers set their prices by rule, below the average "
             "cost. <bookmark mark='c'/> Private insurers pay the difference, and more. <bookmark mark='d'/> So boards raise "
             "private prices, or close what loses money.",
             base=[head("Run it: balance the hospital's budget"), tag], steps=list(g))
