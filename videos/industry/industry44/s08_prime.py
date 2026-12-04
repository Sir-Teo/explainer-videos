from __future__ import annotations

from videos.industry.industry44.common import *  # noqa: F403


class Prime(VoiceoverScene):
    def construct(self):
        card(self, 6, "Prime brokerage: lending to funds", "How does a bank earn money lending to traders, and how can it lose billions?",
             "Chapter six. Prime brokerage: the business of lending money and shares to hedge funds.", lit=("make", "change"))
        self.what()
        self.growth()
        self.lever()
        self.archegos()
        self.price()
        self.others()
        self.lesson()

    def what(self):
        fund = VGroup(Square(1.4, stroke_color=EQ, fill_color=EQ, fill_opacity=0.2), tx("a hedge fund", 15, EQ, bold=True)).arrange(DOWN, buff=0.15)
        bank = VGroup(draw.bank_building(1.6, color=FIN, sign="PRIME"), tx("its prime broker", 15, FIN, bold=True)).arrange(DOWN, buff=0.15)
        row = VGroup(fund, bank).arrange(RIGHT, buff=4.2).move_to([0, 0.9, 0])
        a1 = Arrow(bank.get_left() + UP * 0.3, fund.get_right() + UP * 0.3, color=FIN, buff=0.2)
        a2 = Arrow(fund.get_right() + DOWN * 0.3, bank.get_left() + DOWN * 0.3, color=STAFF, buff=0.2)
        l1 = tx("loans of cash and shares, or a swap that pays the shares' gains", 14, FIN).next_to(a1, UP, buff=0.1)
        l2 = tx("interest, fees and collateral (margin)", 14, STAFF).next_to(a2, DOWN, buff=0.1)
        note = tx("if the fund's positions fall, the broker asks for more collateral; if none comes, it sells", 16, LOSS, bold=True
                  ).move_to([0, -2.1, 0])
        tag = estimate_tag("a simplified description", size=12)
        beat(self,
             "<bookmark mark='a'/> A hedge fund wants to own more shares than it has money for. <bookmark mark='b'/> Its prime "
             "broker lends it the cash, or the shares to sell short, or signs a swap that pays the fund whatever the shares gain "
             "and charges it whatever they lose. <bookmark mark='c'/> In return the fund pays interest and fees and posts "
             "collateral, called margin. <bookmark mark='d'/> If the positions fall, the broker asks for more margin; if it does "
             "not come, the broker sells.",
             base=[tag], steps=[row, VGroup(a1, l1), VGroup(a2, l2), note])

    def growth(self):
        P = R["prime"]
        items = [(str(y), v, FIN, bn(v, 1)) for y, v in P["eqf"].items()]
        items += [("2025, 9 months", P["eqf9m25"], GREY_B, bn(P["eqf9m25"], 1)), ("2026, 9 months", P["eqf9m26"], FIN, bn(P["eqf9m26"], 1))]
        bars = vbars(items, base_y=-2.1, height=3.6, width=1.1, gap=0.6, size=16, max_value=10)
        bars.move_to([0, -0.4, 0])
        hd = tx("Goldman Sachs: equities financing revenue, $ billion", 22, WHITE, bold=True).to_edge(UP, buff=0.6)
        src = source("The Goldman Sachs Group, Forms 10-K for 2025 and 10-Q to September 2026", size=12)
        assert 1.35 < P["eqf"][2025] / P["eqf"][2023] < 1.45 and P["eqf9m26"] > P["eqf"][2025]   # 'about two-fifths more', 'more than in all of 2025'
        beat(self,
             f"<bookmark mark='a'/> It is a large and growing business. Goldman's lending to share traders brought in "
             f"{P['eqf'][2025]:.1f} billion dollars in 2025, about two-fifths more than in 2023. "
             "<bookmark mark='b'/> In the first nine months of 2026 it brought in more than in all of 2025. Lending against collateral looks steadier than trading, which may be why the banks have leaned "
             "into it.",
             base=[hd, src], steps=[VGroup(*bars[:3]), VGroup(*bars[3:])])

    def lever(self):
        P = R["prime"]
        items = [("positions held", P["gross"], EQ, bn(P["gross"], 0)), ("its own money", P["equity"], PROFIT, f"about {bn(P['equity'], 0)}")]
        rows = hbars(items, max_value=130, x0=0.0, top=1.4, row=1.1, length=6.0, size=18, bar_h=0.65)
        hd = tx("Archegos Capital Management, 25 March 2021", 22, WHITE, bold=True).to_edge(UP, buff=0.7)
        note = tx(f"a fall of {100 / P['lev']:.0f}% in its holdings would wipe out its money", 19, LOSS, bold=True).move_to([0, -1.6, 0])
        src = source("Credit Suisse Group, Special Committee report on Archegos Capital Management, 29 July 2021", size=12)
        beat(self,
             "In March 2021 that business produced a famous loss. <bookmark mark='a'/> A family "
             "office called Archegos told its brokers it held positions of about "
             f"{P['gross']:.0f} billion dollars, mostly through swaps, in a handful of stocks, <bookmark mark='b'/> on about "
             f"{P['equity']:.0f} billion of its own money. <bookmark mark='c'/> At {P['lev']:.0f} to one, a fall of about "
             f"{100 / P['lev']:.0f} per cent in those stocks would wipe it out. They fell steeply, and it defaulted.",
             base=[rows.axis, hd, src], steps=[rows[0], rows[1], note])

    def archegos(self):
        P = R["prime"]
        items = [("its risk limit at Credit Suisse", P["limit"], PROFIT, mn(P["limit"])),
                 ("its exposure against that limit, August 2020", P["pe"], LOSS, mn(P["pe"]))]
        rows = hbars(items, max_value=600, x0=0.6, top=1.2, row=1.1, length=5.6, size=18, bar_h=0.6)
        hd = tx("Credit Suisse and Archegos: the warnings", 22, WHITE, bold=True).to_edge(UP, buff=0.7)
        src = source("Credit Suisse Group, Special Committee report on Archegos Capital Management, 29 July 2021", size=12)
        beat(self,
             "Credit Suisse's own investigation set out what its prime brokerage knew. <bookmark mark='a'/> Its limit for the "
             f"potential exposure to Archegos was {P['limit']:.0f} million dollars. <bookmark mark='b'/> By August 2020 the "
             f"exposure was about {P['pe']:.0f} million. The breaches were flagged again and again, and went on.",
             base=[rows.axis, hd, src], steps=list(rows))

    def price(self):
        P = R["prime"]
        c = stat_cards([(mn(P["rev20"]), "what Archegos paid Credit Suisse in 2020", FIN),
                        (bn(P["loss"], 1), "what Credit Suisse lost when it failed, March 2021", LOSS),
                        (f"about {round(1000 * P['loss'] / P['rev20'], -1):.0f} to 1", "the loss against a year's revenue", LOSS)], y=0.4, size=42, span=12)
        src = source("Credit Suisse Group, Special Committee report on Archegos Capital Management, 29 July 2021", size=12)
        beat(self,
             f"<bookmark mark='a'/> For all that, Archegos brought Credit Suisse about {P['rev20']:.0f} million dollars of revenue "
             f"in 2020. <bookmark mark='b'/> When it defaulted, the bank lost about {P['loss']:.1f} billion. <bookmark mark='c'/> "
             f"More than three hundred years of that client's revenue, gone at once. It is the block trade of "
             "chapter one at its worst: a steady small fee for a risk that is rare and enormous.",
             base=[src], steps=list(c))

    def others(self):
        P = R["prime"]
        names = ["Credit Suisse", "Morgan Stanley", "Jefferies", "Nomura", "Wells Fargo", "Deutsche Bank", "UBS"]
        boxes = VGroup(*[VGroup(draw.bank_building(1.0, color=(LOSS if n == "Credit Suisse" else FIN), sign=""), tx(n, 13, GREY_A))
                         .arrange(DOWN, buff=0.1) for n in names]).arrange(RIGHT, buff=0.35).move_to([0, 0.5, 0])
        note = tx("each broker saw its own slice of the positions; none saw the whole", 18, STOCK, bold=True).move_to([0, -1.8, 0])
        src = source("Credit Suisse Group, Special Committee report on Archegos Capital Management, 29 July 2021", size=12)
        assert P["brokers"] + 1 == 7   # 'at least seven', as listed
        beat(self,
             "<bookmark mark='a'/> Archegos used at least seven prime brokers, the report says: Credit Suisse, "
             "Morgan Stanley, Jefferies, Nomura, Wells Fargo, Deutsche Bank and UBS. <bookmark mark='b'/> As we read the report, "
             "each broker saw only its own part of the positions, and the brokers that sold first lost least: a run, "
             "like a bank run, among the lenders.",
             base=[src, estimate_tag("this series' reading", size=12)], steps=[boxes, note])

    def lesson(self):
        lines = [("prime brokers lend money and shares to funds, against margin", FIN),
                 ("it is steady revenue, growing fast", PROFIT),
                 ("its risk is a client that loses more than its margin, quickly", LOSS),
                 ("and lenders who each see only their own slice", STOCK)]
        g = VGroup(*[tx(t, 20, c, bold=True) for t, c in lines]).arrange(DOWN, aligned_edge=LEFT, buff=0.42).move_to([0, -0.1, 0])
        tag = estimate_tag("this series' reading", size=12)
        beat(self,
             "Prime brokerage, then. <bookmark mark='a'/> Prime brokers lend money and shares to funds, against margin. <bookmark mark='b'/> It is "
             "steady revenue, and growing fast. <bookmark mark='c'/> Its risk is a client that loses more than its margin, faster "
             "than the broker can sell. <bookmark mark='d'/> And lenders who each see only their own slice of the client.",
             base=[head("Prime brokerage"), tag], steps=list(g))
