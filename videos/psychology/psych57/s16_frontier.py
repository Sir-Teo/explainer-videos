from __future__ import annotations

from videos.psychology.psych57.common import *  # noqa: F403


class Frontier(VoiceoverScene):
    def construct(self):
        card_section(self, 15, r"Frontier: \ care in the moment", r"Can help arrive exactly when it is needed?",
                     scale=("person", "society"))
        self.new()
        self.open()

    def new(self):
        board_section(self, [
            ("phone clock hand", r"just-in-time interventions", MODEL),
            ("robot_head speech heart ?", r"chatbots in care", PERSON),
            ("bolt causal_graph", r"causal evidence on stress", GOOD),
            ("two_paths person target", r"precision care", SYMP),
        ], narration="Can help arrive exactly when it's needed? <bookmark mark='a'/> Just-in-time adaptive interventions use "
           "phone sensors and brief questions to decide when to offer help, and they're tested by Part 47's "
           "micro-randomized trials. <bookmark mark='b'/> Chatbots offer support and therapy exercises, with early "
           "trials, and Part 60's questions about safety and trust. <bookmark mark='c'/> Natural experiments and "
           "genetic designs are separating stress from what comes with it. <bookmark mark='d'/> And precision care "
           "would predict who benefits from which step, instead of trying each in turn.")

    def open(self):
        board_section(self, [
            ("!phone ?", r"engagement", AUTH),
            ("capsule speech shield_check", r"placebo, \ used ethically", MODEL),
            ("clipboard coin calendar", r"measurement", PERSON),
            ("world p10/3", r"equity", GOOD),
        ], narration="And the open problems. <bookmark mark='a'/> Engagement: why people stop using help that works, and what "
           "keeps them. <bookmark mark='b'/> Placebo, used ethically: how to harness expectation without deception. "
           "<bookmark mark='c'/> Measurement: outcomes people care about, measured cheaply, every week. "
           "<bookmark mark='d'/> And equity: who the systems miss, and why.")
