from __future__ import annotations

from explainer.boards import board_section
from videos.stats.stats58.common import *  # noqa: F403


class OpenProblems(LectureMixin, StatsScene):
    def construct(self):
        self.card_voiceover("Chapter fourteen. Open problems in anytime-valid inference and adaptive experiments.", 14,
                       r"Open problems", r"Where the theory is still being written")
        self.ask("To stop whenever the evidence suffices, without inflating error, you need...",
                 ["an e-process, or test martingale", "a fixed sample size"], 0,
                 say="The part in one table. To stop whenever the evidence suffices, without inflating the error "
                     "rate, what do you need?",
                 reveal="An e-process: a test martingale, or something bounded by one. The open problems are power, "
                        "composite nulls, and getting regulators to accept them.")
        self.map_()
        self.op_power()
        self.op_asymptotic()
        self.op_design()
        self.op_regulation()
        self.op_delays()
        self.problems()
        self.answer()
        self.checkpoint([("Thompson sampling plays an arm with probability?", "its posterior probability of being best"),
                         ("An adaptively sampled arm's sample mean?", "biased")],
                        narration="Checkpoint. Adaptive designs.",
                        answers_narration="Its posterior chance of being best. And biased.")

    def map_(self):
        hdr = [r"question", r"tool", r"guarantee"]
        body = [
            [r"stop when the evidence suffices", r"SPRT", r"calibrated actual errors; \ optimal $E_0N,E_1N$"],
            [r"a few planned looks", r"spending functions", r"known-variance Gaussian joint law, \ valid timing"],
            [r"look at any time", r"test martingales, \ Ville", r"size $\le \alpha$, \ any stopping rule"],
            [r"an interval at any time", r"confidence sequences", r"coverage at all $t$ at once"],
            [r"many experiments", r"e-BH", r"FDR $\le \alpha$, \ any dependence"],
            [r"adaptive designs", r"weighted AIPW, \ IPW martingales", r"asymptotic, \ or anytime-valid"],
        ]
        cols = [GREY_B, SPRTC, SPRTC, WEALTHC, CSC, WEALTHC, BANDITC]
        tab = table_rows([hdr] + body, font_size=28, col_buff=0.8, row_buff=0.3, colors=cols).move_to([0, 0.1, 0])
        if tab.width > 12.6:
            tab.width = 12.6
        heading = label('Choosing a sequential inference guarantee', font_size=36).move_to([0, 3.3, 0])
        if heading.width > 12.5:
            heading.width = 12.5
        self.add(heading)
        with self.voiceover(
            (
            "<bookmark mark='a'/> The part in one table. <bookmark mark='b'/> To stop when the evidence suffices, "
            'the SPRT, with calibrated actual errors and optimal expected sample size at its two simple hypotheses. '
            'For a few planned looks, spending functions, exact in the known-variance Gaussian model with valid '
            "timing. To look at any time, test martingales and Ville's inequality, whatever the stopping rule. For "
            'an interval at any time, confidence sequences, covering at all times at once. For many experiments, '
            'e-BH, under any dependence. And for adaptive designs, weighted AIPW asymptotically, or '
            'inverse-propensity martingales at any time.'
        )
        ) as vo:
            self.play(FadeIn(tab[0]))
            vo.wait_until("a")
            vo.wait_until("b")
            self.play(LaggedStart(*[FadeIn(r, shift=RIGHT * 0.15) for r in tab[1:]], lag_ratio=0.6), run_time=16.0)
        self.wait(1.0)
        self.clear_scene()

    def op_power(self):
        heading = label('A specified efficiency question', font_size=30, color=WEALTHC).move_to([0, 3.35, 0])
        if heading.width > 12.5:
            heading.width = 12.5
        self.add(heading)
        board_section(self, [
            ("cloud magnifier", r"power against broad, \ composite nulls"),
            ("seal shield_check", r"simple nulls: \ optimal growth is known"),
            ("swap ?", r"symmetry alone does not settle it"),
            ("ruler ? trophy", r"how close do practical tests come to the best?"),
        ], narration=(
            "<bookmark mark='a'/> A research direction is efficiency for broad composite and nonparametric nulls. "
            "<bookmark mark='b'/> Simple-null likelihood ratios and some invariant problems have log-growth "
            'optimality results, with their stated alternatives and filtrations. A group symmetry alone is not a '
            "universal solution. <bookmark mark='c'/> Valid processes for symmetry and independence are available, "
            'as are several efficiency results. What remains problem dependent is how closely practical '
            "constructions approach a specified optimality benchmark. <bookmark mark='d'/> A useful project should "
            'identify its model, alternatives and loss, then establish a precise gap. It should not claim that the '
            'entire efficiency theory is missing.'))

    def op_asymptotic(self):
        heading = label('Finite-sample accuracy of asymptotic inference', font_size=30, color=WEALTHC).move_to([0, 3.35, 0])
        if heading.width > 12.5:
            heading.width = 12.5
        self.add(heading)
        board_section(self, [
            (r"$\infty$ > hourglass", r"how good are large-sample sequences early on?"),
            ("seal book", r"the definitions and the constructions exist"),
            ("gauge_face ?", r"their accuracy at a real sample size does not"),
            ("steps magnifier", r"measure the rate in one stated model"),
        ], narration=(
            "<bookmark mark='a'/> Another direction is understanding finite-sample reliability of asymptotic "
            "anytime-valid inference. <bookmark mark='b'/> Waudby-Smith and colleagues give formal definitions and "
            'constructions of asymptotic confidence sequences using time-uniform approximation. Exact sequences can '
            "also rely on parametric or conditional-moment assumptions, not only boundedness. <bookmark mark='c'/> "
            'Existing theory does not by itself quantify the accuracy for every realistic sample size, dependence '
            "pattern or estimated nuisance parameter. <bookmark mark='d'/> A concrete open project can study "
            'approximation rates or diagnostics in a specified model. Definitions and an entire process asymptotic '
            'theory are not simply absent.'))

    def op_design(self):
        heading = label('A stated mixture of design objectives', font_size=30, color=WEALTHC).move_to([0, 3.35, 0])
        if heading.width > 12.5:
            heading.width = 12.5
        self.add(heading)
        board_section(self, [
            ("target*3", r"one design, \ several goals"),
            ("heart two_paths intervals", r"welfare, \ choice, \ inference"),
            ("scales", r"proved: \ not all at their best at once"),
            ("puzzle ?", r"a practical design for a stated mix"),
        ], narration=(
            "<bookmark mark='a'/> Problem three: designs that serve several goals. <bookmark mark='b'/> Thompson "
            'sampling serves welfare, exploration sampling serves the final choice, balanced designs serve '
            "inference. <bookmark mark='c'/> Some results characterize the trade-off between regret and estimation "
            "error, showing that one cannot have both at their best. <bookmark mark='d'/> But designs that are "
            'near-optimal for a stated mixture of goals, with valid inference built in, and practical for real '
            'platforms, are open.'))

    def op_regulation(self):
        heading = label('Reporting and regulatory standards', font_size=30, color=WEALTHC).move_to([0, 3.35, 0])
        if heading.width > 12.5:
            heading.width = 12.5
        self.add(heading)
        board_section(self, [
            ("book > capitol", r"from theory to regulation"),
            ("calendar seal", r"group-sequential plans are filed in advance"),
            ("ruler ? trojan", r"estimates after stopping, \ power, \ gaming"),
            ("clipboard ?", r"standards for reporting $e$-values"),
        ], narration=(
            "<bookmark mark='a'/> Problem four: from theory to regulation. <bookmark mark='b'/> Regulators accept "
            'group-sequential designs because their properties are known and their plans are filed in advance. '
            "<bookmark mark='c'/> E-processes give stronger guarantees under weaker plans, but the questions a "
            'regulator asks, about estimation after stopping, about power, about how a sponsor might game the bets, '
            "have only partial answers. <bookmark mark='d'/> Estimation after an anytime-valid stop, and standards "
            'for reporting e-values, are open and practical.'))

    def op_delays(self):
        heading = label('Delays, interference and changing targets', font_size=30, color=WEALTHC).move_to([0, 3.35, 0])
        if heading.width > 12.5:
            heading.width = 12.5
        self.add(heading)
        board_section(self, [
            ("clock hubs swap", r"delays, \ interference, \ drift"),
            ("parcel hourglass", r"a sale can arrive long after the ad"),
            ("repeat clipboard", r"rebuild what is known, \ and when"),
            ("browser shield_check ?", r"one guarantee for one stated mix"),
        ], narration=(
            "<bookmark mark='a'/> Practical extensions include delayed outcomes, interference and changing "
            "populations. <bookmark mark='b'/> A delayed conversion may arrive after the next assignment; "
            "interference changes the response model; drift can change the estimand. <bookmark mark='c'/> These "
            'require revisiting the filtration and conditional means. Delay alone need not invalidate a martingale '
            'if only revealed information is used, and existing methods address several such settings. <bookmark '
            "mark='d'/> The research challenge is a useful guarantee for a specified combination of these features, "
            'rather than a claim that anytime-valid inference for real platforms is wholly undeveloped.'))

    def problems(self):
        board_section(self, [
            ("book ?", r"five open problems", S.ACCENT),
            ("trophy ?", r"how good can an e-process be?"),
            ("bell ? ruler", r"when is ``approximately'' good enough?"),
            ("heart trophy intervals", r"one design for all three goals"),
            ("gavel clipboard", r"what should a regulator accept?"),
            ("clock map_dots reject", r"delays, spillovers and drift"),
        ], narration=("<bookmark mark='a'/> Five open problems. <bookmark mark='b'/> An efficiency theory for e-processes "
            "under composite and nonparametric nulls. <bookmark mark='c'/> Finite-sample accuracy of asymptotic "
            "anytime-validity. <bookmark mark='d'/> Adaptive designs that serve welfare, choice and inference "
            "together. <bookmark mark='e'/> Standards that let regulators accept anytime-valid trials. <bookmark "
            "mark='f'/> And inference for platforms with delays, interference and drift."))
