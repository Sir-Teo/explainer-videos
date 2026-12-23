from __future__ import annotations

from videos.psychology.psych58.common import *  # noqa: F403


class Frontier(VoiceoverScene):
    def construct(self):
        card_section(self, 15, r"Frontier: \ one principle?", r"What would settle it?", scale=("brain", "person"))
        self.new()
        self.open()

    def new(self):
        board_section(self, [
            ("chip_stack magnifier", r"layer by layer", MODEL),
            ("brain snip", r"efficient memory", PERSON),
            ("photo > neural_net = brain ?", r"deep networks as models", GOOD),
            ("robot_head magnifier", r"sparse features in AI", SYMP),
        ], narration="What would settle it? First, what's new. <bookmark mark='a'/> Recordings across cortical layers and "
           "areas, shared openly, and designed to test predictive coding against adaptation. <bookmark mark='b'/> "
           "Rate-distortion accounts of working memory, and of what's forgotten. <bookmark mark='c'/> Deep networks "
           "trained on images predict visual cortex's responses, and which objective makes them brain-like is an "
           "open test. <bookmark mark='d'/> And Olshausen and Field's method has been revived to read the features "
           "inside language models.")

    def open(self):
        board_section(self, [
            ("slots brain ?", r"capacity", AUTH),
            ("neuron growth_line ?", r"learning", MODEL),
            ("dice trophy ?", r"risk", PERSON),
            ("target brain ?", r"objectives", GOOD),
        ], narration="And the open problems. <bookmark mark='a'/> A normative account of why working memory and attention have "
           "the limits they do. <bookmark mark='b'/> Which learning rule cortex actually uses. <bookmark mark='c'/> "
           "Whether any unified theory makes a risky prediction that the special theories don't. "
           "<bookmark mark='d'/> And what the brain is optimizing, if anything, beyond each sense's code.")
