from __future__ import annotations

import numpy as np

from explainer import storyboard as B
from explainer.boards import picture
from explainer.industry import draw as D
from explainer.cs import pics as pix
from explainer.cs import *  # noqa: F403
from videos.cs.cs7.common import (chapter, BG, CLOCK, CODE, COST, CTRL, DATA, FUNC, HEAD, HIST, NO, PART, YES, box, fmt, load,
                                  mono)


class IronLaw(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.derive()
        self.apply()
        self.myth()

    def way_in(self):
        with self.voiceover(
            "Your friend's watch says they take two hundred steps a minute. You take a hundred. <bookmark "
            "mark='a'/> So they're twice as fast? Not if their steps are tiny. <bookmark mark='b'/> And not if "
            "they go the long way round. <bookmark mark='c'/> To know who gets home first, you need to know all "
            "three. Computers often get sold on just one."
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(B.row(B.named(D.person(2.0, '#FF7A7A'), r'200 steps', '#FF7A7A', 54), B.named(D.person(2.0, '#5AC8FA'), r'100 steps', '#5AC8FA', 54), buff=1.8), r"steps in one minute"),
                B.Panel(pix.over(B.row(*[Dot(radius=0.11, color='#FF7A7A') for _ in range(16)], buff=0.14), B.row(*[Dot(radius=0.16, color='#5AC8FA') for _ in range(8)], buff=0.72), buff=0.8), r"tiny steps don't count for much"),
                B.Panel(VGroup(pix.path([(-3, 0), (-2, 1.3), (0, 1.5), (2, 1.3), (3, 0)], color='#FF7A7A', dots=True), Line([-3, 0, 0], [3, 0, 0], stroke_width=8, color='#5AC8FA')), r"and one took the long way"),
                B.Panel(B.row(*[B.say_(t, c, 84) for t, c in ((r'how many?', '#5AC8FA'), (r'how often?', '#4CD98A'), (r'which route?', '#FFD166'))], buff=0.9), r"you need all three"),
            ])
        self.clear_scene()

    def card(self):
        chapter(self, 1, r"The iron law", r"What does ``faster'' mean?")

    # ------------------------------------------------------------------
    def derive(self):
        head = label(r"Time, \ as a product of ratios", font_size=38).to_edge(UP, buff=0.35)
        eq1 = MathTex(r"\frac{\text{seconds}}{\text{program}}", r"=",
                      r"\frac{\text{instructions}}{\text{program}}", r"\times",
                      r"\frac{\text{cycles}}{\text{instruction}}", r"\times",
                      r"\frac{\text{seconds}}{\text{cycle}}", font_size=44).move_to(UP * 1.4)
        eq1[0].set_color(COST)
        eq1[2].set_color(CODE)
        eq1[4].set_color(YES)
        eq1[6].set_color(CLOCK)
        eq2 = MathTex(r"T", r"=", r"N", r"\times", r"\text{CPI}", r"\times", r"t_{\text{cycle}}", font_size=52).move_to(
            DOWN * 0.3)
        eq2[0].set_color(COST)
        eq2[2].set_color(CODE)
        eq2[4].set_color(YES)
        eq2[6].set_color(CLOCK)
        who = VGroup(
            label(r"$N$: \ the algorithm, \ the compiler, \ the instruction set", font_size=24, color=CODE),
            label(r"CPI: \ how the processor is organized \ (this part, \ and Parts 8--10)", font_size=24, color=YES),
            label(r"$t_{\text{cycle}}$: \ the circuits, \ and how the work is cut up", font_size=24, color=CLOCK),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.22).to_edge(DOWN, buff=0.5)
        with self.voiceover(
            
            
            "Faster means less time to run a program. So where does the time go? <bookmark mark='a'/> Count the "
            "instructions. Count how many clock cycles each one takes, on average. And measure how long a cycle "
            "is. Multiply the three, and you have the time. <bookmark mark='b'/> Engineers write it like this, "
            "and they call it the iron law. CPI is short for cycles per instruction. <bookmark mark='c'/> What "
            "makes it powerful is that each number belongs to somebody else. The first is up to the algorithm and "
            "the compiler. The second depends on how the processor is organised. The third belongs to the "
            "circuits. And if you push one of them down, another often comes up."
        ) as vo:
            self.play(FadeIn(head))
            self.play(Write(eq1), run_time=2.5)
            vo.wait_until("b")
            self.play(TransformMatchingTex(eq1.copy(), eq2), run_time=1.5)
            vo.wait_until("c")
            self.play(LaggedStart(*[FadeIn(w) for w in who], lag_ratio=0.4), run_time=2.0)
        self.wait(0.3)
        self.clear_scene()

    # ------------------------------------------------------------------
    def apply(self):
        il = load("ironlaw")
        st = load("stages")
        r1, r2 = il["rows"]["single"], il["rows"]["pipeline"]
        head = label(r"The Job's first chapter, \ two machines", font_size=36).to_edge(UP, buff=0.35)
        cols = [r"", r"$N$", r"CPI", r"$t_{\text{cycle}}$", r"$T$"]
        data = [
            (r"single cycle \ (Part 6)", fmt(r1["instructions"]), "1.00", rf"{r1['period_ps'] / 1000:.2f} ns",
             rf"{r1['seconds'] * 1e3:.2f} ms"),
            (r"five-stage pipeline", fmt(r2["instructions"]), rf"{r2['cpi']:.2f}", rf"{r2['period_ps'] / 1000:.2f} ns",
             rf"{r2['seconds'] * 1e3:.2f} ms"),
        ]
        xs = [-4.4, -1.4, 0.6, 2.4, 4.6]
        tab = VGroup()
        for i, row in enumerate([cols] + data):
            for j, t in enumerate(row):
                c = [GREY_B, CODE, YES, CLOCK, COST][j] if i == 0 else (GREY_A if j == 0 else [None, CODE, YES, CLOCK,
                                                                                               COST][j])
                m = label(t, font_size=26 if i else 24, color=c).move_to([xs[j], 1.6 - 0.75 * i, 0])
                tab.add(m)
        res = VGroup(
            label(rf"same $N$; \ CPI up from 1 to {r2['cpi']:.2f}; \ cycle {st['clock_ratio']:.2f} times shorter",
                  font_size=26, color=GREY_A),
            label(rf"net: \ {il['speedup']:.2f} times faster", font_size=32, color=HEAD),
            label(r"pipelining trades a little CPI for a lot of clock", font_size=24, color=GREY_B),
        ).arrange(DOWN, buff=0.3).move_to(DOWN * 1.4)
        with self.voiceover(
            "Here is the law applied to the machine of Part 6 and the one this part builds, both running the first "
            "chapter of Pride and Prejudice through the Job. <bookmark mark='a'/> The program is the same, so N is the "
            "same: eight hundred and twenty-seven thousand instructions. <bookmark mark='b'/> The single-cycle machine "
            "has a CPI of exactly one, and a cycle of two point six three nanoseconds. The pipeline's CPI rises to about "
            "one point two, because of the hazards this part is about, but its cycle shrinks to one point one three. "
            "<bookmark mark='c'/> Multiply out, and the pipeline is almost twice as fast. That is the whole bargain of "
            "pipelining: give up a little CPI to win a lot of clock."
        ) as vo:
            self.play(FadeIn(head))
            self.play(FadeIn(tab[:5]), FadeIn(tab[5:7]), FadeIn(tab[10:12]))
            vo.wait_until("b")
            self.play(FadeIn(tab[7:10]))
            self.play(FadeIn(tab[12:15]))
            self.play(FadeIn(res[0]))
            vo.wait_until("c")
            self.play(FadeIn(res[1]), FadeIn(res[2]))
        self.wait(0.3)
        self.clear_scene()

    # ------------------------------------------------------------------
    def myth(self):
        il = load("ironlaw")
        m = il["myth"]
        a, b = m["subtract"], m["div"]
        task = label(rf"print the numbers 1 to {fmt(il['myth_numbers'])}", font_size=30, color=GREY_A).to_edge(
            UP, buff=0.5)
        cols = VGroup()
        for name, r, c in ((r"subtract powers of ten", a, DATA), (r"divide by ten", b, FUNC)):
            items = VGroup(
                label(name, font_size=28, color=c),
                label(rf"{fmt(r['instructions'])} instructions", font_size=26, color=CODE),
                label(rf"CPI {r['cpi']:.2f}", font_size=26, color=YES),
                label(rf"{r['mips']:.0f} MIPS", font_size=40, color=HEAD),
            ).arrange(DOWN, buff=0.25)
            cols.add(items)
        cols.arrange(RIGHT, buff=2.4).move_to(UP * 0.3)
        with self.voiceover(
            "For decades processors were sold by MIPS, millions of instructions per second, a number that leaves out "
            "the first factor of the law. <bookmark mark='a'/> Two programs print the numbers from one to two "
            "thousand. One finds each digit by subtracting powers of ten, as the Job does. The other uses the divide "
            "instruction this part adds to Pebble. <bookmark mark='b'/> The subtracting program runs many simple "
            f"instructions and scores {a['mips']:.0f} MIPS. Each divide holds the divider for sixteen cycles, so the "
            f"dividing program scores only {b['mips']:.0f}."
        ) as vo:
            self.play(FadeIn(task))
            vo.wait_until("a")
            self.play(FadeIn(cols[0][0], shift=DOWN * 0.1), FadeIn(cols[1][0], shift=DOWN * 0.1))
            vo.wait_until("b")
            self.play(LaggedStart(*[FadeIn(x, shift=UP * 0.1) for x in cols[0][1:]], lag_ratio=0.3),
                      LaggedStart(*[FadeIn(x, shift=UP * 0.1) for x in cols[1][1:]], lag_ratio=0.3), run_time=2.2)
        card = self.predict(rf"{a['mips']:.0f} MIPS against {b['mips']:.0f}. \\ Which program finishes first?",
                            [r"subtracting", r"dividing", r"a tie"],
                            narration=f"{a['mips']:.0f} MIPS against {b['mips']:.0f}. Which program finishes first?",
                            room=VGroup(task, cols))
        self.park(card)
        self.play(VGroup(task, cols).animate.scale(0.75).to_edge(UP, buff=0.3))
        race = Race([(r"dividing", b["seconds"], FUNC), (r"subtracting", a["seconds"], DATA)], unit="ms", scale=1e3,
                    fmt="{:.3f}", width=6.4, lane_h=0.5, gap=0.45, font_size=26).move_to(DOWN * 1.6 + LEFT * 0.6)
        src = tag("simulated", r"Pebble's pipeline").to_corner(DL, buff=0.3)
        self.play(FadeIn(race.lanes), *[FadeIn(c) for c in race.clocks], FadeIn(src))
        self.add(*race.bars)
        race.go(self, seconds=4.0)
        race.freeze()
        self.reveal(card, 1, narration=(
            "The dividing program, with a quarter of the MIPS. Fewer, slower instructions beat many fast ones. Only "
            "the time to run the program measures speed. Engineers took to calling MIPS a meaningless indicator of "
            "performance."))
        self.clear_scene()
