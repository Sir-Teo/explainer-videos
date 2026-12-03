from __future__ import annotations

from videos.industry.industry39.common import *  # noqa: F403


class Called(VoiceoverScene):
    def construct(self):
        card(self, 10, "Called it?", "How well did Netflix forecast its own members, and how far will it grow?",
             "Chapter ten. Called it? A company that forecasts its own subscribers every quarter, scored on the two quarters it "
             "got most wrong; and our call on its revenue.", lit=("change",))
        self.forecasts()
        self.after()
        self.ours()
        self.watch()

    def forecasts(self):
        C = R["called"]
        items = [("Q1 2022: forecast", C["fc1"], STOCK, f"+{C['fc1']}m"), ("Q1 2022: actual", C["ac1"], LOSS, f"{C['ac1']}m"),
                 ("Q2 2022: forecast", C["fc2"], STOCK, f"{C['fc2']}m"), ("Q2 2022: actual", C["ac2"], LOSS, f"{C['ac2']}m")]
        rows = hbars(items, max_value=3.0, x0=0.6, top=1.4, row=0.9, length=3.6, size=17, bar_h=0.5)
        hd = tx("Netflix's paid net additions: its forecast and the result, millions", 21, WHITE, bold=True).to_edge(UP, buff=0.7)
        src = source("Netflix, letters to shareholders of January, April and July 2022 (Forms 8-K, exhibit 99.1)", size=12)
        beat(self,
             "Netflix gives its shareholders a forecast of its own growth each quarter, which it calls its actual internal "
             f"forecast. <bookmark mark='a'/> In January 2022 it forecast {C['fc1']} million more paying members in the first "
             f"quarter. <bookmark mark='b'/> It lost {abs(C['ac1']):.1f} million. <bookmark mark='c'/> Then it forecast a loss of "
             f"{abs(C['fc2']):.0f} million for the second quarter, <bookmark mark='d'/> and lost {abs(C['ac2']):.0f} million. "
             "The first miss was by almost three million members, against a forecast a quarter ahead.",
             base=[rows.axis, hd, src], steps=list(rows))

    def after(self):
        C = R["called"]
        ch = line_chart({"paid members, millions": (R["hook"]["mem"], NFLX)}, x=(2018, 2024), y=(100, 320), xticks=[2018, 2020, 2022, 2024],
                        yticks=[100, 150, 200, 250, 300], xfmt=lambda v: f"{int(v)}", yfmt=lambda v: f"{v:.0f}m",
                        ylabel="Netflix's paid members at year end", width=8.0, height=4.0, center=(-1.0, -0.5))
        mk = marker(ch.ax, 2022, R["hook"]["mem"][2022], "2022: the stall", LOSS, side=DR)
        src = source("Netflix, Forms 10-K for 2018 to 2024", size=12)
        beat(self,
             "What happened next is the better lesson. <bookmark mark='a'/> The forecasts were wrong because many of the "
             "customers Netflix was counting on were already watching on someone else's account. "
             f"<bookmark mark='b'/> Once it enforced its one-household rule, members rose from {C['m21']:.0f} million at the end of 2021 to "
             f"{C['m24']:.0f} million three years later. A missed forecast exposed the next source of growth.",
             base=[ch.frame, src], steps=[VGroup(*ch.lines.values(), *ch.labels.values()), mk])

    def ours(self):
        C = R["called"]
        claim = VGroup(tx("Our call, 29 November 2026", 20, NFLX, bold=True),
                       tx(f"Netflix's revenue for 2027 will be at least ${C['target']:.0f} billion.", 22, WHITE, bold=True),
                       tx(f"Probability: {100 * C['prob']:.0f}%", 22, NFLX, bold=True)).arrange(DOWN, aligned_edge=LEFT, buff=0.14).move_to([0, 1.7, 0])
        why = bullets([f"for: {bn(C['rev25'], 1)} in 2025, up {100 * C['g25']:.0f}%; up {100 * C['g_ytd']:.0f}% in the first nine months of 2026",
                       f"2026 should come to about {bn(C['est26'], 1)}, so 2027 needs about {100 * C['need']:.0f}% more",
                       f"against: growth slowed to {100 * C['g_q3']:.0f}% in the third quarter; it has passed on Warner Bros.' library"],
                      size=17).move_to([0, -0.8, 0])
        rule = tx(f"scored on Netflix's Form 10-K for 2027: revenues as reported; true if ${C['target']:.0f}bn or more", 15, GREY_B).to_edge(DOWN, buff=0.7)
        tag = estimate_tag("this series' call, logged in explainer/industry/calls.py; the 2026 estimate is this series' arithmetic", size=12)
        beat(self,
             "This series' own forecast is about money rather than members, since Netflix no longer publishes the count. "
             f"<bookmark mark='a'/> Netflix's revenue will reach at least {C['target']:.0f} billion dollars in 2027. We put the "
             f"odds at even, {100 * C['prob']:.0f} per cent. <bookmark mark='b'/> For it: revenue grew "
             f"{100 * C['g_ytd']:.0f} per cent in the first nine months of this year, which puts 2026 near {C['est26']:.0f} "
             f"billion, so 2027 needs about {100 * C['need']:.0f} per cent more, a little slower than this year's pace. Against it: growth "
             f"slowed to {100 * C['g_q3']:.0f} per cent in the latest quarter, and the library Netflix tried to buy went to a "
             "rival. <bookmark mark='c'/> The test is the revenue in Netflix's annual report for 2027, right or wrong.",
             base=[tag], steps=[claim, why, rule])

    def watch(self):
        g = VGroup(tx("What to watch", 22, WHITE, bold=True),
                   tx("churn: whether bundles keep people from cancelling", 18, DIS),
                   tx("advertising: the cheaper plans' share of streaming revenue", 18, AD),
                   tx("the merged groups: whether a bigger library catches the leader", 18, STOCK)
                   ).arrange(DOWN, aligned_edge=LEFT, buff=0.34).move_to([0, 0.2, 0])
        tag = estimate_tag("this series' reading", size=12)
        beat(self,
             "Three things will decide it, and the industry with it. <bookmark mark='a'/> Churn: whether the new bundles keep "
             "people from cancelling. <bookmark mark='b'/> Advertising: how much of streaming's revenue comes from the cheaper "
             "plans with ads, the subject of Part 38. <bookmark mark='c'/> And the merged groups: whether a bigger library is "
             "enough to catch the leader.",
             base=[tag], steps=[g[:2], g[2], g[3]])
