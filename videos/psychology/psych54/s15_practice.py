from __future__ import annotations

from videos.psychology.psych54.common import *  # noqa: F403


class Practice(VoiceoverScene):
    def construct(self):
        card_section(self, 14, r"In practice: \ a course's study plan, \ redesigned", r"What would you change in a "
                     r"course tomorrow?", scale=("person", "society"))
        self.where()
        self.plan()

    def where(self):
        board_section(self, [
            ("book repeat exam", r"course design", MODEL),
            ("laptop calendar", r"edtech", PERSON),
            ("briefcase hourglass", r"corporate training", SYMP),
            ("dice exam calendar", r"evaluation", GOOD),
        ], narration="Where is this a job? <bookmark mark='a'/> In course design: curricula with cumulative review, and "
           "assessments that ask for retrieval and application. <bookmark mark='b'/> In educational technology: "
           "flashcard and tutoring products, whose schedulers and student models are this part's mathematics. "
           "<bookmark mark='c'/> In corporate training, where a one-day workshop is massed practice, and spacing it "
           "costs little and keeps more. <bookmark mark='d'/> And in evaluation: randomized trials of products and "
           "programmes, judged by later learning, not by how satisfied the learners felt.")

    def plan(self):
        board_section(self, [
            ("chalkboard p5 book", r"before: lectures, then rereading", AUTH),
            ("exam*5", r"five quick questions, every class", GOOD),
            ("calendar > exam", r"every set revisits old weeks", MODEL),
            ("shuffle ?", r"mixed problems, no labels", PERSON),
            ("book > puzzle", r"examples first, then on your own", SYMP),
            ("exam calendar p5", r"test again a term later", YOU),
        ], narration="Here's a worked redesign of a twelve-week statistics course. <bookmark mark='a'/> Before: lectures, weekly "
           "problem sets on that week's topic, a midterm and a final, and students rereading slides before exams. "
           "<bookmark mark='b'/> Retrieval: a five-question quiz at the start of each class, low stakes, with the "
           "answers discussed. <bookmark mark='c'/> Spacing: every problem set includes two questions from three and "
           "six weeks earlier, and the final is cumulative, and says so. <bookmark mark='d'/> Interleaving: the last "
           "third of each set mixes kinds of test without labels, because choosing the test is the skill. "
           "<bookmark mark='e'/> Load: worked examples first, faded to completion problems, then full problems. "
           "<bookmark mark='f'/> And evaluation: a delayed test of the same items a term later, against last year's "
           "cohort, with the students told why the course feels harder.")
