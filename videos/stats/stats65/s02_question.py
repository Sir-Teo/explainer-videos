from __future__ import annotations


from explainer.boards import board_section
from videos.stats.stats65.common import *  # noqa: F403


class Question(LectureMixin, StatsScene):
    def construct(self):
        self.card_voiceover("Chapter one. Choosing a question.", 1, r"Choosing a question", r"Important, \ open, \ and small enough")
        self.ask("A good dissertation question is...",
                 ["important, open, and small enough to answer", "as broad as possible"], 0,
                 say="Choosing a question. What makes a good dissertation question?",
                 reveal="It matters to someone's decisions, it's open, and it's small enough to answer in the time "
                        "there is, with a way to check the answer.")
        self.criteria()
        self.finding()
        self.candidates()
        self.chosen()
        self.why()
        self.scope()
        self.what_counts()
        self.answer()

    def criteria(self):
        board_section(self, [
            ("star ?", r"what makes a good question"),
            ("p5 scales", r"it matters to someone"),
            ("door ?", r"it is still open"),
            ("snip clock", r"and small enough to finish"),
        ], narration=(
            "<bookmark mark='a'/> A good dissertation question has four properties. <bookmark mark='b'/> It matters: "
            "someone's decisions depend on the answer. <bookmark mark='c'/> It is open: the literature does not already "
            "settle it, which takes reading to establish. <bookmark mark='d'/> And it is small enough to answer in the time "
            "available, with a precise statement that could turn out false. Most first questions are too large; the craft "
            "is in cutting them down without cutting out what made them matter."))

    def candidates(self):
        board_section(self, [
            ("two_paths ?", r"choosing a question small enough to answer"),
            ("causal_graph elephant", r"learned adjustment: important, and huge"),
            ("lock world", r"privacy beyond the mean: a field of its own"),
            ("!shield_check speech", r"a promise per answer: impossible in general"),
            ("weights intervals shield_check", r"intervals when the weights are guessed", THESISC),
        ], narration=("<bookmark mark='a'/> Candidates from the last ten parts' open problems. <bookmark mark='b'/> Valid inference "
            "with learned adjustment sets, from Part sixty-two: important, but large. <bookmark mark='c'/> Private inference "
            "beyond the mean, from Part sixty-three: important, and a field of its own. <bookmark mark='d'/> Conditional "
            "guarantees for generation, from Part sixty-four: impossible in general, as Part fifty-seven proved. <bookmark "
            "mark='e'/> And coverage of weighted conformal prediction when the weights are estimated, from Parts "
            "fifty-seven and sixty: important for every deployed model whose population drifts, and small enough to make "
            "progress on."))

    def chosen(self):
        self.lad_voiceover(
            "<bookmark mark='a'/> The setting, from Part fifty-seven. <bookmark mark='b'/> Calibration data come from a source distribution P, and the test point from a target Q with the same conditional law of Y given X, but different covariates: covariate shift. <bookmark mark='c'/> Ryan Tibshirani, Rina Foygel Barber, Emmanuel Candes and Aaditya Ramdas showed in 2019 that weighting each calibration score by the likelihood ratio w of x restores the guarantee: coverage at least one minus alpha under Q. <bookmark mark='d'/> But w is the density of Q over the density of P, which nobody knows. It is estimated, usually with Part sixty's classifier trick, and the oracle theorem no longer applies automatically. Existing robustness results analyze estimated weights; this lesson derives one simple bound rather than establishing a new unsolved field.",
            [(r"\text{covariate shift}", r":", r"P_X \ne Q_X, \ \ P_{Y \mid X} = Q_{Y \mid X}", 40),
             (r"\text{weights}", r":", r"w(x) = dQ_X / dP_X", 40),
             (r"\text{known } w", r"\Rightarrow", r"Q(Y \in \hat C(X)) \ge 1 - \alpha", 40),
             (r"\text{estimated } \hat w", r"\Rightarrow", r"?", 40)],
            [r"Part 57", r"the likelihood ratio", r"Tibshirani et al. (2019)", r"the question"],
            colors=[(3, THESISC)])

    def why(self):
        board_section(self, [
            ("world ?", r"why it matters"),
            ("hospital > hospital", r"trained in one place, \ used in another"),
            (r"90\% ? 60\%", r"is the promised ninety still ninety?"),
            ("weights dip", r"how far can it fall if the weights are off?"),
        ], narration=(
            "<bookmark mark='a'/> Why it matters. <bookmark mark='b'/> A model trained on one hospital's patients and "
            "deployed at another, a survey's volunteers standing in for a population, a benchmark's questions for a user's: "
            "each can involve covariate shift, but equal conditional outcome laws must be justified rather than assumed from different populations alone, and each uses estimated weights if it corrects at all. <bookmark mark='c'/> A "
            "practitioner needs to know whether the promised ninety percent is still about ninety, or sixty. <bookmark "
            "mark='d'/> The question, stated so it can be answered: by how much can coverage fall, as a function of how wrong "
            "the weights are?"))

    def scope(self):
        board_section(self, [
            ("snip ?", r"cut the question to size"),
            ("snip two_docs", r"split conformal only"),
            ("bell_shift", r"only the covariates move"),
            ("lock two_docs", r"and the weights come from other data"),
        ], narration=(
            "<bookmark mark='a'/> Cutting the question to size. <bookmark mark='b'/> Split conformal only, not full conformal or jackknife+, because its calibration set is cleanly separate. <bookmark mark='c'/> Covariate shift only, with the conditional law of Y given X unchanged, because that is the setting where weights are the right fix. <bookmark mark='d'/> Weights estimated on data independent of the calibration set, because that is the case a clean proof can reach; same-sample estimation and cross-fitting need additional analysis outside this proof. That does not mean all such cases are globally unsolved in the literature."))

    def what_counts(self):
        board_section(self, [
            ("target calendar", r"decide first what an answer is"),
            ("barrier shield_check", r"a bound someone can use"),
            ("ruler ? barrier", r"and is it close, \ or only true?"),
            ("clipboard target", r"one real case where the truth is known"),
        ], narration=(
            "<bookmark mark='a'/> What would count as an answer? Decide before starting. <bookmark mark='b'/> A bound on "
            "the coverage loss in terms of something a user can estimate, or at least reason about. <bookmark mark='c'/> "
            "Evidence of whether the bound is useful in practice, or only true. <bookmark mark='d'/> And one real dataset "
            "where the truth is known, so the method's behaviour can be seen rather than assumed. Each of the next five "
            "chapters delivers one of these."))

    def finding(self):
        board_section(self, [
            ("magnifier ?", r"where questions come from"),
            ("book*3", r"the last page of good papers"),
            ("wrench ?", r"something odd at work"),
            ("speech speech", r"and talking to people outside"),
        ], narration=(
            "<bookmark mark='a'/> Where do questions come from, in practice? <bookmark mark='b'/> From the open problems "
            "at the end of good papers, and of the last ten parts, which are lists other researchers left on purpose. "
            "<bookmark mark='c'/> From applied work: an analyst who used a method, saw something odd, and asked why. Many of "
            "the Board's broken rows began that way, as a practitioner's surprise. <bookmark mark='d'/> And from talking: a "
            "supervisor, a seminar, a colleague in another field whose data break your assumptions. A question that someone "
            "outside statistics needs answered is usually a good one."))
