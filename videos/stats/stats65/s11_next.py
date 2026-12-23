from __future__ import annotations

from explainer.boards import board_section
from videos.stats.stats65.common import *  # noqa: F403


class WhereNext(LectureMixin, StatsScene):
    def construct(self):
        self.card_voiceover("Chapter ten. Where to go next.", 10, r"Where to go next", r"Beyond the series")
        self.ask("Beyond the series, the best way to keep learning statistics is to...",
                 ["read, reproduce, and do a project", "memorize theorems"], 0,
                 say="Where to go next. What's the best way to keep learning statistics after the series?",
                 reveal="Read the books and papers, reproduce their results, and take on a real project, testing "
                        "your methods against the truth where you can. And report what you find, including the "
                        "broken rows.")
        self.books()
        self.problems_left()
        self.journals()
        self.replicate()
        self.habits()
        self.answer()
        self.checkpoint([("Broken promises came mostly from?", "violated assumptions and habits"),
                         ("What makes a number worth believing?", "a check against a known truth or a sourced record")],
                        narration="The last checkpoint of the degree.",
                        answers_narration="Assumptions and habits. And a check against the truth.")

    def books(self):
        board_section(self, [
            ("bookshelf", r"one book for each direction"),
            ("book shield_check", r"theory: van der Vaart; Wainwright", S.EST),
            ("book tangent", r"models: Gelman; Hastie and Tibshirani", S.KEPT),
            ("book causal_graph", r"causes: Hernán and Robins", S.ALT),
            ("book compass", r"the frontier: conformal prediction", S.ACCENT),
        ], narration=("<bookmark mark='a'/> A reading list beyond the series, one book for each direction. <bookmark mark='b'/> For "
            "theory: Aad van der Vaart's Asymptotic Statistics, and Martin Wainwright's High-Dimensional Statistics. "
            "<bookmark mark='c'/> For modelling: Andrew Gelman and colleagues' Bayesian Data Analysis, and Trevor Hastie, "
            "Robert Tibshirani and Jerome Friedman's Elements of Statistical Learning. <bookmark mark='d'/> For causes: "
            "Miguel Hernan and James Robins's Causal Inference: What If, and Guido Imbens and Donald Rubin's book. <bookmark "
            "mark='e'/> And for the frontier: Anastasios Angelopoulos, Rina Foygel Barber and Stephen Bates's book on "
            "conformal prediction, and the arXiv's statistics listings, every morning."))

    def journals(self):
        board_section(self, [
            ("speaker book", r"where the field talks"),
            ("book*3", r"the statistics journals"),
            ("flask stethoscope wheat", r"the journals of every science"),
            ("laptop mortarboard", r"and the machine-learning meetings"),
        ], narration=(
            "<bookmark mark='a'/> Where the field talks. <bookmark mark='b'/> The Annals of Statistics, the Journal of the "
            "Royal Statistical Society, Biometrika and the Journal of the American Statistical Association, for methods and "
            "theory. <bookmark mark='c'/> Applied journals in every science, where the methods meet their data and often "
            "fail in instructive ways. <bookmark mark='d'/> And the machine-learning conferences, where much of the frontier "
            "of Parts fifty-six to sixty-four now appears first."))

    def habits(self):
        board_section(self, [
            ("clipboard 4", r"four habits"),
            ("dice ?", r"what could the data have been?"),
            ("clipboard cycle3", r"say what you assume, \ and test it"),
            ("wrench shield_check", r"design first, \ and report everything"),
        ], narration=(
            "<bookmark mark='a'/> And four habits, the degree's in summary. <bookmark mark='b'/> Ask what the data could "
            "have been, not only what they are: the sampling distribution is the subject. <bookmark mark='c'/> Say what is "
            "assumed, and test what can be tested by simulation before trusting it. <bookmark mark='d'/> Prefer designs that "
            "make assumptions true over models that hope they are. And report what you find, including the broken rows."))

    def problems_left(self):
        board_section(self, [
            ("compass ?", r"where to go next"),
            ("robot_head star intervals", r"intervals after a model has chosen", S.EST),
            ("repeat shield_check", r"tests you may watch, for complex models", S.KEPT),
            ("bug + swap", r"bad data and a changed world, together", S.ALT),
            ("causal_graph lock robot_head", r"causes, privacy, and models in the loop", S.PRIOR),
            ("weights bulb", r"and this thesis, taken further", S.ACCENT),
        ], narration=("<bookmark mark='a'/> The open problems the last ten parts left, as directions within active literatures, not claims that every subproblem lacks existing results. <bookmark mark='b'/> Inference after selection with learned models, and conditional guarantees beyond the marginal. <bookmark mark='c'/> Anytime-valid inference for complex models, and adaptive experiments with honest intervals. <bookmark mark='d'/> Robustness to shift and contamination at once, and transport with estimated maps. <bookmark mark='e'/> Causal inference with learned adjustment sets, interference at scale, privacy beyond the mean, and statistics with models in every loop. <bookmark mark='f'/> And this dissertation's own: extensions beyond this proof for dependent weight fitting, and sharper score-aware analyses. Existing cross-fitting and robustness results should be checked before claiming novelty."))

    def replicate(self):
        board_section(self, [
            ("repeat book", r"how to keep learning"),
            ("star book", r"pick a paper you admire, \ redo its main table"),
            ("magnifier clipboard", r"find the choices it did not mention"),
            ("swap ?", r"then change one thing"),
        ], narration=(
            "<bookmark mark='a'/> The best way to keep learning, after a course like this one. <bookmark mark='b'/> Pick "
            "a paper you admire, and replicate its main table: its simulations, then its data analysis. <bookmark "
            "mark='c'/> You will find the choices the paper did not report, the tuning it needed, and, now and then, a "
            "result that does not reproduce. Each is a lesson no textbook gives. <bookmark mark='d'/> Then change one "
            "assumption and run it again. That is how most of this series' Board rows were made, and how most "
            "dissertations begin."))
