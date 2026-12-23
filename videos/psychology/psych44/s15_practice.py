from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B

from videos.psychology.psych44.common import *  # noqa: F403


class Practice(VoiceoverScene):
    def construct(self):
        self.card()
        self.where()
        self.question()

    def card(self):
        card = chapter_card(14, r"In practice: \ surveys, \ tests and people analytics",
                            r"Where do latent variables earn their keep?", lit=(), part=PART,
                            scale=("person", "group", "society"), marr=("how",))
        with self.voiceover("Chapter fourteen. In practice: surveys, tests and people analytics."):
            self.play(FadeIn(card, shift=UP * 0.2))
        self.clear_scene()

    def where(self):
        with self.voiceover(
            "Where these models earn their keep. <bookmark mark='a'/> Test validation: a new questionnaire's factor "
            "structure confirmed in a fresh sample, with its reliability from the loadings. <bookmark mark='b'/> "
            "Surveys across countries: invariance tested before an engagement or wellbeing score is ranked across "
            "countries, languages or groups. <bookmark mark='c'/> People analytics: engagement, burnout and intention "
            "to leave as latent variables, with measurement error modelled rather than ignored. "
            "<bookmark mark='d'/> And marketing: models of customer satisfaction, trust and loyalty, and of attitudes "
            "in advertising."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.pair(B.pic("latent"), D.briefcase(), h=2.6, w=3.6, buff=0.7), r"where these models earn their keep"),
                B.Panel(B.pair(B.pic("exam"), B.pic("shield_check"), h=2.6, w=3.6, buff=0.7), r"checking a new questionnaire"),
                B.Panel(B.pair(B.pic("world"), B.pic("ruler"), h=2.6, w=3.6, buff=0.7), r"before ranking countries"),
                B.Panel(B.pair(D.battery(), B.pic("cloud_head"), h=2.6, w=3.6, buff=0.7), r"burnout and leaving, at work"),
                B.Panel(B.pair(B.pic("heart"), D.price_tag(), h=2.6, w=3.6, buff=0.7), r"trust, loyalty, and advertising"),
            ])
        self.clear_scene()

    def question(self):
        with self.voiceover(
            "In every one of these settings, one question does the most work. <bookmark mark='a'/> What other diagram "
            "fits these data equally well, and what would tell them apart? <bookmark mark='b'/> A dashboard that says "
            "engagement drives retention has drawn one arrow of several that fit. <bookmark mark='c'/> A score "
            "compared across teams or countries needs scalar invariance first. <bookmark mark='d'/> And the cheapest "
            "answer is often an experiment: change one thing for some teams, and watch."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.pair(D.briefcase(), B.say_("?", "#5AC8FA"), h=2.6, w=3.6, buff=0.7), r"one question does the most work"),
                B.Panel(B.pair(B.pic("causal_graph"), B.say_(r"or", "#FF7A7A"), B.pic("causal_graph"), B.say_("?", "#FF7A7A"), h=1.9, w=2.4), r"which other diagram fits as well?"),
                B.Panel(B.pair(D.web_page(2.6), B.pic("two_paths"), h=2.6, w=3.6, buff=0.7), r"a dashboard drew one arrow of several"),
                B.Panel(B.pair(B.pic("two_crowds"), B.pic("ruler"), B.say_("?", "#B79CFF"), h=2.2, w=3.0, buff=0.6), r"the same scale, for both teams?"),
                B.Panel(B.pair(B.pic("lever"), B.pic("eye"), D.flask(), h=2.2, w=3.0, buff=0.6), r"cheapest answer: change one thing, and watch"),
            ])
        self.clear_scene()
