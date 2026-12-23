from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B

from videos.psychology.psych47.common import *  # noqa: F403


class Practice(VoiceoverScene):
    def construct(self):
        self.card()
        self.where()

    def card(self):
        card = chapter_card(14, r"In practice: \ users, \ patients and dashboards", r"Whose behaviour does the number "
                            r"describe?", lit=(), part=PART, scale=("person", "group"), marr=("how",))
        with self.voiceover("Chapter fourteen. In practice: users, patients and dashboards."):
            self.play(FadeIn(card, shift=UP * 0.2))
        self.clear_scene()

    def where(self):
        with self.voiceover(
            "The question of this part runs through practice. <bookmark mark='a'/> Product metrics: users who use a "
            "feature more are more engaged. Does using it make a user more engaged? Only within-user data, or an "
            "experiment, can say. <bookmark mark='b'/> Experiments: randomize users, and analyse at the level "
            "randomized. Sessions from one user aren't independent, and many tests treat them as if they were. "
            "<bookmark mark='c'/> Personalized health: a wearable records one person for months, enough for that "
            "person's own model, if the question is about them. <bookmark mark='d'/> Learning and coaching: advice "
            "read off a cross-section is advice about people, not about you. <bookmark mark='e'/> And items and "
            "prompts: any test with a few hand-picked stimuli, prompts or scenarios is a sample of them. Include them "
            "as random, or narrow the claim."
        ) as vo:
            B.storyboard(self, vo, "abcde", [
                B.Panel(B.pair(D.person(2.2), B.say_(r"$\neq$", "#5AC8FA"), B.pic("crowd_dots"), h=2.2, w=3.0, buff=0.6), r"one question runs through all of it"),
                B.Panel(B.pair(B.pic("cursor"), B.pic("growth_line"), B.say_(r"?", "#FF7A7A"), h=2.2, w=3.0, buff=0.6), r"does the feature make you use it more?"),
                B.Panel(B.pair(B.pic("dice"), D.person(2.0), h=2.6, w=3.6, buff=0.7), r"count the people, not their visits"),
                B.Panel(B.pair(B.pic("clock"), B.pic("heart"), h=2.6, w=3.6, buff=0.7), r"a watch records one person for months"),
                B.Panel(B.pair(B.pic("speech"), B.pic("hist"), h=2.6, w=3.6, buff=0.7), r"advice about people isn't advice about you"),
                B.Panel(B.pair(B.pic("options"), B.pic("urn_balls"), h=2.6, w=3.6, buff=0.7), r"and your examples are a sample too"),
            ])
        self.clear_scene()
