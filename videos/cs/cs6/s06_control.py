from __future__ import annotations

import numpy as np

from explainer import storyboard as B
from explainer.boards import picture
from explainer.industry import draw as D
from explainer.cs import pics as pix
from explainer.cs import *  # noqa: F403
from videos.cs.cs6.common import (code_text, BG, CODE, COST, CTRL, DATA, FUNC, HEAD, HIST, NO, PART, YES, box, fmt, load)

SIG_TEX = {"rw": r"\text{reg write}", "imm": r"\text{imm}", "aop0": r"\text{alu}_0", "aop1": r"\text{alu}_1",
           "aop2": r"\text{alu}_2", "aop3": r"\text{alu}_3", "sf": r"\text{S fmt}", "jf": r"\text{J fmt}",
           "ld": r"\text{load}", "st": r"\text{store}", "byte": r"\text{byte}", "sgn": r"\text{signed}",
           "wb0": r"\text{wb}_0", "wb1": r"\text{wb}_1", "br": r"\text{branch}", "bz": r"\text{zero?}",
           "bn": r"\text{negate}", "jal": r"\text{jal}", "jalr": r"\text{jalr}", "halt": r"\text{halt}"}


def truth_grid(d, cw=0.3, ch=0.152):
    sigs = d["signals"]
    rows = d["rows"]
    cells = VGroup()
    names = VGroup()
    for i, r in enumerate(rows):
        y = -i * ch
        names.add(code_text(r["op"], font_size=12, color=GREY_B).move_to([-0.45, y, 0],
                                                                                         aligned_edge=RIGHT))
        for j, b in enumerate(r["bits"]):
            sq = Rectangle(width=cw * 0.9, height=ch * 0.8, stroke_width=0, fill_color=HEAD if b else GREY_D,
                           fill_opacity=0.95 if b else 0.25).move_to([j * cw, y, 0])
            cells.add(sq)
    heads = VGroup(*[MathTex(SIG_TEX[s], font_size=17, color=CTRL).rotate(PI / 2).move_to([j * cw, 0.45, 0],
                                                                                         aligned_edge=DOWN)
                     for j, s in enumerate(sigs)])
    g = VGroup(names, cells, heads)
    g.cells, g.names, g.heads = cells, names, heads
    g.ncols = len(sigs)
    return g


