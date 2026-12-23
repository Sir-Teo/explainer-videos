from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B

from videos.psychology.psych41.common import *  # noqa: F403


class Frontier(VoiceoverScene):
    def construct(self):
        self.card()
        self.three()
        self.open_questions()

    def card(self):
        card = chapter_card(15, r"Frontier: \ precision, \ polygenic scores and new drugs", r"What is still unknown?",
                            lit=(), part=PART, scale=("molecule", "circuit", "person"), marr=("what", "how"))
        with self.voiceover("Chapter fifteen. Frontier: precision, polygenic scores and new drugs."):
            self.play(FadeIn(card, shift=UP * 0.2))
        self.clear_scene()

    def three(self):
        with self.voiceover(
            "At the frontier, three ideas. <bookmark mark='a'/> Precision: predictive-coding accounts must make "
            "predictions that rival accounts don't, and measure precision in a person rather than fit it afterwards. "
            "That's Parts 58 and 59. <bookmark mark='b'/> Polygenic scores: they predict schizophrenia risk better "
            "than chance across a population, but explain a small share of it, too little to diagnose or screen one "
            "person. <bookmark mark='c'/> New drugs: in 2024 the American regulator approved the first antipsychotic "
            "that doesn't act mainly by blocking dopamine D2 receptors, but on muscarinic acetylcholine receptors. "
            "<bookmark mark='d'/> Each tests this part's models. If psychosis runs through dopamine, a drug that "
            "works upstream of it is a clue to the circuit."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.pair(B.say_(r"3", "#5AC8FA"), B.pic("two_paths"), h=2.6, w=3.6, buff=0.7), r"three ideas at the frontier"),
                B.Panel(B.pair(B.pic("ruler"), B.pic("brain"), h=2.6, w=3.6, buff=0.7), r"precision: measure it, don't fit it afterwards"),
                B.Panel(B.pair(B.pic("helix"), B.pic("crowd_dots"), h=2.6, w=3.6, buff=0.7), r"gene scores: a crowd, not a person"),
                B.Panel(B.pair(D.pill_bottle(2.2), B.crossed(D.drop(1.6)), h=2.6, w=3.6, buff=0.7), r"2024: a drug that doesn't block dopamine first"),
                B.Panel(B.pair(B.pic("synapse"), D.gear(), h=2.6, w=3.6, buff=0.7), r"a clue to the circuit"),
            ])
        self.clear_scene()

    def open_questions(self):
        with self.voiceover(
            "So, open questions. Are priors too weak in psychosis, too strong, or both at different levels? "
            "<bookmark mark='b'/> Is hallucination-proneness a trait, a state, or both? <bookmark mark='c'/> Why do "
            "most people who use drugs never become addicted? <bookmark mark='d'/> How much of the rise in autism and "
            "ADHD diagnoses is a change in people, and how much a change in diagnosis? <bookmark mark='e'/> And can "
            "the transdiagnostic dials be measured reliably in one person?"
        ) as vo:
            B.storyboard(self, vo, "bcde", [
                B.Panel(B.pair(D.scales(), B.pic("crystal"), B.say_("?", "#5AC8FA"), h=2.2, w=3.0, buff=0.6), r"open: too weak, too strong, or both?"),
                B.Panel(B.pair(B.pic("ear"), B.pic("clock"), B.say_("?", "#FF7A7A"), h=2.2, w=3.0, buff=0.6), r"a trait, a state, or both?"),
                B.Panel(B.pair(B.people(5, "#4CD98A"), D.pill_bottle(2.2), B.say_("?", "#4CD98A"), h=2.2, w=3.0, buff=0.6), r"why do most users never become addicted?"),
                B.Panel(B.pair(B.pic("growth_line"), B.pic("clipboard"), B.say_("?", "#B79CFF"), h=2.2, w=3.0, buff=0.6), r"more cases, or more diagnosis?"),
                B.Panel(B.pair(B.pic("lever"), B.pic("ruler"), B.say_("?", "#FF9F43"), h=2.2, w=3.0, buff=0.6), r"can the dials be measured in one person?"),
            ])
        self.clear_scene()
