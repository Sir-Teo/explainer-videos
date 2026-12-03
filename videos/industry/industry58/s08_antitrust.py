from __future__ import annotations

from videos.industry.industry58.common import *  # noqa: F403


class Antitrust(VoiceoverScene):
    def construct(self):
        card(self, 6, "Bundling and self-preferencing", "When does owning two businesses become an unfair advantage?",
             "Chapter six. Bundling and self-preferencing. A giant's advantage is that its businesses help each other. That "
             "is also what the competition authorities look at.", lit=("moat",))
        self.idea()
        self.europe()
        self.android()
        self.us()
        self.adtech()
        self.lesson_()

    def idea(self):
        lines = [("a strong business can steer customers to a weak one", HEAD),
                 ("bundling: sell them together, or make one the default for the other", CORE),
                 ("self-preferencing: rank your own product above a rival's", BET),
                 ("efficient integration, or leverage of a monopoly? the cases decide", LOSS)]
        lines_beat(self,
                   "<bookmark mark='a'/> The worry is simple. A company with one dominant business can use it to help another. "
                   "<bookmark mark='b'/> It can bundle them, or make one the default for the other. <bookmark mark='c'/> It "
                   "can rank its own product above its rivals'. <bookmark mark='d'/> Sometimes that is just a better product, "
                   "made by one company; sometimes it extends a monopoly into a market it would not otherwise win. The law "
                   "decides case by case.",
                   lines, "this series' reading; Parts 5 and 38 on moats and advertising")

    def europe(self):
        rows = [["decided", "the European Commission's case against Google", "fine", "what happened next"],
                ["2017", "shopping results ranked above rivals'", f"EUR {get('goog58.shopping'):.1f}bn", "paid, $3.0bn, in 2024"],
                ["2018", "Android distribution agreements", "EUR 4.3bn", f"cut to EUR {get('goog58.android'):.1f}bn in 2022; appeal pending"],
                ["2019", "AdSense for Search contracts", f"EUR {get('goog58.adsense'):.1f}bn", "annulled in 2024; the Commission appealed"],
                ["2025", "'self-preferencing' in advertising technology", f"EUR {get('goog58.adtech'):.1f}bn", "Google appealed"]]
        t = ctable(rows, col_x=[-6.4, -5.0, -0.6, 1.2], top=1.8, row_h=0.78, size=15, colors=[HEAD, WHITE, LOSS, GREY_A])
        src = source("Alphabet, Form 10-K for 2025 (Note 10: Legal Matters, Antitrust Matters)", size=12)
        beat(self,
             "<bookmark mark='a'/> Europe's competition authority has fined Google four times, as Alphabet's own annual "
             "report records. <bookmark mark='b'/> In 2017, for ranking its shopping results above rivals', two point four "
             "billion euros, <bookmark mark='c'/> in 2018 over Android, four point three, later cut to four point one, "
             "<bookmark mark='d'/> in 2019 over search advertising contracts, a fine since annulled, "
             "<bookmark mark='e'/> and in 2025 three billion euros for favouring its own advertising technology.",
             base=[t[0], src], steps=[VGroup(), t[1], t[2], t[3], t[4]])

    def android(self):
        g = VGroup(tx("Android: free to phone makers", 19, CORE, bold=True),
                   tx("with Google's apps and search pre-installed under its agreements", 17, GREY_A),
                   tx("the Commission: those terms protected search's dominance", 17, LOSS),
                   tx("Google: the terms paid for a free operating system", 17, GAIN)).arrange(DOWN, aligned_edge=LEFT, buff=0.32).move_to([0, 0.3, 0])
        for m in g:
            fit(m)
        tag = estimate_tag("this series' summary of the case and of each side's argument", size=12)
        beat(self,
             "<bookmark mark='a'/> The Android case shows the conglomerate question in miniature. Google gives Android to phone "
             "makers for nothing. <bookmark mark='b'/> Its agreements had them pre-install Google's apps and search. "
             "<bookmark mark='c'/> The Commission decided those terms protected search's dominance. <bookmark mark='d'/> Google "
             "argues that they paid for a free operating system. Both are describing one business funding another.",
             base=[tag], steps=list(g))

    def us(self):
        rows = [["when", "the US Department of Justice's search case"],
                ["October 2020", "the DOJ and state attorneys general sue over search and search advertising"],
                ["August 2024", "the District Court in Washington rules against Google"],
                ["December 2025", "final judgment: limits on distribution; search data shared with rivals"],
                ["January-February 2026", "Google appeals; so do the DOJ and the states"]]
        t = ctable(rows, col_x=[-6.3, -3.2], top=1.8, row_h=0.78, size=16, colors=[HEAD, WHITE])
        src = source("Alphabet, Form 10-K for 2025 (Legal Matters; risk factors)", size=12)
        beat(self,
             "<bookmark mark='a'/> In America the search case took five years. <bookmark mark='b'/> The Justice Department sued "
             "in 2020. <bookmark mark='c'/> In August 2024 the court ruled against Google. <bookmark mark='d'/> Its judgment of "
             "December 2025 restricts how Google distributes its services and makes it share search data with rivals. "
             "<bookmark mark='e'/> Both sides have appealed. No part of the company was ordered sold.",
             base=[t[0], src], steps=[VGroup(), t[1], t[2], t[3], t[4]])

    def adtech(self):
        lines = [("April 2025: a 'mixed decision' in the DOJ's advertising technology case", HEAD),
                 ("advertiser tools and two old acquisitions: not anticompetitive", GAIN),
                 ("publisher tools: 'unfairly excluded rivals'", LOSS),
                 ("the DOJ's proposed remedies include structural ones: a forced sale", BET)]
        lines_beat(self,
                   "<bookmark mark='a'/> A second case is closer to breaking a piece off. In April 2025 a court gave a mixed "
                   "decision on Google's advertising technology: <bookmark mark='b'/> its tools for advertisers, and the "
                   "purchases of DoubleClick and AdMeld, were not anticompetitive; <bookmark mark='c'/> its tools for "
                   "publishers had unfairly excluded rivals. <bookmark mark='d'/> The Justice Department has asked for "
                   "structural remedies, which would separate part of the business; the judgment was still awaited when the "
                   "10-K was filed.",
                   lines, "Alphabet, Form 10-K for 2025 (Legal Matters)")

    def lesson_(self):
        lesson(self, "Bundling and self-preferencing",
               [("a giant's businesses help each other: that is the point", CORE),
                ("and what competition law examines", HEAD),
                ("Europe has fined; America has ruled and ordered conduct changes", LOSS),
                ("forced break-ups remain rare; most break-ups are chosen", GAIN)],
               "Where the law stands. <bookmark mark='a'/> A giant's businesses help each other; that is the point of owning "
               "them together. "
               "<bookmark mark='b'/> It is also what competition law examines. <bookmark mark='c'/> Europe has fined; American "
               "courts have ruled and ordered changes in conduct. <bookmark mark='d'/> Forced break-ups remain rare. Most "
               "break-ups, as chapter nine shows, are chosen by the companies themselves.")
