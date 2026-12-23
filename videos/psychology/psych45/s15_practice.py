from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B

from videos.psychology.psych45.common import *  # noqa: F403


class Practice(VoiceoverScene):
    def construct(self):
        self.card()
        self.where()
        self.machines()

    def card(self):
        card = chapter_card(14, r"In practice: \ exams, \ clinics and machines", r"Where does item response theory "
                            r"run?", lit=(), part=PART, scale=("person", "society"), marr=("how",))
        with self.voiceover("Chapter fourteen. In practice: exams, clinics and machines."):
            self.play(FadeIn(card, shift=UP * 0.2))
        self.clear_scene()

    def where(self):
        with self.voiceover(
            "Where it runs. <bookmark mark='a'/> Admission and licensing exams, many of them adaptive. New items are "
            "tried out unscored inside live tests, then calibrated. <bookmark mark='b'/> Language tests that place "
            "people on a common scale of levels. <bookmark mark='c'/> Clinical item banks for symptoms such as fatigue, "
            "pain and depression, where a handful of adaptive questions replaces a long form. "
            "<bookmark mark='d'/> And learning platforms, where knowledge tracing and Elo ratings decide the next "
            "exercise."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.pair(D.laptop(2.4), B.pic("world"), h=2.6, w=3.6, buff=0.7), r"where does it run?"),
                B.Panel(B.pair(D.mortarboard(2.6), B.pic("exam"), h=2.6, w=3.6, buff=0.7), r"exams, with new questions hidden inside"),
                B.Panel(B.pair(B.pic("speech"), B.pic("steps"), h=2.6, w=3.6, buff=0.7), r"language levels"),
                B.Panel(B.pair(D.stethoscope(), B.pic("clipboard"), h=2.6, w=3.6, buff=0.7), r"the clinic: a few questions, not fifty"),
                B.Panel(B.pair(B.pic("puzzle"), B.pic("growth_line"), h=2.6, w=3.6, buff=0.7), r"apps that choose your next exercise"),
            ])
        self.clear_scene()

    def machines(self):
        with self.voiceover(
            "And one new kind of test-taker. <bookmark mark='a'/> Benchmarks for AI systems are tests: items of "
            "different difficulty and discrimination, given to many test-takers. <bookmark mark='b'/> Fit an item "
            "response model to the systems' answers, and a small set of informative items ranks systems almost as "
            "well as thousands. <bookmark mark='c'/> Items with low or negative discrimination are often mislabelled, "
            "and an item every system gets right tells you nothing. <bookmark mark='d'/> The same questions apply. Is "
            "the item calibrated? Does it function the same for every kind of system? And is the scale stable as the "
            "systems change? Statistics, Built takes this up in Part 64."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.pair(B.pic("robot_head"), B.pic("exam"), h=2.6, w=3.6, buff=0.7), r"a new kind of test-taker"),
                B.Panel(B.pair(B.say_(r"$10^4$", "#FF7A7A"), B.pic("exam"), B.pic("robot_head"), h=2.2, w=3.0, buff=0.6), r"a benchmark is a test"),
                B.Panel(B.then(B.pair(B.pic("sieve")), B.pair(B.pic("target"))), r"a few good items rank almost as well"),
                B.Panel(B.pair(B.crossed(B.pic("exam")), D.magnifier(), h=2.6, w=3.6, buff=0.7), r"bad items are often mislabelled ones"),
                B.Panel(B.pair(D.scales(), B.pic("clock"), B.say_("?", "#FF9F43"), h=2.2, w=3.0, buff=0.6), r"calibrated, fair, and stable?"),
            ])
        self.clear_scene()
