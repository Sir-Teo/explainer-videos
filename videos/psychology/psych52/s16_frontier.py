from __future__ import annotations

from videos.psychology.psych52.common import *  # noqa: F403


class Frontier(VoiceoverScene):
    def construct(self):
        card_section(self, 15, r"Frontier: \ simulated users", r"Can a model of a person test a design for us?",
                     scale=("person", "society"))
        self.new()
        self.open()

    def new(self):
        board_section(self, [
            ("robot_head eye hand", r"simulated users who see, move and err", MODEL),
            ("robot_head > controller", r"learned users, with human limits", PERSON),
            ("robot_head*4 ?", r"language models as participants?", AUTH),
            ("person + robot_head clock", r"test the pair, not the model alone", GOOD),
        ], narration="Can a model of a person test a design for us? <bookmark mark='a'/> Cognitive architectures can now see a "
           "screen, move a simulated hand and make errors, and run on a design before anyone builds it. "
           "<bookmark mark='b'/> Reinforcement-learning agents, bounded by human limits, an approach called "
           "computational rationality, are used to optimize layouts and keyboards. <bookmark mark='c'/> Language "
           "models are offered as simulated users, answering surveys or trying an interface. They're cheap, and of "
           "unknown fidelity, which was Part 46's warning. <bookmark mark='d'/> And evaluating AI interfaces means "
           "measuring the human with the assistant: time, errors and over-reliance, not the model's benchmark score.")

    def open(self):
        board_section(self, [
            ("robot_head = person ?", r"fidelity", MODEL),
            ("clock shield_check reject ?", r"time is modelled well; errors aren't", AUTH),
            ("calendar*3", r"months, not one session", PERSON),
            ("world person ?", r"whose user", GOOD),
        ], narration="And the open problems. <bookmark mark='a'/> Fidelity: how close must a simulated user be before its "
           "verdict on a design can be trusted? <bookmark mark='b'/> Errors: models of time are good, and models of "
           "errors and learning are much weaker. <bookmark mark='c'/> Long-term use: habits, fatigue and trust over "
           "months, not one session. <bookmark mark='d'/> And whose user: simulated users built from one population "
           "may design for that population only.")
