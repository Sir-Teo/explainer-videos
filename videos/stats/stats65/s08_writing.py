from __future__ import annotations

from explainer.boards import board_section
from videos.stats.stats65.common import *  # noqa: F403


class Writing(LectureMixin, StatsScene):
    def construct(self):
        self.card_voiceover("Chapter seven. Writing it up, and what referees will check.", 7, r"Writing and review",
                            r"A result others can check")
        self.ask("A paper that says where its method fails is...",
                 ["weaker", "more useful, and more likely true"], 1,
                 say="Writing it up, and what referees check. A paper that says plainly where its method fails: is "
                     "that a weaker paper?",
                 reveal="It's more useful, and more likely to be true. A method with no stated failures deserves "
                        "suspicion.")
        self.structure()
        self.abstract()
        self.figures()
        self.referees()
        self.report()
        self.repro()
        self.honesty()
        self.answer()

    def structure(self):
        board_section(self, [
            ("book", r"a paper has a known shape"),
            ("? star", r"page one: \ question, \ reason, \ claim"),
            ("clipboard > seal", r"what is assumed, \ then the result"),
            ("magnifier results", r"then evidence, \ and what was not shown"),
        ], narration=(
            "<bookmark mark='a'/> A statistics paper has a conventional shape, because readers search it in a conventional "
            "way. <bookmark mark='b'/> The introduction states the question, why it matters, and the contribution, in that "
            "order, on the first page. <bookmark mark='c'/> The method and theory sections state assumptions before "
            "results, and put long proofs in an appendix. <bookmark mark='d'/> The simulations and the application are "
            "evidence, organized by what each one tests; the discussion says what was not shown."))

    def abstract(self):
        board_section(self, [
            ("quill clipboard", r"say what the evidence says, no more"),
            ("weights ?", r"the true weights are never known"),
            ("intervals ruler shield_check", r"the loss is at most this distance", THESISC),
            ("table shield_check", r"the bound held in 45 of 45 cells", HONC),
            ("bar:73%/91%", r"coverage on real patients: before, and after", ESTC),
        ], narration=("<bookmark mark='a'/> An abstract that matches the corrected evidence. <bookmark mark='b'/> Weighted conformal prediction gives at-least-nominal coverage under known covariate shift; we illustrate the effect of independently estimated or misspecified ratios. <bookmark mark='c'/> A short teaching proof gives a lower bound using the distance between the reweighted source and target, conditional on independent weight and model training. No new theorem priority is claimed. <bookmark mark='d'/> A post hoc corrected rerun preserves the original 45-cell design and reports original predictions, Monte Carlo errors, finite-width summaries and infinite intervals. Its estimates are compatible with the proved lower bounds. <bookmark mark='e'/> An independent-resampling NHANES example raises coverage from about seventy-three to about ninety-one percent; it concerns a fixed empirical law rather than national or newly collected patient outcomes."))

    def referees(self):
        board_section(self, [
            ("magnifier book", r"what referees check"),
            ("seal ?", r"is it new, \ and is it right?"),
            ("wrench clipboard", r"do the tests try to break it?"),
            ("repeat code_page", r"can someone else run it?"),
        ], narration=(
            "<bookmark mark='a'/> What referees check. <bookmark mark='b'/> Is the theorem new, and is it correct? A "
            "referee will notice the relation to Barber and colleagues, so say it first. <bookmark mark='c'/> Are the "
            "assumptions necessary, and are the simulations designed to break them, or only to flatter the method? The "
            "tempered and misspecified arms are there for that. <bookmark mark='d'/> Could the results be reproduced from what "
            "is published? Every number in this part is computed by a seeded script, cached, and tested."))

    def repro(self):
        board_section(self, [
            ("code_page clipboard", r"keep the records"),
            ("hash dice", r"code, \ inputs, \ seeds, \ versions"),
            ("two_docs = two_docs", r"check it a second way"),
            ("calendar clipboard", r"and mark what was changed later"),
        ], narration=(
            "<bookmark mark='a'/> Reproducibility needs concrete records. <bookmark mark='b'/> Version code and input hashes, record random generators, seeds, sample sizes, tolerances and environment. Fixed seeds alone do not guarantee identical final digits across every numerical library or platform. <bookmark mark='c'/> Check important formulas through independent derivations and numerical reference methods, then preserve checks as regression protection. Failures and numerical refinements belong in the evidence too. <bookmark mark='d'/> Preserve the original protocol and label our QA amendment as post hoc. We can verify the amendment's commit precedes this corrected computation; we cannot infer an independently timestamped historical preregistration merely from a protocol committed alongside results."))

    def honesty(self):
        board_section(self, [
            ("person ?", r"the hardest part"),
            ("shield_check + !shield_check", r"report what failed too"),
            ("!quill clipboard", r"no quiet changes afterwards"),
            ("star ?", r"all as hoped? \ be suspicious"),
        ], narration=(
            "<bookmark mark='a'/> And the hardest part. <bookmark mark='b'/> Report the predictions that failed alongside "
            "those that held. <bookmark mark='c'/> Do not quietly change the protocol, the threshold or the comparison after "
            "seeing the data; Part fifty-six's forking paths apply to the researcher too. <bookmark mark='d'/> A dissertation "
            "whose results are all exactly as hoped deserves suspicion. One that says where its method fails is more useful, "
            "and more likely to be true."))

    def report(self):
        board_section(self, [
            ("envelope magnifier", r"a referee writes"),
            ("book = book ?", r"too close to earlier work? \ say how it differs"),
            ("barrier growth_line", r"too loose? \ the study shows how loose"),
            ("clipboard speech", r"too easy a case? \ agreed, \ and stated"),
        ], narration=(
            "<bookmark mark='a'/> A referee's report, as this dissertation might receive one. <bookmark mark='b'/> One: "
            "the theorem is close to Barber and colleagues' results; state the precise difference. Response: it is a "
            "special case with a single computable distance; the paper now says so in the introduction. <bookmark "
            "mark='c'/> Two: the bound is loose; is it useful? Response: the study measures exactly how loose, and when, and "
            "the discussion proposes a score-aware sharpening. <bookmark mark='d'/> Three: the application's classifier was "
            "correctly specified by construction. Response: agreed; the misspecified arm of the simulation shows the other "
            "case, and the limitation is stated."))

    def figures(self):
        board_section(self, [
            ("photo*4", r"four figures, \ one point each"),
            ("barrier decay", r"what the theorem promises"),
            ("bars_two barrier", r"what happened, \ above the bound"),
            ("p10/3 intervals", r"and what it means for real people"),
        ], narration=(
            "<bookmark mark='a'/> The paper's figures, chosen so each makes one point. <bookmark mark='b'/> Figure one: the "
            "bound against the temper, for three shifts: what the theorem promises. <bookmark mark='c'/> Figure two: coverage "
            "by method and shift, with each method's bound dashed beneath it: the numerical estimates are compatible with the bound. Figure three: the slack "
            "against gamma: when it is tight. <bookmark mark='d'/> Figure four: NHANES coverage for the young and the old: "
            "what it means for real people. Four figures, each with its message as its caption, and every number in them "
            "traceable to a seeded line of code."))
