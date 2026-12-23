from __future__ import annotations

from videos.psychology.psych57.common import *  # noqa: F403


class Stress(VoiceoverScene):
    def construct(self):
        card_section(self, 2, r"Stress and illness", r"Does a hard life make a body ill?", scale=("person", "society"))
        self.load_()
        self.limits()

    def load_(self):
        board_section(self, [
            ("bolt > repeat", r"a threat, and a loop that should switch off", MODEL),
            ("heart gauge_face weights", r"allostatic load", PERSON),
            ("steps heart", r"status and health", AUTH),
            ("cloud_head steps hospital", r"adverse childhood experiences", SYMP),
        ], narration="Does a hard life make a body ill? <bookmark mark='a'/> Part 10 built the stress loop. A threat raises "
           "cortisol and arousal, and then the loop switches itself off. Repeated for years, it doesn't fully switch "
           "off. <bookmark mark='b'/> Bruce McEwen called the wear allostatic load: blood pressure, inflammation and "
           "metabolism, measured together. <bookmark mark='c'/> Michael Marmot's Whitehall studies of British civil "
           "servants found that the lower the grade, the higher the death rate, at every step of the ladder. "
           "<bookmark mark='d'/> And in 1998 Vincent Felitti and colleagues found that the more kinds of childhood "
           "adversity people reported, the more adult disease they had, in a graded relation.", tag=published_tag(r"Felitti et al.\ (1998)"))

    def limits(self):
        board_section(self, [
            ("bolt ? coin bed", r"stress travels with poverty and poor sleep", AUTH),
            ("cell_virus dice !bolt", r"the virus was assigned; the stress wasn't", MODEL),
            ("flask shield_check", r"the best designs change the stress itself", GOOD),
            ("hist /= person", r"a guide to groups, not a test for you", PERSON),
        ], narration="What can't the correlations say? <bookmark mark='a'/> Most of this evidence is observational. Stress comes "
           "with poverty, smoking, poor sleep and poor care, which is Part 2's confounding. <bookmark mark='b'/> The "
           "cold studies are an experiment for the virus, not for the stress, which was measured, not assigned. "
           "<bookmark mark='c'/> The strongest designs are the viral challenge, natural experiments, and trials that "
           "reduce stress and measure a biological outcome. <bookmark mark='d'/> And a childhood-adversity score "
           "describes groups well and predicts poorly for one person, as Part 47 would warn. It isn't a screening "
           "test.")
