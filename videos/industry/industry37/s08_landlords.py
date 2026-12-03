from __future__ import annotations

from videos.industry.industry37.common import *  # noqa: F403

TENANT = ["#F2A65A", "#7EC8F5", "#7BD88F", "#FF8FB1", "#B58CFF", "#F6C453", "#9FE0D0", "#E8554E"]


class Landlords(VoiceoverScene):
    def construct(self):
        card(self, 6, "Landlords and meeting rooms", "Who owns the buildings, and why do tenants pay to sit next to each other?",
             "Chapter six. Landlords and meeting rooms. Not every data centre belongs to a cloud. Many belong to landlords who "
             "rent out space, power and cooling, and let tenants bring their own computers.", lit=("unit", "moat"))
        self.model()
        self.equinix()
        self.network()
        self.digital()
        self.rent()
        self.yield_()
        self.pipeline()

    def model(self):
        hall = draw.data_hall(5.4, halls=4).move_to([0, 0.2, 0])
        for k, h in enumerate(hall.halls):
            h.set_fill(TENANT[k], opacity=0.75)
        labs = VGroup(*[tx(n, 13, TENANT[k], bold=True).next_to(hall.halls[k], DOWN, buff=0.35) for k, n in
                        enumerate(("a bank", "a cloud", "a network", "a retailer"))])
        tl = tx("the landlord provides: the building, power, cooling, security, connections", 18, HALL, bold=True).to_edge(DOWN, buff=1.4)
        tt = tx("the tenant brings: its own servers, and pays rent by the kilowatt", 18, AWS, bold=True).to_edge(DOWN, buff=0.8)
        tag = estimate_tag("this series' illustration", size=12)
        beat(self,
             "A data-centre landlord builds the shell, the power supply and the cooling, <bookmark mark='a'/> and leases "
             "space in it to tenants: banks, clouds, telephone companies, retailers. <bookmark mark='b'/> The landlord keeps "
             "the building running, cooled and guarded. <bookmark mark='c'/> The tenant brings its own servers and pays rent, "
             "priced not by the square foot, as in an office, but by the kilowatt of power it may draw.",
             base=[hall, tag], steps=[labs, tl, tt])

    def equinix(self):
        L = R["landlords"]
        c = stat_cards([(f"{L['ibx']}", "data centres in 75 markets, end of 2025", AZURE),
                        (f"{L['ix'] / 1e3:.0f}k+", "interconnections between customers", NET),
                        (bn(L["eq_rev"], 1), f"revenue, 2025; operating income {bn(L['eq_op'], 1)}", STOCK)], y=0.4, size=40, span=12)
        note = tx("recurring revenue: more than 90% of the total; largest customer: about 3%", 18, GREY_B).to_edge(DOWN, buff=0.9)
        src = source("Equinix, Form 10-K for 2025", size=12)
        beat(self,
             "The clearest example of the first kind is Equinix. <bookmark mark='a'/> At the end of 2025 it operated "
             f"{L['ibx']} data centres in 75 markets. <bookmark mark='b'/> Inside them, more than half a million "
             "interconnections: cables run directly from one customer's equipment to another's. <bookmark mark='c'/> It took in "
             f"{L['eq_rev']:.1f} billion dollars. <bookmark mark='d'/> More than nine-tenths of that recurs every month, and no "
             "single customer is more than about three per cent of it.",
             base=[src], steps=[c[0], c[1], c[2], note])

    def network(self):
        groups = VGroup()
        for k, n in enumerate((4, 8, 16)):
            cx = -4.4 + 4.4 * k
            pts = [np.array([cx + 1.5 * np.cos(2 * np.pi * i / n), 0.2 + 1.5 * np.sin(2 * np.pi * i / n), 0]) for i in range(n)]
            lines = VGroup(*[Line(pts[i], pts[j], stroke_width=0.8, color=NET, stroke_opacity=0.55) for i in range(n) for j in range(i + 1, n)])
            dots = VGroup(*[Dot(p, radius=0.08, color=TENANT[i % len(TENANT)]) for i, p in enumerate(pts)])
            lab = tx(f"{n} tenants: {n * (n - 1) // 2} possible links", 16, WHITE, bold=True).move_to([cx, -1.9, 0])
            groups.add(VGroup(lines, dots, lab))
        hd = tx("Why tenants pay to sit next to each other", 22, WHITE, bold=True).to_edge(UP, buff=0.6)
        tag = estimate_tag("this series' illustration", size=12)
        beat(self,
             "Why would a bank pay to put its computers in the same building as its rivals? <bookmark mark='a'/> Because the "
             "others are there. Four tenants can link to each other in six ways. <bookmark mark='b'/> Eight tenants, in "
             "twenty-eight. <bookmark mark='c'/> Sixteen, in a hundred and twenty. Networks meet in these buildings, the clouds "
             "plug in there, and so do the companies that trade with each other. Each new tenant makes the building more "
             "valuable to all the others: the network effect of Part 5, in concrete.",
             base=[hd, tag], steps=list(groups))

    def digital(self):
        L = R["landlords"]
        s_sf, s_r = L["small"]
        b_sf, b_r = L["big"]
        sp = hbars([("leases of up to 1 MW", s_sf, AZURE, f"{s_sf:.1f}m sq ft"), ("leases above 1 MW", b_sf, HALL, f"{b_sf:.1f}m sq ft")],
                   max_value=17, x0=-2.6, top=1.0, row=1.3, length=2.6, size=16, bar_h=0.6)
        rt = hbars([("", s_r, AZURE, bn(s_r, 2)), ("", b_r, HALL, bn(b_r, 2))],
                   max_value=2.8, x0=2.6, top=1.0, row=1.3, length=2.6, size=16, bar_h=0.6)
        h1 = tx("space leased", 18, GREY_A, bold=True).next_to(sp.axis, UP, buff=0.35).shift(RIGHT * 1.2)
        h2 = tx("rent a year", 18, GREY_A, bold=True).next_to(rt.axis, UP, buff=0.35).shift(RIGHT * 1.2)
        rows = VGroup(VGroup(sp[0], h1), VGroup(rt[0], h2), sp[1], rt[1])
        rows.axis = VGroup(sp.axis, rt.axis)
        hd = tx(f"Digital Realty: {L['dlr']} data centres, end of 2025", 22, WHITE, bold=True).to_edge(UP, buff=0.6)
        src = source("Digital Realty, Form 10-K for 2025 (annualized rent)", size=12)
        beat(self,
             f"The second kind of landlord leases whole halls. Digital Realty owned or had stakes in {L['dlr']} data centres "
             "at the end of 2025, and it splits its leases by size. <bookmark mark='a'/> Small leases, a megawatt or less, "
             f"filled {s_sf:.1f} million square feet <bookmark mark='b'/> and paid {s_r:.2f} billion dollars a year of rent. "
             f"<bookmark mark='c'/> Big leases filled three times the space, {b_sf:.1f} million square feet, "
             f"<bookmark mark='d'/> but paid less than twice the rent: {b_r:.2f} billion.",
             base=[rows.axis, hd, src], steps=list(rows))

    def rent(self):
        L = R["landlords"]
        s_sf, s_r = L["small"]
        b_sf, b_r = L["big"]
        items = [("small leases: many tenants, connected", 1e3 * s_r / s_sf, AZURE, f"${1e3 * s_r / s_sf:.0f} a sq ft"),
                 ("big leases: whole halls", 1e3 * b_r / b_sf, HALL, f"${1e3 * b_r / b_sf:.0f} a sq ft")]
        rows = hbars(items, max_value=320, x0=0.8, top=0.9, row=1.2, length=5.0, size=17, bar_h=0.65)
        hd = tx("Rent per square foot a year, Digital Realty, 2025", 22, WHITE, bold=True).to_edge(UP, buff=0.8)
        note = tx("retail against wholesale: the meeting room against the warehouse", 18, GREY_B).to_edge(DOWN, buff=0.9)
        src = source("Digital Realty, Form 10-K for 2025; this series' division", size=12)
        beat(self,
             "Divide the rent by the space. <bookmark mark='a'/> Small tenants pay about "
             f"{1e3 * s_r / s_sf:.0f} dollars a square foot a year, because they come for the connections. <bookmark mark='b'/> "
             f"Big tenants, in this series' reading often a single cloud taking a whole hall, pay about {1e3 * b_r / b_sf:.0f}. <bookmark mark='c'/> "
             "It is the difference between renting a meeting room in the middle of town and renting a warehouse at the edge "
             "of it.",
             base=[rows.axis, hd, src], steps=[rows[0], rows[1], note])

    def yield_(self):
        C = R["landlords"]["colo"]
        B = R["landlords"]["colo_by_rent"]
        G = R["run"]["region"]
        items = [(f"${k} a kW a month", 100 * v, PROFIT if k == 180 else HALL, f"{100 * v:.1f}%") for k, v in B.items()]
        rows = hbars(items, max_value=16, x0=0.6, top=1.4, row=0.85, length=5.0, size=17, bar_h=0.5)
        hd = tx(f"A landlord's hall: yield on ${G['hall'] / 1e6:.0f}m a MW, by rent", 22, WHITE, bold=True).to_edge(UP, buff=0.6)
        note = tx(f"at $180: {mn(C['rent'], 2)} of rent a MW a year, {100 * C['yield_']:.1f}% before depreciation, "
                  f"{100 * C['after_dep']:.1f}% after", 17, GREY_B).to_edge(DOWN, buff=0.8)
        tag = estimate_tag("the Works: 85% leased, operating costs 35% of rent, the hall written off over 25 years", size=12)
        beat(self,
             f"What does a landlord earn? In the Works, a hall costs {G['hall'] / 1e6:.0f} million dollars a megawatt to build. "
             "<bookmark mark='a'/> Lease it at a hundred and twenty dollars per kilowatt per month, and it yields "
             f"{100 * B[120]:.0f} per cent a year on its cost before depreciation. <bookmark mark='b'/> At a hundred and fifty, "
             f"{100 * B[150]:.0f}. <bookmark mark='c'/> At a hundred and eighty, {100 * B[180]:.0f}. <bookmark mark='d'/> At two "
             f"hundred and forty, {100 * B[240]:.0f}. <bookmark mark='e'/> After writing the building off over twenty-five years, "
             f"the middle case earns {100 * C['after_dep']:.0f} per cent: a property return, steady and long, not the cloud's.",
             base=[rows.axis, hd, tag], steps=[rows[0], rows[1], rows[2], rows[3], note])

    def pipeline(self):
        L = R["landlords"]
        hall = draw.data_hall(3.0, halls=3)
        rowg = VGroup(*[draw.data_hall(2.0, halls=2) for _ in range(4)]).arrange(RIGHT, buff=0.3)
        for k, h in enumerate(rowg):
            h.set_opacity(0.35 + 0.15 * k)
        VGroup(hall, rowg).arrange(DOWN, buff=0.8).move_to([0, 0.1, 0])
        lab = tx(f"Digital Realty's land could hold over {L['pipe']:,} MW more", 20, STOCK, bold=True).to_edge(DOWN, buff=0.9)
        src = source("Digital Realty, Form 10-K for 2025", size=12)
        beat(self,
             "And they are building too. <bookmark mark='a'/> Digital Realty says the land it holds and the halls under "
             f"construction could take more than {L['pipe']:,} megawatts of computers. <bookmark mark='b'/> In the Works' "
             f"terms that would hold about {L['pipe'] * R['run']['region']['servers'] / 1e9:.0f} billion dollars of servers, "
             "bought by its tenants, if they arrive to fill it.",
             base=[src], steps=[VGroup(hall, rowg), lab])
