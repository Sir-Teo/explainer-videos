from __future__ import annotations

from videos.industry.industry51.common import *  # noqa: F403


class Intermission(VoiceoverScene):
    def construct(self):
        self.coverage()
        self.uninsured()
        self.market()

    def coverage(self):
        T = R["traffic"]
        ser = {"employer": ({float(y): v for y, v in T["employer"].items()}, EMPLOYER),
               "Medicaid and CHIP": ({float(y): v for y, v in T["medicaid"].items()}, GOV),
               "Medicare": ({float(y): v for y, v in T["medicare"].items()}, PBM),
               "bought directly": ({float(y): v for y, v in T["direct"].items()}, PLAN)}
        ch = line_chart(ser, x=(1987, 2024), y=(0, 200), xticks=[1990, 2000, 2010, 2020], yticks=[0, 50, 100, 150, 200],
                        xfmt=lambda v: f"{int(v)}", yfmt=lambda v: f"{v:.0f}m", ylabel="people covered, millions", width=8.4, height=4.2,
                        center=(-1.2, -0.45), nudge={"Medicare": -0.1, "bought directly": -0.12})
        L, Lb = ch.lines, ch.labels
        hd = tx("Intermission: who covers America, 1987-2024", 22, WHITE, bold=True).to_edge(UP, buff=0.3)
        src = source("CMS, National Health Expenditure Accounts, Table 22 (people may have more than one kind of coverage)", size=12)
        beat(self,
             "An intermission, with thirty-seven years of the national accounts. <bookmark mark='a'/> Employer coverage has been "
             f"the backbone throughout: {T['employer'][1987]:.0f} million people in 1987, {T['employer'][2024]:.0f} million in 2024. "
             f"<bookmark mark='b'/> Medicaid grew from {T['medicaid'][1987]:.0f} to {T['medicaid'][2024]:.0f} million, "
             f"<bookmark mark='c'/> Medicare with the ageing of the country, to {T['medicare'][2024]:.0f} million, <bookmark mark='d'/> "
             f"and plans bought directly, now mostly through the Marketplace, to {T['direct'][2024]:.0f} million.",
             base=[ch.frame, hd, src], steps=[VGroup(L[k], Lb[k]) for k in ser])

    def uninsured(self):
        T = R["traffic"]
        u = {float(y): v for y, v in T["uninsured"].items()}
        ch = line_chart({"uninsured": (u, OUT)}, x=(1987, 2024), y=(0, 60), xticks=[1990, 2000, 2010, 2020], yticks=[0, 20, 40, 60],
                        xfmt=lambda v: f"{int(v)}", yfmt=lambda v: f"{v:.0f}m", ylabel="people without insurance, millions", width=8.4,
                        height=4.0, center=(-1.2, -0.45))
        m1 = marker(ch.ax, 2010, T["uninsured"][2010], f"2010: {T['uninsured'][2010]:.1f}m", OUT, side=UP)
        m2 = marker(ch.ax, 2023, T["uninsured"][2023], f"2023: {T['uninsured'][2023]:.1f}m", IN, side=DOWN)
        L, Lb = ch.lines, ch.labels
        src = source("CMS, National Health Expenditure Accounts, Table 22", size=12)
        beat(self,
             "<bookmark mark='a'/> The uninsured rose for twenty years, <bookmark mark='b'/> to "
             f"{T['uninsured'][2010]:.0f} million in 2010. The Affordable Care Act's Marketplaces and Medicaid expansion opened in "
             f"2014; <bookmark mark='c'/> by 2023 the count was {T['uninsured'][2023]:.0f} million, before rising again to "
             f"{T['uninsured'][2024]:.0f} million in 2024 as Medicaid's rolls were checked.",
             base=[ch.frame, src], steps=[VGroup(L["uninsured"], Lb["uninsured"]), m1, m2])

    def market(self):
        T = R["traffic"]
        mk = {float(y): v for y, v in T["marketplace"].items()}
        ch = line_chart({"Marketplace enrolment": (mk, PLAN)}, x=(2014, 2026), y=(0, 30), xticks=[2014, 2017, 2020, 2023, 2026],
                        yticks=[0, 10, 20, 30], xfmt=lambda v: f"{int(v)}", yfmt=lambda v: f"{v:.0f}m", ylabel="people, millions",
                        width=7.2, height=3.6, center=(-2.0, -0.7))
        s26 = marker(ch.ax, 2026, T["sel"], f"2026 sign-ups: {T['sel']}m", PATIENT, side=LEFT)
        L, Lb = ch.lines, ch.labels
        c = stat_cards([(usd(T["prem"]), "average premium a month, 2026", PLAN), (usd(T["aptc"]), "average tax credit, if received", IN),
                        (usd(T["net"]), "average paid after credits", PATIENT)], y=2.5, size=28, span=12)
        src = source("CMS, National Health Expenditure Accounts, Table 22; CMS, 2026 Open Enrollment Report (Table 5)", size=12)
        beat(self,
             f"<bookmark mark='a'/> The Marketplace itself: {T['marketplace'][2014]:.1f} million people in its first year, "
             f"{T['marketplace'][2024]:.1f} million in 2024 after larger subsidies came in 2021. <bookmark mark='b'/> For 2026, "
             f"{T['sel']} million signed up. <bookmark mark='c'/> The average plan cost {T['prem']} dollars a month; the average tax "
             f"credit, for those who got one, was {T['aptc']}; after credits, people paid {T['net']} dollars on average. The "
             "government pays most of the premium; the insurer runs the plan.",
             base=[ch.frame, src], steps=[VGroup(L["Marketplace enrolment"], Lb["Marketplace enrolment"]), s26, c])
