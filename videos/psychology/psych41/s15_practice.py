from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B

from videos.psychology.psych41.common import *  # noqa: F403


class Practice(VoiceoverScene):
    def construct(self):
        self.card()
        self.services()

    def card(self):
        card = chapter_card(14, r"In practice: \ services, \ trade-offs and harm reduction", r"What helps, \ in "
                            r"practice?", lit=(), part=PART, scale=("person", "society"), marr=("how",))
        with self.voiceover("Chapter fourteen. In practice: services, trade-offs and harm reduction."):
            self.play(FadeIn(card, shift=UP * 0.2))
        self.clear_scene()

    def services(self):
        with self.voiceover(
            "What helps, in practice? <bookmark mark='a'/> Early intervention: teams that see young people soon after "
            "a first episode of psychosis, with medication, therapy, family work, and help with school and jobs. "
            "<bookmark mark='b'/> Shared decisions: antipsychotics trade fewer relapses against movement, weight and "
            "metabolic harms, and the person weighs them with the prescriber. <bookmark mark='c'/> Harm reduction: "
            "opioid substitution with methadone or buprenorphine lowers deaths, naloxone reverses overdoses, and "
            "clean needles prevent infections. It meets people where they are. <bookmark mark='d'/> Supports, not "
            "cures, for autistic and ADHD children and adults: adjustments at school and work, clear routines, fewer "
            "sensory demands. <bookmark mark='e'/> And language. A person with schizophrenia; an autistic person. "
            "Ask, and follow the person. Whether the talking therapies work, and how well, is Part 42."
        ) as vo:
            B.storyboard(self, vo, "abcde", [
                B.Panel(B.pair(B.pic("hand"), B.pic("heart"), h=2.6, w=3.6, buff=0.7), r"what helps, in practice?"),
                B.Panel(B.pair(B.pic("clock"), B.people(4, "#4CD98A"), h=2.6, w=3.6, buff=0.7), r"come early, as a team"),
                B.Panel(B.pair(D.scales(), D.tablet(1.1), h=2.6, w=3.6, buff=0.7), r"weigh the medicine together"),
                B.Panel(B.pair(B.pic("shield_check"), D.person(2.2), h=2.6, w=3.6, buff=0.7), r"keep people alive first"),
                B.Panel(B.pair(D.schoolhouse(), B.pic("calendar"), h=2.6, w=3.6, buff=0.7), r"change the setting, not the person"),
                B.Panel(B.pair(B.pic("speech"), D.person(2.2), h=2.6, w=3.6, buff=0.7), r"and ask people what to call them"),
            ])
        self.clear_scene()
