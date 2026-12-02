from __future__ import annotations

from videos.industry.industry49.common import *  # noqa: F403


class Called(VoiceoverScene):
    def construct(self):
        card(self, 10, "Called it?", "A rating is a forecast. How did the triple-A forecasts of 2006 and 2007 do?",
             "Chapter ten. Called it? A credit rating is a forecast that a borrower will pay. We score the agencies' busiest years "
             "of forecasting. Then ours.", lit=("change",))
        self.idea()
        self.volume()
        self.score()
        self.junk()
        self.ours()
        self.path()

    def idea(self):
        st = draw.rating_stamp("AAA", 2.2, color=RATE).move_to([-4.0, 0.3, 0])
        g = VGroup(tx("Aaa: the agencies' highest grade", 20, RATE, bold=True),
                   tx("a forecast that the debt will be repaid in full, on time", 20, STOCK, bold=True),
                   tx("scored: what happened to the grades given in 2006 and 2007", 18, GREY_A)).arrange(DOWN, aligned_edge=LEFT, buff=0.3).move_to([2.0, 0.3, 0])
        tag = estimate_tag("this series' framing; the Financial Crisis Inquiry Commission's record", size=12)
        beat(self,
             "<bookmark mark='a'/> Aaa is the agencies' highest grade: a forecast that the debt will be repaid, in full and on "
             "time, with as much confidence as a rating can give. <bookmark mark='b'/> In the middle of the last decade the agencies "
             "gave that grade to mortgage securities on an enormous scale. <bookmark mark='c'/> The Financial Crisis Inquiry "
             "Commission, which Congress set up after the crash, recorded what became of them.",
             base=[tag], steps=[st, g[:2], g[2]])

    def volume(self):
        C = R["called"]
        c = stat_cards([(f"{C['aaa']:,}", "mortgage securities rated Aaa by Moody's, 2000-2007", RATE),
                        (f"{C['perday']}", "a working day, in 2006 alone", STOCK),
                        (f"{C['six']}", "American companies rated triple-A in early 2010", IN)], y=0.5, size=42, span=12.6)
        src = source("Financial Crisis Inquiry Commission, The Financial Crisis Inquiry Report (2011), p. xxv", size=12)
        beat(self,
             f"<bookmark mark='a'/> From 2000 to 2007, the Commission found, Moody's rated nearly {C['aaa']:,} mortgage-related "
             f"securities triple-A. <bookmark mark='b'/> In 2006 alone, about {C['perday']} every working day. <bookmark mark='c'/> "
             f"For comparison: in early 2010, just {C['six']} private companies in the United States held that rating.",
             base=[src], steps=list(c))

    def score(self):
        C = R["called"]
        items = [("2006 Aaa mortgage tranches later downgraded", C["down06"], OUT, f"{C['down06']:.0f}%"),
                 ("investment-grade tranches of 2006 cut to junk", C["junk06"], OUT, f"{C['junk06']:.0f}%"),
                 ("investment-grade tranches of 2007 cut to junk", C["junk07"], OUT, f"{C['junk07']:.0f}%"),
                 ("Aaa CDO bonds eventually cut to junk", C["cdo_aaa"], OUT, f"more than {C['cdo_aaa']:.0f}%")]
        rows = hbars(items, max_value=100, x0=1.4, top=1.6, row=0.85, length=4.6, size=16, bar_h=0.45)
        hd = tx("What became of Moody's mortgage ratings", 22, WHITE, bold=True).to_edge(UP, buff=0.6)
        src = source("Financial Crisis Inquiry Commission (2011), pp. xxv and 222-224", size=12)
        beat(self,
             f"<bookmark mark='a'/> Moody's went on to downgrade {C['down06']:.0f} per cent of the Aaa mortgage tranches it had rated "
             f"in 2006. <bookmark mark='b'/> Of the mortgage tranches it rated investment grade, {C['junk06']:.0f} per cent of those "
             f"issued in 2006 were cut all the way to junk, <bookmark mark='c'/> and {C['junk07']:.0f} per cent of those from 2007. "
             "<bookmark mark='d'/> Of the Aaa bonds of the CDOs built from such tranches, more than "
             f"{C['cdo_aaa']:.0f} per cent were eventually cut to junk.",
             base=[rows.axis, hd, src], steps=list(rows))

    def junk(self):
        v = VGroup(tx("scored: badly wrong", 30, OUT, bold=True),
                   tx("the forecasts failed where the securities were most complex", 19, STOCK, bold=True),
                   tx("and where issuers paid, and could choose which agency to pay", 19, STOCK, bold=True)).arrange(DOWN, buff=0.3).move_to([1.4, 0.6, 0])
        stamp = draw.rating_stamp("AAA", 2.0, OUT).move_to([-4.6, 0.6, 0])
        cross = VGroup(Line(stamp.get_corner(UL), stamp.get_corner(DR), stroke_color=OUT, stroke_width=8),
                       Line(stamp.get_corner(UR), stamp.get_corner(DL), stroke_color=OUT, stroke_width=8))
        q = tx("the Commission blamed 'flawed computer models, the pressure from financial firms that paid for the ratings,", 14, GREY_A)
        q2 = tx("the relentless drive for market share' among other causes", 14, GREY_A)
        qq = VGroup(q, q2).arrange(DOWN, buff=0.05).to_edge(DOWN, buff=1.1)
        src = source("Financial Crisis Inquiry Commission (2011), p. xxv; this series' verdict", size=12)
        beat(self,
             "<bookmark mark='a'/> Scored: badly wrong. <bookmark mark='b'/> The forecasts failed where the securities were most "
             "complex, <bookmark mark='c'/> and where the issuers paid and could choose whom to pay, the rating shopping of chapter "
             "six. <bookmark mark='d'/> The Commission's own list of causes included flawed models, pressure from the firms that "
             "paid for the ratings, and the drive for market share.",
             base=[src, stamp], steps=[[v[0], cross], v[1], v[2], qq])

    def ours(self):
        C = R["called"]
        get("cme49.mix26")
        claim = VGroup(tx("Our call, 1 December 2026", 20, STOCK, bold=True),
                       tx(f"CME Group's average daily volume for 2027 will be {C['call']:.0f} million contracts or more.", 19, WHITE, bold=True),
                       tx(f"Probability: {100 * C['prob']:.0f}%", 21, STOCK, bold=True)).arrange(DOWN, aligned_edge=LEFT, buff=0.12).move_to([0, 2.3, 0])
        why = bullets([f"for: {C['adv'][2024]:.1f} million in 2024, {C['adv'][2025]:.1f} million in 2025, {C['adv26']:.1f} million in the first nine months of 2026",
                       "for: every product line grew in the first nine months of 2026",
                       f"against: volume follows volatility; a calm 2027 could fall back below {C['call']:.0f} million",
                       f"against: the third quarter of 2026 ran at {get('cme49.q3'):.1f} million"], size=15)
        why.scale_to_fit_width(min(why.width, 7.4)).move_to([-2.6, -0.6, 0])
        items = [("2024", C["adv"][2024], GREY_B, f"{C['adv'][2024]:.1f}m"), ("2025", C["adv"][2025], STOCK, f"{C['adv'][2025]:.1f}m"),
                 ("2026, 9 months", C["adv26"], STOCK, f"{C['adv26']:.1f}m"), ("Q3 2026", get("cme49.q3"), OUT, f"{get('cme49.q3'):.1f}m")]
        top = max(v for _, v, _, _ in items + [("", C["call"], "", "")]) * 1.1
        bars = vbars(items, base_y=-2.4, height=2.9, width=0.62, gap=0.3, x0=2.6, max_value=top, size=13)
        y_call = -2.4 + 2.9 * C["call"] / top
        line = DashedLine([2.2, y_call, 0], [2.6 + 3 * 0.92 + 0.45, y_call, 0], stroke_color=WHITE, stroke_width=2, dash_length=0.08)
        ll = tx(f"the call: {C['call']:.0f}m a day", 13, WHITE, bold=True).next_to(line, UP, buff=0.06).align_to(line, RIGHT)
        rule = tx("scored on CME Group's Form 10-K for 2027: aggregate average daily volume", 15, GREY_B).to_edge(DOWN, buff=0.45)
        tag = estimate_tag("this series' call, logged in explainer/industry/calls.py", size=12)
        beat(self,
             f"Now ours, on the plainest toll in the film. <bookmark mark='a'/> We say CME's trading will average {C['call']:.0f} "
             f"million contracts a day or more in 2027, and we give it {100 * C['prob']:.0f} per cent. <bookmark mark='b'/> For: it "
             f"averaged {C['adv'][2025]:.1f} million in 2025 and {C['adv26']:.1f} million in the first nine months of 2026. Against: "
             "volume rises with fear and falls with calm, and the third quarter of 2026 was quieter. <bookmark mark='c'/> CME's annual "
             "report for 2027 will settle it.",
             base=[tag], steps=[[claim, line, ll], [why, bars], rule])

    def path(self):
        C = R["called"]
        pts = {2024.5: C["adv"][2024], 2025.5: C["adv"][2025], 2026.4: C["adv26"]}
        ch = line_chart({"CME: average daily volume": (pts, EXCH)}, x=(2024, 2028), y=(20, 36), xticks=[2024, 2025, 2026, 2027, 2028],
                        yticks=[20, 24, 28, 32, 36], xfmt=lambda v: f"{int(v)}", yfmt=lambda v: f"{v:.0f}m", ylabel="million contracts a day",
                        width=8.4, height=4.2, center=(-1.2, -0.45), nudge={"CME: average daily volume": -0.45})
        tgt = DashedLine(ch.ax.c2p(2027, C["call"]), ch.ax.c2p(2028, C["call"]), color=STOCK, stroke_width=2)
        tl = tx(f"our call for 2027: {C['call']:.0f} million or more", 15, STOCK, bold=True).next_to(ch.ax.c2p(2027, C["call"]), UP, buff=0.1, aligned_edge=LEFT)
        L, Lb = ch.lines, ch.labels
        src = source("CME Group, Form 10-K for 2025 and Form 10-Q to September 2026; this series' call", size=12)
        beat(self,
             f"<bookmark mark='a'/> The path: {C['adv'][2024]:.1f} million contracts a day in 2024, {C['adv'][2025]:.1f} million in "
             f"2025, {C['adv26']:.1f} million so far in 2026. <bookmark mark='b'/> The call is the dashed line.",
             base=[ch.frame, src], steps=[VGroup(L["CME: average daily volume"], Lb["CME: average daily volume"]), VGroup(tgt, tl)])
