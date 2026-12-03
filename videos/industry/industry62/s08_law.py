from __future__ import annotations

from videos.industry.industry62.common import *  # noqa: F403


class Law(VoiceoverScene):
    def construct(self):
        card(self, 6, "Expert networks and the law", "What may an analyst know, and from whom?",
             "Chapter six. Expert networks and the law. What may an analyst know, and from whom?", lit=("change",))
        self.dirks()
        self.line()
        self.fd()
        self.doctor()
        self.galleon()
        self.salman()
        self.lesson_()

    def dirks(self):
        q = quote(["'[t]he value to the entire market of [analysts'] efforts",
                   "cannot be gainsaid; market efficiency in pricing is",
                   "significantly enhanced by [their] initiatives to ferret",
                   "out and analyze information'"],
                  "the SEC, as quoted by the Supreme Court in Dirks v. SEC (1983)", size=24)
        q.move_to([0, 0.5, 0])
        src = source("Dirks v. SEC, 463 U.S. 646 (1983)", size=12)
        beat(self,
             "<bookmark mark='a'/> The law of this trade starts with an analyst. In 1973 Raymond Dirks, who analysed "
             "insurance companies for institutional investors, was told by a former officer of Equity Funding of America "
             "that its assets were vastly overstated by fraud. He investigated, employees confirmed it, and he told his "
             "clients, some of whom sold. The regulators had not acted; the Wall Street Journal would not print it. Only "
             "after the stock fell and the state impounded the records did the fraud come out. The SEC found that Dirks "
             "had helped break the law, and, because he had brought the fraud to light, only censured him. "
             f"<bookmark mark='b'/> In {get('dirks62.year')} the Supreme Court cleared him, quoting the SEC's own "
             "praise of what analysts do.",
             base=[src], steps=[VGroup(), q])

    def line(self):
        left = VGroup(tx("allowed", 22, LIVE, bold=True),
                      tx("public filings and data", 17, WHITE), tx("questions to managers, answered in public", 17, WHITE),
                      tx("customers, suppliers, experts on the industry", 17, WHITE),
                      tx("a conclusion built from many small pieces", 17, WHITE)).arrange(DOWN, aligned_edge=LEFT, buff=0.25)
        right = VGroup(tx("not allowed", 22, DEAD, bold=True),
                       tx("material news not yet public", 17, WHITE), tx("from an insider breaking a duty", 17, WHITE),
                       tx("for a personal benefit", 17, WHITE),
                       tx("and trading on it, or passing it on", 17, WHITE)).arrange(DOWN, aligned_edge=LEFT, buff=0.25)
        VGroup(left, right).arrange(RIGHT, buff=1.6, aligned_edge=UP).move_to([0, 0.0, 0])
        div = Line([0, 2.0, 0], [0, -2.0, 0], color=GREY_B, stroke_width=2).move_to([(left.get_right()[0] + right.get_left()[0]) / 2, 0, 0])
        tag = estimate_tag("this series' summary of Dirks (1983) and the cases since; not legal advice", size=12)
        beat(self,
             "<bookmark mark='a'/> The rule the Court drew: having information nobody else has is not a crime. Analysts are "
             "supposed to dig. Public filings, public data, questions to managers, talk with customers and suppliers, and a "
             "conclusion assembled from many small public pieces are all fair. <bookmark mark='b'/> What is not: material "
             "news that is not public, from an insider who breaks a duty to keep it, in return for a personal benefit, and "
             "then trading on it or passing it on. The line is in the source, not in how much you know.",
             base=[tag, div], steps=[left, right])

    def fd(self):
        q = quote(["the issuer shall make public disclosure of that information:",
                   "'Simultaneously, in the case of an intentional disclosure;",
                   "and ... Promptly, in the case of a non-intentional disclosure'"],
                  "Regulation FD, 17 CFR 243.100, effective 23 October 2000", size=22)
        q.move_to([0, 0.4, 0])
        src = source("Regulation FD, 17 CFR 243.100 (release 33-7881)", size=12)
        beat(self,
             "<bookmark mark='a'/> Companies were the other half of the problem. Until 2000 a chief financial officer could "
             "tell a favoured analyst, privately, that the quarter would be soft. Regulation Fair Disclosure ended that. "
             "<bookmark mark='b'/> If a company tells material news to an analyst or an investor, it must tell everyone: at "
             "the same moment if it meant to, and promptly if it slipped. That is why earnings arrive in a press release and "
             "a public call, and why managers now answer the important questions the same way to everyone.",
             base=[src], steps=[VGroup(), q])

    def doctor(self):
        c = stat_cards([(f"${get('mart62.gains'):.0f}m", "gains and losses avoided: the SEC's largest insider case", DEAD),
                        (f"${get('mart62.sold'):.0f}m", "of Elan and Wyeth securities sold in just over a week", CASH),
                        ("2 weeks", "before the trial's results were public, July 2008", OLD)], y=0.4, size=34, span=12.6)
        src = source("SEC press release 2012-237, 20 November 2012", size=12)
        beat(self,
             "<bookmark mark='a'/> Expert networks sit right on that line. They are firms that arrange paid calls between "
             "investors and people who know an industry: doctors, engineers, former managers. Most of those calls are "
             "legal. <bookmark mark='b'/> In 2012 the SEC charged a hedge fund's portfolio manager, Mathew Martoma, and a "
             "doctor who moonlighted for an expert network. The doctor chaired the safety committee of a trial of an "
             f"Alzheimer's drug, and tipped the results. <bookmark mark='c'/> The funds sold {get('mart62.sold'):.0f} "
             "million dollars of the two drug companies' securities in just over a week, about two weeks before the bad "
             f"results were public. The SEC put the gains and losses avoided at {get('mart62.gains'):.0f} million.",
             base=[src], steps=list(c))

    def galleon(self):
        c = stat_cards([(f"{get('raj62.years'):.0f} years", "Raj Rajaratnam's prison sentence", DEAD),
                        (f"${get('raj62.penalty'):.1f}m", "the SEC's civil penalty, a record for one person", CASH),
                        (f"${get('raj62.gains'):.0f}m+", "illicit profits and losses avoided, in more than 15 companies", OLD)],
                       y=0.4, size=34, span=12.6)
        src = source("SEC press release 2011-233, 8 November 2011", size=12)
        beat(self,
             "<bookmark mark='a'/> The larger case was Galleon, a hedge fund whose founder, Raj Rajaratnam, collected tips "
             "from insiders and consultants, among them, the SEC charged, a former head of McKinsey who sat on Goldman "
             "Sachs's board. He was "
             "convicted in 2011 on all fourteen counts and "
             f"sentenced to {get('raj62.years'):.0f} years in prison. <bookmark mark='b'/> The SEC added a civil penalty of "
             f"{get('raj62.penalty'):.1f} million dollars. <bookmark mark='c'/> Across the wider investigation it charged "
             f"twenty-nine people and firms with trading in more than fifteen companies, for more than "
             f"{get('raj62.gains'):.0f} million dollars of illegal profits.",
             base=[src], steps=list(c))

    def salman(self):
        lines = [("Dirks, 1983: no breach without a personal benefit to the insider", NEW),
                 ("Salman, 2016: a gift to a relative or friend is a benefit", DEAD),
                 ("so the friend who trades on it is liable too", CASH)]
        lines_beat(self,
                   "<bookmark mark='a'/> The courts have kept refining where the line runs. Dirks said there is no breach "
                   "unless the insider gains something. <bookmark mark='b'/> In 2016, in Salman, the Court held that giving "
                   "inside information to a relative or friend is itself a benefit. <bookmark mark='c'/> So the relative who "
                   "trades on it is liable too. The practical rule for an analyst is simpler than the cases: if the news has "
                   "not been made public, and the person telling you was not supposed to, stop.",
                   lines, "this series' summary; Salman v. United States (2016); not legal advice")

    def lesson_(self):
        lesson(self, "Expert networks and the law",
               [("digging is the job: Dirks protected it", LIVE),
                ("the line is the source: an insider, a duty, a benefit", DEAD),
                ("companies must tell everyone at once (Regulation FD)", CORE),
                ("expert calls are legal until the expert leaks", CASH)],
               "So: <bookmark mark='a'/> digging is the job, and the Supreme Court protected it in Dirks. "
               "<bookmark mark='b'/> The line is the source: material news from an insider breaking a duty for a benefit. "
               "<bookmark mark='c'/> Companies must tell everyone at once. <bookmark mark='d'/> And an expert call is "
               "legal until the expert tells you what they were trusted to keep.",
               tag="this series' reading; not legal advice")
