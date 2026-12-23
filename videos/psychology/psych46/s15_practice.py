from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B

from videos.psychology.psych46.common import *  # noqa: F403


class Practice(VoiceoverScene):
    def construct(self):
        self.card()
        self.where()
        self.ratings()

    def card(self):
        card = chapter_card(14, r"In practice: \ pricing, \ polls and leaderboards", r"Where do these models run?",
                            lit=(), part=PART, scale=("person", "society"), marr=("how",))
        with self.voiceover("Chapter fourteen. In practice: pricing, polls and leaderboards."):
            self.play(FadeIn(card, shift=UP * 0.2))
        self.clear_scene()

    def where(self):
        head = heading(r"Where they run")
        data = (
            (r"pricing", r"choice-based conjoint before a launch: \ which features, \ at what price; \ checked "
                         r"against sales afterwards", MODEL),
            (r"survey design", r"cognitive interviews before fielding: \ ask people to think aloud while answering, \ "
                               r"to catch misread words", SYMP),
            (r"polling", r"wording and order fixed and published; \ split samples to measure their effect; \ sampling "
                         r"and weighting in \emph{Statistics, Built} Part 18", PERSON),
            (r"transport and health", r"discrete-choice models of travel, \ and of which treatments patients "
                                      r"would choose", GOOD),
        )
        rows = VGroup()
        for what, how, c in data:
            rows.add(VGroup(word_chip(what, color=c, font_size=18, width=3.6), wrapped_label(how, 8.2, 20, WHITE))
                     .arrange(RIGHT, buff=0.4))
        rows.arrange(DOWN, aligned_edge=LEFT, buff=0.42).move_to([0, -0.2, 0])
        with self.voiceover(
            "Where these models run. <bookmark mark='a'/> Pricing: choice-based conjoint before a launch, to decide "
            "which features to offer at what price, checked against sales afterwards. <bookmark mark='b'/> Survey "
            "design: cognitive interviews before fielding, where people think aloud while answering, to catch "
            "misread words. <bookmark mark='c'/> Polling: wording and order fixed and published, and split samples "
            "to measure their effect. Sampling and weighting are Statistics, Built's Part 18. <bookmark mark='d'/> "
            "And transport and health: discrete-choice models of how people travel, and of which treatments patients "
            "would choose."
        ) as vo:
            self.play(FadeIn(head))
            for m, r in zip("abcd", rows):
                vo.wait_until(m)
                self.play(FadeIn(r, shift=RIGHT * 0.15))
        self.clear_scene()

    def ratings(self):
        with self.voiceover(
            "One more place these models run. <bookmark mark='a'/> Chess ratings, sports rankings, and the arenas "
            "that rank AI chatbots by people's votes all fit Bradley and Terry's model to wins and losses. "
            "<bookmark mark='b'/> So they face Thurstone's questions. Is one dimension enough? Are the comparisons "
            "independent? <bookmark mark='c'/> Who chooses the pairs matters. If strong players meet only each "
            "other, the scale stretches. <bookmark mark='d'/> And the voters are a sample. An arena's rating is a fact "
            "about its voters' preferences, not everyone's. <bookmark mark='e'/> Report the uncertainty. A gap "
            "smaller than its error isn't a ranking."
        ) as vo:
            B.storyboard(self, vo, "abcde", [
                B.Panel(D.scoreboard(3.0), r"one more place these models run"),
                B.Panel(B.pair(D.trophy(2.0), B.pic("robot_head"), h=2.6, w=3.6, buff=0.7), r"chess, sport, and chatbot arenas"),
                B.Panel(B.pair(B.pic("straight"), B.say_("?", "#4CD98A"), h=2.6, w=3.6, buff=0.7), r"is one dimension enough?"),
                B.Panel(B.pair(B.pic("two_crowds"), B.say_("?", "#B79CFF"), h=2.6, w=3.6, buff=0.7), r"if the strong meet only the strong, it stretches"),
                B.Panel(B.pair(B.people(5, "#FF9F43"), D.scoreboard(2.8), h=2.6, w=3.6, buff=0.7), r"a rating is a fact about its voters"),
                B.Panel(B.pair(B.pic("bell"), B.say_(r"$\pm$", "#48D6C8"), B.pic("bell"), h=2.2, w=3.0, buff=0.6), r"a gap inside the error isn't a ranking"),
            ])
        self.clear_scene()
