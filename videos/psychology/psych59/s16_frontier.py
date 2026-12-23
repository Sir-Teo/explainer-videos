from __future__ import annotations

from videos.psychology.psych59.common import *  # noqa: F403


class Frontier(VoiceoverScene):
    def construct(self):
        card_section(self, 15, r"Frontier: \ a clinical-grade battery", r"What would a reliable computational "
                     r"assessment look like?", scale=("person", "society"))
        self.new()
        self.open()

    def new(self):
        board_section(self, [
            ("ruler star", r"reliability first", MODEL),
            ("house phone calendar", r"many short sessions", PERSON),
            ("world p15", r"large cohorts", GOOD),
            ("lock flask shield_check", r"registered validation", SYMP),
        ], narration="What would a reliable computational assessment look like? <bookmark mark='a'/> Reliability first: tasks "
           "redesigned and selected for retest reliability, with trial-level hierarchical models. "
           "<bookmark mark='b'/> Many short sessions: games played at home over weeks, averaging out bad days. "
           "<bookmark mark='c'/> Large cohorts: tens of thousands of online participants, and population cohorts with "
           "tasks, symptoms and follow-up. <bookmark mark='d'/> And registered validation: models frozen and tested "
           "in samples their builders never saw.")

    def open(self):
        board_section(self, [
            ("gear or bell_ring ?", r"mechanism or marker", AUTH),
            ("cycle_wave person ?", r"states and traits", MODEL),
            ("gauge_face > capsule trophy", r"treatment by parameter", GOOD),
            ("person speech heart", r"lived experience", PERSON),
        ], narration="And the open problems. <bookmark mark='a'/> Mechanism or marker: is a parameter a cause of illness, or only "
           "a sign of it? <bookmark mark='b'/> States and traits: parameters change with mood and sleep, so which "
           "part is the person? <bookmark mark='c'/> Treatment by parameter: a trial that assigns treatment by a "
           "computational measure, and wins. <bookmark mark='d'/> And lived experience: what patients count as "
           "getting better, built into the models.")
