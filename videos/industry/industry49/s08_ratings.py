from __future__ import annotations

from videos.industry.industry49.common import *  # noqa: F403


class Ratings(VoiceoverScene):
    def construct(self):
        card(self, 6, "Rating agencies", "Who pays for a credit rating, and why do three firms give almost all of them?",
             "Chapter six. Rating agencies: who pays, how much they keep, and why three firms give almost all the grades.",
             lit=("dollar", "moat", "change"))
        self.history()
        self.revenue()
        self.cycle()
        self.shares()
        self.licence()
        self.shopping()
        self.lesson()

    def history(self):
        ev = [(get("bfh49.1909"), "Moody's rates railroad bonds", RATE), (get("bfh49.poor"), "Poor's", RATE), (get("bfh49.std"), "Standard Statistics", RATE),
              (get("bfh49.fitch"), "Fitch", RATE), (get("bfh49.occ"), "bank regulators start to use ratings", STOCK),
              (get("bfh49.issuer"), "issuers begin to pay", OUT)]
        line = Line([-6.0, 0, 0], [6.0, 0, 0], stroke_color=GREY_B, stroke_width=2)
        x = lambda y: -6.0 + 12.0 * (y - 1905) / (1980 - 1905)  # noqa: E731
        g = VGroup()
        for i, (yr, lab, col) in enumerate(ev):
            d = Dot([x(yr), 0, 0], radius=0.09, color=col)
            up = i % 2 == 0
            t = VGroup(tx(f"{yr}s" if yr == 1970 else str(yr), 16, col, bold=True), tx(lab, 13, GREY_A)).arrange(DOWN, buff=0.04)
            t.next_to(d, UP if up else DOWN, buff=0.25 + (0.6 if i in (1, 2) else 0))
            g.add(VGroup(d, t))
        src = source("Bernstein, Frydman and Hilt (2024), a study of the first bond ratings", size=12)
        beat(self,
             f"<bookmark mark='a'/> Moody's rated railroad bonds from {ev[0][0]}. <bookmark mark='b'/> Poor's followed in "
             f"{ev[1][0]}, <bookmark mark='c'/> Standard Statistics in {ev[2][0]}, <bookmark mark='d'/> Fitch in {ev[3][0]}; all sold "
             f"their grades to investors. <bookmark mark='e'/> In {ev[4][0]} America's bank regulator let banks carry highly rated "
             "bonds at their book value, and ratings began to be written into rules. <bookmark mark='f'/> And from the "
             "nineteen-seventies the agencies began charging the issuers instead.",
             base=[line, src], steps=list(g))

    def revenue(self):
        Rt = R["ratings"]
        items = [("S&P: new issues rated (transaction)", Rt["sp_trans"], RATE, bn(Rt["sp_trans"], 2)),
                 ("S&P: monitoring and other (non-transaction)", Rt["sp_non"], STOCK, bn(Rt["sp_non"], 2)),
                 ("Moody's Investors Service", Rt["mis"], RATE, bn(Rt["mis"], 2))]
        rows = hbars(items, max_value=5, x0=0.8, top=1.2, row=1.0, length=4.8, size=16, bar_h=0.55)
        hd = tx("The two largest rating businesses, 2025", 22, WHITE, bold=True).to_edge(UP, buff=0.6)
        note = tx(f"operating margins: S&P {Rt['sp_margin']:.0f}%, Moody's {Rt['mis_margin']:.0f}% (adjusted)", 18, STOCK, bold=True).to_edge(DOWN, buff=1.1)
        src = source("S&P Global and Moody's, Forms 10-K for 2025", size=12)
        beat(self,
             f"<bookmark mark='a'/> An issuer pays twice. When it borrows, it pays for the new rating: {Rt['sp_trans']:.1f} billion "
             f"dollars of S&P's revenue in 2025. <bookmark mark='b'/> Then it pays every year for the rating to be watched and kept: "
             f"{Rt['sp_non']:.1f} billion more. <bookmark mark='c'/> Moody's rating arm took in {Rt['mis']:.1f} billion. "
             f"<bookmark mark='d'/> Both keep around {Rt['sp_margin']:.0f} cents of every revenue dollar as operating profit.",
             base=[rows.axis, hd, src], steps=list(rows) + [note])

    def cycle(self):
        rev = {2023: get("sp49.ratings23"), 2024: get("sp49.ratings24"), 2025: get("sp49.ratings")}
        mar = {2023: get("sp49.rmargin23"), 2024: get("sp49.rmargin24"), 2025: get("sp49.rmargin")}
        bars = vbars([(str(y), v, RATE, f"{bn(v, 2)}: {mar[y]:.0f}% margin") for y, v in rev.items()], base_y=-2.2, height=3.6, width=1.8,
                     gap=1.6, max_value=5.2, size=16)
        hd = tx("S&P's rating business through the cycle", 22, WHITE, bold=True).to_edge(UP, buff=0.6)
        src = source("S&P Global, Form 10-K for 2025", size=12)
        beat(self,
             f"<bookmark mark='a'/> A rating toll rises and falls with borrowing. In 2023, when high interest rates slowed new bonds, "
             f"S&P's rating revenue was {rev[2023]:.1f} billion dollars, at a margin of {mar[2023]:.0f} per cent. "
             "<bookmark mark='b'/> In 2024 issuance came back, and revenue and margin rose with it. <bookmark mark='c'/> In 2025 "
             f"both rose again, and the margin reached {mar[2025]:.0f} per cent. The likely reason: most of an agency's costs "
             "are analysts who are there either way, so each extra bond rated is mostly profit.",
             base=[hd, src], steps=list(bars))

    def shares(self):
        Rt = R["ratings"]
        S = Rt["shares"]
        small = sum(v for k, v in S.items() if k not in ("S&P", "Moody's", "Fitch", "DBRS Morningstar", "KBRA"))
        items = [("S&P", S["S&P"], RATE, f"{S['S&P']:.1f}%"), ("Moody's", S["Moody's"], RATE, f"{S['Moody\'s']:.1f}%"),
                 ("Fitch", S["Fitch"], RATE, f"{S['Fitch']:.1f}%"), ("DBRS Morningstar", S["DBRS Morningstar"], MARKET, f"{S['DBRS Morningstar']:.1f}%"),
                 ("KBRA", S["KBRA"], MARKET, f"{S['KBRA']:.1f}%"), ("five others together", small, MARKET, f"{small:.1f}%")]
        rows = hbars(items, max_value=55, x0=-0.4, top=1.9, row=0.7, length=5.6, size=16, bar_h=0.42)
        hd = tx(f"Shares of all credit ratings outstanding, end of 2024 ({Rt['n']:.0f} registered agencies)", 21, WHITE, bold=True).to_edge(UP, buff=0.5)
        note = tx(f"the three largest: {Rt['big3_07']:.1f}% in 2007, {Rt['big3']:.1f}% in 2024", 18, STOCK, bold=True).to_edge(DOWN, buff=0.9)
        src = source("SEC Office of Credit Ratings, Staff Report on NRSROs (2025), from Form NRSRO", size=12)
        beat(self,
             "<bookmark mark='a'/> The SEC counts every rating outstanding at the agencies it registers. S&P has almost half. "
             "<bookmark mark='b'/> Moody's, nearly a third. <bookmark mark='c'/> Fitch, about an eighth. "
             "<bookmark mark='d'/> Then DBRS Morningstar, <bookmark mark='e'/> KBRA <bookmark mark='f'/> and five more, with crumbs. "
             f"The three largest held {Rt['big3_07']:.1f} per cent in 2007 and {Rt['big3']:.1f} per cent in 2024: some competition, "
             "slowly.",
             base=[rows.axis, hd, src], steps=list(rows[:5]) + [VGroup(rows[5], note)])

    def licence(self):
        Rt = R["ratings"]
        lines = VGroup(tx("rules name 'investment grade': what banks, insurers and funds may hold", 18, STOCK, bold=True),
                       tx("investors and lenders write ratings into their own contracts and mandates", 18, EXCH, bold=True),
                       tx(f"government bonds are {Rt['gov']:.0f}% of all ratings; the big three rate almost all of them", 18, RATE, bold=True),
                       tx("an unknown agency's grade satisfies few of those rules or habits", 18, MARKET, bold=True)
                       ).arrange(DOWN, aligned_edge=LEFT, buff=0.36).move_to([0, 0.1, 0])
        for l_ in lines:
            if l_.width > 12.6:
                l_.scale_to_fit_width(12.6)
        tag = estimate_tag("this series' reading; the SEC staff report on NRSROs (2025)", size=12)
        beat(self,
             "Why so few? Because a rating is worth something only if others accept it. <bookmark mark='a'/> "
             "Rules decide what banks, insurers and funds may hold by grade. <bookmark mark='b'/> Investors write ratings into their "
             f"mandates and lenders into their contracts. <bookmark mark='c'/> Government bonds are {Rt['gov']:.0f} per cent of all "
             "ratings outstanding, and the three largest agencies rate almost all of them. <bookmark mark='d'/> A new agency's grade "
             "fits few of those rules and habits. The standard, again, is the moat.",
             base=[tag], steps=list(lines))

    def shopping(self):
        S = R["ratings"]["shop"]
        items = [("simple bonds: ask one agency", S[(1, 0.5)], IN, f"{S[(1, 0.5)]:.1f} notches"),
                 ("simple bonds: ask three, publish the best", S[(3, 0.5)], STOCK, f"{S[(3, 0.5)]:.1f} notches"),
                 ("complex securities: ask one", S[(1, 2.0)], IN, f"{S[(1, 2.0)]:.1f} notches"),
                 ("complex securities: ask three, publish the best", S[(3, 2.0)], OUT, f"{S[(3, 2.0)]:.1f} notches")]
        rows = hbars(items, max_value=2.0, x0=1.6, top=1.6, row=0.85, length=4.4, size=16, bar_h=0.45)
        hd = tx("Rating shopping: how far the published grade overstates quality", 21, WHITE, bold=True).to_edge(UP, buff=0.6)
        note = tx("complexity widens the agencies' disagreement; shopping publishes the kindest", 17, STOCK, bold=True).to_edge(DOWN, buff=1.0)
        tag = estimate_tag("the Works: each agency errs at random; the issuer publishes only the best grade it is offered", size=12)
        beat(self,
             "Now the danger in issuer pays. <bookmark mark='a'/> In the Works, each agency judges a security with some random "
             "error. Ask one agency, and on average the grade is right. <bookmark mark='b'/> Ask three and publish only the best, and "
             f"a simple bond's grade overstates it by {S[(3, 0.5)]:.1f} of a notch. <bookmark mark='c'/> For complex securities, "
             "where agencies disagree far more, one honest grade is still right on average, <bookmark mark='d'/> but the best of three "
             f"overstates by {S[(3, 2.0)]:.1f} notches. No agency has to lie; the issuer only has to choose.",
             base=[rows.axis, hd, tag], steps=list(rows) + [note])

    def lesson(self):
        lines = [("the issuer pays, for the first rating and every year after", RATE),
                 ("the two largest keep over sixty cents of each rating dollar", STOCK),
                 ("three agencies give 93% of ratings: rules and habits name them", EXCH),
                 ("when issuers shop, grades drift up where judgments differ most", OUT)]
        g = VGroup(*[tx(t, 20, c, bold=True) for t, c in lines]).arrange(DOWN, aligned_edge=LEFT, buff=0.42).move_to([0, -0.1, 0])
        tag = estimate_tag("this series' reading", size=12)
        beat(self,
             "The rating business, in brief. <bookmark mark='a'/> The issuer pays, for the first rating and every year after. "
             "<bookmark mark='b'/> The two "
             "largest agencies keep over sixty cents of each rating dollar. <bookmark mark='c'/> Three agencies give ninety-three per "
             "cent of all ratings, because rules and habits name them. <bookmark mark='d'/> And when issuers can shop, grades drift "
             "up exactly where judgments differ most.",
             base=[head("Rating agencies"), tag], steps=list(g))
