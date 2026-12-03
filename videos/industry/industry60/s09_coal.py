from __future__ import annotations

from videos.industry.industry60.common import *  # noqa: F403


class Coal(VoiceoverScene):
    def construct(self):
        card(self, 7, "Coal", "What does decline do to an industry that is also a place?",
             "Chapter seven. Coal. An industry, its companies, its workers, and its towns.", lit=("make", "change"))
        self.production()
        self.why()
        self.jobs()
        self.peabody()
        self.now()
        self.lesson_()

    def production(self):
        C = R["coal"]
        ys = sorted(C["production"])
        ser = {"mined": ({float(y): C["production"][y] for y in ys}, COAL),
               "used in America": ({float(y): C["use"][y] for y in ys if y in C["use"]}, NEW)}
        ch = line_chart(ser, x=(ys[0], ys[-1]), y=(0, 1300), xticks=[1950, 1970, 1990, 2010, 2025], yticks=[0, 400, 800, 1200],
                        xfmt=lambda v: f"{int(v)}", yfmt=lambda v: f"{v:,.0f}", ylabel="US coal, million short tons a year",
                        width=8.2, height=4.2, center=(-1.0, -0.4), nudge={"used in America": -0.2})
        pk = C["peak"]
        m = marker(ch.ax, pk, C["production"][pk], f"{pk}: {C['production'][pk]:,.0f}", COAL, side=UP)
        pit = draw.coal_plant(1.2).move_to([5.6, -1.4, 0])
        src = source("EIA, Monthly Energy Review, Table 6.1 (coal production and consumption)", size=12)
        beat(self,
             f"<bookmark mark='a'/> America mined more coal almost every year from the 1960s to {pk}, when it dug "
             f"{C['production'][pk]:,.0f} million short tons, the American ton of two thousand pounds. "
             "<bookmark mark='b'/> By 2025 it mined less than half as much, and burned less still at home; the rest went "
             "abroad. Unlike a newspaper, a coal mine cannot follow its customers anywhere: it is where the coal is.",
             base=[ch.frame, src, pit], steps=[VGroup(ch.lines["mined"], ch.labels["mined"], ch.lines["used in America"],
                                                      ch.labels["used in America"]), m])

    def why(self):
        lines = [("cheap natural gas from shale took power stations' orders", NEW),
                 ("wind and solar took more, at no fuel cost", LIVE),
                 ("rules on air pollution raised the cost of old plants", OLD),
                 ("and old plants closed rather than pay to be refitted", DEAD)]
        lines_beat(self,
                   "<bookmark mark='a'/> Why? Part 13 told it from the power station's side. Cheap natural gas, from shale "
                   "rock, took power stations' orders after 2008. <bookmark mark='b'/> Wind and solar took more, with no fuel "
                   "to buy. <bookmark mark='c'/> Rules on air pollution raised the cost of keeping old coal plants running, "
                   "<bookmark mark='d'/> and many of them closed rather than pay. This is a different kind of decline from "
                   "film's. Coal did not stop working, and nothing better did the same job; its rivals simply got cheaper.",
                   lines, "Part 13 on electricity")

    def jobs(self):
        C = R["coal"]
        ys = sorted(C["jobs"])
        ser = {"coal-mining jobs": ({float(y): C["jobs"][y] for y in ys}, COAL)}
        ch = line_chart(ser, x=(ys[0], ys[-1]), y=(0, 200), xticks=[1985, 1995, 2005, 2015, 2025], yticks=[0, 50, 100, 150, 200],
                        xfmt=lambda v: f"{int(v)}", yfmt=lambda v: f"{v:.0f}k", ylabel="people employed in US coal mining, thousands",
                        width=8.2, height=4.2, center=(-1.0, -0.4))
        src = source("BLS, Current Employment Statistics (FRED CES1021210001), yearly averages", size=12)
        beat(self,
             f"<bookmark mark='a'/> The jobs went first and furthest. About {C['jobs'][ys[0]]:.0f} thousand people worked in "
             f"American coal mining in {ys[0]}. <bookmark mark='b'/> In October {C['jobs_last'][0][:4]}, "
             f"{C['jobs_last'][1]:.0f} thousand. For years the jobs fell while the tonnage grew: each miner was digging more, "
             "with bigger machines in bigger mines. Then both fell together.",
             base=[ch.frame, src], steps=[ch.lines["coal-mining jobs"], VGroup()])

    def peabody(self):
        C = R["coal"]
        rev = C["btu_rev"]
        items = [(str(y), rev[y], COAL if y < 2016 else OLD, bn(rev[y], 1)) for y in (2011, 2013, 2015, 2019, 2022, 2025) if y in rev]
        rows = hbars(items, max_value=10, x0=-0.2, top=1.8, row=0.62, length=5.6, size=17, bar_h=0.38)
        hd = tx("Peabody Energy, revenue, $bn", 21, WHITE, bold=True).to_edge(UP, buff=0.5)
        src = source("SEC company facts (Peabody's Forms 10-K); Form 8-K of 13 April 2016", size=12)
        beat(self,
             "<bookmark mark='a'/> Peabody, which called itself the world's largest private-sector coal company, sold about "
             f"{rev[2011]:.0f} billion dollars of coal in 2011, the year it bought Macarthur Coal in Australia. "
             "<bookmark mark='b'/> Five years later, on the thirteenth of April 2016, in a falling market, it filed for "
             "bankruptcy. It came out smaller, and in 2025 sold about half what it had sold in 2011. Like McClatchy, it had "
             "made a big purchase near the top.",
             base=[rows.axis, hd, src], steps=[VGroup(*rows[:3]), VGroup(*rows[3:])])

    def now(self):
        C = R["coal"]
        chg = 100 * (C["ytd"] / C["ytd_prev"] - 1)
        c = stat_cards([(f"{C['ytd']:.0f}m", f"short tons mined, January-October {C['ytd_year']}", COAL),
                        (f"{chg:+.1f}%", f"against the same months of {C['ytd_year'] - 1}", DEAD if chg < 0 else LIVE),
                        (f"{C['production'][2025]:.0f}m", "the whole of 2025", OLD)], y=0.6, size=36, span=12.4)
        src = source("EIA, Monthly Energy Review, Table 6.1 (monthly coal production)", size=12)
        beat(self,
             "<bookmark mark='a'/> And now? Since 2025 the federal government has set out to revive coal: an executive "
             "order in April 2025 to 'reinvigorate' the industry, another in February 2026 on the coal power fleet, and a "
             f"Defense Production Act determination on coal supply chains. In the first ten months of {C['ytd_year']} the mines dug "
             f"{C['ytd']:.0f} million short tons, <bookmark mark='b'/> {abs(chg):.1f} per cent {'less' if chg < 0 else 'more'} "
             f"than a year before. <bookmark mark='c'/> The whole of 2025 was {C['production'][2025]:.0f} million. Chapter ten "
             "makes a call on 2027.",
             base=[src], steps=list(c))

    def lesson_(self):
        C = R["coal"]
        lesson(self, "Coal",
               [(f"production: {C['production'][C['peak']]:,.0f}m short tons in {C['peak']}, {C['production'][2025]:.0f}m in 2025", COAL),
                ("a cost-curve decline: gas, wind and solar got cheaper", NEW),
                (f"jobs fell furthest: {C['jobs'][min(C['jobs'])]:.0f}k to {C['jobs_last'][1]:.0f}k", DEAD),
                ("the largest miner went bankrupt in the fall", OLD)],
               f"Coal, then. <bookmark mark='a'/> American production has fallen by more than half since {C['peak']}. "
               "<bookmark mark='b'/> It is a cost-curve decline: its rivals got cheaper. <bookmark mark='c'/> The jobs fell "
               "furthest. <bookmark mark='d'/> And the largest private miner went bankrupt five years after its last big "
               "purchase.")
