from __future__ import annotations

from videos.industry.industry61.common import *  # noqa: F403


class Called(VoiceoverScene):
    def construct(self):
        card(self, 10, "Called it?", "Did the dealmakers and the forecasters get their dates and numbers right?",
             "Chapter ten. Called it? A cross-border deal's closing date, and a forecast of India's steel demand.",
             lit=("change",))
        self.deal()
        self.sro()
        self.outcome()
        self.verdict()
        self.ours()
        self.watch()

    def deal(self):
        q = quote(["'The transaction is expected to close in the second", "or third quarter of calendar year 2024.'"],
                  "Nippon Steel and U. S. Steel, 18 December 2023", size=24).move_to([0, 1.0, 0])
        c = stat_cards([("18 June 2025", "the deal completed", DEAD)], y=-1.5, size=32, span=6.0)
        src = source("Joint press release of 18 December 2023; U. S. Steel, Form 8-K of 18 June 2025", size=12)
        beat(self,
             "<bookmark mark='a'/> First, a cross-border deal. In December 2023 Nippon Steel and U. S. Steel said their "
             "merger was expected to close in the second or third quarter of 2024. <bookmark mark='b'/> It closed on 18 "
             "June 2025, about a year late, after reviews that the companies' own announcement did not foresee.",
             base=[src], steps=[q, c])

    def sro(self):
        q = quote(["'We are maintaining our robust growth projections for India,", "anticipating an 8.0% increase in steel demand",
                   "over 2024 and 2025.'"], "World Steel Association, Short Range Outlook, 14 October 2024", size=22
                  ).move_to([0, 0.8, 0])
        src = source("World Steel Association, Short Range Outlook, 14 October 2024", size=12)
        beat(self,
             "<bookmark mark='a'/> Second, a forecast. In October 2024 the World Steel Association, whose members are the "
             "steelmakers themselves, expected India's steel demand to grow 8.0 per cent in 2024 and again in 2025.",
             base=[src], steps=[q])

    def outcome(self):
        I = R["called"]
        items = [("forecast, 2024 and 2025", I["sro"], OLD, f"{I['sro']:.1f}%"), ("what happened, 2024", I["growth24"], IN,
                 f"{I['growth24']:.1f}%"), ("what happened, 2025", I["growth25"], IN, f"{I['growth25']:.1f}%")]
        rows = hbars(items, max_value=14, x0=0.6, top=1.4, row=0.95, length=5.0, size=19, bar_h=0.55)
        hd = tx("India's apparent steel use, growth a year", 21, WHITE, bold=True).to_edge(UP, buff=0.6)
        src = source("World Steel Association, World Steel in Figures 2026 (apparent steel use 2023-2025); this series' growth rates", size=12)
        beat(self,
             f"<bookmark mark='a'/> What happened: India's use of finished steel grew {I['growth24']:.1f} per cent in 2024, "
             f"<bookmark mark='b'/> faster than forecast, and {I['growth25']:.1f} per cent in 2025, almost exactly as "
             "forecast.",
             base=[rows.axis, hd, src], steps=[VGroup(rows[0], rows[1]), rows[2]])

    def verdict(self):
        I = R["called"]
        g = VGroup(tx("Verdict", 26, NEW, bold=True),
                   tx("the deal's date: wrong, by about a year", 19, DEAD),
                   tx(f"worldsteel on India: too low for 2024 ({I['growth24']:.1f}% against 8.0%), right for 2025", 19, LIVE),
                   tx("two cases, not a law: a deal ran late; a building boom beat its forecast", 19, WHITE)
                   ).arrange(DOWN, aligned_edge=LEFT, buff=0.3).move_to([0, 0.2, 0])
        for m in g:
            fit(m)
        tag = estimate_tag("this series' verdict", size=12)
        beat(self,
             "<bookmark mark='a'/> The verdict. The deal's date was wrong by about a year. <bookmark mark='b'/> worldsteel's "
             f"India forecast was too low for 2024 and right for 2025. <bookmark mark='c'/> Two cases are not a law. But "
             "here a deal that crossed rule books ran late, and a country in a building boom used more steel than the "
             "forecasters expected.",
             base=[tag], steps=[VGroup(g[0], g[1]), g[2], g[3]])

    def ours(self):
        C = R["called"]
        claim = VGroup(tx("Our call, 2 December 2026", 20, NEW, bold=True),
                       tx(f"India will make more than {C['threshold']} million tonnes of crude steel in 2027 ({C['india25']:.1f}m in 2025).", 19, WHITE, bold=True),
                       tx(f"Probability: {100 * C['prob']:.0f}%", 21, NEW, bold=True)).arrange(DOWN, aligned_edge=LEFT, buff=0.12).move_to([0, 1.7, 0])
        for m in claim:
            fit(m)
        why = bullets([f"for: it needs about {C['need']:.0f}% a year; it grew {100 * (C['india25'] / C['india24'] - 1):.0f}% in 2025 and "
                       f"{100 * (C['india24'] / C['india23'] - 1):.0f}% in 2024",
                       "for: demand at home grew 8% or more in each of the last two years",
                       "against: a slowdown in building, or a flood of cheaper imports",
                       "against: new mills take years, and can slip"], size=15).move_to([0, -0.9, 0])
        rule = tx("scored on the World Steel Association's figure for India's 2027 crude steel production", 15, GREY_B).to_edge(DOWN, buff=0.7)
        fit(rule)
        tag = estimate_tag("this series' call, logged in explainer/industry/calls.py", size=12)
        beat(self,
             "<bookmark mark='a'/> And a forecast of our own, written down on the second of December 2026: India will make "
             f"more than {C['threshold']} million tonnes of crude steel in 2027, up from {C['india25']:.0f} million in 2025. "
             f"The odds we put on it: {100 * C['prob']:.0f} per cent. <bookmark mark='b'/> Why so confident? It needs only "
             "about six per cent growth a year, less than India has managed lately. Why not more? Building could slow, "
             "cheap steel from China could take the market, and new mills are often late. <bookmark mark='c'/> The World "
             "Steel Association's figure for 2027, out early in 2028, decides it.",
             base=[tag], steps=[claim, why, rule])

    def watch(self):
        items = [("China", "exports, and output against its falling use at home", CN),
                 ("India", "new mills and capacity, and imports", IN),
                 ("America", "tariffs, and Nippon Steel's investments in U. S. Steel", US),
                 ("Korea and Japan", "output falling as China exports", KR)]
        g = VGroup(*[VGroup(tx(a, 18, c, bold=True), tx(b, 15, WHITE)).arrange(RIGHT, buff=0.3) for a, b, c in items]
                   ).arrange(DOWN, aligned_edge=LEFT, buff=0.35).move_to([0, -0.1, 0])
        for m in g:
            fit(m)
        tag = estimate_tag("this series' watch list", size=12)
        beat(self,
             "<bookmark mark='a'/> What to watch: China's exports, and its output against its falling use at home. India's "
             "new mills and imports. America's tariffs, and what Nippon Steel invests in U. S. Steel. And Korea's and "
             "Japan's output, as China sells abroad.",
             base=[head("What to watch"), tag], steps=[g])
