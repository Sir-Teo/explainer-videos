from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B

from videos.psychology.psych40.common import *  # noqa: F403


class Practice(VoiceoverScene):
    def construct(self):
        self.card()
        self.mapping()

    def card(self):
        card = chapter_card(14, r"In practice: \ treatments as models", r"What does each therapy act on?", lit=(),
                            part=PART, scale=("person",), marr=("how",))
        with self.voiceover("Chapter fourteen. In practice: treatments as models."):
            self.play(FadeIn(card, shift=UP * 0.2))
        self.clear_scene()

    def mapping(self):
        with self.voiceover(
            "In practice, each treatment acts on one of these models. <bookmark mark='a'/> Exposure acts on the "
            "avoidance loop of chapter two: stay, and learn that the danger doesn't come. <bookmark mark='b'/> "
            "Behavioural activation schedules rewarding activities, to restart the learning from reward that "
            "depression slows. <bookmark mark='c'/> Cognitive therapy tests the beliefs of chapters four and six "
            "against evidence. <bookmark mark='d'/> Medication has a modest average effect: choose it with the "
            "person, watch the side effects, and review it over weeks, not days. <bookmark mark='e'/> And screening "
            "follows Part 39's base rates: a positive screen leads to an assessment, not a label. Whether these "
            "treatments work, and how well, is Part 42."
        ) as vo:
            B.storyboard(self, vo, "abcde", [
                B.Panel(B.pair(B.pic("links"), D.gear(), h=2.6, w=3.6, buff=0.7), r"each treatment acts on a model"),
                B.Panel(B.pair(B.pic("door"), B.pic("shield_check"), h=2.6, w=3.6, buff=0.7), r"exposure: stay, and nothing comes"),
                B.Panel(B.pair(B.pic("calendar"), D.sun(0.9), h=2.6, w=3.6, buff=0.7), r"activation: put good things in the diary"),
                B.Panel(B.pair(B.pic("cloud_head"), D.magnifier(), h=2.6, w=3.6, buff=0.7), r"cognitive therapy: check the thought"),
                B.Panel(B.pair(D.capsule(2.2), B.pic("calendar"), h=2.6, w=3.6, buff=0.7), r"medicine: modest, chosen together, reviewed"),
                B.Panel(B.pair(B.pic("barrier"), B.pic("clipboard"), h=2.6, w=3.6, buff=0.7), r"a positive screen means a proper look"),
            ])
        self.clear_scene()
