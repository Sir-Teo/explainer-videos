from __future__ import annotations

from videos.psychology.psych61.common import *  # noqa: F403


class Automation(VoiceoverScene):
    def construct(self):
        card_section(self, 11, r"Automating research", r"What can machines do in a lab, \ and what must stay human?")
        self.uses()
        self.checks()
        self.human()

    def uses(self):
        board_section(self, [
            ("robot_head bookshelf", r"assistants", MODEL),
            ("robot_head*3 clipboard", r"simulated participants", PERSON),
            ("robot_head magnifier", r"reviewers", GOOD),
            ("robot_head book repeat", r"the risk", AUTH),
        ], narration="What can machines do in a lab? <bookmark mark='a'/> As assistants: searching and summarizing the "
           "literature, writing analysis code, and checking it. <bookmark mark='b'/> As simulated participants: "
           "piloting materials and predicting results before a study, with Part 60's limits on silicon samples. "
           "<bookmark mark='c'/> As reviewers: checking statistics and reporting, as automated checkers of p-values "
           "already do. <bookmark mark='d'/> And the risk: fluent errors, invented references, and a literature that "
           "converges on what models already say.")

    def human(self):
        board_section(self, [
            ("? star", r"what is worth knowing", WHITE),
            ("person quill", r"someone who answers for every claim", MODEL),
            ("hand heart person", r"care for the people who take part", PERSON),
            ("scales magnifier", r"weighing the evidence, with reasons", GOOD),
        ], narration="So what must stay human? <bookmark mark='a'/> Choosing the question: what's worth knowing, and for whom. "
           "<bookmark mark='b'/> Responsibility: a named person answers for every claim and every number. "
           "<bookmark mark='c'/> Contact with people: consent, care, and the participants' own view of the study. "
           "<bookmark mark='d'/> And judgment of evidence: the Ledger's statuses are decisions, with reasons.")

    def checks(self):
        board_section(self, [
            ("laptop = book ?", r"run the code: does every number match?", WHITE),
            ("calculator reject", r"flag the numbers that can't be right", MODEL),
            ("lock = laptop", r"run what was registered, print what changed", GOOD),
            ("ruler ?", r"but was it the right question?", AUTH),
        ], narration="Some checks a machine can run on every paper. <bookmark mark='a'/> Computational reproducibility: rerun "
           "the authors' code on their data, and compare every number in the paper. Audits of journals with data "
           "policies have found many papers that can't be reproduced this way. <bookmark mark='b'/> Consistency: "
           "statcheck, GRIM and SPRITE from Part 50, run at submission. <bookmark mark='c'/> Preregistration as "
           "code, as in Part 43: the analysis that was registered is the analysis that runs, and any deviation is "
           "printed. <bookmark mark='d'/> And what none of them checks: whether the measure was valid, the sample "
           "apt, or the question worth asking.")
