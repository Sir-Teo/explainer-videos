from __future__ import annotations

from videos.industry.industry57.common import *  # noqa: F403


class Called(VoiceoverScene):
    def construct(self):
        card(self, 10, "Called it?", "Did the promise to build a chokepoint at home come true on time?",
             "Chapter ten. Called it? In January 2022 Intel made the boldest promise of the reshoring years, the years when "
             "firms and governments set out to bring production home. What did it say, and what did its own filing say four "
             "years later?", lit=("change",))
        self.promise()
        self.outcome()
        self.verdict()
        self.ours()
        self.watch()

    def promise(self):
        C = R["called"]
        q = quote(["'Construction is expected to begin in late 2022,", "with production coming online at the end of 2025.'"],
                  "Intel, announcing its Ohio site, 21 January 2022", size=26).move_to([0, 0.4, 0])
        src = source("Intel press release, 21 January 2022", size=12)
        beat(self,
             "<bookmark mark='a'/> The promise: two leading-edge fabs in Ohio, building to start in late 2022, and production "
             f"coming online at the end of {C['promised']}. Intel called it the largest single private-sector investment in "
             "Ohio's history, and it was announced more than six months before the chips law that would help pay for it was "
             "signed.",
             base=[src], steps=[q])

    def outcome(self):
        C = R["called"]
        q = quote(["'... [we] slowed the pace of construction", "for our new Ohio fab ...'"],
                  f"Intel, Form 10-K for {C['slowed']}", size=26).move_to([0, 0.6, 0])
        note = tx("the same filing describes Ohio as an investment 'in the long term'", 17, GREY_A).move_to([0, -1.7, 0])
        fit(note)
        src = source(f"Intel Corporation, Form 10-K for {C['slowed']} (filed January 2026)", size=12)
        beat(self,
             f"<bookmark mark='a'/> The outcome: Intel's annual report for {C['slowed']}, filed in January 2026, says that in "
             f"{C['slowed']} it slowed the pace of construction for the Ohio fab. <bookmark mark='b'/> No production came online "
             "at the end of 2025; the filing speaks of Ohio as an investment for the long term.",
             base=[src], steps=[q, note])

    def verdict(self):
        C = R["called"]
        g = VGroup(tx("Verdict: wrong on the date", 24, SHOCK, bold=True),
                   tx(f"production promised for the end of {C['promised']}; construction slowed in {C['slowed']}", 18, GREY_A),
                   tx("the filing's reasons: demand, Intel's finances, and the wait for an outside customer", 18, GREY_A),
                   tx(f"TSMC's Arizona plan went the other way: {bn(R['states']['az'])} in 2020, {bn(R['states']['az_now'])} by 2026", 18, GREY_A),
                   tx("moving a chokepoint is a decade's work, and the first promises run early", 18, GREY_A)
                   ).arrange(DOWN, aligned_edge=LEFT, buff=0.3).move_to([0, 0.2, 0])
        for m in g:
            fit(m)
        tag = estimate_tag("this series' verdict; reasons from Intel's 10-K for 2025", size=12)
        beat(self,
             "<bookmark mark='a'/> The verdict: wrong on the date. <bookmark mark='b'/> Production was promised for the end of "
             f"{C['promised']}; in {C['slowed']} construction was slowed instead. <bookmark mark='c'/> The filing gives Intel's "
             "own reasons: weaker demand, financial results that constrained its spending, and the wait for a large outside "
             "customer for its newest process. <bookmark mark='d'/> TSMC's Arizona plan went the other way, growing from "
             f"{R['states']['az']:.0f} billion dollars to {R['states']['az_now']:.0f} billion. <bookmark mark='e'/> Our "
             "verdict on the larger question: moving a chokepoint takes a decade, and the first promises run early.",
             base=[tag], steps=list(g))

    def ours(self):
        C = R["called"]
        claim = VGroup(tx("Our call, 1 December 2026", 20, SEA, bold=True),
                       tx(f"In the second half of 2027, ships through the Suez Canal will average fewer than {C['threshold']:.0f} "
                          f"a day (2023: {C['suez23']:.0f}; {C['last_label']}: {C['suez_last']:.0f}).", 18, WHITE, bold=True),
                       tx(f"Probability: {100 * C['prob']:.0f}%", 21, SEA, bold=True)).arrange(DOWN, aligned_edge=LEFT, buff=0.12).move_to([0, 1.7, 0])
        for m in claim:
            fit(m)
        why = bullets(["for: insurers and shipping lines move slowly, and the long route is now built into schedules",
                       f"for: in 2025, two years on, traffic still averaged only {C['suez25']:.0f} a day",
                       "against: a lasting settlement in the region could bring the lines back within months",
                       "against: the Cape route costs fuel and ships, a standing reason to return"], size=15).move_to([0, -0.9, 0])
        rule = tx("scored on IMF PortWatch's monthly means of daily transit calls, July-December 2027", 15, GREY_B).to_edge(DOWN, buff=0.7)
        fit(rule)
        tag = estimate_tag("this series' call, logged in explainer/industry/calls.py", size=12)
        beat(self,
             "Then a forecast of our own, logged on the first of December 2026, about a lane that has not yet reopened. "
             f"<bookmark mark='a'/> In the second half of 2027, the Suez Canal will average fewer than {C['threshold']:.0f} ships "
             f"a day, against {C['suez23']:.0f} in 2023. We put the chance at {100 * C['prob']:.0f} per cent. "
             "<bookmark mark='b'/> For it: shipping lines and their insurers return slowly, and even in 2025 traffic averaged "
             f"only {C['suez25']:.0f} a day. Against it: a lasting settlement in the region could bring the lines back within "
             "months, and the long way round costs them fuel and ships every week. <bookmark mark='c'/> The referee is "
             "PortWatch: its monthly figures for July to December 2027 will be in early in 2028, and so will our score.",
             base=[tag], steps=[claim, why, rule])

    def watch(self):
        items = [("sea", "transits through Suez, Bab el-Mandeb and round the Cape", SEA),
                 ("minerals", "China's export licences for gallium, germanium, graphite and rare earths", CN),
                 ("chips", "export rules on chips and tools, and when the new fabs reach volume", CHIP),
                 ("stocks", "inventory-to-sales ratios, the cushion that buys time", STOCK)]
        g = VGroup(*[VGroup(tx(n, 18, c, bold=True), tx(d, 14, GREY_A)).arrange(RIGHT, buff=0.3) for n, d, c in items]
                   ).arrange(DOWN, aligned_edge=LEFT, buff=0.42).move_to([0, 0.0, 0])
        for row in g:
            fit(row)
        hd = tx("What to watch", 22, WHITE, bold=True).to_edge(UP, buff=0.6)
        tag = estimate_tag("this series' watch list", size=12)
        beat(self,
             "What to watch? <bookmark mark='a'/> The ships through the canals and round the Cape. <bookmark mark='b'/> China's "
             "licences for the minerals. <bookmark mark='c'/> The rules on chips and chip tools, and when the new factories "
             "reach full output. <bookmark mark='d'/> And the stocks firms hold, the cushion that buys time when a link breaks. "
             "Beyond those four, watch the weather: the Panama Canal's lake showed in 2023 that a dry year can narrow a lane "
             "as surely as a war.",
             base=[hd, tag], steps=list(g))
