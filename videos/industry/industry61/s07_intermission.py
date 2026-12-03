from __future__ import annotations

from videos.industry.industry61.common import *  # noqa: F403


class Intermission(VoiceoverScene):
    def construct(self):
        self.table_()
        self.read()
        self.coils()

    def table_(self):
        T = R["table"]
        rows = [["country"] + [str(y) for y in T["years"]] + ["change"]]
        for k, vals in T["rows"].items():
            rows.append([NAME[k]] + [f"{v:,.0f}" for v in vals] + [f"x{vals[-1] / vals[0]:.1f}"])
        t = ctable(rows, col_x=[-6.0, -3.2, -1.6, 0.0, 1.6, 3.2, 4.9], top=2.0, row_h=0.62, size=17,
                   colors=[WHITE, GREY_A, GREY_A, GREY_A, GREY_A, NEW, LIVE])
        for i, k in enumerate(T["rows"], start=1):
            t[i][0].set_color(COL[k])
        hd = tx("Intermission: crude steel by country, million tonnes", 21, WHITE, bold=True).to_edge(UP, buff=0.4)
        src = source("World Steel Association, Steel Statistical Yearbooks 2002, 2011, 2020; World Steel in Figures 2026", size=12)
        S = T["rows"]
        beat(self,
             "An intermission, with the whole race in one table. <bookmark mark='a'/> Crude steel by country, at five "
             "moments from 1992 to 2025. <bookmark mark='b'/> America, Germany and Japan end about where they began, or "
             f"lower. Korea more than doubled. India grew {S['india'][-1] / S['india'][0]:.0f}-fold and China "
             f"{S['china'][-1] / S['china'][0]:.0f}-fold.",
             base=[hd, src, t[0]], steps=[VGroup(*t[1:4]), VGroup(*t[4:])])

    def read(self):
        H = R["hook"]
        lines = [("three rich countries: flat or shrinking", OLD),
                 ("Korea: built by its state, now levelling off", KR),
                 (f"China: {H['share25']:.0f}% of the world's steel in 2025", CN),
                 ("India: the fastest grower now", IN)]
        lines_beat(self,
                   "<bookmark mark='a'/> Read it as a map of the rule books. The three rich countries are flat or shrinking. "
                   "<bookmark mark='b'/> Korea, built by its state, has levelled off. <bookmark mark='c'/> China, with the "
                   f"cheapest money and the most eager local governments, makes {H['share25']:.0f} per cent of the world's "
                   "steel. <bookmark mark='d'/> And India, the last to free its industry, is the fastest grower now.",
                   lines, "this series' reading of the table")

    def coils(self):
        T = R["table"]
        ks = ("china", "india", "japan", "us", "korea", "germany")
        last = {k: T["rows"][k][-1] for k in ks}
        g = VGroup()
        for k in ks:
            r = 1.3 * (last[k] / last["china"]) ** 0.5
            c = draw.coil(r, color=COL[k])
            lab = VGroup(tx(NAME[k], 14, WHITE), tx(f"{last[k]:.0f}m", 14, COL[k])).arrange(DOWN, buff=0.06).next_to(c, DOWN, buff=0.15)
            g.add(VGroup(c, lab))
        g.arrange(RIGHT, buff=0.45, aligned_edge=DOWN).move_to([0, 0.0, 0])
        fit(g, 12.6)
        tag = estimate_tag("coils drawn with area in proportion to 2025 output", size=12)
        beat(self,
             "<bookmark mark='a'/> Drawn as coils, with area in proportion to what each made in 2025: China's coil is "
             "larger than all the others together. The rest of this part asks how China and India got here, and whether "
             "the states that tried to build steel industries were right to.",
             base=[tag], steps=[g])
