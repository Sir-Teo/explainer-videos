from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B

from videos.psychology.psych46.common import *  # noqa: F403
from explainer.chapter_art import title_art


class Hook(VoiceoverScene):
    def construct(self):
        self.crimes()
        self.idea()
        self.question()
        self.part()

    def crimes(self):
        tag = historical_tag(r"Thurstone (1927)")
        with self.voiceover(
            "In 1927 Louis Thurstone, in Chicago, gave students a list of offences. <bookmark mark='a'/> For every "
            "pair, which is the more serious? <bookmark mark='b'/> No one can say how serious arson is on a scale. But "
            "everyone can say which of two offences is worse. <bookmark mark='c'/> People disagree, and the same "
            "person may not answer the same way twice. Thurstone saw that the inconsistency is the information. "
            "<bookmark mark='d'/> From the proportions who choose each side, he derived a scale of seriousness: a "
            "number for something that has no units."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.pair(B.pic("clipboard"), B.say_(r"1927", "#5AC8FA"), h=2.6, w=3.6, buff=0.7), r"a list of offences"),
                B.Panel(B.pair(D.scales(), B.say_(r"?", "#FF7A7A"), h=2.6, w=3.6, buff=0.7), r"which of the two is worse?"),
                B.Panel(B.pair(B.crossed(B.pic("ruler")), D.scales(), h=2.6, w=3.6, buff=0.7), r"nobody can say how bad; anyone can compare"),
                B.Panel(B.pair(B.pic("repeat"), B.pic("dice"), h=2.6, w=3.6, buff=0.7), r"people waver, and that's the information"),
                B.Panel(B.pair(B.donut(0.75, "#FF9F43"), B.arrow(), B.pic("ruler"), h=2.2, w=3.0, buff=0.6), r"from the shares, a scale"),
            ], tag=tag)
        self.clear_scene()

    def idea(self):
        with self.voiceover(
            "From those comparisons grew a whole science of choice. <bookmark mark='a'/> Thurstone: each option "
            "evokes a fluctuating impression, and the choice follows the larger. <bookmark mark='b'/> In 1959 Duncan "
            "Luce replaced the impressions with a single axiom about choice. <bookmark mark='c'/> In 1974 Daniel "
            "McFadden used the same model to predict how people would travel, work that later won a Nobel Prize in "
            "economics. <bookmark mark='d'/> And in 1982 a decoy that no one picks was shown to change what people "
            "do pick. The axiom fails, and preferences bend with the menu."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.pair(D.scales(), B.pic("graph"), h=2.6, w=3.6, buff=0.7), r"a whole science of choice"),
                B.Panel(B.pair(B.pic("wave"), D.person(2.2), h=2.6, w=3.6, buff=0.7), r"each option stirs a wavering feeling"),
                B.Panel(B.row(B.named(B.pair(B.say_(r"1959", "#4CD98A")), r"Duncan Luce", size=40), B.named(B.pair(B.say_(r"1", "#4CD98A")), r"axiom", size=40), buff=0.9), r"one simple rule instead"),
                B.Panel(B.pair(D.car(2.8), B.say_(r"1974", "#B79CFF"), B.pic("seal"), h=2.2, w=3.0, buff=0.6), r"then it predicted how people travel"),
                B.Panel(B.pair(B.pic("options"), B.say_(r"1982", "#FF9F43"), h=2.6, w=3.6, buff=0.7), r"and a decoy nobody picks broke it"),
            ])
        self.clear_scene()

    def question(self):
        with self.voiceover(
            "So this part asks how to turn I prefer this one into a number, and what happens between a question and "
            "its answer. <bookmark mark='a'/> Paired comparisons, Thurstone's law and Luce's axiom. "
            "<bookmark mark='b'/> Random utility, the logit, and where it fails. <bookmark mark='c'/> Decoys, "
            "compromises, and the conjoint studies that price products. <bookmark mark='d'/> And what happens "
            "between a survey question and its answer."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.then(B.pair(B.pic("heart")), B.pair(B.say_(r"0.73", "#5AC8FA"), B.say_("?", "#5AC8FA"))), r"can a preference be a number?"),
                B.Panel(B.pair(D.cookie(1.0), B.say_(r"or", "#FF7A7A"), D.banana(1.8), h=2.2, w=3.0, buff=0.6), r"this one, or that one"),
                B.Panel(B.pair(B.pic("dice"), B.say_(r"$\log$", "#4CD98A"), B.say_("?", "#4CD98A"), h=2.2, w=3.0, buff=0.6), r"the logit, and where it fails"),
                B.Panel(B.pair(D.price_tag("$40"), D.price_tag("$90"), B.say_("?", "#B79CFF"), h=2.2, w=3.0, buff=0.6), r"decoys, compromises, and prices"),
                B.Panel(B.pair(B.pic("clipboard"), B.pic("brain"), B.pic("speech"), h=2.2, w=3.0, buff=0.6), r"and between the question and the answer"),
            ])
        self.clear_scene()

    def part(self):
        head = VGroup(label(r"Part 46", font_size=34, color=GREY_B), label(r"Scaling, \ Surveys and Choice", font_size=52))
        title_art("psych46", head, 0.25)
        with self.voiceover(
            "This is Part 46 of Psychology, Built: scaling, surveys and choice."
        ):
            self.play(FadeIn(head, shift=UP * 0.2))
        self.clear_scene()
