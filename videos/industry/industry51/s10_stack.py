from __future__ import annotations

from videos.industry.industry51.common import *  # noqa: F403


class Stack(VoiceoverScene):
    def construct(self):
        card(self, 8, "One company, every link", "Why do insurers own benefit managers, pharmacies and doctors?",
             "Chapter eight. One company, every link: the insurer that owns the benefit manager, the pharmacy and the doctors.",
             lit=("moat", "change"))
        self.picture()
        self.unh()
        self.earnings()
        self.cvs()
        self.pharmacies()
        self.lesson()

    def picture(self):
        links = [("insurer", draw.member_card(1.5, color="#C79A2B", plan="INSURER"), PLAN),
                 ("benefit manager", draw.bank_building(1.2, color=PBM, sign="PBM"), PBM),
                 ("pharmacy", draw.pharmacy(1.4), PHARM),
                 ("doctors and clinics", draw.stethoscope(1.2), PATIENT)]
        g = VGroup(*[VGroup(m, tx(t, 15, c, bold=True)).arrange(DOWN, buff=0.1) for t, m, c in links]).arrange(RIGHT, buff=0.9).move_to([0, 0.5, 0])
        box = SurroundingRectangle(g, buff=0.35, color=STOCK, stroke_width=3, corner_radius=0.2)
        lab = tx("one owner", 20, STOCK, bold=True).next_to(box, UP, buff=0.12)
        arrows = VGroup(*[Arrow(a.get_right(), b.get_left(), buff=0.08, color=GREY_B, stroke_width=3) for a, b in zip(g[:-1], g[1:])])
        tag = estimate_tag("this series' explanation", size=12)
        beat(self,
             "<bookmark mark='a'/> The links of this chain used to be separate companies: an insurer, a benefit manager, a pharmacy "
             "chain, doctors' practices. <bookmark mark='b'/> Now the largest insurers own them all. Money that once crossed a "
             "market between companies now moves between divisions of one.",
             base=[tag], steps=[VGroup(g, arrows), VGroup(box, lab)])

    def unh(self):
        S = R["stack"]
        items = [(k, v, c, bn(v, 0)) for (k, v), c in zip(S["unh"].items(), (PLAN, PATIENT, MARKET, PBM))]
        items.append(("sold by one UnitedHealth business to another", -S["unh_elim"], OUT, bn(-S["unh_elim"], 0)))
        rows = hbars(items, max_value=360, x0=0.8, top=1.9, row=0.72, length=4.6, size=16, bar_h=0.42)
        hd = tx(f"UnitedHealth's businesses, 2025 revenue: together {bn(S['unh_rev'], 0)}", 22, WHITE, bold=True).to_edge(UP, buff=0.4)
        src = source("UnitedHealth Group, Form 10-K for 2025: segment revenues and eliminations", size=12)
        beat(self,
             f"<bookmark mark='a'/> UnitedHealth is the clearest case. Its insurer, UnitedHealthcare, took in {S['unh']['UnitedHealthcare']:.0f} "
             f"billion dollars in 2025. <bookmark mark='b'/> Optum Health, its doctors and clinics, {S['unh']['Optum Health']:.0f} billion. "
             f"<bookmark mark='c'/> Optum Insight, data and services, {S['unh']['Optum Insight']:.0f} billion. <bookmark mark='d'/> Optum Rx, "
             f"its benefit manager, {S['unh']['Optum Rx']:.0f} billion. <bookmark mark='e'/> But {S['unh_elim']:.0f} billion dollars of "
             "that was one UnitedHealth business selling to another: the insurer paying its own doctors and its own benefit manager.",
             base=[rows.axis, hd, src], steps=list(rows))

    def earnings(self):
        S = R["stack"]
        rows = [["UnitedHealth: earnings from operations", "2024", "2025"],
                ["UnitedHealthcare, the insurer", bn(S["uhc_ops24"]), bn(S["uhc_ops"])],
                ["Optum Rx, the benefit manager", bn(S["rx_ops24"]), bn(S["rx_ops"])],
                ["Optum Health, the doctors", bn(S["health_ops24"]), bn(S["health_ops"])]]
        t = table(rows, col_x=[-5.4, 1.2, 3.6], top=1.4, row_h=0.8, size=19,
                  colors=[None, [PLAN, GREY_A, OUT], [PBM, GREY_A, IN], [PATIENT, GREY_A, OUT]])
        note = tx("when one link is squeezed, another may still earn", 20, STOCK, bold=True).to_edge(DOWN, buff=1.3)
        src = source("UnitedHealth Group, Form 10-K for 2025", size=12)
        beat(self,
             f"<bookmark mark='a'/> In a bad year the links behave differently. <bookmark mark='b'/> The insurer earned {S['uhc_ops']:.1f} "
             f"billion dollars, down from {S['uhc_ops24']:.1f} the year before. <bookmark mark='c'/> The benefit manager earned "
             f"{S['rx_ops']:.1f} billion, up from {S['rx_ops24']:.1f}. <bookmark mark='d'/> The doctors' business went from "
             f"{S['health_ops24']:.1f} billion of earnings to a small loss. "
             "<bookmark mark='e'/> In this series' reading, that is one reason to own every link: when one is squeezed, another may "
             "still earn.",
             base=[t[0], src], steps=[t[1], t[2], t[3], note])

    def cvs(self):
        S = R["stack"]
        items = [(k, v, c, bn(v, 0)) for (k, v), c in zip(S["cvs"].items(), (PLAN, PBM, PHARM))]
        items.append(("sold by one CVS business to another", -S["cvs_elim"], OUT, bn(-S["cvs_elim"], 0)))
        rows = hbars(items, max_value=200, x0=0.8, top=1.6, row=0.8, length=4.6, size=16, bar_h=0.45)
        hd = tx("CVS Health's businesses, 2025 revenue", 22, WHITE, bold=True).to_edge(UP, buff=0.5)
        src = source("CVS Health, Form 10-K for 2025", size=12)
        beat(self,
             f"<bookmark mark='a'/> CVS Health is built the same way: Aetna, the insurer, {S['cvs']['Health Care Benefits (Aetna)']:.0f} "
             f"billion dollars; <bookmark mark='b'/> Caremark, the benefit manager, {S['cvs']['Health Services (Caremark)']:.0f} billion; "
             f"<bookmark mark='c'/> the pharmacies, {S['cvs']['Pharmacy and Consumer Wellness']:.0f} billion; <bookmark mark='d'/> and "
             f"{S['cvs_elim']:.0f} billion of sales inside the group. Cigna owns Express Scripts and its specialty pharmacies.",
             base=[rows.axis, hd, src], steps=list(rows))

    def pharmacies(self):
        S = R["stack"]
        c1 = stat_cards([(f"{S['stores21']:,}+", "CVS stores, end-2021", PHARM), (f"about {S['stores']:,}", "CVS stores, end-2025", PHARM)],
                        y=2.0, size=34, span=8)
        c2 = stat_cards([(f"{S['pbm21']}m", "CVS Caremark plan members, 2021", PBM), (f"{S['pbm']}m", "CVS Caremark plan members, 2025", PBM)],
                        y=0.3, size=34, span=8)
        rows = VGroup(c1[0], c1[1], c2[0], c2[1])
        note = VGroup(tx("Walgreens: planned to close 1,200 to 1,300 stores over three years (2024)", 16, OUT),
                      tx(f"taken private in August 2025 for ${S['wba']:.2f} a share in cash", 16, OUT),
                      tx(f"CVS's stores dispensed about {S['retail']}% of US retail prescriptions in 2025, among about {S['us']:,} pharmacies", 16, GREY_A)).arrange(DOWN, aligned_edge=LEFT, buff=0.1).to_edge(DOWN, buff=0.9)
        src = source("CVS Health, Forms 10-K for 2021 and 2025; Walgreens Boots Alliance, Form 10-K for fiscal 2024 and 8-K of 28 August 2025", size=12)
        beat(self,
             f"<bookmark mark='a'/> The pharmacy counter itself is shrinking. CVS had more than {S['stores21']:,} stores at the end of "
             f"2021 <bookmark mark='b'/> and about {S['stores']:,} at the end of 2025. <bookmark mark='c'/> Its benefit manager served "
             f"{S['pbm21']} million plan members <bookmark mark='d'/> and now {S['pbm']} million. Walgreens planned to close twelve to "
             "thirteen hundred stores, and in August 2025 was bought out of the stock market for eleven dollars forty-five a share. "
             "Squeezed between benefit managers that set what pharmacies are paid, the chains are retreating.",
             base=[src], steps=[rows[0], rows[1], rows[2], VGroup(rows[3], note)])

    def lesson(self):
        lines = [("the largest insurers own a benefit manager, pharmacies and doctors", PLAN),
                 ("much of their revenue is paid by one division to another", OUT),
                 ("so prices inside the group are hard to see from outside", PBM),
                 ("and independent pharmacies negotiate with their competitors' owners", PHARM)]
        g = VGroup(*[tx(t, 20, c, bold=True) for t, c in lines]).arrange(DOWN, aligned_edge=LEFT, buff=0.42).move_to([0, -0.1, 0])
        for m in g:
            fit(m)
        tag = estimate_tag("this series' reading", size=12)
        beat(self,
             "So: <bookmark mark='a'/> the largest insurers own a benefit manager, pharmacies and doctors. <bookmark mark='b'/> Much "
             "of their revenue is paid by one division to another, <bookmark mark='c'/> so the prices inside the group are hard to see "
             "from outside, <bookmark mark='d'/> and an independent pharmacy negotiates what it is paid with a company that owns its "
             "competitors.",
             base=[head("One company, every link"), tag], steps=list(g))
