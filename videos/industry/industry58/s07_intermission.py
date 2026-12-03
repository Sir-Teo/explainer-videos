from __future__ import annotations

from videos.industry.industry58.common import *  # noqa: F403


class Intermission(VoiceoverScene):
    def construct(self):
        self.shares()
        self.read()

    def shares(self):
        S = R["shares"]
        order = sorted(S.items(), key=lambda kv: -kv[1][1])
        items = [(f"{g}: {n}", v, LOSS if v > 100 else (CORE if v > 50 else GAIN), f"{v:.0f}%") for g, (n, v) in order]
        rows = hbars(items, max_value=135, x0=1.6, top=2.0, row=0.62, length=4.4, size=16, bar_h=0.38)
        hd = tx("Intermission: one core, many bets", 22, WHITE, bold=True).to_edge(UP, buff=0.3)
        sub = tx("the largest segment's share of the segments' operating profit, latest year", 15, GREY_A).next_to(hd, DOWN, buff=0.15)
        src = source("Forms 10-K and 20-F, segment information; Berkshire: pre-tax earnings; Alibaba: adjusted EBITA; this series' shares", size=12)
        beat(self,
             "An intermission, with one number for each giant: how much of its segments' profit comes from the biggest one. "
             "<bookmark mark='a'/> Above a hundred per cent means the other segments lose money in total: Alibaba's shopping "
             "sites and Meta's apps each earn more than all their company's segments together. <bookmark mark='b'/> Alphabet's search and YouTube, "
             "almost all of it. <bookmark mark='c'/> At the other end, Sony's games make less than a third.",
             base=[rows.axis, hd, sub, src], steps=[VGroup(rows[0], rows[1]), rows[2], VGroup(*rows[3:])])

    def read(self):
        lines = [("above 100%: a core paying for losses elsewhere", LOSS),
                 ("near 100%: one business with some small ones attached", CORE),
                 ("below 50%: a portfolio of businesses", GAIN)]
        lines_beat(self,
                   "<bookmark mark='a'/> Read it like this. Above a hundred per cent, a core business is paying for losses "
                   "elsewhere. <bookmark mark='b'/> Near a hundred, one business with some small ones attached. "
                   "<bookmark mark='c'/> Below half, a portfolio, which is what the old conglomerates were.",
                   lines, "this series' reading")
