from __future__ import annotations

from explainer.boards import board_section
from videos.stats.stats62.common import *  # noqa: F403


class OpenProblems(LectureMixin, StatsScene):
    def construct(self):
        self.card_voiceover("Chapter ten. Open problems at the frontiers of causal inference.", 10, r"Open problems",
                            r"Where identification stops")
        self.ask("An effect is not identified. The honest report is...",
                 ["a point estimate under a convenient assumption", "bounds, or a sensitivity analysis"], 1,
                 say="Where identification stops. When an effect isn't identified, what's the honest report?",
                 reveal="Bounds, or a sensitivity analysis showing how the answer moves with the untestable "
                        "assumption. A point estimate under a convenient assumption hides the assumption.")
        self.map_()
        self.op_unstructured()
        self.op_equilibrium()
        self.op_longterm()
        self.op_discovery()
        self.op_representation()
        self.problems()
        self.answer()
        self.checkpoint([("The PC algorithm recovers a graph up to?", "its Markov equivalence class"),
                         ("Transport a trial by reweighting on?", "the effect modifiers that differ")],
                        narration="Checkpoint. Discovery and fusion.",
                        answers_narration="The equivalence class. And the effect modifiers.")

    def map_(self):
        hdr = [r"when this fails", r"replace it with", r"and get"]
        body = [
            [r"a blocking set exists", r"the do-calculus, \ the front door", r"identification, \ or a hedge"],
            [r"no hidden confounding", r"a sensitivity model", r"bounds as $\Lambda$ grows"],
            [r"the confounder is measured", r"two proxies + bridge/completeness", r"proximal identification"],
            [r"no interference", r"an exposure mapping", r"direct and spillover effects"],
            [r"one treatment, \ one time", r"Q-learning, \ the g-formula", r"optimal regimes"],
            [r"a known graph", r"discovery, \ with assumptions", r"an equivalence class"],
            [r"the same population", r"selection diagrams", r"transported effects"],
            [r"a long wait", r"a surrogate index", r"early, \ if surrogacy, comparability and support hold"],
        ]
        cols = [GREY_B, IDC, HIDC, IDC, TRTC, TRTC, HIDC, IDC, GOLDC]
        tab = table_rows([hdr] + body, font_size=24, col_buff=0.7, row_buff=0.25, colors=cols).move_to([0, 0.1, 0])
        if tab.width > 12.6:
            tab.width = 12.6
        heading = Tex(r"Causal inference: assumptions, replacements and guarantees", font_size=36, color=WHITE)
        if heading.width > 12.6:
            heading.width = 12.6
        heading.move_to([0, 3.3, 0])
        self.add(heading)
        with self.voiceover(
            "<bookmark mark='a'/> The part in one table: each textbook assumption, what replaces it when it fails, and what "
            "that buys. <bookmark mark='b'/> The do-calculus and the front door where no blocking set exists. A sensitivity "
            "model where hidden confounding cannot be ruled out. Two proxies for an unmeasured confounder. An exposure "
            "mapping for interference. Q-learning and the g-formula for sequences of decisions. Discovery, up to "
            "equivalence, for an unknown graph. Selection diagrams for a new population. And a surrogate index for a long "
            "wait."
        ) as vo:
            self.play(FadeIn(tab[0]))
            vo.wait_until("a")
            vo.wait_until("b")
            self.play(LaggedStart(*[FadeIn(r, shift=RIGHT * 0.15) for r in tab[1:]], lag_ratio=0.6), run_time=20.0)
        self.wait(1.0)
        self.clear_scene()

    def op_unstructured(self):
        board_section(self, [
            ("envelope photo ?", r"causes hidden in text and images"),
            ("clipboard scanner", r"a doctor's notes, \ a scan"),
            ("brain ? sieve", r"it works if the summary drops nothing"),
            ("intervals ? neural_net", r"honest doubt about what was missed"),
        ], narration=(
            "<bookmark mark='a'/> Problem one: confounders in text, images and records. <bookmark mark='b'/> A doctor's notes "
            "or a patient's scans may hold the confounding information, but no one knows which features matter. <bookmark "
            "mark='c'/> Adjusting for learned representations, as Victor Veitch and co-authors proposed for text in 2020, "
            "works when the representation keeps every confounding signal, which cannot be checked from data alone. "
            "<bookmark mark='d'/> Valid inference when the adjustment set is learned by a deep model, with honest "
            "uncertainty about what it missed, is open."))

    def op_equilibrium(self):
        board_section(self, [
            ("hubs city", r"when everyone is touched"),
            ("briefcase scales", r"training helps some, \ and hurts their rivals"),
            ("wave world", r"a price change reaches everybody"),
            ("pin ? city", r"learn the whole from a partial trial"),
        ], narration=(
            "<bookmark mark='a'/> Problem two: interference at scale. <bookmark mark='b'/> A job-training programme that helps its participants may hurt non-participants competing for the same jobs; a price change ripples through a market. <bookmark mark='c'/> These general-equilibrium effects are interference with everyone, beyond simple local exposure mappings, and experiments at the level of whole markets are rare. <bookmark mark='d'/> Identifying equilibrium effects from partial experiments and observational networks, with guarantees, is open."))

    def op_longterm(self):
        board_section(self, [
            ("hourglass growth_line", r"effects many years away"),
            ("two_paths chain_break", r"the early signal can mislead, \ silently"),
            ("book*3", r"learn from past trials which signals to trust"),
            ("gauge_face ?", r"guarantees when it is only nearly true"),
        ], narration=(
            "<bookmark mark='a'/> Problem three: long-term effects without surrogacy. <bookmark mark='b'/> Chapter nine's "
            "index needs every path through the surrogates, which the surrogate paradox shows can fail silently. <bookmark "
            "mark='c'/> Combining many past experiments, each with both short and long outcomes, to learn which surrogates "
            "can be trusted for which treatments, is a promising route, a kind of meta-learning of surrogacy. <bookmark "
            "mark='d'/> Methods with guarantees that degrade gracefully when surrogacy is only approximate are open."))

    def op_discovery(self):
        board_section(self, [
            ("latent causal_graph", r"hidden causes, \ small samples"),
            ("causal_graph ? causal_graph", r"the answer is a wider family of graphs"),
            ("scales matching", r"near-cancelling paths fool every method"),
            ("intervals ? causal_graph", r"error bars for a graph"),
        ], narration=(
            "<bookmark mark='a'/> Hidden variables and finite samples complicate discovery. <bookmark mark='b'/> FCI describes a broader equivalence class using partial ancestral graphs under its assumptions. <bookmark mark='c'/> Plain faithfulness does not by itself ensure uniformly consistent discovery as models approach near-cancellation. This does not imply that all honest confidence sets are impossible: some can be wide or uninformative, and stronger model classes admit more specific results. <bookmark mark='d'/> Useful, scalable uncertainty statements under plausible model restrictions remain an active area, alongside existing restricted-class methods."))

    def op_representation(self):
        board_section(self, [
            ("photo > causal_graph", r"find the causes in the pixels"),
            ("brain ?", r"can a machine learn them by itself?"),
            ("hand world", r"yes, \ with pushes or many environments"),
            ("seal ?", r"when can we trust them as causes?"),
        ], narration=(
            "<bookmark mark='a'/> Problem five: causal representation learning. <bookmark mark='b'/> Bernhard Schölkopf and "
            "co-authors asked in 2021 whether the causal variables themselves can be learned from raw data such as pixels. "
            "<bookmark mark='c'/> Identifiability results exist with interventions or multiple environments, Part sixty's "
            "invariance, but they need strong assumptions about how the data arose. <bookmark mark='d'/> When learned "
            "variables support valid causal conclusions, and how to test it, is open, and connects to Part sixty-four's "
            "questions about large models."))

    def problems(self):
        board_section(self, [
            ("book ?", r"five open problems", S.ACCENT),
            ("photo speech ?", r"confounders hidden in text and images"),
            ("map_dots coin", r"when a policy changes the whole market"),
            ("clock calendar ?", r"when early signs only half tell"),
            ("intervals causal_graph", r"error bars for a learned graph"),
            ("robot_head causal_graph ?", r"do models learn causes?"),
        ], narration=("<bookmark mark='a'/> Five open problems. <bookmark mark='b'/> Inference with learned adjustment sets for "
            "unstructured confounders. <bookmark mark='c'/> General-equilibrium effects. <bookmark mark='d'/> Long-term "
            "effects when surrogacy is only approximate. <bookmark mark='e'/> Honest uncertainty for learned graphs. "
            "<bookmark mark='f'/> And when learned representations are causal."))
