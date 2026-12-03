from __future__ import annotations

from videos.industry.industry63.common import *  # noqa: F403


class Intermission(VoiceoverScene):
    def construct(self):
        self.weeks()
        self.found()

    def weeks(self):
        plan = [("week 1", "read the data room; the question: what must be true", OLD),
                ("week 2", "the market, sized from the bottom up", CHECK),
                ("week 3", "customers: revenue by customer, cohorts, calls", FOUND),
                ("week 4", "quality of earnings, with the accountants", CASH),
                ("week 5", "the model, the cases, the debt", NEW),
                ("week 6", "risks; the memo; the bid", LIVE)]
        g = VGroup()
        for w, what, col in plan:
            g.add(VGroup(tx(w, 18, col, bold=True), tx(what, 17, WHITE)).arrange(RIGHT, buff=0.5, aligned_edge=UP))
        for row in g:
            row[1].align_to(g[0][1], LEFT)
        g.arrange(DOWN, aligned_edge=LEFT, buff=0.36).move_to([0, -0.1, 0])
        for row in g:
            row[1].move_to([row[0].get_right()[0] + 0.5 + row[1].width / 2, row[1].get_center()[1], 0])
        hd = tx("Intermission: six weeks, one plan", 21, WHITE, bold=True).to_edge(UP, buff=0.5)
        tag = estimate_tag("this series' sketch of a diligence timetable", size=12)
        beat(self,
             "An intermission, to see the six weeks as a plan. <bookmark mark='a'/> Week one: read the data room and write "
             "down what must be true. Week two: size the market. Week three: the customers, by revenue, by cohort and on "
             "the phone. <bookmark mark='b'/> Week four: the quality of the earnings, usually with outside accountants. "
             "Week five: the model and the debt. Week six: the risks, the memo, and the bid.",
             base=[hd, tag], steps=[VGroup(*g[:3]), VGroup(*g[3:])])

    def found(self):
        M, C = R["market"], R["checks"]
        rows = [["what the deck said", "what diligence found"],
                [f"an ${M['deck']:.1f}bn market", f"about ${M['bottom_up']:.2f}bn, and {M['share']:.0f}% of it already won"],
                [f"churn of {R['deck']['churn']:.0f}% a year", f"{C['new_churn']:.0f}% for the newest offices, in year one"],
                [f"{R['deck']['practices']:,.0f} practices", f"one customer paying {C['concentration']['top']:.0f}%, renewing in 2026"],
                [f"adjusted EBITDA {m(C['qoe']['adjusted'])}", "chapter six"]]
        t = ctable(rows, col_x=[-5.6, -0.6], top=1.8, row_h=0.72, size=18, colors=[SELLER, FOUND])
        hd = tx("Halfway: the deck against the data room", 21, WHITE, bold=True).to_edge(UP, buff=0.5)
        tag = estimate_tag("the Works", size=12)
        beat(self,
             f"<bookmark mark='a'/> Halfway through, the scorecard. The {M['deck']:.1f} billion dollar market is about "
             f"{M['bottom_up']:.2f} billion, and the company has {M['share']:.0f} per cent of it. The {R['deck']['churn']:.0f} "
             f"per cent churn is {C['new_churn']:.0f} for the newest offices. <bookmark mark='b'/> The ten thousand "
             f"practices include one customer paying {C['concentration']['top']:.0f} per cent. And the earnings are next.",
             base=[hd, tag, t[0]], steps=[VGroup(t[1], t[2]), VGroup(t[3], t[4])])
