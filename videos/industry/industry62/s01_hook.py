from __future__ import annotations

from videos.industry.industry62.common import *  # noqa: F403


class Hook(VoiceoverScene):
    def construct(self):
        self.three()
        self.craft()
        self.quarter()
        self.reveal()
        self.units()
        self.question()
        self.title()

    def three(self):
        rep = draw.research_report(1.5, "BUY").move_to([-4.6, 0.3, 0])
        sheet = draw.spreadsheet(4, 5, 2.6, 1.8, values=[["", "2025", "2026", "2027"], ["size", "", "", ""],
                                                         ["growth", "", "", ""], ["share", "", "", ""],
                                                         ["price", "", "", ""]]).move_to([0, 0.3, 0])
        page = draw.newspaper(1.4, "#E8EAED").move_to([4.6, 0.3, 0])
        glass = draw.magnifier(0.45).move_to([4.9, 0.0, 0])
        labs = VGroup(tx("a broker's analyst: the first report", 17, NEW, bold=True).move_to([-4.6, -1.7, 0]),
                      tx("a consultant: a market in two weeks", 17, CORE, bold=True).move_to([0, -1.7, 0]),
                      tx("an investor: one number, one month", 17, LIVE, bold=True).move_to([4.6, -1.7, 0]))
        tag = estimate_tag("this series' sketch of three jobs", size=12)
        beat(self,
             "<bookmark mark='a'/> Three people are paid to understand an industry. A broker's analyst starts covering it "
             "with a first report of ninety pages, and a rating stamped on the cover. <bookmark mark='b'/> A consultant has "
             "two weeks to size a market, for a client who has, quietly, already decided. <bookmark mark='c'/> And an "
             "investor spends a month finding out whether one number in one filing is true.",
             base=[tag], steps=[VGroup(rep, labs[0]), VGroup(sheet, labs[1]), VGroup(page, glass, labs[2])])

    def craft(self):
        lines = [("read what the company files, and what the government counts", OLD),
                 ("find the few numbers that drive the rest", CORE),
                 ("check them against the world: customers, stores, data", LIVE),
                 ("write down a forecast, with a range and a date", NEW),
                 ("and score it when the date comes", CASH)]
        lines_beat(self,
                   "Three jobs, one craft. <bookmark mark='a'/> Read what the company files, and what the government "
                   "counts. <bookmark mark='b'/> Find the few numbers that drive all the others. <bookmark mark='c'/> Check "
                   "them against the world: customers, stores, data that nobody filed. <bookmark mark='d'/> Write down a "
                   "forecast, with a range and a date. <bookmark mark='e'/> And when the date comes, score it.",
                   lines, "this series' summary of the craft")

    def quarter(self):
        U = R["run"]
        rows = VGroup(tx("The Home Depot, third quarter of fiscal 2026 (August to October)", 21, WHITE, bold=True),
                      tx("reported 17 November 2026", 17, OLD))
        rows.arrange(DOWN, buff=0.2).to_edge(UP, buff=0.8)
        months_ = VGroup()
        state = {U["now_months"][0]: ("published", DATA), U["now_months"][1]: ("out after the report", CASH),
                 U["now_months"][2]: ("still not out", DEAD)}
        for m in U["now_months"]:
            word, col = state[m]
            box = RoundedRectangle(corner_radius=0.08, width=2.6, height=1.0, stroke_color=col, stroke_width=3,
                                   fill_color="#1A2130", fill_opacity=1)
            name = {"08": "August", "09": "September", "10": "October"}[m[5:]]
            t = VGroup(tx(name, 18, WHITE, bold=True), tx(word, 14, col)).arrange(DOWN, buff=0.1).move_to(box)
            months_.add(VGroup(box, t))
        months_.arrange(RIGHT, buff=0.4).move_to([0, 0.2, 0])
        cap = tx("the Census Bureau's monthly sales at building-material and garden stores", 16, DATA).next_to(months_, DOWN, buff=0.35)
        src = source(f"US Census Bureau via ALFRED (MRTSSM444USN as published on {U['vintage']}); The Home Depot, "
                     "Form 8-K of 17 November 2026", size=12)
        beat(self,
             "<bookmark mark='a'/> Watch the craft at work on one company and one quarter. The Home Depot reported its third "
             "quarter, August to October 2026, on the seventeenth of November. <bookmark mark='b'/> By the day before, the "
             "Census Bureau had published what all of America's building-material and garden stores sold in August. "
             "<bookmark mark='c'/> September's figure came out only after the company reported, <bookmark mark='d'/> and "
             "October's is still not out.",
             base=[src, rows, cap], steps=[VGroup(), months_[0], months_[1], months_[2]])

    def reveal(self):
        U = R["run"]
        miss = 100 * (U["nowcast"] / U["now_actual"] - 1)
        nmiss = 100 * (U["naive_now"] / U["now_actual"] - 1)
        c = stat_cards([(bn(U["nowcast"], 1), f"our forecast, from August alone ({miss:+.1f}%)", BOTH),
                        (bn(U["now_actual"], 1), "what The Home Depot reported", ACTUAL),
                        (bn(U["naive_now"], 1), f"last year, grown at last quarter's rate ({nmiss:+.1f}%)", NAIVE)],
                       y=0.4, size=36, span=12.4)
        tag = estimate_tag("the Works (works/analyst.py), on the data as published on 16 November 2026", size=12)
        beat(self,
             "<bookmark mark='a'/> From August, last year's pattern and the company's own filings, our model, a few lines "
             f"of code fed only what was public, forecast sales of {U['nowcast']:.1f} billion dollars. <bookmark mark='b'/> The company reported "
             f"{U['now_actual']:.1f} billion: a miss of {abs(miss):.1f} per cent. <bookmark mark='c'/> And the laziest "
             f"forecast there is, last year's quarter grown at last quarter's rate, said {U['naive_now']:.1f} billion, and "
             f"missed by only {abs(nmiss):.1f} per cent. One quarter proves nothing either way; chapter one scores "
             f"{U['scores']['drift']['n']} of them.",
             base=[tag], steps=list(c))

    def units(self):
        lines = [("what is measured: a forecast, and how far it missed", NEW),
                 ("who pays for the analysis, and what that does to it", CASH),
                 ("the analyst's tools: filings, data, people, a model", CORE),
                 ("and the law on what an analyst may know", DEAD)]
        lines_beat(self,
                   "<bookmark mark='a'/> So this film measures one thing above all: a forecast, and how far it missed. "
                   "<bookmark mark='b'/> It follows the money that pays for analysis, because who pays shapes what gets "
                   "written. <bookmark mark='c'/> It opens the analyst's toolbox: the filings, public data, conversations and "
                   "a model. <bookmark mark='d'/> And it walks the line the law draws around what an analyst may know, and "
                   "from whom.",
                   lines, "the film's yardsticks")

    def question(self):
        lines = VGroup(tx("who is paid to understand industries?", 20, NEW, bold=True),
                       tx("how do they actually do it, and who pays them?", 19, CORE, bold=True),
                       tx("and can they forecast?", 19, LIVE, bold=True)).arrange(DOWN, aligned_edge=LEFT, buff=0.4).move_to([0, 0.2, 0])
        tag = estimate_tag("the questions of this part", size=12)
        beat(self,
             "This is the first part of the last act, about the jobs of the people who study industries for a living. "
             "<bookmark mark='a'/> Who are they? <bookmark mark='b'/> How do they actually do the work, and who pays for "
             "it? <bookmark mark='c'/> And can they forecast, or do they only explain afterwards?",
             base=[tag], steps=list(lines))

    def title(self):
        card_ = part_title(PART, ASK)
        if card_.width > 13:
            card_.scale_to_fit_width(13)
        with self.voiceover("Industry, Built. Part sixty-two: the analyst. Who is paid to understand industries, and how do "
                            "they actually do it?"):
            self.play(FadeIn(card_[0]), FadeIn(card_[1:3], shift=UP * 0.15), run_time=1.0)
            self.play(Create(card_[3]), Write(card_[4]), run_time=2)
        self.clear_scene()
