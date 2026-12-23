from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B

from videos.psychology.psych37.common import *  # noqa: F403


class Practice(VoiceoverScene):
    def construct(self):
        self.card()
        self.markets()
        self.dating()

    def card(self):
        card = chapter_card(13, r"In practice: \ markets, \ teams and dating apps", r"Who uses these findings, \ and how?",
                            lit=(), part=PART, scale=("group", "society"), marr=("what",))
        with self.voiceover("Chapter thirteen. In practice: markets, teams and dating apps."):
            self.play(FadeIn(card, shift=UP * 0.2))
        self.clear_scene()

    def markets(self):
        with self.voiceover(
            "The games are tools for design. <bookmark mark='a'/> Marketplaces between strangers run on ratings. "
            "That's reputation, chapter three's third route, made visible. <bookmark mark='b'/> Cooperation is "
            "easier when people expect to meet again, which favours long relationships with suppliers, and stable "
            "teams. <bookmark mark='c'/> Sanctions sustain contributions only if they're trusted to hit free riders, "
            "not whoever is unpopular. <bookmark mark='d'/> And offers people see as unfair get refused, even at a "
            "cost. In pay, pricing and negotiation, perceived fairness is part of the deal."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.pair(B.pic("payoff"), D.gear(), h=2.6, w=3.6, buff=0.7), r"the games are tools for design"),
                B.Panel(B.pair(B.pic("browser"), B.pic("growth_line"), h=2.6, w=3.6, buff=0.7), r"ratings make strangers trustworthy"),
                B.Panel(B.pair(B.pic("repeat"), B.people(2, "#4CD98A"), h=2.6, w=3.6, buff=0.7), r"people who'll meet again cooperate"),
                B.Panel(B.pair(B.pic("target"), D.scales(), h=2.6, w=3.6, buff=0.7), r"punish only the freeloaders"),
                B.Panel(B.pair(D.price_tag(), B.crossed(B.pic("hand")), h=2.6, w=3.6, buff=0.7), r"an unfair offer gets refused, at a cost"),
            ])
        self.clear_scene()

    def dating(self):
        with self.voiceover(
            "And then there are the dating products. <bookmark mark='a'/> Many claim to find compatible partners "
            "from questionnaires. <bookmark mark='b'/> But chapter eight showed that questionnaires predict how "
            "choosy a person is, and how desired, not the chemistry of a particular pair. "
            "<bookmark mark='c'/> What such a service can do is put people in front of others likely to be "
            "interested at all, and let them meet. That's proximity and exposure, chapter seven. "
            "<bookmark mark='d'/> And couple therapy, like any treatment, should be judged by randomized trials, "
            "not by how well a theory fits the couples it was built on."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.pair(D.phone(2.2), B.pic("heart"), h=2.6, w=3.6, buff=0.7), r"what a matching algorithm can know"),
                B.Panel(B.then(B.pair(B.pic("clipboard")), B.pair(B.pic("heart"), B.say_("?", "#FF7A7A"))), r"many claim to find your match"),
                B.Panel(B.then(B.pair(B.pic("clipboard")), B.pair(B.pic("crystal"), B.say_(r"0", "#4CD98A"))), r"they know how choosy you are, not the spark"),
                B.Panel(B.pair(B.pic("door"), B.people(5, "#B79CFF"), h=2.6, w=3.6, buff=0.7), r"what they can do is make you meet"),
                B.Panel(B.pair(B.pic("two_chairs"), B.pic("dice"), B.pic("shield_check"), h=2.2, w=3.0, buff=0.6), r"and therapy needs randomized trials"),
            ])
        self.clear_scene()
