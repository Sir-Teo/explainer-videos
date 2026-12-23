from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B

from videos.psychology.psych42.common import *  # noqa: F403


class Practice(VoiceoverScene):
    def construct(self):
        self.card()
        self.steps()

    def card(self):
        card = chapter_card(13, r"In practice: \ guidelines, \ choices and monitoring", r"How is a therapy chosen?",
                            lit=(), part=PART, scale=("person", "society"), marr=("how",))
        with self.voiceover("Chapter thirteen. In practice: guidelines, choices and monitoring."):
            self.play(FadeIn(card, shift=UP * 0.2))
        self.clear_scene()

    def steps(self):
        with self.voiceover(
            "In practice, evidence reaches a person in steps. <bookmark mark='a'/> Guidelines: panels grade the trials "
            "and recommend. In stepped care, the least intensive treatment likely to help comes first. "
            "<bookmark mark='b'/> Choosing: the evidence for the problem, the person's preference, and what's "
            "available. A credible therapist matters as much as the brand. <bookmark mark='c'/> Monitoring: a short "
            "questionnaire every session, read with chapter eight's reliable-change rules. Feedback to therapists "
            "about clients going off track reduces deterioration. <bookmark mark='d'/> Changing course: no reliable "
            "change after several sessions is a reason to change the plan, not to persist. <bookmark mark='e'/> And "
            "for a client: ask what the therapy is, what it's for, how progress will be judged, and what happens if "
            "it isn't working."
        ) as vo:
            B.storyboard(self, vo, "abcde", [
                B.Panel(B.pair(B.pic("two_docs"), B.arrow(), D.person(2.2), h=2.2, w=3.0, buff=0.6), r"from the evidence to one person"),
                B.Panel(B.pair(B.pic("steps"), B.pic("clipboard"), h=2.6, w=3.6, buff=0.7), r"start with the least that is likely to help"),
                B.Panel(B.pair(D.scales(), B.pic("two_chairs"), h=2.6, w=3.6, buff=0.7), r"choose together"),
                B.Panel(B.pair(B.pic("ruler"), B.pic("calendar"), h=2.6, w=3.6, buff=0.7), r"measure a little, every session"),
                B.Panel(B.pair(B.pic("two_paths"), B.pic("compass"), h=2.6, w=3.6, buff=0.7), r"not working? change the plan"),
                B.Panel(B.pair(B.pic("speech"), B.say_(r"?", "#48D6C8"), h=2.6, w=3.6, buff=0.7), r"ask: what is it, and how will we know?"),
            ])
        self.clear_scene()
