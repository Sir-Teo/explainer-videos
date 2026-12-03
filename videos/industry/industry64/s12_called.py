from __future__ import annotations

from videos.industry.industry64.common import *  # noqa: F403


class Called(VoiceoverScene):
    def construct(self):
        card(self, 10, "Called it, and three forecasts", "How good were the forecasts, and what is ours?",
             "Chapter ten. Called it, and three forecasts. How good were the forecasts before, and what are ours?",
             lit=("unit", "make", "money", "who", "state", "next"))
        self.theirs()
        self.newer()
        self.ours()
        self.unknown()
        self.lesson_()

    def theirs(self):
        Dd, C = R["deaths"], R["called"]
        p17 = {float(y): v / 1e6 for y, v in Dd["p2017"].items() if 2017 <= y <= 2024}
        est = {float(y): v / 1e6 for y, v in Dd["est"].items() if y >= 2015}
        ser = {"estimated": (est, OLD), "projected in 2017": (p17, NEW)}
        ch = line_chart(ser, x=(2015, 2024), y=(2.4, 3.6), xticks=[2015, 2017, 2019, 2021, 2024], yticks=[2.4, 2.8, 3.2, 3.6],
                        xfmt=lambda v: f"{int(v)}", yfmt=lambda v: f"{v:.1f}", ylabel="deaths a year, millions", width=8.2,
                        height=4.0, center=(-1.0, -0.4))
        mk = callout(ch.ax, 2021, est[2021.0], f"{C['miss'][2021]:.0f}% in 2021", DEAD, at=(2017.6, 3.35))
        mk2 = callout(ch.ax, 2024, p17[2024.0], f"{C['miss'][2024]:.0f}% in 2024", NEW, at=(2022.4, 2.55))
        src = source("US Census Bureau: 2017 National Population Projections (np2017_d3_mid); population estimates, V2020 and V2024", size=12)
        beat(self,
             "<bookmark mark='a'/> First, someone else's forecast. In 2017 the Census Bureau projected deaths year by "
             f"year. <bookmark mark='b'/> Even before the pandemic it ran about {-C['miss'][2019]:.0f} per cent low. "
             "<bookmark mark='c'/> Then the pandemic: the projection "
             f"was {-C['miss'][2021]:.0f} per cent too low in 2021. <bookmark mark='d'/> And even in 2024 it was still "
             f"{-C['miss'][2024]:.0f} per cent too low. So one of the best forecasts in economics missed by a fifth when it "
             "mattered most. The ageing was right; the shock could not be in it.",
             base=[ch.frame, src], steps=[VGroup(ch.lines["estimated"], ch.labels["estimated"]),
                                          VGroup(ch.lines["projected in 2017"], ch.labels["projected in 2017"]), mk, mk2])

    def newer(self):
        C, Dd = R["called"], R["deaths"]
        c = stat_cards([(f"{C['p23_2024'] / 1e6:.2f}m", "the 2023 projection, for 2024", NEW),
                        (f"{C['est'][2024] / 1e6:.2f}m", "the estimate for the year to mid-2024", OLD),
                        (f"{C['p23_miss']:.1f}%", "the miss", DEAD)], y=1.5, size=34, span=12.0)
        years = [2023, 2024]
        items = []
        for y in years:
            items.append((f"{y}: projected (2023)", Dd["p2023"][y] / 1e6, NEW, f"{Dd['p2023'][y] / 1e6:.2f}m"))
            items.append((f"{y}: estimated", Dd["est"][y] / 1e6, OLD, f"{Dd['est'][y] / 1e6:.2f}m"))
        rows = hbars(items, max_value=3.4, x0=-0.6, top=-0.2, row=0.55, length=6.0, size=15, bar_h=0.36)
        src = source("US Census Bureau: 2023 National Population Projections; Vintage 2024 estimates", size=12)
        beat(self,
             "<bookmark mark='a'/> The newer projection, of 2023, does better, but not perfectly: about "
             f"{C['p23_2024'] / 1e6:.1f} million deaths for 2024, <bookmark mark='b'/> against an estimate of about "
             f"{C['est'][2024] / 1e6:.1f} million, <bookmark mark='c'/> some {-C['p23_miss']:.0f} per cent low. A projection is a "
             "forecast, and the estimate is the count. That is why this report's own "
             "forecast below is scored against the Bureau's estimate, not its projection.",
             base=[src, rows.axis], steps=[[c[0], rows[0], rows[2]], [c[1], rows[1], rows[3]], c[2]])

    def ours(self):
        rows = [["this report's forecast", "probability", "scored by", "due"],
                ["deaths in the year to June 2027 above 3.1 million", f"{get('wk64.call_deaths'):.0f}%",
                 "Census Vintage 2027", "Dec 2027"],
                ["SCI's 2026 comparable cremation rate above 64.6%", f"{get('wk64.call_crem'):.0f}%", "SCI's 10-K for 2026",
                 "Mar 2027"],
                ["no amended Funeral Rule as a final rule in 2027", f"{get('wk64.call_ftc'):.0f}%", "the Federal Register",
                 "Jan 2028"]]
        t = ctable(rows, col_x=[-6.5, 0.6, 2.4, 5.2], top=1.6, row_h=0.8, size=16, colors=[WHITE, NEW, OLD, CHECK])
        fit(t, 13.2)
        tag = estimate_tag("our calls, entered in calls.py with the rule that will score them", size=12)
        beat(self,
             "<bookmark mark='a'/> Here are three forecasts of our own. Each has a probability, and a public document, "
             "named today, decides whether it was right. "
             "<bookmark mark='b'/> Deaths in the year to June 2027 above 3.1 million: "
             f"{get('wk64.call_deaths'):.0f} per cent. The 2023 projection gives about "
             f"{R['called']['p23_2027'] / 1e6:.2f} million for 2027, and it has run low. <bookmark mark='c'/> SCI's "
             f"cremation rate for 2026 above 64.6 per cent: {get('wk64.call_crem'):.0f} per cent, since it rose half a "
             f"point in 2025 and Carriage's rose almost a point. <bookmark mark='d'/> And no amended Funeral Rule in 2027: "
             f"{get('wk64.call_ftc'):.0f} per cent, since three years after the workshop there is not yet even a proposed "
             "rule. A probability can be scored, as Part 62 showed: of the things we call at three in four, about three in "
             "four should come true. Too many, and we were timid; too few, and we were sure of ourselves for no reason.",
             base=[tag, t[0]], steps=[VGroup()] + list(t[1:]))

    def unknown(self):
        lines = [("the national cremation rate: trade associations, members only", OLD),
                 ("private operators' prices and margins", OLD),
                 ("each town's market share: no public data", OLD),
                 ("state licensing and its effect on entry: not swept", OLD)]
        lines_beat(self,
                   "<bookmark mark='a'/> And what this report cannot know. The national cremation rate, which sits behind "
                   "members-only doors. <bookmark mark='b'/> The prices and margins of private operators. "
                   "<bookmark mark='c'/> Market shares town by town, where competition actually happens. "
                   "<bookmark mark='d'/> And the states' licensing rules, which this sweep did not cover. Saying so is part "
                   "of the report.",
                   lines, "our sweep log", title="What this report cannot know")

    def lesson_(self):
        C = R["called"]
        lesson(self, "Called it",
               [(f"the 2017 projection: {C['miss'][2021]:.0f}% in 2021, {C['miss'][2024]:.0f}% in 2024", DEAD),
                ("even the best forecasts miss shocks", OLD),
                ("three calls, each with a probability, a source and a date", NEW),
                ("and a list of what could not be known", CHECK)],
               f"Called it, then. <bookmark mark='a'/> The Bureau's projection of 2017 missed by {-C['miss'][2021]:.0f} per cent in the "
               "pandemic. <bookmark mark='b'/> Even the best forecasts miss shocks. <bookmark mark='c'/> This report "
               "leaves three calls, each with a probability, a source that will settle it and a date. "
               "<bookmark mark='d'/> And a list of what it could not know.")
