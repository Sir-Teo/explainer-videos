from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B

from videos.psychology.psych49.common import *  # noqa: F403


class Frontier(VoiceoverScene):
    def construct(self):
        self.card()
        self.three()
        self.open()

    def card(self):
        card = chapter_card(15, r"Frontier: \ foundation models and precision mapping", r"What comes after the "
                            r"group map?", lit=(), part=PART, scale=("brain",), marr=("what",))
        with self.voiceover("Chapter fifteen. Frontier: foundation models and precision mapping."):
            self.play(FadeIn(card, shift=UP * 0.2))
        self.clear_scene()

    def three(self):
        head = heading(r"Three frontiers")
        items = [
            (r"foundation models of brain activity", r"networks trained on thousands of hours of recordings from many "
                                                     r"people, \ then adapted to new people and tasks: \ promising, \ "
                                                     r"and still to be shown better than simple baselines", MODEL),
            (r"naturalistic stimuli", r"films and stories in place of flashing checkerboards: \ richer data, \ "
                                      r"analysed with encoding models, \ at the cost of control", PERSON),
            (r"precision mapping", r"many hours of scanning per person: \ individual maps that differ from the group "
                                   r"average in where networks lie, \ Part 47's lesson in the brain", GOOD),
        ]
        rows = VGroup()
        for name, what, col in items:
            rows.add(VGroup(word_chip(name, col, 20, width=4.6), wrapped_label(what, 7.6, 20, WHITE))
                     .arrange(RIGHT, buff=0.4))
        rows.arrange(DOWN, aligned_edge=LEFT, buff=0.5).move_to([0, -0.3, 0])
        with self.voiceover(
            "Three frontiers. <bookmark mark='a'/> Foundation models of brain activity: networks trained on "
            "thousands of hours of recordings from many people, then adapted to new people and new tasks. They're "
            "promising, and they still have to be shown to beat simple baselines. <bookmark mark='b'/> Naturalistic "
            "stimuli: films and stories in place of flashing checkerboards, giving richer data for encoding models, "
            "at the cost of control. <bookmark mark='c'/> And precision mapping: many hours of scanning per person, "
            "giving individual maps that differ from the group average in where networks lie. It's Part 47's lesson, "
            "in the brain."
        ) as vo:
            self.play(FadeIn(head))
            for m, r in zip("abc", rows):
                vo.wait_until(m)
                self.play(FadeIn(r, shift=RIGHT * 0.15))
        self.clear_scene()

    def open(self):
        with self.voiceover(
            "Open questions. <bookmark mark='a'/> Which analysis choices matter most, and can a field agree on "
            "defaults without freezing its methods? <bookmark mark='b'/> Is a group map, or a person's own map, the "
            "right object for a theory of the mind? <bookmark mark='c'/> What would it take for a brain measure to "
            "predict one person's behaviour well enough to use? <bookmark mark='d'/> And when a network predicts "
            "brain activity, what has been explained?"
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.pair(B.say_(r"4", "#5AC8FA"), B.say_("?", "#5AC8FA"), h=2.6, w=3.6, buff=0.7), r"open questions"),
                B.Panel(B.pair(D.gear(), D.gear(), D.gear(), B.say_("?", "#FF7A7A"), h=1.9, w=2.4), r"which choices matter most?"),
                B.Panel(B.pair(B.people(5, "#4CD98A"), B.say_(r"or", "#4CD98A"), D.person(2.4), B.say_("?", "#4CD98A"), h=1.9, w=2.4), r"a map of the group, or of one person?"),
                B.Panel(B.then(B.pair(B.pic("brain")), B.pair(B.pic("crystal"))), r"when could it predict one person?"),
                B.Panel(B.pair(B.pic("robot_head"), B.say_(r"$=$", "#FF9F43"), B.pic("brain"), B.say_("?", "#FF9F43"), h=1.9, w=2.4), r"a network predicts it: what's been explained?"),
            ])
        self.clear_scene()
