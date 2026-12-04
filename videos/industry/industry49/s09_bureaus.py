from __future__ import annotations

from videos.industry.industry49.common import *  # noqa: F403


class Bureaus(VoiceoverScene):
    def construct(self):
        card(self, 7, "Credit bureaus and scores", "Who sells your credit history, and to whom?",
             "Chapter seven. Credit bureaus and scores: data that lenders hand over, sold back to them.", lit=("make", "moat", "dollar"))
        self.loop()
        self.revenue()
        self.fico()
        self.consumers()
        self.margins()
        self.lesson()

    def loop(self):
        lend = VGroup(draw.bank_building(1.4, color=EXCH, sign="LENDER"), tx("lenders", 15, EXCH, bold=True)).arrange(DOWN, buff=0.08).move_to([-4.4, 0.4, 0])
        bur = VGroup(draw.server_rack(1.5, lit=0.8), tx("the bureau: Equifax, Experian, TransUnion", 15, BUREAU, bold=True)).arrange(DOWN, buff=0.08).move_to([0.0, 0.4, 0])
        fic = VGroup(tx("FICO", 30, STOCK, bold=True), tx("the score's formula", 14, GREY_A)).arrange(DOWN, buff=0.06).move_to([4.2, 0.4, 0])
        a1 = Arrow(lend.get_right() + UP * 0.3, bur.get_left() + UP * 0.3, buff=0.2, color=EXCH, stroke_width=3)
        l1 = tx("every month: who borrowed, who paid", 13, EXCH).next_to(a1, UP, buff=0.05)
        a2 = Arrow(bur.get_left() + DOWN * 0.3, lend.get_right() + DOWN * 0.3, buff=0.2, color=BUREAU, stroke_width=3)
        l2 = tx("a report and a score, for a fee", 13, BUREAU).next_to(a2, DOWN, buff=0.05)
        a3 = Arrow(fic.get_left(), bur.get_right(), buff=0.2, color=STOCK, stroke_width=3)
        l3 = tx("a royalty on each score", 13, STOCK).next_to(a3, UP, buff=0.05)
        q = tx("the law calls the lenders 'data furnishers' (Equifax, Form 10-K for 2025)", 15, GREY_A).to_edge(DOWN, buff=1.0)
        get("ef49.fcra")
        tag = estimate_tag("this series' explanation", size=12)
        beat(self,
             "<bookmark mark='a'/> Every month, lenders send the credit bureaus a record of who borrowed and who paid. "
             "<bookmark mark='b'/> The bureaus gather it into credit files. <bookmark mark='c'/> When you apply for a loan, the "
             "lender buys your file back, with a score. <bookmark mark='d'/> A widely used score's formula belongs to another "
             "company, FICO, which takes a royalty each time a bureau sells it. The lenders supply the data and then pay to read it.",
             base=[tag], steps=[VGroup(lend, a1, l1), bur, VGroup(a2, l2), VGroup(fic, a3, l3, q)])

    def revenue(self):
        B = R["bureaus"]
        items = [("Equifax", B["efx"], BUREAU, bn(B["efx"], 2)), ("TransUnion", B["tru"], BUREAU, bn(B["tru"], 2)),
                 ("FICO (year to September 2026)", B["fico"], STOCK, bn(B["fico"], 2))]
        rows = hbars(items, max_value=7, x0=0.6, top=1.2, row=1.0, length=5.0, size=17, bar_h=0.55)
        hd = tx("Revenue, latest fiscal year", 22, WHITE, bold=True).to_edge(UP, buff=0.7)
        note = tx("Experian, the third bureau, reports in London and is not in these American filings", 15, GREY_A).to_edge(DOWN, buff=1.1)
        src = source("Equifax and TransUnion, Forms 10-K for 2025; FICO, Form 10-K for fiscal 2026", size=12)
        beat(self,
             f"<bookmark mark='a'/> Equifax took in {B['efx']:.1f} billion dollars in 2025, <bookmark mark='b'/> TransUnion "
             f"{B['tru']:.1f} billion, <bookmark mark='c'/> and FICO, which makes the scores, {B['fico']:.1f} billion in its year to "
             "September 2026. Experian, the third bureau, reports in London.",
             base=[rows.axis, hd, src], steps=list(rows) + [note])

    def fico(self):
        B = R["bureaus"]
        b2b = B["b2b"]
        bars = vbars([(f"fiscal {y}", v, STOCK, bn(v, 2)) for y, v in b2b.items()], base_y=-2.2, height=3.6, width=1.7, gap=1.3, max_value=1.6, size=17)
        hd = tx("FICO's scores sold to lenders", 22, WHITE, bold=True).to_edge(UP, buff=0.6)
        q = tx("up on 'both a higher unit price and an increase in volume of mortgage origination scores'", 16, GREY_A).to_edge(DOWN, buff=0.6)
        src = source("FICO, Form 10-K for fiscal 2026", size=12)
        beat(self,
             f"<bookmark mark='a'/> In fiscal 2024 FICO earned about {b2b[2024]:.1f} billion dollars from scores sold to lenders. "
             f"<bookmark mark='b'/> The next year, more. <bookmark mark='c'/> And in 2026, {b2b[2026]:.1f} billion: double in two "
             "years. FICO's own explanation is a higher price per score, and more mortgage scores. It is the Run it feed again: a "
             "score that lenders, rules and mortgage buyers all name is very hard to switch away from, so its owner can keep "
             "raising the price.",
             base=[hd, src], steps=list(bars[:2]) + [VGroup(bars[2], q)])

    def consumers(self):
        b2c = {2024: get("fc49.b2c24"), 2025: get("fc49.b2c25"), 2026: get("fc49.b2c")}
        items = [(f"fiscal {y}", 1000 * v, BUREAU, mn(1000 * v)) for y, v in b2c.items()]
        rows = hbars(items, max_value=260, x0=-0.4, top=1.2, row=1.0, length=5.2, size=18, bar_h=0.55)
        hd = tx("FICO's scores sold to consumers, through the bureaus", 22, WHITE, bold=True).to_edge(UP, buff=0.7)
        note = tx("'royalties derived from scores sold indirectly to consumers through credit reporting agencies'", 15, GREY_A).to_edge(DOWN, buff=1.2)
        src = source("FICO, Form 10-K for fiscal 2026", size=12)
        beat(self,
             "<bookmark mark='a'/> And the borrowers pay too. People who buy their own score, usually through a bureau's website, "
             f"earned FICO about {b2c[2024] * 1000:.0f} million dollars in fiscal 2024, <bookmark mark='b'/> a little more the next "
             f"year <bookmark mark='c'/> and {b2c[2026] * 1000:.0f} million in 2026. The score is sold to both sides of every loan.",
             base=[rows.axis, hd, src], steps=list(rows[:2]) + [VGroup(rows[2], note)])

    def margins(self):
        B = R["bureaus"]
        ser = {"FICO": (B["fico_margin"], STOCK), "Equifax": (B["efx_margin"], BUREAU)}
        ch = line_chart(ser, x=(2019, 2026), y=(-10, 60), xticks=[2019, 2020, 2021, 2022, 2023, 2024, 2025, 2026], yticks=[0, 20, 40, 60],
                        xfmt=lambda v: f"{int(v)}", yfmt=lambda v: f"{v:.0f}%", ylabel="operating income over revenue", width=8.2, height=4.0,
                        center=(-1.4, -0.4))
        L, Lb = ch.lines, ch.labels
        zero = DashedLine(ch.ax.c2p(2019, 0), ch.ax.c2p(2026, 0), color=GREY_B, stroke_width=1.2)
        note = tx(f"FICO's scores segment kept {B['seg_margin']:.0f}% of its revenue as operating income in fiscal 2026", 16, STOCK, bold=True).to_edge(DOWN, buff=0.6)
        src = source("SEC company facts (Forms 10-K; FICO's fiscal years end in September); FICO, Form 10-K for fiscal 2026", size=12)
        f_ = B["fico_margin"]
        e_ = B["efx_margin"]
        beat(self,
             f"<bookmark mark='a'/> The owner of the formula keeps far more than the keepers of the files. FICO's operating margin "
             f"rose from {f_[2019]:.0f} per cent in fiscal 2019 to {f_[max(f_)]:.0f} per cent in 2026, <bookmark mark='b'/> while "
             f"Equifax's has been around {e_[2025]:.0f} per cent, apart from a loss-making 2019. <bookmark mark='c'/> FICO's scores business on its own kept {B['seg_margin']:.0f} per cent.",
             base=[ch.frame, zero, src], steps=[VGroup(L["FICO"], Lb["FICO"]), VGroup(L["Equifax"], Lb["Equifax"]), note])

    def lesson(self):
        lines = [("lenders hand over their data, then pay to read it back", EXCH),
                 ("three bureaus hold the files; one formula sets the score", BUREAU),
                 ("FICO's score revenue from lenders doubled in two years", STOCK),
                 ("the formula written into the rules earns the most", IN)]
        g = VGroup(*[tx(t, 20, c, bold=True) for t, c in lines]).arrange(DOWN, aligned_edge=LEFT, buff=0.42).move_to([0, -0.1, 0])
        tag = estimate_tag("this series' reading", size=12)
        beat(self,
             "Who wins in credit scoring, then? <bookmark mark='a'/> Not the lenders, who hand over their data and then pay to read "
             "it back. <bookmark mark='b'/> Three bureaus hold the files, but one formula sets the score, <bookmark mark='c'/> and "
             "its owner doubled its revenue from lenders in two years. <bookmark mark='d'/> The formula written into the rules "
             "earns the most of all.",
             base=[head("Credit bureaus and scores"), tag], steps=list(g))
