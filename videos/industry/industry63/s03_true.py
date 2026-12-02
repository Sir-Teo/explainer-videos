from __future__ import annotations

from videos.industry.industry63.common import *  # noqa: F403


class MustBeTrue(VoiceoverScene):
    def construct(self):
        card(self, 2, "What must be true", "For the price to be right, what has to happen?",
             "Chapter two. What must be true for the price to be right?", lit=("dollar", "change"))
        self.question()
        self.arithmetic()
        self.past()
        self.sources()
        self.list_()
        self.lesson_()

    def question(self):
        lines = [("not: is this a good company?", OLD),
                 ("but: what must be true for this price to be right?", NEW),
                 ("then: which of those things can be checked in six weeks?", CHECK)]
        lines_beat(self,
                   "<bookmark mark='a'/> Diligence is easy to do badly by asking the wrong question. Is this a good "
                   "company? Probably; most companies for sale are decent ones. <bookmark mark='b'/> The question that "
                   "matters is narrower: what must be true for this price to be right? <bookmark mark='c'/> Then: which of "
                   "those things can be checked in six weeks, and which will remain a bet?",
                   lines, "this series' reading; Mauboussin and Rappaport's 'expectations investing' in reverse")

    def arithmetic(self):
        Dd, d = R["deal"], R["deck"]
        steps = VGroup(
            tx(f"price paid: {m(Dd['ask'], 0)}", 21, CASH, bold=True),
            tx(f"to earn {100 * Dd['hurdle']:.0f}% a year for 5 years, worth {m(Dd['ask'] * (1 + Dd['hurdle']) ** 5, 0)} at the end", 19, WHITE),
            tx(f"sold at {Dd['kw']['exit_multiple']:.0f} times EBITDA: EBITDA must reach "
               f"{m(Dd['ask'] * (1 + Dd['hurdle']) ** 5 / Dd['kw']['exit_multiple'], 0)}", 19, WHITE),
            tx(f"from {m(d['adjusted_ebitda'])} today: {Dd['implied']:.0f}% growth a year, for five years", 21, FOUND, bold=True),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.42).move_to([0, 0.1, 0])
        for x in steps:
            fit(x)
        tag = estimate_tag("the Works: all-equity arithmetic, ignoring the cash made on the way", size=12)
        beat(self,
             f"<bookmark mark='a'/> The arithmetic is short. Pay {Dd['ask']:,.0f} million dollars. <bookmark mark='b'/> To "
             f"earn the fund's {100 * Dd['hurdle']:.0f} per cent a year for five years, the business must be worth about "
             f"{Dd['ask'] * (1 + Dd['hurdle']) ** 5:,.0f} million at the end. <bookmark mark='c'/> If buyers then pay "
             f"{Dd['kw']['exit_multiple']:.0f} times EBITDA, as they might for a business like this, EBITDA must reach "
             f"about {Dd['ask'] * (1 + Dd['hurdle']) ** 5 / Dd['kw']['exit_multiple']:,.0f} million. <bookmark mark='d'/> "
             f"From {d['adjusted_ebitda']:.1f} million today, that is growth of {Dd['implied']:.0f} per cent a year, every "
             "year, for five years.",
             base=[tag], steps=list(steps))

    def past(self):
        b, Dd = R["target"]["book"], R["deal"]
        ser = {"adjusted EBITDA, history": ({float(y): v for y, v in zip(b["years"], b["adjusted"])}, SELLER)}
        need = {float(b["years"][-1] + k): b["adjusted"][-1] * (1 + Dd["implied"] / 100) ** k for k in range(6)}
        ser["what the price needs"] = (need, FOUND)
        ch = line_chart(ser, x=(2021, 2030), y=(0, 110), xticks=[2021, 2023, 2025, 2027, 2030], yticks=[0, 25, 50, 75, 100],
                        xfmt=lambda v: f"{int(v)}", yfmt=lambda v: f"{v:.0f}", ylabel="$m", width=8.2, height=4.2,
                        center=(-1.0, -0.4), nudge={"adjusted EBITDA, history": -0.2})
        tag = estimate_tag("the Works", size=12)
        beat(self,
             f"<bookmark mark='a'/> Has it grown that fast before? Yes: adjusted EBITDA grew about {Dd['past']:.0f} per cent "
             "a year from 2021 to 2025. <bookmark mark='b'/> So the price assumes that the next five years repeat the "
             "last four. That is the single thing the buyer must test: will the past repeat?",
             base=[ch.frame, tag], steps=[VGroup(ch.lines["adjusted EBITDA, history"], ch.labels["adjusted EBITDA, history"]),
                                          VGroup(ch.lines["what the price needs"], ch.labels["what the price needs"])])

    def sources(self):
        b, C = R["target"]["book"], R["checks"]
        t = R["target"]["truth"]
        growth = b["revenue"][-1] - b["revenue"][0]
        dso = t.dso[-1] - t.dso[0]
        legacy = b["legacy_rev"][-1] - b["legacy_rev"][0]
        offices = growth - dso - legacy
        items = [("the one large customer", dso, FOUND, m(dso)), ("offices won since 2021", offices, CHECK, m(offices)),
                 ("offices from before 2021", legacy, OLD, m(legacy))]
        rows = hbars(items, max_value=max(dso, offices) * 1.1, x0=0.6, top=1.2, row=0.85, length=5.0, size=18, bar_h=0.5)
        hd = tx(f"Where 2021-2025's {m(growth)} of revenue growth came from", 21, WHITE, bold=True).to_edge(UP, buff=0.6)
        tag = estimate_tag("the Works: the target's ledger", size=12)
        beat(self,
             f"<bookmark mark='a'/> So: where did the growth come from? Of the {growth:.0f} million dollars of revenue "
             f"added since 2021, {dso:.0f} million, about {C['dso_growth']:.0f} per cent, came from one customer. "
             f"<bookmark mark='b'/> {offices:.0f} million came from offices won since 2021, <bookmark mark='c'/> and the "
             "older customers, shrinking slowly, gave a little back while price rises carried them. The past will repeat "
             "only if that one customer keeps growing and the new offices keep coming and staying.",
             base=[hd, tag, rows.axis], steps=[rows[0], rows[1], rows[2]])

    def list_(self):
        lines = [("the market is big enough to keep winning offices", CHECK),
                 ("new customers stay as long as old ones did", CHECK),
                 ("the large customer renews, and keeps growing", FOUND),
                 ("the margin is real, and turns into cash", CASH),
                 ("the debt can survive a bad year", OLD)]
        lines_beat(self,
                   "<bookmark mark='a'/> Which makes the list of what must be true. The market is big enough to keep "
                   "winning offices. <bookmark mark='b'/> New customers stay about as long as old ones did. "
                   "<bookmark mark='c'/> The large customer renews and keeps growing. <bookmark mark='d'/> The margin is "
                   "real and turns into cash. <bookmark mark='e'/> And the debt can survive a bad year. The next five "
                   "chapters check them in that order.",
                   lines, "this series' reading")

    def lesson_(self):
        Dd = R["deal"]
        lesson(self, "What must be true",
               [("ask what must be true for the price, not whether it is good", NEW),
                (f"this price needs {Dd['implied']:.0f}% EBITDA growth for five years", FOUND),
                ("that is the past repeating; find out what drove the past", CHECK),
                ("turn the price into a checklist, and check it", CASH)],
               "So: <bookmark mark='a'/> ask what must be true for the price, not whether the company is good. "
               f"<bookmark mark='b'/> This price needs about {Dd['implied']:.0f} per cent growth in EBITDA for five years. "
               "<bookmark mark='c'/> That is the past repeating, so find out what drove the past. <bookmark mark='d'/> And "
               "turn the price into a list of things that can be checked.")
