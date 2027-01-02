from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

import numpy as np

from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs10.common import (BG, CODE, CORE_COLORS, CTRL, DATA, FUNC, HEAD, NO, PART, YES, load, mono)


class Gpu(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.shape()
        self.simt()
        self.job()

    def way_in(self):
        with self.voiceover(
            "You have to be at the stadium in ten minutes. You want a fast car. <bookmark mark='a'/> Now it's the "
            "day of the final, and fifty thousand people want to be there. <bookmark mark='b'/> Now you want long "
            "trains, and nobody minds if each one is a little slow. <bookmark mark='c'/> There are chips built "
            "like the car, and chips built like the trains."
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(picture("race_car > stadium"), r"one person, in a hurry"),
                B.Panel(picture("crowd_dots > stadium"), r"fifty thousand people"),
                B.Panel(B.row(D.locomotive(2.6), D.railcar(2.2), D.railcar(2.2), buff=0.12), r"now you want trains"),
                B.Panel(picture("race_car vs locomotive"), r"two ways to build a chip"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(8, r"GPUs in one chapter", r"What if you had ten thousand simple cores?", lit=(1999, 2006), extra=((1999, r"GeForce 256"), (2006, r"CUDA")), part=PART, said="Chapter eight. GPUs in one chapter.")

    # ------------------------------------------------------------------
    def shape(self):
        head = label(r"A different bargain", font_size=36).to_edge(UP, buff=0.35)
        cpu = VGroup()
        cb = RoundedRectangle(width=4.6, height=3.6, corner_radius=0.12, stroke_color=DATA, stroke_width=2)
        cores = VGroup(*[RoundedRectangle(width=1.7, height=1.3, corner_radius=0.08, stroke_color=DATA,
                                          fill_color=DATA, fill_opacity=0.25) for _ in range(4)]).arrange_in_grid(
            2, 2, buff=0.25).move_to(cb)
        cpu.add(cb, cores, label(r"a CPU: \ a few big cores", font_size=22, color=DATA).next_to(cb, UP, buff=0.15))
        cpu.add(label(r"out of order, \ predicted, \ deep caches: \\ each thread as fast as possible", font_size=18,
                      color=GREY_A).next_to(cb, DOWN, buff=0.15))
        gb = RoundedRectangle(width=4.6, height=3.6, corner_radius=0.12, stroke_color=YES, stroke_width=2)
        sms = VGroup()
        for k in range(16):
            sm = VGroup(*[Square(side_length=0.09, stroke_width=0, fill_color=YES, fill_opacity=0.8)
                          for _ in range(32)]).arrange_in_grid(4, 8, buff=0.03)
            sms.add(VGroup(RoundedRectangle(width=sm.width + 0.12, height=sm.height + 0.12, corner_radius=0.04,
                                            stroke_color=YES, stroke_width=1), sm))
        sms.arrange_in_grid(4, 4, buff=0.12).move_to(gb)
        gpu = VGroup(gb, sms, label(r"a GPU: \ thousands of simple lanes", font_size=22, color=YES).next_to(
            gb, UP, buff=0.15), label(r"warp scheduling, \ latency hiding: \\ throughput across many threads",
                                      font_size=18, color=GREY_A).next_to(gb, DOWN, buff=0.15))
        VGroup(cpu, gpu).arrange(RIGHT, buff=1.0).shift(DOWN * 0.15)
        nums = note(r"Nvidia H100 SXM \ (2022): \ 132 streaming multiprocessors, \ 16,896 FP32 lanes, \ 3.35 TB/s HBM \ "
                    r"(\textit{AI, Built} 17)", font_size=17).to_edge(DOWN, buff=0.2)
        with self.voiceover(
            (
            
            "A graphics processor makes the opposite bargain. <bookmark mark='a'/> An ordinary processor spends "
            "its transistors on making a few threads as fast as they can be: guessing ahead, reordering, and big "
            "caches. <bookmark mark='b'/> A GPU spends them on arithmetic. It has thousands of simple lanes, in "
            "groups called streaming multiprocessors. It doesn't try very hard to avoid waiting. It keeps tens of "
            "thousands of threads ready, and when one has to wait for memory, it runs another. <bookmark "
            "mark='c'/> One example, from 2022: Nvidia's H100 has a hundred and thirty-two of those groups, and "
            "nearly seventeen thousand lanes. Its memory delivers over three terabytes a second."
        )
        ) as vo:
            self.play(FadeIn(head), run_time=0.5)
            self.play(FadeIn(cpu), run_time=0.6)
            vo.wait_until('a')
            vo.wait_until("b")
            self.play(FadeIn(gpu))
            vo.wait_until("c")
            self.play(FadeIn(nums))
        self.wait(0.3)
        self.clear_scene()

    # ------------------------------------------------------------------
    def simt(self):
        self.ask(r"A warp of 32 threads reaches an \texttt{if}. \\ Half go each way. The time taken?",
                 [r"half", r"the same as one path", r"both paths, one after the other"], 2,
                 say="Thirty-two threads in a warp reach an if, and half go each way. How long does it take?",
                 reveal="Both paths, one after the other, with half the lanes idle each time.")
        head = label(r"SIMT: \ 32 threads, \ one instruction", font_size=34).to_edge(UP, buff=0.3)
        code = VGroup(mono("i = thread index;", 19), mono("if (x[i] > 0)", 19), mono("    y[i] = sqrt(x[i]);", 19),
                      mono("else", 19), mono("    y[i] = 0;", 19)).arrange(DOWN, aligned_edge=LEFT, buff=0.1)
        code.to_edge(LEFT, buff=0.7).shift(UP * 0.6)
        xs = [3, -1, 4, 1, -5, 9, 2, -6, 5, 3, -5, 8, 9, -7, 9, 3, 2, 3, -8, 4, 6, 2, -6, 4, 3, 3, 8, -3, 2, 7, 9, -5]
        lanes = VGroup(*[Square(side_length=0.22, stroke_color=GREY_C, stroke_width=1) for _ in xs]).arrange_in_grid(
            4, 8, buff=0.05).next_to(code, RIGHT, buff=1.2)
        ll = label(r"a warp: \ 32 lanes in lockstep", font_size=19, color=GREY_B).next_to(lanes, UP, buff=0.15)
        ifm = [x > 0 for x in xs]
        step1 = label(r"the warp runs the \texttt{if} branch, \ lanes with $x \le 0$ masked off", font_size=20,
                      color=YES)
        step2 = label(r"then the \texttt{else} branch, \ the others masked off", font_size=20, color=CTRL)
        steps = VGroup(step1, step2).arrange(DOWN, aligned_edge=LEFT, buff=0.2).next_to(VGroup(code, lanes), DOWN,
                                                                                         buff=0.6)
        cost = label(r"divergence: \ a warp takes the time of every path any of its lanes takes", font_size=23,
                     color=HEAD).to_edge(DOWN, buff=0.35)
        with self.voiceover(
            (
            "The programming model is called single instruction, multiple threads. <bookmark mark='a'/> You write "
            "the code for one thread, as if it ran alone, and launch thousands of copies, each with its own "
            "index. <bookmark mark='b'/> In this Nvidia-style example, the hardware groups them in warps of "
            "thirty-two, which share one instruction stream: at each step, the same instruction for all "
            "thirty-two lanes. <bookmark mark='c'/> So what happens at an if? Some lanes want one branch and some "
            "the other. The warp runs the first branch with the other lanes switched off, <bookmark mark='d'/> "
            "then the second branch with the first lanes switched off. <bookmark mark='e'/> This is the "
            "masked-execution picture of divergence. Actual scheduling, predication and reconvergence depend on "
            "the GPU; other vendors can use different subgroup widths."
        )
        ) as vo:
            self.play(FadeIn(head), run_time=0.5)
            self.play(FadeIn(code), run_time=0.6)
            vo.wait_until('a')
            vo.wait_until("b")
            self.play(FadeIn(lanes), FadeIn(ll))
            vo.wait_until("c")
            self.play(FadeIn(step1), *[lanes[k].animate.set_fill(YES if ifm[k] else GREY_E, 0.8)
                                       for k in range(32)], Indicate(code[2], color=YES))
            vo.wait_until("d")
            self.play(FadeIn(step2), *[lanes[k].animate.set_fill(CTRL if not ifm[k] else GREY_E, 0.8)
                                       for k in range(32)], Indicate(code[4], color=CTRL))
            vo.wait_until("e")
            self.play(FadeIn(cost))
        self.wait(0.3)
        self.clear_scene()


    # ------------------------------------------------------------------
    def job(self):
        with self.voiceover(
            (
            "So GPUs shine on a particular kind of work. <bookmark mark='a'/> The same arithmetic on millions of "
            "independent items: pixels, particles, the entries of a matrix. <bookmark mark='b'/> Memory read in "
            "wide, regular blocks, so that the thirty-two loads of a warp merge into a few cache lines. <bookmark "
            "mark='c'/> And matrix multiplication above all: modern GPUs have tensor cores that multiply small "
            "matrices in a single instruction, which is why they run the neural networks of AI, Built. <bookmark "
            "mark='d'/> The Job, as written, is the opposite: one long chain of lookups, each a scan whose length "
            "depends on the data. <bookmark mark='e'/> One GPU-friendly alternative is sorting words and counting "
            "the runs; hashing is another option, and Part 16 develops the sorting approach."
        )
        ) as vo:
            B.storyboard(self, vo, "abcde", [
                B.Panel(D.gpu_board(5.0), r"what is it good at?", HEAD),
                B.Panel(B.row(pix.box(r"$\times$", YES, 90, w=1.6, h=1.6), B.arrow(), pix.grid([[1] * 12] * 6, on=YES, side=0.38), buff=0.8), r"the same sum, on millions of items", YES),
                B.Panel(B.row(pix.over(B.say_("32", DATA, 130), label(r"loads", font_size=52, color=GREY_A), buff=0.2), B.arrow(), pix.cells([""] * 8, color=DATA, lit=range(8), side=0.8), buff=0.8), r"memory in wide, regular blocks", DATA),
                B.Panel(B.row(pix.grid([[1] * 4] * 4, on=CTRL, side=0.5), pix.math(r"\times", WHITE, 100), pix.grid([[1] * 4] * 4, on=FUNC, side=0.5), pix.math("=", WHITE, 100), pix.grid([[1] * 4] * 4, on=YES, side=0.5), buff=0.45), r"small matrices, in one instruction", CTRL),
                B.Panel(B.row(*[x for k in range(5) for x in (pix.box("", NO, 40, w=0.9 + 0.35 * ((k * 3) % 4), h=0.9), B.arrow(0.7, GREY_B))][:-1], buff=0.15), r"the Job: one long chain, each step its own length", NO),
                B.Panel(B.row(pix.cells(("a", "a", "a", "of", "the", "the"), colors=[DATA] * 3 + [CTRL] + [YES] * 2, side=1.1, size=48), B.arrow(), pix.cells(("3", "1", "2"), colors=[DATA, CTRL, YES], side=1.1, size=60), buff=0.6), r"so sort the words first, then count the runs", HEAD),
            ])
        self.clear_scene()
