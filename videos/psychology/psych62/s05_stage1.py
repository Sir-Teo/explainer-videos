from __future__ import annotations

from videos.psychology.psych62.common import *  # noqa: F403


class StageOne(VoiceoverScene):
    def construct(self):
        card_section(self, 4, r"The registered report, \ Stage 1", r"What must be fixed before the data are "
                     r"analysed?", marr=("what",))
        self.theory()
        self.plan()

    def theory(self):
        board_section(self, [
            ("two_crowds ? hist", r"if everyone shows it, can it tell people apart?", WHITE),
            ("0.70 !ruler", r"the bet: too unreliable, below 0.70", AUTH),
            ("clock >> growth_line", r"plain speed should be steadier than the slope", MODEL),
            ("0.70 ruler shield_check", r"the rival: a stable skill, 0.70 or more", GOOD),
        ], narration="What must be fixed before the data are analysed? First the theory and hypotheses. <bookmark mark='a'/> "
           "The theory is Part 59's reliability paradox: an effect almost everyone shows may leave little "
           "difference between people to measure, and a slope, like a difference, doubles trial noise. "
           "<bookmark mark='b'/> H1, the risky prediction: the split-half reliability of a person's rotation slope "
           "is below zero point seven. <bookmark mark='c'/> H2, the corollary: a person's mean time on the same "
           "trials is more reliable than the slope. <bookmark mark='d'/> And the alternative: rotation speed is a "
           "stable spatial ability, Part 32's subject, with a reliability of zero point seven or more.")

    def plan(self):
        d = load("plan")
        board_section(self, [
            ("p15 folder", r"54 people, 96 trials each, already public", WHITE),
            ("sieve", r"which trials count, fixed in advance", MODEL),
            ("exam = exam", r"odd trials against even trials", PERSON),
            ("two_paths 0.70", r"below, above, or can't tell", GOOD),
            ("lock key", r"the plan sealed before the analysis", YOU),
        ], narration="Then the plan, written as code. <bookmark mark='a'/> The data: Ganis and Kievit's open study, fifty-four "
           "people with ninety-six trials each, already public, and its reliability never computed in this series. "
           "<bookmark mark='b'/> The trials: correct same trials between two hundred milliseconds and ten seconds, "
           "from people with at least four usable trials per angle in each half. <bookmark mark='c'/> The analysis: "
           "each person's slope in odd and in even trials, the correlation of the halves, the Spearman-Brown "
           "correction, and a bootstrap interval over people. <bookmark mark='d'/> The decision: supported if the "
           "interval lies below zero point seven, refuted if it lies above, and otherwise inconclusive. "
           "<bookmark mark='e'/> And the plan's fingerprint, a SHA-256 hash recorded before the analysis ran. Any "
           "change afterwards would show.", tag=published_tag(r"Ganis \& Kievit (2015)"))
