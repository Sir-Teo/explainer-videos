from __future__ import annotations

from videos.industry.industry62.common import *  # noqa: F403


class Called(VoiceoverScene):
    def construct(self):
        card(self, 10, "Called it?", "Did the short seller, the company and we get it right?",
             "Chapter ten. Called it? A short seller's report, a company's own forecast, and a call of our own.",
             lit=("change",))
        self.report()
        self.hill()
        self.after()
        self.verdict()
        self.guidance()
        self.ours()
        self.watch()

    def report(self):
        q = quote(["'Nikola had the truck towed to the top of a hill",
                   "on a remote stretch of road and simply filmed it",
                   "rolling down the hill.'"],
                  "Hindenburg Research, report on Nikola, 10 September 2020", size=24)
        q.move_to([0, 0.5, 0])
        note = tx("the report's authors disclosed a short position: they would profit if the shares fell", 16, CASH).move_to([0, -1.9, 0])
        src = source("Hindenburg Research, 'Nikola: How to Parlay An Ocean of Lies ...', 10 September 2020", size=12)
        beat(self,
             "<bookmark mark='a'/> In September 2020 Nikola, a maker of hydrogen and electric lorries that had gone public "
             "through a merger with a listed shell company, had just announced a deal with General Motors. A small research firm, Hindenburg, published a report. Its most vivid claim "
             "was about a video from 2018 of Nikola's first truck 'in motion'. <bookmark mark='b'/> The truck, it said, had "
             "been towed up a hill and filmed rolling down. <bookmark mark='c'/> Hindenburg was a short seller: it had bet "
             "that the shares would fall, and said so. An analyst with a motive is still an analyst; the question is whether "
             "the claim checks out.",
             base=[src], steps=[VGroup(), q, note])

    def hill(self):
        road = Line([-5.5, 1.4, 0], [3.5, -1.6, 0], color=GREY_B, stroke_width=6)
        ang = np.arctan2(-3.0, 9.0)
        truck = draw.semi(2.4, cab_color=CORE).rotate(ang).move_to([-2.6, 0.75, 0])
        arrow = Arrow([-1.0, 0.6, 0], [1.8, -0.35, 0], color=NEW, buff=0, stroke_width=5)
        lab = tx("gravity", 18, NEW, bold=True).next_to(arrow, UP, buff=0.15)
        q = quote(["'It was towed to the top of an inclined stretch of road and then",
                   "filmed rolling down the incline. This towing-and-rolling process",
                   "was repeated three times'"], "the SEC's complaint against Nikola's founder, 29 July 2021", size=19)
        q.move_to([0.2, -2.6, 0])
        src = source("SEC v. Milton, complaint (S.D.N.Y., 29 July 2021), paragraph 60", size=12)
        beat(self,
             "<bookmark mark='a'/> It checked out. The Securities and Exchange Commission's complaint against Nikola's "
             "founder, Trevor Milton, ten months later, describes the shoot: the truck could not run under its own power, "
             "<bookmark mark='b'/> so it was towed to the top of an inclined road and filmed rolling down, "
             f"<bookmark mark='c'/> {get('milc62.rolls'):.0f} times, to get enough footage. The tweet that posted the video "
             "said: 'Behold, the Nikola One in motion.'",
             base=[src, road], steps=[truck, VGroup(arrow, lab), q])

    def after(self):
        ev = [("Sep 2020", "Hindenburg's report", CASH), ("Jul 2021", "SEC charges the founder; he had helped raise $1bn+", CORE),
              ("Dec 2021", f"Nikola pays ${get('nik62.penalty'):.0f}m to settle", DEAD),
              ("Oct 2022", "the founder found guilty of fraud", DEAD), ("Feb 2025", "Nikola files for chapter 11", OLD)]
        g = VGroup()
        for d, what, col in ev:
            g.add(VGroup(tx(d, 18, col, bold=True), tx(what, 17, WHITE)).arrange(RIGHT, buff=0.5, aligned_edge=UP))
        for row in g:
            row[1].align_to(g[0][1], LEFT)
        g.arrange(DOWN, aligned_edge=LEFT, buff=0.38).move_to([0, -0.1, 0])
        for row in g:
            row[1].move_to([row[0].get_right()[0] + 0.6 + row[1].width / 2, row[1].get_center()[1], 0])
        src = source("SEC press releases 2021-141 and 2021-267; Nikola, Form 10-K for 2022 and Form 8-K of 19 February 2025", size=12)
        beat(self,
             "<bookmark mark='a'/> What followed is on the public record. <bookmark mark='b'/> In July 2021 the SEC charged "
             f"Milton, who it said had helped Nikola raise more than {get('mil62.raised'):.0f} billion dollars privately "
             "before it went public. <bookmark mark='c'/> In December the company agreed to pay "
             f"{get('nik62.penalty'):.0f} million dollars to settle fraud charges. <bookmark mark='d'/> In October 2022 a "
             "jury in New York found Milton guilty of one count of securities fraud and two of wire fraud. "
             "<bookmark mark='e'/> And in February 2025 Nikola filed for bankruptcy.",
             base=[src], steps=[VGroup()] + list(g))

    def verdict(self):
        lines = [("the claim about the video: right, confirmed by the SEC", LIVE),
                 ("the method: a former employee's messages, and a visit to the road", CORE),
                 ("the motive: a short position, disclosed", CASH),
                 ("the lesson: check a claim against the physical world", NEW)]
        lines_beat(self,
                   "<bookmark mark='a'/> The verdict on the claim this chapter quoted: right, and confirmed in an official "
                   "complaint. <bookmark mark='b'/> The method was the craft of chapter five: messages from a former "
                   "employee, and a look at the road itself. <bookmark mark='c'/> The motive was a bet against the shares, "
                   "disclosed. <bookmark mark='d'/> And the lesson is the oldest one: a company's claim about a physical "
                   "thing can be checked against the physical thing.",
                   lines, "this series' verdict")

    def guidance(self):
        c = stat_cards([("about flat", "The Home Depot's guidance for fiscal 2023 sales, February 2023", CORE),
                        (f"{get('hd62.a23'):+.1f}%", "what happened", DEAD)], y=0.4, size=40, span=8.6)
        src = source("The Home Depot, earnings releases of 21 February 2023 and 20 February 2024", size=12)
        beat(self,
             "<bookmark mark='a'/> A second, quieter call: the company's own. In February 2023 The Home Depot told "
             "investors to expect its sales for the year to be about flat. <bookmark mark='b'/> They fell "
             f"{abs(get('hd62.a23')):.1f} per cent. Wrong, by "
             "three points, from the people with the best information about the company there is. Guidance is a forecast "
             "like any other, and gets scored like one.",
             base=[src], steps=list(c))

    def ours(self):
        C = R["called"]
        claim = VGroup(tx("Our call, 2 December 2026", 20, NEW, bold=True),
                       tx(f"The Home Depot's net sales in the fourth quarter of fiscal 2026 (to 31 January 2027)", 18, WHITE, bold=True),
                       tx(f"will be above ${C['threshold']:.1f}bn, the figure its November guidance implies.", 18, WHITE, bold=True),
                       tx(f"Probability: {5 * round(20 * C['prob']):.0f}%", 20, NEW, bold=True)).arrange(DOWN, aligned_edge=LEFT, buff=0.16)
        claim.move_to([0, 1.5, 0])
        for m in claim:
            fit(m)
        why = VGroup(tx(f"for: the model says ${C['forecast']:.1f}bn ({100 * (C['forecast'] / C['ly'] - 1):+.1f}% on a year "
                        f"earlier's ${C['ly']:.1f}bn)", 16, LIVE),
                     tx(f"for: the stores' sales were up {C['store_growth']:.1f}% on a year earlier in August and September", 16, LIVE),
                     tx("against: GMS is in last year's quarter too; the model's drift may run high", 16, DEAD),
                     tx(f"against: a quarter ahead, the model's typical miss is about {C['sd']:.1f}%", 16, DEAD)
                     ).arrange(DOWN, aligned_edge=LEFT, buff=0.2).move_to([0, -1.0, 0])
        rule = tx("scored on The Home Depot's fourth-quarter release (expected February 2027)", 15, OLD).move_to([0, -3.0, 0])
        tag = estimate_tag("this series' call, logged in explainer/industry/calls.py", size=12)
        beat(self,
             "<bookmark mark='a'/> One forecast of ours to finish, made with chapter one's forecaster on the second of "
             "December 2026. The Home Depot's sales in the fourth quarter of fiscal 2026, to the end of January, will be "
             f"above {C['threshold']:.1f} billion dollars, which is what its own November guidance for the year implies. We "
             f"give it {5 * round(20 * C['prob']):.0f} per cent. <bookmark mark='b'/> For: the model says {C['forecast']:.1f} "
             f"billion, and the stores' sales were up {C['store_growth']:.1f} per cent on a year earlier in the latest two "
             "months. Against: the "
             "acquisition of GMS was already in last year's quarter, so the model's adjustment for acquisitions may run "
             f"high; and a quarter ahead, its typical miss is about {C['sd']:.1f} per cent. The company's fourth-quarter "
             "release, due in February 2027, is the test.",
             base=[tag, rule], steps=[claim, why])

    def watch(self):
        rows = [("the Census Bureau", "October to January sales at building-material stores"),
                ("The Home Depot", "its fourth-quarter release, February 2027"),
                ("the housing market", "home sales and mortgage rates"),
                ("our own calls", "the first come due in January 2027")]
        g = VGroup(*[VGroup(tx(a, 17, NEW, bold=True), tx(b, 16, WHITE)).arrange(RIGHT, buff=0.4) for a, b in rows]
                   ).arrange(DOWN, aligned_edge=LEFT, buff=0.32).move_to([0, -0.1, 0])
        beat(self,
             "<bookmark mark='a'/> What to watch: the Census Bureau's sales for October to January, as they arrive; "
             "<bookmark mark='b'/> The Home Depot's fourth-quarter release in February; <bookmark mark='c'/> home sales "
             "and mortgage rates, which drive what people spend on their houses; <bookmark mark='d'/> and the first of our "
             "own calls to be scored, from January.",
             base=[head("What to watch"), estimate_tag("this series' watch list", size=12)], steps=list(g))
