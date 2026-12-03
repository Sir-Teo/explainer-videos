from __future__ import annotations

from videos.industry.industry42.common import *  # noqa: F403


class Life(VoiceoverScene):
    def construct(self):
        card(self, 10, "How long does a chip last?", "When an accelerator is bought, over how many years should its cost be counted?",
             "Chapter ten. How long does a chip last? A question of accounting that decides whether the build-out pays.",
             lit=("dollar", "change"))
        self.cluster()
        self.year()
        self.lives()
        self.rents()
        self.filings()
        self.aws()
        self.lesson()

    def cluster(self):
        Cl = R["cluster"]
        rows = draw.rack_row(5, 1.6)
        rows.scale_to_fit_width(3.6).move_to([-4.8, 0.2, 0])
        lines = VGroup(tx(f"{Cl['gpus']:,} accelerators at ${Cl['cost']:,.0f} each, with servers and network", 19, CHIP, bold=True),
                       tx(f"${Cl['building']:,.0f} each for the hall, the power and the cooling", 19, POWER, bold=True),
                       tx(f"rented out at ${Cl['rent']:.2f} an hour, busy {100 * Cl['util']:.0f}% of the time", 19, CLOUD, bold=True),
                       tx(f"the chips written off over {Cl['life']:.0f} years; the building over 20", 19, GREY_A, bold=True)
                       ).arrange(DOWN, aligned_edge=LEFT, buff=0.32).move_to([2.2, 0.2, 0])
        tag = estimate_tag("the Works: every number is this series' assumption", size=12)
        beat(self,
             "Back to the Works, this film's model companies, for a cluster of chips. <bookmark mark='a'/> A hundred thousand "
             "accelerators at fifty thousand dollars each, "
             f"counting their share of the servers and the network. <bookmark mark='b'/> {Cl['building']:,.0f} dollars each for the "
             "building, the power supply and the cooling. <bookmark mark='c'/> They are rented out by the hour, at "
             f"{Cl['rent']:.2f} dollars, and busy three quarters of the time. <bookmark mark='d'/> And the accountants spread the "
             f"chips' cost over {Cl['life']:.0f} years.",
             base=[rows, tag], steps=list(lines))

    def year(self):
        Y = R["cluster"]["base"]
        items = [("rent from customers", Y["revenue"] / 1e9, CLOUD, bn(Y["revenue"] / 1e9, 2)),
                 ("depreciation: the chips' and building's cost spread over their lives", Y["depreciation"] / 1e9, LOSS, bn(Y["depreciation"] / 1e9, 2)),
                 ("electricity and running costs", Y["running"] / 1e9, POWER, bn(Y["running"] / 1e9, 2)),
                 ("profit before interest", Y["profit"] / 1e9, PROFIT, bn(Y["profit"] / 1e9, 2))]
        rows = hbars(items, max_value=1.8, x0=1.0, top=1.4, row=0.95, length=5.0, size=16, bar_h=0.55)
        hd = tx(f"The cluster's year: {bn(Y['capex'] / 1e9, 1)} spent up front", 22, WHITE, bold=True).to_edge(UP, buff=0.8)
        tag = estimate_tag("the Works", size=12)
        beat(self,
             f"<bookmark mark='a'/> A year's rent brings in about {Y['revenue'] / 1e9:.1f} billion dollars. "
             "<bookmark mark='b'/> The largest cost is depreciation: the price of the machines, spread over the years they "
             "are expected to work. <bookmark mark='c'/> Power and running costs are small beside it. <bookmark mark='d'/> "
             f"What is left is about {100 * Y['profit'] / Y['capex']:.0f} per cent a year on the money spent, before paying any "
             f"interest: respectable, not spectacular. Below {Y['breakeven_rent']:.2f} dollars an hour of rent, the cluster "
             "loses money.",
             base=[rows.axis, hd, tag], steps=list(rows))

    def lives(self):
        Lv = R["cluster"]["lives"]
        items = [(f"chips written off over {k:.0f} years", v["profit"] / 1e9, PROFIT if v["profit"] > 0 else LOSS, bn(v["profit"] / 1e9, 2))
                 for k, v in sorted(Lv.items())]
        rows = hbars(items, max_value=0.8, x0=0.4, top=1.0, row=1.1, length=4.6, size=16, bar_h=0.6)
        hd = tx("The same cluster's yearly profit, by the chips' assumed life", 22, WHITE, bold=True).to_edge(UP, buff=0.8)
        tag = estimate_tag("the Works", size=12)
        k = sorted(Lv)
        beat(self,
             "Now change only the accounting. <bookmark mark='a'/> If the chips are written off over three years, the cluster "
             f"loses {-Lv[k[0]]['profit'] / 1e9:.2f} billion a year. <bookmark mark='b'/> Over five, it earns "
             f"{Lv[k[1]]['profit'] / 1e9:.2f}. <bookmark mark='c'/> Over six, {Lv[k[2]]['profit'] / 1e9:.2f}. Nothing about the "
             "machines changed. The question is whether a chip bought today will still earn its rent in year five, when each new "
             "generation does far more for the same power.",
             base=[rows.axis, hd, tag], steps=list(rows))

    def rents(self):
        Rn = R["cluster"]["rents"]
        items = [(f"rent of ${k:.2f} an hour", v["profit"] / 1e9, PROFIT if v["profit"] > 0 else LOSS, bn(v["profit"] / 1e9, 2))
                 for k, v in sorted(Rn.items())]
        rows = hbars(items, max_value=0.8, x0=0.4, top=1.4, row=0.95, length=4.6, size=16, bar_h=0.55)
        hd = tx("The same cluster's yearly profit, by the hourly rent", 22, WHITE, bold=True).to_edge(UP, buff=0.8)
        tag = estimate_tag("the Works", size=12)
        k = sorted(Rn)
        beat(self,
             f"<bookmark mark='a'/> And it depends on the rent. At {k[0]:.2f} dollars an hour it loses money; "
             f"<bookmark mark='b'/> at {k[1]:.2f}, it breaks even; <bookmark mark='c'/> at {k[2]:.2f}, the case above; "
             f"<bookmark mark='d'/> at {k[3]:.2f}, it earns {Rn[k[3]]['profit'] / 1e9:.2f} billion. When the next generation of "
             "chips arrives, the rent for the old ones falls, which is the same question as the chips' life asked another way.",
             base=[rows.axis, hd, tag], steps=list(rows))

    def filings(self):
        Cl = R["cluster"]
        c = stat_cards([("2 to 6 years", "Microsoft's useful life for 'servers and network equipment'", CLOUD),
                        (f"{Cl['cw_life']} years", "CoreWeave's for its 'technology equipment', its GPUs and servers", LAB)],
                       y=0.4, size=42, span=11)
        src = source("Microsoft, Form 10-K for fiscal 2026; CoreWeave, Form 10-K for 2025", size=12)
        beat(self,
             "What do the companies assume? <bookmark mark='a'/> Microsoft depreciates servers and network equipment over two to "
             f"six years. <bookmark mark='b'/> CoreWeave, whose business is renting out GPUs, over {Cl['cw_life']}. A longer life makes this "
             "year's profit higher and pushes the cost into later years; if the chips are obsolete sooner, the later years will "
             "carry write-downs.",
             base=[src], steps=list(c))

    def aws(self):
        Cl = R["cluster"]
        items = [("AWS depreciation and amortization, Q3 2025", Cl["aws_depp"], RIVAL, bn(Cl["aws_depp"], 2)),
                 ("Q3 2026", Cl["aws_dep"], LOSS, bn(Cl["aws_dep"], 2))]
        rows = hbars(items, max_value=10, x0=1.0, top=0.9, row=1.3, length=5.0, size=17, bar_h=0.62)
        hd = tx("The bill arrives: Amazon's cloud", 22, WHITE, bold=True).to_edge(UP, buff=0.8)
        src = source("Amazon, Form 10-Q for the quarter to 30 September 2026", size=12)
        beat(self,
             "And the cost is arriving. <bookmark mark='a'/> Amazon's cloud charged "
             f"{Cl['aws_depp']:.1f} billion dollars of depreciation in the third quarter of last year <bookmark mark='b'/> and "
             f"{Cl['aws_dep']:.1f} billion this year, {100 * (Cl['aws_dep'] / Cl['aws_depp'] - 1):.0f} per cent more. Every year's "
             "spending becomes several years of this charge, and the revenue must outrun it.",
             base=[rows.axis, hd, src], steps=list(rows))

    def lesson(self):
        lines = [("an accelerator earns rent for a few years, then less", CLOUD),
                 ("the assumed life decides whether a cluster shows a profit", STOCK),
                 ("companies assume five or six years; the chips improve every year", LOSS),
                 ("depreciation is the build-out's bill, and it is arriving", POWER)]
        g = VGroup(*[tx(t, 20, c, bold=True) for t, c in lines]).arrange(DOWN, aligned_edge=LEFT, buff=0.42).move_to([0, -0.1, 0])
        tag = estimate_tag("this series' reading", size=12)
        beat(self,
             "So: <bookmark mark='a'/> an accelerator earns rent for a few years, then less. <bookmark mark='b'/> The life the "
             "accountants assume decides whether a cluster shows a profit. <bookmark mark='c'/> Companies assume five or six "
             "years, for chips that are overtaken every year or two. <bookmark mark='d'/> And depreciation, the build-out's bill, "
             "is arriving.",
             base=[head("How long does a chip last?"), tag], steps=list(g))
