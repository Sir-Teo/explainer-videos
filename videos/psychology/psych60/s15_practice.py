from __future__ import annotations

from videos.psychology.psych60.common import *  # noqa: F403


class Practice(VoiceoverScene):
    def construct(self):
        card_section(self, 14, r"In practice: \ evaluating a model", r"A team says its new model reasons better. \ "
                     r"How would you check?", scale=("society",))
        self.where()
        self.plan()

    def where(self):
        board_section(self, [
            ("exam robot_head", r"AI evaluation", MODEL),
            ("person + robot_head", r"human-AI interaction", PERSON),
            ("shield_check bolt", r"safety and alignment", AUTH),
            ("stethoscope briefcase", r"products and research", GOOD),
        ], narration="Where is this a job? <bookmark mark='a'/> In AI evaluation: designing benchmarks and studies of model "
           "behaviour, with psychometrics. <bookmark mark='b'/> In human-AI interaction: how people rely on, trust "
           "and work with systems, and how to calibrate that reliance. <bookmark mark='c'/> In safety and alignment: "
           "red-teaming, and tests of sycophancy, persuasion and deception. <bookmark mark='d'/> And in products and "
           "research: mental-health products held to clinical standards, and market research with synthetic "
           "respondents, validated against people.")

    def plan(self):
        d = load("separate")
        board_section(self, [
            ("quill ?", r"write down what ``better'' means", WHITE),
            ("exam = exam swap", r"new questions, each with a twin", MODEL),
            ("calculator exam*3", r"enough questions to see three points", PERSON),
            ("speech*3 lock", r"several wordings, fixed in advance", GOOD),
            ("intervals clipboard", r"one main score, with its interval", YOU),
        ], narration="Here's a worked evaluation plan. <bookmark mark='a'/> The construct: write down what reasons better "
           "means, and which tasks would show it. That's Part 3. <bookmark mark='b'/> The items: new ones, written "
           "after both models' training, with perturbed twins of each. <bookmark mark='c'/> The size: a three-point "
           "gain near seventy percent, paired on the same items, needs about eighteen hundred items, and more if the "
           "items are less correlated. <bookmark mark='d'/> The prompts: several phrasings, fixed in advance, the "
           "same for both models. <bookmark mark='e'/> And the report: a preregistered primary score with its "
           "interval, every phrasing's result, and the items where the models differ.")
