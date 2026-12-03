from __future__ import annotations

from videos.industry.industry63.common import *  # noqa: F403


class Earnings(VoiceoverScene):
    def construct(self):
        card(self, 6, "Quality of earnings", "How much of the profit is real, and how much is cash?",
             "Chapter six. Quality of earnings. How much of the profit is real, and how much of it is cash?",
             lit=("dollar",))
        self.bridge()
        self.oneoffs()
        self.capitalized()
        self.days()
        self.lesson_()

    def bridge(self):
        Q = R["checks"]["qoe"]
        steps = [("adjusted EBITDA (the deck)", Q["adjusted"], SELLER, 0.0),
                 ("less 'one-offs' that recur", -Q["one_offs"], FOUND, Q["adjusted"]),
                 ("reported EBITDA", Q["reported"], OLD, 0.0),
                 ("less development capitalized", -Q["capitalized"], FOUND, Q["reported"]),
                 ("cash EBITDA", Q["cash"], CHECK, 0.0)]
        sc = 4.2 / 40
        base_y = -2.0
        g = VGroup()
        for i, (name, v, col, start) in enumerate(steps):
            x = -5.0 + i * 2.5
            if start == 0.0:
                h = v * sc
                bar = Rectangle(width=1.4, height=h, stroke_width=0, fill_color=col, fill_opacity=0.9).move_to([x, base_y + h / 2, 0])
            else:
                h = -v * sc
                top = base_y + start * sc
                bar = Rectangle(width=1.4, height=h, stroke_width=0, fill_color=col, fill_opacity=0.9).move_to([x, top - h / 2, 0])
            val = tx(m(abs(v)) if start == 0.0 else f"-{m(abs(v))}", 16, col, bold=True).next_to(bar, UP, buff=0.08)
            lab = tx(name, 13, WHITE).next_to([x, base_y, 0], DOWN, buff=0.2)
            if lab.width > 2.3:
                lab.scale_to_fit_width(2.3)
            g.add(VGroup(bar, val, lab))
        hd = tx("The bridge, 2025", 21, WHITE, bold=True).to_edge(UP, buff=0.6)
        tag = estimate_tag("the Works: the target's ledger", size=12)
        beat(self,
             "<bookmark mark='a'/> A quality-of-earnings review, usually done by outside accountants, walks from the "
             f"seller's profit to the cash. Start with the deck's adjusted EBITDA: about {Q['adjusted']:.0f} million "
             "dollars. <bookmark mark='b'/> Take out the costs it calls one-off, nearly three million, <bookmark mark='c'/> "
             f"and you have the EBITDA in the audited accounts, about {Q['reported']:.0f} million. <bookmark mark='d'/> "
             "Take out about ten million of development that was capitalized, spent in cash but recorded as an asset, "
             f"<bookmark mark='e'/> and the business made about {Q['cash']:.0f} million of cash EBITDA. That is the number "
             "debt is paid from, and it is about a third smaller than the one on the deck.",
             base=[hd, tag], steps=list(g))

    def oneoffs(self):
        b, t = R["target"]["book"], R["target"]["truth"]
        items = [(str(y), v, FOUND, m(v)) for y, v in zip(b["years"], t.one_offs)]
        bars = vbars(items, max_value=3.5, base_y=-2.0, width=0.9, gap=0.6, height=3.6, size=16)
        hd = tx("'Non-recurring' costs, by year ($m)", 21, WHITE, bold=True).to_edge(UP, buff=0.6)
        tag = estimate_tag("the Works: restructuring, a lawsuit, a new office, consultants, a system", size=12)
        beat(self,
             "<bookmark mark='a'/> Look at the one-offs year by year. A restructuring in one year, a lawsuit the next, then "
             "a move, consultants, a new system: each different, each called non-recurring, and one every year for five "
             "years. A cost that comes every year is a cost of running the business. Diligence puts it back.",
             base=[hd, tag], steps=[bars])

    def capitalized(self):
        Q, t = R["checks"]["qoe"], R["target"]["truth"]
        b = R["target"]["book"]
        c = stat_cards([(m(b["rd"][-1]), "spent on development in 2025", OLD),
                        (f"{100 * t.rd_capitalized:.0f}%", "of it capitalized: an asset, not a cost", FOUND),
                        (m(Q["capitalized"]), "of cash that never touches EBITDA", FOUND)], y=0.4, size=34, span=12.4)
        tag = estimate_tag("the Works; the accounting rule is Part 3's", size=12)
        beat(self,
             "<bookmark mark='a'/> Capitalized development is allowed by the accounting rules: once a software project is "
             "feasible, its costs can be recorded as an asset and written off over several years, as Part 3 showed. "
             f"<bookmark mark='b'/> This company capitalizes {100 * t.rd_capitalized:.0f} per cent of its development, a "
             f"high share, <bookmark mark='c'/> so {Q['capitalized']:.1f} million dollars of cash a year leaves the "
             "business without ever touching EBITDA. A buyer paying a multiple of EBITDA pays that multiple on money that "
             "is spent every year.",
             base=[tag], steps=list(c))

    def days(self):
        b, t = R["target"]["book"], R["target"]["truth"]
        conv = R["checks"]["cash"]["conversion"]
        ser = {"days of revenue owed by customers": ({float(y): d for y, d in zip(b["years"], t.receivable_days)}, FOUND)}
        ch = line_chart(ser, x=(2021, 2025), y=(0, 90), xticks=list(b["years"]), yticks=[0, 30, 60, 90],
                        xfmt=lambda v: f"{int(v)}", yfmt=lambda v: f"{v:.0f}", ylabel="days", width=7.6, height=3.8,
                        center=(-1.4, -0.5))
        note = tx(f"operating cash: about {sum(conv) / len(conv):.0f}% of adjusted EBITDA each year", 17, CASH).move_to([0, 2.4, 0])
        tag = estimate_tag("the Works: receivables and operating cash", size=12)
        beat(self,
             "<bookmark mark='a'/> Last, the working capital, the cash tied up in running the business. At the end of 2021 "
             "customers owed the company about a month and a half of revenue; at the end of 2025, about two and a half "
             "months. Revenue is being booked faster than it is collected, as happens when deals are signed on long "
             "payment terms to make a quarter. <bookmark mark='b'/> Put it all together and operating cash has been only "
             "about half of adjusted EBITDA, every year.",
             base=[ch.frame, tag], steps=[VGroup(ch.lines["days of revenue owed by customers"]), note])

    def lesson_(self):
        Q = R["checks"]["qoe"]
        lesson(self, "Quality of earnings",
               [("walk from the deck's profit to the cash", CHECK),
                ("'one-offs' that come every year are costs", FOUND),
                ("capitalized development is cash spent, whatever EBITDA says", CASH),
                (f"here {m(Q['adjusted'])} of 'EBITDA' is {m(Q['cash'])} of cash EBITDA", NEW)],
               "The review in four lines. <bookmark mark='a'/> Walk from the deck's profit to the cash. <bookmark mark='b'/> One-offs that come "
               "every year are costs. <bookmark mark='c'/> Capitalized development is cash spent, whatever EBITDA says. "
               f"<bookmark mark='d'/> And here {Q['adjusted']:.1f} million dollars of adjusted EBITDA is "
               f"{Q['cash']:.1f} million of cash EBITDA, the number the debt has to be paid from.")
