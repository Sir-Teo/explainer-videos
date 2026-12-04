from __future__ import annotations

from videos.industry.industry59.common import *  # noqa: F403


class Called(VoiceoverScene):
    def construct(self):
        card(self, 10, "Called it?", "Do newborns keep their own dates?",
             "Chapter ten. Called it? Newborn companies live on promised dates: the first launch, the first passenger. Here "
             "are two, from the companies' own filings.", lit=("change",))
        self.neutron()
        self.joby()
        self.verdict()
        self.open_()
        self.ours()
        self.watch()

    def neutron(self):
        C = R["called"]
        q1 = quote(["'Neutron's first launch is now targeted for Q4 2026.'"], "Rocket Lab, Form 10-K for 2025 (26 February 2026)",
                   size=24).move_to([0, 1.2, 0])
        q2 = quote(["'... we now expect Neutron's inaugural launch to occur in 2027.'"],
                   "Rocket Lab, Form 10-Q for the third quarter of 2026 (9 November 2026)", size=24).move_to([0, -0.9, 0])
        src = source("Rocket Lab, Form 10-K for 2025 and Form 10-Q for the third quarter of 2026", size=12)
        beat(self,
             "<bookmark mark='a'/> In February 2026, after a test tank burst in January, Rocket Lab told its shareholders "
             f"that Neutron's first launch was targeted for the fourth quarter of {C['neutron26']}. <bookmark mark='b'/> In "
             f"November it wrote that it now expected the first launch in {C['neutron27']}.",
             base=[src], steps=[q1, q2])

    def joby(self):
        rows = [["filed", "Joby's annual or quarterly report said"],
                ["February 2024", "'targeting commercial passenger operations in 2025'"],
                ["February 2025", "'targeting initial passenger operations in 2025 or 2026'"],
                ["November 2026", "'targeting carrying our first passengers in 2026'"]]
        t = ctable(rows, col_x=[-5.8, -3.2], top=1.4, row_h=0.85, size=18, colors=[NEW, WHITE])
        src = source("Joby Aviation, Forms 10-K for 2023 and 2024; Form 10-Q for the third quarter of 2026", size=12)
        beat(self,
             "<bookmark mark='a'/> Joby's filings tell a similar story. <bookmark mark='b'/> In February 2024: commercial "
             "passenger operations in 2025. <bookmark mark='c'/> A year later: 2025 or 2026. <bookmark mark='d'/> In November "
             "2026: first passengers in 2026, with less than two months of the year left.",
             base=[t[0], src], steps=[VGroup(), t[1], t[2], t[3]])

    def verdict(self):
        g = VGroup(tx("Verdict: wrong on the date, both times", 24, DEAD, bold=True),
                   tx("Rocket Lab: Q4 2026 became 2027 within nine months", 18, GREY_A),
                   tx("Joby: 2025 became 2026, and the year is nearly over", 18, GREY_A),
                   tx("newborns' dates slip; their technology, not their calendar, sets the pace", 18, GREY_A)
                   ).arrange(DOWN, aligned_edge=LEFT, buff=0.3).move_to([0, 0.2, 0])
        for m in g:
            fit(m)
        tag = estimate_tag("this series' verdict; Joby's 2026 date was still open on 2 December 2026", size=12)
        beat(self,
             "<bookmark mark='a'/> The verdict: wrong on the date, both times. <bookmark mark='b'/> Rocket Lab's first launch "
             "moved back a year within nine months. <bookmark mark='c'/> Joby's first passengers moved back a year too, into a "
             "year then nearly over. <bookmark mark='d'/> Our reading: a newborn's dates slip because the technology, not the calendar, sets "
             "the pace. Part 57's factory promise slipped the same way.",
             base=[tag], steps=list(g))

    def open_(self):
        A = R["autonomy"]
        c = stat_cards([(f"{A['pony_target']:,.0f}", "robotaxis Pony.ai said it was on track to deploy by the end of 2026", NEW),
                        (f"{A['wrd_target']:,.0f}", "WeRide's projection for the same date", CORE)], y=0.6, size=44, span=10.0)
        src = source("Pony AI and WeRide, Forms 20-F for 2025", size=12)
        beat(self,
             "<bookmark mark='a'/> Two more dates are still open, both from chapter eight: the fleet Pony.ai said it was on "
             "track to reach by the end of this year, <bookmark mark='b'/> and WeRide's projection for the same date. Their next annual "
             "reports, due in the spring, will show whether robotaxi makers keep their dates better than rocket and air-taxi "
             "makers.",
             base=[src], steps=list(c))

    def ours(self):
        C = R["called"]
        claim = VGroup(tx("Our call, 2 December 2026", 20, SPX, bold=True),
                       tx(f"In 2027 SpaceX will carry more than {C['threshold']}% of the payload mass the world puts into orbit "
                          f"(2024: {C['share24']:.0f}%; 2025: {C['share25']:.0f}%; 2026 to November: {C['share26']:.0f}%).", 18, WHITE, bold=True),
                       tx(f"Probability: {100 * C['prob']:.0f}%", 21, SPX, bold=True)).arrange(DOWN, aligned_edge=LEFT, buff=0.12).move_to([0, 1.7, 0])
        for m in claim:
            fit(m)
        why = bullets(["for: its reusable rockets and its own satellites keep its costs and its demand ahead",
                       "for: rivals' new rockets, Neutron among them, keep slipping",
                       "against: its share has fallen two years running, while China's launches grow",
                       "against: a failure that grounds its rockets for months would cut it sharply"], size=15).move_to([0, -0.9, 0])
        rule = tx("scored on GCAT's orbital launch attempts for 2027: SpaceX's share of the summed payload mass", 15, GREY_B).to_edge(DOWN, buff=0.7)
        fit(rule)
        tag = estimate_tag("this series' call, logged in explainer/industry/calls.py", size=12)
        beat(self,
             f"Our own call is on the shakeout in launch. <bookmark mark='a'/> In 2027, we expect SpaceX to carry more than "
             f"{C['threshold']} per cent of the payload mass the world puts into orbit, with a probability of "
             f"{100 * C['prob']:.0f} per cent. <bookmark mark='b'/> For: reuse and its own satellites keep its costs low and its "
             "demand high, and rivals' rockets keep slipping. Against: its share has fallen two years running while China's "
             "launches grow, and one long grounding would cut it sharply. <bookmark mark='c'/> Jonathan McDowell's public "
             "catalogue of every launch will decide it early in 2028.",
             base=[tag], steps=[claim, why, rule])

    def watch(self):
        items = [("launch", "first flights of new medium and heavy rockets, and who stops trying", SPX),
                 ("robotaxis", "fleet counts and revenue per car in the next annual reports", NEW),
                 ("air taxis", "type certification, and the first paying passengers", CORE),
                 ("money", "cash on hand against yearly losses: how long each newborn can last", DEAD)]
        g = VGroup(*[VGroup(tx(n, 18, c, bold=True), tx(d, 14, GREY_A)).arrange(RIGHT, buff=0.3) for n, d, c in items]
                   ).arrange(DOWN, aligned_edge=LEFT, buff=0.42).move_to([0, 0.0, 0])
        for row in g:
            fit(row)
        hd = tx("What to watch", 22, WHITE, bold=True).to_edge(UP, buff=0.6)
        tag = estimate_tag("this series' watch list", size=12)
        beat(self,
             "What to watch? <bookmark mark='a'/> The first flights of new rockets, and who stops trying. "
             "<bookmark mark='b'/> Robotaxi fleets and revenue per car. <bookmark mark='c'/> Air-taxi certification and the "
             "first paying passengers. <bookmark mark='d'/> And each newborn's cash against its yearly losses: how long it can "
             "last before the shakeout reaches it.",
             base=[hd, tag], steps=list(g))
