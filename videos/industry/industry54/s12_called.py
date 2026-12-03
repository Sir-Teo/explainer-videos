from __future__ import annotations

from videos.industry.industry54.common import *  # noqa: F403


class Called(VoiceoverScene):
    def construct(self):
        card(self, 10, "Called it?", "In 2007 an economist ranked which American jobs could move offshore. Which ones went?",
             "Chapter ten. Called it? In 2007 Alan Blinder, a former vice chairman of the Federal Reserve, ranked American "
             "occupations by how easily their work could be done from abroad. We check what happened to the jobs at the top of "
             "his list, then make our own call.", lit=("change",))
        self.claim()
        self.index()
        self.score()
        self.verdict()
        self.grew()
        self.ours()
        self.watch()

    def claim(self):
        C = R["called"]
        q = quote(["Using that ranking, I estimate that somewhere between 22% and 29% of all U.S. jobs are or will be potentially",
                   "offshorable within a decade or two. (I make no estimate of how many jobs will actually be offshored.)"],
                  who="Alan S. Blinder, 'How Many U.S. Jobs Might Be Offshorable?', March 2007", size=18, width=11.6).move_to([0, 0.5, 0])
        src = source("Blinder (2007), CEPS Working Paper 142, abstract", size=12)
        beat(self,
             f"<bookmark mark='a'/> Blinder estimated that {C['lo']:.0f} to {C['hi']:.0f} per cent of American jobs could "
             "potentially be done from abroad within a decade or two, and was careful to say he was not forecasting how many "
             "would actually go. So we score his ranking, not a number: did the jobs he put at the top shrink?",
             base=[src], steps=[q])

    def index(self):
        C = R["called"]
        items = [(d["name"], d["index"], OFFSHORE, f"{d['index']:.0f}") for d in C["rows"]]
        rows = hbars(items, max_value=100, x0=0.6, top=2.4, row=0.4, length=5.4, size=14, bar_h=0.26)
        hd = tx("Blinder's offshorability index, 0 to 100", 21, WHITE, bold=True).to_edge(UP, buff=0.4)
        src = source("Blinder (2007), Table 2 and appendix", size=12)
        beat(self,
             "<bookmark mark='a'/> At the top of his list, with an index of a hundred: computer programmers and data entry "
             "keyers. Then medical transcriptionists, telemarketers and systems analysts. <bookmark mark='b'/> Further down, "
             "software engineers at seventy-four, accountants at seventy-two, and factory trades like welders and machinists.",
             base=[rows.axis, hd, src], steps=[rows[:5], rows[5:]])

    def score(self):
        C = R["called"]
        items = [(f"{d['name']} ({d['index']:.0f})", d["change"], OUT if d["change"] < 0 else IN, f"{d['change']:+.0f}%")
                 for d in C["rows"]]
        rows = hbars(items, max_value=160, x0=0.6, top=2.4, row=0.4, length=4.2, size=13, bar_h=0.26)
        hd = tx("Change in American employment, May 2004 to May 2025", 21, WHITE, bold=True).to_edge(UP, buff=0.4)
        note = tx(f"all jobs: {C['all']:+.0f}%", 17, GREY_A).to_edge(DOWN, buff=0.9)
        src = source("BLS Occupational Employment and Wage Statistics, May 2004 and May 2025, with 2000 occupation codes mapped to "
                     "2018 ones; this series' arithmetic", size=12)
        d = {x["name"]: x for x in C["rows"]}
        beat(self,
             "<bookmark mark='a'/> Here is what happened. <bookmark mark='b'/> Computer programmers fell "
             f"{-d['computer programmers']['change']:.0f} per cent, telemarketers {-d['telemarketers']['change']:.0f}, data entry "
             f"keyers {-d['data entry keyers']['change']:.0f}, medical transcriptionists {-d['medical transcriptionists']['change']:.0f}. "
             f"<bookmark mark='c'/> But software developers grew {d['software developers and testers']['change']:.0f} per cent, "
             f"accountants {d['accountants and auditors']['change']:.0f}, and systems analysts held steady, while all jobs grew "
             f"{C['all']:.0f} per cent.",
             base=[rows.axis, hd, src], steps=[VGroup(), VGroup(rows[0], rows[1], rows[2], rows[3]), VGroup(rows[4:], note)])

    def verdict(self):
        g = VGroup(tx("scored: right about which jobs were exposed", 26, IN, bold=True),
                   tx("the routine jobs at the top of his list shrank sharply", 18, WHITE, bold=True),
                   tx("but software and automation took many of them, not only foreign workers", 18, GREY_A),
                   tx("and the skilled jobs he ranked high, developers and accountants, grew", 18, GREY_A)).arrange(DOWN, buff=0.3).move_to([0, 0.3, 0])
        for m in g:
            fit(m)
        tag = estimate_tag("this series' verdict and reading", size=12)
        beat(self,
             "<bookmark mark='a'/> Scored: right about which jobs were exposed. <bookmark mark='b'/> The routine jobs at the "
             "top of his list shrank sharply. <bookmark mark='c'/> Software, not only foreign workers, probably took many of "
             "them: telemarketing died with the do-not-call list and the smartphone, transcription with speech recognition. "
             "<bookmark mark='d'/> And the skilled jobs he ranked high, software developers and accountants, grew: the work "
             "that could be done anywhere grew so fast that America kept more of it than it lost.",
             base=[tag], steps=list(g))

    def grew(self):
        C = R["called"]
        cu, su = C["cust"], C["support"]
        items = [("customer service representatives (index 94 for a third of them)", 100 * (cu["employment_2025"] / cu["employment_2004"] - 1), IN,
                  f"{100 * (cu['employment_2025'] / cu['employment_2004'] - 1):+.0f}%"),
                 ("computer support specialists (index 92 for a quarter of them)", 100 * (su["employment_2025"] / su["employment_2004"] - 1), IN,
                  f"{100 * (su['employment_2025'] / su['employment_2004'] - 1):+.0f}%")]
        rows = hbars(items, max_value=90, x0=1.6, top=1.2, row=1.1, length=4.2, size=15, bar_h=0.6)
        hd = tx("Two highly ranked jobs that grew, May 2004 to May 2025", 21, WHITE, bold=True).to_edge(UP, buff=0.6)
        src = source("Blinder (2007), appendix (he split these occupations into parts with different indexes); BLS OEWS", size=12)
        beat(self,
             "<bookmark mark='a'/> Two more of his highly ranked jobs make the point. Blinder rated a third of customer service "
             f"work at ninety-four, yet the number of American customer service representatives grew "
             f"{100 * (cu['employment_2025'] / cu['employment_2004'] - 1):.0f} per cent. <bookmark mark='b'/> He rated a quarter "
             f"of computer support at ninety-two, and support specialists grew {100 * (su['employment_2025'] / su['employment_2004'] - 1):.0f} "
             "per cent. Offshorable is not the same as offshored.",
             base=[rows.axis, hd, src], steps=list(rows))

    def ours(self):
        C = R["called"]
        claim = VGroup(tx("Our call, 1 December 2026", 20, STOCK, bold=True),
                       tx(f"Infosys's revenue per employee in fiscal 2027 (revenue over employees at 31 March 2027) will exceed fiscal "
                          f"2026's ${C['rpe26']:,.0f}.", 18, WHITE, bold=True),
                       tx(f"Probability: {100 * C['prob']:.0f}%", 21, STOCK, bold=True)).arrange(DOWN, aligned_edge=LEFT, buff=0.12).move_to([0, 1.7, 0])
        for m in claim:
            fit(m)
        why = bullets([f"for: it rose {C['rpe_growth']:.1f}% a year from fiscal 2022 to 2026, revenue outgrowing headcount",
                       "for: the firms are selling AI-assisted work at fixed prices",
                       "against: a falling rupee cuts dollar revenue on rupee contracts, though they are few",
                       "against: a hiring spurt for new contracts would lower it for a year"], size=15).move_to([0, -0.9, 0])
        rule = tx("scored on Infosys's Form 20-F for fiscal 2027 (expected June 2027): revenue in US$ over total employees", 15,
                  GREY_B).to_edge(DOWN, buff=0.7)
        fit(rule)
        tag = estimate_tag("this series' call, logged in explainer/industry/calls.py", size=12)
        beat(self,
             "Our own call looks forward instead. <bookmark mark='a'/> We expect Infosys to bring in more revenue per "
             f"employee in fiscal 2027 than the {C['rpe26']:,.0f} dollars of fiscal 2026, and we put the chance at "
             f"{100 * C['prob']:.0f} per cent. <bookmark mark='b'/> For: it has risen {C['rpe_growth']:.1f} per cent a year "
             "for four years, and the firms are selling AI-assisted work at fixed prices. Against: a hiring spurt for large "
             "new contracts would lower it for a year. <bookmark mark='c'/> The answer arrives with Infosys's annual report "
             "in June 2027.",
             base=[tag], steps=[claim, why, rule])

    def watch(self):
        items = [("headcount", "the large firms' quarterly employee counts against their revenue", OFFSHORE),
                 ("pricing", "the share of revenue from fixed-price and outcome-based contracts", CLIENT),
                 ("visas", "the H-1B fee and lottery, and the onsite share of effort", VISA),
                 ("temps", "the BLS's monthly count of temporary help jobs", TEMP)]
        g = VGroup(*[VGroup(tx(n, 18, c, bold=True), tx(d, 14, GREY_A)).arrange(RIGHT, buff=0.3) for n, d, c in items]
                   ).arrange(DOWN, aligned_edge=LEFT, buff=0.42).move_to([0, 0.0, 0])
        for row in g:
            fit(row)
        hd = tx("What to watch", 22, WHITE, bold=True).to_edge(UP, buff=0.6)
        tag = estimate_tag("this series' watch list", size=12)
        beat(self,
             "What to watch? <bookmark mark='a'/> The big firms' employee counts against their revenue, every quarter. "
             "<bookmark mark='b'/> The share of fixed-price and outcome-based contracts. <bookmark mark='c'/> The visa rules. "
             "<bookmark mark='d'/> And the monthly count of temporary jobs, the first sign of the next downturn.",
             base=[hd, tag], steps=list(g))
