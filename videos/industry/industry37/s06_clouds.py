from __future__ import annotations

from videos.industry.industry37.common import *  # noqa: F403

CAP_COL = {"Amazon": AWS, "Microsoft": AZURE, "Alphabet": GCP, "Meta": SERVER, "Oracle": ORACLE}


class Clouds(VoiceoverScene):
    def construct(self):
        card(self, 5, "Three clouds and the spending race", "Who rents out the computing, how fast is it growing, and what does it cost to stay in?",
             "Chapter five. Three clouds and the spending race: the businesses, the orders waiting to be filled, and the "
             "money it takes to keep up.", lit=("moat", "change"))
        self.revenue()
        self.quarter()
        self.backlog()
        self.capex()
        self.share()
        self.cash()
        self.barrier()

    def revenue(self):
        C = R["clouds"]
        items = []
        for y in (2023, 2024, 2025):
            items.append((f"AWS {y}", C["aws"][y], AWS, f"${C['aws'][y]:.0f}bn"))
        for y in (2023, 2024, 2025):
            items.append((f"Google {y}", C["gc"][y], GCP, f"${C['gc'][y]:.0f}bn"))
        bars = vbars(items, base_y=-2.4, height=4.0, width=0.85, gap=0.4, size=14, max_value=140)
        hd = tx("Revenue of the two clouds that report it alone, $bn", 21, WHITE, bold=True).to_edge(UP, buff=0.5)
        src = source("Amazon.com and Alphabet, Forms 10-K for 2025", size=12)
        beat(self,
             "The three largest clouds belong to Amazon, Microsoft and Google. Two of them report their clouds' results "
             f"alone. <bookmark mark='a'/> AWS grew from {C['aws'][2023]:.0f} billion dollars in 2023 to "
             f"{C['aws'][2025]:.0f} billion in 2025. <bookmark mark='b'/> Google Cloud, which includes its office software for "
             f"businesses, from {C['gc'][2023]:.0f} billion to {C['gc'][2025]:.0f}. Microsoft folds Azure into a larger "
             f"Microsoft Cloud of {C['ms_cloud']:.0f} billion that includes its office subscriptions; Azure itself grew "
             f"{C['azure']} per cent last fiscal year.",
             base=[hd, src], steps=[VGroup(*bars[:3]), VGroup(*bars[3:])])

    def quarter(self):
        Q = R["clouds"]["q3"]
        gc_prev, gc_op, gc_op_prev = Q["gc_prev"], Q["gcop"], Q["gcop_prev"]
        c = stat_cards([(f"+{100 * (Q['aws'] / Q['aws_prev'] - 1):.0f}%", f"AWS revenue, third quarter of 2026: {bn(Q['aws'], 1)}", AWS),
                        (f"{bn(Q['awsop'], 1)}", f"AWS operating income in the quarter, against {bn(Q['awsop_prev'], 1)}", AWS),
                        (f"+{100 * (Q['gc'] / gc_prev - 1):.0f}%", f"Google Cloud revenue in the quarter: {bn(Q['gc'], 1)}", GCP),
                        (f"{bn(gc_op, 1)}", f"Google Cloud operating income, against {bn(gc_op_prev, 1)}", GCP)], y=0.4, size=32, span=12.8)
        src = source("Amazon.com and Alphabet, Forms 10-Q for the third quarter of 2026", size=12)
        beat(self,
             "And this year it has sped up. <bookmark mark='a'/> In the third quarter of 2026, AWS's revenue was "
             f"{100 * (Q['aws'] / Q['aws_prev'] - 1):.0f} per cent higher than a year before, <bookmark mark='b'/> and its operating "
             f"income {Q['awsop']:.1f} billion dollars in three months. <bookmark mark='c'/> Google Cloud's revenue doubled in a "
             f"year, to {Q['gc']:.1f} billion in the quarter, <bookmark mark='d'/> and its operating income tripled. In this "
             f"series' reading, most of the new demand is for one thing: computers to train and run artificial intelligence. AWS made "
             f"{100 * Q['awsop'] / Q['aws']:.0f} cents on the dollar.",
             base=[src], steps=list(c))

    def backlog(self):
        B = R["clouds"]["backlog"]
        items = [("Microsoft: commercial remaining performance obligation, June 2026", B["microsoft"], AZURE, f"${B['microsoft']:.0f}bn"),
                 ("Oracle: remaining performance obligations, May 2026", B["oracle"], ORACLE, f"${B['oracle']:.0f}bn"),
                 ("Google Cloud's share of Alphabet's backlog, September 2026", B["google"], GCP, f"${B['google']:.0f}bn")]
        rows = hbars(items, max_value=720, x0=1.4, top=1.4, row=1.1, length=4.0, size=15, bar_h=0.6)
        hd = tx("Signed and not yet delivered", 22, WHITE, bold=True).to_edge(UP, buff=0.8)
        Q = R["clouds"]["q3"]
        note = tx(f"Google Cloud's backlog is {B['google'] / (4 * Q['gc']):.1f} years of its latest quarter's revenue", 18, GREY_B).to_edge(DOWN, buff=0.9)
        src = source("Microsoft and Oracle, Forms 10-K for fiscal 2026; Alphabet, Form 10-Q for the third quarter of 2026", size=12)
        beat(self,
             "Behind the revenue sit contracts already signed and not yet delivered. <bookmark mark='a'/> Microsoft's commercial "
             f"backlog was {B['microsoft']:.0f} billion dollars in June. <bookmark mark='b'/> Oracle's, {B['oracle']:.0f} billion, "
             "mostly from a few very large cloud contracts. <bookmark mark='c'/> Google Cloud's, "
             f"{B['google']:.0f} billion. <bookmark mark='d'/> That is {B['google'] / (4 * Q['gc']):.1f} years of Google Cloud's "
             "current revenue, waiting for halls, chips and power to be built.",
             base=[rows.axis, hd, src], steps=[rows[0], rows[1], rows[2], note])

    def capex(self):
        Cb = R["capex"]["by"]
        ch = line_chart({k: ({y: v for y, v in s.items() if y <= 2026}, CAP_COL[k]) for k, s in Cb.items()}, x=(2015, 2026), y=(0, 140),
                        xticks=[2015, 2018, 2021, 2024, 2026], yticks=[0, 40, 80, 120], xfmt=lambda v: f"{int(v)}", yfmt=lambda v: f"${v:.0f}bn",
                        ylabel="capital expenditure by fiscal year, $bn", width=8.6, height=4.4, center=(-1.0, -0.45))
        src = source("Forms 10-K via SEC company facts (Microsoft's and Oracle's fiscal years end in June and May)", size=12)
        L, Lb = ch.lines, ch.labels
        beat(self,
             "To fill those orders they are building. <bookmark mark='a'/> Amazon spent "
             f"{Cb['Amazon'][2025]:.0f} billion dollars on property and equipment in 2025. <bookmark mark='b'/> Microsoft, "
             f"{Cb['Microsoft'][2026]:.0f} billion in the year to June 2026, nearly double the year before. <bookmark mark='c'/> "
             f"Alphabet, {Cb['Alphabet'][2025]:.0f} billion. <bookmark mark='d'/> Meta, which rents nothing out, "
             f"{Cb['Meta'][2025]:.0f} billion for its own apps and AI. <bookmark mark='e'/> And Oracle, the fourth cloud, "
             f"{Cb['Oracle'][2026]:.0f} billion, from under ten billion three years before.",
             base=[ch.frame, src], steps=[VGroup(L[k], Lb[k]) for k in ("Amazon", "Microsoft", "Alphabet", "Meta", "Oracle")])

    def share(self):
        comp = {k: dict(capex=v["ratio"], fy=v["fy"]) for k, v in R["capex"]["intensity"].items()}
        names = ["Oracle", "Microsoft", "Meta", "Alphabet", "Amazon"]
        items = [(f"{n}, fiscal {comp[n]['fy']}", 100 * comp[n]["capex"], CAP_COL[n], f"{100 * comp[n]['capex']:.0f}¢") for n in names]
        rows = hbars(items, max_value=90, x0=0.2, top=1.8, row=0.85, length=5.6, size=17, bar_h=0.5)
        hd = tx("Capital spending per dollar of revenue, latest fiscal year", 21, WHITE, bold=True).to_edge(UP, buff=0.6)
        src = source("Forms 10-K via SEC company facts; this series' ratio", size=12)
        beat(self,
             "Measured against their whole revenue: <bookmark mark='a'/> Oracle spent "
             f"{100 * comp['Oracle']['capex']:.0f} cents of every dollar it took in. <bookmark mark='b'/> Microsoft and Meta about "
             f"{100 * comp['Microsoft']['capex']:.0f}. <bookmark mark='c'/> Alphabet {100 * comp['Alphabet']['capex']:.0f}, and "
             f"Amazon {100 * comp['Amazon']['capex']:.0f}, though Amazon's revenue includes its whole shop. In this series' "
             "reading, for companies once valued for needing little capital, these are the ratios of a power company.",
             base=[rows.axis, hd, src], steps=[rows[0], VGroup(rows[1], rows[2]), VGroup(rows[3], rows[4])])

    def cash(self):
        F = R["capex"]["fcf"]
        A = R["capex"]["amzn_cash"]
        ch = line_chart({k: (v, CAP_COL[k]) for k, v in F.items() if k != "Amazon"} | {"Amazon": ({y: v for y, v in F["Amazon"].items()}, AWS)},
                        x=(2019, 2026), y=(-20, 80), xticks=[2019, 2021, 2023, 2025], yticks=[-20, 0, 20, 40, 60, 80],
                        xfmt=lambda v: f"{int(v)}", yfmt=lambda v: f"${v:.0f}bn", ylabel="operating cash flow less capital expenditure, $bn",
                        width=8.4, height=4.2, center=(-1.0, -0.45))
        zero = DashedLine(ch.ax.c2p(2019, 0), ch.ax.c2p(2026, 0), color=GREY_B, stroke_width=1.5)
        note = tx(f"Amazon's own measure of free cash flow, 2025: {bn(A['fcf25'], 1)}", 17, AWS, bold=True).to_edge(DOWN, buff=0.55)
        src = source("Forms 10-K via SEC company facts; this series' calculation; Amazon.com, Form 10-K for 2025", size=12)
        L, Lb = ch.lines, ch.labels
        beat(self,
             "What is left after the building? <bookmark mark='a'/> Alphabet, Microsoft and Meta still have tens of billions of "
             "dollars of cash flow left over each year, though it has stopped growing. <bookmark mark='b'/> Amazon's is falling "
             f"back toward zero: its cash capital spending went from {A['c24']:.1f} billion dollars in 2024 to "
             f"{A['c25']:.1f} billion in 2025, <bookmark mark='c'/> and its own measure of free cash flow fell to "
             f"{A['fcf25']:.1f} billion. Amazon says it expects to spend more in 2026.",
             base=[ch.frame, zero, src],
             steps=[VGroup(*[VGroup(L[k], Lb[k]) for k in ("Alphabet", "Microsoft", "Meta")]), VGroup(L["Amazon"], Lb["Amazon"]), note])

    def barrier(self):
        lines = [("to compete, a cloud must build ahead, in every region, for years", STOCK),
                 ("the price of entry is now tens of billions of dollars a year", LOSS),
                 ("the reward is a pool big enough to keep its computers busy", PROFIT)]
        g = VGroup(*[tx(t, 20, c, bold=True) for t, c in lines]).arrange(DOWN, aligned_edge=LEFT, buff=0.45).move_to([0, -0.1, 0])
        tag = estimate_tag("this series' reading", size=12)
        beat(self,
             "In this series' reading, the spending is itself the barrier. <bookmark mark='a'/> To compete, a cloud has to build "
             "ahead of demand in every region its customers want, year after year. <bookmark mark='b'/> The price of entry "
             "is now tens of billions of dollars a year. <bookmark mark='c'/> And the reward, as the last chapter showed, is a "
             "pool big enough to keep its computers busy. Few companies can pay that price, which is why the business has so "
             "few giants.",
             base=[head("The spending is the barrier"), tag], steps=list(g))
