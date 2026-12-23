from __future__ import annotations

from videos.psychology.psych60.common import *  # noqa: F403


class Frontier(VoiceoverScene):
    def construct(self):
        card_section(self, 15, r"Frontier: \ two sciences of minds", r"What happens when both kinds of mind are "
                     r"studied together?", scale=("person", "society"))
        self.new()
        self.open()

    def new(self):
        board_section(self, [
            ("flask*4 > robot_head", r"models of many experiments", MODEL),
            ("magnifier neural_net", r"interpretability", PERSON),
            ("dice mortarboard robot_head", r"field experiments", GOOD),
            ("brain calendar ?", r"people learning with AI", SYMP),
        ], narration="What happens when both kinds of mind are studied together? First, what's new. <bookmark mark='a'/> "
           "Networks fine-tuned on trial-level data from many experiments are proposed as general models of human "
           "choice, and judged by experiments they haven't seen. <bookmark mark='b'/> Interpretability reads "
           "features and circuits inside models, turning neuroscience's methods on machines. <bookmark mark='c'/> "
           "Field experiments randomize AI tutors, advisers and companions in daily use. <bookmark mark='d'/> And "
           "studies of people learning with AI ask what assistance does to skill, memory and belief over months.")

    def open(self):
        board_section(self, [
            ("flask robot_head calendar", r"machine behaviour", MODEL),
            ("brain gear magnifier", r"mechanistic models", PERSON),
            ("world robot_head ?", r"pervasive AI", AUTH),
            ("robot_head heart ?", r"minds", YOU),
        ], narration="And the open problems. <bookmark mark='a'/> A science of machine behaviour, with psychology's hard-won "
           "methods, and results dated by model version. <bookmark mark='b'/> Models of cognition that are also "
           "mechanisms you can inspect. <bookmark mark='c'/> The effects of pervasive AI on human learning, belief "
           "and relationships, measured causally. <bookmark mark='d'/> And what it would take to know whether a "
           "machine has experiences.")
