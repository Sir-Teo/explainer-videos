from __future__ import annotations

from videos.industry.industry43.common import *  # noqa: F403


class Spread(VoiceoverScene):
    def construct(self):
        card(self, 4, "The spread and the deposit franchise", "How does a bank earn money on money?",
             "Chapter four. The spread: what a bank earns on its loans, less what it pays its depositors.", lit=("dollar", "moat"))
        self.flows()
        self.nim()
        self.beta()
        self.margin()
        self.lesson()

    def flows(self):
        Sp = R["spread"]
        ty = {k: 4 * v / 1e3 for k, v in Sp["ty"].items() if k >= 2015}
        tx_ = {k: 4 * v / 1e3 for k, v in Sp["tx"].items() if k >= 2015}
        ch = line_chart({"interest earned": (ty, LOAN), "interest paid": (tx_, DEP)}, x=(2015, 2027), y=(0, 1400),
                        xticks=[2015, 2017, 2019, 2021, 2023, 2025], yticks=[0, 350, 700, 1050, 1400], xfmt=lambda v: f"{int(v)}",
                        yfmt=lambda v: f"${v:.0f}bn", ylabel="all FDIC-insured banks, annual rate, $bn", width=8.6, height=4.3, center=(-1.2, -0.45))
        src = source("FDIC Quarterly Banking Profile via FRED (total interest income and expense, quarterly, times four)", size=12)
        L, Lb = ch.lines, ch.labels
        a, b = ty[max(ty)], tx_[max(tx_)]
        beat(self,
             f"<bookmark mark='a'/> American banks now earn interest at a rate of about {a:,.0f} billion dollars a year on what they "
             f"own. <bookmark mark='b'/> They pay about {b:,.0f} billion to depositors and other lenders. The gap, about "
             f"{a - b:,.0f} billion a year, is net interest income: the heart of the business. Notice how far apart the lines "
             "moved when rates rose in 2022: earnings rose first, and payments followed slowly.",
             base=[ch.frame, src], steps=[VGroup(L["interest earned"], Lb["interest earned"]), VGroup(L["interest paid"], Lb["interest paid"])])

    def nim(self):
        Sp = R["spread"]
        nim = {k: v for k, v in Sp["nim"].items() if k >= 2000}
        ch = line_chart({"net interest margin": (nim, PROFIT)}, x=(2000, 2027), y=(2, 4.5), xticks=[2000, 2005, 2010, 2015, 2020, 2025],
                        yticks=[2, 2.5, 3, 3.5, 4, 4.5], xfmt=lambda v: f"{int(v)}", yfmt=lambda v: f"{v:.1f}%",
                        ylabel="net interest income over total assets, annual rate, all insured banks", width=8.6, height=4.3, center=(-1.2, -0.45))
        lo = min(nim, key=nim.get)
        mk = marker(ch.ax, lo, nim[lo], f"{nim[lo]:.2f}%, {int(lo)}", LOSS, side=DOWN)
        src = source("FDIC Quarterly Banking Profile via FRED; this series' calculation", size=12)
        L, Lb = ch.lines, ch.labels
        beat(self,
             "<bookmark mark='a'/> As a share of everything banks own, the spread has stayed between about two and a half and "
             f"three and a half per cent this century, and was {nim[max(nim)]:.2f} per cent in the latest quarter. <bookmark mark='b'/> Its low came in "
             f"{int(lo)}, when interest rates were near zero: a bank cannot pay depositors less than nothing, so when rates fall "
             "to zero the spread on deposits disappears.",
             base=[ch.frame, src], steps=[VGroup(L["net interest margin"], Lb["net interest margin"]), mk])

    def beta(self):
        Sp = R["spread"]
        ff = {k: v for k, v in Sp["ff"].items()}
        sv = {k: v for k, v in Sp["sav"].items()}
        ch = line_chart({"the central bank's rate": (ff, RATE), "the average savings account": (sv, DEP)}, x=(2021, 2027), y=(0, 6),
                        xticks=[2021, 2022, 2023, 2024, 2025, 2026], yticks=[0, 1, 2, 3, 4, 5, 6], xfmt=lambda v: f"{int(v)}",
                        yfmt=lambda v: f"{v:.0f}%", ylabel="percent a year", width=8.6, height=4.3, center=(-1.2, -0.45))
        src = source("Federal Reserve (effective federal funds rate) and FDIC (national rate on savings deposits), via FRED", size=12)
        L, Lb = ch.lines, ch.labels
        beat(self,
             "Why does the gap widen when rates rise? <bookmark mark='a'/> In 2022 the Federal Reserve raised its rate from near "
             "zero to over five per cent. <bookmark mark='b'/> The average savings account went from almost nothing to well under "
             f"one per cent. JPMorgan paid an average of {Sp['jpm_rate']:.2f} per cent on all its deposits last year, while the "
             f"central bank's rate averaged {Sp['ff_avg25']:.1f}: it passed on about {100 * Sp['beta_jpm']:.0f} cents of each "
             "point. Bankers call that share the deposit beta, and a low one is the most valuable thing a bank has.",
             base=[ch.frame, src], steps=[VGroup(L["the central bank's rate"], Lb["the central bank's rate"]),
                                          VGroup(L["the average savings account"], Lb["the average savings account"])])

    def margin(self):
        Sp = R["spread"]
        ch = line_chart({"deposit beta 0.4": (Sp["margin"], PROFIT), "deposit beta 0.7": (Sp["margin_hi"], LOSS)}, x=(0, 5), y=(0, 5),
                        xticks=[0, 1, 2, 3, 4, 5], yticks=[0, 1, 2, 3, 4, 5], xfmt=lambda v: f"{int(v)}%", yfmt=lambda v: f"{v:.0f}%",
                        ylabel="the Works' net interest margin, by the central bank's rate", width=8.4, height=4.2, center=(-1.2, -0.45))
        tag = estimate_tag("the Works: loans at the policy rate plus 1.5 points; the rest of the assets at the policy rate", size=12)
        L, Lb = ch.lines, ch.labels
        beat(self,
             "Back in the Works, with chapter one's model bank: <bookmark mark='a'/> a "
             "bank whose depositors accept forty per cent of each rate rise earns a wider margin the higher rates go. "
             "<bookmark mark='b'/> A bank whose depositors demand seventy per cent, because they are large companies or because "
             "they can move their money in one tap, earns far less. Bankers call the first kind a deposit franchise: millions "
             "of small, loyal, insured accounts that do not chase the best rate. It is the bank's moat, the advantage a rival "
             "cannot simply copy.",
             base=[ch.frame, tag], steps=[VGroup(L["deposit beta 0.4"], Lb["deposit beta 0.4"]), VGroup(L["deposit beta 0.7"], Lb["deposit beta 0.7"])])

    def lesson(self):
        lines = [("a bank earns the spread between its loans and its deposits", PROFIT),
                 ("the spread is about three per cent of what it owns", LOAN),
                 ("deposits that do not chase rates are the moat", DEP),
                 ("near-zero rates squeeze it; rising rates widen it, for a while", RATE)]
        g = VGroup(*[tx(t, 20, c, bold=True) for t, c in lines]).arrange(DOWN, aligned_edge=LEFT, buff=0.42).move_to([0, -0.1, 0])
        tag = estimate_tag("this series' reading", size=12)
        beat(self,
             "So: <bookmark mark='a'/> a bank earns the spread between its loans and its deposits. <bookmark mark='b'/> The "
             "spread is about three per cent of what it owns. <bookmark mark='c'/> Deposits that do not chase rates are its moat. "
             "<bookmark mark='d'/> Near-zero rates squeeze it; rising rates widen it, for a while.",
             base=[head("The spread"), tag], steps=list(g))
