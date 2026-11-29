from __future__ import annotations

from videos.industry.industry45.common import *  # noqa: F403


class Pool(VoiceoverScene):
    def construct(self):
        card(self, 2, "Pooling: why insurance works", "Why can an insurer promise what no single person could?",
             "Chapter two. Pooling: why a promise that would ruin one person is safe for an insurer.", lit=("unit", "make"))
        self.one()
        self.many()
        self.curve()
        self.shared()
        self.insurable()
        self.lesson()

    def one(self):
        P = R["pool"]
        cars = VGroup(*[draw.car(0.9, color=(CLAIM if k == 7 else PREM)) for k in range(20)]).arrange_in_grid(rows=2, cols=10, buff=0.25)
        cars.move_to([0, 0.9, 0])
        c = stat_cards([(f"{100 * P['p']:.0f}%", "chance a driver has a claim this year", PREM),
                        (f"${P['sev']:,.0f}", "the average claim", CLAIM),
                        (f"${P['p'] * P['sev']:,.0f}", "the expected cost: chance times size", STOCK)], y=-1.5, size=36, span=12)
        tag = estimate_tag("the Works: an illustration", size=12)
        beat(self,
             f"<bookmark mark='a'/> Take one driver. In a year, there is about a {100 * P['p']:.0f} per cent chance of a claim. "
             f"<bookmark mark='b'/> When there is one, it averages {P['sev']:,.0f} dollars, though it can be far more. "
             f"<bookmark mark='c'/> So the expected cost is {P['p'] * P['sev']:,.0f} dollars a year. But no driver pays the "
             f"expected cost: most pay nothing, and one in twenty pays thousands.",
             base=[tag], steps=list(c[:1]) + [VGroup(cars, c[1]), c[2]])

    def many(self):
        P = R["pool"]
        rows = [["drivers in the pool", "average claim per driver", "typical swing, either way"]]
        for n in (1, 100, 10_000, 1_000_000):
            v = P["by_n"][n]
            rows.append([f"{n:,}", f"${v['mean']:,.0f}", f"±${v['sd']:,.0f}  ({100 * v['cv']:.0f}%)" if v["cv"] >= 0.1 else
                         f"±${v['sd']:,.0f}  ({100 * v['cv']:.1f}%)"])
        cols = [None] + [[WHITE, STOCK, (CLAIM if i < 2 else FLOAT)] for i in range(4)]
        t = table(rows, col_x=[-5.6, -1.4, 2.6], top=1.8, row_h=0.8, size=19, colors=cols)
        tag = estimate_tag("the Works: independent drivers, claims with a coefficient of variation of one", size=12)
        beat(self,
             "Now put drivers together and share the claims. <bookmark mark='a'/> One driver's cost swings by about six times "
             "its average. <bookmark mark='b'/> A hundred drivers' average cost swings by about sixty per cent. "
             "<bookmark mark='c'/> Ten thousand, about six per cent. <bookmark mark='d'/> A million, less than one per cent. The "
             "average is the same throughout; the uncertainty shrinks with the square root of the number of drivers. That is the "
             "law of large numbers, and it is the whole trick of insurance.",
             base=[tag, t[0]], steps=[t[1], t[2], t[3], t[4]])

    def curve(self):
        P = R["pool"]
        import math
        ser = {"swing of the average, independent drivers": ({math.log10(n): 100 * v["cv"] for n, v in P["by_n"].items()}, FLOAT)}
        ch = line_chart(ser, x=(0, 6), y=(0, 200), xticks=[0, 1, 2, 3, 4, 5, 6], yticks=[0, 50, 100, 150, 200],
                        xfmt=lambda v: f"{10 ** v:,.0f}", yfmt=lambda v: f"{v:.0f}%",
                        ylabel="typical swing of the average claim, as a share of it, by drivers in the pool (log scale)",
                        width=8.6, height=4.3, center=(-1.2, -0.45))
        tag = estimate_tag("the Works", size=12)
        L, Lb = ch.lines, ch.labels
        beat(self,
             "<bookmark mark='a'/> On a picture: each tenfold increase in the pool cuts the swing by about two-thirds. In this "
             "series' reading, a big insurer's claims next year are, for most lines, about as predictable as its rent.",
             base=[ch.frame, tag], steps=[VGroup(L["swing of the average, independent drivers"], Lb["swing of the average, independent drivers"])])

    def shared(self):
        P = R["pool"]
        import math
        ser = {"independent drivers": ({math.log10(n): 100 * v["cv"] for n, v in P["by_n"].items() if n >= 100}, FLOAT),
               "with a shared catastrophe": ({math.log10(n): 100 * v["cv"] for n, v in P["shared"].items() if n >= 100}, CAT)}
        ch = line_chart(ser, x=(2, 6), y=(0, 70), xticks=[2, 3, 4, 5, 6], yticks=[0, 10, 20, 40, 60],
                        xfmt=lambda v: f"{10 ** v:,.0f}", yfmt=lambda v: f"{v:.0f}%",
                        ylabel="typical swing of the average claim, by drivers in the pool (log scale)", width=8.6, height=4.3,
                        center=(-1.2, -0.45))
        floor = DashedLine(ch.ax.c2p(2, 10), ch.ax.c2p(6, 10), color=CAT, stroke_width=1.5)
        st = draw.storm(1.3).move_to(ch.ax.c2p(5.2, 45))
        tag = estimate_tag("the Works: a shared loss with a standard deviation of 10% of the expected cost", size=12)
        L, Lb = ch.lines, ch.labels
        beat(self,
             "<bookmark mark='a'/> But the trick needs the risks to be independent. <bookmark mark='b'/> Add a loss that hits "
             "everyone at once, a hailstorm, a hurricane, a sudden jump in what repairs cost, and the swing stops falling. "
             "However big the pool, it never goes below the shared part: here, ten per cent. That part cannot be pooled away; it "
             "must be carried by capital, or passed on to someone else.",
             base=[ch.frame, tag], steps=[VGroup(L["independent drivers"], Lb["independent drivers"]),
                                          VGroup(L["with a shared catastrophe"], Lb["with a shared catastrophe"], floor, st)])

    def insurable(self):
        left = VGroup(tx("insurable", 22, FLOAT, bold=True), tx("many similar, independent risks", 16, WHITE),
                      tx("losses that are accidental and measurable", 16, WHITE), tx("each loss small next to the pool", 16, WHITE)
                      ).arrange(DOWN, aligned_edge=LEFT, buff=0.22).move_to([-3.3, 0.2, 0])
        right = VGroup(tx("hard to insure", 22, CLAIM, bold=True), tx("losses that strike everyone at once", 16, WHITE),
                       tx("losses the insured can cause or foresee", 16, WHITE), tx("losses too big for any pool's capital", 16, WHITE)
                       ).arrange(DOWN, aligned_edge=LEFT, buff=0.22).move_to([3.3, 0.2, 0])
        um = draw.umbrella(1.4, color=FLOAT).next_to(left, UP, buff=0.3)
        st = draw.storm(1.3).next_to(right, UP, buff=0.3)
        tag = estimate_tag("this series' reading", size=12)
        beat(self,
             "<bookmark mark='a'/> So some risks pool well: many similar drivers, houses or lives, independent of each other, "
             "with accidental losses that can be measured, each small next to the pool. <bookmark mark='b'/> Others do not: "
             "floods and wars that strike everyone at once, losses the customer can cause or see coming, and losses too large for "
             "any insurer's capital. Those are where governments, reinsurers and markets for catastrophe bonds come in.",
             base=[tag], steps=[VGroup(left, um), VGroup(right, st)])

    def lesson(self):
        lines = [("one person's risk is wild; a million people's average is tame", FLOAT),
                 ("the swing falls with the square root of the pool", PREM),
                 ("except for losses that strike everyone at once", CAT),
                 ("those must be carried by capital or passed on", STOCK)]
        g = VGroup(*[tx(t, 20, c, bold=True) for t, c in lines]).arrange(DOWN, aligned_edge=LEFT, buff=0.42).move_to([0, -0.1, 0])
        tag = estimate_tag("this series' reading", size=12)
        beat(self,
             "So: <bookmark mark='a'/> one person's risk is wild; a million people's average is tame. <bookmark mark='b'/> The "
             "swing falls with the square root of the pool. <bookmark mark='c'/> Except for losses that strike everyone at once. "
             "<bookmark mark='d'/> Those must be carried by capital, or passed on.",
             base=[head("Pooling"), tag], steps=list(g))
