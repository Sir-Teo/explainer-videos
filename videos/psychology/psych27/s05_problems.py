from __future__ import annotations

from explainer import storyboard as B
from explainer.industry import draw as D

from videos.psychology.psych27.common import *  # noqa: F403


class Problems(VoiceoverScene):
    def construct(self):
        self.card()
        self.easy_hard()
        self.bet()

    def card(self):
        card = chapter_card(4, r"The easy problems and the hard one", r"What would a theory of consciousness "
                            r"have to explain?", lit={1974: r"Nagel", 1995: r"Chalmers; \ Block"},
                            part=PART, scale=("mind",), marr=("what",))
        with self.voiceover("Chapter four. The easy problems and the hard one."):
            self.play(FadeIn(card, shift=UP * 0.2))
        self.clear_scene()

    def easy_hard(self):
        tag = historical_tag(r"Nagel (1974); \ Chalmers (1995); \ Block (1995)")
        with self.voiceover(
            "Before the theories, two minutes on what they're trying to explain. <bookmark mark='a'/> David "
            "Chalmers, in 1995, separated the easy problems of consciousness, how the brain discriminates, "
            "integrates information, reports and controls behaviour, which are hard enough but are explained by "
            "mechanisms, like everything else in this series, <bookmark mark='b'/> from the hard problem: why any "
            "of that is accompanied by experience at all. Why there is something it is like to see red, as Thomas "
            "Nagel put it in asking what it is like to be a bat. <bookmark mark='c'/> In the same year Ned Block "
            "distinguished access consciousness, information available for report and reasoning, from phenomenal "
            "consciousness, the experience itself. Experiments can only ever measure the first directly. "
            "<bookmark mark='d'/> Science works on the correlates and on access. Whether that will ever reach the "
            "hard problem is a question for philosophy, and it's Part 31 of Philosophy, Built."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.pair(B.pic("two_paths"), B.pic("brain"), h=2.6, w=3.6, buff=0.7), r"two kinds of question"),
                B.Panel(B.pair(D.gear(), B.pic("brain"), B.pic("speech"), h=2.2, w=3.0, buff=0.6), r"easy: how it discriminates, controls, reports"),
                B.Panel(B.pair(D.drop(1.8, "#FF5C5C"), B.say_("?", "#4CD98A"), h=2.6, w=3.6, buff=0.7), r"hard: why is it like something to see red?"),
                B.Panel(B.row(B.named(B.pair(B.pic("speech")), r"access", size=40), B.say_(r"$\neq$", "#B79CFF"), B.named(B.pair(D.drop(1.6, "#FF5C5C")), r"experience", size=40), buff=0.9), r"only the first can be measured directly"),
                B.Panel(B.then(B.pair(D.flask()), B.pair(B.crossed(B.pic("lock")))), r"science works on the first; philosophy asks the rest"),
            ], tag=tag)
        self.clear_scene()

    def bet(self):
        tag = historical_tag(r"the Koch--Chalmers wager (1998, \ settled 2023)")
        with self.voiceover(
            "The state of the field can be summed up by a bet. <bookmark mark='a'/> In 1998 the neuroscientist "
            "Christof Koch bet the philosopher David Chalmers that within twenty-five years the neural correlates "
            "of consciousness would be clearly described. Chalmers bet they wouldn't. <bookmark mark='b'/> The stake "
            "was a case of fine wine. <bookmark mark='c'/> In June 2023, at the annual meeting of the field, Koch "
            "conceded and paid up. The adversarial test of chapter nine had just reported its first results, and "
            "neither leading theory had won."
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(B.pair(B.pic("two_chairs"), B.pic("coins_up")), r"the state of the field, as a bet"),
                B.Panel(B.pair(B.pic("calendar"), B.pic("brain")), r"1998: ``clear within 25 years''"),
                B.Panel(B.pair(D.bottle(), h=3.4, w=7), r"the stake: a case of fine wine"),
                B.Panel(B.pair(B.pic("hourglass"), D.trophy()), r"2023: the philosopher wins"),
            ], tag=tag)
        self.clear_scene()
