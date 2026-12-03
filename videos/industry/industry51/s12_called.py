from __future__ import annotations

from videos.industry.industry51.common import *  # noqa: F403


class Called(VoiceoverScene):
    def construct(self):
        card(self, 10, "Called it?", "In 2010 Medicare's actuaries forecast who would be insured in 2019. How close were they?",
             "Chapter ten. Called it? A month after the Affordable Care Act became law, the government's health actuaries "
             "forecast who would be insured in 2019. We score them, then make a forecast of our own.", lit=("change",))
        self.forecast()
        self.score()
        self.verdict()
        self.ours()
        self.path()
        self.watch()

    def forecast(self):
        C = R["called"]
        p = C["proj"]
        g = VGroup(tx("Estimated Financial Effects of the Patient Protection and Affordable Care Act, as Amended", 16, GREY_A),
                   tx("CMS Office of the Actuary, 22 April 2010: enrolment in 2019", 16, GREY_A),
                   tx(f"{C['exch']} million newly covered through the Exchanges, and {C['switch']} million switching to them", 22, PLAN, bold=True),
                   tx(f"the uninsured cut from {C['prior_unins']:.0f} million to {p['unins']:.0f} million", 22, IN, bold=True)
                   ).arrange(DOWN, buff=0.25).move_to([0, 0.4, 0])
        for m in g:
            fit(m)
        src = source("CMS Office of the Actuary (Richard S. Foster), memorandum of 22 April 2010", size=12)
        beat(self,
             "<bookmark mark='a'/> In April 2010, a month after the Affordable Care Act became law, Medicare's chief actuary "
             f"published what it would do to coverage by 2019. <bookmark mark='b'/> {C['exch']} million people would gain cover "
             f"through the new Exchanges, and another {C['switch']} million would switch to them from policies they already had. "
             f"<bookmark mark='c'/> The uninsured would fall from {C['prior_unins']:.0f} million, under the old law, to "
             f"{p['unins']:.0f} million.",
             base=[src], steps=[VGroup(g[0], g[1]), g[2], g[3]])

    def score(self):
        C = R["called"]
        p, a = C["proj"], C["act"]
        rows = [["2019", "forecast, 2010", "actual"]]
        cols = [None]
        for k, nm in (("medicare", "Medicare"), ("medicaid", "Medicaid and CHIP"), ("esi", "employer coverage"),
                      ("marketplace", "the Exchanges"), ("unins", "uninsured")):
            rows.append([nm, f"{p[k]:.1f}m", f"{a[k]:.1f}m"])
            off = abs(a[k] - p[k]) / p[k]
            cols.append([WHITE, GREY_A, IN if off < 0.06 else OUT])
        t = table(rows, col_x=[-4.6, 0.2, 3.4], top=1.8, row_h=0.72, size=19, colors=cols)
        src = source("CMS Office of the Actuary (2010); CMS, National Health Expenditure Accounts, Table 22 (Medicaid includes CHIP)", size=12)
        beat(self,
             "<bookmark mark='a'/> CMS's own national accounts now give the answer. <bookmark mark='b'/> Medicare: forecast "
             "and actual almost the same. <bookmark mark='c'/> Medicaid and children's cover: close, even though the Supreme "
             "Court later let states refuse the expansion. <bookmark mark='d'/> Employer coverage: higher than forecast; "
             f"employers did not drop it. <bookmark mark='e'/> The Exchanges: {p['marketplace']} million forecast, "
             f"{a['marketplace']} million actual, under a third. <bookmark mark='f'/> And the uninsured: {p['unins']} million "
             f"forecast, {a['unins']} million actual.",
             base=[t[0], src], steps=list(t[1:]) + [VGroup()])

    def verdict(self):
        g = VGroup(tx("scored: right about the government's programmes, wrong about the market", 24, STOCK, bold=True),
                   tx("Medicare and Medicaid came in within a few per cent", 20, IN, bold=True),
                   tx("the Exchanges drew under a third of the forecast; employer cover held up", 20, OUT, bold=True),
                   tx("so about nine million more people stayed uninsured", 20, OUT, bold=True)).arrange(DOWN, buff=0.3).move_to([0, 0.3, 0])
        for m in g:
            fit(m)
        tag = estimate_tag("this series' verdict", size=12)
        beat(self,
             "<bookmark mark='a'/> Scored: right about the government's programmes, wrong about the market. <bookmark mark='b'/> "
             "Medicare and Medicaid came in within a few per cent. <bookmark mark='c'/> The Exchanges drew under a third of what was "
             "forecast, and employers kept covering their workers. <bookmark mark='d'/> So about nine million more people stayed "
             "uninsured than the actuaries expected, until the larger subsidies of 2021 pulled enrolment up. Forecasting what "
             "people will buy is harder than forecasting who is eligible.",
             base=[tag], steps=list(g))

    def ours(self):
        C = R["called"]
        u = C["unins"]
        claim = VGroup(tx("Our call, 1 December 2026", 20, STOCK, bold=True),
                       tx(f"The number of uninsured Americans in 2026, as CMS's national accounts first report it, will be {C['call']:.0f} million or more.", 19, WHITE, bold=True),
                       tx(f"Probability: {100 * C['prob']:.0f}%", 21, STOCK, bold=True)).arrange(DOWN, aligned_edge=LEFT, buff=0.12).move_to([0, 1.7, 0])
        for m in claim:
            fit(m)
        T = R["traffic"]
        why = bullets([f"for: {u[2023]:.1f} million in 2023, {u[2024]:.1f} million in 2024, as Medicaid's rolls were checked",
                       f"for: enhanced subsidies expired; 2026 Marketplace sign-ups fell from {T['sel25']:.1f}m to {T['sel']:.1f}m",
                       f"against: Medicaid's post-pandemic recheck already cut its rolls in 2024; the 2025 law's work rules start from {C['work']}",
                       "against: many who lost subsidies kept a plan, at a higher price"], size=15).move_to([0, -0.9, 0])
        rule = tx("scored on CMS's National Health Expenditure Accounts for 2026 (expected December 2027): the uninsured", 15, GREY_B).to_edge(DOWN, buff=0.7)
        tag = estimate_tag("this series' call, logged in explainer/industry/calls.py; Molina's 10-K on the 2025 law", size=12)
        beat(self,
             "Our own forecast, written down so it can be checked. <bookmark mark='a'/> The number of uninsured Americans in "
             f"2026, as CMS's accounts first report it, will be {C['call']:.0f} million or more. We put the chance at "
             f"{100 * C['prob']:.0f} per cent. <bookmark mark='b'/> For: the count rose from {u[2023]:.1f} to {u[2024]:.1f} "
             "million in 2024, and in 2026 the enhanced subsidies expired and Marketplace sign-ups fell. Against: Medicaid's "
             f"post-pandemic recheck had already cut its rolls by 2024, its new work requirements begin only from {C['work']}, "
             "and many people kept a plan at a higher price. <bookmark mark='c'/> The first accounts for 2026 are due at the "
             "end of 2027, and we will score the call then, whichever way it falls.",
             base=[tag], steps=[claim, why, rule])

    def path(self):
        C = R["called"]
        u = {float(y): v for y, v in C["unins"].items() if y >= 2005}
        ch = line_chart({"uninsured": (u, OUT)}, x=(2005, 2027), y=(0, 60), xticks=[2005, 2010, 2015, 2020, 2025], yticks=[0, 20, 40, 60],
                        xfmt=lambda v: f"{int(v)}", yfmt=lambda v: f"{v:.0f}m", ylabel="people without insurance, millions", width=8.4,
                        height=4.0, center=(-1.2, -0.45), nudge={"uninsured": -0.3})
        tgt = DashedLine(ch.ax.c2p(2025.5, C["call"]), ch.ax.c2p(2026.5, C["call"]), color=STOCK, stroke_width=2)
        tl = tx(f"our call for 2026: {C['call']:.0f} million or more", 15, STOCK, bold=True).next_to(ch.ax.c2p(2026, C["call"]), UP, buff=0.3)
        f19 = marker(ch.ax, 2019, C["proj"]["unins"], f"2010 forecast for 2019: {C['proj']['unins']}m", PLAN, side=DOWN)
        L, Lb = ch.lines, ch.labels
        src = source("CMS, National Health Expenditure Accounts, Table 22; CMS Office of the Actuary (2010); this series' call", size=12)
        beat(self,
             "<bookmark mark='a'/> Here is the count since the 1980s. <bookmark mark='b'/> The actuaries' point for 2019 sits "
             "well below where the line actually went. <bookmark mark='c'/> The dashed line is where we think it goes next.",
             base=[ch.frame, src], steps=[VGroup(L["uninsured"], Lb["uninsured"]), f19, VGroup(tgt, tl)])

    def watch(self):
        items = [("Marketplace enrolment", "how many who signed up for 2026 keep paying their premiums through the year", PLAN),
                 ("Medicaid's work requirements", f"the 2025 law's new rules, which states must establish from {R['called']['work']} to 2029", GOV),
                 ("employer cover", "whether employers keep offering plans as premiums rise", EMPLOYER),
                 ("the count itself", "the first estimate for a year is often revised", MARKET)]
        g = VGroup(*[VGroup(tx(n, 18, c, bold=True), tx(d, 14, GREY_A)).arrange(RIGHT, buff=0.3) for n, d, c in items]
                   ).arrange(DOWN, aligned_edge=LEFT, buff=0.42).move_to([0, 0.0, 0])
        for row in g:
            fit(row)
        hd = tx("What would move the call", 22, WHITE, bold=True).to_edge(UP, buff=0.6)
        tag = estimate_tag("this series' watch list; the law's timing from Molina's Form 10-K for 2025", size=12)
        beat(self,
             "What would move the call? <bookmark mark='a'/> Whether the people who signed up for 2026 keep paying their premiums. "
             f"<bookmark mark='b'/> Medicaid's new work requirements, which states must establish from {R['called']['work']} to 2029. <bookmark mark='c'/> "
             "Whether employers keep offering plans as premiums rise. <bookmark mark='d'/> And the count itself, whose first "
             "estimate is often revised.",
             base=[hd, tag], steps=list(g))