class Control(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.table()
        self.logic()
        self.microcode()

    def way_in(self):
        with self.voiceover(
            "A puppet hangs from twenty strings. <bookmark mark='a'/> Pull the right ones, and it waves. Pull a "
            "different set, and it bows. <bookmark mark='b'/> The puppet isn't clever. It doesn't know that it's "
            "waving. All the skill is in knowing which strings go with which move. <bookmark mark='c'/> Our "
            "machine has about twenty strings too. Who pulls them, and how do they know which?"
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(VGroup(Line([-2.0, 1.7, 0], [2.0, 1.7, 0], stroke_width=12, color='#B98A55'), *[Line([-1.9 + 0.2 * k, 1.7, 0], [-0.75 + 0.08 * k, 0.1, 0], stroke_width=2.5, color='#E9EDF3') for k in range(20)], D.person(1.9, '#5AC8FA').move_to([0, -0.7, 0])), r"twenty strings"),
                B.Panel(B.row(pix.cells((1, 0, 1, 0, 0), side=1.0, size=60, lit=(0, 2)), B.arrow(), B.pic('hand', 2.2), buff=0.6), r"these strings, and it waves"),
                B.Panel(B.row(D.person(2.3, '#5AC8FA'), B.say_(r'?', '#FFD166', 140), buff=0.8), r"the puppet doesn't know"),
                B.Panel(B.row(B.say_(r'?', '#FFD166', 150), B.arrow(), D.chip(2.4), buff=0.8), r"who pulls the machine's strings?"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(5, r"The control unit", r"How does a word of bits steer the datapath?", lit=(1951,), part=PART, said="Chapter five. The control unit.")

    # ------------------------------------------------------------------
    def table(self):
        d = load("control")
        head = label(r"The control unit is a truth table", font_size=36).to_edge(UP, buff=0.3)
        g = truth_grid(d)
        g.move_to(LEFT * 2.5 + DOWN * 0.55)
        k = next(i for i, r in enumerate(d["rows"]) if r["op"] == "lw")
        n = g.ncols
        row = VGroup(*g.cells[k * n:(k + 1) * n])
        hl = SurroundingRectangle(VGroup(row, g.names[k]), buff=0.03, color=YES, stroke_width=2)
        on = [d["signals"][j] for j, b in enumerate(d["rows"][k]["bits"]) if b]
        expl = VGroup(
            label(r"input: \ the 6-bit opcode", font_size=24, color=GREY_A),
            label(rf"output: \ {len(d['signals'])} control signals", font_size=24, color=CTRL),
            flush(rf"{len(d['rows'])} rows, \ one per instruction; \\ the other {64 - len(d['rows'])} opcodes "
                  r"are illegal", font_size=22, color=GREY_B),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.18).move_to(RIGHT * 4.0 + UP * 1.2)
        lw = VGroup(
            label(r"\texttt{lw} \ asks for:", font_size=24, color=YES),
            flush(r"write a register; \ the immediate into the ALU; \\ the ALU adds; \ read memory; \\ write back the "
                  r"loaded word", font_size=22, color=GREY_A),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.12).move_to(RIGHT * 4.0 + DOWN * 0.9)
        with self.voiceover(
            "The datapath has about twenty control wires: whether to write a register, which input the ALU takes, "
            "which operation it does, whether to touch memory, what to write back, whether this is a branch. "
            "<bookmark mark='a'/> For each instruction, those wires take fixed values, so the control unit is a truth "
            "table with the six-bit opcode as its input and twenty outputs. <bookmark mark='b'/> Here it is, one row "
            "per instruction, a bright cell for every one. <bookmark mark='c'/> The load-word row, for example, asks "
            "for a register write, the immediate as the ALU's second operand, an addition, a memory read, and the "
            "loaded word on the write-back path. Every other opcode, thirty of the sixty-four, is illegal."
        ) as vo:
            self.play(FadeIn(head))
            self.play(FadeIn(expl[0]), FadeIn(expl[1]), FadeIn(g.heads, lag_ratio=0.05), FadeIn(g.names))
            vo.wait_until("a")
            vo.wait_until("b")
            self.play(LaggedStart(*[FadeIn(c) for c in g.cells], lag_ratio=0.0015), run_time=2.5)
            vo.wait_until("c")
            self.play(Create(hl), FadeIn(lw), FadeIn(expl[2]))
            self.play(LaggedStart(*[Indicate(g.heads[d["signals"].index(s)], color=YES, scale_factor=1.4)
                                    for s in on], lag_ratio=0.25), run_time=2.0)
        self.wait(0.3)
        self.clear_scene()

    # ------------------------------------------------------------------
    def logic(self):
        d = load("control")
        st = d["styles"]
        head = label(r"Two ways to build it", font_size=38).to_edge(UP, buff=0.35)
        # a PLA picture: decoder lines (AND plane) and OR columns
        n_and, n_or = 10, 7
        rng = np.random.default_rng(3)
        lines = VGroup(*[Line([-6.2, 1.4 - 0.3 * i, 0], [-1.8, 1.4 - 0.3 * i, 0], color=GREY_C, stroke_width=1.5)
                         for i in range(n_and)])
        ins = VGroup(*[Line([-6.0 + 0.3 * j, 1.75, 0], [-6.0 + 0.3 * j, -1.4, 0], color=DATA, stroke_width=1.5)
                       for j in range(6)])
        outs = VGroup(*[Line([-3.7 + 0.3 * j, 1.75, 0], [-3.7 + 0.3 * j, -1.4, 0], color=CTRL, stroke_width=1.5)
                        for j in range(n_or)])
        dots = VGroup()
        for i in range(n_and):
            for j in range(6):
                dots.add(Dot([-6.0 + 0.3 * j, 1.4 - 0.3 * i, 0], radius=0.05, color=DATA if rng.random() < 0.5
                             else GREY_A))
            for j in range(n_or):
                if rng.random() < 0.35:
                    dots.add(Dot([-3.7 + 0.3 * j, 1.4 - 0.3 * i, 0], radius=0.05, color=HEAD))
        pl = VGroup(label(r"AND plane: \\ one line per opcode", font_size=20, color=DATA).next_to(ins, DOWN, buff=0.15),
                    label(r"OR plane: \\ one column per signal", font_size=20, color=CTRL).next_to(outs, DOWN,
                                                                                                   buff=0.15))
        opts = VGroup(
            VGroup(label(r"as a table \ (a ROM, \ or a PLA)", font_size=26, color=YES),
                   label(rf"one product term per opcode: \ {st['table']['terms']} terms, \ {st['table']['gates']} gates",
                         font_size=22, color=GREY_A),
                   label(r"easy to read, \ easy to change", font_size=22, color=GREY_B)).arrange(DOWN, aligned_edge=LEFT,
                                                                                               buff=0.1),
            VGroup(label(r"as minimized logic", font_size=26, color=HEAD),
                   label(rf"Quine--McCluskey (Part 3), \ the illegal opcodes as don't-cares: \ {st['minimized']['gates']} "
                         r"gates", font_size=22, color=GREY_A),
                   flush("fewer gates here; \\ timing still needs its own analysis", font_size=22,
                         color=GREY_B)).arrange(DOWN, aligned_edge=LEFT, buff=0.1),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.5).move_to(RIGHT * 3.0 + UP * 0.4)
        same = label(r"both built, \ and both run the same 300 random programs \ with identical results", font_size=24,
                     color=YES).to_edge(DOWN, buff=0.4)
        with self.voiceover(
            
            "You can build that table in two ways, and we did both. <bookmark mark='a'/> The plain way gives "
            "every instruction its own detector, a gate that lights up for that opcode and no other. Each control "
            "wire then listens to the detectors that should switch it on. It costs about three hundred gates. "
            "It's easy to read, and easy to change. <bookmark mark='b'/> The clever way squeezes the logic with "
            "Part 3's method. Thirty opcodes are never used, so it doesn't matter what the circuit does with "
            "them, and that freedom saves gates. Two hundred and five are enough, a third fewer. <bookmark "
            "mark='c'/> We gave both versions the same three hundred random programs. They ended up in exactly "
            "the same state every time."
        ) as vo:
            self.play(FadeIn(head))
            self.play(Create(ins), Create(lines), Create(outs), run_time=1.5)
            vo.wait_until("a")
            self.play(LaggedStart(*[FadeIn(dd, scale=2) for dd in dots], lag_ratio=0.01), FadeIn(pl), run_time=1.8)
            self.play(FadeIn(opts[0]))
            vo.wait_until("b")
            self.play(FadeIn(opts[1]))
            vo.wait_until("c")
            self.play(FadeIn(same))
        self.wait(0.3)
        self.clear_scene()

    # ------------------------------------------------------------------
    def microcode(self):
        self.ask(r"Machines of the 1960s and 1970s, like IBM's System/360. \\ Their control was mostly...",
                 [r"hard-wired gates", r"microcode: a program inside the processor"], 1,
                 say="How did most big machines of the sixties and seventies generate their control signals?",
                 reveal="With microcode: a little program inside the processor, one row of signals per step.")
        d = load("control")
        head = label(r"Microcode \ (Wilkes, 1951)", font_size=38).to_edge(UP, buff=0.35)
        rows, cols = 8, 10
        rng = np.random.default_rng(9)
        grid = VGroup()
        for i in range(rows):
            for j in range(cols):
                on = rng.random() < 0.35
                grid.add(Circle(radius=0.09, stroke_color=HEAD if on else GREY_D, stroke_width=1.5,
                                fill_color=HEAD, fill_opacity=0.9 if on else 0).move_to([-5.6 + 0.36 * j,
                                                                                         1.4 - 0.4 * i, 0]))
        nxt = VGroup(*[MathTex(rf"\to {int(rng.integers(0, rows))}", font_size=20, color=CTRL)
                       .move_to([-5.6 + 0.36 * cols + 0.25, 1.4 - 0.4 * i, 0]) for i in range(rows)])
        gl = label(r"a control store: \\ one row per step, \ a dot per signal, \\ and the next row to use", font_size=20,
                   color=GREY_A).next_to(grid, DOWN, buff=0.3)
        ptr = Arrow(LEFT * 0.5, ORIGIN, buff=0, color=YES, stroke_width=4).next_to(grid[0], LEFT, buff=0.1)
        pts = VGroup(
            flush(r"Maurice Wilkes: \ control as a \textit{program} of microinstructions, \\ stored in a diode "
                  r"matrix", font_size=22, color=HIST),
            flush(r"a multi-step instruction \ (a multiply, \ a string copy) \\ walks through several rows", font_size=22,
                  color=GREY_A),
            flush(r"IBM's System/360 (1964): \ one instruction set \\ on a family of machines, \ most microcoded",
                  font_size=22, color=GREY_A),
            flush(r"today's x86 cores: \ simple instructions hard-wired, \\ complex ones microcoded, \ and the microcode "
                  r"patchable \\ (the 2018 Spectre fixes shipped this way)", font_size=22, color=YES),
            label(rf"Pebble's whole table: \ {d['store_words']} words of {d['word_bits']} bits", font_size=22,
                  color=CTRL),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.25).move_to(RIGHT * 2.3 + DOWN * 0.1)
        with self.voiceover(
            
            "There's a third way, and for decades it was the usual one. <bookmark mark='a'/> In 1951 Maurice "
            "Wilkes suggested that the control unit should itself run a tiny program. Each line says which wires "
            "to switch on, and which line comes next. It's called microcode. <bookmark mark='b'/> A simple "
            "instruction takes one line. A complicated one, like a multiplication, walks through several, one per "
            "tick. <bookmark mark='c'/> In 1964 it let IBM sell a whole family of machines, small to huge, that "
            "all understood the same instructions. Today's x86 processors still use it for their rare, "
            "complicated instructions, and it can be patched after the chip is sold. Some of the fixes for the "
            "Spectre attacks of 2018 arrived that way. Pebble's instructions are all simple, so its whole "
            "microcode would be thirty-four lines of twenty bits."
        ) as vo:
            self.play(FadeIn(head))
            self.play(LaggedStart(*[FadeIn(c) for c in grid], lag_ratio=0.01), FadeIn(nxt), FadeIn(gl), run_time=2.0)
            vo.wait_until("a")
            self.play(FadeIn(pts[0]))
            vo.wait_until("b")
            self.play(GrowArrow(ptr))
            for r in (1, 2, 5, 6):
                self.play(ptr.animate.next_to(grid[r * cols], LEFT, buff=0.1), run_time=0.45)
            self.play(FadeIn(pts[1]))
            vo.wait_until("c")
            self.play(FadeIn(pts[2]))
            self.play(FadeIn(pts[3]))
            self.play(FadeIn(pts[4]))
        self.wait(0.3)
        self.clear_scene()
