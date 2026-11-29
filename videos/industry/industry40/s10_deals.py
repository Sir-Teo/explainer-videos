from __future__ import annotations

from videos.industry.industry40.common import *  # noqa: F403


class Deals(VoiceoverScene):
    def construct(self):
        card(self, 8, "The buyers", "Who is buying the publishers, and why?",
             "Chapter eight. The buyers. In three years two of America's best-known game publishers changed hands.",
             lit=("change", "moat"))
        self.activision()
        self.ea()
        self.bought()
        self.multiple()
        self.why()

    def activision(self):
        D = R["deals"]
        c = stat_cards([("13 Oct 2023", "Microsoft completes its purchase of Activision Blizzard", HW),
                        (f"${D['atvi']}", "a share, in cash", HW), (bn(D["msft"], 1), "total price", HW)], y=0.4, size=38, span=12)
        src = source("Activision Blizzard, Form 8-K, 13 October 2023; Microsoft, Form 10-K for fiscal 2026", size=12)
        beat(self,
             "<bookmark mark='a'/> In October 2023 Microsoft completed its purchase of Activision Blizzard, agreed almost two "
             f"years before. <bookmark mark='b'/> It paid {D['atvi']} dollars a share in cash, <bookmark mark='c'/> "
             f"{D['msft']} billion dollars in all, for a company whose revenue had been {D['atvi_rev']:.1f} billion a year.",
             base=[src], steps=list(c))

    def ea(self):
        D = R["deals"]
        c = stat_cards([("4 Aug 2026", "Electronic Arts taken private", PUB), (f"${D['ea']}", "a share, in cash", PUB),
                        ("PIF, Silver Lake, Affinity", "the buyers: Saudi Arabia's fund and two investment firms", STOCK)], y=0.4, size=34, span=12.6)
        src = source("Electronic Arts, Form 8-K, 4 August 2026", size=12)
        beat(self,
             "<bookmark mark='a'/> And on 4 August 2026, Electronic Arts, the maker of the football and American football games "
             f"of chapter five, stopped being a public company. <bookmark mark='b'/> Its owners were paid {D['ea']} dollars a "
             "share in cash <bookmark mark='c'/> by a group led by Saudi Arabia's Public Investment Fund with the investment "
             "firms Silver Lake and Affinity Partners.",
             base=[src], steps=list(c))

    def bought(self):
        D = R["deals"]
        live = R["live"]["ea"]
        c = stat_cards([(bn(D["ea_rev"], 2), "Electronic Arts' revenue, fiscal 2026", PUB),
                        (bn(D["ea_op"], 2), "its operating income", PROFIT),
                        (f"{live}%", "of revenue from live services", LIVE)], y=0.4, size=40, span=12)
        src = source("Electronic Arts, Form 10-K for fiscal 2026", size=12)
        beat(self,
             "What did the buyers get? <bookmark mark='a'/> A company with "
             f"{D['ea_rev']:.1f} billion dollars of revenue in its last public year, <bookmark mark='b'/> {D['ea_op']:.1f} billion "
             f"of operating income, <bookmark mark='c'/> and {live} per cent of its revenue from live services: the packs of "
             "players in its football games, the seasons of its shooters, money that comes back every year from players who "
             "already own the game. A buyer of a games company today is buying those habits more than any single game.",
             base=[src], steps=list(c))

    def multiple(self):
        D = R["deals"]
        items = [("price paid for Activision Blizzard", D["msft"], HW, bn(D["msft"], 1)),
                 ("its revenue in its last public year, 2022", D["atvi_rev"], PUB, bn(D["atvi_rev"], 2)),
                 ("its operating income that year", D["atvi_op"], PROFIT, bn(D["atvi_op"], 2))]
        rows = hbars(items, max_value=80, x0=1.0, top=1.2, row=1.1, length=4.8, size=16, bar_h=0.6)
        hd = tx("What Microsoft paid, against what Activision earned", 22, WHITE, bold=True).to_edge(UP, buff=0.8)
        src = source("Microsoft, Form 10-K for fiscal 2026; Activision Blizzard via SEC company facts", size=12)
        beat(self,
             f"<bookmark mark='a'/> Microsoft paid {D['msft']:.1f} billion dollars <bookmark mark='b'/> for a company with "
             f"{D['atvi_rev']:.1f} billion of revenue in its last public year: {D['msft'] / D['atvi_rev']:.0f} times its sales. "
             f"<bookmark mark='c'/> Its operating income that year was {D['atvi_op']:.1f} billion, so the price was "
             f"{D['msft'] / D['atvi_op']:.0f} years of it. A buyer pays that only if it believes the franchises will earn for "
             "decades, and that it can earn more from them than their old owner could.",
             base=[rows.axis, hd, src], steps=list(rows))

    def why(self):
        lines = [("franchises earn for decades, inside games that never end", LIVE),
                 ("a console maker wants the games its rivals' players want", HW),
                 ("a patient owner can wait for the hits", STOCK)]
        g = VGroup(*[tx(t, 20, c, bold=True) for t, c in lines]).arrange(DOWN, aligned_edge=LEFT, buff=0.45).move_to([0, -0.1, 0])
        tag = estimate_tag("this series' reading", size=12)
        beat(self,
             "Why buy? In this series' reading: <bookmark mark='a'/> a franchise earns for decades, inside games that never "
             "end. <bookmark mark='b'/> A console maker wants the games its rivals' players want. <bookmark mark='c'/> And an "
             "owner with patient money can wait out the years between hits, which public shareholders, watching every quarter, "
             "find hard.",
             base=[head("Why the publishers sold"), tag], steps=list(g))
