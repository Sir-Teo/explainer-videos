from __future__ import annotations

from videos.psychology.psych56.common import *  # noqa: F403
from explainer.chapter_art import title_art


class Hook(VoiceoverScene):
    def construct(self):
        self.story()
        self.question()
        self.part()

    def story(self):
        board_section(self, [
            ("lineup shield_check gavel", r"she is certain, and the jury believes her", WHITE),
            ("helix !person", r"years later, DNA: it was someone else", AUTH),
            ("pie:75 !eye", r"three in four exonerations: a mistaken witness", PERSON),
            ("hist brain scales", r"detection and memory, with liberty at stake", MODEL),
            ("repeat gavel", r"research changed practice, then its own mind", YOU),
        ], narration="A witness picks a man from a line-up, and she's certain. <bookmark mark='a'/> The jury believes her, and "
           "he goes to prison. <bookmark mark='b'/> Years later, DNA testing shows the crime was committed by someone "
           "else. <bookmark mark='c'/> When Brandon Garrett studied the first two hundred and fifty DNA exonerations "
           "in the United States, about three quarters involved a mistaken eyewitness identification. "
           "<bookmark mark='d'/> The psychology of the courtroom is Part 12's signal detection and Part 21's memory, "
           "with a person's liberty attached. <bookmark mark='e'/> For once, research changed practice. Then it "
           "changed its own mind about one of its reforms.", tag=published_tag(r"Garrett (2011)"))

    def question(self):
        board_section(self, [
            ("lineup ?", r"the line-up", SYMP),
            ("speech bars_cell", r"confessions, and lie detection", MODEL),
            ("magnifier family p10", r"experts, children and juries", PERSON),
            ("gauge_face scales", r"risk tools, and numbers in court", GOOD),
        ], narration="So this part asks: how much should a court trust a memory, a confession or an expert? "
           "<bookmark mark='a'/> The line-up: detection, procedure and confidence. <bookmark mark='b'/> Confessions "
           "and lie detection. <bookmark mark='c'/> Experts, children and juries. <bookmark mark='d'/> And risk tools "
           "and numbers in court.")

    def part(self):
        head = VGroup(label(r"Part 56", font_size=34, color=GREY_B), label(r"Psychology and Law", font_size=56))
        title_art("psych56", head, 0.25)
        with self.voiceover(
            "This is Part 56 of Psychology, Built: psychology and law."
        ):
            self.play(FadeIn(head, shift=UP * 0.2))
        self.clear_scene()
