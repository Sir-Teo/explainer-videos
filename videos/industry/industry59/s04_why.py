from __future__ import annotations

from videos.industry.industry59.common import *  # noqa: F403


class Why(VoiceoverScene):
    def construct(self):
        card(self, 3, "Why the shakeout", "Why do the early and the large pull away?",
             "Chapter three. Why the shakeout. Three explanations, and the Works can show the first.", lit=("moat", "cost"))
        self.costs()
        self.scale()
        self.gap()
        self.design()
        self.faster()
        self.takeoff()
        self.lesson_()

    def costs(self):
        P = R["run"]["paths"]
        cols = {"F": LIVE, "D": CORE, "S": DEAD, "B": OLD}
        ser = {f"{n}": ({float(t): c for t, c, _ in P[n]}, cols[n]) for n in ("F", "D", "S", "B")}
        ch = line_chart(ser, x=(0, 50), y=(0, 1.2), xticks=[0, 10, 20, 30, 40, 50], yticks=[0, 0.3, 0.6, 0.9, 1.2],
                        xfmt=lambda v: f"year {v:.0f}", yfmt=lambda v: f"{v:.1f}", ylabel="unit cost, Run it's entrants (1 = a typical first entrant)",
                        width=8.2, height=4.4, center=(-1.0, -0.35), nudge={"D": 0.15, "S": -0.15})
        tag = estimate_tag("the Works (lifecycle.cohort)", size=12)
        beat(self,
             "<bookmark mark='a'/> First, scale in improvement. Here are four of Run it's entrants. F and D entered early and "
             "grew; <bookmark mark='b'/> their costs fall faster every year, because each improvement is spread over more "
             "units. <bookmark mark='c'/> S entered in year thirteen at a low cost, but small, and its cost falls more slowly. "
             "<bookmark mark='d'/> B entered first, at a higher cost, and never caught up.",
             base=[ch.frame, tag], steps=[VGroup(ch.lines["F"], ch.labels["F"], ch.lines["D"], ch.labels["D"]), VGroup(),
                                          VGroup(ch.lines["S"], ch.labels["S"]), VGroup(ch.lines["B"], ch.labels["B"])])

    def scale(self):
        lines = [("an improvement in how the product is made costs the same to find", NEW),
                 ("but saves money on every unit the firm makes", CASH),
                 ("so the largest firms gain most from improving, and improve most", LIVE),
                 ("their lead in cost grows, and entrants find the door closed", DEAD)]
        lines_beat(self,
                   "<bookmark mark='a'/> Klepper's argument. Finding a better way to make the product costs about the same "
                   "whoever finds it, <bookmark mark='b'/> but it saves money on every unit the firm makes. <bookmark mark='c'/> "
                   "So the largest firms gain most from improving, and spend most on it. <bookmark mark='d'/> Their lead in cost "
                   "grows, the price falls, and newcomers find they cannot match it.",
                   lines, "after Klepper (1996), abstract via RePEc")

    def gap(self):
        from videos.industry.industry59.compute import market
        P = {t: c for t, c, _ in R["run"]["paths"]["F"]}
        m = market()
        f_rate = 100 * (1 - (P[22] / P[12]) ** (1 / 10))
        c = stat_cards([(f"{100 * m.spill:.0f}% a year", "how fast a newcomer's best possible cost falls, as know-how spreads", DEAD),
                        (f"{f_rate:.1f}% a year", "how fast F's cost fell in years 12-22, as it grew", LIVE)], y=0.6, size=40, span=11.0)
        tag = estimate_tag("the Works (lifecycle.Market.spill; Run it's entrant F)", size=12)
        beat(self,
             "<bookmark mark='a'/> In numbers: in the Works, the best cost a newcomer can start with falls about "
             f"{100 * m.spill:.0f} per cent a year, as know-how spreads through the industry. <bookmark mark='b'/> F, growing, "
             f"cut its own cost by about {f_rate:.1f} per cent a year between years twelve and twenty-two. A gap that widens "
             "every year is a door closing.",
             base=[tag], steps=list(c))

    def design(self):
        lines = [("early: many designs compete; products differ a lot", NEW),
                 ("then one design wins: the dominant design", CORE),
                 ("after it, competition moves to cost and process", CASH),
                 ("and firms bet on the losing designs leave", DEAD)]
        lines_beat(self,
                   "<bookmark mark='a'/> Second, the dominant design. Early in an industry many designs compete, and products "
                   "differ wildly. <bookmark mark='b'/> Then one design wins, and almost everyone adopts it. "
                   "<bookmark mark='c'/> After that, competition moves from what the product is to how cheaply it is made, which "
                   "favours the large. <bookmark mark='d'/> And firms that bet on the losing designs leave.",
                   lines, "this series' summary, after Utterback, Mastering the Dynamics of Innovation (1994)")

    def faster(self):
        c = stat_cards([(f"{get('ag59.early'):.0f} years", "from a new product's launch to rivals' entry, around 1900", OLD),
                        (f"{get('ag59.late'):.1f} years", "the same, for innovations of 1967-86", NEW),
                        (f"{get('ag59.n'):.0f}", "major product innovations studied", CORE)], y=0.6, size=40, span=12.0)
        src = source("Agarwal and Gort, Journal of Law and Economics (2001), abstract via RePEc", size=12)
        beat(self,
             "<bookmark mark='a'/> Third, the head start itself, and it has shrunk. Rajshree Agarwal and Michael Gort studied "
             f"{get('ag59.n'):.0f} major new products. Around 1900 the first maker had on average almost "
             f"{get('ag59.early'):.0f} years before rivals entered. <bookmark mark='b'/> For innovations of 1967 to 1986, "
             f"{get('ag59.late'):.1f} years. They put it down mainly to know-how moving more easily between firms. "
             "<bookmark mark='c'/> A first mover's lead now has to be won by growing, not by being alone.",
             base=[src], steps=list(c))

    def takeoff(self):
        q = quote(["'new firm entry dominates other factors", "in explaining observed sales takeoff times'"],
                  "Agarwal and Bayus, Management Science (2002)", size=24).move_to([0, 0.5, 0])
        src = source("Agarwal and Bayus (2002), abstract via RePEc", size=12)
        beat(self,
             "<bookmark mark='a'/> And the crowd is not wasted. Agarwal and Barry Bayus found that what made a new product's "
             "sales take off was not mainly falling prices but the entry of new firms, which improved the product. The rush "
             "in builds the market that only a few will keep.",
             base=[src], steps=[q])

    def lesson_(self):
        lesson(self, "Why the shakeout",
               [("improvements pay most to the largest, so the large get cheaper fastest", LIVE),
                ("a dominant design moves competition to cost", CORE),
                ("first movers' head starts have shrunk from decades to years", NEW),
                ("the crowd builds the market that a few keep", CASH)],
               "Why the shakeout, then? <bookmark mark='a'/> Improvements pay most to the largest firms, so the large get "
               "cheaper fastest. "
               "<bookmark mark='b'/> Once a dominant design wins, competition moves to cost. <bookmark mark='c'/> A first "
               "mover's head start has shrunk from decades to a few years. <bookmark mark='d'/> And the crowd of entrants "
               "builds the market that only a few of them will keep.")
