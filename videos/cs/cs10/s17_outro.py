from __future__ import annotations

import numpy as np

from explainer import narration_credit
from explainer.cs import *  # noqa: F403
from explainer.endscreen import end_screen
from explainer import storyboard as B
from videos.cs.cs10.common import (BG, CODE, CORE_COLORS, COST, CTRL, DATA, FUNC, HEAD, NO, PART, STATE_COLOR, YES,
                                   box, load, wire_diagram)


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
        eq = MathTex(r"P = \alpha C V^2 f", font_size=44, color=NO)
        mesi = VGroup(*[VGroup(Circle(radius=0.4, stroke_color=STATE_COLOR[s], fill_color=STATE_COLOR[s],
                                      fill_opacity=0.2), Text(s, font="DejaVu Sans Mono", font_size=26,
                                                              color=STATE_COLOR[s])) for s in "MESI"])
        for m in mesi:
            m[1].move_to(m[0])
        mesi.arrange_in_grid(2, 2, buff=0.5)
        fs = load("falseshare")["rows"]
        ax = Axes(x_range=[0.5, 4.5, 1], y_range=[0, 1.1 * max(r["same"] for r in fs), 10], x_length=3.0, y_length=2.0, tips=False,
                  axis_config={"color": GREY_D})
        fsg = VGroup(ax, VMobject(color=NO, stroke_width=3).set_points_as_corners(
            [ax.c2p(r["threads"], r["same"]) for r in fs]), VMobject(color=YES, stroke_width=3).set_points_as_corners(
            [ax.c2p(r["threads"], r["padded"]) for r in fs]))
        brent = MathTex(r"T_p \le \frac{T_1}{p} + T_\infty", font_size=44, color=HEAD)
        sn = load("sortnet")["bitonic8"]
        net = wire_diagram(8, [[tuple(c) for c in l] for l in sn["layers"]], dy=0.3, dx=0.2, gap=0.15)
        led = ledger_table(load("split")["ledger"], font_size=18, row_h=0.4, label_width=1.8, bar_width=3.0)
        head = label(rf"Part {PART}: \ Parallel Machines", font_size=38).to_edge(UP, buff=0.3)
        with self.voiceover(
            (
            
            "That's parallel machines. The clock stopped because the voltage did, so chips got more cores. "
            "Private caches need a protocol, or their copies drift apart. Two counters in one cache line can slow "
            "each other down without ever meeting. Cores can see each other's writes late, and adding one safely "
            "takes a special instruction. Work and span tell you how much sharing can help. Running totals can be "
            "shared out, and a sorting network can be checked with zeros and ones. And four cores made our Job "
            "faster, partly by sharing it and partly by shortening its tables."
        )
        ) as vo:
            self.play(FadeIn(head), run_time=0.4)
            B.mosaic(self, [
                (eq, r"the power wall", NO),
                (mesi, r"MESI coherence", DATA),
                (fsg, r"false sharing, \ measured", CTRL),
                (brent, r"Brent's theorem", HEAD),
                (net, r"sorting networks", YES),
                (led, r"the Job: \ ledger row 4", COST),
            ], cols=3, vo=vo, marks=["The clock stopped", "Private caches", "Two counters", "Work and span", "a sorting network", "four cores"])
        self.wait(0.5)
        self.clear_scene()
        self.checkpoint(
            [(r"Amdahl or Gustafson: which assumes a fixed problem?", r"Amdahl"),
             (r"Why does the 0--1 principle make checking networks easy?", r"Zeros and ones suffice: $2^n$ inputs, not $n!$")],
            narration="Last checkpoint. Which law assumes the problem stays the same size? And why is checking a sorting "
                      "network easy?",
            answers_narration="Amdahl's. And by the zero-one principle, two to the n inputs of zeros and ones are enough.")

    def payoffs(self):
        card = payoff_card([
            (r"locks, \ lock-free structures, \ the memory model in depth", [33]),
            (r"the Job's algorithm: \ sort, \ then count; \ a hash table", [16, 17]),
            (r"a SIMD tokenizer and a Swiss table: \ ledger row 10", [24]),
            (r"threads and the scheduler inside an operating system", [31]),
            (r"agreement between machines that can fail", [38, 59]),
            (r"MapReduce, \ shuffles, \ clusters", [39, 46]),
            (r"accelerators: \ the end of general-purpose speedups", [60]),
        ], font_size=25)
        with self.voiceover(
            "This comes back. Locks, and the clever structures that manage without them, get a film of their own. "
            "So does the operating system, which decides whose turn it is on each core. When the machines are in "
            "different buildings, and some of them crash, agreeing gets much harder. Merging word by word grows "
            "into the method that big data centres use to count the whole web. And the fix the Job really needs, "
            "a better algorithm, is close now."
        ):
            self.play(FadeIn(card.head), LaggedStart(*[FadeIn(r, shift=RIGHT * 0.15) for r in card.rows],
                                                     lag_ratio=0.3), run_time=3.0)
        self.wait(0.5)
        self.clear_scene()

    def practice(self):
        card = practice_card([
            (r"servers", r"a thread pool per core, \ per-core counters, \ no shared hot lines"),
            (r"libraries", r"OpenMP, \ Intel TBB, \ Rust's Rayon, \ Java's fork/join: \ work stealing inside"),
            (r"SIMD", r"intrinsics, \ \texttt{std::simd}, \ and compilers' auto-vectorization reports"),
            (r"GPUs", r"CUDA and its kernels: \ coalesced loads, \ no divergence, \ scans everywhere"),
            (r"HPC", r"MPI collectives, \ weak scaling, \ and the bisection of the network"),
            (r"debugging", r"ThreadSanitizer for races, \ \texttt{perf c2c} for false sharing"),
        ])
        with self.voiceover(
            (
            
            "In practice, servers give each thread its own counters, and keep them out of each other's cache "
            "lines. Most languages have a library that shares out tasks for you, often by stealing. Compilers "
            "will tell you which loops they turned into vector code, and which they couldn't. On a GPU, people "
            "arrange their data so that neighbouring threads read neighbouring places and take the same branch. "
            "And when something goes wrong, there are tools. ThreadSanitizer finds many races. Another, called "
            "perf c2c, points at the cache lines that cores are fighting over. Neither can promise that your "
            "program is right."
        )
        ):
            self.play(FadeIn(card.head), LaggedStart(*[FadeIn(r, shift=RIGHT * 0.15) for r in card.rows],
                                                     lag_ratio=0.35), run_time=3.0)
        self.wait(0.3)
        self.clear_scene()

    def problems(self):
        ps = problem_set([
            r"Under Dennard scaling by $\kappa$, \ how does power per area change if the voltage stays fixed while the "
            r"clock still rises by $\kappa$? \ And if the clock stays fixed too?",
            r"Four MESI caches, \ all Invalid. \ Core 0 reads, \ core 1 writes, \ core 0 reads, \ core 1 writes. \ "
            r"Give every state after each step, \ and count the invalidations.",
            r"Under TSO, \ put a fence in thread 0 of the store-buffering test only. \ Can both threads still read 0? "
            r"\ Why?",
            r"Show that the Hillis--Steele scan does $n \log_2 n - n + 1$ additions, \ and Blelloch's $2(n - 1)$.",
            r"\textit{Build.} \ Cut the Job's text into 64 pieces, \ each counted in its own table, \ and let 4 cores "
            r"take them as they come free: \ how close to perfect balance, \ and what does the merge cost now?",
            r"$\bigstar$ \textit{Research.} \ Our work-stealing runs stay within $T_1/p + 1.6\,T_\infty$. \ What is "
            r"the tight constant for randomized stealing on balanced fork-join trees, \ and what does choosing "
            r"victims by locality change?",
        ], font_size=22)
        with self.voiceover(
            "The notes have six exercises, with help where you need it. In the fifth, you cut the "
            "Job into sixty-four small pieces instead of four big ones. Do the threads finish closer "
            "together? And how much extra dictionary work do you pay for it? The last one is a small "
            "research project: what does a scheduler itself cost?"
        ):
            self.play(FadeIn(ps.head), LaggedStart(*[FadeIn(r) for r in ps.rows], lag_ratio=0.3), run_time=3.0)
        self.wait(6.0)
        self.clear_scene()

    def next_time(self):
        nxt = label(r"Next: \ Part 11, \ The Running Program", font_size=42).to_edge(UP, buff=0.6)
        layers = VGroup(*[box(5.2, 0.62, rf"\text{{{t}}}", c, 22) for t, c in (
            ("source code", YES), ("compiler", DATA), ("assembler", CTRL), ("linker", FUNC), ("loader", HEAD),
            ("a running process", NO))]).arrange(DOWN, buff=0.12).move_to(DOWN * 0.2)
        q = label(r"Act III: \ speaking to the machine", font_size=30, color=HEAD).to_edge(DOWN, buff=0.5)
        with self.voiceover(
            "That ends Act Two. Next comes Act Three, Speaking to the Machine, and Part 11 follows one program from "
            "source code to a running process: how its data becomes bytes, its calls a stack, and its names "
            "addresses; how the linker and loader bring it to life; and how one unchecked copy can make it do "
            "something its author never wrote."
        ):
            self.play(FadeIn(nxt), LaggedStart(*[FadeIn(l) for l in layers], lag_ratio=0.25))
            self.play(FadeIn(q))
        self.wait(0.5)
        self.clear_scene()

    def references(self):
        card = reference_card(
            [r"Hennessy and Patterson, \textit{Computer Architecture: A Quantitative Approach}, 6th ed., ch. 4, 5",
             r"Sorin, Hill and Wood, \textit{A Primer on Memory Consistency and Cache Coherence}, 2nd ed. (2020)",
             r"Herlihy, Shavit, Luchangco and Spear, \textit{The Art of Multiprocessor Programming}, 2nd ed. (2020)",
             r"Leighton, \textit{Introduction to Parallel Algorithms and Architectures} (1992)",
             r"Knuth, \textit{The Art of Computer Programming}, vol. 3, \S 5.3.4"],
            [r"Dennard et al., ``Design of ion-implanted MOSFETs with very small physical dimensions'' (1974)",
             r"Amdahl (1967); \ Gustafson, ``Reevaluating Amdahl's law'' (1988)",
             r"Lamport, ``How to make a multiprocessor computer that correctly executes multiprocess programs'' (1979)",
             r"Papamarcos and Patel, ``A low-overhead coherence solution for multiprocessors'' (1984)",
             r"Brent, ``The parallel evaluation of general arithmetic expressions'' (1974)",
             r"Batcher, ``Sorting networks and their applications'' (1968)",
             r"Ehlers and M\"uller, ``New bounds on optimal sorting networks'' (2015), arXiv:1501.06946",
             r"Blelloch, ``Prefix sums and their applications'' (1990); \ Valiant, ``A bridging model'' (1990)",
             r"Herlihy, ``Wait-free synchronization'' (1991)",
             r"Blumofe and Leiserson, ``Scheduling multithreaded computations by work stealing'' (1999)",
             r"Esmaeilzadeh et al., ``Dark silicon and the end of multicore scaling'' (2011)",
             r"Batty et al., ``Mathematizing C++ concurrency'' (2011); \ Kang et al., ``A promising semantics'' (2017)",
             r"Stern et al., ``How to avoid OOTA without really trying'' (2025), WG21 P3692R3 (proposal)",
             r"Landauer, ``Irreversibility and heat generation in the computing process'' (1961)",
             r"Rupp, \textit{Microprocessor Trend Data} (CC BY 4.0)"])
        credit = note(rf"narration: \ {narration_credit()}", font_size=18).to_edge(DOWN, buff=0.15)
        with self.voiceover("The books and papers this part follows are on screen and in the notes. Thank you for "
                            "watching."):
            self.play(FadeIn(card), FadeIn(credit))
        self.wait(4.0)
        self.clear_scene()
