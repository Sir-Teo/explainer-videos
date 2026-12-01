from __future__ import annotations

from videos.industry.industry52.common import *  # noqa: F403


class Called(VoiceoverScene):
    def construct(self):
        card(self, 10, "Called it?", "In 2014 the government's statisticians forecast college enrolment to 2022. How close were they?",
             "Chapter ten. Called it? In 2014 the national education statisticians projected how many students American colleges "
             "would have in 2022. We score them, then make our own call.", lit=("change",))
        self.forecast()
        self.path()
        self.verdict()
        self.ours()
        self.record()
        self.watch()

    def forecast(self):
        C = R["called"]
        g = VGroup(tx("Projections of Education Statistics to 2022, NCES, February 2014", 17, GREY_A),
                   tx(f"total enrolment in degree-granting institutions 'is projected to increase {C['growth']:.0f} percent,", 22, COLLEGE, bold=True),
                   tx("to 24 million, from 2011 to 2022'", 22, COLLEGE, bold=True),
                   tx(f"fall 2022: {C['proj22']:.1f} million projected", 22, STOCK, bold=True)).arrange(DOWN, buff=0.25).move_to([0, 0.4, 0])
        for m in g:
            fit(m)
        src = source("NCES, Projections of Education Statistics to 2022 (2014), Table 20 and text", size=12)
        beat(self,
             "<bookmark mark='a'/> Every year the National Center for Education Statistics projects enrolment ten years ahead, and "
             "colleges, states and lenders plan with its numbers. In 2014 it wrote that college enrolment would rise "
             f"{C['growth']:.0f} per cent, <bookmark mark='b'/> to 24 million, by 2022. <bookmark mark='c'/> Its table put fall 2022 "
             f"at {C['proj22']:.1f} million students.",
             base=[src], steps=[g[0], VGroup(g[1], g[2]), g[3]])

    def path(self):
        C = R["called"]
        act = {float(y): v for y, v in C["actual"].items()}
        proj = {2011.0: C["act11"], 2017.0: C["proj17"], 2022.0: C["proj22"]}
        ch = line_chart({"actual": (act, STUDENT), "projected in 2014": (proj, OUT)}, x=(2000, 2024), y=(12, 26),
                        xticks=[2000, 2005, 2010, 2015, 2020, 2024], yticks=[12, 16, 20, 24], xfmt=lambda v: f"{int(v)}",
                        yfmt=lambda v: f"{v:.0f}m", ylabel="fall enrolment, millions", width=8.4, height=4.0, center=(-1.2, -0.45),
                        nudge={"projected in 2014": 0.15, "actual": -0.15})
        m17 = marker(ch.ax, 2017, C["act17"], f"2017: {C['act17']:.1f}m", STUDENT, side=DOWN)
        m22 = marker(ch.ax, 2022, C["act22"], f"2022: {C['act22']:.1f}m", STUDENT, side=DOWN)
        L, Lb = ch.lines, ch.labels
        src = source("NCES, Digest of Education Statistics 2024, Table 303.10; Projections of Education Statistics to 2022, Table 20", size=12)
        beat(self,
             "<bookmark mark='a'/> Here is what happened. Enrolment had already peaked in 2010. <bookmark mark='b'/> The projection "
             f"assumed it would keep growing. <bookmark mark='c'/> For 2017 it expected {C['proj17']:.1f} million; there were "
             f"{C['act17']:.1f}. <bookmark mark='d'/> In fall 2022 there were {C['act22']:.1f} million students, "
             f"{C['proj22'] - C['act22']:.1f} million fewer than projected. Enrolment rose again in 2023, to {C['act23']:.1f} million, "
             "still far below the line.",
             base=[ch.frame, src], steps=[VGroup(L["actual"], Lb["actual"]), VGroup(L["projected in 2014"], Lb["projected in 2014"]), m17, m22])

    def verdict(self):
        C = R["called"]
        miss = 100 * (C["proj22"] - C["act22"]) / C["proj22"]
        g = VGroup(tx(f"scored: wrong, by {miss:.0f}% of the projection", 26, OUT, bold=True),
                   tx(f"projected {C['proj22']:.1f} million; actual {C['act22']:.1f} million", 20, WHITE, bold=True),
                   tx("enrolment tends to rise when jobs are scarce and fall when they return", 18, GREY_A),
                   tx("a projection that starts from a recession's crowd carries the crowd forward", 18, GREY_A)).arrange(DOWN, buff=0.3).move_to([0, 0.3, 0])
        for m in g:
            fit(m)
        tag = estimate_tag("this series' verdict and reading", size=12)
        beat(self,
             f"<bookmark mark='a'/> Scored: wrong, by {miss:.0f} per cent. <bookmark mark='b'/> The projection started from 2011, the "
             "top of a boom in enrolment. <bookmark mark='c'/> In this series' reading, people go back to college when jobs are "
             "scarce, as they were after 2008, and leave when jobs return. <bookmark mark='d'/> A projection that started from the "
             "recession's crowd of students carried that crowd forward. The lesson for anyone running a college: a forecast built "
             "from the last few years is a forecast that the last few years continue.",
             base=[tag], steps=list(g))

    def ours(self):
        C = R["called"]
        claim = VGroup(tx("Our call, 1 December 2026", 20, STOCK, bold=True),
                       tx("In the twelve months to December 2027, the CPI for tuition, other school fees and childcare will rise faster than all consumer prices.", 18, WHITE, bold=True),
                       tx(f"Probability: {100 * C['prob']:.0f}%", 21, STOCK, bold=True)).arrange(DOWN, aligned_edge=LEFT, buff=0.12).move_to([0, 1.7, 0])
        for m in claim:
            fit(m)
        why = bullets([f"for: it did in {C['wins']} of the last {C['years']} years to December",
                       f"for: in the year to September 2026, {C['tu26']:.1f}% against {C['cp26']:.1f}%",
                       "against: it lost in 2021 to 2023, when general inflation surged",
                       "against: its lead has been under a point since 2016"], size=15).move_to([0, -0.9, 0])
        rule = tx("scored on the BLS's December 2027 indexes (CUSR0000SEEB against CPIAUCSL), published January 2028", 15, GREY_B).to_edge(DOWN, buff=0.7)
        tag = estimate_tag("this series' call, logged in explainer/industry/calls.py", size=12)
        beat(self,
             "Now ours. <bookmark mark='a'/> We say that in the twelve months to December 2027 the government's price index for "
             "tuition, school fees and childcare will rise faster than all consumer prices, and give it "
             f"{100 * C['prob']:.0f} per cent. <bookmark mark='b'/> For: it did in {C['wins']} of the last {C['years']} years, and "
             f"was just ahead in the year to September 2026, {C['tu26']:.1f} per cent against {C['cp26']:.1f}. Against: it lost in "
             "the inflation of 2021 to 2023, and its lead has been small for a decade. <bookmark mark='c'/> The December 2027 "
             "indexes, published in January 2028, will settle it.",
             base=[tag], steps=[claim, why, rule])

    def record(self):
        C = R["called"]
        tu = {float(y): a for y, (a, b) in C["dec"].items()}
        cp = {float(y): b for y, (a, b) in C["dec"].items()}
        ch = line_chart({"tuition, fees and childcare": (tu, OUT), "all items": (cp, MARKET)}, x=(2006, 2025), y=(-1, 8),
                        xticks=[2006, 2010, 2015, 2020, 2025], yticks=[0, 2, 4, 6, 8], xfmt=lambda v: f"{int(v)}",
                        yfmt=lambda v: f"{v:.0f}%", ylabel="rise in the twelve months to December", width=8.2, height=4.0,
                        center=(-1.4, -0.45), nudge={"tuition, fees and childcare": 0.2, "all items": -0.2})
        L, Lb = ch.lines, ch.labels
        early = [a - b for y, (a, b) in C["dec"].items() if y < 2016]
        src = source("BLS consumer price indexes via FRED (CUSR0000SEEB, CPIAUCSL); this series' arithmetic", size=12)
        beat(self,
             "<bookmark mark='a'/> Here is the record behind the call, year by year. <bookmark mark='b'/> Before 2016 tuition "
             f"prices led all prices by {min(early):.0f} to {max(early):.0f} points a year. <bookmark mark='c'/> Since then the lead "
             "has been under a point, and in the inflation of 2021 to 2023 all prices rose faster. That narrowing is why we say "
             f"{100 * C['prob']:.0f} per cent and not ninety.",
             base=[ch.frame, src], steps=[VGroup(L["tuition, fees and childcare"], Lb["tuition, fees and childcare"]),
                                         VGroup(L["all items"], Lb["all items"]), VGroup()])

    def watch(self):
        items = [("enrolment", "smaller birth cohorts reaching college age", STUDENT),
                 ("federal loans", "new limits on graduate and parent borrowing", LOAN),
                 ("state budgets", "appropriations per student, and tuition freezes", STATE),
                 ("childcare", "part of the same index, with its own costs", FAMILY)]
        g = VGroup(*[VGroup(tx(n, 18, c, bold=True), tx(d, 14, GREY_A)).arrange(RIGHT, buff=0.3) for n, d, c in items]
                   ).arrange(DOWN, aligned_edge=LEFT, buff=0.42).move_to([0, 0.0, 0])
        for row in g:
            fit(row)
        hd = tx("What would move the call", 22, WHITE, bold=True).to_edge(UP, buff=0.6)
        tag = estimate_tag("this series' watch list; descriptions are this series' reading", size=12)
        beat(self,
             "What would move the call? <bookmark mark='a'/> Fewer students, as smaller birth cohorts reach college age and "
             "colleges compete with discounts. <bookmark mark='b'/> New federal limits on borrowing by graduate students and parents, "
             "which may cap what some programmes can charge. <bookmark mark='c'/> State budgets: when states pay more per student, "
             "public tuition rises less. <bookmark mark='d'/> And childcare, which sits in the same price index and has its own "
             "wage pressures.",
             base=[hd, tag], steps=list(g))
