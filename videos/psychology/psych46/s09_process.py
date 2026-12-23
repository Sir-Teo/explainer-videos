from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B

from videos.psychology.psych46.common import *  # noqa: F403


class Process(VoiceoverScene):
    def construct(self):
        self.card()
        self.four()
        self.satisficing()

    def card(self):
        card = chapter_card(8, r"Between the question and the answer", r"What does a respondent do?",
                            lit={1984: r"Tourangeau", 1991: r"Krosnick"}, part=PART, scale=("person",),
                            marr=("how",))
        with self.voiceover("Chapter eight. Between the question and the answer."):
            self.play(FadeIn(card, shift=UP * 0.2))
        self.clear_scene()

    def four(self):
        tag = published_tag(r"Tourangeau, Rips \& Rasinski (2000)")
        with self.voiceover(
            "A survey question looks like a measurement. It's really a small task. <bookmark mark='a'/> The "
            "respondent must comprehend it. In the past week, often, household: each word is read differently by "
            "different people. <bookmark mark='b'/> Retrieve: search memory for relevant episodes, with all of Part "
            "20's errors of forgetting and timing. <bookmark mark='c'/> Judge: combine what came to mind into an "
            "answer, by counting, estimating, or going by a general impression. <bookmark mark='d'/> And report: map "
            "the judgment onto the offered categories, and perhaps edit it to look good. <bookmark mark='e'/> Roger "
            "Tourangeau's model places every survey error at one of these steps, each with its own remedies."
        ) as vo:
            B.storyboard(self, vo, "abcde", [
                B.Panel(B.pair(B.pic("speech"), B.say_(r"?", "#5AC8FA"), h=2.6, w=3.6, buff=0.7), r"answering is a small task"),
                B.Panel(B.pair(D.book(), D.magnifier(), h=2.6, w=3.6, buff=0.7), r"one: understand it"),
                B.Panel(B.pair(B.pic("brain"), D.bookshelf(3.0), h=2.6, w=3.6, buff=0.7), r"two: search your memory"),
                B.Panel(B.pair(D.scales(), B.pic("head_ruler"), h=2.6, w=3.6, buff=0.7), r"three: make an estimate"),
                B.Panel(B.pair(B.pic("mask"), B.pic("clipboard"), h=2.6, w=3.6, buff=0.7), r"four: fit the boxes, and look good"),
                B.Panel(B.pair(D.magnifier(), B.pic("steps"), h=2.6, w=3.6, buff=0.7), r"every error lives at one of these"),
            ], tag=tag)
        self.clear_scene()

    def satisficing(self):
        tag = published_tag(r"Krosnick (1991)")
        with self.voiceover(
            "Doing all four steps carefully takes effort. <bookmark mark='a'/> Jon Krosnick argued in 1991 that when "
            "motivation or ability is low, respondents take shortcuts. He called it satisficing, Herbert Simon's word "
            "from Part 24. <bookmark mark='b'/> Weak satisficing: the first acceptable answer, agreeing, the middle "
            "category. <bookmark mark='c'/> Strong satisficing: don't know, the same answer down a whole grid, or "
            "random clicks. <bookmark mark='d'/> It rises with difficulty and fatigue: late in a long questionnaire, "
            "on hard questions, among less motivated respondents. <bookmark mark='e'/> The remedies are in the "
            "design: shorter surveys, clear questions, and reasons to care."
        ) as vo:
            B.storyboard(self, vo, "abcde", [
                B.Panel(B.pair(B.pic("steps"), B.pic("brain"), h=2.6, w=3.6, buff=0.7), r"four careful steps take effort"),
                B.Panel(B.pair(B.pic("shuffle"), B.pic("clock"), h=2.6, w=3.6, buff=0.7), r"so people take shortcuts"),
                B.Panel(B.pair(B.pic("clipboard"), B.pic("shield_check"), h=2.6, w=3.6, buff=0.7), r"weak: the first answer that will do"),
                B.Panel(B.pair(B.pic("clipboard"), B.pic("straight"), B.pic("dice"), h=2.2, w=3.0, buff=0.6), r"strong: one column, or random clicks"),
                B.Panel(B.pair(B.pic("clock"), B.pic("growth_line"), h=2.6, w=3.6, buff=0.7), r"worse late, and when it's hard"),
                B.Panel(B.pair(B.crossed(D.newspaper(2.4)), B.pic("heart"), h=2.6, w=3.6, buff=0.7), r"shorter, clearer, and worth their time"),
            ], tag=tag)
        self.clear_scene()
