from __future__ import annotations

from videos.industry.industry62.common import *  # noqa: F403


class Scoring(VoiceoverScene):
    def construct(self):
        card(self, 8, "How forecasts are scored", "How do you know whether a forecaster is any good?",
             "Chapter eight. How forecasts are scored. How do you know whether a forecaster is any good?", lit=("change",))
        self.three()
        self.ranges()
        self.horizon()
        self.ours()
        self.brier()
        self.lesson_()

    def three(self):
        S = R["run"]["scores"]["drift"]
        rows = VGroup()
        for name, what, val, col in (("size", "how far off, on average", f"{S['mae']:.1f}%", NEW),
                                     ("bias", "too high or too low, on average", f"{S['bias']:+.1f}%", CORE),
                                     ("calibration", "do the ranges hold as often as they claim?", "next", LIVE)):
            box = RoundedRectangle(corner_radius=0.1, width=11.6, height=1.0, stroke_color=col, stroke_width=2.5,
                                   fill_color="#1A2130", fill_opacity=1)
            t = VGroup(tx(name, 22, col, bold=True), tx(what, 17, WHITE)).arrange(RIGHT, buff=0.5)
            t.move_to(box.get_left() + RIGHT * 0.4, aligned_edge=LEFT)
            v = tx(val, 24, col, bold=True).move_to(box.get_right() + LEFT * 0.9)
            rows.add(VGroup(box, t, v))
        rows.arrange(DOWN, buff=0.35).move_to([0, -0.1, 0])
        tag = estimate_tag("the Works: chapter one's forecaster, the data and the filings", size=12)
        beat(self,
             "<bookmark mark='a'/> A forecaster is scored on three things. The size of the misses: chapter one's best "
             f"forecaster missed by {S['mae']:.1f} per cent on average. <bookmark mark='b'/> Their direction: a forecaster "
             f"who is always too high is biased, even if the misses are small. This one's average error was "
             f"{S['bias']:+.1f} per cent: unbiased. <bookmark mark='c'/> And calibration: whether the ranges a forecaster "
             "gives hold as often as they claim. That one is the hardest, and the most honest.",
             base=[tag], steps=list(rows))

    def ranges(self):
        Sc = R["scoring"]
        lo, hi = Sc["band"]
        ax = NumberLine(x_range=[-6, 6, 1], length=10.0, include_numbers=False, color=GREY_B).move_to([0, -0.6, 0])
        ticks = VGroup(*[tx(f"{v:+d}%", 14, GREY_B).next_to(ax.n2p(v), DOWN, buff=0.15) for v in (-6, -4, -2, 0, 2, 4, 6)])
        band = Rectangle(width=ax.n2p(hi)[0] - ax.n2p(lo)[0], height=0.6, stroke_width=0, fill_color=BOTH, fill_opacity=0.35)
        band.move_to([(ax.n2p(hi)[0] + ax.n2p(lo)[0]) / 2, ax.n2p(0)[1] + 0.45, 0])
        dots = VGroup(*[Dot(ax.n2p(max(-6, min(6, r["error"]))) + UP * 0.45, radius=0.07, color=WHITE, fill_opacity=0.7)
                        for r in R["run"]["tests"]["drift"]])
        lab = tx(f"80% of past misses: {lo:+.1f}% to {hi:+.1f}%", 18, BOTH, bold=True).next_to(band, UP, buff=0.35)
        c = tx(f"held in only {100 * Sc['coverage']:.0f}% of later quarters, where 80% was claimed", 19, DEAD, bold=True).move_to([0, 2.3, 0])
        tag = estimate_tag("the Works: ranges from the 20 quarters before each one", size=12)
        beat(self,
             "<bookmark mark='a'/> A range comes from the forecaster's own past misses. Eight in ten of this one's misses "
             f"fell between {lo:+.1f} and {hi:+.1f} per cent, so that is its eighty per cent range. <bookmark mark='b'/> But "
             "test it honestly, building each quarter's range only from the twenty quarters before it, and the range held "
             f"in only {100 * Sc['coverage']:.0f} per cent of the quarters that followed, not eighty. The past was calmer "
             "than the future turned out to be. Most forecasters' ranges are too narrow, including this series'; the fix is "
             "to widen them, and to keep scoring.",
             base=[tag, ax, ticks], steps=[VGroup(dots, band, lab), c])

    def horizon(self):
        U = R["run"]
        S = U["scores"]["drift"]
        items = [("with the quarter's own data", S["rmse"], BOTH, f"{S['rmse']:.1f}%"),
                 ("a quarter ahead, before any of its months", U["sd2"], DEAD, f"{U['sd2']:.1f}%")]
        rows = hbars(items, max_value=5.0, x0=0.4, top=1.0, row=0.9, length=5.2, size=18, bar_h=0.55)
        hd = tx("Typical miss (root mean square), The Home Depot's quarters since 2015", 20, WHITE, bold=True).to_edge(UP, buff=0.6)
        tag = estimate_tag("the Works", size=12)
        beat(self,
             "<bookmark mark='a'/> The further ahead, the wider. With most of a quarter's own data in hand, chapter one's "
             f"forecaster typically missed by {S['rmse']:.1f} per cent. <bookmark mark='b'/> Asked a whole quarter "
             "earlier, before any of that quarter's months was published, it must first forecast the stores' sales too, and "
             f"its typical miss nearly doubles, to {U['sd2']:.1f} per cent. Over years rather than quarters, as Part 7 "
             "showed with WeWork's three-trillion-dollar market, the misses stop being percentages and become multiples.",
             base=[hd, tag, rows.axis], steps=[rows[0], rows[1]])

    def ours(self):
        Sc = R["scoring"]
        probs = Sc["probs"]
        bins = [(20, 40), (40, 50), (50, 60), (60, 70), (70, 85)]
        counts = [sum(1 for p in probs if a <= p < b) for a, b in bins]
        items = [(f"{a}% to {b - 1}%" if b < 85 else f"{a}% or more", n, NEW, f"{n}") for (a, b), n in zip(bins, counts)]
        rows = hbars(items, max_value=max(counts) * 1.15, x0=-1.6, top=1.8, row=0.62, length=3.6, size=16, bar_h=0.4)
        due = Sc["due"]
        dues = VGroup(*[tx(f"due {y}: {n}", 17, CORE, bold=True) for y, n in due.items()]).arrange(DOWN, aligned_edge=LEFT, buff=0.22)
        dues.move_to([4.6, 0.2, 0])
        hd = tx(f"This series' own calls: {Sc['n_ours']} so far, by the probability given", 20, WHITE, bold=True).to_edge(UP, buff=0.6)
        src = source("explainer/industry/calls.py: every call with its date, rule and due date", size=12)
        beat(self,
             f"<bookmark mark='a'/> This series has kept a record of its own. Across the parts it has written down "
             f"{Sc['n_ours']} forecasts, each with a rule for scoring it and a date, and nearly all with a probability. Most of the "
             "probabilities sit between fifty-five and seventy per cent: confident enough to say something, not so "
             f"confident as to be sure. <bookmark mark='b'/> The first come due in {Sc['first_due'][:4]}: "
             f"{due.get('2027', 0)} of them that year and {due.get('2028', 0)} in 2028. None can be scored yet. When they "
             f"can, they will be, beside the {Sc['n_theirs']} other people's forecasts whose outcomes the series has "
             "already recorded.",
             base=[hd, src, rows.axis], steps=[VGroup(*rows), dues])

    def brier(self):
        lines = [("for each call: (probability − outcome)², outcome 1 or 0", NEW),
                 ("always saying 50% scores 0.25; a perfect forecaster 0", CORE),
                 ("calibration: of the calls at 60%, did about 60% come true?", LIVE),
                 ("a forecaster with no record has not been scored", OLD)]
        lines_beat(self,
                   "<bookmark mark='a'/> The scoring rule is old and simple. For each call, square the gap between the "
                   "probability and what happened, counting one if it came true and zero if not, and average. This is "
                   "Glenn Brier's score, from weather forecasting in 1950. <bookmark mark='b'/> Saying fifty per cent to "
                   "everything scores a quarter; a perfect forecaster scores zero. <bookmark mark='c'/> And group the "
                   "calls: of those made at sixty per cent, about sixty per cent should come true. "
                   "<bookmark mark='d'/> The rule to take from this chapter: a forecaster without a scored record has not "
                   "been scored, however confident they sound.",
                   lines, "this series' summary of the Brier score (Brier, 1950)")

    def lesson_(self):
        lesson(self, "How forecasts are scored",
               [("score size, bias and calibration, over many forecasts", NEW),
                ("ranges built from the past are usually too narrow", DEAD),
                ("the further ahead, the wider the miss", CASH),
                ("this series' own calls come due from 2027", CORE)],
               "So: <bookmark mark='a'/> score a forecaster on the size of the misses, their bias and the honesty of the "
               "ranges, over many forecasts. <bookmark mark='b'/> Ranges built from a calm past are usually too narrow. "
               "<bookmark mark='c'/> The further ahead, the wider the misses. <bookmark mark='d'/> And this series' own "
               "calls start coming due in 2027, to be scored by the same rules.",
               tag="the Works; this series' reading")
