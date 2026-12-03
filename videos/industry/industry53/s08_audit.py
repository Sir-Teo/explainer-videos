from __future__ import annotations

from videos.industry.industry53.common import *  # noqa: F403


class Audit(VoiceoverScene):
    def construct(self):
        card(self, 6, "Audit: four firms", "Who checks the accounts of America's listed companies?",
             "Chapter six. Audit: a product the law requires, sold by four firms to nearly every large company, and the firm that "
             "used to be the fifth.", lit=("moat", "unit"))
        self.what()
        self.count()
        self.weight()
        self.trend()
        self.mix()
        self.andersen()
        self.lesson()

    def what(self):
        calc = draw.calculator(1.4).move_to([-4.6, 0.3, 0])
        lines = VGroup(tx("a listed company must have its accounts audited every year", 19, AUDIT, bold=True),
                       tx("the auditor signs an opinion: do the accounts present a fair picture?", 19, WHITE, bold=True),
                       tx("the company chooses and pays its own auditor", 19, ADVICE, bold=True),
                       tx("the PCAOB inspects the auditors, and since 2017 lists every audit report", 19, TAX, bold=True)
                       ).arrange(DOWN, aligned_edge=LEFT, buff=0.38).move_to([1.2, 0.1, 0])
        for m in lines:
            fit(m, 9.6)
        tag = estimate_tag("this series' summary of the rules", size=12)
        beat(self,
             "<bookmark mark='a'/> Audit is a strange product. The law requires every listed company to buy it. "
             "<bookmark mark='b'/> What is sold is a signed opinion that the accounts give a fair picture. <bookmark mark='c'/> "
             "The company chooses and pays its own checker. <bookmark mark='d'/> Since 2017 the American audit regulator, the "
             "PCAOB, has published who signed every audit report of every company listed in America, so we can count.",
             base=[calc, tag], steps=list(lines))

    def count(self):
        A = R["audit"]
        order = ["Deloitte", "EY", "PwC", "KPMG", "Grant Thornton", "Marcum", "BDO", "RSM", "Crowe", "other"]
        items = [(g, A["issuers"].get(g, 0), BIG4_COL.get(g, MARKET), f"{A['issuers'].get(g, 0):,.0f}") for g in order]
        rows = hbars(items, max_value=2800, x0=-1.0, top=2.2, row=0.46, length=6.0, size=15, bar_h=0.3)
        hd = tx(f"Companies audited, fiscal 2024: {A['n']:,.0f} operating companies listed in America", 20, WHITE, bold=True).to_edge(UP, buff=0.4)
        note = tx(f"the Big Four: {A['count_share']:.0f}% of companies", 20, AUDIT, bold=True).to_edge(DOWN, buff=1.0)
        src = source("PCAOB, Form AP filings (latest per audit report; operating companies, not funds or benefit plans); "
                     "this series' grouping of firms into networks", size=12)
        beat(self,
             f"<bookmark mark='a'/> In fiscal 2024, {A['n']:,.0f} operating companies filed audited accounts in America. "
             "Deloitte, EY, PwC and KPMG each signed between about eight hundred and a little over a thousand of those "
             "audits. <bookmark mark='b'/> Then a long tail: Grant Thornton, Marcum, BDO, RSM, Crowe, and more than a "
             "thousand small firms. <bookmark mark='c'/> Counted by companies, the Big Four audit about "
             f"{A['count_share']:.0f} per cent.",
             base=[rows.axis, hd, src], steps=[rows[:4], rows[4:], note])

    def weight(self):
        A = R["audit"]
        c = stat_cards([(f"{A['count_share']:.0f}%", "of listed companies", AUDIT),
                        (f"{A['rev_share']:.0f}%", f"of their revenue (${A['rev_total']:.0f} trillion)", AUDIT),
                        (f"{A['big_share']:.0f}%", f"of the {A['big_n']:,.0f} with revenue of $1bn or more", AUDIT)], y=0.6, size=40,
                       span=12.4)
        hd = tx("The Big Four's share of American public-company audits, fiscal 2024", 21, WHITE, bold=True).to_edge(UP, buff=0.6)
        src = source("PCAOB Form AP; SEC XBRL frames for calendar 2024 revenue (us-gaap Revenues or revenue from contracts with "
                     "customers); this series' arithmetic", size=12)
        beat(self,
             "<bookmark mark='a'/> But count by size and the picture changes. Half the companies, <bookmark mark='b'/> but "
             f"{A['rev_share']:.0f} per cent of their revenue. <bookmark mark='c'/> Of the {A['big_n']:,.0f} companies with a "
             f"billion dollars of revenue or more, the Big Four audit {A['big_share']:.0f} per cent. Small firms audit small "
             "companies; the big ones, in practice, choose among four.",
             base=[hd, src], steps=list(c))

    def trend(self):
        A = R["audit"]
        ser = {"Big Four share of companies": ({float(y): v for y, v in A["share_path"].items()}, AUDIT)}
        ch = line_chart(ser, x=(2017, 2025), y=(0, 100), xticks=[2017, 2019, 2021, 2023, 2025], yticks=[0, 25, 50, 75, 100],
                        xfmt=lambda v: f"{int(v)}", yfmt=lambda v: f"{v:.0f}%", ylabel="share of operating companies audited, by fiscal year",
                        width=7.8, height=3.8, center=(-1.6, -0.5))
        L, Lb = ch.lines, ch.labels
        src = source("PCAOB Form AP; fiscal 2025 counts may still grow as late filers report", size=12)
        beat(self,
             "<bookmark mark='a'/> And the share hardly moves. Since the data began in 2017, the Big Four have audited about "
             "half of America's listed companies every year. It dipped in 2021, most likely because of a wave of blank-cheque "
             "companies, shells listed to buy a private company later, which hired small auditors; it has come back since.",
             base=[ch.frame, src], steps=[VGroup(L["Big Four share of companies"], Lb["Big Four share of companies"])])

    def mix(self):
        A = R["audit"]
        items = [(f"{k}: audit and assurance", 100 * a / b, AUDIT, f"{100 * a / b:.0f}%") for k, (a, b) in A["mix"].items()]
        rows = hbars(items, max_value=100, x0=0.4, top=1.4, row=0.95, length=5.4, size=18, bar_h=0.55)
        hd = tx("Audit's share of the networks' revenue", 21, WHITE, bold=True).to_edge(UP, buff=0.6)
        note = tx(f"EY: {A['ey_ass_people']:,.0f} of its {A['ey_people']:,.0f} people work in Assurance", 18, GREY_A).to_edge(DOWN, buff=1.0)
        src = source("EY (FY2026) and PwC (FY2026) revenue releases; KPMG (FY2024, the latest with a split); this series' shares", size=12)
        beat(self,
             "<bookmark mark='a'/> Yet audit is only about a third of what these firms sell. At EY, PwC and KPMG, audit and "
             "assurance bring in a third of revenue; tax, consulting, deals and strategy the rest. <bookmark mark='b'/> That "
             "mix is the old worry: a firm that sells advice to a company may be slow to criticise its accounts. American "
             "rules ban many kinds of advice to audit clients, and the tension has never gone away.",
             base=[rows.axis, hd, src], steps=[rows, note])

    def andersen(self):
        A = R["audit"]
        steps = VGroup(tx("2001: Enron, the auditor's client, collapses", 19, OUT, bold=True),
                       tx(f"March {A['indicted']}: Arthur Andersen indicted for destroying documents", 19, WHITE, bold=True),
                       tx("a jury convicts; the appeals court affirms", 19, GREY_A, bold=True),
                       tx(f"31 May {A['reversed']}: the Supreme Court reverses, unanimously", 19, PROFIT, bold=True),
                       tx("by then the firm's audit practice was gone: the Big Five became four", 19, AUDIT, bold=True)
                       ).arrange(DOWN, aligned_edge=LEFT, buff=0.34).move_to([0.6, 0, 0])
        gv = draw.gavel(1.6).move_to([-5.2, 0.2, 0])
        src = source("Arthur Andersen LLP v. United States, 544 U.S. 696 (2005); the last line is this series' reading", size=12)
        beat(self,
             "<bookmark mark='a'/> There used to be five. In 2001 Enron collapsed. Its auditor was Arthur Andersen, and as "
             "the trouble became public, Andersen's staff were told to destroy documents under its retention policy. "
             f"<bookmark mark='b'/> In March {A['indicted']} the firm was indicted. <bookmark mark='c'/> A jury convicted it, "
             f"and the appeals court agreed. <bookmark mark='d'/> In {A['reversed']} the Supreme Court threw the conviction "
             "out, because the jury had been wrongly instructed. <bookmark mark='e'/> By then it was far too late: its "
             "clients had gone, and a firm whose product is trust could not survive the loss of it.",
             base=[gv, src], steps=list(steps))

    def lesson(self):
        lines = [("audit is required by law, so demand never goes away", AUDIT),
                 ("four networks audit almost every large company", PARTNER),
                 ("audit is a third of their revenue; advice is the rest", ADVICE),
                 ("an auditor's only real asset is trust: Andersen lost it in months", OUT)]
        g = VGroup(*[tx(t, 20, c, bold=True) for t, c in lines]).arrange(DOWN, aligned_edge=LEFT, buff=0.42).move_to([0, -0.1, 0])
        for m in g:
            fit(m)
        tag = estimate_tag("this series' reading", size=12)
        beat(self,
             "Audit, then, in four points. <bookmark mark='a'/> The law requires it, so its demand never goes away. "
             "<bookmark mark='b'/> Four networks audit almost every large company. <bookmark mark='c'/> Audit is a third of "
             "their revenue; advice is most of the rest. <bookmark mark='d'/> And an auditor's only real asset is trust, "
             "which Andersen lost in a matter of months.",
             base=[head("Audit: four firms"), tag], steps=list(g))
