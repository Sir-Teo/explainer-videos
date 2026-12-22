from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

import numpy as np

from explainer.cs import *  # noqa: F403
from videos.cs.cs9.common import (BG, CODE, COST, CTRL, DATA, FUNC, HEAD, HIST, INF, NO, PART, YES, bar_chart, box,
                                  fmt, load)


class Dram(WatchScene):
    def construct(self):
        self.card()
        self.inside()
        self.rowbuffer()
        self.beyond()

    def card(self):
        self.chapter(13, r"Inside DRAM", r"Why is main memory slow, \ and when is it fast?", lit=(1966,), extra=((1966, r"Dennard's one-transistor cell"),), part=PART, said="Chapter thirteen. Inside DRAM.")

    def inside(self):
        head = label(r"A DRAM bank: \ rows of capacitors, \ one row buffer", font_size=34).to_edge(UP, buff=0.35)
        rows = VGroup(*[Rectangle(width=6.0, height=0.28, stroke_color=GREY_C, stroke_width=1) for _ in range(8)])
        rows.arrange(DOWN, buff=0.04).move_to(UP * 0.7 + LEFT * 2.0)
        buf = Rectangle(width=6.0, height=0.4, stroke_color=HEAD, stroke_width=2.5, fill_color=HEAD,
                        fill_opacity=0.15).next_to(rows, DOWN, buff=0.3)
        bl = label(r"row buffer \ (8 KiB)", font_size=20, color=HEAD).next_to(buf, DOWN, buff=0.1)
        steps = VGroup(
            label("\\textit{activate}: \\ sense and restore a row; \\ \\\\ assigned $t_{RCD}=14$ ns", font_size=22,
                  color=DATA),
            label("\\textit{read}: \\ select columns; \\ \\\\ assigned $t_{CAS}=14$ ns", font_size=22, color=YES),
            label("\\textit{precharge}: \\ prepare bitlines; \\ \\\\ assigned $t_{RP}=14$ ns", font_size=22,
                  color=NO),
            label("refresh interval depends on \\\\ device, temperature and mode", font_size=22, color=GREY_A),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.22).to_edge(RIGHT, buff=0.35).shift(UP * 0.3)
        with self.voiceover(
            "A DRAM bank contains arrays of cells and sense amplifiers that hold an open row. This diagram uses an "
            " eight-kibibyte row and assigned timing values. <bookmark mark='a'/> Activation senses a "
            "row's small charge differences and restores the cells while holding their values in the sense "
            "amplifiers. <bookmark mark='b'/> A read command selects columns for transfer, subject to the device and "
            "interface timings. <bookmark mark='c'/> To switch rows, the controller observes minimum active-time and "
            "other constraints, closes the row and precharges the bitlines before a new activation. Precharge itself "
            "is not simply a delayed cache-style write-back. <bookmark mark='d'/> Refresh restores charge "
            "periodically, with intervals depending on device, temperature and mode. The fourteen-nanosecond numbers "
            "and sixty-four-millisecond example are teaching choices, not universal end-to-end memory timings."
        ) as vo:
            self.play(FadeIn(head), FadeIn(rows), FadeIn(buf), FadeIn(bl))
            vo.wait_until("a")
            hl = rows[3].copy().set_fill(DATA, opacity=0.5)
            self.play(FadeIn(hl), FadeIn(steps[0]))
            self.play(hl.animate.move_to(buf), run_time=1.0)
            vo.wait_until("b")
            self.play(FadeIn(steps[1]))
            vo.wait_until("c")
            self.play(FadeIn(steps[2]), FadeOut(hl))
            vo.wait_until("d")
            self.play(FadeIn(steps[3]))
        self.wait(0.3)
        self.clear_scene()

    def rowbuffer(self):
        self.ask(r"Two DRAM reads: \\ the same open row, \\ or two different rows. Which is faster?",
                 [r"the same row", r"different rows", r"no difference"], 0,
                 say="Two reads from DRAM: from the row that's already open, or from two different rows. Which is faster?",
                 reveal="The same open row: no new activation is needed.")
        d = load("dram")["rows"]
        head = label(r"Row-buffer hits, \ by access pattern", font_size=36).to_edge(UP, buff=0.35)
        keys = ["sequential", "stride 4 KB", "random"]
        ch = bar_chart([100 * d[k] for k in keys], [r"sequential", r"every 4 KiB", r"random"], [YES, CTRL, NO],
                       height=3.4, bar_w=1.4, gap=1.4, font_size=22, fmt_=lambda v: rf"{v:.0f}\%").move_to(DOWN * 0.3)
        cap = note(r"assigned model: \ 8 banks, \ 8 KiB rows, \ last row left open", font_size=18).next_to(ch, UP, buff=0.3)
        punch = label("row hits avoid a row switch; \\ full timing and scheduling still matter", font_size=24,
                      color=HEAD).to_edge(DOWN, buff=0.4)
        with self.voiceover(
            "The open row makes access history matter inside DRAM. This toy model has eight banks, fixed "
            "eight-kibibyte rows and a specified address-to-bank mapping, and leaves the last row open. <bookmark "
            "mark='a'/> Sequential line addresses give the first hit fraction. <bookmark mark='b'/> A four-kibibyte "
            "stride gives the second. <bookmark mark='c'/> Seeded random addresses give the third. These are "
            "simulated row-buffer hits, not measured cache hits on the host. <bookmark mark='d'/> A row hit can "
            "avoid closing and activating a different row, but real time also depends on bank parallelism, "
            "controller scheduling, bus transfers, refresh and timing constraints."
        ) as vo:
            self.play(FadeIn(head), FadeIn(cap), FadeIn(ch[0]))
            for mk, k in zip("abc", range(3)):
                if mk != 'a':
                    vo.wait_until(mk)
                self.play(GrowFromEdge(ch.bars[k], DOWN), FadeIn(ch.vals[k]), FadeIn(ch.names[k]))
                if mk == 'a':
                    vo.wait_until(mk)
            vo.wait_until("d")
            self.play(FadeIn(punch))
        self.wait(0.3)
        self.clear_scene()

    def beyond(self):
        with self.voiceover(
            "Memory interfaces and packaging change while the basic charge-storage idea remains. <bookmark "
            "mark='a'/> A common non-ECC DDR5 DIMM has two thirty-two-bit subchannels; widths, bank organizations "
            "and error-protection overhead depend on the device and module. <bookmark mark='b'/> High-bandwidth "
            "memory stacks dies near a processor and uses a wide interface, with details varying by HBM generation "
            "and package. Many accelerators use HBM; others use different memory systems. <bookmark mark='c'/> "
            "Systems with virtual memory translate virtual addresses to physical addresses and cache translation "
            "information in TLBs. Bare-metal and other addressing modes need not perform the same translation. The "
            "measured staircase motivates a translation investigation, but does not alone prove its causes. Part 32 "
            "develops those mechanisms."
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(B.row(D.chip(1.7), B.arrow(1.0), pix.cells([""] * 8, color=DATA, side=0.7), buff=0.6), r"wider, closer, and translated", HEAD),
                B.Panel(B.row(pix.over(pix.box(r"32 bits", DATA, 56, w=4), pix.box(r"32 bits", FUNC, 56, w=4), buff=0.25), B.arrow(), D.chip(1.9), buff=0.7), r"DDR5: two channels on one module", GREY_A),
                B.Panel(B.row(VGroup(*[RoundedRectangle(width=2.2, height=0.34, corner_radius=0.08, stroke_width=3, stroke_color=YES, fill_color=YES, fill_opacity=0.35) for _ in range(6)]).arrange(DOWN, buff=0.08), VGroup(*[Line(LEFT * 0.9, RIGHT * 0.9, stroke_width=4, color=HEAD) for _ in range(10)]).arrange(DOWN, buff=0.17), D.chip(2.3), buff=0.25), r"HBM: a stack of memory, beside the processor", YES),
                B.Panel(B.row(pix.mono("0x7ffd2a40", GREY_A, 64), B.arrow(), pix.mono("0x01f3ea40", CTRL, 64), buff=0.6), r"and every address is translated: Part 32", CTRL),
            ])
        self.clear_scene()
