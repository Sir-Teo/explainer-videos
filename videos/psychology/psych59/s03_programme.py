from __future__ import annotations

from videos.psychology.psych59.common import *  # noqa: F403


class Programme(VoiceoverScene):
    def construct(self):
        card_section(self, 2, r"The programme", r"What is computational psychiatry trying to do?", marr=("how",))
        self.two()
        self.delivered()

    def two(self):
        board_section(self, [
            ("gear brain", r"theory-driven", MODEL),
            ("table > crystal", r"data-driven", PERSON),
            ("gear + table", r"the bridge", GOOD),
            ("ruler repeat", r"the shared demand", AUTH),
        ], narration="What is computational psychiatry trying to do? <bookmark mark='a'/> The theory-driven route fits a model "
           "of a mechanism, learning, inference or choice, to a task, and treats the parameters as the place where a "
           "disorder lives. Quentin Huys, Tiago Maia and Michael Frank set it out in 2016. <bookmark mark='b'/> The "
           "data-driven route uses machine learning on many measurements to predict diagnosis, course or treatment "
           "response, with or without a mechanism. <bookmark mark='c'/> The bridge fits mechanistic models, then uses "
           "their parameters as features for prediction. <bookmark mark='d'/> Both routes need measurements that are "
           "reliable in individuals, and predictions that hold in new samples.", tag=published_tag(r"Huys, \ Maia \& Frank (2016)"))

    def delivered(self):
        board_section(self, [
            ("two_crowds shield_check", r"solid differences between groups", GOOD),
            ("laptop p15", r"bigger samples, better tasks", MODEL),
            ("!clipboard hospital", r"and no clinical test yet", AUTH),
            ("ruler repeat world", r"why: reliability, replication, travel", YOU),
        ], narration="What has it delivered so far? <bookmark mark='a'/> Robust group findings: altered learning from punishment "
           "in depression, reduced model-based control along a compulsivity dimension, and aberrant salience in "
           "psychosis. <bookmark mark='b'/> New tasks and models, and large online samples that make individual "
           "differences possible to study. <bookmark mark='c'/> But no validated clinical test yet. No parameter is "
           "used to diagnose, or to choose a treatment, in routine care. <bookmark mark='d'/> The reasons are this "
           "part's chapters: reliability, replication and generalization.")
