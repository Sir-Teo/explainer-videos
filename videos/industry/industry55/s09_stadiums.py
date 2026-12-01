from __future__ import annotations

from videos.industry.industry55.common import *  # noqa: F403


class Stadiums(VoiceoverScene):
    def construct(self):
        card(self, 7, "Stadiums", "Who pays for the building, and what does a city get back?",
             "Chapter seven. Stadiums. A closed league rations its clubs, so a city that wants one, or wants to keep one, "
             "must compete for it. Often the currency is a new stadium paid for partly with public money.", lit=("dollar", "moat"))
        self.truist()
        self.annual()
        self.battery()
        self.claim()
        self.evidence()
        self.minnesota()
        self.lesson_()

    def truist(self):
        S = R["stadiums"]
        items = [("paid by Cobb County and its agencies", S["public"], PUBLIC, mn(S["public"])),
                 ("paid by the Braves", S["private"], CLUB, mn(S["private"]))]
        rows = hbars(items, max_value=450, x0=0.4, top=0.9, row=1.1, length=5.4, size=18, bar_h=0.6)
        st = draw.stadium(3.0).move_to([-4.6, 2.2, 0])
        hd = tx(f"Truist Park, opened 2017: about {mn(S['park'])}", 21, WHITE, bold=True).move_to([1.4, 2.3, 0])
        src = source("Atlanta Braves Holdings, Form 10-K for 2025", size=12)
        beat(self,
             "<bookmark mark='a'/> In 2017 the Braves left their ballpark in Atlanta for a new one in suburban Cobb County. "
             f"Truist Park cost about {S['park']:.0f} million dollars. <bookmark mark='b'/> About {S['public']:.0f} million "
             "came from Cobb County, a local improvement district and the county's stadium authority, <bookmark mark='c'/> "
             f"and about {S['private']:.0f} million from the Braves. The club runs the park under a {S['lease']}-year agreement "
             "with the county.",
             base=[st, hd, rows.axis, src], steps=[VGroup(), rows[0], rows[1]])

    def annual(self):
        S = R["stadiums"]
        c = stat_cards([(mn(S["public"]), "public money for Truist Park", PUBLIC),
                        (f"{mn(S['annual'], 1)} a year", f"its cost spread over {S['lease']} years at {S['rate']:.0f}% interest", GATE)],
                       y=0.6, size=44, span=10.4)
        tag = estimate_tag(f"this series' arithmetic: an annuity at an assumed {S['rate']:.0f}% rate", size=12)
        beat(self,
             f"<bookmark mark='a'/> What does {S['public']:.0f} million dollars of public money cost a year? <bookmark mark='b'/> "
             f"Borrowed at {S['rate']:.0f} per cent and repaid evenly over the {S['lease']} years of the agreement, about "
             f"{S['annual']:.1f} million dollars a year: a subsidy the county must recover in taxes from extra activity, or "
             "from its other spending.",
             base=[tag], steps=list(c))

    def battery(self):
        S = R["stadiums"]
        c = stat_cards([(mn(S["mixed"], 1), "the Braves' revenue from offices, shops and flats beside the park, 2025", OWNER)],
                       y=0.6, size=46, span=10.0)
        note = tx("the land around the park was bought and developed by Braves Holdings and partners", 18, GREY_A).move_to([0, -1.2, 0])
        src = source("Atlanta Braves Holdings, Form 10-K for 2025", size=12)
        beat(self,
             "<bookmark mark='a'/> Some of what the park creates stays with the club. Braves Holdings bought and developed much "
             "of the land around it, The Battery Atlanta: shops, offices, flats, a hotel and entertainment. In 2025 that "
             "development brought the company "
             f"{S['mixed']:.1f} million dollars of revenue, and it is the part of the business that is growing fastest.",
             base=[note, src], steps=list(c))

    def claim(self):
        S = R["stadiums"]["study"]
        Sx = R["stadiums"]
        items = [("spending at and around the venue", S["gross"], GATE, mn(S["gross"])),
                 (f"the study's claim (x {Sx['mult']:.1f})", S["claim"], PUBLIC, mn(S["claim"])),
                 (f"less local fans' spending that only moved ({Sx['local']:.0f}%)", S["new"], CLUB, mn(S["new"])),
                 (f"less what leaves town at once ({Sx['leak']:.0f}%)", S["kept"], CLUB, mn(S["kept"])),
                 (f"the net, multiplied", S["net"], OWNER, mn(S["net"]))]
        rows = hbars(items, max_value=180, x0=0.6, top=2.0, row=0.85, length=5.2, size=17, bar_h=0.5)
        hd = tx("An economic-impact study against the net", 21, WHITE, bold=True).to_edge(UP, buff=0.4)
        tag = estimate_tag("the Works (league.stadium): this series' assumptions", size=12)
        beat(self,
             "<bookmark mark='a'/> Cities are often shown economic-impact studies when a stadium is proposed. Here is the "
             "arithmetic in the Works. A venue draws a hundred million dollars a year of spending. <bookmark mark='b'/> A "
             f"study multiplies it by {Sx['mult']:.1f} for the spending it sets off, and reports {S['claim']:.0f} million. "
             f"<bookmark mark='c'/> But if {Sx['local']:.0f} per cent of it is local people who would have spent the money in "
             f"town anyway, on a restaurant or a cinema, only {S['new']:.0f} million is new. <bookmark mark='d'/> And if half "
             "of that leaves at once, in players' salaries spent elsewhere and the league's share, "
             f"{S['kept']:.0f} million stays. <bookmark mark='e'/> Multiply that, and the net is {S['net']:.0f} million, a fifth "
             "of the claim.",
             base=[rows.axis, hd, tag], steps=list(rows))

    def evidence(self):
        S = R["stadiums"]
        q = quote(["“recent analyses continue to confirm the decades-old consensus of very limited economic impacts of",
                   "professional sports teams and stadiums ... the large subsidies commonly devoted to constructing professional",
                   "sports venues are not justified as worthwhile public investments.”"],
                  "Bradbury, Coates and Humphreys, Journal of Economic Surveys (2023), surveying more than 130 studies",
                  size=18, width=12.4).move_to([0, 0.3, 0])
        src = source("Bradbury, Coates and Humphreys (2023), abstract", size=12)
        beat(self,
             f"<bookmark mark='a'/> Researchers have measured the real effect many times. A 2023 survey of more than "
             f"{S['studies']} studies over thirty years found the consensus unchanged: very limited economic effects of teams "
             "and stadiums on their cities, and even counting civic pride and the pleasure of having a team, benefits that fall "
             "well short of the public money. The subsidies, it concludes, are not justified as public investments.",
             base=[src], steps=[q])

    def minnesota(self):
        C = R["called"]
        st = draw.stadium(2.6).move_to([-4.6, 0.6, 0])
        lines = VGroup(tx("2012: Minnesota agrees to help pay for a stadium for the Vikings", 18, WHITE, bold=True),
                       tx("its share to come from new electronic pull-tabs run by charities", 18, BET, bold=True),
                       tx(f"forecast: {mn(C['rise13'], 1)} of new tax in the first year, {mn(C['rise14'], 1)} a year after", 18, GATE, bold=True),
                       tx("what happened: chapter ten", 18, PUBLIC, bold=True)).arrange(DOWN, aligned_edge=LEFT, buff=0.38).move_to([1.6, 0.3, 0])
        for m in lines:
            fit(m, 8.6)
        src = source("Minnesota Department of Revenue, analysis of H.F. 2958 (the Vikings' stadium), 10 May 2012", size=12)
        beat(self,
             "<bookmark mark='a'/> Sometimes the promises are about how the public's share will be paid. In 2012 Minnesota "
             "agreed to help pay for a new stadium for the Vikings, its NFL team. <bookmark mark='b'/> The state's share was to "
             "come from new kinds of charitable gambling, electronic pull-tabs and linked bingo, taxed by the state. "
             f"<bookmark mark='c'/> The Department of Revenue forecast {C['rise13']:.1f} million dollars of new tax in the first "
             f"year and {C['rise14']:.1f} million a year after that. <bookmark mark='d'/> We will see what happened in chapter ten.",
             base=[st, src], steps=list(lines))

    def lesson_(self):
        lesson(self, "Stadiums",
               [("a closed league rations clubs, so cities bid for them", TV),
                ("the bids are often stadiums, partly paid with public money", PUBLIC),
                ("impact studies count spending that would have happened anyway", GATE),
                ("the measured effects are small; the land around the park is not", OWNER)],
               "So: <bookmark mark='a'/> a closed league rations its clubs, so cities bid for them. <bookmark mark='b'/> The bids "
               "are often stadiums, partly paid with public money. <bookmark mark='c'/> The studies that justify them usually count "
               "spending that would have happened anyway. <bookmark mark='d'/> The measured effects on cities are small; the value "
               "of the land around a park, as the Braves show, can be large, and it goes to whoever owns that land.")
