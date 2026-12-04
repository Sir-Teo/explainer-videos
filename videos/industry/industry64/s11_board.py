from __future__ import annotations

from explainer.industry.board_scene import across_beat, board_beat
from explainer.industry.works import report as W
from videos.industry.industry64.common import *  # noqa: F403


class Board(VoiceoverScene):
    def construct(self):
        card(self, 9, "The Board", "How does death care compare with every other industry?",
             "Chapter nine. The Board. How does death care compare, row by row, with every other industry the films have covered?",
             lit=("unit", "make", "money", "who", "state", "next"))
        self.rows_()
        self.gap()
        board_beat(self, PART, intro="Now set those rows beside every other industry these films cover, each measured "
                                     "the same way.")
        self.reading()
        across_beat(self, PART, close="Death care, going by its one large listed firm, sits with the heavy ones, "
                                      "and earns about the heavy third's median.")
        self.checklist()
        self.lesson_()

    def rows_(self):
        B = R["board"]["rows"]
        rows = [["row", "death care", "note"]] + [[r, f, n] for r, f, n in B]
        t = ctable(rows, col_x=[-6.6, -2.4, 1.7], top=2.6, row_h=0.5, size=13, colors=[WHITE, NEW, GREY_A])
        for i, (r, f, n) in enumerate(B, 1):
            if f == "gap":
                t[i][1].set_color(DEAD)
        fit(t, 13.2)
        src = source("the Register: Census SAS and SUSB 2022; SCI's company facts and Form 10-K for 2025", size=12)
        beat(self,
             "<bookmark mark='a'/> The Board puts every industry on the same ten rows. Here is death care's. "
             f"<bookmark mark='b'/> Revenue: about {R['revenue']['total22']:.0f} billion dollars. Employment: some "
             "hundred and forty thousand people. Gross margin, capital intensity and return on "
             "capital, from the one large listed operator. <bookmark mark='c'/> Concentration: the largest firm handles "
             f"about {R['structure']['sci_share']:.0f} per cent of deaths. The cycle: set by deaths, not the economy. "
             f"Growth: about {R['revenue']['real_growth']:.1f} per cent a year in real terms over the decade to 2022. And no "
             "research and development reported.",
             base=[src, t[0]], steps=[VGroup(), VGroup(*t[1:6]), VGroup(*t[6:])])

    def gap(self):
        st = R["structure"]
        pay, rec = st["deathcare"]["payroll"], st["deathcare"]["receipts"]
        c = stat_cards([("gap", "value added: not published for death care", DEAD),
                        (f"${pay:.1f}bn", "payroll, 2022: a floor under it", CHECK),
                        (f"${rec:.1f}bn", "receipts, 2022: a ceiling over it", OLD)], y=1.3, size=34, span=12.0)
        L, x0, yb = 11.0, -5.5, -1.0
        k = L / rec
        track = Rectangle(width=L, height=0.5, stroke_width=0, fill_color="#151A23", fill_opacity=1).move_to([x0 + L / 2, yb, 0])
        floor = Rectangle(width=pay * k, height=0.5, stroke_width=0, fill_color=CHECK, fill_opacity=0.9)
        floor.move_to([x0 + pay * k / 2, yb, 0])
        floor.grow = LEFT
        band = Rectangle(width=(rec - pay) * k, height=0.5, stroke_width=0, fill_color=DEAD, fill_opacity=0.22)
        band.move_to([x0 + pay * k + (rec - pay) * k / 2, yb, 0])
        band.grow = LEFT
        q = tx("value added lies somewhere in here", 15, DEAD, bold=True).move_to(band)
        br = Brace(band, DOWN, buff=0.08, color=DEAD)
        ticks = VGroup(*[VGroup(Line([x0 + v * k, yb - 0.32, 0], [x0 + v * k, yb + 0.32, 0], stroke_color=GREY_B, stroke_width=1.5),
                                tx(t, 13, GREY_A).move_to([x0 + v * k, yb - 0.55, 0]))
                         for v, t in ((0, "0"), (pay, f"${pay:.1f}bn"), (rec, f"${rec:.1f}bn"))])
        src = source("US Census Bureau, Statistics of US Businesses 2022 (NAICS 8122)", size=12)
        beat(self,
             "<bookmark mark='a'/> One row is a gap. Value added, the industry's share of the economy, is not published "
             "for an industry this small. A gap is not a failure if it is marked as one, and bounded. <bookmark mark='b'/> "
             f"Value added is at least the payroll, {pay:.1f} billion dollars, <bookmark mark='c'/> "
             f"and less than the receipts, {rec:.1f} billion. The true figure lies somewhere "
             "between, and a report should say so rather than guess.",
             base=[src, track, ticks[0]], steps=[c[0], [c[1], floor, ticks[1]], [c[2], ticks[2], band, q, br]])

    def checklist(self):
        rep = R["board"]["report"]
        g = VGroup()
        for i, k in enumerate(W.CHECKLIST):
            ch = rep.checklist.get(k, "")
            g.add(VGroup(Dot(radius=0.07, color=LIVE if ch else DEAD), tx(k, 15, WHITE), tx(ch or "missing", 13, GREY_A)
                         ).arrange(RIGHT, buff=0.18))
        cols = VGroup(VGroup(*g[:8]).arrange(DOWN, aligned_edge=LEFT, buff=0.22),
                      VGroup(*g[8:]).arrange(DOWN, aligned_edge=LEFT, buff=0.22)).arrange(RIGHT, buff=1.0, aligned_edge=UP)
        cols.move_to([0, -0.2, 0])
        fit(cols)
        hd = tx(f"The coverage checklist: {100 * R['board']['coverage']:.0f}%", 21, WHITE, bold=True).to_edge(UP, buff=0.5)
        tag = estimate_tag("the series' coverage checklist (SYLLABUS 1.1), as the Works' report", size=12)
        beat(self,
             "<bookmark mark='a'/> And the checklist every part meets: fifteen things a viewer should be "
             "able to say about an industry, from the product and its segments to how to read the industry's news. "
             "<bookmark mark='b'/> This report covers all fifteen, each in a chapter. The checklist is how a report knows "
             "it is finished, and the Board is how one industry is compared with the rest.",
             base=[hd, tag], steps=[cols[0], cols[1]])

    def reading(self):
        rows = [["", "death care", "how it compares (this series' reading)"],
                ["margin", f"{R['sci']['gm']:.0f}% gross (SCI)", "a service business, middling"],
                ["return", f"{R['sci']['roic_median']:.0f}% (SCI)", "steady, near a typical cost of capital or above"],
                ["cycle", "deaths", "among the least tied to the economy"],
                ["growth", f"{R['revenue']['real_growth']:+.1f}% a year, real", "slow; volume up, spend per death down"],
                ["concentration", f"{R['structure']['sci_share']:.0f}% (largest)", "low nationally; local markets differ"]]
        t = ctable(rows, col_x=[-6.2, -3.4, 0.4], top=1.9, row_h=0.68, size=17, colors=[WHITE, NEW, OLD])
        tag = estimate_tag("this series' reading", size=12)
        beat(self,
             "<bookmark mark='a'/> Read across the rows, death care is an unusual business. <bookmark mark='b'/> Middling "
             "margins and steady returns. A cycle tied to deaths, not to the economy. <bookmark mark='c'/> Slow growth, "
             "because volume rises while spending per death falls. And low concentration nationally, with the real "
             "competition fought town by town.",
             base=[tag, t[0]], steps=[VGroup(), VGroup(t[1], t[2], t[3]), VGroup(t[4], t[5])])

    def lesson_(self):
        lesson(self, "The Board",
               [("ten rows, nine filled from primary sources", NEW),
                ("one gap, value added, marked and bounded", DEAD),
                ("fifteen checklist items, each in a chapter", LIVE),
                ("a steady, local, labour-heavy business", OLD)],
               "So: <bookmark mark='a'/> ten rows, nine filled from primary sources. <bookmark mark='b'/> One gap, marked "
               "and bounded. <bookmark mark='c'/> The fifteen items of the checklist, each in a chapter. "
               "<bookmark mark='d'/> And the picture they make: a steady, local, labour-heavy business whose volume can be "
               "forecast and whose spending per customer is falling.")
