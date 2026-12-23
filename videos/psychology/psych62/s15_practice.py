from __future__ import annotations

from videos.psychology.psych62.common import *  # noqa: F403


class Practice(VoiceoverScene):
    def construct(self):
        card_section(self, 14, r"In practice: \ the roles", r"Where does this series lead, \ as work?",
                     scale=("society",))
        self.roles()

    def roles(self):
        board_section(self, [
            ("flask book", r"research", MODEL),
            ("two_chairs heart", r"the clinic", CARE),
            ("person laptop", r"people and products", PERSON),
            ("office_tower schoolhouse", r"organizations and policy", GOOD),
            ("ruler clipboard", r"measurement and data", SYMP),
        ], narration="Where does this series lead, as work? <bookmark mark='a'/> To research, in universities and in industry: "
           "Acts One, Eleven and Thirteen. <bookmark mark='b'/> To the clinic: clinical psychology and the allied "
           "professions, each with its own training and licensing, prepared for by Act Ten and Part 57. "
           "<bookmark mark='c'/> To people and products: user research, human factors and design, Parts 51 and 52. "
           "<bookmark mark='d'/> To organizations and policy: selection, education, behavioural policy and law, "
           "Parts 53 to 56. <bookmark mark='e'/> And to measurement and data: psychometrics, experimentation, and "
           "the evaluation of AI, Parts 44 to 50 and 60.")
