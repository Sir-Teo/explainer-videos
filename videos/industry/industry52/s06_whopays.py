from __future__ import annotations

from videos.industry.industry52.common import *  # noqa: F403


class Whopays(VoiceoverScene):
    def construct(self):
        card(self, 5, "Who pays", "When the states pay less, who pays more?",
             "Chapter five. Who pays: the states, the federal government, families, and students' future selves.", lit=("dollar", "change"))
        self.states()
        self.nominal()
        self.loans()
        self.borrowers()
        self.abroad()
        self.lesson()

    def states(self):
        W = R["whopays"]
        items = [(f"{y - 1}-{str(y)[2:]}", W["sa_real"][y], STATE, usd(W["sa_real"][y])) for y in sorted(W["sa_real"])]
        bars = vbars(items, base_y=-2.2, height=3.6, width=1.1, gap=0.5, max_value=7500, size=15)
        hd = tx(f"State appropriations per public college student, {max(W['sa_real']) - 1}-{str(max(W['sa_real']))[2:]} dollars", 21, WHITE, bold=True).to_edge(UP, buff=0.5)
        src = source("NCES, Digest of Education Statistics 2023, Tables 333.10 and 303.10; BLS CPI via FRED; this series' arithmetic", size=12)
        sr = W["sa_real"]
        beat(self,
             f"<bookmark mark='a'/> States pay for public colleges out of taxes. In 2007-08 they paid about {sr[2008]:,.0f} "
             "dollars per student, in today's money. <bookmark mark='b'/> After the financial crisis that fell by more than a "
             "quarter, and tuition rose to fill the gap. <bookmark mark='c'/> By 2021-22 the states had restored most of the "
             "cut, but tuition did not come back down.",
             base=[hd, src], steps=[bars[0], bars[1], bars[2:]])

    def nominal(self):
        W = R["whopays"]
        sa, sr = W["sa"], W["sa_real"]
        items = [(f"{y - 1}-{str(y)[2:]}", sa[y], GREY_B, usd(sa[y])) for y in sorted(sa)]
        bars = vbars(items, base_y=-2.2, height=3.6, width=1.1, gap=0.5, max_value=7500, size=15)
        hd = tx("The same, in dollars of each year", 21, WHITE, bold=True).to_edge(UP, buff=0.5)
        src = source("NCES, Digest of Education Statistics 2023, Tables 333.10 and 303.10; this series' arithmetic", size=12)
        beat(self,
             "<bookmark mark='a'/> In the dollars of each year, the story sounds different. <bookmark mark='b'/> The fall "
             f"looks smaller, <bookmark mark='c'/> and by 2021-22 the payment per student, about {sa[2022]:,.0f} dollars, is a "
             "record. A state budget can say it pays more than ever, and be right, while per student and after inflation it "
             "pays less than before the crisis.",
             base=[hd, src], steps=[bars[0], bars[1], bars[2:]])

    def loans(self):
        W = R["whopays"]
        ser = {"student loans outstanding": (W["loans"], LOAN)}
        ch = line_chart(ser, x=(2006, 2025), y=(0, 2.0), xticks=[2006, 2010, 2015, 2020, 2025], yticks=[0, 0.5, 1.0, 1.5, 2.0],
                        xfmt=lambda v: f"{int(v)}", yfmt=lambda v: f"${v:.1f}tn", ylabel="owned and securitized, US$ trillion", width=8.0,
                        height=3.8, center=(-1.4, -0.45))
        L, Lb = ch.lines, ch.labels
        src = source("Federal Reserve, G.19 consumer credit: student loans owned and securitized, via FRED", size=12)
        k = sorted(W["loans"])
        beat(self,
             "<bookmark mark='a'/> The rest is borrowed, mostly from the federal government. Student loans outstanding grew "
             f"from {W['loans'][k[0]]:.2f} trillion dollars in 2006 to {W['loans'][k[-1]]:.2f} trillion by the end of 2024: a "
             "student pays for a degree with the earnings of the person they will become.",
             base=[ch.frame, src], steps=[VGroup(L["student loans outstanding"], Lb["student loans outstanding"])])

    def borrowers(self):
        W = R["whopays"]
        items = [("for-profit colleges: borrow", W["loan_fp"], LOAN, f"{W['loan_fp']:.0f}%, average {usd(W['loan_fp_avg'])}"),
                 ("private non-profit colleges: borrow", W["loan_np"], LOAN, f"{W['loan_np']:.0f}%, average {usd(W['loan_np_avg'])}"),
                 ("all colleges: borrow", W["loan_all"], LOAN, f"{W['loan_all']:.0f}%")]
        rows = hbars(items, max_value=100, x0=0.8, top=1.2, row=1.0, length=4.4, size=17, bar_h=0.55)
        hd = tx("New full-time students taking a student loan, 2022-23", 22, WHITE, bold=True).to_edge(UP, buff=0.6)
        src = source("NCES, Digest of Education Statistics 2024, Table 331.20", size=12)
        beat(self,
             f"<bookmark mark='a'/> Who borrows? At for-profit colleges, {W['loan_fp']:.0f} per cent of new full-time students "
             "took a loan in 2022-23. <bookmark mark='b'/> At private non-profits, about half. <bookmark mark='c'/> Across "
             "all colleges, fewer than two in five, down from more than two in five just before the pandemic.",
             base=[rows.axis, hd, src], steps=list(rows))

    def abroad(self):
        g = VGroup(tx("other ways to pay", 22, WHITE, bold=True),
                   tx("England and Australia: loans repaid as a share of income, only above a threshold", 18, STATE),
                   tx("Germany and the Nordic countries: little or no tuition, paid by taxes", 18, AID),
                   tx("America: grants, state money, family savings and loans with income-driven plans", 18, COLLEGE)
                   ).arrange(DOWN, aligned_edge=LEFT, buff=0.3).move_to([0, 0.2, 0])
        for m in g:
            fit(m)
        tag = estimate_tag("this series' map; no figures shown", size=12)
        beat(self,
             "<bookmark mark='a'/> Other countries split the bill differently. <bookmark mark='b'/> England and Australia "
             "lend the tuition and collect it as a share of the graduate's income, only above a threshold, so a graduate who "
             "earns little repays little. <bookmark mark='c'/> Germany and the Nordic countries charge little or nothing and "
             "pay from taxes. <bookmark mark='d'/> America mixes grants, state money, family savings and loans.",
             base=[tag], steps=list(g))

    def lesson(self):
        lines = [("when states cut, tuition rose, and did not fall back", STATE),
                 ("students borrow against their future earnings", LOAN),
                 ("for-profit students borrow most", OUT),
                 ("in this series' reading, cheap federal loans let prices rise", COLLEGE)]
        g = VGroup(*[tx(t, 20, c, bold=True) for t, c in lines]).arrange(DOWN, aligned_edge=LEFT, buff=0.42).move_to([0, -0.1, 0])
        tag = estimate_tag("this series' reading; the evidence on the last line is debated", size=12)
        beat(self,
             "So: <bookmark mark='a'/> when states cut, tuition rose, and did not fall back when they restored. "
             "<bookmark mark='b'/> Students borrow against their future earnings, <bookmark mark='c'/> and for-profit "
             "students most of all. <bookmark mark='d'/> And economists still argue over how far easy federal loans have let "
             "colleges raise their prices: some studies find that a good part of each extra dollar of loans reappears as "
             "tuition, others find little effect. The idea is old enough to have a name, the Bennett hypothesis, after a "
             "secretary of education who made the charge in 1987.",
             base=[head("Who pays"), tag], steps=list(g))
