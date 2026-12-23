from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B

from videos.psychology.psych45.common import *  # noqa: F403


class Frontier(VoiceoverScene):
    def construct(self):
        self.card()
        self.three()
        self.open_questions()

    def card(self):
        card = chapter_card(15, r"Frontier: \ time, \ generated items and learning systems", r"What is next for "
                            r"measurement?", lit={2007: r"van der Linden"}, part=PART, scale=("person",),
                            marr=("what", "how"))
        with self.voiceover("Chapter fifteen. Frontier: time, generated items and learning systems."):
            self.play(FadeIn(card, shift=UP * 0.2))
        self.clear_scene()

    def three(self):
        head = heading(r"Three frontiers")
        data = (
            (r"response times", r"every answer comes with a time; \ van der Linden's hierarchical model treats speed "
                                r"as a second trait, \ joining Part 25's models of deciding to testing", MODEL),
            (r"generated items", r"language models can write thousands of items; \ their difficulty can be "
                                 r"predicted from their features, \ but each still needs calibration on people", PERSON),
            (r"learning systems", r"a test-taker that improves between items, \ or between versions, \ breaks the "
                                  r"assumption that ability holds still", AUTH),
        )
        rows = VGroup()
        for name, how, c in data:
            rows.add(VGroup(word_chip(name, color=c, font_size=18, width=3.2), wrapped_label(how, 8.8, 20, WHITE))
                     .arrange(RIGHT, buff=0.4))
        rows.arrange(DOWN, aligned_edge=LEFT, buff=0.5).move_to([0, -0.2, 0])
        tag = published_tag(r"van der Linden (2007)")
        with self.voiceover(
            "Three frontiers. <bookmark mark='a'/> Response times. Every answer comes with a time. Wim van der "
            "Linden's hierarchical model treats speed as a second trait, joining Part 25's models of deciding to "
            "testing. <bookmark mark='b'/> Generated items. Language models can write thousands of items, and their "
            "difficulty can be predicted from their features, but each still needs calibrating on people. "
            "<bookmark mark='c'/> And learning systems. A test-taker that improves between items, or between "
            "versions, breaks the assumption that ability holds still."
        ) as vo:
            self.play(FadeIn(head), FadeIn(tag))
            for m, r in zip("abc", rows):
                vo.wait_until(m)
                self.play(FadeIn(r, shift=RIGHT * 0.15))
        self.clear_scene()

    def open_questions(self):
        with self.voiceover(
            "Open questions. <bookmark mark='a'/> When is a fast wrong answer a guess, and a slow right one a careful "
            "thinker? <bookmark mark='b'/> Can generated items be calibrated without pre-testing each one on people? "
            "<bookmark mark='c'/> How should a scale be kept stable when the test-takers, human or machine, change "
            "faster than the items? <bookmark mark='d'/> And can an adaptive test be fair to every group while still "
            "choosing the most informative item?"
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.pair(B.say_(r"4", "#5AC8FA"), B.say_("?", "#5AC8FA"), h=2.6, w=3.6, buff=0.7), r"open questions"),
                B.Panel(B.pair(B.pic("clock"), B.pic("dice"), B.say_(r"or", "#FF7A7A"), B.pic("brain"), B.say_("?", "#FF7A7A"), h=1.9, w=2.4), r"fast and wrong: a guess?"),
                B.Panel(B.pair(B.pic("robot_head"), B.pic("quill"), B.pic("exam"), B.say_("?", "#4CD98A"), h=1.9, w=2.4), r"can written-by-machine items skip the trial?"),
                B.Panel(B.pair(B.pic("ruler"), B.pic("wave"), B.say_("?", "#B79CFF"), h=2.2, w=3.0, buff=0.6), r"a steady scale, when the takers change?"),
                B.Panel(B.pair(D.scales(), D.laptop(2.4), B.say_("?", "#FF9F43"), h=2.2, w=3.0, buff=0.6), r"adaptive, and still fair?"),
            ])
        self.clear_scene()
