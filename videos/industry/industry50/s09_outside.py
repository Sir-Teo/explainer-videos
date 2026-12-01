from __future__ import annotations

from videos.industry.industry50.common import *  # noqa: F403


class Outside(VoiceoverScene):
    def construct(self):
        card(self, 7, "Doctors, and care outside the hospital", "Where else does the health dollar go, and who is buying the doctors?",
             "Chapter seven. Doctors, and the care that has moved out of the hospital.", lit=("make", "change"))
        self.types()
        self.doctors()
        self.surgery()
        self.dialysis()
        self.lesson()

    def types(self):
        T = R["outside"]["types"]
        names = {"hospital": ("hospital care", HOSP), "physician": ("doctors and clinics", PATIENT), "drugs": ("prescription drugs", PRIVATE),
                 "nursing": ("nursing homes", MEDICAID), "home": ("care at home", IN), "dental": ("dentists", MARKET)}
        items = [(names[k][0], v, names[k][1], bn(v, 0)) for k, v in sorted(T.items(), key=lambda kv: -kv[1])]
        rows = hbars(items, max_value=1800, x0=-0.4, top=1.9, row=0.72, length=6.0, size=17, bar_h=0.42)
        hd = tx("America's health spending by kind of care, 2024", 22, WHITE, bold=True).to_edge(UP, buff=0.5)
        src = source("CMS, National Health Expenditure Accounts, Table 2", size=12)
        beat(self,
             f"<bookmark mark='a'/> Hospitals are the largest piece of American health spending, {T['hospital'] / 1000:.2f} trillion "
             f"dollars in 2024. <bookmark mark='b'/> Doctors and clinics come next, {T['physician'] / 1000:.2f} trillion. "
             f"<bookmark mark='c'/> Then prescription drugs, {T['drugs']:.0f} billion, which Part 51 follows, <bookmark mark='d'/> "
             "nursing homes, <bookmark mark='e'/> care at home <bookmark mark='f'/> and dentists.",
             base=[rows.axis, hd, src], steps=list(rows))

    def doctors(self):
        st = draw.stethoscope(1.8).move_to([-4.4, 0.4, 0])
        lines = VGroup(tx("doctors are paid by the service: a fee schedule for each visit and procedure", 17, PATIENT, bold=True),
                       tx("Medicare's fee schedule sets the pattern; insurers pay a multiple of it", 17, MEDICARE, bold=True),
                       tx("more and more doctors work for hospitals, insurers or investors", 17, PRIVATE, bold=True),
                       tx("training places, set largely by Medicare's funding, limit how many there are", 17, OUT, bold=True)
                       ).arrange(DOWN, aligned_edge=LEFT, buff=0.34).move_to([1.6, 0.3, 0])
        for l_ in lines:
            if l_.width > 8.8:
                l_.scale_to_fit_width(8.8)
        tag = estimate_tag("this series' reading; no figures shown", size=12)
        beat(self,
             "<bookmark mark='a'/> Doctors are mostly paid by the service: a fee for each visit and procedure, from a schedule. "
             "<bookmark mark='b'/> Medicare's fee schedule sets the pattern, and private insurers usually pay some multiple of it. "
             "<bookmark mark='c'/> More and more doctors no longer own their practices but work for hospitals, insurers or investors, "
             "which changes who decides where patients are sent. <bookmark mark='d'/> And the number of doctors is limited by the "
             "number of training places, which Medicare largely funds. These are this series' reading; Part 51 follows the insurers.",
             base=[st, tag], steps=list(lines))

    def surgery(self):
        O = R["outside"]
        items = [("Tenet's surgery centres (USPI), 2024", get("tn50.amb24"), IN, bn(get("tn50.amb24"), 2)), ("2025", O["tn_amb"], IN, bn(O["tn_amb"], 2))]
        rows = hbars(items, max_value=6, x0=0.6, top=1.0, row=1.1, length=5.0, size=18, bar_h=0.6)
        hd = tx("Surgery that no longer needs a hospital bed", 22, WHITE, bold=True).to_edge(UP, buff=0.7)
        note = tx(f"{O['tn_cases']:,} cases in 2025, most of them done in a day", 18, STOCK, bold=True).to_edge(DOWN, buff=1.2)
        src = source("Tenet Healthcare, Form 10-K for 2025", size=12)
        beat(self,
             "<bookmark mark='a'/> Much surgery has left the hospital for centres where patients go home the same day. Tenet's "
             f"surgery centre business, USPI, took in {get('tn50.amb24'):.1f} billion dollars in 2024 <bookmark mark='b'/> and "
             f"{O['tn_amb']:.1f} billion in 2025. <bookmark mark='c'/> It handled {O['tn_cases']:,} cases. By this series' reading, "
             "this is where the profitable, predictable operations go, leaving hospitals with the emergencies and the very sick.",
             base=[rows.axis, hd, src], steps=list(rows) + [note])

    def dialysis(self):
        O = R["outside"]
        c = stat_cards([(f"{O['dv_patients']:,}", "Americans dialysed by DaVita", PATIENT), (f"{O['dv_tx']:.1f}m", "treatments in 2025", IN),
                        (f"${O['dv_per']:.0f}", "revenue per treatment", STOCK)], y=0.5, size=40, span=12.4)
        iv = draw.iv_drip(1.6).move_to([5.6, -1.9, 0])
        src = source("DaVita, Form 10-K for 2025", size=12)
        beat(self,
             f"<bookmark mark='a'/> Dialysis is another. DaVita alone treated about {O['dv_patients']:,} Americans with failing "
             f"kidneys, <bookmark mark='b'/> three times a week, {O['dv_tx']:.1f} million treatments in 2025, <bookmark mark='c'/> at "
             f"about {O['dv_per']:.0f} dollars each on average. A chain of clinics, not a hospital, and paid, like the hospitals, "
             "mostly by Medicare at a set price and a little by private insurers at a much higher one.",
             base=[src, iv], steps=list(c))

    def lesson(self):
        lines = [("hospitals are the largest piece, doctors the second", HOSP),
                 ("doctors are paid by the service, from a fee schedule", PATIENT),
                 ("routine surgery and dialysis moved to clinics and chains", IN),
                 ("hospitals keep the emergencies and the very sick", OUT)]
        g = VGroup(*[tx(t, 20, c, bold=True) for t, c in lines]).arrange(DOWN, aligned_edge=LEFT, buff=0.42).move_to([0, -0.1, 0])
        tag = estimate_tag("this series' reading", size=12)
        beat(self,
             "So: <bookmark mark='a'/> hospitals are the largest piece of health spending and doctors the second. <bookmark mark='b'/> "
             "Doctors are paid by the service, from a fee schedule. <bookmark mark='c'/> Routine surgery and dialysis have moved to "
             "clinics and chains, <bookmark mark='d'/> and the hospitals keep the emergencies and the very sick.",
             base=[head("Doctors, and care outside the hospital"), tag], steps=list(g))
