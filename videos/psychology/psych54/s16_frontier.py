from __future__ import annotations

from videos.psychology.psych54.common import *  # noqa: F403


class Frontier(VoiceoverScene):
    def construct(self):
        card_section(self, 15, r"Frontier: \ AI tutors and what transfers", r"Will a machine tutor close the two "
                     r"sigma?", scale=("person", "society"))
        self.new()
        self.open()

    def new(self):
        board_section(self, [
            ("robot_head speech person", r"language-model tutors", MODEL),
            ("robot_head > !brain", r"the crutch problem", AUTH),
            ("robot_head ? person", r"guardrails", GOOD),
            ("growth_line calendar", r"better memory models", PERSON),
        ], narration="Will a machine tutor close the two sigma? <bookmark mark='a'/> Conversational tutors built on language "
           "models can reach every student. Early randomized trials are mixed, and the details of design matter. "
           "<bookmark mark='b'/> There's a crutch problem. Students who use an assistant to answer practice problems "
           "can do better during practice and worse on a later test without it. That's performance against "
           "learning, again. <bookmark mark='c'/> Tutors designed to give hints rather than answers aim to keep the "
           "desirable difficulty. <bookmark mark='d'/> And schedulers are being learned from millions of reviews, and "
           "should be judged by randomized comparison.")

    def open(self):
        board_section(self, [
            ("puzzle > two_paths ?", r"transfer", MODEL),
            ("person bolt !book", r"motivation", PERSON),
            ("p2 > p15 ?", r"scale", AUTH),
            ("exam calendar ruler", r"measurement", GOOD),
        ], narration="And the open problems. <bookmark mark='a'/> Transfer: what learning carries to new problems and new "
           "settings, and how to teach for it. <bookmark mark='b'/> Motivation: the best technique fails if the "
           "learner stops, so how do we make effective study the one people choose? <bookmark mark='c'/> Scale: why "
           "effects shrink from pilot to system, and how to stop it. <bookmark mark='d'/> And measurement: tests that "
           "measure lasting learning, not performance on the day.")
