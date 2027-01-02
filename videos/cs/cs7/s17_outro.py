from __future__ import annotations

import numpy as np

from explainer import narration_credit
from explainer.cs import *  # noqa: F403
from explainer.endscreen import end_screen
from explainer import storyboard as B
from videos.cs.cs7.common import (chapter, BG, CLOCK, CODE, COST, CTRL, DATA, FUNC, HEAD, HIST, INF, NO, PART, STAGE_COLOR,
                                  STAGES, YES, PipeChart, box, fmt, load, mono)


class Outro(WatchScene):
    def construct(self):
        self.recap()
        self.payoffs()
        self.practice()
        self.check()
        self.problems()
        self.next_time()
        self.references()
        end_screen(self)

    def recap(self):
        il = load("ironlaw")
        law = MathTex(r"T = N \times \text{CPI} \times t_{\text{clk}}", font_size=40, color=HEAD)
        st = load("stages")["stages"]
        bars = VGroup(*[Rectangle(width=0.5, height=1.8 * st[s]["ps"] / 1130, stroke_width=0,
                                  fill_color=STAGE_COLOR[s], fill_opacity=0.8) for s in STAGES]).arrange(
            RIGHT, buff=0.12, aligned_edge=DOWN)
        bars.add(*[label(s, font_size=16, color=GREY_B).next_to(b, DOWN, buff=0.08) for s, b in zip(STAGES, bars)])
        pc = PipeChart(load("charts")["loaduse"], cycles=10, cw=0.3, ch=0.3, font_size=9, label_size=11,
                       label_width=1.6, max_rows=6)
        pc_all = VGroup(pc.heads, *pc.rows.values(), *pc.columns.values())
        fsm = VGroup(*[Circle(radius=0.3, color=c, stroke_width=3) for c in (NO, NO, YES, YES)]).arrange(RIGHT,
                                                                                                    buff=0.35)
        fsm.add(*[MathTex(t, font_size=22, color=GREY_A).move_to(c) for t, c in zip(("00", "01", "10", "11"), fsm)])
        fsm.add(*[Arrow(fsm[k].get_right(), fsm[k + 1].get_left(), buff=0.03, stroke_width=2, color=GREY_B,
                        max_tip_length_to_length_ratio=0.3) for k in range(3)])
        w = load("perceptron")["the Job, chapter 1"]["weights"]
        perc = VGroup(*[Rectangle(width=0.16, height=0.03 + 1.5 * abs(x) / 40, stroke_width=0,
                                  fill_color=YES if x > 0 else NO, fill_opacity=0.85) for x in w]).arrange(
            RIGHT, buff=0.05, aligned_edge=DOWN)
        job = load("job")
        led = ledger_table(job["ledger"], font_size=18, row_h=0.4, label_width=1.8, bar_width=3.0)
        head = label(rf"Part {PART}: \ Pipelines", font_size=38).to_edge(UP, buff=0.3)
        with self.voiceover(
            
            
            "We visualized the hazards that hold it up, and the shortcuts that get it moving again. We measured "
            "ways to guess a branch, from two-bit counters to our own TAGE and perceptron implementations. Short "
            "Job passages ran cycle by cycle, and from them we project the whole library: nearly twice as fast as "
            "before, on the same program. Multiple instructions are now on the move at once. But they still "
            "finish one at a time, and in order."
        ) as vo:
            self.play(FadeIn(head), run_time=0.4)
            B.mosaic(self, [
                (pc_all, r"hazards, \ stalls, \ forwarding", FUNC),
                (fsm, r"two-bit counters", CTRL),
                (perc, r"a perceptron, \ predicting", YES),
                (led, r"the Job: \ ledger row 1", COST),
                (law, rf"the iron law: \ {il['speedup']:.2f}$\times$", HEAD),
                (bars, r"five stages, \ one clock", DATA),
            ], cols=3, vo=vo, marks=["We visualized", "We measured", "perceptron implementations", "Short Job", "nearly twice", "Multiple instructions"])
        self.wait(0.5)
        self.clear_scene()

    def payoffs(self):
        card = payoff_card([
            ('overlapping instructions, one-wide in-order retirement: the next limit', [8]),
            (r"the 1000 ps memory stages \ $\to$ \ caches", [9]),
            (r"the power wall \ $\to$ \ multicore and SIMD", [10]),
            (r"the load-use bubble \ $\to$ \ instruction scheduling", [13]),
            (r"speculation, \ and the traces it leaves: \ Spectre", [8, 55]),
            (r"Amdahl's law, \ for parallel programs and for whole systems", [10, 39, 48]),
        ], font_size=26)
        with self.voiceover(
            
            
            "All of this comes back. Part 8 lets instructions overtake each other. Those slow memories get their "
            "own film in Part 9. The power wall is why your phone has several cores, and that's Part 10. And "
            "guessing ahead leaves footprints that a thief can read."
        ):
            self.play(FadeIn(card.head), LaggedStart(*[FadeIn(r, shift=RIGHT * 0.15) for r in card.rows],
                                                     lag_ratio=0.3), run_time=3.0)
        self.wait(0.5)
        self.clear_scene()

    def practice(self):
        card = practice_card([
            (r"\texttt{perf stat}", r"cycles, \ instructions, \ IPC, \ branch-misses: \ the iron law, \ measured on "
                                    r"your own program"),
            (r"profilers", r"\texttt{perf record}, \ VTune, \ Instruments: \ find the $p$ of Amdahl's law first"),
            ('hot-loop choices', r"\texttt{cmov}, \ \texttt{csel}; \ \texttt{\_\_builtin\_expect}; \ sorting or "
                                  r"partitioning data before a hot loop"),
            (r"microarchitecture docs", r"Agner Fog's tables, \ uops.info, \ vendor optimization manuals: \ "
                                        r"pipeline depths and penalties"),
            (r"processor design", r"open RISC-V cores \ (Rocket, \ BOOM, \ CVA6) \ and their branch predictors, \ "
                                  r"readable on GitHub"),
        ])
        with self.voiceover(
            
            
            
            "In practice, measure first. On Linux, a tool called perf will count the cycles, the instructions and "
            "the wrong guesses of your own program, if the machine allows it. Another kind of tool, a profiler, "
            "shows where the time goes. Then you can sort the data or remove a branch, and measure again, because "
            "sometimes that makes it worse."
        ):
            self.play(FadeIn(card.head), LaggedStart(*[FadeIn(r, shift=RIGHT * 0.15) for r in card.rows],
                                                     lag_ratio=0.35), run_time=3.0)
        self.wait(0.3)
        self.clear_scene()

    def check(self):
        h = load("sorted")["host"]
        self.checkpoint(
            [(r"Why is the shuffled loop slower?", r"Its branch is a coin flip: every wrong guess flushes the pipe"),
             (r"A machine runs more MIPS. \\ Is it faster?", r"Not necessarily: only time per program counts"),
             (r"Why did the deep pipelines of 2004 lose?", r"Each wrong guess cost more than the clock saved")],
            narration=f"Last checkpoint. Why was the shuffled loop {h['ratio']:.0f} times slower? Does more MIPS mean "
                      "faster? And why did the deep pipelines of 2004 lose?",
            answers_narration="The branch was a coin flip, and every wrong guess flushes the pipe. No: only time per "
                              "program counts. And each wrong guess cost more than the clock saved.", seconds=5.0)

    def problems(self):
        ps = problem_set([
            r"Draw the pipeline chart for \ \texttt{lw t0, 0(a0)}; \ \texttt{add t1, t0, t0}; \ "
            r"\texttt{sw t1, 4(a0)} \ with forwarding. \ Where is the bubble, \ and which paths carry values?",
            r"20\% of instructions are branches, \ 60\% of them taken. \ Predict-not-taken costs 2 cycles per taken "
            r"branch; \ a predictor that is 95\% right costs 2 per mistake. \ What CPI does each give?",
            r"Minimize $T(k) = (t/k + o)\,(1 + b\,(k - 1))$ \ to show $k^* = \sqrt{t(1-b)/(b\,o)}$. \ With "
            r"$t = 2560$ ps \ and $o = 70$ ps, \ what is $k^*$ for $b = 0.01$ \ and for $b = 0.1$?",
            r"80\% of a program can run in parallel. \ What speedup do 4, \ 16 and infinitely many processors give? "
            r"\ What if the problem grows so the serial time stays fixed \ (Gustafson)?",
            '\\textit{Build.} Schedule the Job scan loop to hide a load-use bubble. \\\\ First prove any hoisted load is safe in this layout; \\\\ then measure cycles, CPI and output on chapter 1.',
            '$\\bigstar$ \\textit{Research.} Design a predictor with at most 64 KiB of total state. \\\\ Fix train/tune/heldout chapters; exclude future test labels. \\\\ Report heldout accuracy, full bit accounting and remaining errors.',
        ], font_size=22)
        with self.voiceover(
            
            "There are six problems in the notes. In the fifth, you rearrange the Job's loop to hide a bubble, "
            "and prove that your change is safe. The sixth, with the star, is research: design the best predictor "
            "you can in sixty-four kibibytes. Choose which chapters to learn from, keep the others hidden until "
            "the end, and report how it does on those."
        ):
            self.play(FadeIn(ps.head), LaggedStart(*[FadeIn(r) for r in ps.rows], lag_ratio=0.3), run_time=3.0)
        self.wait(6.0)
        self.clear_scene()

    def next_time(self):
        nxt = label(r"Next: \ Part 8, \ Out of Order", font_size=42).to_edge(UP, buff=0.6)
        order = VGroup(*[box(1.9, 0.7, t, c, 22) for t, c in ((r"\texttt{lw a0}", DATA), (r"\texttt{add a1, a0}", INF),
                                                              (r"\texttt{addi t0}", YES), (r"\texttt{xor t1}", YES))])
        order.arrange(RIGHT, buff=0.25).move_to(UP * 0.4)
        slots = [m.get_center() for m in order]
        q = label(r"if one instruction waits, \ why should the ones after it?", font_size=30, color=HEAD).to_edge(
            DOWN, buff=0.8)
        with self.voiceover(
            
            "Next time: why should everybody wait, just because one instruction is stuck? In our pipeline, if the "
            "one in front has to wait, all the others wait behind it. But some of them may be ready to go. Part 8 "
            "lets them overtake, and then makes it look as if nobody ever did. Modern processors juggle hundreds "
            "of instructions like that. And in 2018 we learned that some of what they do in secret can be "
            "overheard."
        ):
            self.play(FadeIn(nxt), LaggedStart(*[FadeIn(s, shift=RIGHT * 0.2) for s in order], lag_ratio=0.2))
            self.play(order[2].animate(path_arc=-PI / 2).move_to(slots[0]),
                      order[3].animate(path_arc=-PI / 2).move_to(slots[1]),
                      order[0].animate.move_to(slots[2]).set_opacity(0.45),
                      order[1].animate.move_to(slots[3]).set_opacity(0.45), run_time=1.5)
            self.play(FadeIn(q))
        self.wait(0.5)
        self.clear_scene()

    def references(self):
        card = reference_card(
            [r"Hennessy and Patterson, \textit{Computer Architecture: A Quantitative Approach}, 6th ed., ch. 1, 3, App. C",
             r"Patterson and Hennessy, \textit{Computer Organization and Design, RISC-V Edition}, ch. 1 and 4",
             r"Shen and Lipasti, \textit{Modern Processor Design}, ch. 2 and 9",
             r"Harris and Harris, \textit{Digital Design and Computer Architecture}, ch. 7",
             r"Fog, \textit{The microarchitecture of Intel, AMD and VIA CPUs} (updated yearly)"],
            [r"Amdahl, ``Validity of the single processor approach'', AFIPS (1967)",
             r"Smith, ``A study of branch prediction strategies'', ISCA (1981)",
             r"Yeh and Patt, ``Two-level adaptive training branch prediction'', MICRO (1991)",
             r"McFarling, ``Combining branch predictors'', DEC WRL TN-36 (1993)",
             r"Jim\'enez and Lin, ``Dynamic branch prediction with perceptrons'', HPCA (2001)",
             r"Seznec and Michaud, ``A case for (partially) tagged geometric history length branch prediction'' (2006)",
             r"Chen, Coffey and Mudge, ``Analysis of branch prediction via data compression'', ASPLOS (1996)",
             r"Zangeneh, Pruett, Lym and Patt, ``BranchNet'', MICRO (2020)"])
        credit = note(rf"narration: \ {narration_credit()}", font_size=18).to_edge(DOWN, buff=0.15)
        with self.voiceover("The books and papers this part follows are on screen and in the notes. Thank you for "
                            "watching."):
            self.play(FadeIn(card), FadeIn(credit))
        self.wait(4.0)
        self.clear_scene()
