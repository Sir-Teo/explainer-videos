from __future__ import annotations

from videos.psychology.psych58.common import *  # noqa: F403


class Learning(VoiceoverScene):
    def construct(self):
        card_section(self, 11, r"Learning rules", r"How does a brain learn what to predict?", scale=("brain",),
                     marr=("how",))
        self.backprop()
        self.meta()

    def backprop(self):
        board_section(self, [
            ("neural_net > !brain", r"the problem", WHITE),
            ("shuffle > neural_net", r"feedback alignment", MODEL),
            ("reject > neural_net", r"predictive coding", PERSON),
            ("magnifier brain ?", r"the review", GOOD),
        ], narration="How does a brain learn what to predict? <bookmark mark='a'/> Deep networks learn by sending exact error "
           "gradients backward through every synapse, and neurons can't obviously do that. <bookmark mark='b'/> But "
           "random backward weights still teach a network, which Timothy Lillicrap and colleagues called feedback "
           "alignment. <bookmark mark='c'/> And predictive coding's error units, once settled, approximate "
           "backpropagation's gradients, as James Whittington and Rafal Bogacz showed. <bookmark mark='d'/> In a "
           "2020 review, Lillicrap and colleagues argued the brain may approximate backpropagation with local "
           "signals and feedback. It hasn't been tested in detail.", tag=published_tag(r"Lillicrap et al.\ (2020)"))

    def meta(self):
        board_section(self, [
            ("bolt > brain", r"dopamine slowly trains the network", WHITE),
            ("neural_net > bolt", r"the network learns to learn, fast", MODEL),
            ("monkey puzzle growth_line", r"like monkeys, faster at each new puzzle", GOOD),
            ("robot_head speech", r"and like today's language models", YOU),
        ], narration="There's a second kind of learning. <bookmark mark='a'/> Part 17's dopamine prediction error trains slow "
           "weights in prefrontal cortex. <bookmark mark='b'/> In 2018 Jane Wang and colleagues showed that a "
           "recurrent network trained this way learns, in its activity, a fast learning algorithm of its own. "
           "<bookmark mark='c'/> It reproduced Harry Harlow's learning sets: monkeys that get faster at each new "
           "problem of a kind. <bookmark mark='d'/> The same idea runs today's language models, which learn from "
           "examples in the prompt without changing a weight. That's Part 60.")
