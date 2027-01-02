from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

import numpy as np

from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs10.common import (BG, CTRL, DATA, FUNC, HEAD, NO, PART, YES, bar_chart, grid_table, load)


class Power(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.formula()
        self.dennard()
        self.end()
        self.cores()

    def way_in(self):
        with self.voiceover(
            "Ride a bicycle fast, and nearly all your effort goes into pushing air aside. To go twice as fast, "
            "you need about eight times the power. <bookmark mark='a'/> One rider going flat out is soon "
            "finished. <bookmark mark='b'/> Two riders, each at four fifths of that speed, each work about half "
            "as hard. <bookmark mark='c'/> A chip has a power budget too, and nearly the same sum."
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(B.row(B.say_(r'$2\times$ speed', '#4CD98A', 90), B.arrow(), B.say_(r'$8\times$ power', '#FF7A7A', 90), buff=0.6), r"pushing the air aside"),
                B.Panel(picture("p1 > battery"), r"flat out, soon finished"),
                B.Panel(picture("p2"), r"two, a little slower"),
                B.Panel(B.row(D.chip(2.4), B.pic('power_cut', 2.2), buff=0.9), r"a chip has a budget too"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(1, r"The power wall", r"Why did the clock stop getting faster?", lit=(1974, 2005), extra=((1974, r"Dennard scaling"), (2005, r"the first dual cores")), part=PART, said="Chapter one. The power wall.")

    # ------------------------------------------------------------------
    def formula(self):
        with self.voiceover(
            (
            "Where does a chip's power go? Mostly into one formula. <bookmark mark='a'/> Each time a transistor "
            "switches, it charges or discharges a tiny capacitance C through the supply voltage V, and that costs "
            "energy C V squared. <bookmark mark='b'/> Alpha represents switching activity, with C interpreted as "
            "the corresponding effective capacitance, <bookmark mark='c'/> and there are f cycles a second. So "
            "the dynamic power is alpha C V squared f. <bookmark mark='d'/> On top of that is leakage: "
            "transistors are not perfect switches, and some current flows through them even when they are off. "
            "The strong voltage dependence and leakage explain why simple frequency scaling became much harder."
        )
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.row(B.pic("power_cut", 2.2), B.arrow(), D.chip(2.2, NO), pix.math("?", HEAD, 180), buff=0.7), r"where does the power go?", HEAD),
                B.Panel(B.row(B.named(pix.math("C", DATA, 170), r"tiny capacitance", GREY_A, 50), pix.math(r"\times", GREY_B, 100), B.named(pix.math("V^2", NO, 170), r"voltage, squared", GREY_A, 50), buff=0.8), r"the energy of one switch", NO),
                B.Panel(B.row(*[pix.switch(on, 0.7) for on in (1, 0, 0, 1, 0)], B.arrow(), pix.math(r"\alpha", GREY_A, 190), buff=0.4), r"how many of them switch each time", GREY_A),
                B.Panel(pix.math(((r"P = \alpha\,", WHITE), ("C", DATA), (r"\,V^2", NO), (r"\,f", CTRL)), size=190), r"and $f$ times a second", CTRL),
                B.Panel(B.row(pix.switch(0, 1.4), B.arrow(1.6, FUNC), pix.math(r"V I_{\text{leak}}", FUNC, 140), buff=0.8), r"off, and still leaking", FUNC),
            ])
        self.clear_scene()

    # ------------------------------------------------------------------
    def dennard(self):
        head = label(r"Dennard scaling \ (1974): \ shrink everything by $\kappa$", font_size=34).to_edge(UP, buff=0.3)
        rows = [[r"length, \ width, \ oxide", r"$1/\kappa$"], [r"voltage $V$", r"$1/\kappa$"],
                [r"capacitance $C$", r"$1/\kappa$"], [r"clock $f$", r"$\kappa$"],
                [r"power per transistor \ $CV^2f$", r"$1/\kappa^2$"], [r"transistors per area", r"$\kappa^2$"],
                [r"power per area", r"$1$"]]
        colors = [[GREY_A, GREY_A]] * 4 + [[GREY_A, YES], [GREY_A, DATA], [HEAD, HEAD]]
        t = grid_table([r"quantity", r"scales by"], rows, [5.0, 2.2], row_h=0.5, font_size=24, colors=colors,
                       mono_cols=()).move_to(LEFT * 1.6 + DOWN * 0.3)
        k = label(r"$\kappa \approx 1.4$ \ a generation: \ twice the transistors, \ 40\% faster, \ the same power "
                  r"per area", font_size=24, color=YES).to_edge(DOWN, buff=0.45)
        side = VGroup(flush(r"Robert Dennard \\ and colleagues, \ IBM", font_size=22, color=GREY_B),
                      flush(r"the free lunch: \\ every new chip faster, \\ at the same watts", font_size=22,
                            color=GREY_A)).arrange(DOWN, buff=0.3, aligned_edge=LEFT).next_to(t, RIGHT, buff=0.6)
        with self.voiceover(
            (
            "In 1974 Robert Dennard and his colleagues at IBM worked out what happens when you shrink a "
            "transistor. Scale every dimension down by a factor kappa. <bookmark mark='a'/> Scale the voltage "
            "down by the same factor, so the electric fields inside stay the same. Then the capacitance falls by "
            "kappa too, and the transistor switches kappa times faster, so the clock can rise by kappa. <bookmark "
            "mark='b'/> Put those into the formula: the power of one transistor falls by kappa squared. <bookmark "
            "mark='c'/> But kappa squared as many fit in the same area. So the power per square millimetre stays "
            "the same in this ideal constant-field model, holding switching activity fixed. <bookmark mark='d'/> "
            "With kappa about one point four each generation, the model suggests twice the transistors and forty "
            "percent more frequency at constant power density. Real improvements also depended on circuits, "
            "architecture and software; the scaling rule explains one major source of that progress."
        )
        ) as vo:
            self.play(FadeIn(head), FadeIn(t.cells[0][0]), FadeIn(t.cells[0][1]), FadeIn(t.rule), FadeIn(side[0]))
            vo.wait_until("a")
            self.play(LaggedStart(*[FadeIn(VGroup(*t.cells[r])) for r in (1, 2, 3, 4)], lag_ratio=0.4))
            vo.wait_until("b")
            self.play(FadeIn(VGroup(*t.cells[5])))
            vo.wait_until("c")
            self.play(FadeIn(VGroup(*t.cells[6])))
            self.play(FadeIn(VGroup(*t.cells[7])))
            vo.wait_until("d")
            self.play(FadeIn(k), FadeIn(side[1]))
        self.wait(0.3)
        self.clear_scene()

    # ------------------------------------------------------------------
    def end(self):
        self.ask(r"Why did clock speeds stop rising, \\ around 2005?",
                 [r"transistors stopped shrinking", r"voltage stopped falling, so power soared",
                  r"software couldn't use the speed"], 1,
                 say="Around 2005 clock speeds stopped rising. Why?",
                 reveal="Voltage stopped falling. Every extra hertz now cost power the chip couldn't shed.")
        head = label(r"Why it ended", font_size=36).to_edge(UP, buff=0.35)
        ax = Axes(x_range=[0, 1.0, 0.25], y_range=[0, 9, 3], x_length=5.0, y_length=3.2, tips=False,
                  axis_config={"color": GREY_C, "font_size": 16}).to_edge(LEFT, buff=1.0).shift(DOWN * 0.4)
        # subthreshold leakage: I ~ exp((Vgs - Vth) / (n kT/q)), about a decade per 100 mV at room temperature;
        # above the threshold the transistor is on (drawn flat, schematically)
        curve = ax.plot(lambda v: max(0.0, 9 + (v - 0.75) / 0.1) if v < 0.75 else 9.0, x_range=[0, 1.0],
                        color=FUNC, stroke_width=3)
        xl = label(r"gate voltage \ (V)", font_size=18, color=GREY_B).next_to(ax.x_axis, DOWN, buff=0.35)
        yl = label(r"current \ (log)", font_size=18, color=GREY_B).rotate(PI / 2).next_to(ax.y_axis, LEFT, buff=0.15)
        vth = DashedLine(ax.c2p(0.75, 0), ax.c2p(0.75, 9), color=HEAD, stroke_width=2)
        vl = label(r"$V_{\text{th}}$", font_size=20, color=HEAD).next_to(vth, UP, buff=0.05)
        cap = note(r"below the threshold, \ current falls only tenfold \ per 60 to 100 mV \ (at room temperature)",
                   font_size=17).next_to(ax, DOWN, buff=0.6)
        pts = VGroup(
            label(r"to switch fast, \ $V$ must stay well above the threshold $V_{\text{th}}$", font_size=22,
                  color=GREY_A),
            label(r"lower $V_{\text{th}}$ \ $\to$ \ exponentially more leakage", font_size=22, color=FUNC),
            label(r"voltage scaling slowed; \ actual $V$ varies by chip and operating point", font_size=22, color=NO),
            label(r"then each generation: \ power per area $\times\,\kappa^2$ \ if the clock still rose", font_size=22,
                  color=NO),
            label(r"cooling and energy budgets constrain rapid clock scaling", font_size=22, color=HEAD),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.3).next_to(ax, RIGHT, buff=0.8).shift(UP * 0.3)
        with self.voiceover(
            (
            
            "Why did it end? Because the voltage stopped falling. <bookmark mark='a'/> A transistor turns on at a "
            "certain voltage, called its threshold. To switch fast, the supply has to be well above it. So to "
            "lower one, you must lower the other. <bookmark mark='b'/> But a transistor below its threshold isn't "
            "quite off. At room temperature, every sixty to a hundred millivolts you go below it cuts the leak "
            "only tenfold. So lower the threshold a little, and the leak grows enormously. <bookmark mark='c'/> "
            "By about 2005, supplies had settled near one volt, and going lower got very hard. <bookmark "
            "mark='d'/> Now the formula turns against you. Each generation packs twice the transistors into the "
            "same space, and if the clock still rose, so would the heat. <bookmark mark='e'/> A desktop could get "
            "rid of about a hundred watts. Big servers burn far more today, but the easy ride for clocks was "
            "over."
        )
        ) as vo:
            self.play(FadeIn(head), Create(ax), FadeIn(xl), FadeIn(yl))
            self.play(Create(curve), Create(vth), FadeIn(vl), FadeIn(cap))
            for mk, p in zip("abcde", pts):
                vo.wait_until(mk)
                self.play(FadeIn(p, shift=RIGHT * 0.1))
        self.wait(0.3)
        self.clear_scene()

    # ------------------------------------------------------------------
    def cores(self):
        head = label(r"Two slower cores \ beat one fast one", font_size=36).to_edge(UP, buff=0.35)
        eq = MathTex(r"f \propto V \quad\Longrightarrow\quad P \propto V^2 f \propto f^3", font_size=40,
                     color=HEAD).next_to(head, DOWN, buff=0.35)
        vals = [1.0, 1.0, 2 * 0.8 ** 3, 1.6]
        ch = bar_chart(vals, [r"one core \ power", r"one core \ speed", r"two at $0.8f$ \ power",
                              r"two at $0.8f$ \ speed"], [CTRL, YES, CTRL, YES], height=2.6, bar_w=1.0, gap=0.9,
                       font_size=20, fmt_=lambda v: f"{v:.2f}").move_to(DOWN * 0.7)
        punch = label(r"toy dynamic-power model: \ about the same power, \ 60\% more throughput", font_size=24,
                      color=YES).to_edge(DOWN, buff=0.35)
        with self.voiceover(
            (
            "So the industry turned the formula around. <bookmark mark='a'/> For a simple illustration, suppose "
            "frequency is proportional to voltage and ignore leakage and other fixed costs. This is an "
            "approximation, especially poor near threshold. So lowering both together cuts power with the cube of "
            "the clock. <bookmark mark='b'/> Take one core at full speed: one unit of power, one unit of work a "
            "second. <bookmark mark='c'/> Now two cores, each at eighty percent of the clock and voltage: each "
            "draws point eight cubed, about half the power, so the pair draws about the same as the one. But "
            "together they do one point six units of work. <bookmark mark='d'/> Sixty percent more, for "
            "approximately the same dynamic power in this toy model, with one condition that changes everything: "
            "the work has to be divided between them. In 2005 both Intel and AMD shipped their first dual-core "
            "processors, and the rest of this part is about that condition."
        )
        ) as vo:
            self.play(FadeIn(head), run_time=0.5)
            self.play(Write(eq), run_time=0.6)
            vo.wait_until('a')
            vo.wait_until("b")
            self.play(FadeIn(ch[0]), *[GrowFromEdge(ch.bars[k], DOWN) for k in (0, 1)],
                      *[FadeIn(ch.vals[k]) for k in (0, 1)], *[FadeIn(ch.names[k]) for k in (0, 1)])
            vo.wait_until("c")
            self.play(*[GrowFromEdge(ch.bars[k], DOWN) for k in (2, 3)], *[FadeIn(ch.vals[k]) for k in (2, 3)],
                      *[FadeIn(ch.names[k]) for k in (2, 3)])
            vo.wait_until("d")
            self.play(FadeIn(punch))
        self.wait(0.3)
        self.clear_scene()
