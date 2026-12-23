from __future__ import annotations

from videos.psychology.psych61.common import *  # noqa: F403


class Practice(VoiceoverScene):
    def construct(self):
        card_section(self, 14, r"In practice: \ commissioning research that holds up", r"You are paying for a "
                     r"study. \ What do you ask for?", scale=("society",))
        self.where()
        self.contract()

    def where(self):
        board_section(self, [
            ("briefcase clipboard flask", r"research operations", MODEL),
            ("ab laptop", r"experimentation platforms", PERSON),
            ("crystal trophy", r"forecasting", GOOD),
            ("coin quill", r"funders and editors", SYMP),
        ], narration="Where is this a job? <bookmark mark='a'/> In research operations: running studies at scale in companies, "
           "with panels, quality checks, and registries of what was run. <bookmark mark='b'/> On experimentation "
           "platforms, which run thousands of online experiments a year, with guardrails against peeking and "
           "forking paths. <bookmark mark='c'/> In forecasting: tournaments and markets that score predictions about "
           "which findings will hold, as in Part 50. <bookmark mark='d'/> And among funders and editors, who design "
           "the incentives: registered reports, data policies and replication grants.")

    def contract(self):
        board_section(self, [
            ("two_paths ruler", r"what decision? what size would change it?", WHITE),
            ("lock clipboard", r"the plan, registered first", MODEL),
            ("coin > flask !trophy", r"pay for the study, not the result", GOOD),
            ("p10 world speech", r"who, where, in what language", PERSON),
            ("folder repeat", r"data, code, and a second try", YOU),
        ], narration="You're paying for a study. What do you ask for? <bookmark mark='a'/> The decision the study will inform, "
           "and the smallest effect that would change it. <bookmark mark='b'/> A registered plan: the hypotheses, a "
           "sample size from a power analysis, the primary outcome, and the analysis code. <bookmark mark='c'/> "
           "Payment for the study, not for the result. That's the registered-report rule. <bookmark mark='d'/> The "
           "sample described: who, where, how they were recruited, and in what language. <bookmark mark='e'/> And "
           "data and code delivered, with a replication budgeted if the decision is large.")
