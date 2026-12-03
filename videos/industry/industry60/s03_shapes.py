from __future__ import annotations

from videos.industry.industry60.common import *  # noqa: F403


class Shapes(VoiceoverScene):
    def construct(self):
        card(self, 2, "The shapes of decline", "Do industries die the same way?",
             "Chapter two. The shapes of decline. Some industries erode for fifty years; some fall off a cliff.",
             lit=("change",))
        self.four()
        self.erosion()
        self.cliff()
        self.squeeze()
        self.policy()
        self.revival()
        self.lesson_()

    def four(self):
        S = R["shapes"]
        cols = {"cigarettes": TOB, "newspaper advertising": PAPER, "department stores": CORE, "coal": COAL}
        ser = {k: ({float(y): v for y, v in S[k]["rel"].items() if y >= 1970}, cols[k]) for k in cols}
        ch = line_chart(ser, x=(1970, 2025), y=(0, 110), xticks=[1970, 1980, 1990, 2000, 2010, 2020], yticks=[0, 25, 50, 75, 100],
                        xfmt=lambda v: f"{int(v)}", yfmt=lambda v: f"{v:.0f}", ylabel="each against its own peak (= 100)",
                        width=8.2, height=4.4, center=(-1.2, -0.35),
                        nudge={"newspaper advertising": -0.12, "department stores": 0.12, "coal": 0.2, "cigarettes": -0.25})
        src = source("Federal Reserve G.17 (tobacco output); Pew (newspaper advertising); Census Bureau (department store "
                     "sales); EIA (coal); money deflated by the CPI", size=12)
        beat(self,
             "<bookmark mark='a'/> Four declines on one chart, each drawn against its own best year, so that industries of "
             "very different sizes can be compared. America's output of cigarettes and other tobacco, which peaked in the 1970s. "
             "<bookmark mark='b'/> Newspaper advertising, measured in today's dollars. <bookmark mark='c'/> Department store "
             "sales. <bookmark mark='d'/> And the coal America mines. The same end, four different shapes, and the shape "
             "decides how much time a business has, and what it can do with it.",
             base=[ch.frame, src], steps=[VGroup(ch.lines[k], ch.labels[k]) for k in cols])

    def erosion(self):
        S = R["shapes"]["cigarettes"]
        T = R["tobacco"]
        c = stat_cards([(f"{S['peak']}", "the peak of America's cigarette output", TOB),
                        (f"-{S['fall']:.0f}%", f"output since, to {S['last']}", DEAD),
                        (f"{100 * (1 - (T[S['last']] / T[S['last'] - 10]) ** 0.1):.1f}%", "the average yearly fall, last ten years", OLD)],
                       y=0.6, size=36, span=12.4)
        src = source("Federal Reserve, industrial production: tobacco manufacturing (FRED IPG3122S); this series' arithmetic", size=12)
        beat(self,
             "<bookmark mark='a'/> The first shape is slow erosion. America's tobacco output has been falling for half a "
             f"century, since {S['peak']}. <bookmark mark='b'/> It is about two-thirds lower now. <bookmark mark='c'/> But it "
             "took decades, not years, and its customers find it hard to stop. A decline like that can be planned around: "
             "prices raised year after year, as Altria did, and capacity cut as the volumes fall.",
             base=[src], steps=list(c))

    def cliff(self):
        F = R["film"]
        N = R["newspapers"]
        c = stat_cards([(bn(F["sales"][2005], 1), "Kodak's sales, 2005", NEW),
                        (bn(F["sales"][2011], 1), "2011, the year before its bankruptcy", DEAD),
                        (f"-{100 * (1 - N['ads'][2010] / N['ads'][2005]):.0f}%", "newspaper advertising, 2005 to 2010", DEAD)],
                       y=0.6, size=36, span=12.4)
        src = source("Eastman Kodak, Forms 10-K for 2005 and 2011; Pew Research Center", size=12)
        beat(self,
             "<bookmark mark='a'/> The second shape is a cliff: a substitute that is simply better arrives, and the old "
             f"product goes within a few years. Kodak sold {F['sales'][2005]:.0f} billion dollars of goods in 2005. "
             "<bookmark mark='b'/> Six years later, less than half as much. <bookmark mark='c'/> Newspaper advertising lost "
             "almost half its money in the five years after 2005. In a cliff nothing a manager does changes the slope; what "
             "a manager can change is what is left at the bottom, and who owns it.",
             base=[src], steps=list(c))

    def squeeze(self):
        St = R["stores"]
        y0, y1 = St["dept_peak"], St["dept_last"]
        items = [(f"department stores, {y0}", St["dept"][y0], CORE, bn(St["dept"][y0], 0)),
                 (f"department stores, {y1}", St["dept"][y1], DEAD, bn(St["dept"][y1], 0)),
                 (f"nonstore retailers, {y0}", St["nonstore"][y0], OLD, bn(St["nonstore"][y0], 0)),
                 (f"nonstore retailers, {y1}", St["nonstore"][y1], LIVE, bn(St["nonstore"][y1], 0))]
        rows = hbars(items, max_value=1400, x0=0.4, top=1.6, row=0.85, length=5.2, size=18, bar_h=0.5)
        hd = tx("American retail sales a year, $bn of 2025", 21, WHITE, bold=True).to_edge(UP, buff=0.6)
        src = source("Census Bureau, monthly retail trade (FRED RSDSELD, RSNSR), deflated by the CPI; this series' sums", size=12)
        beat(self,
             "<bookmark mark='a'/> The third is a squeeze from the sides. In today's money, department stores sold about "
             f"{St['dept'][y0]:.0f} billion dollars of goods in {y0}, and less than a third as much a quarter of a century "
             "later. <bookmark mark='b'/> Over the same years sellers without shops, online and by catalogue, grew about "
             "fivefold. Shoppers who wanted the lowest price had discounters; those who wanted choice had specialist shops "
             "and, more and more, websites. The store in the middle had less to offer either.",
             base=[rows.axis, hd, src], steps=[VGroup(rows[0], rows[1]), VGroup(rows[2], rows[3])])

    def policy(self):
        c = stat_cards([(f"{get('uk60.share12'):.0f}%", "coal's share of UK electricity, 2012", COAL),
                        ("0%", "after Ratcliffe-on-Soar closed, October 2024", DEAD),
                        (f"{int(get('uk60.date'))}", "the date set in 2021, a year early", OLD)], y=0.6, size=36, span=12.4)
        src = source("UK government press releases of 30 June 2021 and 14 November 2024", size=12)
        beat(self,
             "<bookmark mark='a'/> The fourth is a death by policy. In 2012 coal made about "
             f"{get('uk60.share12'):.0f} per cent of Britain's electricity. <bookmark mark='b'/> In October 2024 the last "
             "coal power station, Ratcliffe-on-Soar, closed after fifty years, <bookmark mark='c'/> on a date the government "
             "had set three years before. A market can shrink because buyers leave, or because the state decides it should.",
             base=[src], steps=list(c))

    def revival(self):
        v = draw.vinyl(1.1).move_to([-4.2, 0.4, 0])
        c = stat_cards([(bn(get("riaa60.vinyl"), 2), "American vinyl sales at wholesale, 2025", NEW),
                        ("19", "years of growth in a row", LIVE)], y=0.4, size=40, span=7.0)
        c.shift(RIGHT * 1.6)
        src = source("RIAA, year-end 2025 revenue report (the record industry's trade body)", size=12)
        beat(self,
             "<bookmark mark='a'/> And a fifth shape, rarer: the revival. Vinyl records were overtaken long ago by other ways "
             f"of selling music. <bookmark mark='b'/> In 2025 Americans' vinyl records sold {get('riaa60.vinyl'):.2f} billion "
             "dollars' worth at wholesale, the nineteenth year of growth in a row. Streaming is cheaper and easier, so a "
             "record is bought for something else: an object to own, a hobby, a ritual. A product can outlive its function "
             "by becoming one of those.",
             base=[src], steps=[v, c])

    def lesson_(self):
        lesson(self, "The shapes of decline",
               [("slow erosion: a few per cent a year, plannable (cigarettes)", TOB),
                ("a cliff: a better substitute, a few years (film, newspaper advertising)", DEAD),
                ("a squeeze: rivals below and beside take the middle (department stores)", CORE),
                ("policy: the state sets the date (Britain's coal power)", COAL)],
               "Four shapes, then. <bookmark mark='a'/> Decline comes as slow erosion, which a business can plan around, "
               "<bookmark mark='b'/> as a cliff, when something better arrives, <bookmark mark='c'/> as a squeeze from cheaper "
               "and more specialized rivals, <bookmark mark='d'/> or by policy. And now and then a dead product comes back as "
               "something else.")
