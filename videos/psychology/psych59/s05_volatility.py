from __future__ import annotations

from videos.psychology.psych59.common import *  # noqa: F403


class Volatility(VoiceoverScene):
    def construct(self):
        card_section(self, 4, r"Learning under uncertainty", r"Does anxiety change how fast people learn?")
        self.browning()
        self.hgf()

    def browning(self):
        board_section(self, [
            ("cycle_wave growth_line", r"in a changing world, learn faster", WHITE),
            ("person cloud_head gauge_face", r"anxious people adjusted less", AUTH),
            ("dice brain ?", r"is anxiety trouble reading uncertainty?", MODEL),
            ("p15 ?", r"larger samples: not always found", PERSON),
        ], narration="Does anxiety change how fast people learn? <bookmark mark='a'/> In 2007 Timothy Behrens and colleagues "
           "found that people raise their learning rate when the world is volatile, as Part 17's Bayesian learner "
           "should. <bookmark mark='b'/> In 2015 Michael Browning and colleagues found that in a task alternating "
           "stable and volatile blocks, people high in trait anxiety adjusted their learning rate less. "
           "<bookmark mark='c'/> The account: anxiety as a difficulty in using the world's statistics to set how much "
           "to learn. <bookmark mark='d'/> Later studies with larger samples found the deficit inconsistently.", tag=published_tag(r"Browning et al.\ (2015)"))

    def hgf(self):
        board_section(self, [
            ("star or reject", r"level 1", PERSON),
            ("random_walk", r"level 2", MODEL),
            ("cycle_wave gauge_face", r"level 3", SYMP),
            ("gauge_face growth_line", r"learning rate", GOOD),
            ("person gauge_face", r"the parameters", AUTH),
        ], narration="A model built for this is the hierarchical Gaussian filter, here in outline. <bookmark mark='a'/> Level "
           "one is what happens on each trial, reward or not. <bookmark mark='b'/> Level two is the tendency the "
           "outcomes come from, drifting over time. <bookmark mark='c'/> Level three is how fast that tendency "
           "drifts: the volatility. <bookmark mark='d'/> The learning rate falls out of the model, higher when "
           "volatility is believed to be high, like a Kalman filter's gain. <bookmark mark='e'/> And the parameters, "
           "how much a person believes the world changes and how fast they update that belief, are candidate "
           "computational targets.", tag=published_tag(r"Mathys et al.\ (2011)"))
