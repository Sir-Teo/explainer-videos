from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B

from videos.psychology.psych40.common import *  # noqa: F403


class Frontier(VoiceoverScene):
    def construct(self):
        self.card()
        self.fast()
        self.open_questions()

    def card(self):
        card = chapter_card(15, r"Frontier: \ subtypes, \ speed and computation", r"What is still unknown about "
                            r"fear and sadness?", lit=(), part=PART, scale=("molecule", "circuit", "person"),
                            marr=("what", "how"))
        with self.voiceover("Chapter fifteen. Frontier: subtypes, speed and computation."):
            self.play(FadeIn(card, shift=UP * 0.2))
        self.clear_scene()

    def fast(self):
        with self.voiceover(
            "At the frontier, three ideas. <bookmark mark='a'/> Subtypes: if depression is many conditions, as Part "
            "39 suggested, treatments may work for some and not others. Finding the subtypes, from symptoms, "
            "biology or course, has proved hard. <bookmark mark='b'/> Speed: most antidepressants take weeks, but "
            "ketamine, a drug acting on glutamate, can lift mood within hours in some people, which a slow monoamine "
            "story can't explain. <bookmark mark='c'/> And computation: fitting learning models like chapter eight's "
            "to each person's choices, to measure what differs in that person. That's Part 59. "
            "<bookmark mark='d'/> Each promises treatment matched to the person. None has yet delivered it reliably."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.pair(B.say_(r"3", "#5AC8FA"), B.pic("two_paths"), h=2.6, w=3.6, buff=0.7), r"three ideas at the frontier"),
                B.Panel(B.pair(B.pic("hues"), D.person(2.4), B.say_("?", "#FF7A7A"), h=2.2, w=3.0, buff=0.6), r"subtypes: hard to find so far"),
                B.Panel(B.row(B.named(B.pair(B.pic("clock")), r"hours", size=40), B.say_(r"or", "#4CD98A"), B.named(B.pair(B.pic("calendar")), r"weeks", size=40), buff=0.9), r"speed: ketamine doesn't fit the old story"),
                B.Panel(B.pair(D.laptop(2.4), D.person(2.4), h=2.6, w=3.6, buff=0.7), r"computation: a model of each person"),
                B.Panel(B.pair(B.pic("puzzle"), D.person(2.4), B.say_("?", "#FF9F43"), h=2.2, w=3.0, buff=0.6), r"treatment matched to the person: not yet"),
            ])
        self.clear_scene()

    def open_questions(self):
        with self.voiceover(
            "So, open questions. How can exposure's gains be made to last outside the clinic? "
            "<bookmark mark='b'/> Is anhedonia a problem of liking, learning or effort, and does it differ between "
            "people? <bookmark mark='c'/> Who benefits from an antidepressant, and can that be known before "
            "starting? <bookmark mark='d'/> What does a fast-acting treatment act on, if not a monoamine shortage? "
            "<bookmark mark='e'/> And how can people at risk of suicide be helped without relying on prediction?"
        ) as vo:
            B.storyboard(self, vo, "bcde", [
                B.Panel(B.pair(D.house(1.6), B.pic("clock"), B.say_("?", "#5AC8FA"), h=2.2, w=3.0, buff=0.6), r"open: how can gains last outside the clinic?"),
                B.Panel(B.pair(B.pic("heart"), B.say_(r"or", "#FF7A7A"), B.pic("steps"), B.say_(r"or", "#FF7A7A"), B.pic("weights"), B.say_("?", "#FF7A7A"), h=1.9, w=2.4), r"liking, learning, or effort?"),
                B.Panel(B.pair(D.pill_bottle(2.2), D.person(2.4), B.say_("?", "#4CD98A"), h=2.2, w=3.0, buff=0.6), r"who benefits, and can we know before?"),
                B.Panel(B.pair(B.pic("clock"), B.pic("synapse"), B.say_("?", "#B79CFF"), h=2.2, w=3.0, buff=0.6), r"what does a fast treatment act on?"),
                B.Panel(B.pair(B.pic("hand"), D.person(2.4), B.say_("?", "#FF9F43"), h=2.2, w=3.0, buff=0.6), r"how to help without prediction?"),
            ])
        self.clear_scene()
