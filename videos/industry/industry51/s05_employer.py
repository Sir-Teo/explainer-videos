from __future__ import annotations

from videos.industry.industry51.common import *  # noqa: F403


class Employer(VoiceoverScene):
    def construct(self):
        card(self, 4, "Networks, and the employer who pays", "What does an insurer sell to an employer that carries its own risk?",
             "Chapter four. Networks, and the employer who pays for most private coverage.", lit=("unit", "moat"))
        self.network()
        self.premium()
        self.selffund()
        self.who()
        self.lesson()

    def network(self):
        cardm = draw.member_card(2.6, color="#C79A2B", plan="YOUR PLAN").move_to([-4.2, 0.5, 0])
        hs = VGroup(*[VGroup(draw.hospital(1.2), tx(t, 16, c, bold=True)).arrange(RIGHT, buff=0.25)
                      for t, c in (("in network: $14,000 a stay", IN), ("in network: $19,000 a stay", PLAN), ("out of network: the list price", OUT))]
                    ).arrange(DOWN, aligned_edge=LEFT, buff=0.45).move_to([2.4, 0.3, 0])
        arrs = VGroup(*[Arrow(cardm.get_right(), h[0].get_left(), buff=0.15, color=c, stroke_width=3)
                        for h, c in zip(hs, (IN, PLAN, OUT))])
        tag = estimate_tag("this series' explanation; the prices are illustrative", size=12)
        beat(self,
             "<bookmark mark='a'/> What does an insurer actually sell? Part of it is a network: <bookmark mark='b'/> a list of doctors "
             "and hospitals it has negotiated prices with, the private prices of Part 50. <bookmark mark='c'/> Step outside the network "
             "and the plan pays little or nothing, and the hospital may bill you at list. The bigger an insurer in a city, in this "
             "series' reading, the lower the prices it can extract; the bigger a hospital system, the higher the prices it can demand.",
             base=[tag], steps=[cardm, VGroup(hs[0], hs[1], arrs[0], arrs[1]), VGroup(hs[2], arrs[2])])

    def premium(self):
        E = R["employer"]
        items = [("single coverage: the worker pays", E["wsingle"], PATIENT, usd(E["wsingle"])),
                 ("single coverage: the employer pays", E["single"] - E["wsingle"], EMPLOYER, usd(E["single"] - E["wsingle"])),
                 ("family coverage: the worker pays", E["wfamily"], PATIENT, usd(E["wfamily"])),
                 ("family coverage: the employer pays", E["family"] - E["wfamily"], EMPLOYER, usd(E["family"] - E["wfamily"]))]
        rows = hbars(items, max_value=22000, x0=0.6, top=1.6, row=0.8, length=5.2, size=16, bar_h=0.45)
        hd = tx(f"An employer plan, 2025: {usd(E['single'])} single, {usd(E['family'])} family, a year", 22, WHITE, bold=True).to_edge(UP, buff=0.5)
        src = source("KFF, 2025 Employer Health Benefits Survey", size=12)
        beat(self,
             f"<bookmark mark='a'/> Most Americans under sixty-five, {E['esi']:.0f} million in 2024, get their insurance through "
             f"work. In 2025 the average employer plan cost {E['single']:,} dollars a year for one person, <bookmark mark='b'/> of which "
             f"the worker paid {E['wsingle']:,} and the employer the rest. <bookmark mark='c'/> For a family, {E['family']:,} dollars, "
             f"the worker paying {E['wfamily']:,}, <bookmark mark='d'/> the employer {E['family'] - E['wfamily']:,}, money that "
             f"would otherwise, economists argue, be paid as wages. On top, the average single deductible was {E['deduct']:,} dollars.",
             base=[rows.axis, hd, src], steps=list(rows))

    def selffund(self):
        E = R["employer"]
        items = [("UnitedHealthcare: the employer carries the risk", E["fee"], EMPLOYER, f"{E['fee']:.1f}m people"),
                 ("UnitedHealthcare: the insurer carries the risk", E["risk"], PLAN, f"{E['risk']:.1f}m")]
        rows = hbars(items, max_value=25, x0=1.2, top=0.2, row=1.0, length=4.6, size=16, bar_h=0.55)
        c = stat_cards([(f"{E['self']}%", "of covered workers are in self-funded plans", EMPLOYER)], y=2.0, size=40, span=6)
        src = source("KFF, 2025 Employer Health Benefits Survey; UnitedHealth Group, Form 10-K for 2025", size=12)
        beat(self,
             f"<bookmark mark='a'/> And here is a surprise: {E['self']} per cent of covered workers are in plans their employer "
             "pays for directly, carrying the risk itself. The insurer is hired only to run the plan: its network, its claims, its "
             "drug list. <bookmark mark='b'/> UnitedHealthcare's commercial business shows it: "
             f"{E['fee']:.1f} million people in plans where the employer carries the risk, <bookmark mark='c'/> against "
             f"{E['risk']:.1f} million where the insurer does. Much of what we call health insurance is administration for a fee.",
             base=[rows.axis, src], steps=[c, rows[0], rows[1]])

    def who(self):
        g = VGroup(tx("who bears the risk of the claims?", 24, WHITE, bold=True),
                   tx("fully insured: the insurer; it earns the premium less the claims", 20, PLAN),
                   tx("self-funded: the employer; the insurer earns a fee per member, and often stop-loss cover above a limit", 20, EMPLOYER),
                   tx("either way, the insurer's network sets the prices the claims are paid at", 20, PATIENT)
                   ).arrange(DOWN, aligned_edge=LEFT, buff=0.4).move_to([0, 0.2, 0])
        for m in g:
            fit(m)
        tag = estimate_tag("this series' explanation", size=12)
        beat(self,
             "<bookmark mark='a'/> So ask who bears the risk. <bookmark mark='b'/> In a fully insured plan, the insurer does, and "
             "earns the premium less the claims. <bookmark mark='c'/> In a self-funded plan, the employer does; the insurer earns a fee "
             "per member, and often sells insurance against very large claims above a limit. <bookmark mark='d'/> Either way, the "
             "insurer's network sets the prices those claims are paid at.",
             base=[tag], steps=list(g))

    def lesson(self):
        lines = [("an insurer sells a network of negotiated prices", PATIENT),
                 ("employers pay most of the premium, out of what could be wages", EMPLOYER),
                 ("two-thirds of covered workers' employers carry the risk themselves", PLAN),
                 ("so the insurer is often an administrator, paid a fee", STOCK)]
        g = VGroup(*[tx(t, 20, c, bold=True) for t, c in lines]).arrange(DOWN, aligned_edge=LEFT, buff=0.42).move_to([0, -0.1, 0])
        tag = estimate_tag("this series' reading", size=12)
        beat(self,
             "So: <bookmark mark='a'/> an insurer sells a network of negotiated prices. <bookmark mark='b'/> Employers pay most of "
             "the premium, out of what could be wages. <bookmark mark='c'/> Two-thirds of covered workers have employers who carry the "
             "risk themselves, <bookmark mark='d'/> so the insurer is often an administrator, paid a fee.",
             base=[head("Networks, and the employer who pays"), tag], steps=list(g))
