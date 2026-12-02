from __future__ import annotations

from videos.industry.industry62.common import *  # noqa: F403


class Incentives(VoiceoverScene):
    def construct(self):
        card(self, 7, "Who pays for research", "What does the payer do to the answer?",
             "Chapter seven. Who pays for research, and what does the payer do to the answer?", lit=("dollar", "moat"))
        self.problem()
        self.emails()
        self.settle()
        self.studies()
        self.reader()
        self.lesson_()

    def problem(self):
        bank = draw.bank_building(2.2).move_to([0, 0.6, 0])
        co = draw.factory(1.8).move_to([-4.6, 0.4, 0])
        inv = VGroup(*[draw.person(0.8, CORE) for _ in range(3)]).arrange(RIGHT, buff=0.2).move_to([4.6, 0.4, 0])
        a1 = Arrow(co.get_right() + UP * 0.2, bank.get_left() + UP * 0.2, color=CASH, buff=0.2, stroke_width=4)
        l1 = tx("fees for deals: shares, bonds, mergers", 15, CASH).next_to(a1, UP, buff=0.12)
        a2 = Arrow(bank.get_right() + UP * 0.2, inv.get_left() + UP * 0.2, color=CORE, buff=0.2, stroke_width=4)
        l2 = tx("research, and a rating", 15, CORE).next_to(a2, UP, buff=0.12)
        labs = VGroup(tx("the companies", 16, WHITE).next_to(co, DOWN, buff=0.2),
                      tx("the bank and its analysts", 16, WHITE).next_to(bank, DOWN, buff=0.2),
                      tx("the investors", 16, WHITE).next_to(inv, DOWN, buff=0.2))
        a3 = CurvedArrow(labs[2].get_bottom() + DOWN * 0.15, labs[1].get_bottom() + DOWN * 0.15 + RIGHT * 0.3,
                         color=LIVE, angle=-1.0, stroke_width=3)
        l3 = tx("trading commissions", 15, LIVE).move_to([(labs[1].get_center()[0] + labs[2].get_center()[0]) / 2,
                                                          labs[1].get_bottom()[1] - 1.05, 0])
        tag = estimate_tag("this series' sketch of a broker's research", size=12)
        beat(self,
             "<bookmark mark='a'/> The sell side's problem is drawn in one picture. A bank's analysts write about companies "
             "for investors, <bookmark mark='b'/> and the investors pay mostly indirectly, through the commissions on their "
             "trades. <bookmark mark='c'/> But the same bank earns fees from the same companies, for selling their shares "
             "and bonds and advising on their mergers. A company that dislikes the rating can take its next deal "
             "elsewhere. In the late 1990s, that pressure won.",
             base=[tag, co, bank, inv, labs], steps=[VGroup(a2, l2), VGroup(a3, l3), VGroup(a1, l1)])

    def emails(self):
        q1 = quote(["client: 'What's so interesting about Goto except banking fees????'", "Blodget: 'nothin.'"],
                   "e-mail exchange on the day Merrill Lynch began covering GoTo.com", size=21)
        q2 = quote(["'This has been a disaster ... There really are no `operations' here",
                    "to fall back on, so there really is no `floor' to the stock'"],
                   "Blodget on Internet Capital Group, two weeks after a favourable rating, 2000", size=21)
        VGroup(q1, q2).arrange(DOWN, buff=0.7, aligned_edge=LEFT).move_to([0, 0.1, 0])
        src = source("SEC Litigation Release No. 18115, 28 April 2003 (SEC v. Merrill Lynch; SEC v. Blodget)", size=12)
        beat(self,
             "<bookmark mark='a'/> The SEC's case against Merrill Lynch and its star internet analyst, Henry Blodget, put "
             "the e-mails on the record. On the day Merrill began covering GoTo.com, a client asked what was so interesting "
             "about the company except the banking fees. Blodget's reply: 'nothin'. <bookmark mark='b'/> Of Internet "
             "Capital Group, two weeks after Merrill's report rated it favourably, he wrote privately: 'This has been a "
             "disaster.' The SEC said Merrill's research on some companies was false or misleading, and that analysts' pay "
             "had depended on the banking business they helped win.",
             base=[src], steps=[q1, q2])

    def settle(self):
        c1 = stat_cards([(f"${get('gs62.total'):.1f}bn", "paid by ten firms in all", DEAD),
                         (f"${get('gs62.penalties'):.0f}m", "of penalties and disgorgement", CASH)], y=1.2, size=34, span=8.6)
        c2 = stat_cards([(f"${get('gs62.research'):.1f}m", "to pay for independent research", LIVE),
                         (f"${get('gs62.education'):.0f}m", "for investor education", CORE),
                         ("$4m", "from Blodget, and a lifetime bar", OLD)], y=-1.1, size=30, span=11.6)
        src = source("SEC press release 2003-54 and Litigation Release No. 18115, 28 April 2003", size=12)
        beat(self,
             f"<bookmark mark='a'/> In April 2003 the SEC, the state regulators and the exchanges settled with "
             f"{get('gs62.firms'):.0f} of the largest firms. Together they paid about {get('gs62.total'):.1f} billion "
             f"dollars, <bookmark mark='b'/> of which {get('gs62.penalties'):.0f} million was penalties and disgorgement, "
             f"<bookmark mark='c'/> {get('gs62.research'):.1f} million paid for independent research for their clients, "
             f"<bookmark mark='d'/> and {get('gs62.education'):.0f} million for investor education. "
             "<bookmark mark='e'/> Blodget paid four million dollars and was barred from the industry for life. And the "
             "firms had to wall research off from investment banking: separate floors, no pay for banking business, and "
             "no analysts at the pitches for deals.",
             base=[src], steps=list(c1) + list(c2))

    def studies(self):
        q1 = quote(["'stocks that underwriter analysts recommend perform more poorly",
                    "than 'buy' recommendations by unaffiliated brokers'"],
                   "Michaely and Womack, Review of Financial Studies (1999)", size=21)
        q2 = quote(["'Controlling for accuracy, analysts who are optimistic relative to",
                    "the consensus are more likely to experience favorable job separations'"],
                   "Hong and Kubik, Journal of Finance (2003)", size=21)
        VGroup(q1, q2).arrange(DOWN, buff=0.7, aligned_edge=LEFT).move_to([0, 0.1, 0])
        src = source("the abstracts of Michaely and Womack (1999) and Hong and Kubik (2003), via RePEc", size=12)
        beat(self,
             "<bookmark mark='a'/> Researchers had measured the bias before the scandal. Roni Michaely and Kent Womack "
             "found that when a bank's analyst recommended a company the bank had just taken public, the shares did worse "
             "than those recommended by analysts at other firms, and the market did not fully discount it. "
             "<bookmark mark='b'/> Harrison Hong and Jeffrey Kubik followed analysts' careers. Accuracy helped. But, "
             "accuracy held equal, the optimists were more likely to move up to a better firm, especially those covering "
             "their own bank's clients. The incentive was not only the deal fee; it was the next job.",
             base=[src], steps=[q1, q2])

    def reader(self):
        lines = [("ask who pays the analyst, and who pays the bank", CASH),
                 ("read the disclosures: banking ties, the rating spread", CORE),
                 ("treat a rating as an opinion; read the model", NEW),
                 ("weigh the numbers more than the adjectives", LIVE)]
        lines_beat(self,
                   "<bookmark mark='a'/> For a reader, four habits follow. Ask who pays the analyst, and who pays the "
                   "bank. <bookmark mark='b'/> Read the disclosures at the back of a report: whether the bank has done "
                   "business with the company, and how its ratings are spread across buy, hold and sell. "
                   "<bookmark mark='c'/> Treat the rating as an opinion and read the model that produced it. "
                   "<bookmark mark='d'/> And weigh the numbers more than the adjectives: a forecast of sales can be checked; "
                   "'compelling' cannot.",
                   lines, "this series' reading")

    def lesson_(self):
        lesson(self, "Who pays for research",
               [("the sell side wrote about its own bank's clients", CASH),
                ("the e-mails showed private doubt and public praise", DEAD),
                ("2003: about $1.4bn, and research walled off from banking", CORE),
                ("optimism was rewarded with careers, studies found", NEW)],
               "So: <bookmark mark='a'/> the sell side wrote about companies that paid its bank. <bookmark mark='b'/> The "
               "e-mails showed analysts doubting in private what they praised in public. <bookmark mark='c'/> The 2003 "
               "settlement cost ten firms about 1.4 billion dollars and walled research off from banking. "
               "<bookmark mark='d'/> And the studies found the bias was rewarded, with careers as well as fees.")
