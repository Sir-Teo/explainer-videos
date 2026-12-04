from __future__ import annotations

from videos.industry.industry43.common import *  # noqa: F403


class Called(VoiceoverScene):
    def construct(self):
        card(self, 14, "Called it?", "What did the failed bank say rising rates would do to it, and what do we say about next year?",
             "Chapter fourteen. Called it? What Silicon Valley Bank told its investors rising rates would do to its income; and our "
             "call on the whole industry's profit.", lit=("change",))
        self.theirs()
        self.verdict()
        self.ours()
        self.path()
        self.watch()

    def theirs(self):
        C = R["called"]
        rows = [["as of", "its forecast if rates rose 2 points", "what happened"],
                ["31 December 2021", f"net interest income up {C['nii200_21']:.1f}%", f"the central bank's rate rose {C['rise22']:.1f} points in 2022"],
                ["31 December 2022", f"net interest income up {C['nii200']:.1f}%", "closed 10 March 2023"]]
        cols = [None, [GREY_A, PROFIT, STOCK], [GREY_A, PROFIT, LOSS]]
        t = table(rows, col_x=[-6.0, -2.6, 2.0], top=1.4, row_h=0.95, size=18, colors=cols)
        src = source("SVB Financial Group, Forms 10-K for 2021 and 2022 (12-month simulation of a sustained parallel shift); Federal Reserve "
                     "(effective federal funds rate, December to December, via FRED)", size=12)
        beat(self,
             "A listed bank tells its investors, every year, what a jump in interest rates would do to its income. "
             "<bookmark mark='a'/> At the end of 2021, Silicon Valley Bank said that if rates rose two points at once and stayed "
             f"there, its net interest income would rise by {C['nii200_21']:.1f} per cent. Rising rates, by its own model, were "
             f"good news. <bookmark mark='b'/> A year later, after the central bank's rate had risen by {C['rise22']:.1f} points, it "
             "still said a "
             f"further rise would add {C['nii200']:.1f} per cent. Ten weeks later it was gone.",
             base=[src, t[0]], steps=[t[1], t[2]])

    def verdict(self):
        g = VGroup(tx("Scored: right about the income, wrong about the bank", 22, WHITE, bold=True),
                   tx("the forecast measured a year's interest income, with deposits assumed to stay", 18, PROFIT),
                   tx("it did not measure the value of the bonds, or the chance the deposits would leave", 18, LOSS)
                   ).arrange(DOWN, aligned_edge=LEFT, buff=0.35).move_to([0, 0.3, 0])
        tag = estimate_tag("this series' scoring", size=12)
        beat(self,
             "<bookmark mark='a'/> How to score it? Our verdict: the forecast answered a narrow question correctly "
             "and the important one not at all. <bookmark mark='b'/> It measured a year of interest income, assuming the "
             "deposits would stay where they were. <bookmark mark='c'/> It did not measure what the bonds were worth if they "
             "had to be sold, or how likely the deposits were to leave. A bank's income is a flow; what kills a bank is a stock, "
             "and a stampede.",
             base=[tag], steps=[g[0], g[1], g[2]])

    def ours(self):
        C = R["called"]
        claim = VGroup(tx("Our call, 29 November 2026", 20, STOCK, bold=True),
                       tx(f"All FDIC-insured banks' net income for 2027 will be at least ${C['target']:.0f} billion.", 20, WHITE, bold=True),
                       tx(f"Probability: {100 * C['prob']:.0f}%", 21, STOCK, bold=True)).arrange(DOWN, aligned_edge=LEFT, buff=0.12).move_to([0, 1.7, 0])
        why = bullets([f"for: ${C['ytd26']:.0f}bn in the first three quarters of 2026, {100 * (C['ytd26'] / C['ytd25'] - 1):.0f}% more than a year before",
                       f"for: 2026 on course for about ${C['est26']:.0f}bn if the fourth quarter matches the third",
                       "against: credit losses are near their lows, and rise in any slowdown",
                       "against: a lower central-bank rate narrows the spread on deposits"], size=15).move_to([0, -0.9, 0])
        rule = tx("scored on the FDIC's Quarterly Banking Profile for the fourth quarter of 2027: full-year net income as reported", 15,
                  GREY_B).to_edge(DOWN, buff=0.7)
        tag = estimate_tag("this series' call, logged in explainer/industry/calls.py", size=12)
        beat(self,
             f"Now a forecast of our own, written down so it can be scored. <bookmark mark='a'/> American banks' combined profit for 2027 will be at least {C['target']:.0f} billion "
             f"dollars; we put the chance at {100 * C['prob']:.0f} per cent, a little better than a coin toss. "
             f"<bookmark mark='b'/> In its favour: they earned {C['ytd26']:.0f} billion in the first three quarters of this "
             f"year, {100 * (C['ytd26'] / C['ytd25'] - 1):.0f} per cent more than a year before. Against it: their credit losses "
             "are near the bottom of their range, and any slowdown raises them, and a lower central-bank rate narrows what they "
             "earn on deposits. <bookmark mark='c'/> The answer arrives early in 2028, with the FDIC's report on the last "
             "quarter of 2027.",
             base=[tag], steps=[claim, why, rule])

    def path(self):
        C = R["called"]
        ni = dict(R["roe"]["ni_year"])
        ser = {y: v for y, v in ni.items() if y >= 2015}
        ser[2026] = C["est26"]
        ch = line_chart({"net income, all insured banks": (ser, EQUITY)}, x=(2015, 2028), y=(0, 400), xticks=list(range(2015, 2029, 2)),
                        yticks=[0, 100, 200, 300, 400], xfmt=lambda v: f"{int(v)}", yfmt=lambda v: f"${v:.0f}bn",
                        ylabel="$bn a year (2026: three quarters reported and the fourth assumed equal to the third)", width=8.4, height=4.2,
                        center=(-1.0, -0.45))
        tgt = DashedLine(ch.ax.c2p(2015, C["target"]), ch.ax.c2p(2028, C["target"]), color=STOCK, stroke_width=2)
        tl = tx(f"our call for 2027: ${C['target']:.0f}bn", 15, STOCK, bold=True).next_to(ch.ax.c2p(2028, C["target"]), UP, buff=0.1).shift(LEFT * 1.4)
        src = source("FDIC Quarterly Banking Profile via FRED; this series' call", size=12)
        L, Lb = ch.lines, ch.labels
        beat(self,
             "<bookmark mark='a'/> Bank profits have about doubled in a decade, with one dip, in 2020, and are on course for "
             f"about {ser[2026]:.0f} billion dollars this year, if the last quarter matches the third. <bookmark mark='b'/> The "
             f"call needs only about {100 * (C['target'] / C['est26'] - 1):.0f} per cent more next year, a far smaller rise than "
             "this year's.",
             base=[ch.frame, src], steps=[VGroup(L["net income, all insured banks"], Lb["net income, all insured banks"]), VGroup(tgt, tl)])

    def watch(self):
        g = VGroup(tx("What to watch", 22, WHITE, bold=True),
                   tx("deposit costs: how fast banks cut what they pay as rates fall", 18, DEP),
                   tx("charge-offs on cards and commercial property", 18, LOSS),
                   tx("unrealized losses on bonds, in the notes to the accounts", 18, BOND)
                   ).arrange(DOWN, aligned_edge=LEFT, buff=0.34).move_to([0, 0.2, 0])
        tag = estimate_tag("this series' reading", size=12)
        beat(self,
             "Three things to watch. <bookmark mark='a'/> Deposit costs: how fast banks cut what they pay savers as the central "
             "bank cuts its rate. <bookmark mark='b'/> Charge-offs, above all on cards and on loans against office buildings. "
             "<bookmark mark='c'/> And the losses on bonds, which live in the notes to the accounts, until the day they do not.",
             base=[tag], steps=[g[:2], g[2], g[3]])
