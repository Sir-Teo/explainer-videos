from __future__ import annotations

from videos.psychology.psych53.common import *  # noqa: F403


class Algorithms(VoiceoverScene):
    def construct(self):
        card_section(self, 9, r"Algorithms in hiring", r"What does a model learn from past hiring?",
                     scale=("society",))
        self.learned()
        self.audit()

    def learned(self):
        board_section(self, [
            ("folder > robot_head", r"it learns whatever past choices rewarded", WHITE),
            ("robot_head !lease", r"2018: marked down for words linked to women", AUTH),
            ("robot_head person ?", r"its target was judgement, not performance", MODEL),
            ("!mask mortarboard calendar", r"hide the group; the clues remain", PERSON),
        ], narration="What does a model learn from past hiring? <bookmark mark='a'/> A model trained to predict who was hired, "
           "or who was rated well, learns whatever those decisions rewarded. <bookmark mark='b'/> In 2018, reports "
           "described a large company's experimental resume screen that marked down words associated with women, "
           "learned from a decade of mostly male hires. The company dropped it. <bookmark mark='c'/> It's the "
           "criterion problem again. The model's target was past human judgement, not performance. "
           "<bookmark mark='d'/> And removing a group label doesn't remove the group. Colleges, clubs and gaps in a "
           "career are proxies.")

    def audit(self):
        board_section(self, [
            ("scatter target", r"does it predict, in a new sample?", GOOD),
            ("p10/3 scales", r"who gets through, group by group", MODEL),
            ("city gavel calendar", r"New York: a bias audit every year", PERSON),
            ("speech robot_head person", r"tell candidates it's being used", SYMP),
        ], narration="So how do you audit an algorithm? <bookmark mark='a'/> Ask the same question as for any test: does the "
           "score predict performance, measured well, in a new sample? <bookmark mark='b'/> Compute selection rates "
           "by group and the impact ratio, on real applicants. <bookmark mark='c'/> Some laws now require it. New "
           "York City has required yearly independent bias audits of automated hiring tools since 2023. "
           "<bookmark mark='d'/> And tell candidates that a tool is used, and what it measures.")
