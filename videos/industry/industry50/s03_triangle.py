from __future__ import annotations

from videos.industry.industry50.common import *  # noqa: F403


class Triangle(VoiceoverScene):
    def construct(self):
        card(self, 2, "The triangle: patient, provider, payer", "Who decides, who receives and who pays?",
             "Chapter two. The triangle: the patient, the hospital and the payer, and why none of them sees the whole price.",
             lit=("unit", "dollar"))
        self.picture()
        self.split()
        self.history()
        self.lesson()

    def picture(self):
        pat = VGroup(draw.person(1.1, color=PATIENT), tx("the patient: receives care", 15, PATIENT, bold=True)).arrange(DOWN, buff=0.08).move_to([-4.2, -1.3, 0])
        hos = VGroup(draw.hospital(2.0), tx("the provider: decides what is done", 15, HOSP, bold=True)).arrange(DOWN, buff=0.08).move_to([4.2, -1.3, 0])
        pay = VGroup(draw.bank_building(1.6, color=PAYER, sign="PAYER"), tx("the payer: pays the bill", 15, PAYER, bold=True)).arrange(DOWN, buff=0.08).move_to([0, 1.7, 0])
        a1 = Arrow(pat.get_top(), pay.get_left() + DOWN * 0.3, buff=0.2, color=PAYER, stroke_width=3)
        l1 = tx("premiums and taxes", 13, PAYER).next_to(a1.get_center(), LEFT, buff=0.15)
        a2 = Arrow(pay.get_right() + DOWN * 0.3, hos.get_top(), buff=0.2, color=PAYER, stroke_width=3)
        l2 = tx("payment at a negotiated or set price", 13, PAYER).next_to(a2.get_center(), RIGHT, buff=0.15)
        a3 = Arrow(hos.get_left(), pat.get_right(), buff=0.3, color=PATIENT, stroke_width=3)
        l3 = tx("care, and a small share of the bill", 13, PATIENT).next_to(a3, DOWN, buff=0.08)
        tag = estimate_tag("this series' explanation", size=12)
        beat(self,
             "<bookmark mark='a'/> In most markets the buyer chooses, receives and pays. In health care those three come apart. The "
             "patient receives the care. <bookmark mark='b'/> The doctor and the hospital decide what care is given. "
             "<bookmark mark='c'/> And a payer, an insurer or the government, pays for it out of premiums and taxes. "
             "<bookmark mark='d'/> The patient hands over only a small share at the bedside, and sees almost none of the price.",
             base=[tag], steps=[pat, hos, VGroup(pay, a1, l1, a2, l2), VGroup(a3, l3)])

    def split(self):
        T = R["triangle"]
        y = T["y2024"]
        items = [("private health insurance", y["hosp_private"], PRIVATE, bn(y["hosp_private"], 0)),
                 ("Medicare", y["hosp_medicare"], MEDICARE, bn(y["hosp_medicare"], 0)),
                 ("Medicaid", y["hosp_medicaid"], MEDICAID, bn(y["hosp_medicaid"], 0)),
                 ("other public programmes", y["hosp_other_ins"], MARKET, bn(y["hosp_other_ins"], 0)),
                 ("other third parties", y["hosp_other_3p"], MARKET, bn(y["hosp_other_3p"], 0)),
                 ("patients themselves", y["hosp_oop"], OOP, bn(y["hosp_oop"], 0))]
        rows = hbars(items, max_value=600, x0=0.0, top=1.9, row=0.72, length=5.6, size=17, bar_h=0.42)
        hd = tx(f"Who paid America's {tn(T['total'] / 1000, 2)} of hospital care, 2024", 22, WHITE, bold=True).to_edge(UP, buff=0.5)
        src = source("CMS, National Health Expenditure Accounts, Table 7", size=12)
        beat(self,
             "<bookmark mark='a'/> Follow the money. Of everything spent on American hospitals in 2024, private insurance paid the "
             "largest share, about a third. <bookmark mark='b'/> Medicare paid more than a quarter, <bookmark mark='c'/> and Medicaid "
             "about a fifth. <bookmark mark='d'/> Other public programmes, for veterans and the military among them, "
             "<bookmark mark='e'/> and other third parties paid the rest, <bookmark mark='f'/> "
             "except for a sliver: what the patients paid themselves, the smallest bar of all.",
             base=[rows.axis, hd, src], steps=list(rows))

    def history(self):
        T = R["triangle"]["shares"]
        ser = {"private insurance": (T["hosp_private"], PRIVATE), "Medicare": (T["hosp_medicare"], MEDICARE),
               "Medicaid": (T["hosp_medicaid"], MEDICAID), "the patient": (T["hosp_oop"], OOP)}
        ch = line_chart(ser, x=(1970, 2024), y=(0, 40), xticks=[1970, 1980, 1990, 2000, 2010, 2020], yticks=[0, 10, 20, 30, 40],
                        xfmt=lambda v: f"{int(v)}", yfmt=lambda v: f"{v:.0f}%", ylabel="share of hospital spending", width=8.4, height=4.2,
                        center=(-1.2, -0.45), nudge={"Medicare": 0.1, "private insurance": 0.15})
        L, Lb = ch.lines, ch.labels
        src = source("CMS, National Health Expenditure Accounts, Table 7 (1970, 1980, 1990, then every year)", size=12)
        beat(self,
             "How did it get this way? <bookmark mark='a'/> Over fifty years, private insurance has paid about a third all along. "
             "<bookmark mark='b'/> Medicare, created in 1965, grew from a fifth of the bill to more than a quarter. "
             "<bookmark mark='c'/> Medicaid doubled its share. <bookmark mark='d'/> And the patient's own "
             "share, nearly a tenth in 1970, shrank to a sliver.",
             base=[ch.frame, src], steps=[VGroup(L[k], Lb[k]) for k in ser])

    def lesson(self):
        lines = [("the patient receives, the provider decides, the payer pays", PATIENT),
                 ("private insurers pay about a third of hospital spending", PRIVATE),
                 ("Medicare and Medicaid together pay almost half", MEDICARE),
                 ("patients pay under three cents of each hospital dollar", OOP)]
        g = VGroup(*[tx(t, 20, c, bold=True) for t, c in lines]).arrange(DOWN, aligned_edge=LEFT, buff=0.42).move_to([0, -0.1, 0])
        tag = estimate_tag("this series' reading", size=12)
        beat(self,
             "Hold on to the triangle; every chapter after this one hangs on it. <bookmark mark='a'/> The patient receives, the "
             "provider decides, the payer pays. <bookmark mark='b'/> Private insurers pay about a third of hospital spending; "
             "<bookmark mark='c'/> Medicare and Medicaid together almost half. <bookmark mark='d'/> And the patient pays under three "
             "cents of each hospital dollar, which is why the price barely matters at the bedside.",
             base=[head("The triangle: patient, provider, payer"), tag], steps=list(g))
