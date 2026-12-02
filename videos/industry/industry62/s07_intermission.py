from __future__ import annotations

from videos.industry.industry62.common import *  # noqa: F403


class Intermission(VoiceoverScene):
    def construct(self):
        self.table_()
        self.strip()
        self.read()

    def table_(self):
        T = R["run"]["tests"]["drift"][-10:]
        rows = [["quarter", "ended", "forecast", "reported", "miss"]]
        for r in T:
            rows.append([fq(r["end"]), r["end"], bn(r["forecast"], 1), bn(r["actual"], 1), f"{r['error']:+.1f}%"])
        t = ctable(rows, col_x=[-5.0, -2.8, -0.2, 2.2, 4.4], top=2.6, row_h=0.48, size=16, colors=[NEW, OLD, BOTH, ACTUAL, WHITE])
        for i, r in enumerate(T, start=1):
            t[i][4].set_color(LIVE if abs(r["error"]) < 2 else (CASH if abs(r["error"]) < 4 else DEAD))
        hd = tx("Intermission: the last ten quarters, forecast from the data and the filings", 20, WHITE, bold=True).to_edge(UP, buff=0.4)
        src = source("The Home Depot's filings; US Census Bureau via FRED; the Works", size=12)
        beat(self,
             "An intermission, with the forecaster's recent record laid out. <bookmark mark='a'/> The last ten quarters: "
             "what the forecaster said, using only what was public before each report, and what the company then "
             "reported. <bookmark mark='b'/> Green for a miss under two per cent, orange under four, red beyond. Look at "
             "the misses in a row after an acquisition, and how the forecaster recovers a quarter later.",
             base=[hd, src, t[0]], steps=[VGroup(*t[1:6]), VGroup(*t[6:])])

    def strip(self):
        T = R["run"]["tests"]
        ax = NumberLine(x_range=[-14, 24, 2], length=9.2, include_numbers=False, color=GREY_B).move_to([1.4, -0.2, 0])
        ticks = VGroup(*[tx(f"{v:+d}%", 13, GREY_B).next_to(ax.n2p(v), DOWN, buff=0.15) for v in (-10, -5, 0, 5, 10, 15, 20)])
        rows = VGroup()
        for k, y in (("naive", 1.4), ("ratio", 0.7), ("drift", 0.0)):
            dots = VGroup(*[Dot(ax.n2p(r["error"]) + UP * (y + 0.25), radius=0.06, color=FCOL[k], fill_opacity=0.75)
                            for r in T[k]])
            lab = tx(FNAME[k], 15, FCOL[k], bold=True).move_to(ax.n2p(-14) + UP * (y + 0.25) + LEFT * 0.2, aligned_edge=RIGHT)
            rows.add(VGroup(dots, lab))
        hd = tx("Every miss since 2015, one dot per quarter", 20, WHITE, bold=True).to_edge(UP, buff=0.6)
        src = source("the Works", size=12)
        beat(self,
             "<bookmark mark='a'/> And every miss since 2015, one dot per quarter. The filings alone scatter widely, with "
             "the pandemic's outliers far out on both sides. <bookmark mark='b'/> The data alone lean left: they keep "
             "forecasting too little after each acquisition. <bookmark mark='c'/> The two together bunch around zero. A "
             "forecaster is this picture, not any one dot.",
             base=[hd, src, ax, ticks], steps=[rows[0], rows[1], rows[2]])

    def read(self):
        S = R["run"]["scores"]
        lines = [(f"the filings alone: average miss {S['naive']['mae']:.1f}%", NAIVE),
                 (f"the data alone: {S['ratio']['mae']:.1f}%, and biased low by {abs(S['ratio']['bias']):.1f} points", DATA),
                 (f"both: {S['drift']['mae']:.1f}%, with no bias to speak of", BOTH)]
        lines_beat(self,
                   f"<bookmark mark='a'/> In numbers: the filings alone missed by {S['naive']['mae']:.1f} per cent on "
                   f"average. <bookmark mark='b'/> The data alone by {S['ratio']['mae']:.1f}, and they were biased: on "
                   f"average {abs(S['ratio']['bias']):.1f} points too low, because they never saw the acquisitions coming. "
                   f"<bookmark mark='c'/> Both together by {S['drift']['mae']:.1f}, with an average error of "
                   f"{S['drift']['bias']:+.1f}: unbiased. The rest of this part is about the people who make such forecasts "
                   "for a living, and what can go wrong.",
                   lines, "the Works")
