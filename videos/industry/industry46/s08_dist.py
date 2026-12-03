from __future__ import annotations

from videos.industry.industry46.common import *  # noqa: F403


class Dist(VoiceoverScene):
    def construct(self):
        card(self, 6, "Distribution: who sells the funds", "Who owns the customer: the fund, the adviser or the platform?",
             "Chapter six. Distribution: the people and platforms between the saver and the fund, and why they may matter more "
             "than the fund itself.", lit=("dollar", "moat"))
        self.chain()
        self.schwab()
        self.cash()
        self.ms()
        self.advisers()
        self.defaults()
        self.moved()
        self.lesson()

    def chain(self):
        saver = VGroup(draw.person(1.0, color=GREY_A), tx("a saver", 15, GREY_A, bold=True)).arrange(DOWN, buff=0.1).move_to([-5.4, 0.3, 0])
        adv = VGroup(draw.person(1.0, color=WEALTH), tx("an adviser", 15, WEALTH, bold=True)).arrange(DOWN, buff=0.1).move_to([-2.4, 0.3, 0])
        plat = VGroup(draw.phone(0.7), tx("a platform", 15, ETF, bold=True)).arrange(DOWN, buff=0.1).move_to([0.6, 0.3, 0])
        fundj = VGroup(draw.fund_jar(1.0, fill=0.7, color=INDEX), tx("a fund", 15, INDEX, bold=True)).arrange(DOWN, buff=0.1).move_to([3.4, 0.3, 0])
        mgr = VGroup(draw.office_tower(0.8, floors=7, cols=3), tx("its manager", 15, ACTIVE, bold=True)).arrange(DOWN, buff=0.1).move_to([5.8, 0.3, 0])
        arrows = VGroup(*[Arrow(a.get_right(), b.get_left(), buff=0.15, color=GREY_B, stroke_width=3)
                          for a, b in ((saver, adv), (adv, plat), (plat, fundj), (fundj, mgr))])
        note = tx("each link takes a share of the same savings, every year", 18, STOCK, bold=True).to_edge(DOWN, buff=1.1)
        tag = estimate_tag("this series' reading", size=12)
        beat(self,
             "<bookmark mark='a'/> Few savers buy a fund directly from its manager. <bookmark mark='b'/> Most go through an "
             "adviser, <bookmark mark='c'/> or a brokerage platform on their phone, or their employer's retirement plan, "
             "<bookmark mark='d'/> which puts the money in a fund <bookmark mark='e'/> run by a manager. <bookmark mark='f'/> "
             "Each link in that chain takes a share of the same savings, every year. Whoever the saver trusts, owns the "
             "customer.",
             base=[tag], steps=[saver, VGroup(adv, arrows[0]), VGroup(plat, arrows[1]), VGroup(fundj, arrows[2]), VGroup(mgr, arrows[3]), note])

    def schwab(self):
        D = R["dist"]["sw"]
        c = stat_cards([(f"${D['assets']:.2f}tn", "client assets, end of 2025", ETF), (f"{D['accounts']:.1f}m", "active brokerage accounts", ETF),
                        (bn(D["nna"], 0), "core net new assets in 2025", IN)], y=0.4, size=40, span=12)
        hd = tx("Charles Schwab: a platform", 22, WHITE, bold=True).to_edge(UP, buff=0.8)
        src = source("The Charles Schwab Corporation, Form 10-K for 2025", size=12)
        beat(self,
             "Take the largest of the platforms in this film's filings. <bookmark mark='a'/> Charles Schwab held nearly "
             f"{D['assets']:.0f} trillion dollars of its clients' assets at the end of 2025, <bookmark mark='b'/> in about "
             f"{D['accounts']:.0f} million brokerage accounts. <bookmark mark='c'/> New money in 2025 alone was about half a "
             "trillion dollars, five per cent of what it held at the start: more than most fund managers' entire assets. A "
             "platform does not need to pick a single stock to gather more money than the stock pickers.",
             base=[hd, src], steps=list(c))

    def cash(self):
        D = R["dist"]["sw"]
        mix = D["mix"]
        cols = {"interest on clients' cash": FEE, "asset management fees": INDEX, "trading": ETF, "other": MARKET}
        bar = viz.bar_split([(k, v, cols[k]) for k, v in mix.items()], total=D["rev"], width=12.0, height=0.9).move_to([0, 0.5, 0])
        labs = VGroup()
        x = -6.0
        for i, (k, v) in enumerate(mix.items()):
            w = 12.0 * v / D["rev"]
            t = VGroup(tx(k, 15, cols[k], bold=True), tx(f"{bn(v, 1)}: {100 * v / D['rev']:.0f}%", 15, cols[k], bold=True)).arrange(DOWN, buff=0.05)
            t.move_to([x + w / 2, -0.55 if i % 2 == 0 else -1.4, 0])
            labs.add(t)
            x += w
        hd = tx(f"Schwab's {bn(D['rev'], 1)} of net revenues, 2025", 22, WHITE, bold=True).to_edge(UP, buff=0.8)
        src = source("The Charles Schwab Corporation, Form 10-K for 2025", size=12)
        beat(self,
             "And how does a platform earn its living? <bookmark mark='a'/> Not mainly from funds. <bookmark mark='b'/> Almost "
             f"half of Schwab's {D['rev']:.1f} billion dollars of revenue in 2025 was interest: the cash clients leave sitting in "
             "their accounts is lent or invested by Schwab's bank, which pays them less than it earns. Fees on funds and managed "
             "accounts were about a quarter; trading, a sixth. The platform is a bank, a broker and a fund shop at once, and "
             "the cheap index fund on its shelf brings in the customers.",
             base=[hd, src], steps=[bar, labs])

    def ms(self):
        D = R["dist"]["ms"]
        c = stat_cards([(f"${D['clients'] / 1000:.1f}tn", "Wealth Management client assets", WEALTH),
                        (f"${D['feebased'] / 1000:.2f}tn", "of them in fee-based accounts", WEALTH),
                        (f"about {D['fee_rate']:.2f}%", "asset management revenue over fee-based assets", FEE)], y=0.4, size=40, span=12.4)
        hd = tx("Morgan Stanley Wealth Management, 2025", 22, WHITE, bold=True).to_edge(UP, buff=0.8)
        src = source("Morgan Stanley, Form 10-K for 2025; the fee rate is this series' calculation on average fee-based assets", size=12)
        beat(self,
             "Now an adviser, at scale. <bookmark mark='a'/> Morgan Stanley's wealth management business looked after "
             f"{D['clients'] / 1000:.1f} trillion dollars of clients' money at the end of 2025. <bookmark mark='b'/> "
             f"{D['feebased'] / 1000:.2f} trillion of it sat in accounts that pay a fee on their assets every year for advice. "
             "<bookmark mark='c'/> Divide its asset management revenue by those accounts, and the charge comes to about "
             f"{D['fee_rate']:.2f} per cent a year: more than the average active fund's fee, on top of whatever funds the "
             "account holds.",
             base=[hd, src], steps=list(c))

    def advisers(self):
        D = R["dist"]["ms"]
        items = [("advisers' and staff pay", D["comp"], WEALTH), ("other costs", D["rev"] - D["comp"] - D["pretax"], MARKET),
                 ("pre-tax profit", D["pretax"], IN)]
        bar = viz.bar_split(items, total=D["rev"], width=12.0, height=0.9).move_to([0, 0.5, 0])
        labs = VGroup()
        x = -6.0
        for k, v, c_ in items:
            w = 12.0 * v / D["rev"]
            labs.add(VGroup(tx(k, 16, c_, bold=True), tx(f"{bn(v, 1)}: {100 * v / D['rev']:.0f}%", 16, c_, bold=True)).arrange(DOWN, buff=0.05).move_to([x + w / 2, -0.6, 0]))
            x += w
        hd = tx(f"Where Morgan Stanley Wealth Management's {bn(D['rev'], 1)} went, 2025", 22, WHITE, bold=True).to_edge(UP, buff=0.8)
        src = source("Morgan Stanley, Form 10-K for 2025 (segment results)", size=12)
        beat(self,
             f"<bookmark mark='a'/> Of that business's {D['rev']:.1f} billion dollars of revenue in 2025, "
             f"<bookmark mark='b'/> {100 * D['comp'] / D['rev']:.0f} per cent went on pay, including the financial advisers "
             f"who hold the client relationships, <bookmark mark='c'/> and {100 * D['pretax'] / D['rev']:.0f} per cent was left "
             "as profit before tax. The scarce thing in wealth management is a person the client trusts, and the pay follows "
             "that person: an adviser who moves to a rival firm can often take the clients along.",
             base=[hd, src], steps=[bar, labs[:2], labs[2]])

    def defaults(self):
        D = R["dist"]
        dial = VGroup(Circle(radius=1.3, stroke_color=INDEX, stroke_width=6, fill_opacity=0),
                      tx("2025", 18, INDEX, bold=True), tx("2065", 14, GREY_A)).move_to([-3.8, 0.3, 0])
        dial[1].move_to(dial[0].get_center() + UP * 0.25)
        dial[2].move_to(dial[0].get_center() + DOWN * 0.35)
        arc = Arc(radius=1.3, start_angle=PI / 2, angle=-PI * 1.2, color=FEE, stroke_width=8).move_arc_center_to(dial[0].get_center())
        cap = tx("a target-date fund: shares when young, bonds near the date", 15, GREY_A).next_to(dial, DOWN, buff=0.3)
        c = VGroup(VGroup(tx(f"{D['plans']}%", 40, INDEX, bold=True), tx("of workplace savings plans offered", 15, GREY_A),
                          tx("target-date funds, end of 2024", 15, GREY_A)).arrange(DOWN, buff=0.06),
                   VGroup(tx(bn(D["tdf"], 0), 40, ACTIVE, bold=True), tx("in T. Rowe Price's target-date funds:", 15, GREY_A),
                          tx(f"{D['tdf_share']:.0f}% of everything it manages", 15, GREY_A)).arrange(DOWN, buff=0.06)
                   ).arrange(DOWN, buff=0.6).move_to([2.8, 0.3, 0])
        src = source("Vanguard, 50 years, 50 facts (citing How America Saves 2025); T. Rowe Price Group, Form 10-K for 2025", size=12)
        beat(self,
             "And the strongest distribution of all needs no salesman. <bookmark mark='a'/> In an American workplace savings "
             "plan, many employers put a worker who makes no choice into a target-date fund, which holds mostly shares while they are "
             "young and moves into bonds as their retirement date nears. <bookmark mark='b'/> By the end of 2024, Vanguard "
             f"reports, {D['plans']} per cent of such plans offered them. <bookmark mark='c'/> T. Rowe Price, the active manager "
             f"of chapter two, had {D['tdf']:.0f} billion dollars in its target-date funds, {D['tdf_share']:.0f} per cent of "
             "everything it managed, and they took in money in 2025 while the rest of the firm lost it. Money that arrives "
             "every payday, without a decision, is the best kind there is.",
             base=[src], steps=[VGroup(dial, arc, cap), c[0], c[1]])

    def moved(self):
        er = R["index"]["er"]
        items = [("index fund: the product", er["index"][2024], INDEX, f"{er['index'][2024]:.2f}%"),
                 ("active fund: the product", er["active"][2024], ACTIVE, f"{er['active'][2024]:.2f}%"),
                 ("advice on the account", R["dist"]["ms"]["fee_rate"], WEALTH, f"about {R['dist']['ms']['fee_rate']:.2f}%")]
        rows = hbars(items, max_value=0.8, x0=0.4, top=1.3, row=0.95, length=5.6, size=18, bar_h=0.5)
        hd = tx("A year's charge on a dollar of savings, 2024-25", 22, WHITE, bold=True).to_edge(UP, buff=0.7)
        src = source("ICI, 2025 Fact Book (average expense ratios, 2024); Morgan Stanley, Form 10-K for 2025 (this series' fee rate)", size=12)
        beat(self,
             "Put the prices side by side. <bookmark mark='a'/> The index fund costs five hundredths of a per cent. "
             "<bookmark mark='b'/> The average active fund, sixty-four hundredths. <bookmark mark='c'/> And advice on the account "
             "that holds them, at one large firm, about seventy-three hundredths. As the fund became a commodity, the margin "
             "moved along the chain to whoever owns the relationship with the saver.",
             base=[rows.axis, hd, src], steps=list(rows))

    def lesson(self):
        lines = [("between the saver and the fund stand advisers and platforms", WEALTH),
                 ("platforms earn as much on clients' idle cash as on funds", FEE),
                 ("advice is charged on assets, like the fund, and often more", ACTIVE),
                 ("the default in a retirement plan is the best salesman of all", INDEX)]
        g = VGroup(*[tx(t, 20, c, bold=True) for t, c in lines]).arrange(DOWN, aligned_edge=LEFT, buff=0.42).move_to([0, -0.1, 0])
        tag = estimate_tag("this series' reading", size=12)
        beat(self,
             "The chain, then. <bookmark mark='a'/> Between the saver and the fund stand advisers and platforms. "
             "<bookmark mark='b'/> Platforms "
             "earn as much on their clients' idle cash as on funds. <bookmark mark='c'/> Advice is charged on assets, like the "
             "fund, and often at a higher rate. <bookmark mark='d'/> And the default in a retirement plan is the best salesman "
             "of all.",
             base=[head("Distribution: who sells the funds"), tag], steps=list(g))
