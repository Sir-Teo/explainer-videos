from __future__ import annotations

from videos.industry.industry45.common import *  # noqa: F403


class Life(VoiceoverScene):
    def construct(self):
        card(self, 8, "Life insurance: a balance-sheet business", "What does a life insurer actually do with your money?",
             "Chapter eight. Life insurance and annuities: promises that run for decades.", lit=("make", "dollar"))
        self.promise()
        self.sheet()
        self.income()
        self.match()
        self.lesson()

    def promise(self):
        line = NumberLine(x_range=[30, 90, 10], length=10, include_numbers=False, color=GREY_B).move_to([0, -0.2, 0])
        ages = VGroup(*[tx(f"age {a}", 14, GREY_A).next_to(line.n2p(a), DOWN, buff=0.2) for a in (30, 50, 70, 90)])
        pay = VGroup(*[Arrow(line.n2p(a) + UP * 1.2, line.n2p(a) + UP * 0.1, color=PREM, buff=0, stroke_width=3) for a in range(32, 66, 4)])
        pl = tx("premiums or savings paid in, for decades", 16, PREM, bold=True).next_to(pay, UP, buff=0.1)
        out = VGroup(*[Arrow(line.n2p(a) + DOWN * 0.1, line.n2p(a) + DOWN * 1.2, color=LIFE, buff=0, stroke_width=3) for a in range(66, 90, 3)])
        ol = tx("an income, or a sum at death, decades later", 16, LIFE, bold=True).next_to(out, DOWN, buff=0.5)
        tag = estimate_tag("an illustration", size=12)
        beat(self,
             "Life insurance stretches the float over a lifetime. <bookmark mark='a'/> A customer pays premiums, or hands over "
             "savings, for decades. <bookmark mark='b'/> The insurer promises a sum at death, or an income for life, starting "
             "decades later. In between, the insurer must invest the money so that it is there when the promise falls due.",
             base=[line, ages, tag], steps=[VGroup(pay, pl), VGroup(out, ol)])

    def sheet(self):
        Lf = R["life"]
        bs = draw.balance_sheet([("investments", round(Lf["invest"]), LIFE), ("other assets", round(Lf["assets"] - Lf["invest"]), GREY_B)],
                                [("owed to others", round(Lf["assets"] - Lf["equity"]), PREM), ("equity", round(Lf["equity"]), PROFIT)],
                                w=6.0, h=4.4).move_to([-2.2, -0.3, 0])
        hd = tx("MetLife, 31 December 2025, $ billion", 16, GREY_A).next_to(bs, UP, buff=0.2)
        c = VGroup(tx(bn(Lf["assets"], 0), 36, WHITE, bold=True), tx("total assets", 15, GREY_A),
                   tx(bn(Lf["equity"], 1), 36, PROFIT, bold=True), tx("its shareholders' equity", 15, GREY_A),
                   tx(f"{Lf['lev']:.0f} to 1", 36, STOCK, bold=True), tx("assets for each dollar of equity", 15, GREY_A)
                   ).arrange(DOWN, aligned_edge=LEFT, buff=0.08).move_to([4.2, 0.0, 0])
        src = source("MetLife, Form 10-K for 2025", size=12)
        beat(self,
             f"<bookmark mark='a'/> So a life insurer looks like a bank. MetLife owns {Lf['assets']:.0f} billion dollars of "
             f"assets, {Lf['invest']:.0f} billion of them investments, almost all of it owed to its customers. "
             f"<bookmark mark='b'/> Its shareholders' equity is {Lf['equity']:.1f} billion: about {Lf['lev']:.0f} dollars of "
             "assets for each dollar of its own, more leverage than the banks of Part 43.",
             base=[src], steps=[VGroup(bs, hd), c])

    def income(self):
        Lf = R["life"]
        items = [("premiums", Lf["prem"], PREM, bn(Lf["prem"], 1)), ("net investment income", Lf["nii"], LIFE, bn(Lf["nii"], 1))]
        rows = hbars(items, max_value=55, x0=0.0, top=1.2, row=1.1, length=6.0, size=18, bar_h=0.6)
        hd = tx("MetLife's revenue, 2025", 22, WHITE, bold=True).to_edge(UP, buff=0.7)
        note = tx("a life insurer is paid as much for investing as for insuring", 18, STOCK, bold=True).move_to([0, -1.6, 0])
        src = source("MetLife, Form 10-K for 2025", size=12)
        beat(self,
             f"<bookmark mark='a'/> Last year MetLife took in {Lf['prem']:.0f} billion dollars of premiums <bookmark mark='b'/> "
             f"and earned {Lf['nii']:.1f} billion on its investments. <bookmark mark='c'/> In this series' reading, a life "
             "insurer is as much an investment business as an insurer: its profit is the gap between what its investments earn "
             "and what it has promised its customers.",
             base=[rows.axis, hd, src], steps=[rows[0], rows[1], note])

    def match(self):
        g = VGroup(tx("the risks of a promise that runs for decades", 20, GREY_A, bold=True),
                   tx("rates fall: the investments earn less than was promised", 18, CLAIM, bold=True),
                   tx("people live longer than expected: annuities cost more", 18, EXP, bold=True),
                   tx("so the insurer buys bonds as long as its promises", 18, LIFE, bold=True),
                   tx("and private equity firms now buy life insurers for their float (Part 47)", 18, STOCK, bold=True)
                   ).arrange(DOWN, aligned_edge=LEFT, buff=0.3).move_to([0, 0.1, 0])
        tag = estimate_tag("this series' reading", size=12)
        beat(self,
             "<bookmark mark='a'/> That gap is exposed to three things. <bookmark mark='b'/> If interest rates fall for years, "
             "new investments earn less than was promised. <bookmark mark='c'/> If customers live longer than expected, "
             "annuities cost more. <bookmark mark='d'/> So life insurers buy long bonds to match long promises, the reverse of "
             "Silicon Valley Bank's mistake. <bookmark mark='e'/> And, in this series' reading, because that float is so large and "
             "so patient, private equity firms have been buying life insurers to manage it, the subject of Part 47.",
             base=[tag], steps=[g[0], g[1], g[2], g[3], g[4]])

    def lesson(self):
        lines = [("a life insurer holds savings for decades", LIFE),
                 ("its balance sheet is mostly customers' money", PREM),
                 ("it earns the gap between investment returns and promises", STOCK),
                 ("its risks are falling rates and longer lives", CLAIM)]
        g = VGroup(*[tx(t, 20, c, bold=True) for t, c in lines]).arrange(DOWN, aligned_edge=LEFT, buff=0.42).move_to([0, -0.1, 0])
        tag = estimate_tag("this series' reading", size=12)
        beat(self,
             "So: <bookmark mark='a'/> a life insurer holds savings for decades. <bookmark mark='b'/> Its balance sheet is mostly "
             "its customers' money. <bookmark mark='c'/> It earns the gap between what its investments return and what it has "
             "promised. <bookmark mark='d'/> And its risks are falling rates and longer lives.",
             base=[head("Life insurance"), tag], steps=list(g))
