from __future__ import annotations

from videos.psychology.psych55.common import *  # noqa: F403


class Frontier(VoiceoverScene):
    def construct(self):
        card_section(self, 15, r"Frontier: \ predicting what works where", r"Can we know in advance which nudge "
                     r"will work?", scale=("society",))
        self.new()
        self.open()

    def new(self):
        board_section(self, [
            ("crystal trophy ?", r"forecasting", MODEL),
            ("target person", r"targeting", PERSON),
            ("scales p10/2", r"fairness", AUTH),
            ("repeat bookshelf", r"living evidence", GOOD),
        ], narration="Can we know in advance which nudge will work? <bookmark mark='a'/> Forecasting: experts and the public "
           "predicting megastudy results, mostly poorly, though calibration improves with feedback. "
           "<bookmark mark='b'/> Targeting: models learned from large trials of who responds, used to send each "
           "person the message that works for them. <bookmark mark='c'/> But targeting can give help to those easiest "
           "to move, not those who need it most. <bookmark mark='d'/> And living evidence: pooled trial registries, "
           "updated as trials finish, instead of one meta-analysis a decade.")

    def open(self):
        board_section(self, [
            ("pin > world ?", r"external validity", MODEL),
            ("!hand hourglass ?", r"persistence", PERSON),
            ("phone*6", r"general equilibrium", AUTH),
            ("bulb vs gavel", r"the system frame", GOOD),
        ], narration="And the open problems. <bookmark mark='a'/> External validity: what features of a site predict whether "
           "an effect transfers? <bookmark mark='b'/> Persistence: which changes last after the nudge stops, and why? "
           "<bookmark mark='c'/> General equilibrium: when everyone sends reminders, do reminders still work? "
           "<bookmark mark='d'/> And the system frame: how to weigh a cheap nudge against a costly rule that would do "
           "more.")
