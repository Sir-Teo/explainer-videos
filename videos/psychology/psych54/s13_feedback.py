from __future__ import annotations

from videos.psychology.psych54.common import *  # noqa: F403


class Feedback(VoiceoverScene):
    def construct(self):
        card_section(self, 12, r"Feedback", r"Does feedback always help?")
        self.kluger()
        self.content()
        self.good()

    def kluger(self):
        board_section(self, [
            ("600 speech", r"over 600 effects of feedback", WHITE),
            ("growth_line 0.4", r"on average, it helps", GOOD),
            ("pie:38 !growth_line", r"in over a third, it hurts", AUTH),
            ("!person clipboard", r"talk about the task, not the person", MODEL),
            ("speech > two_paths", r"one word, opposite effects", YOU),
        ], narration="Does feedback always help? <bookmark mark='a'/> In 1996 Avraham Kluger and Angelo DeNisi pooled over six "
           "hundred effects of feedback on performance. <bookmark mark='b'/> The average effect was positive, about "
           "zero point four standard deviations. <bookmark mark='c'/> But in over a third of the comparisons, "
           "feedback made performance worse. <bookmark mark='d'/> Feedback that pointed attention at the self, "
           "praise or criticism of the person, tended to hurt. Feedback about the task, and how to improve it, "
           "tended to help. <bookmark mark='e'/> The same word names interventions with opposite effects.", tag=published_tag(r"Kluger \& DeNisi (1996)"))

    def good(self):
        board_section(self, [
            ("clipboard wrench", r"about the task", GOOD),
            ("clock brain", r"timely", MODEL),
            ("repeat puzzle", r"acted on", PERSON),
            ("!star ruler", r"not a grade alone", AUTH),
        ], narration="So what does feedback that works look like? <bookmark mark='a'/> It's about the task: what was right, "
           "what to change, and the next step. <bookmark mark='b'/> It's timely, while the attempt is still in "
           "memory. For retrieval practice, that's right after the answer. <bookmark mark='c'/> It's acted on, with a "
           "chance to try again. Feedback without a second attempt is information without practice. "
           "<bookmark mark='d'/> And it's not a grade alone. A mark tells you where you stand, not how to improve.")

    def content(self):
        board_section(self, [
            ("reject ?", r"just ``wrong'' teaches little", AUTH),
            ("shield_check speech", r"the right answer teaches", GOOD),
            ("dice shield_check", r"a lucky guess becomes knowledge", MODEL),
            ("bolt reject > brain", r"a confident mistake sticks best, corrected", PERSON),
        ], narration="What should the feedback say? <bookmark mark='a'/> After a wrong answer, being told \"wrong\" alone does "
           "little, because the learner still lacks the right answer. Harold Pashler and colleagues found this in "
           "2005. <bookmark mark='b'/> The correct answer is what helps, and an explanation helps most when the task "
           "needs understanding rather than recall. <bookmark mark='c'/> After a right answer given with low "
           "confidence, feedback helps too. Andrew Butler, Jeffrey Karpicke and Henry Roediger showed it turns a "
           "guess into something known. <bookmark mark='d'/> And, surprisingly, errors made with high confidence "
           "are corrected best. The surprise marks them, like Part 17's prediction error.")
