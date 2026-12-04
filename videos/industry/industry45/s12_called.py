from __future__ import annotations

from videos.industry.industry45.common import *  # noqa: F403


class Called(VoiceoverScene):
    def construct(self):
        card(self, 10, "Called it?", "How good is an insurer's promise to itself, and its forecast of what it owes?",
             "Chapter ten. Called it? Two of Progressive's forecasts, scored: its goal for every year, and its estimates of what "
             "each year's accidents will cost; then our call on next year.", lit=("change",))
        self.goal()
        self.score()
        self.reserves()
        self.ours()
        self.path()
        self.watch()

    def goal(self):
        C = R["called"]
        q = quote(["'... growing as fast as we can, at or below a companywide", f"{C['goal']} combined ratio on a calendar-year basis ...'"],
                  "Progressive, 2025 Annual Report", size=22).move_to([0, 0.6, 0])
        note = tx("a standing forecast: every year, at least four cents of profit on each premium dollar", 18, STOCK, bold=True).move_to([0, -1.4, 0])
        src = source("The Progressive Corporation, 2025 Annual Report", size=12)
        beat(self,
             "<bookmark mark='a'/> Progressive states its goal every year in the same words: grow as fast as it can, at a "
             f"combined ratio of {C['goal']} or better. <bookmark mark='b'/> It is a forecast the company makes about itself, "
             "every year, in public.",
             base=[src], steps=[q, note])

    def score(self):
        C = R["called"]
        cr = C["cr"]
        cells = VGroup()
        for y in sorted(cr):
            ok = cr[y] <= C["goal"]
            box = Square(0.55, stroke_width=0, fill_color=(PROFIT if ok else CLAIM), fill_opacity=0.85)
            lab = tx(f"{y % 100:02d}", 12, "#0E1117", bold=True).move_to(box)
            cells.add(VGroup(box, lab))
        cells.arrange_in_grid(rows=3, cols=10, buff=0.12).move_to([0, 0.4, 0])
        c = tx(f"Scored: met in {C['met']} of {C['years']} years, 1996-2025; missed in {C['missed'][0]} and {C['missed'][1]}", 20, WHITE,
               bold=True).move_to([0, -1.6, 0])
        src = source("The Progressive Corporation, Annual Reports for 2005, 2010, 2015, 2020 and 2025; our scoring", size=12)
        beat(self,
             f"<bookmark mark='a'/> Scored over thirty years: green where the year came in at {C['goal']} or better, red where it "
             f"did not. <bookmark mark='b'/> It met the goal in {C['met']} of {C['years']} years, missing only around the turn of the "
             "century. A goal kept for thirty years, through two recessions, a pandemic and a burst of inflation, is "
             "less a forecast than a discipline: as we read it, prices go up whenever the ratio threatens the line.",
             base=[src], steps=[cells, c])

    def reserves(self):
        C = R["called"]
        rc = C["reserve_change"]
        assert 2 <= rc[2021] <= 3.2 and 2 <= rc[2022] <= 3.2 and 2.5 <= -rc[2023] <= 3.5 and 2.5 <= -rc[2024] <= 3.5
        items = [(f"accidents of {ay}", v, (CLAIM if v > 0 else PROFIT), f"{v:+.1f}%") for ay, v in C["reserve_change"].items()]
        rows = hbars(items, max_value=4, x0=0.6, top=1.4, row=0.9, length=4.0, size=17, bar_h=0.5)
        hd = tx("The second forecast: how far each first estimate has moved", 22, WHITE, bold=True).to_edge(UP, buff=0.7)
        note = tx("red: the first estimate was too low; green: too high", 15, GREY_A).to_edge(DOWN, buff=1.0)
        src = source("The Progressive Corporation, 2025 Annual Report: incurred claims development, direct car liability", size=12)
        beat(self,
             "<bookmark mark='a'/> Its reserves are the second forecast. For the direct car liability claims of chapter four, "
             "the first estimates for 2021 and 2022 turned out two to three per cent too low, in a burst of inflation; "
             "<bookmark mark='b'/> for 2023 and 2024, about three per cent too high, so far. Scored: "
             "within three per cent either way. For a forecast of injury claims years before they are settled, that is good.",
             base=[rows.axis, hd, src, note], steps=[rows[:2], rows[2:]])

    def ours(self):
        C = R["called"]
        claim = VGroup(tx("Our call, 29 November 2026", 20, STOCK, bold=True),
                       tx(f"Progressive's companywide combined ratio for 2027 will be {C['target']:.1f} or higher.", 20, WHITE, bold=True),
                       tx(f"Probability: {100 * C['prob']:.0f}%", 21, STOCK, bold=True)).arrange(DOWN, aligned_edge=LEFT, buff=0.12).move_to([0, 2.3, 0])
        why = bullets([f"for: it has cut rates in response to competition; October 2026 came in at {C['cr_oct']:.1f}",
                       "for: claims costs keep rising while prices have stopped",
                       f"against: {C['cr10m']:.1f} for the ten months of 2026, and {C['cr25']:.1f} in 2025",
                       "against: the company raises prices quickly when the ratio rises"], size=15)
        why.scale_to_fit_width(min(why.width, 7.2)).move_to([-2.7, -0.6, 0])
        items = [("2025", C["cr25"], GREY_B, f"{C['cr25']:.1f}"), ("2026, 10 months", C["cr10m"], STOCK, f"{C['cr10m']:.1f}"),
                 ("Oct 2026", C["cr_oct"], CLAIM, f"{C['cr_oct']:.1f}")]
        lo = 80.0
        top = max([v for _, v, _, _ in items] + [C["target"]]) + 3
        bars = vbars([(a, v - lo, c, t) for a, v, c, t in items], base_y=-2.4, height=2.9, width=0.7, gap=0.35, x0=2.9,
                     max_value=top - lo, size=13)
        y_t = -2.4 + 2.9 * (C["target"] - lo) / (top - lo)
        line = DashedLine([2.4, y_t, 0], [2.9 + 2 * 1.05 + 0.5, y_t, 0], stroke_color=WHITE, stroke_width=2, dash_length=0.08)
        ll = tx(f"the call: {C['target']:.1f} or higher", 13, WHITE, bold=True).next_to(line, UP, buff=0.06).align_to(line, LEFT)
        fl = tx(f"bars start at {lo:.0f}", 11, GREY_B).next_to(bars, DOWN, buff=0.45).align_to(bars, LEFT)
        rule = tx("scored on Progressive's 2027 Annual Report: total underwriting operations, 100 less the underwriting margin", 15,
                  GREY_B).to_edge(DOWN, buff=0.4)
        tag = estimate_tag("our call, logged in explainer/industry/calls.py", size=12)
        beat(self,
             "Our turn, on the record. <bookmark mark='a'/> The soft market will show in the numbers: Progressive's combined "
             f"ratio for 2027 will be {C['target']:.0f} or higher. We put the chance a little above even, at "
             f"{100 * C['prob']:.0f} per cent. <bookmark mark='b'/> For: it has been cutting rates to compete, and October came "
             f"in at {C['cr_oct']:.0f}. Against: the first ten months of 2026 came in at {C['cr10m']:.0f}, and the company has "
             "always raised prices fast when the ratio climbs. <bookmark mark='c'/> The answer comes with its annual report for "
             "2027, early in 2028.",
             base=[tag, fl], steps=[[claim, line, ll], [why, bars], rule])

    def path(self):
        C = R["called"]
        cr = {y: v for y, v in C["cr"].items() if y >= 2016}
        cr[2026] = C["cr10m"]
        ch = line_chart({"Progressive's combined ratio": (cr, PREM)}, x=(2016, 2028), y=(80, 100), xticks=list(range(2016, 2029, 2)),
                        yticks=[80, 85, 90, 95, 100], xfmt=lambda v: f"{int(v)}", yfmt=lambda v: f"{v:.0f}",
                        ylabel="companywide combined ratio (2026: the first ten months)", width=8.4, height=4.2, center=(-1.0, -0.45))
        tgt = DashedLine(ch.ax.c2p(2016, C["target"]), ch.ax.c2p(2028, C["target"]), color=STOCK, stroke_width=2)
        tl = tx(f"our call for 2027: {C['target']:.0f} or higher", 15, STOCK, bold=True).next_to(ch.ax.c2p(2028, C["target"]), UP, buff=0.08,
                                                                                          aligned_edge=RIGHT)
        goal = DashedLine(ch.ax.c2p(2016, C["goal"]), ch.ax.c2p(2028, C["goal"]), color=CLAIM, stroke_width=1.5)
        gl = tx(f"its goal: {C['goal']}", 14, CLAIM, bold=True).next_to(ch.ax.c2p(2016.5, C["goal"]), UP, buff=0.06, aligned_edge=LEFT)
        src = source("The Progressive Corporation, Annual Reports and October 2026 results; our call", size=12)
        L, Lb = ch.lines, ch.labels
        assert all(94 < cr[y] < 97 for y in (2021, 2022)) and all(87 <= cr[y] < 90 for y in (2024, 2025, 2026)) and cr[2026] > cr[2025]
        beat(self,
             "<bookmark mark='a'/> The path so far: the mid-nineties in 2021 and 2022, when claims costs ran ahead of prices; "
             f"then the high eighties, edging up this year. <bookmark mark='b'/> The call says 2027 comes in at {C['target']:.0f} or above, still well "
             "inside the company's own line.",
             base=[ch.frame, src, goal, gl], steps=[VGroup(L["Progressive's combined ratio"], Lb["Progressive's combined ratio"]), VGroup(tgt, tl)])

    def watch(self):
        g = VGroup(tx("What to watch", 22, WHITE, bold=True),
                   tx("rate cuts and advertising: the soft market's first signs", 18, PREM),
                   tx("reserve releases: last year's estimates quietly flattering this year", 18, EXP),
                   tx("catastrophes and the retreat from states where prices are capped", 18, CAT)
                   ).arrange(DOWN, aligned_edge=LEFT, buff=0.34).move_to([0, 0.2, 0])
        tag = estimate_tag("our reading", size=12)
        beat(self,
             "Three things to watch. <bookmark mark='a'/> Rate cuts and advertising: the first signs of a soft market. "
             "<bookmark mark='b'/> Reserve releases: when old estimates come down, they flatter the current year's profit. "
             "<bookmark mark='c'/> And catastrophes, and insurers leaving the states where they cannot charge what the risk needs.",
             base=[tag], steps=[g[:2], g[2], g[3]])
