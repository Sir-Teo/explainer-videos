from __future__ import annotations

from videos.industry.industry43.common import *  # noqa: F403


class Sheet(VoiceoverScene):
    def construct(self):
        card(self, 2, "The balance sheet", "What does a bank own, and who paid for it?",
             "Chapter two. The balance sheet, which is where a bank's business is written down.", lit=("unit", "make"))
        self.system()
        self.leverage()
        self.deposits()
        self.jpm()
        self.lesson()

    def system(self):
        S = R["sheet"]
        bs = draw.balance_sheet([("loans", round(S["loans"], 1), LOAN), ("everything else", round(S["assets"] - S["loans"], 1), BOND)],
                                [("deposits, debts", round(S["assets"] - S["equity"], 1), DEP), ("equity", round(S["equity"], 1), EQUITY)],
                                w=6.0, h=4.4).move_to([-2.0, -0.3, 0])
        heads = VGroup(tx("what banks own, $ trillion", 16, GREY_A).next_to(bs[0][0], UP, buff=0.15),
                       tx("who paid for it", 16, GREY_A).next_to(bs[0][1], UP, buff=0.15))
        c = VGroup(tx(tn(S["assets"], 1), 36, WHITE, bold=True), tx("assets of all FDIC-insured banks, mid-2026", 15, GREY_A),
                   tx(tn(S["equity"], 2), 36, EQUITY, bold=True), tx("of it their owners' equity", 15, GREY_A)
                   ).arrange(DOWN, aligned_edge=LEFT, buff=0.1).move_to([4.4, 0.2, 0])
        src = source("FDIC Quarterly Banking Profile via FRED (total assets, equity); Federal Reserve H.8 (loans)", size=12)
        beat(self,
             "<bookmark mark='a'/> Here are all of America's insured banks as one. They own "
             f"{S['assets']:.1f} trillion dollars of loans, bonds and cash, about {S['loans']:.0f} trillion of it loans. "
             f"<bookmark mark='b'/> They paid for it mostly with other people's money: deposits and other debts. Only "
             f"{S['equity']:.1f} trillion, a tenth, belongs to the banks' owners.",
             base=[src], steps=[VGroup(bs, heads), c])

    def leverage(self):
        S = R["sheet"]
        lev = S["assets"] / S["equity"]
        sq = VGroup(*[Square(0.8, stroke_color="#0E1117", stroke_width=1, fill_color=DEP if k > 0 else EQUITY, fill_opacity=0.9)
                      for k in range(int(round(lev)))]).arrange(RIGHT, buff=0.12).move_to([0, 0.9, 0])
        bars = VGroup(sq, tx("owners' $1", 15, EQUITY, bold=True).next_to(sq[0], DOWN, buff=0.15),
                      tx(f"borrowed ${int(round(lev)) - 1}", 15, DEP, bold=True).next_to(sq[1:], DOWN, buff=0.15))
        note = VGroup(tx(f"about {lev:.0f} dollars of assets for every dollar of the owners' money", 20, WHITE, bold=True),
                      tx(f"so a loss of {100 / lev:.0f}% of the assets wipes out the equity", 20, LOSS, bold=True)).arrange(DOWN, buff=0.3).move_to([0, -1.5, 0])
        src = source("FDIC Quarterly Banking Profile via FRED; this series' calculation", size=12)
        beat(self,
             f"<bookmark mark='a'/> So for every dollar of their own, banks hold about {lev:.0f} dollars of assets. "
             f"<bookmark mark='b'/> That is the whole trade. It multiplies the owners' returns, and it means that losing one dollar "
             f"in {lev:.0f} of what the bank owns loses everything the owners put in. A family that buys a house with a tenth "
             "down is in the same position: if the price falls by a tenth, its whole stake is gone.",
             base=[src], steps=[bars, note])

    def deposits(self):
        S = R["sheet"]
        inst = S["inst"]
        ch = line_chart({"insured banks and savings institutions": ({k: v / 1e3 for k, v in inst.items()}, DEP)}, x=(1984, 2027), y=(0, 20),
                        xticks=[1984, 1994, 2004, 2014, 2024], yticks=[0, 5, 10, 15, 20], xfmt=lambda v: f"{int(v)}", yfmt=lambda v: f"{v:.0f}k",
                        ylabel="number of FDIC-insured institutions, thousands", width=8.6, height=4.3, center=(-1.2, -0.45))
        src = source("FDIC Quarterly Banking Profile via FRED (number of institutions reporting)", size=12)
        L, Lb = ch.lines, ch.labels
        beat(self,
             f"<bookmark mark='a'/> And they are fewer every year: {S['inst0']:,.0f} insured institutions in 1984, "
             f"{S['inst_last']:,.0f} today. Some failed; far more were bought. Much of what it costs to run a bank, its systems, "
             "its compliance with the rules and its brand, does not grow with its size, which is one reason the bigger ones "
             "have kept buying the smaller.",
             base=[ch.frame, src], steps=[VGroup(L["insured banks and savings institutions"], Lb["insured banks and savings institutions"])])

    def jpm(self):
        S = R["sheet"]
        c = stat_cards([(tn(S["jpm_dep"] / 1e3, 2), "JPMorgan Chase's average deposits, 2025", DEP),
                        (f"{S['jpm_ltd']}%", "its loans as a share of its deposits", LOAN),
                        (tn(S["deposits"], 1), "deposits at all American commercial banks, October 2026", DEP)], y=0.4, size=40, span=12)
        bk = draw.bank_building(2.4, sign="BANK").move_to([0, -2.4, 0])
        src = source("JPMorgan Chase, Form 10-K for 2025; Federal Reserve H.8 via FRED", size=12)
        beat(self,
             f"<bookmark mark='a'/> The largest American bank held about {S['jpm_dep'] / 1e3:.1f} trillion dollars of deposits last "
             f"year, <bookmark mark='b'/> and lent out only {S['jpm_ltd']} per cent of them; the rest sits in bonds, cash and the "
             f"central bank. <bookmark mark='c'/> American banks as a whole hold {S['deposits']:.1f} trillion dollars of deposits. "
             "Deposits are the raw material, and the cheapest one a bank can get.",
             base=[bk, src], steps=list(c))

    def lesson(self):
        lines = [("a bank owns loans and bonds, paid for mostly with deposits", DEP),
                 ("its owners' equity is about a tenth of what it owns", EQUITY),
                 ("so a small loss on the assets is a large loss to the owners", LOSS),
                 ("and there are fewer banks every year", STOCK)]
        g = VGroup(*[tx(t, 20, c, bold=True) for t, c in lines]).arrange(DOWN, aligned_edge=LEFT, buff=0.42).move_to([0, -0.1, 0])
        tag = estimate_tag("this series' reading", size=12)
        beat(self,
             "Four things to keep from this balance sheet. <bookmark mark='a'/> A bank owns loans and bonds, paid for mostly "
             "with deposits. <bookmark mark='b'/> Its owners' money is about a tenth of what it owns, <bookmark mark='c'/> so a "
             "small loss on the assets is a large loss to the owners. <bookmark mark='d'/> And there are fewer banks every "
             "year.",
             base=[head("The balance sheet"), tag], steps=list(g))
