from __future__ import annotations

from videos.psychology.psych53.common import *  # noqa: F403
from explainer.chapter_art import title_art


class Hook(VoiceoverScene):
    def construct(self):
        self.story()
        self.reanalysis()
        self.question()
        self.part()

    def story(self):
        board_section(self, [
            ("factory light_bulb p4", r"1924: a factory varies its lights", WHITE),
            ("light_bulb >  coins_up", r"brighter or dimmer, output rises", PERSON),
            ("eye > p5 heart", r"the moral: people like being watched over", MODEL),
            ("book star", r"the founding tale of human relations", GOOD),
            ("bookshelf eye", r"the Hawthorne effect, in every textbook", YOU),
        ], narration="Every course on psychology at work begins with the same story. <bookmark mark='a'/> From 1924 to 1927, at "
           "Western Electric's Hawthorne Works near Chicago, engineers varied the lighting in the rooms where workers "
           "assembled telephone parts. <bookmark mark='b'/> As the story goes, when they raised the light, output "
           "rose, and when they lowered it, output rose again. <bookmark mark='c'/> The moral drawn: workers respond "
           "to being watched and cared about, not to the conditions. <bookmark mark='d'/> Later studies at the plant, "
           "written up by Fritz Roethlisberger and William Dickson in 1939, made it the founding tale of human "
           "relations at work. <bookmark mark='e'/> And the Hawthorne effect entered every methods textbook, Part 2's "
           "included.", tag=historical_tag(r"Roethlisberger \& Dickson (1939)"))

    def reanalysis(self):
        board_section(self, [
            ("!folder ?", r"the data were thought lost", WHITE),
            ("magnifier > folder", r"2011: two economists find them", MODEL),
            ("calendar light_bulb ?", r"the lights always changed before a Monday", PERSON),
            ("!star", r"the famous rise is mostly the retelling", AUTH),
            ("scatter ruler", r"the real story: numbers about prediction", YOU),
        ], narration="What do the data actually show? <bookmark mark='a'/> The illumination studies were never properly "
           "published, and their data were thought lost. <bookmark mark='b'/> In 2011 the economists Steven Levitt "
           "and John List found the original output records and analysed them. <bookmark mark='c'/> Output did rise "
           "in the experimental periods, but it also rose with the season, and the lighting changes always fell on a "
           "Monday, after the weekend. <bookmark mark='d'/> The evidence of a Hawthorne effect in the data was "
           "slight. The famous rise and rise again is mostly the retelling. <bookmark mark='e'/> The real history of "
           "work psychology is less romantic and more useful. It's about numbers that predict.", tag=published_tag(r"Levitt \& List (2011)"))

    def question(self):
        board_section(self, [
            ("scatter ?", r"how well does a method predict?", SYMP),
            ("bookshelf wrench", r"a century of evidence, then a revision", MODEL),
            ("coin scales robot_head", r"money, fairness and algorithms", PERSON),
            ("target note_bill p4 house", r"goals, pay, teams, and where we work", GOOD),
        ], narration="So this part asks: how well can anyone predict who will be good at a job? <bookmark mark='a'/> Validity: "
           "correlations between a method and later performance, and why they mislead. <bookmark mark='b'/> A "
           "century of evidence, and its revision in 2022. <bookmark mark='c'/> Money, fairness and algorithms. "
           "<bookmark mark='d'/> And goals, pay, teams, and where people work.")

    def part(self):
        head = VGroup(label(r"Part 53", font_size=34, color=GREY_B), label(r"People at Work", font_size=56))
        title_art("psych53", head, 0.25)
        with self.voiceover(
            "This is Part 53 of Psychology, Built: people at work."
        ):
            self.play(FadeIn(head, shift=UP * 0.2))
        self.clear_scene()
