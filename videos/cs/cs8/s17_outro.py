from __future__ import annotations

import numpy as np

from explainer import narration_credit
from explainer.cs import *  # noqa: F403
from explainer.endscreen import end_screen
from explainer import storyboard as B
from videos.cs.cs8.common import (BG, CODE, COST, CTRL, DATA, FUNC, HEAD, HIST, INF, NO, PART, YES, RobRing, box,
                                  dag_figure, fmt, load, mono)


class Outro(WatchScene):
    def construct(self):
        self.recap()
        self.payoffs()
        self.practice()
        self.problems()
        self.next_time()
        self.references()
        end_screen(self)

    def recap(self):
        df = load("dataflow")
        g = dag_figure(df, dx=1.0, dy=0.5, font_size=12)
        dag = VGroup(g.edge_group, g.node_group, g.critical)
        rat = VGroup(*[VGroup(Text(a, font="DejaVu Sans Mono", font_size=20, color=CODE),
                              Text(p, font="DejaVu Sans Mono", font_size=20, color=HEAD)).arrange(RIGHT, buff=0.3)
                       for a, p in (("a0", "p22"), ("a1", "p24"), ("a2", "p23"))]).arrange(DOWN, buff=0.12)
        ring = RobRing(16, inner=0.7, outer=1.1)
        for i in range(10):
            ring.slots[i].set_fill([CTRL, FUNC, DATA][i % 3], opacity=0.8)
        L = load("limits")
        ax = Axes(x_range=[0, 6, 1], y_range=[0, 32, 8], x_length=3.0, y_length=2.0, tips=False,
                  axis_config={"color": GREY_D})
        curve = VGroup(ax, VMobject(color=NO, stroke_width=3).set_points_as_corners(
            [ax.c2p(k, v) for k, v in enumerate(L["curves"]["inf"])]),
                       VMobject(color=YES, stroke_width=3).set_points_as_corners(
            [ax.c2p(k, v) for k, v in enumerate(L["perfect_branches"]["2048"])]))
        r = load("spectre")["rounds"][0]
        k80 = int(np.argmin(r))
        probe = VGroup(VMobject(color=NO, stroke_width=3).set_points_as_corners(
            [[k * 0.012, v * 0.025, 0] for k, v in enumerate(r)]), Dot([k80 * 0.012, r[k80] * 0.025, 0], radius=0.07,
                                                                         color=YES))
        job = load("job")
        led = ledger_table(job["ledger"], font_size=18, row_h=0.4, label_width=1.8, bar_width=3.0)
        head = label(rf"Part {PART}: \ Out of Order", font_size=38).to_edge(UP, buff=0.3)
        with self.voiceover(
            
            "So, this is how a processor jumps the queue. The longest chain sets the limit. Renaming gets rid of "
            "the waits that were only about names. The reorder buffer lets the work finish in any order, and "
            "count in the right one. Then came the wall: if you have to guess the branches, most of that "
            "wonderful parallelism is gone. Spectre showed that a guess can be taken back, and still leave a "
            "trace. We rebuilt the attack in our own machine, and stopped it in two ways. And the Job is about "
            "two and a half times faster than on the pipeline, by our estimate."
        ) as vo:
            self.play(FadeIn(head), run_time=0.4)
            B.mosaic(self, [
                (dag, r"the dataflow limit", HEAD),
                (rat, r"renaming", CTRL),
                (ring, r"the reorder buffer", DATA),
                (curve, r"the ILP wall: \ branches", NO),
                (probe, r"Spectre, \ on our core", INF),
                (led, rf"the Job: \ ledger row 2", COST),
            ], cols=3, vo=vo, marks=["The longest chain", "Renaming gets", "The reorder buffer", "Then came the wall", "Spectre showed", "And the Job"])
        self.wait(0.5)
        self.clear_scene()
        self.checkpoint(
            [(r"What limits any schedule of a program?", r"The longest dependency chain, and the width"),
             (r"VLIW or out-of-order: who schedules?", r"The compiler, or the hardware at run time")],
            narration="Last checkpoint. What limits any schedule of a program? And who schedules in a VLIW machine, and in an "
                      "out-of-order one?",
            answers_narration="Its longest dependency chain, and the width of the machine. And the compiler schedules for VLIW; "
                              "the hardware schedules at run time out of order.")

    def payoffs(self):
        card = payoff_card([
            (r"a window big enough to hide a miss \ $\to$ \ caches", [9]),
            (r"the ILP wall, \ and power \ $\to$ \ many cores, \ vectors", [10]),
            (r"static scheduling, \ software pipelining", [13]),
            (r"the length test no predictor can learn \ $\to$ \ better algorithms", [16, 17]),
            (r"loads and stores in a different order \ $\to$ \ memory models", [33]),
            (r"Spectre, \ Meltdown, \ side channels", [31, 32, 55]),
            (r"specialized hardware, \ scheduled ahead of time", [60]),
        ], font_size=25)
        with self.voiceover(
            
            "You'll meet all of this again. Part 9 is about memory, and what it costs to wait for it. In Part 10 "
            "one core becomes many. When we build a compiler, it will do some of this planning itself. And when "
            "two threads share memory, the order of loads and stores becomes a real headache. Spectre comes back "
            "when we talk about attackers. And one thing stays the same: when somebody says that a trick makes "
            "things faster, ask on which program."
        ):
            self.play(FadeIn(card.head), LaggedStart(*[FadeIn(r, shift=RIGHT * 0.15) for r in card.rows],
                                                     lag_ratio=0.3), run_time=3.0)
        self.wait(0.5)
        self.clear_scene()

    def practice(self):
        card = practice_card([
            (r"CPU design teams", r"Apple, \ Arm, \ AMD, \ Intel, \ Qualcomm: \ predictors, \ schedulers and "
                                  r"windows, \ tuned on simulators like ours, \ at scale"),
            (r"performance tuning", r"\texttt{perf stat}: \ IPC, \ branch-misses, \ machine clears; \ "
                                    r"top-down analysis of where slots go"),
            (r"Spectre mitigations", r"\texttt{array\_index\_nospec}, \ retpolines, \ KPTI in kernels; \ site "
                                     r"isolation in browsers; \ SMT policy in clouds"),
            (r"open cores", r"BOOM and XiangShan: \ out-of-order RISC-V cores you can read and run"),
            (r"simulators", r"gem5, \ ChampSim: \ the tools architecture research uses"),
        ])
        with self.voiceover(
            
            "In practice, your own computer can tell you a lot. On Linux, perf shows how many instructions you "
            "finish per cycle, and where the rest of the time goes, if the machine allows it. The names of these "
            "counters mean slightly different things on different chips, so look them up. If you want to see a "
            "real design, BOOM is an out-of-order core you can read. And if you look after other people's "
            "secrets, know which Spectre fixes you're relying on, and what they don't cover."
        ):
            self.play(FadeIn(card.head), LaggedStart(*[FadeIn(r, shift=RIGHT * 0.15) for r in card.rows],
                                                     lag_ratio=0.35), run_time=3.0)
        self.wait(0.3)
        self.clear_scene()

    def problems(self):
        ps = problem_set([
            r"Draw the dataflow graph of \ \texttt{lw a0, 0(s0)}; \ \texttt{lw a1, 4(s0)}; \ \texttt{add a2, a0, a1}; \ "
            r"\texttt{mul a3, a2, a2}; \ \texttt{add a4, a0, a3} \ (load 2, \ mul 3, \ add 1). \ Find $N$, $A$ and $L$. Compare start-slot schedules with "
            r"$\max(\lceil N/W\rceil,L)\le T_W$; separately test Graham\textquotesingle s weighted-work bound.",
            r"Rename the textbook example of chapters 3 and 4 into physical registers \ \texttt{p10, p11, \dots}. \ "
            r"Which dependences survive?",
            r"A core mispredicts once every 40 instructions, \ has CPI 0.3 with perfect prediction \ and a 15-cycle "
            r"penalty in a defined accounting model. What is its CPI? Can this alone determine ROB occupancy?",
            r"For unsigned $x$ and a nonempty array of size $2^k$, compare the dependency mask with "
            r"\texttt{x \& (size - 1)}. Which indices reach memory, and how does each handle invalid requests?",
            r"\textit{Build.} \ Part 7's problem 5 hoisted one load to hide a bubble, \ saving 4.4\% on the pipeline. \ "
            r"Make the same change and run chapter 1 on our core. \ What does it save now, \ and why?",
            r"$\bigstar$ \textit{Research.} \ Our control-shadow rule blocks this decoder, costing 3.5\% on chapter 1. Does it block "
            r"every speculative leak through the cache in our model? \ Find a program where it costs over 30\%, \ "
            r"and a rule that blocks the same leaks for less.",
        ], font_size=22)
        with self.voiceover(
            
            "There are six problems in the notes. Draw a dependency graph, and find the best schedule. Rename a "
            "program by hand. Work out what a wrong guess costs. And in the fifth, move one load in the Job's "
            "loop, show that it's safe, and see what it saves now. The last one, with the star, is research. Our "
            "safety rule stopped one attack. Does it stop every leak through the cache? Try to break it. One "
            "attack that fails is not a proof."
        ):
            self.play(FadeIn(ps.head), LaggedStart(*[FadeIn(r) for r in ps.rows], lag_ratio=0.3), run_time=3.0)
        self.wait(6.0)
        self.clear_scene()

    def next_time(self):
        nxt = label(r"Next: \ Part 9, \ The Memory Hierarchy", font_size=42).to_edge(UP, buff=0.6)
        bars = VGroup(*[Rectangle(width=0.9, height=h, stroke_width=0, fill_color=c, fill_opacity=0.8)
                        for h, c in ((0.15, YES), (0.4, DATA), (1.1, CTRL), (3.2, NO))]).arrange(RIGHT, buff=0.5,
                                                                                               aligned_edge=DOWN)
        names = VGroup(*[label(t, font_size=20, color=GREY_A).next_to(b, DOWN, buff=0.12) for t, b in
                         zip((r"L1", r"L2", r"L3", r"DRAM"), bars)])
        fig = VGroup(bars, names).move_to(DOWN * 0.2)
        q = label("illustrative latency hierarchy; \\ core-cycle costs depend on the system", font_size=28,
                  color=HEAD).to_edge(DOWN, buff=0.7)
        with self.voiceover(
            
            "Next time: memory. Your processor can add two numbers in less than a billionth of a second, and then "
            "wait a hundred times as long for the next one. Why? We'll measure it on this very machine, and learn "
            "how to make a program wait far less."
        ):
            self.play(FadeIn(nxt), LaggedStart(*[GrowFromEdge(b, DOWN) for b in bars], lag_ratio=0.3), FadeIn(names))
            self.play(FadeIn(q))
        self.wait(0.5)
        self.clear_scene()

    def references(self):
        card = reference_card(
            [r"Hennessy and Patterson, \textit{Computer Architecture: A Quantitative Approach}, 6th ed., ch. 3",
             r"Shen and Lipasti, \textit{Modern Processor Design}, ch. 4 to 9",
             r"Thornton, \textit{Design of a Computer: The Control Data 6600} (1970)",
             r"Fog, \textit{The microarchitecture of Intel, AMD and VIA CPUs} (updated yearly)"],
            [r"Tomasulo, ``An efficient algorithm for exploiting multiple arithmetic units'', IBM J. R\&D (1967)",
             r"Smith and Pleszkun, ``Implementation of precise interrupts in pipelined processors'', ISCA (1985)",
             r"Wall, ``Limits of instruction-level parallelism'', ASPLOS (1991)",
             r"Patterson and Ditzel, ``The case for the reduced instruction set computer'' (1980)",
             r"Fisher, ``Trace scheduling'' (1981); \ Lam, ``Software pipelining'', PLDI (1988)",
             r"Tullsen, Eggers and Levy, ``Simultaneous multithreading'', ISCA (1995)",
             r"Chrysos and Emer, ``Memory dependence prediction using store sets'', ISCA (1998)",
             r"Kocher et al., ``Spectre attacks'', S\&P (2019); \ Lipp et al., ``Meltdown'', USENIX Security (2018)",
             r"Lipasti, Wilkerson and Shen, ``Value locality and load value prediction'', ASPLOS (1996)",
             r"Yu et al., ``Speculative taint tracking'', MICRO (2019); \ Guarnieri et al., ``Spectector'', S\&P (2020)",
             "Loughlin et al., ``Dolma: Securing speculation with the principle of transient non-observability'', USENIX Security (2021)",
             "Daniel et al., ``ProSpeCT: Provably secure speculation for the constant-time policy'', USENIX Security (2023)"])
        credit = note(rf"narration: \ {narration_credit()}", font_size=18).to_edge(DOWN, buff=0.15)
        with self.voiceover("The books and papers this part follows are on screen and in the notes. Thank you for "
                            "watching."):
            self.play(FadeIn(card), FadeIn(credit))
        self.wait(4.0)
        self.clear_scene()
