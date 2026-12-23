from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B

from videos.psychology.psych47.common import *  # noqa: F403


class Frontier(VoiceoverScene):
    def construct(self):
        self.card()
        self.three()
        self.open_questions()

    def card(self):
        card = chapter_card(15, r"Frontier: \ the science of one", r"Can psychology be about individuals, \ at scale?",
                            lit={2018: r"Fisher et al."}, part=PART, scale=("person",), marr=("what", "how"))
        with self.voiceover("Chapter fifteen. Frontier: the science of one."):
            self.play(FadeIn(card, shift=UP * 0.2))
        self.clear_scene()

    def three(self):
        head = heading(r"Three frontiers")
        data = (
            (r"idiographic at scale", r"a model for each person, \ fitted to their own months of data, \ and then "
                                      r"compared across thousands of persons", MODEL),
            (r"how much data", r"how many stimuli, \ occasions and people a claim needs, \ planned like power for "
                               r"each level at once", PERSON),
            (r"streams and models", r"phones and wearables give sleep, \ movement and speech continuously; \ joining "
                                    r"them to models of a mind is new, \ and privacy comes first", GOOD),
        )
        rows = VGroup()
        for name, how, c in data:
            rows.add(VGroup(word_chip(name, color=c, font_size=17, width=3.6), wrapped_label(how, 8.6, 20, WHITE))
                     .arrange(RIGHT, buff=0.4))
        rows.arrange(DOWN, aligned_edge=LEFT, buff=0.5).move_to([0, -0.2, 0])
        with self.voiceover(
            "Three frontiers. <bookmark mark='a'/> Idiographic science at scale: a model for each person, fitted to "
            "their own months of data, then compared across thousands of persons. <bookmark mark='b'/> How much data: "
            "how many stimuli, occasions and people a claim needs, planned like power at every level at once. "
            "<bookmark mark='c'/> And streams and models: phones and wearables record sleep, movement and speech "
            "continuously. Joining them to models of a mind is new, and privacy comes first."
        ) as vo:
            self.play(FadeIn(head))
            for m, r in zip("abc", rows):
                vo.wait_until(m)
                self.play(FadeIn(r, shift=RIGHT * 0.15))
        self.clear_scene()

    def open_questions(self):
        with self.voiceover(
            "Open questions. <bookmark mark='a'/> Which psychological processes are close enough to ergodic that "
            "group studies describe individuals? <bookmark mark='b'/> How many occasions does one person's model need "
            "before it beats the population's? <bookmark mark='c'/> Can early-warning signals be read from the data "
            "people will actually give? <bookmark mark='d'/> And how should a field choose and report its stimuli, so "
            "that its claims say what they cover?"
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.pair(B.say_(r"4", "#5AC8FA"), B.say_("?", "#5AC8FA"), h=2.6, w=3.6, buff=0.7), r"open questions"),
                B.Panel(B.pair(B.people(5, "#FF7A7A"), B.say_(r"$\approx$", "#FF7A7A"), D.person(2.2), B.say_("?", "#FF7A7A"), h=1.9, w=2.4), r"when is the crowd close enough?"),
                B.Panel(B.pair(B.pic("calendar"), B.pic("ruler"), B.say_("?", "#4CD98A"), h=2.2, w=3.0, buff=0.6), r"how many days before your own model wins?"),
                B.Panel(B.pair(B.pic("bell_ring"), D.phone(2.2), B.say_("?", "#B79CFF"), h=2.2, w=3.0, buff=0.6), r"can a warning be read in real data?"),
                B.Panel(B.pair(B.pic("face"), B.pic("face"), B.pic("face"), B.say_("?", "#FF9F43"), h=1.9, w=2.4), r"how should stimuli be chosen, and reported?"),
            ])
        self.clear_scene()
