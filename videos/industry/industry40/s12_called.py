from __future__ import annotations

from videos.industry.industry40.common import *  # noqa: F403


class Called(VoiceoverScene):
    def construct(self):
        card(self, 10, "Called it?", "How good was a publisher at forecasting its own biggest game, and will the game pay as promised?",
             "Chapter ten. Called it? A publisher's own release dates for the most awaited game of the decade, scored against "
             "the day it shipped; and our call on the year it ships in.", lit=("change",))
        self.dates()
        self.verdict()
        self.ours()
        self.needs()
        self.watch()

    def dates(self):
        rows = [["told shareholders in", "Grand Theft Auto VI would be released"],
                ["May 2024 (10-K)", "in the fall of calendar 2025"],
                ["May 2025 (10-K)", "on 26 May 2026"],
                ["May 2026 (10-K)", "on 19 November 2026"],
                ["20 November 2026", "released on 19 November: $3.79bn of sales on day one, by its estimate"]]
        cols = [None, [GREY_A, LOSS], [GREY_A, LOSS], [GREY_A, PROFIT], [STOCK, STOCK]]
        t = table(rows, col_x=[-6.0, -2.6], top=1.8, row_h=0.85, size=18, colors=cols)
        src = source("Take-Two Interactive, Forms 10-K for fiscal 2024, 2025 and 2026; press release of 20 November 2026 (Form 8-K)", size=12)
        beat(self,
             "First, a company's own words, from its annual reports. <bookmark mark='a'/> In May 2024 Take-Two said Grand Theft "
             "Auto VI would come out in the autumn of 2025. <bookmark mark='b'/> A year later, the date was 26 May 2026. "
             "<bookmark mark='c'/> A year after that, 19 November 2026. <bookmark mark='d'/> And on 19 November 2026 it shipped.",
             base=[src, t[0]], steps=[t[1], t[2], t[3], t[4]])

    def verdict(self):
        c = stat_cards([("2 delays", "and about fourteen months later than first said", LOSS), ("0 days", "late against the last date given", PROFIT)],
                       y=0.4, size=44, span=10)
        tag = estimate_tag("this series' scoring", size=12)
        beat(self,
             "<bookmark mark='a'/> Scored: two delays, and about fourteen months later than first promised. <bookmark mark='b'/> "
             "But the third date held to the day. The delays cost a year of revenue and did not cost the game: players waited, and then bought it in the largest numbers the publisher had seen. A hit can afford to be "
             "late; a flop cannot.",
             base=[tag], steps=list(c))

    def ours(self):
        C = R["called"]
        claim = VGroup(tx("Our call, 29 November 2026", 20, PUB, bold=True),
                       tx(f"Take-Two's Net Bookings for fiscal 2027 (to March 2027) will be at least ${C['target']:.1f} billion,", 21, WHITE, bold=True),
                       tx("the top of its own outlook.", 21, WHITE, bold=True),
                       tx(f"Probability: {100 * C['prob']:.0f}%", 21, PUB, bold=True)).arrange(DOWN, aligned_edge=LEFT, buff=0.12).move_to([0, 1.7, 0])
        why = bullets([f"for: ${C['dayone']:.2f}bn of retail sales on day one and {C['pre']}m copies sold before release, by its estimate",
                       f"for: the outlook of ${C['lo']:.1f}-{C['hi']:.1f}bn was set on 9 November, before the launch",
                       f"against: the first half brought only ${C['h1']:.2f}bn; retail sales are not all Take-Two's (stores take their cut)"],
                      size=16).move_to([0, -0.9, 0])
        rule = tx(f"scored on Take-Two's Form 10-K for fiscal 2027: Net Bookings as reported; true if ${C['target']:.1f}bn or more", 15, GREY_B).to_edge(DOWN, buff=0.7)
        tag = estimate_tag("this series' call, logged in explainer/industry/calls.py", size=12)
        beat(self,
             "Our own forecast, then, written down where it can be checked. <bookmark mark='a'/> Take-Two's net bookings for "
             f"the year to March 2027 will reach at least {C['target']:.1f} billion dollars, the top of its own outlook; we put "
             f"the chance at {100 * C['prob']:.0f} per cent. "
             f"<bookmark mark='b'/> For: the publisher set that outlook on 9 November, ten days before a launch it then called "
             "the biggest in entertainment. Against: the first half of the year brought only "
             f"{C['h1']:.1f} billion, and the day-one figure is retail sales, part of which the stores keep. <bookmark mark='c'/> "
             "The answer arrives with its annual report in May 2027.",
             base=[tag], steps=[claim, why, rule])

    def needs(self):
        C = R["called"]
        need = C["target"] - C["h1"]
        items = [("first half, April to September 2026, reported", C["h1"], PUB, bn(C["h1"], 2)),
                 ("second half, needed for our call", need, STOCK, bn(need, 2)),
                 ("the whole of fiscal 2026, for scale", C["nb26"], GREY_B, bn(C["nb26"], 2))]
        rows = hbars(items, max_value=7.5, x0=0.8, top=1.3, row=1.1, length=5.0, size=16, bar_h=0.6)
        hd = tx("What the call needs: Take-Two's net bookings, $bn", 22, WHITE, bold=True).to_edge(UP, buff=0.8)
        src = source("Take-Two, Form 10-Q to 30 September 2026 and Form 10-K for fiscal 2026; this series' calculation", size=12)
        beat(self,
             f"<bookmark mark='a'/> Take-Two booked {C['h1']:.1f} billion dollars in the first half of the year, before the game. "
             f"<bookmark mark='b'/> For our call to come true, the second half must bring {need:.1f} billion, "
             f"<bookmark mark='c'/> {100 * need / C['nb26']:.0f} per cent of everything it booked in the whole of the year before. "
             "That is what the launch has to do in about four months.",
             base=[rows.axis, hd, src], steps=list(rows))

    def watch(self):
        g = VGroup(tx("What to watch", 22, WHITE, bold=True),
                   tx("the stores: whether courts and laws lower the 30%", 18, STORE),
                   tx("live services: how long players keep paying inside the biggest games", 18, LIVE),
                   tx("the next consoles: who wins the launch-price contest of chapter one", 18, HW)
                   ).arrange(DOWN, aligned_edge=LEFT, buff=0.34).move_to([0, 0.2, 0])
        tag = estimate_tag("this series' reading", size=12)
        beat(self,
             "Three things to watch. <bookmark mark='a'/> The stores: whether courts and new laws bring the thirty per cent "
             "down. <bookmark mark='b'/> Live services: how long players keep paying inside the biggest games. "
             "<bookmark mark='c'/> And the next generation of consoles, and the launch-price contest of chapter one.",
             base=[tag], steps=[g[:2], g[2], g[3]])
