from __future__ import annotations

from videos.industry.industry57.common import *  # noqa: F403


class Intermission(VoiceoverScene):
    def construct(self):
        self.shares()
        self.dollars()
        self.three()

    def shares(self):
        I = R["imports"]
        ser = {"China": ({float(y): v for y, v in I["share"]["IMPCH"].items()}, CN),
               "Mexico": ({float(y): v for y, v in I["share"]["IMPMX"].items()}, MX),
               "Vietnam": ({float(y): v for y, v in I["share"]["IMP5520"].items()}, VN)}
        ch = line_chart(ser, x=(2015, I["last"]), y=(0, 25), xticks=list(range(2015, I["last"] + 1, 2)), yticks=[0, 5, 10, 15, 20, 25],
                        xfmt=lambda v: f"{int(v)}", yfmt=lambda v: f"{v:.0f}%", ylabel="share of America's goods imports",
                        width=8.2, height=4.2, center=(-1.2, -0.45))
        hd = tx("Intermission: where America buys", 22, WHITE, bold=True).to_edge(UP, buff=0.3)
        src = source("Census Bureau via FRED (IMPCH, IMPMX, IMP5520, BOPGIMP); this series' shares of calendar-year totals", size=12)
        beat(self,
             "An intermission, with the goods America buys from abroad. These are one country's figures, shaped by its own "
             "tariffs; buyers in Europe or Japan faced other rules. But America publishes its trade by country every month, and "
             f"the shift is plain. <bookmark mark='a'/> In 2017, {I['cn17']:.0f} per cent of the goods America imported came "
             f"from China. By {I['last']}, {I['cn_last']:.0f} per cent, after tariffs in 2018 and again in 2025. "
             "<bookmark mark='b'/> Mexico overtook China, <bookmark mark='c'/> and Vietnam's share more than doubled.",
             base=[ch.frame, hd, src], steps=[VGroup(ch.lines[n], ch.labels[n]) for n in ser])

    def dollars(self):
        I = R["imports"]
        items = [(str(y), v, CN, bn(v)) for y, v in I["cn_bn"].items() if y >= 2017]
        rows = hbars(items, max_value=600, x0=-0.6, top=2.0, row=0.48, length=6.0, size=16, bar_h=0.3)
        hd = tx("America's goods imports from China, US$ billion", 21, WHITE, bold=True).to_edge(UP, buff=0.4)
        src = source("Census Bureau via FRED (IMPCH), sums of monthly figures", size=12)
        tag = estimate_tag("whether goods were rerouted through third countries: this series' question, not measured here", size=12)
        beat(self,
             f"<bookmark mark='a'/> In dollars, imports from China were about {I['cn_bn'][2018]:.0f} billion in 2018, and "
             f"{I['cn_bn'][I['last']]:.0f} billion in {I['last']}. Some of what left China moved to Mexico and Vietnam, and "
             "some of it may still contain Chinese parts: a chain can move its last stage and keep its first, and "
             "trade figures by country cannot show what is inside the goods.",
             base=[rows.axis, hd, src, tag], steps=[rows])

    def three(self):
        I = R["imports"]
        B, L = I["bn"], I["last"]
        rows = [["", "2017", str(L), "change"]]
        cols = {"China": CN, "Mexico": MX, "Vietnam": VN}
        for c in ("China", "Mexico", "Vietnam"):
            rows.append([c, bn(B[c][2017]), bn(B[c][L]), f"{B[c][L] / B[c][2017]:.1f}x"])
        t = ctable(rows, col_x=[-4.2, -1.6, 0.8, 3.2], top=1.4, row_h=0.8, size=22, colors=[WHITE, GREY_A, WHITE, STOCK])
        for i, c in enumerate(("China", "Mexico", "Vietnam"), start=1):
            t[i][0].set_color(cols[c])
        hd = tx("America's goods imports, US$ billion", 21, WHITE, bold=True).to_edge(UP, buff=0.5)
        src = source("Census Bureau via FRED (IMPCH, IMPMX, IMP5520), sums of monthly figures", size=12)
        beat(self,
             f"<bookmark mark='a'/> Side by side, from 2017 to {L}: imports from China fell by about "
             f"{100 * (1 - B['China'][L] / B['China'][2017]):.0f} per cent. <bookmark mark='b'/> Imports from Mexico rose by "
             f"about {100 * (B['Mexico'][L] / B['Mexico'][2017] - 1):.0f} per cent, <bookmark mark='c'/> and imports from "
             f"Vietnam grew {B['Vietnam'][L] / B['Vietnam'][2017]:.1f}-fold. Buyers spread their orders across countries, the "
             "cheapest kind of spare a buyer can hold. Whether that spare protects them depends on where Mexico's and "
             "Vietnam's factories buy their own parts, which is the question of the next three chapters.",
             base=[t[0], hd, src], steps=[t[1], t[2], t[3]])
