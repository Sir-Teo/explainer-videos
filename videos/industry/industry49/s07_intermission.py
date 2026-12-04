from __future__ import annotations

from videos.industry.industry49.common import *  # noqa: F403


class Intermission(VoiceoverScene):
    def construct(self):
        self.yields()
        self.spread()
        self.now()

    def yields(self):
        T = R["traffic"]
        ser = {"Baa": (T["baa"], RATE), "Aaa": (T["aaa"], IN)}
        ch = line_chart(ser, x=(1919, 2027), y=(0, 18), xticks=[1920, 1940, 1960, 1980, 2000, 2020], yticks=[0, 3, 6, 9, 12, 15, 18],
                        xfmt=lambda v: f"{int(v)}", yfmt=lambda v: f"{v:.0f}%", ylabel="yield on seasoned corporate bonds, monthly",
                        width=8.8, height=4.2, center=(-0.9, -0.45), lw=2.0, nudge={"Baa": 0.2, "Aaa": -0.2})
        L, Lb = ch.lines, ch.labels
        hd = tx("Intermission: a century of Moody's yields", 22, WHITE, bold=True).to_edge(UP, buff=0.3)
        src = source("Moody's seasoned Aaa and Baa corporate bond yields, via FRED", size=12)
        beat(self,
             "An intermission, with a series that has run since 1919: the yields on long-term corporate bonds that Moody's rates "
             "Aaa and Baa, the top grade and the lowest grade that still counts as investment grade. <bookmark mark='a'/> The Baa "
             "bonds always pay more. <bookmark mark='b'/> The Aaa bonds pay less, because lenders believe the grade. Both rose to "
             "the early nineteen-eighties and fell for forty years after.",
             base=[ch.frame, hd, src], steps=[VGroup(L["Baa"], Lb["Baa"]), VGroup(L["Aaa"], Lb["Aaa"])])

    def spread(self):
        T = R["traffic"]
        ser = {"Baa minus Aaa": (T["spread"], STOCK)}
        ch = line_chart(ser, x=(1919, 2027), y=(0, 6), xticks=[1920, 1940, 1960, 1980, 2000, 2020], yticks=[0, 1, 2, 3, 4, 5, 6],
                        xfmt=lambda v: f"{int(v)}", yfmt=lambda v: f"{v:.0f} pts", ylabel="the extra yield for the lower grade",
                        width=8.8, height=4.2, center=(-0.9, -0.45), lw=2.0)
        L, Lb = ch.lines, ch.labels
        m1 = marker(ch.ax, T["peak"], T["peak_v"], f"{T['peak_v']:.1f} points in {int(T['peak'])}", OUT, side=RIGHT)
        m2 = marker(ch.ax, T["peak08"], T["peak08_v"], f"{T['peak08_v']:.1f} in {int(T['peak08'])}", OUT, side=UP)
        src = source("Moody's seasoned Aaa and Baa corporate bond yields, via FRED; this series' difference", size=12)
        beat(self,
             "<bookmark mark='a'/> The gap between them is the price of one rating step, and it moves with fear. <bookmark mark='b'/> "
             f"It peaked at {T['peak_v']:.1f} percentage points in {int(T['peak'])}, in the depths of the Depression, "
             f"<bookmark mark='c'/> and at {T['peak08_v']:.1f} in {int(T['peak08'])}, after the financial crisis this part returns "
             "to in Called it.",
             base=[ch.frame, src], steps=[VGroup(L["Baa minus Aaa"], Lb["Baa minus Aaa"]), m1, m2])

    def now(self):
        T = R["traffic"]
        c = stat_cards([(f"{T['aaa_last']:.2f}%", "Aaa yield, latest month", IN), (f"{T['baa_last']:.2f}%", "Baa yield", RATE),
                        (f"{T['last_v']:.2f} pts", "the gap: among the narrowest in the series", STOCK)], y=0.4, size=40, span=12.4)
        src = source("Moody's seasoned Aaa and Baa corporate bond yields, via FRED", size=12)
        lo = sorted(T["spread"].values())
        rank = 100 * sum(1 for v in lo if v < T["last_v"]) / len(lo)
        beat(self,
             f"<bookmark mark='a'/> In the latest month, Aaa bonds yielded about {T['aaa_last']:.1f} per cent <bookmark mark='b'/> "
             "and Baa bonds a little more. <bookmark mark='c'/> The gap, under half a point, was narrower than in "
             f"{100 - rank:.0f} per cent of the months since 1919. Lenders are calm. The last time the grades were tested hard, the "
             f"gap was about {T['peak08_v'] / T['last_v']:.0f} times as wide.",
             base=[src], steps=list(c))
