from __future__ import annotations

from videos.industry.industry51.common import *  # noqa: F403


class Public(VoiceoverScene):
    def construct(self):
        card(self, 5, "Medicare and Medicaid, run by insurers", "Why does the government pay private insurers to run its programmes?",
             "Chapter five. Medicare and Medicaid, more and more of it run by private insurers.", lit=("dollar", "change"))
        self.share()
        self.size()
        self.humana()
        self.medicaid()
        self.lesson()

    def share(self):
        P = R["public"]
        items = [("2018", P["share18"], MARKET, f"{P['share18']}%"), ("2025", P["share"], PBM, f"{P['share']}%")]
        bars = vbars(items, base_y=-2.2, height=3.6, width=1.4, gap=1.2, max_value=70, size=18).shift(LEFT * 2.6)
        txt = VGroup(tx("Medicare Advantage", 22, PBM, bold=True),
                     tx("the government pays a private plan a sum per member,", 16, WHITE),
                     tx("adjusted for risk; the plan pays the care", 16, WHITE),
                     tx("and usually adds extras: drugs, dental, lower cost sharing", 16, GREY_A)).arrange(DOWN, aligned_edge=LEFT, buff=0.12).move_to([3.2, 0.6, 0])
        src = source("MedPAC, Report to the Congress, March 2026, chapter 12: share of eligible beneficiaries", size=12)
        beat(self,
             "<bookmark mark='a'/> Medicare, the government's insurance for people over sixty-five, can be taken two ways: "
             "from the government directly, or through a private insurer's Medicare Advantage plan, which Medicare pays a "
             "fixed sum per member each month, adjusted for risk. The plans compete for members with extras such as dental "
             f"and vision cover. <bookmark mark='b'/> In 2018, {P['share18']} per cent of those eligible chose a private plan. "
             f"<bookmark mark='c'/> In 2025, {P['share']} per cent: more than half of Medicare's members are now in a plan run "
             "by an insurer.",
             base=[src], steps=[txt, bars[0], bars[1]])

    def size(self):
        P = R["public"]
        c = stat_cards([(f"{P['enr']}m", "Medicare Advantage members, 2025", PBM), (f"${P['pay']}bn", "paid to the plans, 2025", PLAN),
                        (f"{P['orgs']}", "insurers offering them", MARKET)], y=0.9, size=40, span=12.4)
        c2 = stat_cards([(f"+{P['over']}%", "Medicare's spending for their members above traditional Medicare, 2026", OUT),
                         (f"${P['over_bn']}bn", "the difference, in a year", OUT)], y=-1.3, size=36, span=10)
        src = source("MedPAC, Report to the Congress, March 2026, chapter 12", size=12)
        beat(self,
             f"<bookmark mark='a'/> That is {P['enr']} million people <bookmark mark='b'/> and {P['pay']} billion dollars a "
             f"year paid to private insurers. <bookmark mark='c'/> And MedPAC reckons Medicare will pay {P['over']} per cent "
             "more for these members in 2026 than they would cost in traditional Medicare, <bookmark mark='d'/> mostly "
             "through the coding and selection of chapter three. The private plans are popular with members, and dearer for "
             "taxpayers.",
             base=[src], steps=[c[0], VGroup(c[1], c[2]), c2[0], c2[1]])

    def humana(self):
        P = R["public"]
        items = [("Humana, December 2024", P["hum24"], PBM, f"{P['hum24']:.2f}m"), ("Humana, December 2025", P["hum"], PBM, f"{P['hum']:.2f}m"),
                 ("UnitedHealthcare, December 2025", P["uhc_ma"], PLAN, f"{P['uhc_ma']:.2f}m")]
        rows = hbars(items, max_value=10, x0=0.4, top=1.3, row=0.9, length=5.0, size=17, bar_h=0.5)
        hd = tx("Medicare Advantage members", 22, WHITE, bold=True).to_edge(UP, buff=0.6)
        src = source("Humana and UnitedHealth Group, Forms 10-K for 2025", size=12)
        beat(self,
             "<bookmark mark='a'/> Two insurers lead. Humana is almost entirely a Medicare business; <bookmark mark='b'/> "
             "when costs rose it chose to shrink rather than keep members at a loss, and its individual Medicare Advantage "
             f"members fell from {P['hum24']:.1f} million to {P['hum']:.1f} million in a year. <bookmark mark='c'/> "
             f"UnitedHealthcare, the largest, served about {P['uhc_ma']:.1f} million.",
             base=[rows.axis, hd, src], steps=list(rows))

    def medicaid(self):
        P = R["public"]
        med = {float(y): v for y, v in P["medicaid"].items() if y >= 2005}
        ch = line_chart({"Medicaid enrolment": (med, GOV)}, x=(2005, 2024), y=(40, 100), xticks=[2005, 2010, 2015, 2020, 2024],
                        yticks=[40, 60, 80, 100], xfmt=lambda v: f"{int(v)}", yfmt=lambda v: f"{v:.0f}m", ylabel="people, millions",
                        width=6.6, height=3.6, center=(-2.6, -0.6))
        L, Lb = ch.lines, ch.labels
        items = [("Centene", P["cnc24"], P["cnc"]), ("Molina", P["moh24"], P["moh"])]
        d = recolor(dumbbell(items, x=(86, 94), center=(4.0, 1.9), width=3.2, height=1.4, xticks=[86, 90, 94], xfmt=lambda v: f"{v:.0f}%",
                             size=14), [OUT, OUT])
        dl = tx("medical costs over premiums, 2024 to 2025", 13, GREY_A).next_to(d, DOWN, buff=0.15)
        src = source("CMS, National Health Expenditure Accounts, Table 22; Centene and Molina, Forms 10-K for 2025", size=12)
        beat(self,
             "<bookmark mark='a'/> Medicaid, the programme for people on low incomes, is run by the states, and many of them "
             "pay private insurers, Centene and Molina among them, a monthly sum per member to manage it. Enrolment swelled "
             f"during the pandemic, when states were required to keep people enrolled, to {max(P['medicaid'].values()):.0f} "
             "million, then fell as they checked eligibility again. <bookmark mark='b'/> Those who left were mostly the "
             "healthier members, and the states' rates lagged behind the costs of those who stayed: Centene's ratio climbed "
             f"to {P['cnc']} per cent, and Molina's to {P['moh']}.",
             base=[ch.frame, src], steps=[VGroup(L["Medicaid enrolment"], Lb["Medicaid enrolment"]), VGroup(d, dl)])

    def lesson(self):
        lines = [("the government pays insurers a sum per member to run its programmes", PBM),
                 ("over half of Medicare's members now choose a private plan", PLAN),
                 ("risk scores and selection make those members dearer to Medicare", OUT),
                 ("in Medicaid, state rates set a year ahead squeeze the insurers", GOV)]
        g = VGroup(*[tx(t, 20, c, bold=True) for t, c in lines]).arrange(DOWN, aligned_edge=LEFT, buff=0.42).move_to([0, -0.1, 0])
        for m in g:
            fit(m)
        tag = estimate_tag("this series' reading", size=12)
        beat(self,
             "<bookmark mark='a'/> The government pays insurers a sum per member to run much of its health care. "
             "<bookmark mark='b'/> Over half of Medicare's members now choose a private plan, <bookmark mark='c'/> and risk "
             "scores and selection make those members dearer to Medicare. <bookmark mark='d'/> In Medicaid, rates set by "
             "states a year ahead can squeeze the insurers when costs move faster.",
             base=[head("Medicare and Medicaid, run by insurers"), tag], steps=list(g))
