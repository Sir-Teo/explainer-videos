from __future__ import annotations

from videos.industry.industry53.common import *  # noqa: F403


class Fee(VoiceoverScene):
    def construct(self):
        card(self, 2, "Where the fee goes", "Of every pound a law firm bills, who gets what?",
             "Chapter two. Where the fee goes: Clifford Chance's pound, its pyramid of people, and the same arithmetic at the "
             "world's largest consultancy.", lit=("dollar",))
        self.pound()
        self.pyramid_()
        self.maister()
        self.regions()
        self.compare()
        self.lesson()

    def pound(self):
        F = R["fee"]
        parts = [("staff: associates, trainees, support", F["staff"], ASSOC), ("other operating costs", F["other"], SUPPORT),
                 ("interest and members' fixed pay, net", F["finance"], GREY_B), ("profit for the members", F["pbt"], PROFIT)]
        x, bars, labs = -5.6, VGroup(), VGroup()
        total = F["revenue"]
        for name, v, col in parts:
            w = 11.2 * v / total
            b = Rectangle(width=w, height=0.9, stroke_width=0, fill_color=col, fill_opacity=0.92).move_to([x + w / 2, 0.6, 0])
            x += w
            bars.add(b)
            pct = tx(f"{100 * v / total:.0f}p", 22 if w > 1 else 15, WHITE if name.startswith("interest") else BLACK, bold=True).move_to(b)
            lab = tx(f"{name}: {gbp(v)}", 14, col).next_to(b, DOWN if len(labs) % 2 == 0 else UP, buff=0.25)
            labs.add(VGroup(b, pct, lab))
        hd = tx(f"Clifford Chance's pound: {gbp(total)} of revenue, year to April 2025", 21, WHITE, bold=True).to_edge(UP, buff=0.6)
        src = source("Clifford Chance LLP, consolidated income statement for the year ended 30 April 2025; this series' shares", size=12)
        beat(self,
             f"<bookmark mark='a'/> Take Clifford Chance's pound. <bookmark mark='b'/> {100 * F['staff'] / total:.0f} pence pays "
             "everyone who is not a partner: associates, trainees, secretaries, technologists. <bookmark mark='c'/> "
             f"{100 * F['other'] / total:.0f} pence pays for offices, systems, insurance and travel. <bookmark mark='d'/> A couple "
             f"of pence go on interest and the like. <bookmark mark='e'/> And {100 * F['pbt'] / total:.0f} pence is profit for "
             "the partners. There are no machines to pay for: almost every cost is a person or the room they sit in.",
             base=[hd, src], steps=[VGroup()] + list(labs))

    def pyramid_(self):
        F = R["fee"]
        levels = [("partners", F["partners"], PARTNER), ("associates and other fee earners", F["fee"], ASSOC),
                  ("trainees", F["trainees"], TRAINEE)]
        g = VGroup()
        for i, (name, n, col) in enumerate(levels):
            w = 0.0024 * n
            b = Rectangle(width=w, height=0.75, stroke_width=0, fill_color=col, fill_opacity=0.92)
            b.move_to([-2.4, 1.3 - i * 0.85, 0])
            g.add(VGroup(b, tx(f"{n:,.0f} {name}", 15, col, bold=True).next_to(b, RIGHT, buff=0.2)))
        sup = Rectangle(width=0.0024 * F["support"], height=0.75, stroke_width=0, fill_color=SUPPORT, fill_opacity=0.6).move_to(
            [-2.4, 1.3 - 3 * 0.85 - 0.25, 0])
        g.add(VGroup(sup, tx(f"{F['support']:,.0f} administrative and support staff", 15, SUPPORT, bold=True).next_to(sup, RIGHT, buff=0.2)))
        lev = tx(f"{F['leverage']:.1f} associates, fee earners and trainees for every partner", 20, PARTNER, bold=True).to_edge(DOWN, buff=0.9)
        src = source("Clifford Chance LLP, financial statements for the year ended 30 April 2025, note 5 (monthly averages)", size=12)
        beat(self,
             f"<bookmark mark='a'/> Now the pyramid. At the top, {F['partners']:,.0f} partners. <bookmark mark='b'/> Below them, "
             f"{F['fee']:,.0f} associates and other fee earners, <bookmark mark='c'/> and {F['trainees']:,.0f} trainees. "
             f"<bookmark mark='d'/> Beside them, {F['support']:,.0f} people in support. <bookmark mark='e'/> So each partner has "
             f"about {F['leverage']:.0f} lawyers below: the firm's leverage.",
             base=[src], steps=list(g) + [lev])

    def maister(self):
        F = R["fee"]
        m = F["pbt"] / F["revenue"]
        terms = VGroup(tx(f"{100 * m:.0f}%", 34, PROFIT, bold=True), tx("x", 26, GREY_B),
                       tx(f"£{F['rev_fee']:,.0f}k", 34, CLIENT, bold=True), tx("x", 26, GREY_B),
                       tx(f"{F['fee_per_member']:.1f}", 34, ASSOC, bold=True), tx("=", 26, GREY_B),
                       tx(f"£{F['maister'] / 1000:.2f}m", 34, PARTNER, bold=True)).arrange(RIGHT, buff=0.55).move_to([0, 1.7, 0])
        names = VGroup(*[tx(t, 14, c).next_to(terms[i], DOWN, buff=0.3) for i, t, c in
                         ((0, "margin", PROFIT), (2, "revenue per fee earner", CLIENT), (4, "fee earners per member", ASSOC),
                          (6, "profit per member", PARTNER))])
        # a picture under each term
        r = 0.42
        donut = VGroup(Circle(radius=r, stroke_color="#2A3140", stroke_width=10),
                       Arc(radius=r, start_angle=PI / 2, angle=-TAU * m, stroke_color=PROFIT, stroke_width=10))
        bills = VGroup(*[draw.note_bill(0.9, CLIENT).shift(UP * 0.12 * k + RIGHT * 0.06 * k) for k in range(4)])
        n = round(F["fee_per_member"])
        crowd = VGroup(draw.person(0.62, PARTNER), VGroup(*[draw.person(0.48, ASSOC) for _ in range(n)]).arrange_in_grid(
            rows=2 if n > 6 else 1, buff=0.08)).arrange(DOWN, buff=0.12)
        coins = draw.coin_stack(6, 0.2)
        pics = [donut, bills, crowd, coins]
        for p_, i in zip(pics, (0, 2, 4, 6)):
            p_.scale_to_fit_height(min(p_.height, 1.6)).next_to(names[(0, 2, 4, 6).index(i)], DOWN, buff=0.35).set_x(terms[i].get_x())
        src = source("Clifford Chance LLP, financial statements for the year ended 30 April 2025; this series' arithmetic", size=12)
        beat(self,
             f"<bookmark mark='a'/> Put the pieces together. A margin of {100 * m:.0f} per cent, <bookmark mark='b'/> times "
             f"{F['rev_fee']:,.0f} thousand pounds billed for every partner, associate and trainee, <bookmark mark='c'/> times "
             f"about {F['fee_per_member']:.0f} fee earners for each member of the partnership, <bookmark mark='d'/> gives "
             f"{F['maister'] / 1000:.2f} million pounds a member. That identity is the whole business, and the consultant David "
             "Maister made it famous: profit per partner is margin, times what each person bills, times how many people each "
             "partner keeps busy.",
             base=[src], steps=[VGroup(terms[0], names[0], donut), VGroup(terms[1:3], names[1], bills),
                                VGroup(terms[3:5], names[2], crowd), VGroup(terms[5:], names[3], coins)])

    def regions(self):
        F = R["fee"]
        nm = {"europe": "Europe", "americas": "the Americas", "apac": "Asia Pacific", "mideast": "Middle East and Turkey"}
        items = [(nm[k], v, CLIENT, gbp(v)) for k, v in sorted(F["regions"].items(), key=lambda kv: -kv[1])]
        rows = hbars(items, max_value=1700, x0=-0.6, top=1.6, row=0.85, length=6.0, size=18, bar_h=0.5)
        hd = tx("Clifford Chance's revenue by region, year to April 2025", 21, WHITE, bold=True).to_edge(UP, buff=0.6)
        src = source("Clifford Chance LLP, financial statements for the year ended 30 April 2025, note 4", size=12)
        beat(self,
             f"<bookmark mark='a'/> Two-thirds of its fees came from Europe, {gbp(F['regions']['europe'])}. <bookmark mark='b'/> "
             f"The Americas, Asia and the Middle East brought the rest. A London firm sells to the world, and follows its clients "
             "to wherever their deals are.",
             base=[rows.axis, hd, src], steps=[rows[0], rows[1:]])

    def compare(self):
        F = R["fee"]
        items = [("Clifford Chance: revenue per fee earner", F["rev_fee"] * F["usdgbp"], PARTNER,
                  f"£{F['rev_fee']:,.0f}k (${F['rev_fee'] * F['usdgbp']:,.0f}k)"),
                 ("EY: revenue per person", F["ey_per"] / 1000, ADVICE, f"${F['ey_per'] / 1000:,.0f}k"),
                 ("Accenture: revenue per person", F["acn_per"] / 1000, ASSOC, f"${F['acn_per'] / 1000:,.0f}k")]
        rows = hbars(items, max_value=820, x0=-0.4, top=1.3, row=1.0, length=6.0, size=17, bar_h=0.55)
        note = tx(f"bars in dollars; Clifford Chance's pounds at ${F['usdgbp']:.2f}, the average rate of its financial year", 13,
                  GREY_B).to_edge(DOWN, buff=1.0)
        src = source("Clifford Chance LLP accounts (FY2025); EY's FY26 revenue release; Accenture's Form 10-K for fiscal 2026 "
                     "(average of people at the start and end of the year); Federal Reserve H.10 via FRED; this series' division", size=12)
        beat(self,
             f"<bookmark mark='a'/> The same arithmetic spans the trade. A top law firm bills about {F['rev_fee']:,.0f} thousand "
             f"pounds for each lawyer. <bookmark mark='b'/> EY, an accounting network, brings in about "
             f"{F['ey_per'] / 1000:,.0f} thousand dollars per person. <bookmark mark='c'/> Accenture, with "
             f"{F['acn_people']:,.0f} people, about {F['acn_per'] / 1000:,.0f} thousand. Accenture's pyramid is wider and, by its "
             "own account, most of its people work in India, the Philippines and the United States; the law firm sells fewer, "
             "dearer hours of judgement.",
             base=[rows.axis, note, src], steps=list(rows))

    def lesson(self):
        lines = [("nearly every cost is a person, or a desk for one", ASSOC),
                 ("the partners keep what is left: about 38 pence in the pound at Clifford Chance", PROFIT),
                 ("profit per partner = margin x revenue per person x people per partner", PARTNER),
                 ("law sells few dear hours; consulting sells many cheaper ones", CLIENT)]
        g = VGroup(*[tx(t, 20, c, bold=True) for t, c in lines]).arrange(DOWN, aligned_edge=LEFT, buff=0.42).move_to([0, -0.1, 0])
        for m in g:
            fit(m)
        tag = estimate_tag("this series' reading", size=12)
        beat(self,
             "The fee, then. <bookmark mark='a'/> Nearly every cost is a person, or a desk for one. <bookmark mark='b'/> The "
             "partners keep what is left, more than a third of every pound at a top law firm. <bookmark mark='c'/> Profit per "
             "partner is margin, times revenue per person, times people per partner. <bookmark mark='d'/> Law sells a few "
             "expensive hours; consulting sells many cheaper ones.",
             base=[head("Where the fee goes"), tag], steps=list(g))
