from __future__ import annotations

from videos.psychology.psych60.common import *  # noqa: F403
from explainer.chapter_art import title_art


class Hook(VoiceoverScene):
    def construct(self):
        self.story()
        self.question()
        self.part()

    def story(self):
        board_section(self, [
            ("robot_head book", r"1958: a learning machine, by a psychologist", WHITE),
            ("dog bell_ring > robot_head", r"AI borrowed learning from psychology", MODEL),
            ("laptop speech heart", r"1966: people confide in a simple script", PERSON),
            ("robot_head exam", r"now machines sit psychology's tests", AUTH),
            ("magnifier robot_head ?", r"each use is a claim we can test", YOU),
        ], narration="In 1958 a learning machine called the Perceptron was published in Psychological Review, by a "
           "psychologist, Frank Rosenblatt. <bookmark mark='a'/> That's where this part begins. <bookmark mark='b'/> "
           "Reinforcement learning came from Pavlov and Thorndike, Parts 16 and 17. For decades artificial "
           "intelligence borrowed from psychology. <bookmark mark='c'/> In 1966 Joseph Weizenbaum's ELIZA turned "
           "people's statements into questions with a simple script, and Weizenbaum was dismayed by how readily its "
           "users confided in it. <bookmark mark='d'/> Now the debt runs both ways. Language models sit psychology's "
           "tests, are proposed as models of the mind, and are used as advisers, helpers and stand-in participants. "
           "<bookmark mark='e'/> Each of those uses is a psychological claim, and this part tests each one with the "
           "tools of the previous fifty-nine.", tag=historical_tag(r"Rosenblatt (1958)"))

    def question(self):
        board_section(self, [
            ("robot_head = brain ?", r"machines as models of minds", SYMP),
            ("exam mask reject", r"the traps in testing them", MODEL),
            ("person + robot_head", r"people with machines", PERSON),
            ("phone heart ?", r"screens, and what machines lack", GOOD),
        ], narration="So this part asks: what can psychology and artificial intelligence now tell each other? "
           "<bookmark mark='a'/> Machines as models of minds, and as subjects of psychology's tests. "
           "<bookmark mark='b'/> The traps: contamination, prompts, and the fact that one model is not a sample. "
           "<bookmark mark='c'/> People with machines: trust, persuasion, care, and stand-in participants. "
           "<bookmark mark='d'/> And screens and well-being, and what machines lack.")

    def part(self):
        head = VGroup(label(r"Part 60", font_size=34, color=GREY_B), label(r"Minds and Machines", font_size=56))
        title_art("psych60", head, 0.25)
        with self.voiceover(
            "This is Part 60 of Psychology, Built: minds and machines."
        ):
            self.play(FadeIn(head, shift=UP * 0.2))
        self.clear_scene()
