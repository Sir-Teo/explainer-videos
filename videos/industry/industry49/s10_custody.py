from __future__ import annotations

from videos.industry.industry49.common import *  # noqa: F403


class Custody(VoiceoverScene):
    def construct(self):
        card(self, 8, "Custody, and why the moats hold", "Who holds the world's securities, and why do these businesses last?",
             "Chapter eight. Custody, the quietest toll of all, and why every business in this part is so hard to dislodge.",
             lit=("dollar", "moat"))
        self.what()
        self.size()
        self.fee()
        self.growth()
        self.moats()
        self.lesson()

    def what(self):
        b = VGroup(draw.bank_building(2.0, color=CUSTODY, sign="CUSTODIAN"), tx("the custodian", 16, CUSTODY, bold=True)).arrange(DOWN, buff=0.08).move_to([-4.0, 0.3, 0])
        lines = VGroup(tx("keeps the record of who owns which securities", 18, CUSTODY, bold=True),
                       tx("settles every purchase and sale", 18, EXCH, bold=True),
                       tx("collects dividends and interest, handles votes", 18, IN, bold=True),
                       tx("prices a fund's holdings each day, keeps its books", 18, DATA, bold=True)
                       ).arrange(DOWN, aligned_edge=LEFT, buff=0.36).move_to([2.2, 0.3, 0])
        tag = estimate_tag("this series' explanation", size=12)
        beat(self,
             "<bookmark mark='a'/> When a pension fund or a mutual fund buys shares, someone has to hold them. That is a custodian. "
             "<bookmark mark='b'/> It keeps the record of who owns what, <bookmark mark='c'/> settles every trade, <bookmark mark='d'/> "
             "collects the dividends and interest, <bookmark mark='e'/> and for many funds prices the holdings every day and keeps "
             "the books.",
             base=[tag], steps=[b] + list(lines))

    def size(self):
        Cu = R["custody"]
        items = [("BNY", Cu["bk"], CUSTODY, tn(Cu["bk"], 1)), ("State Street", Cu["stt"], CUSTODY, tn(Cu["stt"], 1))]
        rows = hbars(items, max_value=65, x0=-0.6, top=1.0, row=1.2, length=5.8, size=19, bar_h=0.62)
        hd = tx("Assets under custody and/or administration, end of 2025", 22, WHITE, bold=True).to_edge(UP, buff=0.7)
        note = tx("'BNY has been in business since 1784'", 17, GREY_A).to_edge(DOWN, buff=1.2)
        src = source("BNY and State Street, Forms 10-K for 2025", size=12)
        get("bk49.auca")
        beat(self,
             f"<bookmark mark='a'/> Two of the largest custodians, BNY and State Street, held or administered {Cu['bk']:.1f} trillion "
             f"dollars <bookmark mark='b'/> and {Cu['stt']:.1f} trillion at the end of 2025. <bookmark mark='c'/> BNY says it has been "
             "in business since 1784.",
             base=[rows.axis, hd, src], steps=list(rows) + [note])

    def fee(self):
        Cu = R["custody"]
        eq = VGroup(tx(f"{bn(Cu['stt_fees'], 2)} of servicing fees", 24, STOCK, bold=True), tx("/", 24, GREY_B),
                    tx(f"{tn(Cu['stt'], 1)} held", 24, CUSTODY, bold=True)).arrange(RIGHT, buff=0.3).move_to([0, 2.3, 0])
        res = tx(f"= about {Cu['bps'] / 100:.3f}% a year: ${Cu['per_million']:.0f} on every $1 million", 26, IN, bold=True).move_to([0, 1.4, 0])
        sv = sliver(1_000_000, Cu["per_million"], "$1 million held at State Street", f"${Cu['per_million']:.0f} a year in fees",
                    color=IN, width=10.5).move_to([0, -0.9, 0])
        note = tx("rough: some of the assets are administered rather than held, and fees vary by client", 16, GREY_A).to_edge(DOWN, buff=0.85)
        src = source("State Street, Form 10-K for 2025; this series' arithmetic", size=12)
        beat(self,
             f"<bookmark mark='a'/> And the fee? State Street earned {Cu['stt_fees']:.1f} billion dollars of servicing fees in 2025 on "
             f"the {Cu['stt']:.0f} trillion. <bookmark mark='b'/> That is about one hundredth of one per cent a year: roughly "
             f"{Cu['per_million']:.0f} dollars on every million. <bookmark mark='c'/> A rough ratio, but the point stands: the "
             "smallest toll in this film, on the largest pile.",
             base=[src, sv.whole], steps=[eq, [res, sv.part, sv.zoomed], note])

    def growth(self):
        fees = {2023: get("st49.fees23"), 2024: get("st49.fees24"), 2025: get("st49.fees")}
        bars = vbars([(str(y), v, CUSTODY, bn(v, 2)) for y, v in fees.items()], base_y=-2.2, height=3.6, width=1.8, gap=1.6, max_value=6, size=17)
        hd = tx("State Street's servicing fees", 22, WHITE, bold=True).to_edge(UP, buff=0.6)
        note = tx("its assets under custody and administration rose 16% in 2025, mostly with markets", 16, STOCK, bold=True).to_edge(DOWN, buff=0.6)
        src = source("State Street, Form 10-K for 2025", size=12)
        beat(self,
             f"<bookmark mark='a'/> The custodian's toll moves with markets. State Street's servicing fees were {fees[2023]:.2f} billion "
             f"dollars in 2023, <bookmark mark='b'/> {fees[2024]:.2f} billion in 2024 <bookmark mark='c'/> and {fees[2025]:.2f} billion "
             "in 2025, a year in which the assets it holds rose sixteen per cent, mostly because prices rose. Like an index fee, it "
             "grows when the market does, though competition keeps the rate itself thin.",
             base=[hd, src], steps=list(bars[:2]) + [VGroup(bars[2], note)])

    def moats(self):
        hdr = ["", "everyone uses it", "costly to leave", "rules name it"]
        rows = [hdr,
                ["exchanges", "liquidity", "", ""],
                ["clearing", "netting", "positions", "required clearing"],
                ["market data", "", "workflows", ""],
                ["indexes", "benchmarks", "fund names", ""],
                ["ratings", "", "", "investment grade"],
                ["scores", "", "models", "lending rules"],
                ["custody", "", "systems", ""]]
        cl = [[None] * 4] + [[STOCK, IN, DATA, RATE] for _ in rows[1:]]
        t = table(rows, col_x=[-6.0, -2.9, 0.2, 3.3], top=2.2, row_h=0.55, size=17, colors=cl)
        tag = estimate_tag("this series' reading", size=12)
        beat(self,
             "Why do these businesses last? By this series' reading, three reasons, in different mixtures. <bookmark mark='a'/> "
             "Everyone uses it: liquidity at an exchange, netting at a clearing house, a benchmark everyone is judged against. "
             "<bookmark mark='b'/> It is costly to leave: workflows, models, fund names and systems built around it, the Run it feed. "
             "<bookmark mark='c'/> And rules name it: investment grade in regulation, scores in lending rules, trades that must be "
             "cleared. Each toll collector in this part has at least one; the best have all three.",
             base=[t[0]], steps=[t[1:4], t[4:6], t[6:]])

    def lesson(self):
        lines = [("custodians hold tens of trillions for a hundredth of a per cent", CUSTODY),
                 ("tolls are tiny per dollar, on vast flows", STOCK),
                 ("moats: everyone uses it, it is costly to leave, rules name it", IN),
                 ("the best toll collectors have all three", DATA)]
        g = VGroup(*[tx(t, 20, c, bold=True) for t, c in lines]).arrange(DOWN, aligned_edge=LEFT, buff=0.42).move_to([0, -0.1, 0])
        tag = estimate_tag("this series' reading", size=12)
        beat(self,
             "So: <bookmark mark='a'/> custodians hold tens of trillions of dollars for about a hundredth of a per cent. "
             "<bookmark mark='b'/> Every toll is tiny per dollar, on vast flows. <bookmark mark='c'/> The moats are three: everyone "
             "uses it, it is costly to leave, and rules name it. <bookmark mark='d'/> The best toll collectors have all three.",
             base=[head("Custody, and why the moats hold"), tag], steps=list(g))
