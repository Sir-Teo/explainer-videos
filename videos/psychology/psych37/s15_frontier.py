from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B

from videos.psychology.psych37.common import *  # noqa: F403


class Frontier(VoiceoverScene):
    def construct(self):
        self.card()
        self.machines()
        self.open_questions()

    def card(self):
        card = chapter_card(14, r"Frontier: \ chemistry and machines", r"What is still unknown about bonds?", lit=(),
                            part=PART, scale=("person", "group"), marr=("what",))
        with self.voiceover("Chapter fourteen. Frontier: chemistry and machines."):
            self.play(FadeIn(card, shift=UP * 0.2))
        self.clear_scene()

    def machines(self):
        with self.voiceover(
            "The newest players in these games aren't people. People now bargain, trade and "
            "cooperate with software agents, and the agents with each other. <bookmark mark='b'/> The same games "
            "become tests for machines. Do language-model agents offer fair splits, punish, or collude? "
            "<bookmark mark='c'/> And for people: do they reject unfair offers from a machine as they do from a "
            "person? Chapter five's computer-chosen offers suggest they reject them less. "
            "<bookmark mark='d'/> The questions are empirical, and the methods are the ones in this part: games "
            "with real stakes, and predictions tested on new cases."
        ) as vo:
            B.storyboard(self, vo, "bcd", [
                B.Panel(B.pair(D.person(2.4), B.pic("robot_head"), h=2.6, w=3.6, buff=0.7), r"the newest players aren't people"),
                B.Panel(B.pair(B.pic("robot_head"), D.coin_stack(5, 0.5), B.pic("robot_head"), B.say_("?", "#FF7A7A"), h=1.9, w=2.4), r"do they split fairly, punish, collude?"),
                B.Panel(B.pair(D.person(2.4), B.crossed(B.pic("hand")), B.pic("robot_head"), B.say_("?", "#4CD98A"), h=1.9, w=2.4), r"do we refuse a machine's unfair offer?"),
                B.Panel(B.pair(D.coin(1.0), B.pic("crystal"), B.pic("shield_check"), h=2.2, w=3.0, buff=0.6), r"real stakes, and tests on new cases"),
            ])
        self.clear_scene()

    def open_questions(self):
        with self.voiceover(
            "So, open questions. Is there compatibility specific to a pair, and could "
            "anything measured before two people meet detect it? <bookmark mark='b'/> How much of fairness in "
            "games is a preference, and how much a wish to look fair? <bookmark mark='c'/> Why does punishment "
            "sometimes target cooperators, and what institutions prevent it? <bookmark mark='d'/> Does social "
            "connection cause longer life, and which interventions could test it? <bookmark mark='e'/> And how will "
            "cooperation change when many of the players are machines?"
        ) as vo:
            B.storyboard(self, vo, "bcde", [
                B.Panel(B.pair(B.pic("heart"), B.pic("puzzle"), B.say_("?", "#5AC8FA"), h=2.2, w=3.0, buff=0.6), r"is there a match, before two people meet?"),
                B.Panel(B.pair(D.scales(), B.pic("mask"), B.say_("?", "#FF7A7A"), h=2.2, w=3.0, buff=0.6), r"fair, or wanting to look fair?"),
                B.Panel(B.pair(D.gavel(), B.pic("hand"), B.say_("?", "#4CD98A"), h=2.2, w=3.0, buff=0.6), r"why punish those who help?"),
                B.Panel(B.pair(B.pic("links"), B.pic("heart"), B.pic("clock"), B.say_("?", "#B79CFF"), h=1.9, w=2.4), r"does company lengthen life?"),
                B.Panel(B.pair(D.person(2.4), B.pic("robot_head"), B.pic("hand"), B.say_("?", "#FF9F43"), h=1.9, w=2.4), r"and when many players are machines?"),
            ])
        self.clear_scene()
