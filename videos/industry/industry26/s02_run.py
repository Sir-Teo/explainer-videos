from __future__ import annotations

from videos.industry.industry26.common import *  # noqa: F403


class Run(VoiceoverScene):
    def construct(self):
        card(self, 1, "Run it: your loan comes due",
             "Your office tower's loan falls due in 2026. Pay in, hand back the keys, or ask for time?",
             "Chapter one. Run it. The Works are this film's model companies, built in code, whose numbers come from "
             "running them. In the Works you own an office building. You bought it in 2019 with a seven-year loan, and in "
             "2026 the loan falls due. What you do then is up to you.", lit=("dollar", "change"))
        self.bought()
        self.now()
        self.worth()
        self.lender()
        self.decide()
        self.choices()
        self.shed()

    def bought(self):
        U = R["run"]["office"]
        T0 = U["then"]
        tower = draw.office_tower(1.3).move_to([-5.0, -0.2, 0])
        draw.light(tower.windows, T0["occupancy"])
        lines = VGroup(tx("2019: you buy", 22, VALUE, bold=True),
                       tx(f"400,000 square feet, {100 * T0['occupancy']:.0f}% let at ${T0['rent']:.0f} a square foot", 18, WHITE),
                       tx(f"rent {m(T0['rent_roll'])} a year, less running costs {m(T0['costs'])}", 18, WHITE),
                       tx(f"= net operating income {m(T0['noi'])}", 20, INCOME, bold=True),
                       tx(f"buyers want {100 * T0['cap']:.0f}%: price {m(T0['value'], 0)}", 20, VALUE, bold=True),
                       tx(f"loan {m(U['loan'], 0)} at 4% for seven years; your money {m(U['equity'], 0)}", 18, LOAN),
                       tx(f"you keep {m(T0['noi'] - 0.04 * U['loan'])} a year: {100 * T0['cash_yield']:.1f}% on your money", 18, GOOD)
                       ).arrange(DOWN, aligned_edge=LEFT, buff=0.16).move_to([1.4, 0.2, 0])
        est = estimate_tag("the Works: an illustrative office building", size=12)
        beat(self,
             "First, the deal you made. <bookmark mark='a'/> In 2019 you bought a four hundred thousand square foot "
             "office building, almost fully let. <bookmark mark='b'/> The rent came to "
             f"{T0['rent_roll']:.0f} million dollars a year, and the building's running costs, taxes, insurance, cleaning, "
             f"power and management, took {T0['costs']:.0f} million of it, <bookmark mark='c'/> leaving {T0['noi']:.0f} "
             "million of net operating income: what a building earns after its running costs and before any interest. "
             f"<bookmark mark='d'/> Buyers then wanted five per cent a year on their money, so you paid {T0['value']:.0f} "
             f"million. <bookmark mark='e'/> A bank lent you {U['loan']:.0f} million at four per cent, interest only, for "
             "seven years, and you put in the rest yourself. <bookmark mark='f'/> After the interest you kept nearly seven "
             "per cent a year on your own money. A good deal, in 2019.",
             base=[tower, est], steps=[lines[0:2], lines[2], lines[3], lines[4], lines[5], lines[6]])

    def now(self):
        U = R["run"]["office"]
        T0, T1 = U["then"], U["now"]
        t0 = draw.office_tower(1.1).move_to([-5.4, -0.3, 0])
        t1 = draw.office_tower(1.1).move_to([-3.4, -0.3, 0])
        draw.light(t0.windows, T0["occupancy"])
        draw.light(t1.windows, T1["occupancy"])
        l0 = tx("2019", 16, GREY_A).next_to(t0, DOWN, buff=0.15)
        l1 = tx("2026", 16, GREY_A).next_to(t1, DOWN, buff=0.15)
        items = [("rent collected, 2019", T0["rent_roll"], ALL, m(T0["rent_roll"])),
                 ("rent collected, 2026", T1["rent_roll"], OFFICE, m(T1["rent_roll"])),
                 ("net operating income, 2019", T0["noi"], ALL, m(T0["noi"])),
                 ("net operating income, 2026", T1["noi"], BAD, m(T1["noi"]))]
        rows = hbars(items, max_value=20, x0=0.4, top=1.6, row=0.85, length=4.6, size=16, bar_h=0.45)
        drop_r = 100 * (1 - T1["rent_roll"] / T0["rent_roll"])
        drop_n = 100 * (1 - T1["noi"] / T0["noi"])
        note = tx(f"rent down {drop_r:.0f}%, income down {drop_n:.0f}%: the costs stayed", 18, BAD, bold=True).move_to([1.8, -2.1, 0])
        est = estimate_tag("the Works' office in 2026", size=12)
        beat(self,
             "Now it is 2026. <bookmark mark='a'/> People work from home two or three days a week, and a third of your "
             "tenants have left or taken less space: the building is "
             f"{100 * T1['occupancy']:.0f} per cent let, and new leases are signed a little below the old rent. "
             "<bookmark mark='b'/> The rent you collect falls by about a third. <bookmark mark='c'/> But the costs do not "
             "fall: an empty floor is still taxed, insured, heated and guarded, and they have crept up. "
             f"<bookmark mark='d'/> So your income falls from {T0['noi']:.0f} million to {T1['noi']:.1f}. The rent fell "
             f"{drop_r:.0f} per cent; the income fell {drop_n:.0f}. That is the first lesson of property: the running costs "
             "are fixed, so income moves much more than rent.",
             base=[t0, t1, l0, l1, rows.axis, est], steps=[[rows[0]], [rows[1]], [rows[2]], [rows[3], note]])

    def worth(self):
        U = R["run"]["office"]
        T0, T1 = U["then"], U["now"]
        at = U["at"]
        items = [("price paid, 2019", T0["value"], ALL, m(T0["value"], 0)),
                 ("your loan", U["loan"], LOAN, m(U["loan"], 0)),
                 (f"value in 2026, at {100 * T1['cap']:.1f}%", T1["value"], BAD, m(T1["value"]))]
        rows = hbars(items, max_value=210, x0=-0.6, top=1.4, row=1.1, length=6.4, size=18, bar_h=0.55)
        eq = MathTex(r"\frac{%.2f}{%.3f} = %.1f" % (T1["noi"], T1["cap"], T1["value"]), font_size=44, color=RATE).move_to([0, -2.1, 0])
        est = estimate_tag("the Works' office in 2026", size=12)
        beat(self,
             "And the rate has moved too. <bookmark mark='a'/> In 2019 buyers paid "
             f"{T0['value']:.0f} million for the building. <bookmark mark='b'/> You still owe {U['loan']:.0f} million. "
             "<bookmark mark='c'/> But interest rates have risen, and buyers of half-empty offices now want "
             f"{100 * T1['cap']:.0f} per cent a year. Your shrunken income, at that rate, is worth about "
             f"{T1['value']:.0f} million. <bookmark mark='d'/> The building is worth less than a third of what you owe on "
             "it.",
             base=[rows.axis, est], steps=[rows[0], rows[1], rows[2], eq])

    def lender(self):
        U = R["run"]["office"]
        at = U["at"]
        t = at["tests"]
        items = [("60% of the value", t["ltv"], LOAN, m(t["ltv"])),
                 ("income covers 7% interest 1.25 times", t["dscr"], RATE, m(t["dscr"])),
                 ("income is 10% of the loan", t["debt_yield"], INCOME, m(t["debt_yield"]))]
        rows = hbars(items, max_value=140, x0=0.6, top=1.4, row=1.05, length=5.2, size=17, bar_h=0.5)
        old = DashedLine([0.6 + 5.2 * U["loan"] / 140, 2.0, 0], [0.6 + 5.2 * U["loan"] / 140, -1.0, 0], stroke_color=BAD, stroke_width=2)
        oldl = tx(f"old loan {m(U['loan'], 0)}", 15, BAD).next_to(old, UP, buff=0.1)
        gap = tx(f"the most anyone will lend: {m(at['new_loan'])}; the gap: {m(at['gap'])}", 20, BAD, bold=True).move_to([0, -1.9, 0])
        est = estimate_tag("the Works: a lender's three tests at a 7% rate", size=12)
        beat(self,
             "To repay the old loan you need a new one, and a lender applies three tests. <bookmark mark='a'/> It will "
             "lend perhaps sixty per cent of what the building is worth. <bookmark mark='b'/> It wants the income to cover "
             "the interest, now seven per cent, at least one and a quarter times. <bookmark mark='c'/> And it wants a year's "
             "income to be at least a tenth of the loan, what lenders call the debt yield. <bookmark mark='d'/> It lends "
             f"the least that all three allow, about {at['new_loan']:.0f} million, against the {U['loan']:.0f} million you "
             f"owe. To keep the building you must find the other {at['gap']:.0f} million yourself.",
             base=[rows.axis, old, oldl, est], steps=[rows[0], rows[1], rows[2], gap])

    def options(self):
        U = R["run"]["office"]
        at = U["at"]
        opts = VGroup(
            VGroup(tx("Pay in", 24, VALUE, bold=True), tx(f"put {m(at['gap'], 0)} into a", 17, WHITE),
                   tx(f"building worth {m(at['value'], 0)}", 17, WHITE)).arrange(DOWN, buff=0.12),
            VGroup(tx("Hand back the keys", 24, BAD, bold=True), tx(f"you lose your {m(U['equity'], 0)};", 17, WHITE),
                   tx(f"the lender loses {m(at['keys']['lender_loss'], 0)}", 17, WHITE)).arrange(DOWN, buff=0.12),
            VGroup(tx("Ask for time", 24, OFFICE, bold=True), tx(f"income covers {100 * at['extend']['interest_cover']:.0f}%", 17, WHITE),
                   tx("of the old interest", 17, WHITE)).arrange(DOWN, buff=0.12)).arrange(RIGHT, buff=1.2).move_to([0, 0.9, 0])
        return opts

    def decide(self):
        U = R["run"]["office"]
        at = U["at"]
        cards = VGroup()
        for title, l1, l2, col in (("Pay in", "find the money yourself", "and keep the building", VALUE),
                                   ("Hand back the keys", "give the lender the building", "and walk away", BAD),
                                   ("Ask for time", "extend the loan and wait", "for tenants to return", OFFICE)):
            body = VGroup(tx(title, 26, col, bold=True), tx(l1, 17, WHITE), tx(l2, 17, WHITE)).arrange(DOWN, buff=0.16)
            box = RoundedRectangle(corner_radius=0.15, width=3.9, height=2.2, stroke_color=col, stroke_width=2.5,
                                   fill_color=col, fill_opacity=0.08).move_to(body)
            cards.add(VGroup(box, body))
        cards.arrange(RIGHT, buff=0.45).move_to([0, 0.5, 0])
        ask = tx("The loan is due. Which would you choose?", 24, WHITE, bold=True).move_to([0, 2.55, 0])
        facts = tx(f"you owe {m(U['loan'], 0)}  \u00b7  the building is worth {m(at['value'], 0)}  \u00b7  a new lender "
                   f"offers {m(at['new_loan'], 1)}", 19, GREY_A).move_to([0, -1.55, 0])
        tower = draw.office_tower(0.75).move_to([0, -2.55, 0]).scale(0.8)
        draw.light(tower.windows, U["now"]["occupancy"])
        est = estimate_tag("the Works' office in 2026", size=12)
        beat(self,
             "So the decision is yours, and the loan falls due this month. <bookmark mark='a'/> You could find the money "
             "yourself, pay in, and keep the building. <bookmark mark='b'/> You could hand the lender the keys and walk "
             "away. <bookmark mark='c'/> Or you could ask the lender to wait, and hope the tenants come back. Pause the "
             "film here and pick one. Think about who loses what in each, you or the bank, and what the bank would rather "
             "do.",
             base=[ask, facts, tower, est], steps=[cards[0], cards[1], cards[2]])

    def choices(self):
        U = R["run"]["office"]
        at = U["at"]
        opts = self.options()
        key = draw.house_key(1.0).next_to(opts[1], UP, buff=0.3)
        q = quote(["'To date, lenders' willingness to extend or restructure maturing loans has helped mitigate this risk'"],
                  "Federal Reserve, Financial Stability Report, November 2026", size=17).move_to([0, -1.9, 0])
        est = estimate_tag("the Works' office in 2026", size=12)
        beat(self,
             "Here is what each one costs. <bookmark mark='a'/> Paying in means putting "
             f"{at['gap']:.0f} million dollars into a building worth {at['value']:.0f} million: almost no one does. "
             "<bookmark mark='b'/> Handing back the keys loses the money you put in, but that is gone whatever you do; "
             f"the lender gets the building and loses about {at['keys']['lender_loss']:.0f} million. "
             "<bookmark mark='c'/> Asking for time is what many owners choose, and many lenders agree, even though the "
             f"income now covers only {100 * at['extend']['interest_cover']:.0f} per cent of the old interest. Waiting "
             "postpones the lender's loss and gives the income a chance to come back; the keys would make the loss real "
             "today. <bookmark mark='d'/> In November 2026 the Federal Reserve wrote that lenders' willingness to extend "
             "or restructure maturing loans had held off forced sales, so far.",
             base=[est, opts[0][0], opts[1][0], opts[2][0]], steps=[opts[0][1:], [opts[1][1:], key], opts[2][1:], q])

    def shed(self):
        U = R["run"]["warehouse"]
        T0, T1 = U["then"], U["now"]
        at = U["at"]
        w = draw.warehouse(3.0).move_to([-4.0, 1.6, 0])
        left = VGroup(tx("A warehouse bought the same year", 20, SHED, bold=True),
                      tx(f"rent ${T0['rent']:.0f} to ${T1['rent']:.1f} a square foot, as leases renew", 17, WHITE),
                      tx(f"income {m(T0['noi'])} to {m(T1['noi'])}", 17, INCOME),
                      tx(f"buyers want {100 * T0['cap']:.1f}% to {100 * T1['cap']:.1f}%", 17, RATE),
                      tx(f"value {m(T0['value'], 0)} to {m(T1['value'], 0)}", 19, VALUE, bold=True),
                      tx(f"new loan {m(at['new_loan'])} repays {m(U['loan'])}: {m(at['cash_out'])} to spare", 17, GOOD)
                      ).arrange(DOWN, aligned_edge=LEFT, buff=0.16).move_to([2.0, -0.2, 0])
        est = estimate_tag("the Works' warehouse; Prologis renewed its leases about 50% higher in 2025", size=12)
        beat(self,
             "Now the other building you could have bought in 2019: a million square foot warehouse, earning the same ten "
             "million dollars a year. <bookmark mark='a'/> Online shopping filled warehouses, and as its leases came up, "
             "rents rose by half, as they did on the Prologis leases renewed in 2025. <bookmark mark='b'/> Its income rose "
             f"to about {T1['noi']:.0f} million. <bookmark mark='c'/> Buyers want more from warehouses too, "
             f"{100 * T1['cap']:.1f} per cent instead of {100 * T0['cap']:.1f}, <bookmark mark='d'/> but the higher income "
             f"more than makes up for it: it is worth about {T1['value']:.0f} million, more than you paid. "
             "<bookmark mark='e'/> A new loan repays the old one with money to spare. The same rates, the same year, "
             "opposite fates. The difference is the income, and income comes from tenants.",
             base=[w, est], steps=[left[0:2], left[2], left[3], left[4], left[5]])
