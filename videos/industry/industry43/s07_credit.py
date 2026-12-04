from __future__ import annotations

from videos.industry.industry43.common import *  # noqa: F403


class Credit(VoiceoverScene):
    def construct(self):
        card(self, 6, "Credit: the losses that come later", "What does a bank's product really cost?",
             "Chapter six. Credit. A bank's main cost is the money it lends and never gets back, and it learns that cost late.",
             lit=("make", "change"))
        self.story()
        self.history()
        self.late()
        self.provisions()
        self.cards()
        self.lesson()

    def story(self):
        loan = VGroup(draw.house(1.2, color=LOAN), tx("a loan: money now, repaid over years", 16, LOAN, bold=True)).arrange(DOWN, buff=0.15).move_to([-4.2, 0.4, 0])
        years = VGroup(*[VGroup(Square(0.62, stroke_color=GREY_B, stroke_width=1.5, fill_color=(EQUITY if k < 3 else (LOSS if k == 3 else EQUITY)),
                                       fill_opacity=0.35), tx(f"yr {k + 1}", 12, GREY_A)).arrange(DOWN, buff=0.08) for k in range(6)]
                       ).arrange(RIGHT, buff=0.22).move_to([2.0, 0.6, 0])
        note = VGroup(tx("most borrowers repay every instalment", 17, EQUITY, bold=True),
                      tx("a few stop: that money is lost, and the bank 'charges it off'", 17, LOSS, bold=True)
                      ).arrange(DOWN, aligned_edge=LEFT, buff=0.22).move_to([1.6, -1.7, 0])
        tag = estimate_tag("an illustration", size=12)
        beat(self,
             "<bookmark mark='a'/> When a bank lends, it hands over money now against promises spread over years. "
             "<bookmark mark='b'/> Each year the borrower pays some back, with interest. <bookmark mark='c'/> Most borrowers pay "
             "every instalment. A few stop, and what they still owe is lost. The bank writes it off its books; bankers say it "
             "charges it off.",
             base=[tag], steps=[loan, years, note])

    def history(self):
        C = R["credit"]
        co = {k: v for k, v in C["co"].items()}
        ch = line_chart({"net charge-offs, % of loans a year": (co, LOSS)}, x=(1985, 2027), y=(0, 3.5),
                        xticks=[1985, 1990, 1995, 2000, 2005, 2010, 2015, 2020, 2025], yticks=[0, 0.5, 1, 1.5, 2, 2.5, 3, 3.5],
                        xfmt=lambda v: f"{int(v)}", yfmt=lambda v: f"{v:.1f}%", ylabel="all American commercial banks, quarterly, annual rate",
                        width=8.8, height=4.3, center=(-1.0, -0.45))
        pk = marker(ch.ax, C["co_peak_t"], C["co_peak"], f"{C['co_peak']:.2f}%, end of 2009", LOSS)
        get("nb43.recessions")
        recs = VGroup()
        for a, b in RECESSIONS:
            x0, x1 = ch.ax.c2p(a, 0)[0], ch.ax.c2p(b, 0)[0]
            recs.add(Rectangle(width=max(x1 - x0, 0.06), height=4.3, stroke_width=0, fill_color=GREY_B, fill_opacity=0.12).move_to([(x0 + x1) / 2, -0.45, 0]))
        src = source("Federal Reserve, charge-off rate on all loans, all commercial banks (CORALACBN), via FRED; grey: NBER recessions", size=12)
        L, Lb = ch.lines, ch.labels
        beat(self,
             "<bookmark mark='a'/> Here is that cost for all American banks since 1985: the share of their loans charged off "
             "each year. In most years it is under one per cent. <bookmark mark='b'/> In the worst years it is three times "
             f"that. At the end of 2009 it reached {C['co_peak']:.2f} per cent, the worst on this record. In the latest "
             f"quarter it was {C['co_last']:.2f}.",
             base=[ch.frame, recs, src], steps=[VGroup(L["net charge-offs, % of loans a year"], Lb["net charge-offs, % of loans a year"]), pk])

    def late(self):
        C = R["credit"]
        dq = {k: v for k, v in C["dq"].items()}
        co = {k: v for k, v in C["co"].items()}
        ch = line_chart({"loans 30 days or more past due": (dq, STOCK), "loans charged off": (co, LOSS)}, x=(2004, 2014), y=(0, 8),
                        xticks=[2004, 2006, 2008, 2010, 2012, 2014], yticks=[0, 2, 4, 6, 8], xfmt=lambda v: f"{int(v)}",
                        yfmt=lambda v: f"{v:.0f}%", ylabel="all commercial banks, % of loans", width=8.6, height=4.3, center=(-1.2, -0.45))
        src = source("Federal Reserve, delinquency (DRALACBN) and charge-off (CORALACBN) rates on all loans, via FRED", size=12)
        L, Lb = ch.lines, ch.labels
        peak_dq = max((v, k) for k, v in dq.items() if 2004 <= k <= 2014)
        beat(self,
             "The losses also arrive in a fixed order. <bookmark mark='a'/> First borrowers fall behind: in the crisis, loans "
             f"thirty days or more overdue rose from under two per cent to {peak_dq[0]:.1f}. <bookmark mark='b'/> Months later "
             "the bank gives up on some of them and charges them off. By the time a loss shows in the accounts, the loan was "
             "usually made years before, in the good times.",
             base=[ch.frame, src], steps=[VGroup(L["loans 30 days or more past due"], Lb["loans 30 days or more past due"]),
                                          VGroup(L["loans charged off"], Lb["loans charged off"])])

    def provisions(self):
        C = R["credit"]
        pv = {k: v for k, v in C["prov"].items() if k >= 2005}
        ch = line_chart({"provisions for credit losses": (pv, LOSS)}, x=(2005, 2027), y=(-75, 300), xticks=[2005, 2010, 2015, 2020, 2025],
                        yticks=[-50, 0, 100, 200, 300], xfmt=lambda v: f"{int(v)}", yfmt=lambda v: f"${v:.0f}bn",
                        ylabel="all FDIC-insured banks, quarterly, annual rate, $bn", width=8.6, height=4.3, center=(-1.2, -0.45))
        hi = max(pv, key=pv.get)
        c20 = max((v, k) for k, v in pv.items() if 2020 <= k < 2021)
        m1 = marker(ch.ax, hi, pv[hi], f"${pv[hi]:.0f}bn", LOSS)
        m2 = marker(ch.ax, c20[1], c20[0], f"2020: ${c20[0]:.0f}bn, set aside before the losses came", STOCK)
        neg = min((v, k) for k, v in pv.items())
        m3 = marker(ch.ax, neg[1], neg[0], f"{int(neg[1])}: released, -${-neg[0]:.0f}bn", EQUITY, side=DOWN)
        zero = DashedLine(ch.ax.c2p(2005, 0), ch.ax.c2p(2027, 0), color=GREY_B, stroke_width=1.2)
        src = source("FDIC Quarterly Banking Profile via FRED (provision for loan and lease losses, times four)", size=12)
        L, Lb = ch.lines, ch.labels
        beat(self,
             "So banks set money aside in advance, as a cost in each year's accounts: a provision for the losses they expect. "
             f"<bookmark mark='a'/> At the end of {int(hi)} American banks were setting aside at a rate of about {pv[hi]:.0f} "
             "billion dollars a year. <bookmark mark='b'/> In the spring of 2020 they set aside a great deal at once, for losses "
             "that, in the event, mostly did not come. <bookmark mark='c'/> So in 2021 they released it: provisions went below "
             "zero, and the money set aside flowed back into profits. Today's rules, called current expected credit losses, "
             "ask American banks to book their estimate of a loan's lifetime losses when they make it: the cost is guessed up "
             "front, and corrected later.",
             base=[ch.frame, zero, src], steps=[VGroup(L["provisions for credit losses"], Lb["provisions for credit losses"], m1), m2, m3])

    def cards(self):
        C = R["credit"]
        items = [("JPMorgan Chase, all loans", C["nco_rate"], LOAN, f"{C['nco_rate']:.2f}%"),
                 ("its credit cards", C["card"], LOSS, f"{C['card']:.2f}%")]
        rows = hbars(items, max_value=4, x0=-0.4, top=1.2, row=1.1, length=5.6, size=19, bar_h=0.62)
        c = stat_cards([(bn(C["nco"], 1), "JPMorgan's net charge-offs, 2025", LOSS), (bn(C["provision"], 1), "its provision for credit losses", STOCK)],
                       y=-1.9, size=34, span=9)
        src = source("JPMorgan Chase, Form 10-K for 2025", size=12)
        beat(self,
             f"<bookmark mark='a'/> The largest bank charged off {C['nco_rate']:.2f} per cent of its loans last year. "
             f"<bookmark mark='b'/> On credit cards it was {C['card']:.2f} per cent. Cards lose far more, and charge far higher "
             "interest to pay for it: the price of a loan is mostly the price of its expected losses. <bookmark mark='c'/> In "
             f"money, {C['nco']:.1f} billion dollars written off, and {C['provision']:.1f} billion set aside.",
             base=[rows.axis, src], steps=[rows[0], rows[1], c])

    def lesson(self):
        lines = [("a bank's main cost is the loans it never gets back", LOSS),
                 ("most years under one per cent, bad years three times that", STOCK),
                 ("the losses come late: overdue first, charged off later", LOAN),
                 ("so a bank prices each loan by its expected loss", PROFIT)]
        g = VGroup(*[tx(t, 20, c, bold=True) for t, c in lines]).arrange(DOWN, aligned_edge=LEFT, buff=0.42).move_to([0, -0.1, 0])
        tag = estimate_tag("this series' reading", size=12)
        beat(self,
             "Credit, in short. <bookmark mark='a'/> A bank's main cost is the money it never gets back. "
             "<bookmark mark='b'/> In most years that is under one per cent of its loans, and in the worst, three times that. "
             "<bookmark mark='c'/> The losses come late: borrowers fall behind first, and are written off later. "
             "<bookmark mark='d'/> That is why a bank prices each loan by what it expects to lose, and why a bank that prices "
             "badly finds out years too late.",
             base=[head("Credit"), tag], steps=list(g))
