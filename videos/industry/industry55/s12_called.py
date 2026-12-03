from __future__ import annotations

from videos.industry.industry55.common import *  # noqa: F403


class Called(VoiceoverScene):
    def construct(self):
        card(self, 10, "Called it?", "Did the stadium's money arrive as forecast?",
             "Chapter ten. Called it? This series checks forecasts against what happened. Here, the forecast that paid for a "
             "stadium.", lit=("change",))
        self.forecast()
        self.actual()
        self.gap()
        self.verdict()
        self.ours()
        self.watch()

    def forecast(self):
        C = R["called"]
        rows = [["Minnesota's lawful gambling taxes", "forecast, May 2012"],
                ["the old law's base", mn(C["base"], 1)],
                ["new tax, fiscal 2013", f"+{mn(C['rise13'], 1)}"],
                ["new tax, fiscal 2014 and after", f"+{mn(C['rise14'], 1)} a year"],
                ["target for fiscal 2016", mn(C["target"], 1)]]
        t = ctable(rows, col_x=[-5.6, 1.4], top=1.8, row_h=0.75, size=20, colors=[WHITE, GATE])
        src = source("Minnesota Department of Revenue, analysis of H.F. 2958 (the Vikings' stadium), 10 May 2012", size=12)
        beat(self,
             "<bookmark mark='a'/> In May 2012 Minnesota's Department of Revenue costed the stadium law. Under the old law, the "
             f"state's taxes on charitable gambling were forecast at about {C['base']:.1f} million dollars a year. "
             f"<bookmark mark='b'/> The new electronic games would add {C['rise13']:.1f} million in the first fiscal year, "
             f"<bookmark mark='c'/> and {C['rise14']:.1f} million a year after that, <bookmark mark='d'/> for a total of "
             f"{C['target']:.1f} million by fiscal 2016. The law even set that figure as a target: reach it, and the new tax "
             "rates would come down.",
             base=[t[0], src], steps=list(t[1:]))

    def actual(self):
        C = R["called"]
        ser = {"receipts": ({float(y): v for y, v in C["actual"].items()}, CLUB),
               "forecast": ({float(y): v for y, v in C["forecast"].items()}, GATE)}
        ch = line_chart(ser, x=(2013, 2020), y=(0, 100), xticks=list(range(2013, 2021)), yticks=[0, 25, 50, 75, 100],
                        xfmt=lambda v: f"{int(v)}", yfmt=lambda v: f"${v:.0f}m", ylabel="lawful gambling taxes, US$ million, fiscal years",
                        width=8.2, height=4.2, center=(-1.0, -0.45))
        m = marker(ch.ax, 2016, C["actual"][2016], f"2016: {mn(C['actual'][2016], 1)}", CLUB, side=DOWN)
        src = source("Minnesota House Fiscal Analysis, 'Lawful Gambling Tax Receipt Detail' (October 2021), from the Department of Revenue", size=12)
        beat(self,
             "<bookmark mark='a'/> Here is the forecast. <bookmark mark='b'/> And here is what came in, all forms of charitable "
             f"gambling together: {C['actual'][2013]:.1f} million dollars in fiscal 2013, barely above the old base. "
             f"<bookmark mark='c'/> {C['actual'][2016]:.1f} million in fiscal 2016, {C['hit16']:.0f} per cent of the target. "
             f"Receipts kept growing, to {C['actual'][2019]:.1f} million in 2019, but had not reached the 2016 target by 2020.",
             base=[ch.frame, src], steps=[VGroup(ch.lines["forecast"], ch.labels["forecast"]), VGroup(ch.lines["receipts"], ch.labels["receipts"]), m])

    def gap(self):
        C = R["called"]
        c = stat_cards([(mn(C["s13"], 2), "the first year's receipts above the old base, counted for the stadium", PUBLIC),
                        (mn(C["rise13"], 1), "the forecast", GATE),
                        (mn(C["short"], 0), "the shortfall against the forecast, fiscal 2013 to 2016", PUBLIC)], y=0.5, size=38, span=12.4)
        src = source("Minnesota House Fiscal Analysis (2021); Minnesota Department of Revenue (2012); this series' sum", size=12)
        beat(self,
             f"<bookmark mark='a'/> In the first year, the receipts above the old base, the money counted for the stadium, came "
             f"to {1000 * C['s13']:.0f} thousand dollars. <bookmark mark='b'/> The forecast had been {C['rise13']:.1f} million. "
             f"<bookmark mark='c'/> Over four years the receipts fell {C['short']:.0f} million dollars short of the forecast. "
             "The stadium was built all the same.",
             base=[src], steps=list(c))

    def verdict(self):
        g = VGroup(tx("Verdict: wrong, by a wide margin", 26, PUBLIC, bold=True),
                   tx("the forecast assumed that new games would find players at once", 18, GREY_A),
                   tx("they did, slowly: receipts grew every year but one to 2020", 18, GREY_A),
                   tx("the stadium was built anyway; a shortfall falls on the state's other money", 18, GREY_A)
                   ).arrange(DOWN, aligned_edge=LEFT, buff=0.3).move_to([0, 0.2, 0])
        for m in g:
            fit(m)
        tag = estimate_tag("this series' verdict", size=12)
        beat(self,
             "<bookmark mark='a'/> The verdict: wrong, by a wide margin. <bookmark mark='b'/> The forecast assumed the new games "
             "would find players at once. <bookmark mark='c'/> They found them slowly; receipts grew every year but one up to "
             "2020. <bookmark mark='d'/> The stadium was built anyway, and when money earmarked for a public share falls short, "
             "the difference falls on the state's other money. In this series' reading that is the usual shape: the forecast "
             "that sells a stadium is optimistic, and the public carries the difference.",
             base=[tag], steps=list(g))

    def ours(self):
        C = R["called"]
        claim = VGroup(tx("Our call, 1 December 2026", 20, GATE, bold=True),
                       tx("From December 2026 to December 2027, America's price index for admission to sporting events will rise "
                          "more than the index for all items.", 18, WHITE, bold=True),
                       tx(f"Probability: {100 * C['prob']:.0f}%", 21, GATE, bold=True)).arrange(DOWN, aligned_edge=LEFT, buff=0.12).move_to([0, 1.7, 0])
        for m in claim:
            fit(m)
        why = bullets([f"for: it did so in {C['faster']} of the {C['years']} years from 1999 to 2025, and by four points in 2025",
                       "for: media money and new premium seating keep clubs' prices rising",
                       f"against: in the latest twelve months it rose {C['sp_yoy']:.1f}% against {C['cp_yoy']:.1f}% for all items",
                       "against: a weak economy hits discretionary spending first"], size=15).move_to([0, -0.9, 0])
        rule = tx("scored on the BLS's CPI-U, not seasonally adjusted: CUUR0000SS62031 against CPIAUCNS, December 2027 over December 2026",
                  15, GREY_B).to_edge(DOWN, buff=0.7)
        fit(rule)
        tag = estimate_tag("this series' call, logged in explainer/industry/calls.py", size=12)
        beat(self,
             "Now ours. <bookmark mark='a'/> We say the price of a ticket to a sporting event will rise faster than prices in "
             f"general over 2027, and give it {100 * C['prob']:.0f} per cent. <bookmark mark='b'/> For: it has done so in "
             f"{C['faster']} years out of {C['years']}, and comfortably in 2025. Against: in the latest twelve months it rose "
             f"only {C['sp_yoy']:.1f} per cent, against {C['cp_yoy']:.1f} for all prices, and a weak economy would hit tickets "
             "before groceries. <bookmark mark='c'/> The Bureau of Labor Statistics will settle it in January 2028.",
             base=[tag], steps=[claim, why, rule])

    def watch(self):
        items = [("rights", "each league's next media deal, and who buys it: broadcasters or streamers", TV),
                 ("labour", "the players' agreements, and the seasons they might stop", PLAYER),
                 ("stadiums", "the next public subsidy, and whose land is beside it", PUBLIC),
                 ("betting", "state taxes on bookmakers, and the leagues' integrity rules", BET)]
        g = VGroup(*[VGroup(tx(n, 18, c, bold=True), tx(d, 14, GREY_A)).arrange(RIGHT, buff=0.3) for n, d, c in items]
                   ).arrange(DOWN, aligned_edge=LEFT, buff=0.42).move_to([0, 0.0, 0])
        for row in g:
            fit(row)
        hd = tx("What to watch", 22, WHITE, bold=True).to_edge(UP, buff=0.6)
        tag = estimate_tag("this series' watch list", size=12)
        beat(self,
             "What to watch? <bookmark mark='a'/> Each league's next media deal, and whether streamers or broadcasters win it. "
             "<bookmark mark='b'/> The players' agreements, and whether any season stops. <bookmark mark='c'/> The next "
             "stadium subsidy, and who owns the land beside it. <bookmark mark='d'/> And the taxes and rules on betting.",
             base=[hd, tag], steps=list(g))
