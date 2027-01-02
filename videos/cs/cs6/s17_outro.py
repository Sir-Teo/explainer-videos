from __future__ import annotations

import numpy as np

from explainer import narration_credit
from explainer.cs import *  # noqa: F403
from explainer.cs.pebble import isa as I
from explainer.endscreen import end_screen
from explainer import storyboard as B
from videos.cs.cs6.common import (BG, CODE, COST, CTRL, DATA, FUNC, HEAD, INF, NO, PART, YES, Datapath, box, fmt,
                                  load, sci, word_bits)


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
        isa = load("isa")
        ex = isa["examples"][0]
        wb = word_bits(ex["word"], ex["fields"], cell=0.2, font_size=12)
        dp = Datapath()
        ctl = load("control")
        grid = VGroup(*[Rectangle(width=0.1, height=0.06, stroke_width=0, fill_color=HEAD if b else GREY_D,
                                  fill_opacity=0.9 if b else 0.3).move_to([j * 0.11, -i * 0.07, 0])
                        for i, r in enumerate(ctl["rows"]) for j, b in enumerate(r["bits"])])
        prog = load("programs")["euclid"]
        ax = Axes(x_range=[0, 60, 20], y_range=[0, 1100, 500], x_length=3.0, y_length=2.0, tips=False,
                  axis_config={"color": GREY_D})
        a0 = [r["regs"][0] for r in prog["rows"]]
        st = VGroup(ax, VMobject(color=DATA, stroke_width=3).set_points_as_corners(
            [p for k, y in enumerate(a0) for p in (ax.c2p(k, y), ax.c2p(k + 1, y))]))
        job = load("job")
        led = ledger_table([{"part": 6, "label": r"Pebble", "seconds": job["ledger"][0]["seconds"]}], font_size=18,
                           row_h=0.4, label_width=1.6, bar_width=3.0)
        head = label(rf"Part {PART}: \ The Stored-Program Computer", font_size=38).to_edge(UP, buff=0.3)
        with self.voiceover(
            "What we built in this part. An instruction set, designed bit by bit. A single-cycle datapath, assembled "
            "from the circuits of Parts 3 to 5, and a control unit that is a truth table, built two ways. An "
            "assembler, the first programs, and devices at memory addresses. A gate-level machine that agrees with its "
            "emulator on every program we tried, runs Euclid and a Turing machine, and counts the words of a "
            "paragraph. And the first row of the ledger: a hundred and seven billion cycles for thirty novels."
        ) as vo:
            self.play(FadeIn(head), run_time=0.4)
            B.mosaic(self, [
                (wb, r"an instruction set, \ bit by bit", CODE),
                (dp, r"the single-cycle datapath", YES),
                (grid, r"control: \ a truth table", CTRL),
                (st, r"Euclid, \ gate by gate", DATA),
                (B.pic("tape"), "bounded simulation", FUNC),
                (led, r"the Job: \ ledger row 0", COST),
            ], cols=3, vo=vo, marks=["An instruction", "A single-cycle", "a control unit", "A gate-level", "a Turing", "And the first"])
        self.wait(0.5)
        self.clear_scene()
        self.checkpoint(
            [(r"How does Pebble print without I/O instructions?", r"Memory-mapped I/O: stores to a device's address"),
             (r"What must the hardware do when an interrupt arrives?", r"Finish the instruction, save the pc, jump to a handler")],
            narration="Last checkpoint. How does Pebble print? And what must the hardware do when an interrupt arrives?",
            answers_narration="By storing to a device's address. And it finishes the current instruction, saves the program "
                              "counter, and jumps to a handler.")

    def payoffs(self):
        card = payoff_card([
            (r"the single-cycle datapath and its critical path", [7, 8]),
            (r"loads, \ stores, \ and the memory behind them", [9]),
            (r"\texttt{jal}, \ \texttt{jalr} \ and the calling convention", [11]),
            (r"a compiler that targets Pebble", [13]),
            (r"interrupts, \ exceptions, \ the operating system", [31, 32]),
            (r"the Job's ledger", [7, 9, 10, 13, 16, 17]),
        ], font_size=26)
        with self.voiceover(
            
            "From here on, this machine gets faster. Part 7 cuts its long cycle into pieces, and Part 8 lets "
            "instructions overtake each other. In Part 13 we write a compiler for it, and in Part 31 it gets an "
            "operating system. And every time the Job speeds up, through better hardware or a better idea, we add "
            "a row to the ledger."
        ):
            self.play(FadeIn(card.head), LaggedStart(*[FadeIn(r, shift=RIGHT * 0.15) for r in card.rows],
                                                     lag_ratio=0.3), run_time=3.0)
        self.wait(0.5)
        self.clear_scene()

    def practice(self):
        card = practice_card([
            (r"instruction sets", r"RISC-V in microcontrollers and data centres; \ ARM in phones and laptops; \ x86 in "
                                  r"PCs and servers"),
            (r"emulators", r"QEMU runs one instruction set on another; \ console emulators are emulators like ours"),
            (r"simulators", r"gem5 and cycle-accurate models: \ how processors are designed before they are built"),
            (r"memory-mapped I/O", r"every microcontroller: \ GPIO, \ UARTs, \ timers \ are addresses"),
            (r"co-simulation", r"chip teams check RTL against an instruction-set model, \ exactly as this part did"),
        ])
        with self.voiceover(
            
            "In practice, three families of instructions run most of the world. ARM is in phones and laptops, x86 "
            "in PCs and servers, and RISC-V is spreading from tiny controllers to data centres. Programs that "
            "pretend to be another machine, like our emulator, are everyday tools, and new processors are tried "
            "out that way before they're built. And chip teams check their designs the way we did: with random "
            "programs, against a model they trust."
        ):
            self.play(FadeIn(card.head), LaggedStart(*[FadeIn(r, shift=RIGHT * 0.15) for r in card.rows],
                                                     lag_ratio=0.35), run_time=3.0)
        self.wait(0.3)
        self.clear_scene()

    def problems(self):
        ps = problem_set([
            r"Encode \texttt{sub t0, a1, a2} \ and \ \texttt{sw t0, -8(sp)} \ in hexadecimal, \ field by field.",
            r"Write the control word for \texttt{jalr ra, 4(t1)}: \ which of the 20 signals are 1?",
            "Assume a worst-case teaching budget: \\ two 1 ns memories, \\ 560 ps logic, \\ 70 ps registers. \\ What clock does this model allow? \\ Omit the data access and compare.",
            r"Write a Pebble program that reverses a zero-terminated string in place. \ How many instructions does it "
            r"run for a string of $n$ letters?",
            r"Write a program that turns one of its own \texttt{beq} instructions into a \texttt{bne}. \ Why does this "
            r"work on single-cycle Pebble, \ and why might it fail on a pipeline?",
            r"\textit{Build.} \ Change \texttt{JOB\_V0} so that a word that is found swaps places with the entry above "
            r"it. \ Run both versions on chapter 1 with the emulator: \ how many instructions does the change save?",
            "$\\bigstar$ \\textit{Research.} \\ Add boundary-value generation; \\ rerun all nine mutants. \\ Define operand classes and demonstrate coverage; \\ state what remains unproved.",
        ], font_size=22)
        with self.voiceover(
            
            "There are seven problems, with full solutions in the notes. Pause on any of them. In the sixth, you "
            "change the Job's program yourself, and measure how much one small idea saves. The last one, with the "
            "star, is a research problem about the tests."
        ):
            self.play(FadeIn(ps.head), LaggedStart(*[FadeIn(r) for r in ps.rows], lag_ratio=0.3), run_time=3.0)
        self.wait(6.0)
        self.clear_scene()

    def next_time(self):
        nxt = label(r"Next: \ Part 7, \ Pipelines", font_size=42).to_edge(UP, buff=0.6)
        stages = VGroup(*[box(1.5, 0.8, t, c, 26) for t, c in ((r"\text{fetch}", DATA), (r"\text{decode}", CTRL),
                                                              (r"\text{execute}", FUNC), (r"\text{memory}", DATA),
                                                              (r"\text{write}", YES))]).arrange(RIGHT, buff=0.25)
        stages.move_to(DOWN * 0.1)
        q = label(r"five instructions at once: \ what could go wrong?", font_size=30, color=HEAD).next_to(stages, DOWN,
                                                                                                    buff=0.6)
        with self.voiceover(
            
            "Next time, we make it fast. Right now every instruction waits for the slowest one. Part 7 cuts the "
            "machine into five stages, like an assembly line, so that five instructions are on the move at once "
            "and the clock can run several times faster. And then we find out what goes wrong, when an "
            "instruction needs a number that hasn't been written yet."
        ):
            self.play(FadeIn(nxt), LaggedStart(*[FadeIn(s, shift=RIGHT * 0.2) for s in stages], lag_ratio=0.2),
                      FadeIn(q))
        self.wait(0.5)
        self.clear_scene()

    def references(self):
        card = reference_card(
            [r"Patterson and Hennessy, \textit{Computer Organization and Design, RISC-V Edition}, ch. 2 and 4",
             r"Harris and Harris, \textit{Digital Design and Computer Architecture}, ch. 6--7",
             r"Nisan and Schocken, \textit{The Elements of Computing Systems}, ch. 4--6",
             r"Haigh, Priestley and Rope, \textit{ENIAC in Action} (2016)",
             r"Waterman and Asanovi\'c (eds.), \textit{The RISC-V Instruction Set Manual}, Volume I"],
            [r"von Neumann, \textit{First Draft of a Report on the EDVAC} (1945)",
             r"Booth and Booth, ``Coding for A.R.C.'' (1947)",
             r"Williams and Kilburn, ``Electronic digital computers'', \textit{Nature} 162 (1948)",
             r"Wilkes, ``The best way to design an automatic calculating machine'' (1951)",
             r"Wilkes, Wheeler and Gill, \textit{The Preparation of Programs for an Electronic Digital Computer} (1951)",
             r"Patterson and Ditzel, ``The case for the reduced instruction set computer'' (1980)"])
        credit = note(rf"narration: \ {narration_credit()}", font_size=18).to_edge(DOWN, buff=0.15)
        with self.voiceover("The books and papers this part follows are on screen and in the notes. Thank you for "
                            "watching."):
            self.play(FadeIn(card), FadeIn(credit))
        self.wait(4.0)
        self.clear_scene()
