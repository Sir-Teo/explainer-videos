from __future__ import annotations

from videos.industry.industry25.common import *  # noqa: F403


class Called(VoiceoverScene):
    def construct(self):
        card(self, 9, "Called it?", "How well do the builders and the lenders forecast?",
             "Chapter nine. Called it? America's largest builder forecasts its year every October; Fannie Mae forecasts the "
             "mortgage market every February.", lit=("change",))
        self.horton()
        self.fannie()
        self.ours()

    def horton(self):
        C = R["called"]
        pa = viz.plot_axes([76000, 90000], [0, 2], x_length=10.0, y_length=2.8, xticks=[76000, 79000, 82000, 85000, 88000],
                           xfmt=lambda v: f"{v / 1e3:.0f}k", grid=False, size=13).move_to([0.4, 0.4, 0])
        ax = pa.ax
        b26 = Line(ax.c2p(C["g26_homes"][0], 1.5), ax.c2p(C["g26_homes"][1], 1.5), stroke_color=PRICE, stroke_width=14)
        l26 = tx(f"October 2025: {C['g26_homes'][0]:,.0f}-{C['g26_homes'][1]:,.0f} homes in fiscal 2026", 15, PRICE).next_to(b26, UP, buff=0.15)
        a26 = marker(ax, C["a26"][1], 1.5, f"actual: {C['a26'][1]:,.0f}", BAD, side=DOWN)
        b27 = Line(ax.c2p(C["g27_homes"][0], 0.5), ax.c2p(C["g27_homes"][1], 0.5), stroke_color=PRICE, stroke_width=14)
        l27 = tx(f"October 2026: {C['g27_homes'][0]:,.0f}-{C['g27_homes'][1]:,.0f} homes in fiscal 2027", 15, PRICE).next_to(b27, DOWN, buff=0.15)
        src = source("D.R. Horton, Inc., Forms 8-K of 28 October 2025 and 29 October 2026", size=12)
        beat(self,
             "D.R. Horton first. Every October it tells investors how many homes it expects to close in the coming year, "
             "as a range. <bookmark mark='a'/> In October 2025 it expected to close "
             f"{C['g26_homes'][0]:,.0f} to {C['g26_homes'][1]:,.0f} homes in fiscal 2026. <bookmark mark='b'/> It closed "
             f"{C['a26'][1]:,.0f}, below the bottom of the range, and its revenue fell short too. <bookmark mark='c'/> For "
             "fiscal 2027 it expects fewer again, a range a few thousand homes lower, set with mortgage rates rising. A "
             "builder's forecast is a forecast of its buyers' loans.",
             base=[pa, src], steps=[[b26, l26], a26, [b27, l27]])

    def fannie(self):
        C = R["called"]
        M = R["mortgage"]["rate_2026"]
        pts = {int(m[:4]) + (int(m[5:7]) - 0.5) / 12: v for m, v in M.items()}
        ch = line_chart({"30-year rate": (pts, LOAN)}, x=(2025, 2027), y=(5.5, 7.5), xticks=[2025, 2026, 2027], yticks=[5.5, 6.0, 6.5, 7.0, 7.5],
                        xfmt=lambda v: f"{int(v)}", yfmt=lambda v: f"{v:.1f}%", ylabel="30-year mortgage rate, monthly average",
                        width=7.0, height=3.4, center=(-2.0, -0.6), label_end=False)
        line = ch.lines["30-year rate"]
        a, b = C["fnm"]
        c = VGroup(tx("Fannie Mae, February 2026:", 16, GREY_A), tx(f"originations ${a:.2f}tn in 2025", 18, WHITE, bold=True),
                   tx(f"to ${b:.2f}tn in 2026 (+24%)", 18, PRICE, bold=True), tx("on lower rates", 16, GREY_A)
                   ).arrange(DOWN, aligned_edge=LEFT, buff=0.12).move_to([4.6, 0.4, 0])
        src = source("Fannie Mae, Form 10-K for 2025; Freddie Mac rates via FRED", size=12)
        beat(self,
             "Then Fannie Mae. <bookmark mark='a'/> In February 2026 it forecast that Americans would take out "
             f"about {b:.1f} trillion dollars of new home loans in 2026, a quarter more than in 2025, mostly because more "
             "owners would refinance at lower rates. <bookmark mark='b'/> Mortgage rates did fall a little in early 2026, "
             "then rose through the summer and passed seven per cent in October. Fannie Mae's own count for 2026 will "
             "come with its next annual report.",
             base=[ch.frame, src], steps=[c, line])

    def ours(self):
        C = R["called"]
        claim = VGroup(tx("Our call, 27 November 2026", 20, PRICE, bold=True),
                       tx(f"D.R. Horton will close fewer than {C['call']:,.0f} homes in fiscal 2027, the middle of its own range.", 20,
                          WHITE, bold=True),
                       tx(f"Probability: {100 * C['prob']:.0f}%", 21, PRICE, bold=True)).arrange(DOWN, aligned_edge=LEFT, buff=0.12).move_to([0, 2.3, 0])
        claim.scale_to_fit_width(min(claim.width, 12.6))
        why = bullets([f"for: it missed the bottom of last year's range; fourth-quarter orders fell 7%, to {C['orders_q4']:,.0f}",
                       "for: mortgage rates above 7% in October and November 2026",
                       f"against: a range already cut, and {C['a26'][1]:,.0f} closings in a year it called challenging"], size=15)
        why.scale_to_fit_width(min(why.width, 6.6)).move_to([-3.1, -0.5, 0])
        lo, top, base, H, w = 76000, 90000, -2.4, 3.0, 0.75
        yv = lambda v: base + H * (v - lo) / (top - lo)  # noqa: E731
        xs = [1.4, 2.75, 4.1, 5.45]

        def bar(x, v, col, txt):
            r_ = Rectangle(width=w, height=yv(v) - base, stroke_width=0, fill_color=col, fill_opacity=0.9)
            r_.move_to([x, (base + yv(v)) / 2, 0])
            r_.grow = DOWN
            return VGroup(r_, tx(txt, 13, col, bold=True).next_to(r_, UP, buff=0.06))

        def band(x, a, b, col):
            return Rectangle(width=w, height=yv(b) - yv(a), stroke_color=col, stroke_width=2, fill_color=col,
                             fill_opacity=0.25).move_to([x, (yv(a) + yv(b)) / 2, 0])

        b25 = bar(xs[0], C["a25"], GREY_B, f"{C['a25'] / 1e3:.1f}k")
        g26 = band(xs[1], *C["g26_homes"], PRICE)
        g26l = tx("guided", 12, PRICE).next_to(g26, UP, buff=0.06)
        b26 = bar(xs[2], C["a26"][1], BAD, f"{C['a26'][1] / 1e3:.1f}k")
        g27 = band(xs[3], *C["g27_homes"], PRICE)
        g27l = tx(f"{C['g27_homes'][0] / 1e3:.0f}-{C['g27_homes'][1] / 1e3:.0f}k", 13, PRICE, bold=True).next_to(g27, UP, buff=0.06)
        line = DashedLine([xs[0] - 0.6, yv(C["call"]), 0], [xs[3] + 0.6, yv(C["call"]), 0], stroke_color=WHITE, stroke_width=2,
                          dash_length=0.08)
        ll = tx(f"the call: under {C['call'] / 1e3:.1f}k", 12, WHITE, bold=True).move_to([xs[1], yv(C["call"]) - 0.2, 0])
        axis = Line([xs[0] - 0.6, base, 0], [xs[3] + 0.6, base, 0], stroke_color=GREY_B, stroke_width=1.5)
        labs = VGroup(*[tx(t, 12, GREY_A).move_to([x, base - 0.25, 0]) for t, x in
                        zip(["FY2025", "FY2026 guided", "FY2026 actual", "FY2027 guided"], xs)])
        fl = tx(f"homes closed; bars start at {lo / 1e3:.0f}k", 11, GREY_B).next_to(labs, DOWN, buff=0.12).align_to(axis, LEFT)
        house = draw.house_frame(1.0).move_to([xs[0] + 0.3, 0.75, 0])
        rule = tx("scored on D.R. Horton's fiscal 2027 results, due October 2027", 14, GREY_B).to_edge(DOWN, buff=0.4)
        tag = estimate_tag("this series' call, logged in explainer/industry/calls.py", size=12)
        beat(self,
             "Our own forecast, then, where it can be checked. <bookmark mark='a'/> D.R. Horton will close fewer than "
             f"{C['call']:,.0f} homes in fiscal 2027, the middle of its own range. We put the chance at "
             f"{100 * C['prob']:.0f} per cent: more likely than not, but far from sure. <bookmark mark='b'/> Why below the "
             "middle? It fell short of last year's range, its orders in the last quarter fell seven per cent, and "
             "mortgage rates have risen above seven. Why only a little more likely than not? It has already cut its "
             "range once, and it closed more than eighty-four thousand homes in a year it called challenging. "
             "<bookmark mark='c'/> The company's results next October will show who was right, and the call stays in "
             "the log either way.",
             base=[tag, axis, labs, fl], steps=[[claim, b25, g26, g26l, b26, g27, g27l, line, ll], [why, house], rule])

