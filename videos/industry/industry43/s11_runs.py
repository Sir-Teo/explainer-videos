from __future__ import annotations

from videos.industry.industry43.common import *  # noqa: F403


class Runs(VoiceoverScene):
    def construct(self):
        card(self, 9, "Runs: why it ends in a day", "Why does everyone take their money out at once?",
             "Chapter nine. Runs. Why, when a bank is in doubt, its depositors all leave at once.", lit=("moat", "change"))
        self.counter()
        self.paid()
        self.insured()
        self.speed()
        self.uninsured()
        self.bagehot()
        self.lesson()

    def _line(self, paid, n=20):
        g = VGroup()
        for k, p in enumerate(paid):
            col = EQUITY if p >= 0.999 else (STOCK if p > 0 else LOSS)
            g.add(draw.person(0.55, color=col))
        g.arrange(RIGHT, buff=0.12).move_to([0.9, -0.2, 0])
        return g

    def counter(self):
        Q = R["runs"]
        bk = draw.bank_building(1.8).move_to([-5.6, -0.1, 0])
        ppl = self._line([1.0] * 20).set_color(DEP)
        note = VGroup(tx(f"the bank holds {Q['cash']:.0f} of cash for each 100 of deposits", 17, CASH, bold=True),
                      tx("the rest is in loans and bonds, which take time to sell", 17, LOAN, bold=True)
                      ).arrange(DOWN, aligned_edge=LEFT, buff=0.2).move_to([0.9, 1.8, 0])
        tag = estimate_tag("the Works: twenty depositors, each with 5 of the bank's 100 of deposits", size=12)
        beat(self,
             f"<bookmark mark='a'/> Here is a bank with a hundred of deposits. It keeps about {Q['cash']:.0f} as cash; the rest "
             "is lent out or in bonds, which is the point of a bank. <bookmark mark='b'/> Twenty depositors each own a twentieth "
             "of its deposits. On a normal day a few take some money out and others put some in, and the cash covers it.",
             base=[bk, tag], steps=[note, ppl])

    def paid(self):
        Q = R["runs"]
        bk = draw.bank_building(1.8).move_to([-5.6, -0.1, 0])
        calm = self._line(Q["calm"])
        run = self._line(Q["queue"])
        labs = VGroup(*[tx(f"{100 * p:.0f}%", 11, (EQUITY if p >= 0.999 else (STOCK if p > 0 else LOSS))).next_to(m, DOWN, buff=0.08)
                        for m, p in zip(run, Q["queue"])])
        first = tx("first at the counter: paid in full", 16, EQUITY, bold=True).next_to(run[0], UP, buff=0.5, aligned_edge=LEFT)
        last = tx("last: paid nothing", 16, LOSS, bold=True).next_to(run[-1], UP, buff=0.5, aligned_edge=RIGHT)
        tag = estimate_tag(f"the Works: assets sold in a hurry fetch {100 * (1 - Q['fire_sale']):.0f}% of their value", size=12)
        n_full = sum(1 for p in Q["queue"] if p >= 0.999)
        beat(self,
             "<bookmark mark='a'/> Now suppose all twenty want their money the same morning. If the bank could sell everything "
             "at its full value, it could pay them all. <bookmark mark='b'/> But assets sold in a hurry fetch less: here "
             f"{100 * (1 - Q['fire_sale']):.0f} cents on the dollar. The bank pays in order until the money runs out. The first "
             f"{n_full} are paid in full; <bookmark mark='c'/> the last are not. So every depositor who thinks the others might "
             "run should run first. A bank that was sound can be broken by the fear that it is not.",
             base=[bk, tag], steps=[calm, VGroup(run, labs), VGroup(first, last)])

    def insured(self):
        Q = R["runs"]
        bk = draw.bank_building(1.8).move_to([-5.6, -0.1, 0])
        ins = self._line(Q["insured"])
        note = VGroup(tx("with deposit insurance, the last in line is paid too", 18, EQUITY, bold=True),
                      tx("so there is no reason to be first", 18, EQUITY, bold=True)).arrange(DOWN, aligned_edge=LEFT, buff=0.15).move_to([0.9, 1.8, 0])
        tag = estimate_tag("the Works", size=12)
        beat(self,
             "<bookmark mark='a'/> That is why governments insure deposits. If the last in line is paid in full whatever "
             "happens, nobody needs to be first, and the run never starts. <bookmark mark='b'/> In America the Federal Deposit "
             "Insurance Corporation, the FDIC, insures "
             f"{get('fd43.limit'):,.0f} dollars per depositor at each bank, for each kind of account, and most families' savings "
             "sit below that.",
             base=[bk, tag], steps=[ins, note])

    def speed(self):
        Q = R["runs"]
        items = [(f"Wachovia, 2008: over {Q['wachovia_days']:.0f} days", Q["wachovia"], STOCK, bn(Q["wachovia"], 0)),
                 (f"Washington Mutual, 2008: over {Q['wamu_days']:.0f} days", Q["wamu"], STOCK, bn(Q["wamu"], 0)),
                 ("Silicon Valley Bank, 9 March 2023: one day", Q["outflow"], LOSS, f"over {bn(Q['outflow'], 0)}"),
                 ("expected the next day", Q["expected"], LOSS, f"over {bn(Q['expected'], 0)}")]
        rows = hbars(items, max_value=110, x0=0.6, top=1.6, row=0.95, length=5.4, size=17, bar_h=0.55)
        hd = tx("Deposits withdrawn in a run", 22, WHITE, bold=True).to_edge(UP, buff=0.7)
        src = source("Federal Reserve review of the supervision of Silicon Valley Bank, 28 April 2023", size=12)
        beat(self,
             "And runs have become fast. <bookmark mark='a'/> When Wachovia failed in 2008, about "
             f"{Q['wachovia']:.0f} billion dollars left over {Q['wachovia_days']:.0f} days. <bookmark mark='b'/> At Washington "
             f"Mutual, {Q['wamu']:.0f} billion over {Q['wamu_days']:.0f} days. <bookmark mark='c'/> Silicon Valley Bank lost more "
             f"than {Q['outflow']:.0f} billion in a single day, <bookmark mark='d'/> and expected {Q['expected']:.0f} billion more "
             f"the next: together, the Federal Reserve reckoned, about {Q['share']:.0f} per cent of its deposits. Its customers "
             "were mostly start-ups and the funds that backed them: a close-knit crowd who could move money from a phone.",
             base=[rows.axis, hd, src], steps=list(rows))

    def uninsured(self):
        Q = R["runs"]
        ring = VGroup()
        n = 50
        k_un = round(n * Q["uninsured"] / 100)
        for i in range(n):
            ring.add(Square(0.34, stroke_width=0, fill_color=LOSS if i < k_un else EQUITY, fill_opacity=0.9))
        ring.arrange_in_grid(rows=5, cols=10, buff=0.08).move_to([-2.6, -0.2, 0])
        c = VGroup(tx(f"{Q['uninsured']:.0f}%", 54, LOSS, bold=True), tx("of Silicon Valley Bank's deposits were above", 16, GREY_A),
                   tx("the insurance limit at the end of 2022", 16, GREY_A)).arrange(DOWN, aligned_edge=LEFT, buff=0.1).move_to([3.4, 0.0, 0])
        src = source("Federal Reserve review of the supervision of Silicon Valley Bank, 28 April 2023", size=12)
        beat(self,
             "<bookmark mark='a'/> Above all, almost none of its money was insured. <bookmark mark='b'/> At the end of 2022 about "
             f"{Q['uninsured']:.0f} per cent of its deposits were above the insurance limit: company payrolls and investors' "
             "cash, in accounts of millions. Every one of those depositors had a reason to be first in line.",
             base=[src], steps=[ring, c])

    def bagehot(self):
        q1 = quote(["'the best way ... to deal with a drain arising from internal discredit,", "is to lend freely.'"],
                   "Walter Bagehot, Lombard Street, 1873", size=20).move_to([0, 1.8, 0])
        get("bg43.freely")
        r1 = tx("'First. That these loans should only be made at a very high rate of interest'", 16, STOCK).move_to([0, 0.0, 0])
        get("bg43.rule1")
        r2 = tx("'Secondly. That at this rate these advances should be made on all good banking securities'", 16, STOCK).move_to([0, -0.8, 0])
        get("bg43.rule2")
        note = tx("12 March 2023: all depositors protected; loans against bonds valued at par", 17, EQUITY, bold=True).to_edge(DOWN, buff=1.0)
        get("fr43.btfp")
        src = source("Walter Bagehot, Lombard Street (1873); Federal Reserve press release of 12 March 2023", size=12)
        beat(self,
             "The other cure is a hundred and fifty years old. <bookmark mark='a'/> Bagehot argued that when depositors panic, "
             "the central bank should lend freely. <bookmark mark='b'/> At a high rate of interest, so that only banks in real "
             "need borrow. <bookmark mark='c'/> And against any good security, so that a sound bank can turn its loans and bonds "
             "into cash without selling them in a hurry. <bookmark mark='d'/> Then the last depositor in line is paid, and the "
             "reason to run disappears. Two days after Silicon Valley Bank closed, the American authorities did both: they "
             "protected all its depositors, insured or not, and opened a new lending programme against bonds valued at par, "
             "their full face value.",
             base=[src], steps=[q1, r1, r2, note])

    def lesson(self):
        lines = [("a bank cannot pay everyone at once, by design", CASH),
                 ("so fear that others will run makes everyone run", LOSS),
                 ("deposit insurance removes the reason to be first", EQUITY),
                 ("a central bank lending freely removes the fire sale", DEP)]
        g = VGroup(*[tx(t, 20, c, bold=True) for t, c in lines]).arrange(DOWN, aligned_edge=LEFT, buff=0.42).move_to([0, -0.1, 0])
        tag = estimate_tag("this series' reading", size=12)
        beat(self,
             "Why does it end in a day? <bookmark mark='a'/> Because a bank cannot pay everyone at once; that is what it is "
             "for. <bookmark mark='b'/> Once depositors fear that others will run, each one's best move is to run first. "
             "<bookmark mark='c'/> Deposit insurance takes away the reason to be first, <bookmark mark='d'/> and a central bank "
             "that lends freely takes away the fire sale, the forced selling at any price.",
             base=[head("Runs"), tag], steps=list(g))
