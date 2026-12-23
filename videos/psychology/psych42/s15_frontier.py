from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B

from videos.psychology.psych42.common import *  # noqa: F403


class Frontier(VoiceoverScene):
    def construct(self):
        self.card()
        self.three()
        self.open_questions()

    def card(self):
        card = chapter_card(14, r"Frontier: \ mechanisms, \ matching and psychedelics", r"What is still unknown?",
                            lit=(), part=PART, scale=("molecule", "person"), marr=("what", "how"))
        with self.voiceover("Chapter fourteen. Frontier: mechanisms, matching and psychedelics."):
            self.play(FadeIn(card, shift=UP * 0.2))
        self.clear_scene()

    def three(self):
        with self.voiceover(
            "At the frontier, three ideas. <bookmark mark='a'/> Mechanisms: therapies claim to work by changing "
            "thoughts, skills or relationships. But showing that the change comes first, and causes the improvement, "
            "is rare. <bookmark mark='b'/> Matching: models that predict, from a person's characteristics, which of "
            "two treatments will suit them better. They're promising, and still to be tested prospectively. That's "
            "Part 59. <bookmark mark='c'/> Psychedelics: psilocybin and MDMA, given with therapy. Participants nearly "
            "always know whether they had the drug, so blinding fails, and in 2024 the American regulator declined to "
            "approve MDMA-assisted therapy for post-traumatic stress. <bookmark mark='d'/> Each frontier needs what "
            "this part used: a good control, an unfiltered record, and outcomes that matter to the person."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.pair(B.say_(r"3", "#5AC8FA"), B.pic("two_paths"), h=2.6, w=3.6, buff=0.7), r"three ideas at the frontier"),
                B.Panel(B.pair(D.gear(), B.pic("clock"), B.say_("?", "#FF7A7A"), h=2.2, w=3.0, buff=0.6), r"mechanisms: did the change come first?"),
                B.Panel(B.pair(B.pic("puzzle"), D.person(2.4), B.pic("crystal"), h=2.2, w=3.0, buff=0.6), r"matching: which therapy for whom?"),
                B.Panel(B.pair(B.pic("eye"), D.pill_bottle(2.2), h=2.6, w=3.6, buff=0.7), r"psychedelics: you know what you took"),
                B.Panel(B.pair(B.pic("two_crowds"), B.pic("two_docs"), B.pic("heart"), h=2.2, w=3.0, buff=0.6), r"each needs a control, a full record, and people"),
            ])
        self.clear_scene()

    def open_questions(self):
        with self.voiceover(
            "So, open questions. How much of therapy's effect is common factors, and how much specific technique? "
            "<bookmark mark='b'/> What's the right placebo for a talking therapy? <bookmark mark='c'/> Why do some "
            "clients get worse, and can it be predicted? <bookmark mark='d'/> Can simpler, cheaper therapies close "
            "the treatment gap without losing the effect? <bookmark mark='e'/> And can trials of psychedelic therapy "
            "be made blind, or should they be judged differently?"
        ) as vo:
            B.storyboard(self, vo, "bcde", [
                B.Panel(B.pair(B.pic("links"), B.say_(r"or", "#5AC8FA"), D.gear(), B.say_("?", "#5AC8FA"), h=1.9, w=2.4), r"open: shared parts, or specific ones?"),
                B.Panel(B.pair(B.pic("speech"), B.say_(r"$=$", "#FF7A7A"), B.say_("?", "#FF7A7A"), h=2.2, w=3.0, buff=0.6), r"what's the placebo for talking?"),
                B.Panel(B.pair(B.pic("decay"), B.pic("crystal"), B.say_("?", "#4CD98A"), h=2.2, w=3.0, buff=0.6), r"can getting worse be foreseen?"),
                B.Panel(B.pair(D.phone(2.0), B.people(5, "#B79CFF"), B.say_("?", "#B79CFF"), h=2.2, w=3.0, buff=0.6), r"can simpler care close the gap?"),
                B.Panel(B.pair(B.pic("eye_crossed"), B.say_("?", "#FF9F43"), h=2.6, w=3.6, buff=0.7), r"can those trials ever be blind?"),
            ])
        self.clear_scene()
