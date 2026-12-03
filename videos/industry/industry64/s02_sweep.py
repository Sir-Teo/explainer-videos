from __future__ import annotations

from videos.industry.industry64.common import *  # noqa: F403


class Sweep(VoiceoverScene):
    def construct(self):
        card(self, 1, "The choice and the sweep", "Where are the facts about an industry nobody has explained?",
             "Chapter one. The sweep. Where are the facts about an industry nobody has explained to us?", lit=("unit",))
        self.filings()
        self.official()
        self.refused()
        self.register()
        self.lesson_()

    def filings(self):
        rows = VGroup(*[tx(t, 18, c) for t, c in (
            ("Service Corporation International: 1,485 funeral homes, 500 cemeteries", NEW),
            ("Carriage Services: 155 funeral homes, 28 cemeteries", NEW),
            ("Matthews International: caskets, urns, memorials, cremation equipment", OLD))]).arrange(DOWN, aligned_edge=LEFT, buff=0.35)
        rows.move_to([0.6, 0.2, 0])
        icon = draw.research_report(1.4, "10-K", stamp=NEW).move_to([-5.0, 0.2, 0])
        src = source("Forms 10-K of SCI (2025), Carriage Services (2025) and Matthews International (fiscal 2026)", size=12)
        beat(self,
             "<bookmark mark='a'/> The sweep starts with the filings. Three listed companies touch this industry. "
             "<bookmark mark='b'/> Service Corporation International, SCI, the largest, ran nearly fifteen hundred "
             "funeral homes and five hundred cemeteries at the end of 2025. <bookmark mark='c'/> Carriage Services ran about "
             "a tenth as many homes. <bookmark mark='d'/> And Matthews International makes caskets, urns, memorials and "
             "cremation equipment. Everyone else, thousands of firms, files nothing public. In each annual report, read "
             "three parts first: the description of the business, which says what is sold and how; the note on segments, "
             "which splits the revenue and the profit; and the risk factors, which list what the managers fear, in their "
             "lawyers' words.",
             base=[src, icon], steps=[VGroup(), rows[0], rows[1], rows[2]])

    def official(self):
        rows = [["source", "what it gives", "from"],
                ["Census Bureau, population estimates", "deaths each year", "2011"],
                ["Census Bureau, projections (2017, 2023)", "deaths to 2100", "2017"],
                ["Census Bureau, Services Annual Survey", "the industry's revenue", "1998"],
                ["Census Bureau, Statistics of US Businesses", "firms and homes by size", "2022"],
                ["Bureau of Labor Statistics", "funeral prices; the jobs and their pay", "1987"],
                ["FTC Funeral Rule; Federal Register", "the rules on prices, and proposed changes", "1994"]]
        t = ctable(rows, col_x=[-6.3, -1.4, 4.4], top=2.2, row_h=0.62, size=16, colors=[CHECK, WHITE, OLD])
        src = source("census.gov, bls.gov, ecfr.gov, federalregister.gov, fred.stlouisfed.org", size=12)
        beat(self,
             "<bookmark mark='a'/> Then the official statistics. The Census Bureau counts deaths every year and projects "
             "them to the end of the century; it measures the industry's revenue and counts its firms and homes by size. "
             "<bookmark mark='b'/> The Bureau of Labor Statistics prices funerals in the consumer price index and counts "
             "the people who work in them. And the Federal Trade Commission's Funeral Rule, with the notices about changing "
             "it, is the industry's own regulation.",
             base=[src, t[0]], steps=[VGroup(*t[1:5]), VGroup(*t[5:])])

    def refused(self):
        lines = [("the trade associations' cremation statistics: members only", OLD),
                 ("death certificates' detail (CDC WONDER): not reached by this sweep", OLD),
                 ("private operators' accounts: not published", OLD),
                 ("so: the listed firms' own cremation rates stand in", NEW)]
        lines_beat(self,
                   "<bookmark mark='a'/> A sweep also records what it could not get. The industry's best-known cremation "
                   "statistics come from trade associations, for members. <bookmark mark='b'/> The detailed death "
                   "records were not reached by this sweep. <bookmark mark='c'/> Private operators publish nothing. "
                   "<bookmark mark='d'/> So the listed operators' own cremation rates stand in for the nation's, and the "
                   "report says so wherever they are used.",
                   lines, "our sweep log")

    def register(self):
        S = R["sweep"]
        c = stat_cards([(f"{len(S['sources'])}", "sources read", CHECK),
                        (f"{S['jobs']}", "new extracts in the Filing Room", NEW),
                        (f"{S['rows']}", "Register rows for this part", LIVE)], y=1.6, size=36, span=11.0)
        kinds = [k.kind for k in S["sources"]]
        docs = VGroup(*[draw.research_report(0.55, "10-K" if k == "filing" else "GOV", stamp=NEW if k == "filing" else CHECK)
                        for k in kinds]).arrange(RIGHT, buff=0.18).move_to([-2.2, -0.6, 0])
        if docs.width > 7.4:
            docs.scale_to_fit_width(7.4)
        rows = pictogram(S["rows"], total=S["rows"], cols=8, cell=0.32, color=LIVE).move_to([4.6, -0.75, 0])
        lab1 = tx(f"{kinds.count('filing')} filings, {kinds.count('official')} official sources", 14, GREY_A).next_to(docs, DOWN, buff=0.2)
        lab2 = tx("one square per Register row", 14, GREY_A).next_to(rows, DOWN, buff=0.2)
        src = source("explainer/industry/data: rows_p64.py and the Filing Room's SOURCES.md", size=12)
        beat(self,
             f"<bookmark mark='a'/> The sweep's harvest: {len(S['sources'])} sources read, <bookmark mark='b'/> "
             f"{S['jobs']} new data extracts saved with their licences, <bookmark mark='c'/> and {S['rows']} rows entered in "
             "the Register, each figure with its definition, its source and the date it describes. Nothing in the rest of "
             "this film is shown without one.",
             base=[src], steps=[[c[0], docs, lab1], c[1], [c[2], rows, lab2]])

    def lesson_(self):
        lesson(self, "The choice and the sweep",
               [("start with the filings of whoever files", NEW),
                ("then the statistics the state already keeps", CHECK),
                ("record what you could not get, and what stands in", OLD),
                ("enter every figure before you use it", LIVE)],
               "The sweep, in four steps. <bookmark mark='a'/> Start with the filings of whoever files. <bookmark mark='b'/> Then the statistics "
               "the state already keeps, which are better than most people think. <bookmark mark='c'/> Record what you "
               "could not get, and what stands in for it. <bookmark mark='d'/> And enter every figure before you use it.",
               tag="our method")
