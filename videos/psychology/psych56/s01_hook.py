from __future__ import annotations

from videos.psychology.psych56.common import *  # noqa: F403
from explainer.chapter_art import title_art


class Hook(VoiceoverScene):
    def construct(self):
        self.story()
        self.question()
        self.part()

    def story(self):
        rows_section(self, r"A certain witness", [
            (r"a witness picks a man from a line-up, \ and is certain; \ the jury believes her; \ he goes to prison",
             WHITE),
            (r"years later, \ DNA testing shows the crime was committed by someone else", AUTH),
            (r"Brandon Garrett's study of the first 250 DNA exonerations in the United States: \ about three "
             r"quarters involved a mistaken eyewitness identification", PERSON),
            (r"the psychology of the courtroom is Part 12's signal detection and Part 21's memory, \ with a person's "
             r"liberty attached", MODEL),
            (r"for once, \ research changed practice; \ then it changed its own mind about one of its reforms", YOU),
        ], "A witness picks a man from a line-up, and she's certain. <bookmark mark='a'/> The jury believes her, and "
           "he goes to prison. <bookmark mark='b'/> Years later, DNA testing shows the crime was committed by someone "
           "else. <bookmark mark='c'/> When Brandon Garrett studied the first two hundred and fifty DNA exonerations "
           "in the United States, about three quarters involved a mistaken eyewitness identification. "
           "<bookmark mark='d'/> The psychology of the courtroom is Part 12's signal detection and Part 21's memory, "
           "with a person's liberty attached. <bookmark mark='e'/> For once, research changed practice. Then it "
           "changed its own mind about one of its reforms.", tag=published_tag(r"Garrett (2011)"))

    def question(self):
        rows_section(self, r"Today: \ how much should a court trust a memory, \ a confession or an expert?", [
            (r"the line-up: \ detection, \ procedure and confidence", SYMP),
            (r"confessions and lie detection", MODEL),
            (r"experts, \ children and juries", PERSON),
            (r"risk tools and numbers in court", GOOD),
        ], "So this part asks: how much should a court trust a memory, a confession or an expert? "
           "<bookmark mark='a'/> The line-up: detection, procedure and confidence. <bookmark mark='b'/> Confessions "
           "and lie detection. <bookmark mark='c'/> Experts, children and juries. <bookmark mark='d'/> And risk tools "
           "and numbers in court.", font_size=27, buff=0.48)

    def part(self):
        head = VGroup(label(r"Part 56", font_size=34, color=GREY_B), label(r"Psychology and Law", font_size=56))
        title_art("psych56", head, 0.25)
        with self.voiceover(
            "This is Part 56 of Psychology, Built: psychology and law."
        ):
            self.play(FadeIn(head, shift=UP * 0.2))
        self.clear_scene()
