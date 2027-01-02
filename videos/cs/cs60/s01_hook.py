from __future__ import annotations

import math

from explainer import storyboard as B
from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs60.common import BG, DATA, HEAD, KERN, LAM, NO, PART, YES, SystolicView, load


class Hook(WatchScene):
    def construct(self):
        self.voice()
        self.energy()
        self.wave()
        self.title(PART)

    def voice(self):
        with self.voiceover(
            "In 2013 some engineers at Google did a small sum, and it frightened them. <bookmark mark='a'/> "
            "Suppose everyone who used Google talked to their phone for three minutes a day. <bookmark mark='b'/> "
            "To understand all that speech, the company would have to double the number of computers it owned. "
            "Every building, all over again. <bookmark mark='c'/> So they did something else. They built a chip "
            "that is bad at nearly everything. It can't run your browser or your games. <bookmark mark='d'/> It "
            "does one kind of sum, over and over, and it was ready in fifteen months. Why should a chip that can "
            "do less be so much faster?"
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(picture("p10 > phone"), r"three minutes of talking a day"),
                B.Panel(picture("speech > chip"), r"every word has to be understood"),
                B.Panel(picture("warehouse + warehouse"), r"twice as many computers"),
                B.Panel(picture("!browser"), r"a chip that is bad at most things"),
                B.Panel(picture("wafer"), r"one kind of sum, over and over"),
            ])
        self.clear_scene()

    def energy(self):
        e = load("energy")
        rows = {r["op"]: r["pj"] for r in e["horowitz"]["table"]}
        specs = [(r"8-bit integer add", rows["int8 add"], YES), (r"32-bit integer add", rows["int32 add"], YES),
                 (r"8-bit integer multiply", rows["int8 multiply"], YES),
                 (r"32-bit float multiply", rows["fp32 multiply"], HEAD),
                 (r"read 64 bits from an 8 KB SRAM", rows["8 KB SRAM read (64 bits)"], DATA),
                 (r"read 64 bits from a 1 MB SRAM", rows["1 MB SRAM read (64 bits)"], DATA),
                 (r"read 64 bits from DRAM", rows["DRAM read (64 bits), high"], NO)]
        head = label(r"Arithmetic is cheap; \ moving data is not", font_size=36).to_edge(UP, buff=0.3)
        lo, hi, width = -2.0, 3.6, 7.2          # log10 picojoules across the bar area
        x0 = -1.6
        bars, names, vals = VGroup(), VGroup(), VGroup()
        for k, (name, pj, col) in enumerate(specs):
            y = 2.0 - 0.68 * k
            w = width * (math.log10(pj) - lo) / (hi - lo)
            b = Rectangle(width=max(w, 0.04), height=0.42, stroke_width=0, fill_color=col, fill_opacity=0.85)
            b.move_to([x0 + w / 2, y, 0])
            bars.add(b)
            names.add(label(name, font_size=19, color=GREY_A).next_to([x0, y, 0], LEFT, buff=0.2))
            vals.add(label(rf"{pj:g} pJ" if pj < 1000 else rf"{pj:,.0f} pJ", font_size=19, color=col).next_to(
                b, RIGHT, buff=0.15))
        ticks = VGroup()
        for p in range(-2, 4):
            x = x0 + width * (p - lo) / (hi - lo)
            ticks.add(Line([x, -2.55, 0], [x, -2.45, 0], color=GREY_C, stroke_width=1.5),
                      label(rf"$10^{{{p}}}$", font_size=16, color=GREY_B).move_to([x, -2.8, 0]))
        axis = VGroup(Line([x0, -2.5, 0], [x0 + width, -2.5, 0], color=GREY_C, stroke_width=1.5), ticks)
        src = note(r"energy per operation, \ 45 nm \ (Horowitz, \ ISSCC 2014; \ approximate); \ log scale", font_size=16)
        src.to_edge(DOWN, buff=0.3)
        ratio = rows["DRAM read (64 bits), high"] / rows["int8 add"]
        with self.voiceover(
            "Here is what things cost on a chip, in energy. <bookmark mark='a'/> Adding two eight-bit integers costs "
            "about three hundredths of a picojoule. A thirty-two-bit add, a tenth. An eight-bit multiply, a fifth. A "
            "thirty-two-bit floating-point multiply, nearly four. <bookmark mark='b'/> Now fetch the numbers. Reading "
            "sixty-four bits from a small memory on the chip costs ten picojoules, more than any of those operations. "
            "From a megabyte of on-chip memory, a hundred. <bookmark mark='c'/> And from DRAM, off the chip, thirteen "
            f"hundred to twenty-six hundred: as much as {round(ratio, -4):,.0f} eight-bit additions, for one read. "
            "<bookmark mark='d'/> A general-purpose processor spends most of its energy on neither: it goes on "
            "fetching, decoding and scheduling instructions, and on moving data between them. When Rehan Hameed and "
            "colleagues measured a video encoder in 2010, a chip built for that one job used about five hundred times "
            "less energy than general-purpose cores running it."
        ) as vo:
            self.play(FadeIn(head), FadeIn(axis), FadeIn(src))
            vo.wait_until("a")
            for k in range(4):
                self.play(FadeIn(names[k]), GrowFromEdge(bars[k], LEFT), FadeIn(vals[k]), run_time=0.7)
            vo.wait_until("b")
            for k in (4, 5):
                self.play(FadeIn(names[k]), GrowFromEdge(bars[k], LEFT), FadeIn(vals[k]), run_time=0.9)
            vo.wait_until("c")
            self.play(FadeIn(names[6]), GrowFromEdge(bars[6], LEFT), FadeIn(vals[6]), run_time=1.4)
            vo.wait_until("d")
            self.play(Indicate(VGroup(names[6], bars[6], vals[6]), color=NO))
        self.wait(0.4)
        self.clear_scene()

    def wave(self):
        w = load("wave")["os"]
        head = label(r"Sixteen cells, \ passing numbers to their neighbours", font_size=36).to_edge(UP, buff=0.3)
        view = SystolicView(w, size=0.9, gap=0.14, font_size=22)
        view.shift(RIGHT * 1.9 + DOWN * 0.6 - view.boxes.get_center())     # place by the grid, not its queues
        clock = label(r"cycle 0", font_size=26, color=HEAD).to_corner(UL, buff=0.5).shift(DOWN * 0.9)
        side = VGroup(label(r"each cell: \ $s \leftarrow s + a \cdot b$", font_size=22, color=WHITE),
                      label(r"$a$ moves right, \ $b$ moves down", font_size=20, color=GREY_A),
                      label(r"$C = AB$, \ one diagonal wave", font_size=20, color=GREY_A)).arrange(
            DOWN, aligned_edge=LEFT, buff=0.25).next_to(clock, DOWN, buff=0.4, aligned_edge=LEFT)
        ok = label(rf"{w['cycles']} cycles: \ $C$ matches the integer product" if w["correct"] else r"mismatch",
                   font_size=22, color=YES if w["correct"] else NO).to_edge(DOWN, buff=0.35)
        with self.voiceover(
            "This part's machine is very different from Pebble. <bookmark mark='a'/> It is a grid of sixteen cells, "
            "and each cell holds only a multiplier and an adder from Part 4, and a running sum. "
            "<bookmark mark='b'/> On every clock tick, each cell multiplies the two numbers it has just received, "
            "adds the product to its sum, and passes the numbers on: the blue ones from the left to the right, the "
            "purple ones from the top downwards. The rows of one matrix enter from the left, the columns of another "
            "from the top, each a step later than the one before, so the work sweeps across the grid as a diagonal "
            "wave. <bookmark mark='c'/> There is no program, no instruction fetched, no register file. After ten "
            "cycles the grid holds the product of two matrices, simulated gate by gate and checked."
        ) as vo:
            self.play(FadeIn(head), FadeIn(view.boxes), FadeIn(view.acc), FadeIn(view.qa), FadeIn(view.qb))
            vo.wait_until("a")
            self.play(FadeIn(side[0]), FadeIn(clock))
            vo.wait_until("b")
            self.play(FadeIn(side[1]), FadeIn(side[2]))
            for t in range(w["cycles"]):
                new_clock = label(rf"cycle {t + 1}", font_size=24, color=HEAD).move_to(clock)
                self.play(*view.step(t), Transform(clock, new_clock), run_time=0.85)
            vo.wait_until("c")
            self.play(FadeIn(ok))
        self.wait(0.4)
        self.clear_scene()



_ = (BG, KERN, LAM)
