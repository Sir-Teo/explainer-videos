from __future__ import annotations

from videos.industry.industry62.common import *  # noqa: F403


def yf(end: str) -> float:
    """A date as a fractional year, for the x axis."""
    return int(end[:4]) + (int(end[5:7]) - 1) / 12 + int(end[8:10]) / 365


class Run(VoiceoverScene):
    def construct(self):
        card(self, 1, "Run it: forecast the quarter", "Can public data tell you a company's sales before it does?",
             "Chapter one. Run it. Forecast a company's quarter before the company reports it.", lit=("unit", "change"))
        self.company()
        self.ratio_()
        self.forecasters()
        self.board()
        self.errors()
        self.guidance()
        self.lesson_()

    def company(self):
        U = R["run"]
        st = draw.shop(2.2, NEW).move_to([-4.4, -0.2, 0])
        c = stat_cards([(f"{get('hd62.stores25'):,}", "stores at the end of fiscal 2025", NEW),
                        (bn(get("hd62.sales25"), 1), "net sales, fiscal 2025", ACTUAL),
                        (f"{U['share']:.0f}%", "of all US building-material store sales", DATA)],
                       y=0.6, size=34, span=9.0)
        c.shift(RIGHT * 1.6)
        src = source("The Home Depot, Form 10-K for fiscal 2025 and Form 8-K of 24 February 2026; US Census Bureau via FRED", size=12)
        beat(self,
             f"<bookmark mark='a'/> The company: The Home Depot, the largest home-improvement retailer, with "
             f"{get('hd62.stores25'):,} stores. <bookmark mark='b'/> In fiscal 2025 it sold {get('hd62.sales25'):.1f} "
             f"billion dollars of goods. <bookmark mark='c'/> That is equal to about {U['share']:.0f} per cent of everything "
             "the Census Bureau counts at America's building-material and garden stores over the same twelve months. So "
             "when those stores' sales move, The Home Depot's should move too. That is the whole idea.",
             base=[src, st], steps=list(c))

    def ratio_(self):
        qs = [q for q in R["run"]["qs"] if q.driver and q.end >= "2014-01-01"]
        ser = {"Home Depot's sales / the stores' sales": ({yf(q.end): q.sales / q.driver for q in qs}, BOTH)}
        ch = line_chart(ser, x=(2014, 2027), y=(0.24, 0.36), xticks=[2014, 2016, 2018, 2020, 2022, 2024, 2026],
                        yticks=[0.24, 0.28, 0.32, 0.36], xfmt=lambda v: f"{int(v)}", yfmt=lambda v: f"{v:.2f}",
                        ylabel="each quarter: the company's sales / the Census series, same months", width=8.6, height=4.0,
                        center=(-0.6, -0.4), label_end=False)
        big = {q.end: q for q in qs}
        m1 = marker(ch.ax, yf("2019-02-03"), big["2019-02-03"].sales / big["2019-02-03"].driver, "a 14-week quarter", CASH, side=UP)
        m2 = marker(ch.ax, yf("2025-02-02"), big["2025-02-02"].sales / big["2025-02-02"].driver, "14 weeks, and SRS", CASH, side=UP)
        m3 = callout(ch.ax, yf("2024-07-28"), big["2024-07-28"].sales / big["2024-07-28"].driver, "SRS bought, June 2024", DEAD,
                     at=(2022.6, 0.262))
        src = source("The Home Depot, Forms 10-Q and 10-K (SEC company facts); US Census Bureau via FRED (MRTSSM444USN)", size=12)
        beat(self,
             "<bookmark mark='a'/> Does the idea hold? Each dot of this line is one quarter: the company's sales "
             "divided by what all the stores sold in the same months. For years it drifted slowly upward, between about a "
             "quarter and a third, with a seasonal wobble. <bookmark mark='b'/> But it jumps when the company's quarter has fourteen weeks "
             "instead of thirteen, as the last quarter of every sixth year or so does. <bookmark mark='c'/> And it jumps for "
             "good when the company buys something the stores' data cannot see: SRS, a distributor to roofers, "
             f"landscapers and pool contractors, bought in June 2024, added {get('hd62.srs24'):.1f} billion dollars of sales that year. "
             "The data see the stores. Only the filings tell you about the weeks and the acquisitions.",
             base=[ch.frame, src], steps=[ch.lines["Home Depot's sales / the stores' sales"], m1, VGroup(m3, m2)])

    def forecasters(self):
        rows = [("the filings alone", "last year's quarter, grown at last quarter's year-on-year rate", NAIVE),
                ("the data", "last year's ratio to the stores' sales, times this quarter's stores' sales", DATA),
                ("the data and the filings", "that ratio, adjusted by its latest change, with the weeks counted", BOTH)]
        g = VGroup()
        for name, how, col in rows:
            box = RoundedRectangle(corner_radius=0.1, width=12.0, height=1.05, stroke_color=col, stroke_width=2.5,
                                   fill_color="#1A2130", fill_opacity=1)
            t = VGroup(tx(name, 20, col, bold=True), tx(how, 16, WHITE)).arrange(DOWN, aligned_edge=LEFT, buff=0.12)
            t.move_to(box.get_left() + RIGHT * 0.3, aligned_edge=LEFT)
            g.add(VGroup(box, t))
        g.arrange(DOWN, buff=0.3).move_to([0, -0.1, 0])
        hd = tx("Three forecasters, each shown only what was public before the quarter", 21, WHITE, bold=True).to_edge(UP, buff=0.6)
        tag = estimate_tag("the Works (works/analyst.py)", size=12)
        beat(self,
             "Now the choice. Three forecasters, each a few lines of code in the Works, the models these films build, and "
             "each allowed to see only what was public before the company reported. <bookmark mark='a'/> "
             "The first reads only the company's own filings: it takes the same quarter last year and grows it at the rate "
             "the company grew last quarter. <bookmark mark='b'/> The second reads only the data: last year's ratio of the "
             "company's sales to the stores' sales, times this quarter's stores' sales. <bookmark mark='c'/> The third reads "
             "both. It adjusts that ratio by how much it changed in the latest quarter, which catches an acquisition one "
             "quarter after it closes, and it counts the weeks in each quarter from the company's fiscal calendar. Which would you "
             "trust with your money, quarter after quarter? Pause, and pick one before the scores come up.",
             base=[hd, tag], steps=list(g))

    def board(self):
        S, Rc = R["run"]["scores"], R["run"]["recent"]
        rows = [["forecaster", "average miss, 2015-2026", "since 2022", "worst quarter"]]
        for k in ("naive", "ratio", "drift"):
            w = S[k]["worst"]
            rows.append([FNAME[k], f"{S[k]['mae']:.1f}%", f"{Rc[k]['mae']:.1f}%", f"{w['error']:+.1f}% ({fq(w['end'])})"])
        t = ctable(rows, col_x=[-6.0, -1.6, 1.6, 3.8], top=1.6, row_h=0.75, size=18, colors=[WHITE, WHITE, WHITE, OLD])
        for i, k in enumerate(("naive", "ratio", "drift"), start=1):
            t[i][0].set_color(FCOL[k])
            t[i][1].set_color(FCOL[k])
        hd = tx(f"{S['drift']['n']} quarters the forecasters never saw: average size of the miss", 21, WHITE, bold=True).to_edge(UP, buff=0.6)
        tag = estimate_tag("the Works: one-quarter-ahead forecasts, fiscal 2015 to 2026", size=12)
        beat(self,
             f"<bookmark mark='a'/> Now the score, over {S['drift']['n']} quarters from 2015, each forecast made without "
             f"seeing that quarter's result. Reading the filings alone, the average miss is {S['naive']['mae']:.1f} per "
             f"cent, and in the pandemic summer of 2021 it missed by {S['naive']['worst']['error']:.0f}. "
             "<bookmark mark='b'/> Reading the data alone does a little better, but it fell behind every time the company "
             "bought something. <bookmark mark='c'/> Reading both, "
             f"{S['drift']['mae']:.1f} per cent, and never worse than {abs(S['drift']['worst']['error']):.1f}. Neither "
             "source alone is as good as the two together: that is the analyst's job in one table.",
             base=[hd, tag, t[0]], steps=[t[1], t[2], t[3]])

    def errors(self):
        T = R["run"]["tests"]
        ser = {"the filings alone": ({yf(r["end"]): r["error"] for r in T["naive"]}, NAIVE),
               "the data and the filings": ({yf(r["end"]): r["error"] for r in T["drift"]}, BOTH)}
        ch = line_chart(ser, x=(2015, 2027), y=(-15, 25), xticks=[2015, 2017, 2019, 2021, 2023, 2025, 2027],
                        yticks=[-10, 0, 10, 20], xfmt=lambda v: f"{int(v)}", yfmt=lambda v: f"{v:+.0f}%",
                        ylabel="forecast less actual, per cent of actual", width=8.4, height=4.2, center=(-1.0, -0.4),
                        nudge={"the filings alone": 0.25, "the data and the filings": -0.2})
        zero = DashedLine(ch.ax.c2p(2015, 0), ch.ax.c2p(2027, 0), color=GREY_B, stroke_width=1.5)
        src = source("The Home Depot's filings; US Census Bureau via FRED; the Works", size=12)
        beat(self,
             "<bookmark mark='a'/> Quarter by quarter, the misses. The filings alone were thrown far off by the pandemic: "
             "a year of lockdowns made last year's growth a terrible guide to this year's. <bookmark mark='b'/> The data "
             "saw the pandemic as it happened, because the stores' sales moved with the company's. The forecaster that "
             "reads both stays within a few per cent through all of it.",
             base=[ch.frame, src, zero], steps=[VGroup(ch.lines["the filings alone"], ch.labels["the filings alone"]),
                                                VGroup(ch.lines["the data and the filings"], ch.labels["the data and the filings"])])

    def guidance(self):
        G = R["guidance"]
        rows = [["fiscal year", "the company's guidance", "what happened"]]
        for g in G:
            said = (f"{g['lo']:.1f}% to {g['hi']:.1f}%, then {g['said']:.1f}%" if g.get("lo") is not None
                    else ("about flat" if g["said"] == 0 else f"about {g['said']:+.1f}%"))
            rows.append([str(g["year"]), said, "due February 2027" if g["did"] is None else f"{g['did']:+.1f}%"])
        t = ctable(rows, col_x=[-5.2, -2.2, 2.6], top=1.6, row_h=0.7, size=18, colors=[WHITE, CORE, NEW])
        hd = tx("Total sales growth: what The Home Depot said in February, and what happened", 20, WHITE, bold=True).to_edge(UP, buff=0.6)
        src = source("The Home Depot, earnings releases of February 2023-2026 and 17 November 2026; Forms 10-K", size=12)
        beat(self,
             "<bookmark mark='a'/> What should a forecast be compared with? Analysts usually compare theirs with the "
             "consensus, the average of other analysts' forecasts, which data vendors compile and sell. This film does not "
             "use it. It uses the one forecast every investor can read: the company's own, called guidance. "
             "<bookmark mark='b'/> In February 2023 The Home Depot expected flat sales for the year; they fell "
             f"{abs(get('hd62.a23')):.1f} per cent. <bookmark mark='c'/> In 2024 sales grew far more than it expected, mostly "
             "because it then bought SRS, which the guidance did not include. <bookmark mark='d'/> In 2025 it was close. "
             "<bookmark mark='e'/> For 2026 it gave a range in February and narrowed it as the year went on. Even the "
             "company does not know its own year in advance, and it knows more than anyone.",
             base=[hd, src, t[0]], steps=[VGroup(), t[1], t[2], t[3], t[4]])

    def lesson_(self):
        lesson(self, "Run it: forecast the quarter",
               [("public data can tell you a retailer's quarter within a few per cent", BOTH),
                ("the filings tell you what the data cannot: weeks, acquisitions", CORE),
                ("together they beat either alone", LIVE),
                ("score the forecaster on many quarters, never on one", NEW)],
               "What Run it showed. <bookmark mark='a'/> Public data can tell you a retailer's quarter within a few per cent, before the "
               "company reports it. <bookmark mark='b'/> The filings tell you what the data cannot see: an extra week, a "
               "company bought. <bookmark mark='c'/> Together they beat either alone. <bookmark mark='d'/> And a forecaster "
               "is judged on many quarters, never on the one that made a good story.",
               tag="the Works; the film's reading")
