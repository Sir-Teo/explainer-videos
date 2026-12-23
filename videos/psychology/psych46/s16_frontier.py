from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B

from videos.psychology.psych46.common import *  # noqa: F403


class Frontier(VoiceoverScene):
    def construct(self):
        self.card()
        self.three()
        self.open_questions()

    def card(self):
        card = chapter_card(15, r"Frontier: \ causes, \ preferences and simulated respondents", r"What is next for "
                            r"choice and surveys?", lit={2014: r"Hainmueller et al."}, part=PART,
                            scale=("person", "society"), marr=("what", "how"))
        with self.voiceover("Chapter fifteen. Frontier: causes, preferences and simulated respondents."):
            self.play(FadeIn(card, shift=UP * 0.2))
        self.clear_scene()

    def three(self):
        tag = published_tag(r"Hainmueller, Hopkins \& Yamamoto (2014)")
        with self.voiceover(
            "Three frontiers. <bookmark mark='a'/> Conjoint for causes. Political scientists randomize the "
            "attributes of candidates or immigrants in conjoint tasks, and read the average effect of each attribute "
            "as causal. <bookmark mark='b'/> Learning preferences. Recommender systems learn from clicks, and language "
            "models are tuned to human preferences with a Bradley-Terry model of which of two answers people prefer. "
            "Thurstone's method is inside them. <bookmark mark='c'/> And simulated respondents: language models "
            "answering survey questions in the voice of a person. Cheap, fast, and of unknown validity. Part 60 "
            "returns to them."
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(B.pair(B.say_(r"3", "#5AC8FA"), D.scales(), h=2.6, w=3.6, buff=0.7), r"choice, at three frontiers"),
                B.Panel(B.pair(B.pic("options"), B.pic("dice"), h=2.6, w=3.6, buff=0.7), r"mix up a candidate's traits, and see why"),
                B.Panel(B.pair(B.pic("robot_head"), D.scales(), h=2.6, w=3.6, buff=0.7), r"chatbots learn from “which is better?”"),
                B.Panel(B.pair(B.pic("robot_head"), B.pic("clipboard"), B.say_(r"?", "#B79CFF"), h=2.2, w=3.0, buff=0.6), r"and machines that answer for people"),
            ], tag=tag)
        self.clear_scene()

    def open_questions(self):
        with self.voiceover(
            "Open questions. <bookmark mark='a'/> When do stated choices in a survey predict what people actually "
            "buy, vote for, or do? <bookmark mark='b'/> Can one model of comparison explain all three context "
            "effects, and how they depend on time? <bookmark mark='c'/> How should a model of preferences handle "
            "people who disagree, rather than average them away? <bookmark mark='d'/> And when, if ever, can "
            "simulated respondents stand in for real ones?"
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.pair(B.say_(r"4", "#5AC8FA"), B.say_("?", "#5AC8FA"), h=2.6, w=3.6, buff=0.7), r"open questions"),
                B.Panel(B.then(B.pair(B.pic("clipboard")), B.pair(D.cart(2.4), B.say_("?", "#FF7A7A"))), r"when do words become purchases?"),
                B.Panel(B.row(B.named(B.pair(B.say_(r"1", "#4CD98A")), r"model", size=40), B.pic("two_paths"), B.say_("?", "#4CD98A"), buff=0.9), r"one account of every context effect?"),
                B.Panel(B.pair(B.pic("two_crowds"), B.say_("?", "#B79CFF"), h=2.6, w=3.6, buff=0.7), r"what if people simply disagree?"),
                B.Panel(B.pair(B.pic("robot_head"), B.say_(r"$=$", "#FF9F43"), B.people(5, "#FF9F43"), B.say_("?", "#FF9F43"), h=1.9, w=2.4), r"can simulated people stand in?"),
            ])
        self.clear_scene()
