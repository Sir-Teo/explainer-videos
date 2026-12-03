from __future__ import annotations

from videos.industry.industry46.common import *  # noqa: F403


class Arith(VoiceoverScene):
    def construct(self):
        card(self, 2, "The arithmetic: assets times a fee", "Where does an asset manager's revenue come from, and who does the growing?",
             "Chapter two. The arithmetic. An asset manager's revenue is one multiplication, and most of what moves it is out of "
             "the manager's hands.", lit=("unit", "dollar"))
        self.formula()
        self.blk()
        self.trow()
        self.fee()
        self.dollar()
        self.leverage()
        self.lesson()

    def formula(self):
        jar = draw.fund_jar(1.8, fill=0.8, color=ETF).move_to([-4.4, 0.3, 0])
        eq = VGroup(tx("revenue", 34, FEE, bold=True), tx("=", 34, WHITE), tx("assets", 34, ETF, bold=True), tx("x", 30, WHITE),
                    tx("fee", 34, FEE, bold=True)).arrange(RIGHT, buff=0.3).move_to([1.4, 1.0, 0])
        parts = VGroup(tx("assets = what the clients put in (flows)", 18, IN, bold=True),
                       tx("          + what the markets add (returns)", 18, MARKET, bold=True),
                       tx("fee = a share of the assets, a fraction of 1% a year", 18, FEE, bold=True)).arrange(DOWN, aligned_edge=LEFT, buff=0.18).move_to([1.4, -1.0, 0])
        tag = estimate_tag("this series' reading", size=12)
        beat(self,
             "<bookmark mark='a'/> A fund manager holds savings in a jar it does not own, and every year it opens a small tap "
             "at the bottom: the fee. <bookmark mark='b'/> So its revenue is the assets in the jar times the fee. "
             "<bookmark mark='c'/> The assets rise when clients put money in, which the industry calls flows, <bookmark mark='d'/> "
             "and when markets rise, which the manager does not control. <bookmark mark='e'/> The fee is a small share of the "
             "assets: for an active stock fund in America, a little over half a per cent a year on average; for an index fund, a "
             "few hundredths.",
             base=[jar, tag], steps=[eq[0], eq[1:], parts[0], parts[1], parts[2]])

    def blk(self):
        A = R["arith"]["blk"]
        steps = [("end of 2024", A["start"] / 1000, ETF, "total"), ("clients' money", A["flows"] / 1000, IN, "delta"),
                 ("markets", A["market"] / 1000, MARKET, "delta"), ("currencies", A["fx"] / 1000, GREY_B, "delta"),
                 ("acquisitions", A["acq"] / 1000, HEDGE, "delta"), ("realized", A["real"] / 1000, OUT, "delta"),
                 ("end of 2025", A["end"] / 1000, ETF, "total")]
        wf = waterfall(steps, lo=10.0, hi=14.5, width=11.4, height=3.8, base_y=-2.2, size=15, fmt=lambda v: f"${v:.2f}tn")
        hd = tx("BlackRock's assets under management, 2025", 22, WHITE, bold=True).to_edge(UP, buff=0.6)
        note = tx("the axis starts at $10tn", 12, GREY_B).to_edge(DOWN, buff=0.75).shift(LEFT * 4.6)
        src = source("BlackRock, Form 10-K for 2025 (component changes in AUM)", size=12)
        beat(self,
             f"<bookmark mark='a'/> Here is BlackRock's jar in 2025. It began the year at {A['start'] / 1000:.1f} trillion "
             f"dollars. <bookmark mark='b'/> Clients added {A['flows']:.0f} billion of new money. <bookmark mark='c'/> But the "
             "markets added more than twice as much, without anyone at BlackRock lifting a finger. Then three smaller "
             "things: <bookmark mark='d'/> a weaker dollar made its foreign assets worth more in dollars, <bookmark mark='e'/> "
             "it bought other firms, <bookmark mark='f'/> and some money was handed back to the investors in its private funds. "
             f"<bookmark mark='g'/> It ended at {A['end'] / 1000:.1f} trillion. Six dollars in every ten of the growth were the "
             "market's: in a good year, a fund manager's revenue rises whether or not anyone chose it.",
             base=[hd, note, src], steps=list(wf))

    def trow(self):
        A = R["arith"]["trow"]
        steps = [("end of 2024", A["start"], ACTIVE, "total"), ("clients' money", A["flows"], OUT, "delta"),
                 ("markets", A["market"], MARKET, "delta"), ("other", A["other"], GREY_B, "delta"), ("end of 2025", A["end"], ACTIVE, "total")]
        wf = waterfall(steps, lo=1400, hi=1850, width=9.6, height=3.8, base_y=-2.2, size=16, fmt=lambda v: f"${v:,.0f}bn")
        hd = tx("T. Rowe Price's assets under management, 2025", 22, WHITE, bold=True).to_edge(UP, buff=0.6)
        note = tx("the axis starts at $1,400bn", 12, GREY_B).to_edge(DOWN, buff=0.75).shift(LEFT * 4.6)
        src = source("T. Rowe Price Group, Form 10-K for 2025", size=12)
        beat(self,
             "Now an active manager. T. Rowe Price, of Baltimore, has picked stocks since 1937. <bookmark mark='a'/> It began "
             f"2025 with {A['start']:,.0f} billion dollars. <bookmark mark='b'/> Its clients took out {-A['flows']:.0f} billion, "
             "net. <bookmark mark='c'/> The markets put back nearly four times as much. <bookmark mark='d'/> <bookmark mark='e'/> "
             f"It ended the year up {100 * (A['end'] / A['start'] - 1):.0f} per cent, while losing customers. This is the Run "
             "it's keeper, in real life: a firm can shrink in customers and still grow in dollars, for as long as the market "
             "keeps rising.",
             base=[hd, note, src], steps=list(wf))

    def fee(self):
        A = R["arith"]["trow"]
        avg = (A["start"] + A["end"]) / 2
        eq = VGroup(tx(f"${avg:,.0f}bn", 34, ACTIVE, bold=True), tx("x", 28, WHITE), tx(f"{A['fee']:.1f} basis points", 34, FEE, bold=True),
                    tx("=", 30, WHITE), tx(bn(A["fee_rev"], 2), 34, FEE, bold=True)).arrange(RIGHT, buff=0.25).move_to([0, 1.6, 0])
        cap = tx("average assets in 2025 x its average fee (excluding performance fees) = the fees it earned", 15, GREY_A).next_to(eq, DOWN, buff=0.2)
        c = stat_cards([(bn(A["rev"], 2), "net revenues, all sources", FEE), (bn(A["opex"], 2), "operating expenses", OUT),
                        (bn(A["opinc"], 2), f"operating income: {100 * A['opinc'] / A['rev']:.0f}%", IN),
                        (f"{A['staff']:,}", "associates", GREY_A)], y=-1.3, size=32, span=12.6)
        src = source("T. Rowe Price Group, Form 10-K for 2025; this series' multiplication", size=12)
        beat(self,
             f"<bookmark mark='a'/> The multiplication, for T. Rowe: about {avg / 1000:.1f} trillion dollars of average assets, "
             f"times an average fee of {A['fee']:.0f} basis points, a basis point being a hundredth of a per cent, gives "
             f"{A['fee_rev']:.1f} billion dollars of fees. <bookmark mark='b'/> Add some other income, <bookmark mark='c'/> take "
             f"away the costs, <bookmark mark='d'/> and {100 * A['opinc'] / A['rev']:.0f} cents of each revenue dollar were left "
             "as operating income. <bookmark mark='e'/> And look how few people it takes: fewer than eight thousand, so each "
             "brought in nearly a million dollars of revenue. A business that multiplies a small fee by a trillion dollars "
             "needs people to choose the investments, not people in proportion to the money.",
             base=[src], steps=[eq, cap] + list(c))

    def dollar(self):
        items = [("people", get("bk46.comp"), ACTIVE), ("distribution", get("bk46.distcost"), WEALTH),
                 ("fund costs", get("bk46.fundexp") + 0.233, ETF), ("offices and systems", get("bk46.ga"), MARKET),
                 ("deal costs", get("bk46.expense") - get("bk46.comp") - get("bk46.distcost") - get("bk46.fundexp") - 0.233 - get("bk46.ga"), HEDGE),
                 ("operating profit", get("bk46.opinc"), IN)]
        tot = get("bk46.rev")
        bar = viz.bar_split([(f"{n}", v, c) for n, v, c in items], total=tot, width=12.4, height=0.9).move_to([0, 0.6, 0])
        labs = VGroup()
        x = -6.2
        for i, (n, v, c) in enumerate(items):
            w = 12.4 * v / tot
            t = VGroup(tx(n, 15, c, bold=True), tx(f"{100 * v / tot:.0f}c", 17, c, bold=True)).arrange(DOWN, buff=0.05)
            t.move_to([x + w / 2, -0.55 if i % 2 == 0 else -1.45, 0])
            labs.add(t)
            x += w
        hd = tx("Where BlackRock's revenue dollar went, 2025", 22, WHITE, bold=True).to_edge(UP, buff=0.7)
        note = tx("'deal costs': amortization and impairment of acquired intangibles, contingent consideration, restructuring", 13,
                  GREY_B).to_edge(DOWN, buff=1.0)
        src = source("BlackRock, Form 10-K for 2025 (consolidated statement of income)", size=12)
        beat(self,
             f"<bookmark mark='a'/> And where does a dollar of fees go? Take BlackRock's {get('bk46.rev'):.1f} billion dollars "
             f"of 2025 revenue. <bookmark mark='b'/> {100 * get('bk46.comp') / tot:.0f} cents went to its people, the largest cost "
             "by far: in this industry the product is judgement, and judgement is paid in salaries and bonuses. Then "
             "distribution, the payments to the platforms and advisers who sell its funds; the direct costs of running the "
             "funds; offices and systems; and the accounting costs of the firms it bought. <bookmark mark='c'/> "
             f"{100 * get('bk46.opinc') / tot:.0f} cents were left as operating profit.",
             base=[hd, src], steps=[bar, labs, note])

    def leverage(self):
        A = R["arith"]["crash"]
        items = [("assets", 100 * (A["aum22"] / A["aum21"] - 1), ACTIVE, f"{100 * (A['aum22'] / A['aum21'] - 1):.0f}%"),
                 ("revenue", 100 * (A["rev22"] / A["rev21"] - 1), FEE, f"{100 * (A['rev22'] / A['rev21'] - 1):.0f}%"),
                 ("operating income", 100 * (A["op22"] / A["op21"] - 1), OUT, f"{100 * (A['op22'] / A['op21'] - 1):.0f}%")]
        rows = hbars(items, max_value=40, x0=3.0, top=1.2, row=0.95, length=5.0, size=19, bar_h=0.5)
        hd = tx("T. Rowe Price in the market fall of 2022, against 2021", 22, WHITE, bold=True).to_edge(UP, buff=0.7)
        note = tx(f"markets took ${-A['market']:.0f}bn; clients took ${-A['flows']:.0f}bn", 17, GREY_A).to_edge(DOWN, buff=1.0)
        src = source("T. Rowe Price Group, Forms 10-K for 2022 (assets) and SEC company facts (revenue, operating income)", size=12)
        beat(self,
             "The multiplication also works in reverse. <bookmark mark='a'/> In 2022 stocks and bonds fell together, and T. "
             "Rowe's assets fell by a quarter. <bookmark mark='b'/> Revenue fell less, because fees are charged through the year "
             "on assets that fell gradually. <bookmark mark='c'/> Operating income fell by more than a third: the people, the "
             "offices and the systems cost the same in a bad year. That is operating leverage, the way fixed costs magnify "
             "every change in revenue, and it runs both ways.",
             base=[rows.axis, hd, src, note], steps=list(rows))

    def lesson(self):
        lines = [("revenue is assets times a fee, a fraction of 1% a year", FEE),
                 ("markets, not clients, do most of the growing", MARKET),
                 ("the largest cost is people; the profit is what is left", ACTIVE),
                 ("costs are fixed, so profits swing more than markets", OUT)]
        g = VGroup(*[tx(t, 20, c, bold=True) for t, c in lines]).arrange(DOWN, aligned_edge=LEFT, buff=0.42).move_to([0, -0.1, 0])
        tag = estimate_tag("this series' reading", size=12)
        beat(self,
             "Four rules to carry through the rest of the film. <bookmark mark='a'/> Revenue is assets times a fee, a fraction "
             "of one per cent a year. <bookmark mark='b'/> "
             "Markets, not clients, do most of the growing. <bookmark mark='c'/> The largest cost is people, and the profit is "
             "what is left. <bookmark mark='d'/> And because the costs are fixed, the profits swing harder than the markets do.",
             base=[head("The arithmetic: assets times a fee"), tag], steps=list(g))
