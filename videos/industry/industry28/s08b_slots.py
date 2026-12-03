from __future__ import annotations

from videos.industry.industry28.common import *  # noqa: F403


class Slots(VoiceoverScene):
    def construct(self):
        card(self, 10, "Airports and slots", "What is the right to land worth?",
             "Chapter ten. Airports and slots. At a few crowded airports the scarce thing is not aircraft or crews but "
             "permission: the right to take off or land at a given hour.", lit=("moat", "change"))
        self.slot()
        self.paradox()
        self.use()
        self.national()
        self.entry()
        self.recap()

    def slot(self):
        S = R["slots"]
        t = draw.ticket(3.4, color=BIZ, text="SLOT 07:00-07:30").move_to([-3.2, 1.0, 0])
        plane = draw.plane(3.2).move_to([3.2, 1.0, 0])
        q = quote(["'Slot means the operational authority to conduct one IFR landing or takeoff operation each day",
                   "during a specific hour or 30 minute period at one of the High Density Traffic Airports'"],
                  "14 CFR 93.213, the FAA's slot rules", size=16).move_to([0, -1.3, 0])
        src = source("14 CFR part 93 (eCFR); US v. US Airways Group and AMR Corp., complaint (2013), paragraph 30", size=12)
        beat(self,
             "At most airports an airline pays landing fees and rents its gates, the costs chapter three found in Delta's "
             "accounts. <bookmark mark='a'/> A few are so crowded that the government rations the runway itself. The ration is "
             "called a slot. <bookmark mark='b'/> In the Federal Aviation Administration's rules, a slot is the authority to "
             "make one landing or one takeoff, every day, in a given hour or half-hour. <bookmark mark='c'/> When the Justice "
             f"Department wrote about them in 2013, Reagan National, by the Potomac in Washington, was one of only "
             f"{S['airports']:.0f} American airports that required them.",
             base=[src], steps=[t, plane, q])

    def paradox(self):
        S = R["slots"]
        left = VGroup(tx("The rule says", 18, GREY_A, bold=True),
                      tx("'Slots do not represent a property right", 17, WHITE),
                      tx("but represent an operating privilege", 17, WHITE),
                      tx("subject to absolute FAA control'", 17, WHITE),
                      tx("14 CFR 93.223(a)", 13, GREY_B)).arrange(DOWN, aligned_edge=LEFT, buff=0.1).move_to([-3.4, 1.2, 0])
        right = VGroup(tx("And also says", 18, GREY_A, bold=True),
                       tx("'slots may be bought, sold or leased", 17, WHITE),
                       tx("for any consideration and any time period'", 17, WHITE),
                       tx("14 CFR 93.221(a), since April 1986", 13, GREY_B)).arrange(DOWN, aligned_edge=LEFT, buff=0.1
                                                                                     ).move_to([3.4, 1.2, 0])
        c = stat_cards([(f"over ${S['value']:.0f}m", "the value of one slot at Reagan National, by the Justice Department's account",
                         CASH)], y=-1.5, size=44, span=9)
        src = source("14 CFR 93.215, 93.221 and 93.223 (eCFR); US v. US Airways Group and AMR Corp., complaint (2013), paragraph 30", size=12)
        beat(self,
             "And here the rules contradict themselves. <bookmark mark='a'/> A slot, they say, is not property: it is a "
             "privilege the FAA can take back at any time. <bookmark mark='b'/> Yet the same rules let airlines buy, sell "
             "and lease slots, for any price and any period. <bookmark mark='c'/> So they trade like property. In 2013 the "
             "Justice Department said slots at Reagan National were often valued at more than two million dollars each, "
             "and that they rarely changed hands. A permission first allocated in 1985, to the airlines already flying at "
             "those hours, had become one of an airline's most valuable assets.",
             base=[src], steps=[left, right, c])

    def use(self):
        S = R["slots"]
        pg = pictogram(S["use"], total=100, cols=20, cell=0.22, color=BIZ).move_to([-2.6, 0.4, 0])
        lab = VGroup(tx(f"use it {S['use']:.0f}% of the time", 22, BIZ, bold=True), tx("over any two months", 17, GREY_A),
                     tx("or the FAA recalls it", 17, BAD)).arrange(DOWN, aligned_edge=LEFT, buff=0.1).move_to([3.4, 0.9, 0])
        plane = draw.plane(2.4).move_to([3.4, -1.3, 0])
        cab = draw.cabin(rows=10, seats=(3, 3), size=0.14, gap=0.03).next_to(plane, DOWN, buff=0.2)
        fill(cab, 12, 0)
        src = source("14 CFR 93.227(a) (eCFR)", size=12)
        beat(self,
             "There is one condition: use it or lose it. <bookmark mark='a'/> A slot not used at least four-fifths of the "
             "time over any two months goes back to the FAA. <bookmark mark='b'/> Think about what that rule does to an "
             "airline's choices on a quiet Tuesday in February. Run it said an empty seat is worth nothing. A slot "
             "left unused too often is worth even less, because the airline loses a right it could have sold for millions. "
             "<bookmark mark='c'/> So the plane flies, full or not.",
             base=[src], steps=[pg, lab, [plane, cab]])

    def national(self):
        S = R["slots"]
        pa = pictogram(S["us"], total=100, cols=20, cell=0.2, color=FUEL).move_to([-3.4, 0.6, 0])
        pb = pictogram(S["both"], total=100, cols=20, cell=0.2, color=BAD).move_to([3.4, 0.6, 0])
        la = VGroup(tx(f"US Airways: {S['us']:.0f}%", 20, FUEL, bold=True), tx("of Reagan National's slots, 2013", 15, GREY_A)
                    ).arrange(DOWN, buff=0.08).next_to(pa, DOWN, buff=0.25)
        lb = VGroup(tx(f"with American: {S['both']:.0f}%", 20, BAD, bold=True), tx(f"and alone on {S['routes']:.0f}% of its nonstop routes", 15, GREY_A)
                    ).arrange(DOWN, buff=0.08).next_to(pb, DOWN, buff=0.25)
        src = source("US v. US Airways Group and AMR Corp., complaint (2013), paragraph 10; American Airlines Group, Form 10-K for 2025", size=12)
        beat(self,
             "Slots are why mergers are fought over airports. <bookmark mark='a'/> In 2013 US Airways held more than half "
             "the slots at Reagan National. <bookmark mark='b'/> Merged with American, the Justice Department said, it "
             "would hold more than two-thirds, and be the only airline on almost two-thirds of the airport's nonstop routes. The "
             "department sued to stop the merger. It went ahead later that year, and the merged company is the American "
             "of this film.",
             base=[src], steps=[[pa, la], [pb, lb]])

    def entry(self):
        q = quote(["'There are no alternatives to slots for airlines seeking to enter or expand their service at",
                   "Reagan National.'"], "US v. US Airways Group and AMR Corp., complaint (2013), paragraph 30", size=18
                  ).move_to([0, 1.6, 0])
        g = bullets(["a low-cost airline cannot start a route it has no slot for",
                     "it can buy one, from a rival, at the rival's price",
                     "or fly from a less crowded airport nearby"], size=18).move_to([-1.4, -1.0, 0])
        t = draw.ticket(2.2, color=BIZ, text="SLOT").move_to([4.6, -1.0, 0])
        src = source("US v. US Airways Group and AMR Corp., complaint (2013)", size=12)
        beat(self,
             "Which brings back the last chapter. <bookmark mark='a'/> At a slot airport, as the complaint put it, there is no "
             "way in without slots. <bookmark mark='b'/> A low-cost airline that wants to compete there must buy them from "
             "the airlines it means to compete with, at their price, or fly from a less crowded airport nearby, the way "
             "Southwest built its network on secondary and downtown airports. The cheap fares of chapter nine stop at the "
             "edge of the busiest runways.",
             base=[t, src], steps=[q, g])

    def recap(self):
        g = VGroup(tx("What a slot is", 22, WHITE, bold=True),
                   tx("a daily right to land or take off at a crowded airport, in a given half-hour", 18, BIZ),
                   tx("not property in law, but bought and sold for millions", 18, CASH),
                   tx("kept only by flying it, and the surest wall against a new rival", 18, BAD)
                   ).arrange(DOWN, aligned_edge=LEFT, buff=0.34).move_to([-0.6, 0.3, 0])
        tk = draw.ticket(2.0, color=BIZ, text="SLOT").move_to([5.3, 0.3, 0])
        beat(self,
             "So a slot is a strange asset. <bookmark mark='a'/> It is a daily right to use a crowded runway in a given "
             "half-hour. <bookmark mark='b'/> In law it is not property; in practice it is bought and sold for millions. "
             "<bookmark mark='c'/> It is kept only by using it, and at the few airports where it exists, it decides who may "
             "compete at all.",
             base=[tk], steps=[g[:2], g[2], g[3]])
