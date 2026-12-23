from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B

from videos.psychology.psych48.common import *  # noqa: F403


class Practice(VoiceoverScene):
    def construct(self):
        self.card()
        self.where()
        self.phenotype()

    def card(self):
        card = chapter_card(14, r"In practice: \ phenotypes, \ users and tutors", r"Where do fitted models of "
                            r"behaviour run?", lit=(), part=PART, scale=("person", "society"), marr=("how",))
        with self.voiceover("Chapter fourteen. In practice: phenotypes, users and tutors."):
            self.play(FadeIn(card, shift=UP * 0.2))
        self.clear_scene()

    def where(self):
        with self.voiceover(
            "Where fitted models of behaviour run. <bookmark mark='a'/> Computational phenotyping fits task models to "
            "patients, to describe what differs. Recovery and reliability come first, as Part 59 will show. "
            "<bookmark mark='b'/> User modelling fits learning and exploration to how people use a product, with the "
            "same trade-offs between parameters. <bookmark mark='c'/> Simulated users test a design before real ones: "
            "cheap, and only as good as the model's recovery and predictions. <bookmark mark='d'/> Tutoring systems "
            "run Part 45's knowledge tracing, a fitted model of each learner updated after every answer. "
            "<bookmark mark='e'/> And one checklist for all of them: simulate, recover, compare, check predictions, "
            "fit hierarchically, and never fit an average and call it a person."
        ) as vo:
            B.storyboard(self, vo, "abcde", [
                B.Panel(B.pair(D.gear(), D.person(2.2), h=2.6, w=3.6, buff=0.7), r"where fitted models of behaviour run"),
                B.Panel(B.pair(D.stethoscope(), B.pic("gauge_face"), h=2.6, w=3.6, buff=0.7), r"the clinic: what exactly differs?"),
                B.Panel(B.pair(B.pic("cursor"), B.pic("compass"), h=2.6, w=3.6, buff=0.7), r"products: do users explore or settle?"),
                B.Panel(B.pair(B.pic("robot_head"), D.laptop(2.4), h=2.6, w=3.6, buff=0.7), r"simulated users try the design first"),
                B.Panel(B.pair(D.schoolhouse(), B.pic("growth_line"), h=2.6, w=3.6, buff=0.7), r"tutors that follow each learner"),
                B.Panel(B.pair(B.pic("clipboard"), B.crossed(D.person(2.2)), h=2.6, w=3.6, buff=0.7), r"and never call an average a person"),
            ])
        self.clear_scene()

    def phenotype(self):
        board_section(self, [
            ("slots 200", r"a clinic, and a bandit task of 200 choices", WHITE),
            ("robot_head > slots > magnifier", r"simulate first: can the rate be recovered?", MODEL),
            ("scales clipboard", r"fit, compare, and check the behaviour", PERSON),
            ("two_crowds calendar", r"test the groups, then test again later", GOOD),
            ("!fan person", r"not stable? then it's no phenotype", YOU),
        ], narration="Here's a computational phenotype, worked. <bookmark mark='a'/> A clinic wants to know whether patients "
           "with anxiety learn from losses differently. It uses a bandit task, two hundred choices each. "
           "<bookmark mark='b'/> First, simulate the task with the candidate models, and check that the learning rate "
           "for losses is recoverable from two hundred choices. <bookmark mark='c'/> Fit hierarchically, compare "
           "models by cross-validation, and check that the winner reproduces stay-after-loss. <bookmark mark='d'/> "
           "Then test the group difference on the parameter, with its uncertainty, preregistered, and retest some "
           "patients to see whether the parameter is stable. <bookmark mark='e'/> A parameter that isn't "
           "recoverable, or isn't stable, isn't a phenotype, however good the story.")
