from __future__ import annotations

from videos.industry.industry43.common import *  # noqa: F403


class Net(VoiceoverScene):
    def construct(self):
        card(self, 11, "The safety net and its price", "What does the state promise banks, and who pays for the promise?",
             "Chapter eleven. The safety net. Chapters nine and ten showed why a bank needs one. This chapter asks what it has "
             "bought, and what it costs.", lit=("change", "moat"))
        self.failures()
        self.limit()
        self.fund()
        self.special()
        self.stress()
        self.ledger()

    def failures(self):
        N = R["net"]
        fails = {y: v for y, v in N["fail"].items()}
        for y in range(1934, int(N["last_y"]) + 1):
            fails.setdefault(y, 0)
        ch = line_chart({"bank failures": (fails, LOSS)}, x=(1934, 2027), y=(0, 600),
                        xticks=[1935, 1955, 1975, 1995, 2015], yticks=[0, 150, 300, 450, 600], xfmt=lambda v: f"{int(v)}",
                        yfmt=lambda v: f"{v:.0f}", ylabel="failures and assisted rescues of FDIC-insured institutions, a year",
                        width=8.8, height=4.3, center=(-1.0, -0.45))
        pk = marker(ch.ax, N["peak_y"], N["peak"], f"{N['peak']:.0f} in {N['peak_y']:.0f}", LOSS, side=RIGHT)
        quiet = tx("forty quiet years", 16, EQUITY, bold=True).move_to(ch.ax.c2p(1962, 90))
        src = source("FDIC BankFind Suite, bank failures and assistance transactions since 1934", size=12)
        L, Lb = ch.lines, ch.labels
        beat(self,
             "First, the record. <bookmark mark='a'/> Federal deposit insurance began in 1934, in the depths of the "
             f"Depression. In its first years about {N['thirties']:.0f} small banks a year still failed. "
             "<bookmark mark='b'/> Then came four decades in which almost none did. <bookmark mark='c'/> The calm broke in the "
             f"1980s with the crisis of the savings and loans, the thrifts that lent for mortgages: {N['peak']:.0f} failures in {N['peak_y']:.0f} alone. The 2008 crisis brought a smaller wave. Failures are "
             "rare now, but not small: the five banks that failed in 2023 held about "
             f"{N['y23_assets']:.0f} billion dollars between them.",
             base=[ch.frame, src], steps=[VGroup(L["bank failures"], Lb["bank failures"]), quiet, pk])

    def limit(self):
        N = R["net"]
        tl = timeline([(1934, f"${N['limit1934']:,.0f} per depositor"), (1980, f"${N['limit1980']:,.0f}"),
                       (2008, f"${N['limit']:,.0f}, made permanent in 2010")], width=11.0, size=16, y=0.2,
                      colors=[DEP, DEP, EQUITY])
        umb = draw.umbrella(1.6).move_to([0, -2.1, 0])
        src = source("FDIC, Options for Deposit Insurance Reform, section 3 (Congress has raised the limit seven times)", size=12)
        beat(self,
             f"<bookmark mark='a'/> The promise started at {N['limit1934']:,.0f} dollars a depositor. "
             f"<bookmark mark='b'/> Congress has raised it seven times, to {N['limit1980']:,.0f} dollars in 1980 "
             f"<bookmark mark='c'/> and to {N['limit']:,.0f} dollars in the 2008 panic. The limit is a choice about whom the "
             "state protects: almost every family is fully covered, while a company with a payroll to meet is not.",
             base=[src], steps=[VGroup(tl.line, tl.events[0]), tl.events[1], VGroup(tl.events[2], umb)])

    def fund(self):
        N = R["net"]
        c = stat_cards([(bn(N["dif"], 1), "the Deposit Insurance Fund, 30 September 2026", EQUITY),
                        (f"{N['ratio']:.2f}%", "of the deposits it insures", DEP),
                        (bn(N["assess_q"], 1), "premiums paid in by banks in one quarter", FEE)], y=0.5, size=38, span=12)
        src = source("FDIC, Quarterly Banking Profile, third quarter 2026", size=12)
        beat(self,
             "Who pays for the promise? Not, in the first place, the taxpayer. <bookmark mark='a'/> The FDIC keeps a fund, "
             f"about {N['dif']:.0f} billion dollars at the end of September. <bookmark mark='b'/> That is about one and a half "
             "dollars for every hundred it insures: enough for ordinary failures, not for a wave of them. <bookmark mark='c'/> The fund is filled by premiums that every insured bank pays, about "
             f"{N['assess_q']:.0f} billion dollars a quarter lately. Like any cost, some of it reaches customers, in slightly "
             "lower rates on their deposits.",
             base=[src], steps=list(c))

    def special(self):
        N = R["net"]
        c = stat_cards([(f"{N['uninsured']:.0f}%", "of Silicon Valley Bank's deposits were uninsured", LOSS),
                        (bn(N["special"], 1), "the cost of protecting them anyway", LOSS),
                        (f"{N['special_orgs']:.0f}", "large banking groups billed for it", FEE)], y=0.5, size=38, span=12)
        src = source("Federal Reserve review of Silicon Valley Bank (2023); FDIC, Special Assessment Final Rule fact sheet "
                     "(November 2023)", size=12)
        beat(self,
             "The limit is also a promise that gets broken in a crisis. <bookmark mark='a'/> Almost all of Silicon Valley Bank's "
             "deposits were above it, yet in March 2023 every depositor was paid in full. <bookmark mark='b'/> Protecting the "
             f"uninsured at that bank and at Signature Bank cost the fund about {N['special']:.0f} billion dollars. "
             f"<bookmark mark='c'/> The FDIC billed it to {N['special_orgs']:.0f} large banking groups, over eight quarters, and "
             "spared every bank under five billion dollars. That is the price of the net that economists call moral hazard: "
             "once large depositors expect to be rescued, they stop watching what their bank does with their money.",
             base=[src], steps=list(c))

    def stress(self):
        N = R["net"]
        bars = vbars([("actual, end of 2025", N["st_start"], EQUITY, f"{N['st_start']:.1f}%"),
                      ("lowest point in the scenario", N["st_min"], STOCK, f"{N['st_min']:.1f}%")],
                     base_y=-2.5, height=3.8, width=2.0, gap=1.4, x0=-3.0, max_value=14)
        c = VGroup(tx(f"{N['st_banks']:.0f} large banks", 22, WHITE, bold=True),
                   tx(f"over ${N['st_losses']:.0f} billion of hypothetical losses", 18, LOSS, bold=True),
                   tx("all stayed above their minimum", 18, EQUITY, bold=True)).arrange(DOWN, aligned_edge=LEFT, buff=0.2).move_to([3.4, 0.6, 0])
        hd = head("The Federal Reserve's stress test, 2026: common equity as a share of risk-weighted assets")
        src = source("Board of Governors of the Federal Reserve System, press release of 24 June 2026", size=12)
        beat(self,
             "The third part of the net is the cushion itself, and America now tests it every year. The Federal Reserve writes "
             "a severe recession on paper and asks what each "
             f"large bank would lose in it. <bookmark mark='a'/> In June 2026 it ran {N['st_banks']:.0f} banks through it. "
             f"<bookmark mark='b'/> Together they would lose more than {N['st_losses']:.0f} billion dollars, and their capital "
             f"would fall from {N['st_start']:.1f} to {N['st_min']:.1f} per cent of their risk-weighted assets, the loans and "
             "bonds weighted by how risky the rules judge them. <bookmark mark='c'/> Every one stayed above its minimum. In most "
             "years the result sets how much capital each bank must hold above that minimum; this year the Federal Reserve left "
             "the requirements where they were until 2027. The cost of the test is capital that sits unused in good years.",
             base=[hd, src], steps=[bars[0], bars[1], c])

    def ledger(self):
        rows = [["the promise", "what it buys", "what it costs"],
                ["deposit insurance", "no runs by small savers", "premiums; depositors stop watching"],
                ["the lender of last resort", "no fire sales in a panic", "banks count on being rescued"],
                ["capital rules, stress tests", "a thicker cushion", "less lending per dollar of capital"]]
        t = table(rows, col_x=[-6.2, -2.3, 1.6], top=1.6, row_h=0.85, size=17,
                  colors=[None, [DEP, None, None], [CASH, None, None], [EQUITY, None, None]])
        hd = head("The safety net: what each part buys, and what it costs")
        tag = estimate_tag("the film's summary", size=12)
        beat(self,
             "Put the three together. <bookmark mark='a'/> Deposit insurance ends runs by ordinary savers, at the price of "
             "premiums and of depositors who no longer check where their money goes. <bookmark mark='b'/> A central bank that "
             "lends freely ends fire sales, at the price of banks that may take more risk because they expect help. "
             "<bookmark mark='c'/> And capital rules make the cushion thicker, at the price of loans that are a little dearer. "
             "Each patch on the net invites the risk the next patch has to cover. That is why the rules keep changing after "
             "every crisis.",
             base=[hd, t[0], tag], steps=[t[1], t[2], t[3]])
