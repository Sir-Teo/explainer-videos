from __future__ import annotations

from videos.industry.industry43.common import *  # noqa: F403


class Fees(VoiceoverScene):
    def construct(self):
        card(self, 5, "Payments and fees: the other half", "What does a bank earn besides the spread?",
             "Chapter five. Payments and fees. The spread is half the story. The other half is what customers pay a bank "
             "to move, mind and manage their money.", lit=("unit", "dollar"))
        self.split()
        self.lines()
        self.history()
        self.pipes()
        self.why()

    def split(self):
        F = R["fees"]
        bars = vbars([("net interest income", F["jpm_nii"], LOAN, bn(F["jpm_nii"], 0)),
                      ("fees and other income", F["jpm_nonint"], FEE, bn(F["jpm_nonint"], 0))],
                     base_y=-2.5, height=4.0, width=2.2, gap=1.6, x0=-2.4)
        bk = draw.bank_building(2.0, sign="").move_to([4.4, -1.4, 0])
        hd = head("JPMorgan Chase's revenue, 2025")
        src = source("JPMorgan Chase, Form 10-K for 2025 (net interest income; noninterest revenue)", size=12)
        share = 100 * F["jpm_nonint"] / F["jpm_rev"]
        beat(self,
             "Start with the largest American bank. <bookmark mark='a'/> Last year it earned about "
             f"{F['jpm_nii']:.0f} billion dollars from the spread, the interest on its loans and bonds less the interest it paid. "
             f"<bookmark mark='b'/> And it earned another {F['jpm_nonint']:.0f} billion that had nothing to do with the spread: "
             f"{share:.0f} per cent of everything it took in. For the biggest banks, fees are not a sideline. They are the "
             "other half of the business.",
             base=[hd, bk, src], steps=list(bars))

    def lines(self):
        F = R["fees"]
        L = F["jpm_lines"]
        items = [("managing investments", L["asset_management"], FEE, bn(L["asset_management"], 1)),
                 ("advising and underwriting", L["investment_banking"], BOND, bn(L["investment_banking"], 1)),
                 ("lending and deposit fees", L["lending_and_deposits"], DEP, bn(L["lending_and_deposits"], 1)),
                 ("commissions and other fees", L["commissions"], CASH, bn(L["commissions"], 1)),
                 ("cards", L["cards"], RATE, bn(L["cards"], 1)),
                 ("trading and the rest", F["jpm_other"], COST, bn(F["jpm_other"], 1))]
        rows = hbars(items, max_value=36, x0=-0.6, top=2.1, row=0.62, length=5.6, size=16, bar_h=0.36)
        hd = head("Where the other half comes from, JPMorgan Chase, 2025")
        src = source("JPMorgan Chase, Form 10-K for 2025 (noninterest revenue by line)", size=12)
        beat(self,
             "Where does it come from? <bookmark mark='a'/> The largest single fee is for looking after other people's "
             f"savings: about {L['asset_management']:.0f} billion dollars a year, charged as a small slice of the money managed. "
             "<bookmark mark='b'/> Then come the fees a bank charges companies for advice and for selling their shares and bonds, "
             "and the fees on loans and accounts themselves: arranging a credit line, running a company's payroll and payments. "
             "<bookmark mark='c'/> Last, trading for clients and everything else, the business of the next film. Each line is "
             "paid for a service, not for taking a risk on a borrower.",
             base=[hd, rows.axis, src], steps=[rows[:1], rows[1:5], rows[5:]])

    def history(self):
        F = R["fees"]
        sh = F["share"]
        ch = line_chart({"fees and other income": (sh, FEE)}, x=(1985, 2026), y=(20, 50),
                        xticks=[1985, 1995, 2005, 2015, 2025], yticks=[20, 30, 40, 50], xfmt=lambda v: f"{int(v)}",
                        yfmt=lambda v: f"{v:.0f}%", ylabel="share of revenue (net interest income plus noninterest income), all insured banks",
                        width=8.6, height=4.3, center=(-1.2, -0.45))
        pk = marker(ch.ax, F["share_peak_y"], F["share_peak"], f"{F['share_peak']:.0f}%, {F['share_peak_y']}", FEE, side=UP)
        src = source("FDIC Quarterly Banking Profile via FRED (net interest income, total noninterest income); this film's "
                     "calculation", size=12)
        L, Lb = ch.lines, ch.labels
        beat(self,
             f"<bookmark mark='a'/> Across all American banks, fees and other income were a bit under a third of revenue in "
             f"{F['y0']}. <bookmark mark='b'/> The share climbed for two decades, as banks sold mutual funds, insurance, "
             f"mortgages they did not keep and advice, and peaked in {F['share_peak_y']}. Since then it has drifted back to about "
             f"{F['share_last']:.0f} per cent, because when interest rates rose, the spread grew faster than the fees.",
             base=[ch.frame, src], steps=[VGroup(L["fees and other income"], Lb["fees and other income"]), pk])

    def pipes(self):
        F = R["fees"]
        h = draw.hub(10, r=1.7, label="Fed").move_to([-3.6, -0.5, 0])
        c = stat_cards([(f"{F['fw_count']:.0f} million", "Fedwire transfers between banks, 2025", CASH),
                        (f"${F['fw_daily']:.1f} trillion", "moved on an average day", CASH)],
                       y=0.6, size=36, span=6.4)
        c.shift(RIGHT * 3.0)
        note = tx(f"all American deposits, every {F['fw_days']:.0f} business days or so", 17, GREY_A, bold=True).move_to([3.0, -1.9, 0])
        src = source("Federal Reserve Financial Services, Fedwire Funds Service annual statistics; Federal Reserve H.8; this "
                     "film's calculation", size=12)
        beat(self,
             "Underneath the fees runs the plumbing. Every time a customer pays someone at another bank, the two banks settle "
             "in reserves at the central bank, as in chapter three. <bookmark mark='a'/> The Federal Reserve's own wire system "
             f"carried about {F['fw_count']:.0f} million of those transfers last year, <bookmark mark='b'/> worth about "
             f"{F['fw_daily']:.1f} trillion dollars on an average day. <bookmark mark='c'/> At that pace, a sum as large as every "
             "deposit in every American bank passes through it in less than a week. A bank that runs a company's payments "
             "holds that company's cash on the way through, which is one of the cheapest deposits there is.",
             base=[h, src], steps=[c[0], c[1], note])

    def why(self):
        lines = [("a fee does not go bad the way a loan can", PROFIT),
                 ("it needs little of the owners' capital behind it", EQUITY),
                 ("it ties the customer, and the customer's deposits, to the bank", DEP),
                 ("but rivals without a banking licence can offer it too", LOSS)]
        g = VGroup(*[tx(t, 20, c, bold=True) for t, c in lines]).arrange(DOWN, aligned_edge=LEFT, buff=0.42).move_to([0, -0.1, 0])
        beat(self,
             "Why do bankers prize this half? <bookmark mark='a'/> A fee is paid when the service is delivered; it cannot default "
             "three years later. <bookmark mark='b'/> Rules ask for far less capital behind a payment service than behind a loan. "
             "<bookmark mark='c'/> And a company whose payroll runs through a bank keeps its cash there. <bookmark mark='d'/> The "
             "catch is that much of it needs no banking licence: card networks, payment apps and fund managers compete for the "
             "same fees without taking deposits. The spread is the part only a bank can earn. The fees are the part it has to "
             "keep winning.",
             base=[head("Why the other half matters")], steps=list(g))
