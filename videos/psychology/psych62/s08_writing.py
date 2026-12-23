from __future__ import annotations

from videos.psychology.psych62.common import *  # noqa: F403


class Writing(VoiceoverScene):
    def construct(self):
        card_section(self, 7, r"Writing it", r"How is a result written so that it can be trusted?",
                     scale=("person",))
        self.explore()
        self.abstract()
        self.paper()

    def explore(self):
        e = load("explore")
        board_section(self, [
            ("p15 = shield_check", r"everyone, every trial: the same answer", WHITE),
            ("hist p5", r"because people really do differ", MODEL),
            ("hues > ruler", r"more spread than the last paradox had", PERSON),
            ("scales random_walk", r"it's differences against noise that counts", YOU),
        ], narration="Then the exploratory analyses, labelled as such. <bookmark mark='a'/> With all fifty-four people, and "
           "mirror trials included, the reliability is zero point seven three, from zero point five seven to zero "
           "point eight three: the same answer. <bookmark mark='b'/> Why didn't the paradox bite? People's slopes "
           "really differ, with a standard deviation of about four milliseconds per degree around a mean of about "
           "twelve. <bookmark mark='c'/> Part 59's Stroop-like effect had a spread about a quarter of its mean. "
           "Rotation's is about a third, and each person gives many trials per angle. <bookmark mark='d'/> So "
           "robustness alone doesn't doom reliability. The ratio of real differences to trial noise does.", tag=psyche_tag(r"\texttt{thesis}, \ exploratory"))

    def paper(self):
        board_section(self, [
            ("swap ?", r"introduction", MODEL),
            ("lock clipboard", r"method", PERSON),
            ("scatter", r"results", GOOD),
            ("scales bulb", r"discussion", SYMP),
            ("!world", r"limits", AUTH),
        ], narration="Then the paper. <bookmark mark='a'/> The introduction: the two results that collide, and the question, "
           "with the design's limits stated before the result. <bookmark mark='b'/> The method: the registered plan, "
           "its hash, and the deviation with the original rule. <bookmark mark='c'/> The results: registered first, "
           "exploratory after, and every person's data in one figure. <bookmark mark='d'/> The discussion: what the "
           "result changes, that the paradox is a ratio, not a law about robust effects, and what it doesn't. "
           "<bookmark mark='e'/> And the limits: one data set, forty people, one session. Split-half reliability "
           "isn't test-retest reliability over weeks.")

    def abstract(self):
        d = load("stage2")
        board_section(self, [
            ("? ruler person", r"can a robust effect measure one person?", WHITE),
            ("intervals", r"the estimate, with its interval", MODEL),
            ("scales ?", r"inconclusive, leaning against the paradox", PERSON),
            ("1 folder p15", r"one dataset; a bigger one would settle it", AUTH),
        ], narration="Here is the abstract as it would be written. <bookmark mark='a'/> Is a robust effect a reliable measure "
           "of a person? We tested the mental-rotation slope in a registered report, with the analysis written as "
           "code and hashed before the data were opened. <bookmark mark='b'/> In open trial-level data, forty people "
           "after one reported deviation, the slope's split-half reliability was zero point seven four, with an "
           "interval from zero point five one to zero point eight seven. The mean response time's was zero point "
           "nine four. <bookmark mark='c'/> The registered test of the reliability paradox was inconclusive, and the "
           "estimate leans against it. The slope is usable for individual differences at moderate cost. "
           "<bookmark mark='d'/> Limits: one dataset, one task, one sample. A larger replication with the same "
           "plan would settle it.")
