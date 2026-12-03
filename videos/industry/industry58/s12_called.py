from __future__ import annotations

from videos.industry.industry58.common import *  # noqa: F403


class Called(VoiceoverScene):
    def construct(self):
        card(self, 10, "Called it?", "Did the break-ups happen when the companies said they would?",
             "Chapter ten. Called it? Two of America's oldest conglomerates announced their break-ups with dates attached. "
             "What did they say, and what happened?", lit=("change",))
        self.ge()
        self.ge_done()
        self.honeywell()
        self.verdict()
        self.ours()
        self.watch()

    def ge(self):
        q = quote(["'Pursuing a tax-free spin-off of GE Healthcare ... in early 2023'",
                   "'... and then pursuing a tax-free spin-off of this business",
                   "[Renewable Energy, Power and Digital] in early 2024.'"],
                  "General Electric, press release of 9 November 2021 (exhibit 99.1 to Form 8-K)", size=22).move_to([0, 0.5, 0])
        src = source("General Electric, Form 8-K of 9 November 2021", size=12)
        beat(self,
             "<bookmark mark='a'/> In November 2021 GE announced it would become three companies: the healthcare business "
             "spun off in early 2023, the energy businesses in early 2024, and the jet engine maker left as GE.",
             base=[src], steps=[q])

    def ge_done(self):
        C = R["called"]
        rows = [["", "promised", "done"], ["GE HealthCare", f"early {C['ge_plan'][0]}", C["ge_done"][0]],
                ["GE Vernova (energy)", f"early {C['ge_plan'][1]}", C["ge_done"][1]]]
        t = ctable(rows, col_x=[-5.0, -1.2, 1.8], top=1.2, row_h=0.9, size=21, colors=[WHITE, HEAD, GAIN])
        src = source("GE, Form 8-K of 9 November 2021; dates of separation from GE's Forms 10-K (Part 18's Register)", size=12)
        beat(self,
             f"<bookmark mark='a'/> GE HealthCare separated on {C['ge_done'][0]}. <bookmark mark='b'/> GE Vernova on "
             f"{C['ge_done'][1]}. Both on time.",
             base=[t[0], src], steps=[t[1], t[2]])

    def honeywell(self):
        C = R["called"]
        q = quote(["'The separation is targeted to be completed in the second half of 2026'"],
                  "Honeywell, Form 8-K of 6 February 2025", size=24).move_to([0, 1.0, 0])
        done = tx(f"done: {C['hon_done']}, two days before the second half began", 21, GAIN, bold=True).move_to([0, -1.0, 0])
        fit(done)
        src = source("Honeywell, Form 8-K of 6 February 2025; Form 10-Q for the third quarter of 2026", size=12)
        beat(self,
             "<bookmark mark='a'/> In February 2025 Honeywell announced it would separate its automation and aerospace "
             "businesses, 'targeted to be completed in the second half of 2026'. <bookmark mark='b'/> It completed the "
             f"aerospace spin-off on {C['hon_done']}, two days before the second half began.",
             base=[src], steps=[q, done])

    def verdict(self):
        lines = [("Verdict: right, both times, Honeywell's a little early", GAIN),
                 ("break-ups are easier to promise and keep than most corporate plans", GREY_A),
                 ("nothing is sold, so no buyer or regulator can say no", GREY_A),
                 ("contrast Part 57's factory promise: building is harder than dividing", GREY_A)]
        g = VGroup(*[tx(t, 24 if i == 0 else 18, c, bold=(i == 0)) for i, (t, c) in enumerate(lines)]
                   ).arrange(DOWN, aligned_edge=LEFT, buff=0.3).move_to([0, 0.2, 0])
        for m in g:
            fit(m)
        tag = estimate_tag("this series' verdict", size=12)
        beat(self,
             "<bookmark mark='a'/> The verdict: right, both times, and Honeywell slightly early. <bookmark mark='b'/> And our "
             "verdict on the larger point: break-ups are easier to promise and keep than most corporate plans. "
             "<bookmark mark='c'/> "
             "nothing is sold, so no buyer can walk away and no competition authority needs to approve. <bookmark mark='d'/> "
             "Compare Part 57, where a promised factory ran years late: building is harder than dividing.",
             base=[tag], steps=list(g))

    def ours(self):
        C = R["called"]
        claim = VGroup(tx("Our call, 2 December 2026", 20, LOSS, bold=True),
                       tx(f"Meta's Reality Labs will lose less in 2027 than in 2026 (Meta expects about $18-19bn for 2026; "
                          f"2025: {bn(C['rl25'], 1)}).", 18, WHITE, bold=True),
                       tx(f"Probability: {100 * C['prob']:.0f}%", 21, LOSS, bold=True)).arrange(DOWN, aligned_edge=LEFT, buff=0.12).move_to([0, 1.7, 0])
        for m in claim:
            fit(m)
        why = bullets([f"for: the loss fell in 2026, $12.8bn in nine months against $13.2bn a year before, on lower costs",
                       "for: the apps' profit fell in 2026 as data centre costs rose; every dollar is contested",
                       f"against: it rose every year from 2020 to 2025, from {bn(-R['hook']['rl20'], 1)} to {bn(C['rl25'], 1)}",
                       "against: new devices, such as its AI glasses, may need more spending before they pay"], size=15).move_to([0, -0.9, 0])
        rule = tx("scored on Meta's Form 10-K for 2027: Reality Labs' loss from operations, 2027 against 2026 as reported there", 15, GREY_B).to_edge(DOWN, buff=0.7)
        fit(rule)
        tag = estimate_tag("this series' call, logged in explainer/industry/calls.py", size=12)
        beat(self,
             "Then a forecast of our own, about the company this film began with. <bookmark mark='a'/> Meta's Reality Labs "
             f"will lose less in 2027 than in 2026. We put the chance at {100 * C['prob']:.0f} per cent. <bookmark mark='b'/> "
             "For it: the loss fell slightly in the first nine months of 2026, on lower costs, and the apps' profit fell as "
             "the costs of data centres rose, so every dollar at the top is contested. Against it: the loss rose every year "
             "from 2020 to 2025, and new devices may need more spending before they pay. <bookmark mark='c'/> The test is "
             "Meta's annual report for 2027, which will set the two years side by side.",
             base=[tag], steps=[claim, why, rule])

    def watch(self):
        items = [("segments", "each giant's segment table: who earns, who spends", CORE),
                 ("capital", "capital spending against operating cash, quarter by quarter", HEAD),
                 ("courts", "the remedies in the advertising technology case, and the appeals", LOSS),
                 ("spin-offs", "the next announced separations, and whether they keep their dates", GAIN)]
        g = VGroup(*[VGroup(tx(n, 18, c, bold=True), tx(d, 14, GREY_A)).arrange(RIGHT, buff=0.3) for n, d, c in items]
                   ).arrange(DOWN, aligned_edge=LEFT, buff=0.42).move_to([0, 0.0, 0])
        for row in g:
            fit(row)
        hd = tx("What to watch", 22, WHITE, bold=True).to_edge(UP, buff=0.6)
        tag = estimate_tag("this series' watch list", size=12)
        beat(self,
             "What to watch? <bookmark mark='a'/> Every giant's segment table: who earns, who spends. <bookmark mark='b'/> "
             "Capital spending against operating cash. <bookmark mark='c'/> The remedies in Google's advertising technology "
             "case. <bookmark mark='d'/> And the next separations, and whether they keep their dates.",
             base=[hd, tag], steps=list(g))
