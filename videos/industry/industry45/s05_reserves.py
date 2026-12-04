from __future__ import annotations

from videos.industry.industry45.common import *  # noqa: F403


class Reserves(VoiceoverScene):
    def construct(self):
        card(self, 4, "Reserves: a forecast on the balance sheet", "How does an insurer know what it owes, before the bills arrive?",
             "Chapter four. Reserves: an insurer's biggest debt is a forecast of claims it has not yet paid.", lit=("make", "dollar"))
        self.slow()
        self.triangle()
        self.ladder()
        self.estimate()
        self.revisions()
        self.lesson()

    def slow(self):
        Rs = R["reserves"]
        paid = Rs["paid"][2021]
        items = [(f"end of {y}", v, CLAIM if y == 2021 else EXP, f"${v / 1000:.1f}bn") for y, v in paid.items()]
        bars = vbars(items, base_y=-2.0, height=3.4, width=1.2, gap=0.6, size=16, max_value=8000)
        bars.move_to([0, -0.4, 0])
        hd = tx("Progressive, direct car liability claims from accidents in 2021: paid so far", 21, WHITE, bold=True).to_edge(UP, buff=0.6)
        src = source("The Progressive Corporation, 2025 Annual Report: claims development by accident year", size=12)
        beat(self,
             "An insurer is paid first and pays later, sometimes much later. <bookmark mark='a'/> Take the accidents of 2021 "
             "involving Progressive's directly sold car policies, and the injury and damage claims against its drivers. By the "
             f"end of 2021 it had paid {paid[2021] / 1000:.1f} billion dollars for them. <bookmark mark='b'/> By the end of 2022, "
             f"{paid[2022] / 1000:.1f}. By 2025, {paid[2025] / 1000:.1f} billion, and still not quite finished. Injury claims are "
             "argued over, and some go to court.",
             base=[hd, src], steps=[bars[0], VGroup(*bars[1:])])

    def triangle(self):
        Rs = R["reserves"]
        rows = [["accident year", "yr 1", "yr 2", "yr 3", "yr 4", "yr 5"]]
        for ay in range(2021, 2026):
            v = [Rs["paid"][ay][y] for y in sorted(Rs["paid"][ay])]
            rows.append([str(ay)] + [f"{x / 1000:.1f}" for x in v] + ["?"] * (5 - len(v)))
        cols = [None] + [[STOCK] + [EXP] * 5] * 5
        t = table(rows, col_x=[-5.4, -3.0, -1.4, 0.2, 1.8, 3.4], top=1.9, row_h=0.72, size=18, colors=cols)
        marks = VGroup(*[SurroundingRectangle(t[i][j], color=STOCK, buff=0.1) for i in range(1, 6) for j in range(1, 6) if rows[i][j] == "?"])
        hd = tx("Paid so far, $ billion, by year of the accident and years since", 20, WHITE, bold=True).to_edge(UP, buff=0.5)
        src = source("The Progressive Corporation, 2025 Annual Report: Personal Lines - Vehicles - Direct - Liability", size=12)
        beat(self,
             "<bookmark mark='a'/> Stack every accident year the same way and you get a triangle: each row a year of accidents, "
             "each column a year of paying for them. <bookmark mark='b'/> The oldest row is nearly complete. "
             "<bookmark mark='c'/> The newest has only its first year. <bookmark mark='d'/> Everything below the diagonal, the "
             "question marks, is what the insurer still owes. It has to put a number on it.",
             base=[hd, src, t[0]], steps=[VGroup(t[1], t[2]), VGroup(t[3], t[4]), t[5], marks])

    def ladder(self):
        cl = R["reserves"]["chain"]
        f = cl["factors"]
        assert f[2] < 1.08 and f[3] < 1.08   # 'a few per cent after that'
        items = [(f"yr {j + 1} → {j + 2}", x, EXP, f"x{x:.2f}") for j, x in enumerate(f)]
        bars = vbars(items, base_y=-2.0, height=3.4, width=1.4, gap=0.8, size=17, max_value=2.0)
        bars.move_to([0, -0.4, 0])
        hd = tx("How much the paid total grows from one year to the next, on average", 21, WHITE, bold=True).to_edge(UP, buff=0.6)
        tag = estimate_tag("our calculation: the chain-ladder method on the paid triangle", size=12)
        beat(self,
             "<bookmark mark='a'/> The oldest method is to learn from the older rows. On average, what had been paid after one "
             f"year grew {f[0]:.2f} times by the end of the second, and by less each year after: about {100 * (f[1] - 1):.0f} "
             "per cent in the third, a few per cent after that. "
             "Multiply each younger row by the growth still to come, and you have a forecast of what it will finally cost. "
             "Actuaries call it the chain ladder.",
             base=[hd, tag], steps=[bars])

    def estimate(self):
        Rs = R["reserves"]
        cl = Rs["chain"]
        ays = list(range(2021, 2026))
        items = []
        for ay, ult, row in zip(ays, cl["ultimate"], [[Rs["paid"][a][y] for y in sorted(Rs["paid"][a])] for a in ays]):
            items.append((str(ay), ult / 1000, STOCK, f"{ult / 1000:.1f}"))
        bars = vbars(items, base_y=-2.0, height=3.4, width=1.2, gap=0.6, size=16, max_value=16)
        bars.move_to([-1.6, -0.4, 0])
        paid_now = VGroup()
        for a, bb, ult in zip(ays, bars, cl["ultimate"]):
            h = bb[0].height * Rs["paid"][a][2025] / ult
            paid_now.add(Rectangle(width=1.2, height=h, stroke_width=0, fill_color=EXP, fill_opacity=0.95).move_to(
                [bb[0].get_x(), bb[0].get_bottom()[1] + h / 2, 0]))
        key = VGroup(tx("paid by 2025", 15, EXP, bold=True), tx("still to pay (chain ladder)", 15, STOCK, bold=True)
                     ).arrange(DOWN, aligned_edge=LEFT, buff=0.12).move_to([4.6, 1.2, 0])
        c = VGroup(tx(f"${sum(cl['reserve']) / 1000:.1f}bn", 34, STOCK, bold=True), tx("the chain ladder's estimate still owed", 14, GREY_A),
                   tx(f"${Rs['reserve']:.1f}bn", 34, PREM, bold=True), tx("what Progressive holds for this line, all years", 14, GREY_A)
                   ).arrange(DOWN, aligned_edge=LEFT, buff=0.08).move_to([4.6, -1.0, 0])
        hd = tx("Each accident year's final cost, forecast, $ billion", 21, WHITE, bold=True).to_edge(UP, buff=0.6)
        src = source("The Progressive Corporation, 2025 Annual Report; our chain ladder", size=12)
        beat(self,
             "<bookmark mark='a'/> Now the forecast. The yellow is what each accident year should finally cost; the orange, "
             "what has been paid. <bookmark mark='b'/> The difference, the reserve, comes to about "
             f"{sum(cl['reserve']) / 1000:.1f} billion dollars by this crude method. Progressive's own liability for this line, "
             f"built claim by claim and with other methods, is {Rs['reserve']:.1f} billion. It is a debt the insurer cannot "
             "know exactly until the last claim is closed: an estimate.",
             base=[hd, src, key], steps=[VGroup(bars, paid_now), c])

    def revisions(self):
        Rs = R["reserves"]
        ser = {}
        cols = {2021: PREM, 2022: FLOAT, 2023: STOCK, 2024: CAT}
        for ay in (2021, 2022, 2023, 2024):
            v = Rs["inc"][ay]
            first = v[min(v)]
            ser[f"accident year {ay}"] = ({y: 100 * x / first for y, x in v.items()}, cols[ay])
        ch = line_chart(ser, x=(2021, 2025), y=(94, 106), xticks=[2021, 2022, 2023, 2024, 2025], yticks=[94, 97, 100, 103, 106],
                        xfmt=lambda v: f"{int(v)}", yfmt=lambda v: f"{v:.0f}", ylabel="estimated final cost, as estimated each year-end "
                        "(100 = the first estimate)", width=8.6, height=4.3, center=(-1.2, -0.45))
        src = source("The Progressive Corporation, 2025 Annual Report: incurred claims development by accident year", size=12)
        L, Lb = ch.lines, ch.labels
        ch_ = Rs["change"]
        assert round(ch_[2021]) == 2 and round(ch_[2022]) == 3 and round(-ch_[2023]) == 3 and 2.5 < -ch_[2024] < -ch_[2023]
        beat(self,
             "And every year the estimate is redone. <bookmark mark='a'/> Progressive's first estimate for the accidents of 2021 "
             "turned out about two per cent too low; <bookmark mark='b'/> for 2022, about three. "
             "<bookmark mark='c'/> For 2023 it turned out about three per cent too high; <bookmark mark='d'/> for 2024, "
             "nearly as much, so far. When estimates come down, the difference flows into profit; when they "
             "go up, it comes out. A few per cent of a large reserve can be a large slice of a year's profit.",
             base=[ch.frame, src], steps=[VGroup(L[k], Lb[k]) for k in ser])

    def lesson(self):
        lines = [("claims are paid over years; the reserve is what is still owed", EXP),
                 ("the triangle shows how claims from each year mature", STOCK),
                 ("the reserve is a forecast, redone every year", PREM),
                 ("its errors flow straight into profit", CLAIM)]
        g = VGroup(*[tx(t, 20, c, bold=True) for t, c in lines]).arrange(DOWN, aligned_edge=LEFT, buff=0.42).move_to([0, -0.1, 0])
        tag = estimate_tag("our reading", size=12)
        beat(self,
             "Four lines on reserves. <bookmark mark='a'/> Claims are paid over years, and the reserve is what is still owed. <bookmark mark='b'/> "
             "The triangle shows how each year's claims mature. <bookmark mark='c'/> The reserve is a forecast, redone every "
             "year. <bookmark mark='d'/> And its errors flow straight into profit.",
             base=[head("Reserves"), tag], steps=list(g))
