from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

import numpy as np

from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs10.common import (BG, CODE, CORE_COLORS, CTRL, DATA, FUNC, HEAD, NO, PART, YES, load, mono,
                                   timeline)


class Frontier(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.thin_air()
        self.open()

    def way_in(self):
        with self.voiceover(
            "Why is the school closed tomorrow? Anna says so because Ben told her. And Ben? He says so because "
            "Anna told him. <bookmark mark='a'/> Nobody saw a notice. Nobody rang the school. <bookmark "
            "mark='b'/> The story holds itself up, going round and round. <bookmark mark='c'/> People who write "
            "the rules for computer memory worry about numbers that appear in just that way."
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(picture("p1 <> p1"), r"she heard it from him"),
                B.Panel(picture("!megaphone"), r"nobody checked"),
                B.Panel(picture("cycle3"), r"a story holding itself up"),
                B.Panel(B.row(D.chip(2.2), B.arrow(), B.say_(r'42 ?', '#FFD166', 150), buff=0.7), r"a number from nowhere?"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(15, r"Frontier: \ thin air, \ stealing, \ dark silicon", r"What is still unknown about parallel machines?", lit=(2011, 2017), extra=((2011, r"C/C++11 formalised"), (2017, r"promising semantics")), part=PART, said="Chapter fifteen. The frontier.")

    # ------------------------------------------------------------------
    def thin_air(self):
        self.ask(r"Relaxed C++ atomics. \\ Can a value appear ``out of thin air''?", [r"no: the standard forbids it",
                 r"nobody can yet state a rule that cleanly forbids it"], 1,
                 say="With relaxed atomics, could a program read a value that nothing ever wrote?",
                 reveal="Every real processor would refuse, but nobody has yet written a rule that forbids it without "
                        "forbidding useful optimizations too.")
        fr = load("frontier")["lb"]
        head = label(r"Values out of thin air", font_size=36).to_edge(UP, buff=0.3)
        t0 = timeline(["r1 = x", "y = r1"], CORE_COLORS[0], -3.2, 1.6, dx=1.8)
        t1 = timeline(["r2 = y", "x = r2"], CORE_COLORS[1], -3.2, 0.8, dx=1.8)
        n0 = label(r"thread 0", font_size=20, color=CORE_COLORS[0]).next_to(t0, LEFT, buff=0.3)
        n1 = label(r"thread 1", font_size=20, color=CORE_COLORS[1]).next_to(t1, LEFT, buff=0.3)
        init = label(r"$x = y = 0$; \ each thread copies one into the other", font_size=20, color=GREY_B).next_to(
            VGroup(t0, t1), RIGHT, buff=0.5)
        cycle = VGroup(
            Arrow(t0[0].get_right(), t0[1].get_left(), buff=0.02, color=DATA, stroke_width=2),
            CurvedArrow(t0[1].get_bottom(), t1[0].get_top(), angle=-0.3, color=NO, stroke_width=2),
            Arrow(t1[0].get_right(), t1[1].get_left(), buff=0.02, color=CTRL, stroke_width=2),
            CurvedArrow(t1[1].get_right(), t0[0].get_top(), angle=PI * 0.75, color=NO, stroke_width=2),
        )
        cycle_note = label(r"toy circular justification; \ guessed value 42", font_size=17, color=NO).move_to(
            LEFT * 2.3 + UP * 2.9)
        sc = ", ".join(f"({a}, {b})" for a, b in fr["sc"])
        spec = ", ".join(f"({a}, {b})" for a, b in fr["speculative"])
        res = VGroup(
            label(rf"every interleaving, \ in order: \ $(r_1, r_2) \in \{{{sc}\}}$", font_size=22, color=YES),
            label(r"toy rule: \ expose a guessed store before confirming its source load",
                  font_size=22, color=GREY_A),
            wrapped_label(rf"guess 42, \ store it early, \ the other thread loads 42, \ copies it back: \ the guess "
                          rf"``confirms'' itself: \ $\{{{spec}\}}$", 12.0, font_size=22, color=NO),
            wrapped_label(r"C++ discourages circular values; \ this toy enumerator is not a language model or "
                          r"ordinary hardware speculation", 12.0, font_size=22, color=HEAD),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.3).next_to(VGroup(n1, t1), DOWN, buff=0.6).to_edge(LEFT, buff=0.6)
        with self.voiceover(
            (
            "A subtle research problem concerns causal cycles in language memory models. <bookmark mark='a'/> "
            "Here x and y are initially zero, and all shared accesses mean relaxed atomic accesses. One thread "
            "loads x and stores that value to y; the other loads y and copies it to x. <bookmark mark='b'/> Every "
            "ordinary program-order interleaving keeps both values zero. <bookmark mark='c'/> Now consider a "
            "deliberately permissive toy model that exposes a guessed store before confirming its source load. "
            "This is stronger than ordinary internal value prediction. <bookmark mark='d'/> A guess of forty-two "
            "can circulate through both threads and confirm itself. Our enumerator checks the candidate values "
            "zero, one and forty-two; it illustrates the circular justification, not a complete language "
            "semantics. <bookmark mark='e'/> Such out-of-thin-air cycles are discouraged by the C++ standard. "
            "Conventional processors do not publish unconfirmed speculative store values this way. The difficult "
            "question is how to specify causality precisely while preserving valid compiler transformations."
        )
        ) as vo:
            self.play(FadeIn(head), run_time=0.5)
            self.play(FadeIn(t0), FadeIn(t1), FadeIn(n0), FadeIn(n1), FadeIn(init), run_time=0.6)
            vo.wait_until('a')
            for mk, r in zip("bcde", res):
                vo.wait_until(mk)
                self.play(FadeIn(r, shift=RIGHT * 0.1))
                if mk == "d":
                    self.play(Create(cycle), FadeIn(cycle_note), run_time=0.8)
        self.wait(0.3)
        self.clear_scene()



    # ------------------------------------------------------------------
    def open(self):
        with self.voiceover(
            (
            
            "How little energy could a computation use? <bookmark mark='a'/> One way down is to run circuits "
            "close to the voltage where they barely switch. They use less, but they're slow, and easily upset by "
            "noise. <bookmark mark='b'/> Another is to build a circuit for one task only, and skip everything a "
            "general processor carries along. <bookmark mark='c'/> A third is to stack memory on top of logic, so "
            "the signals have less far to go. Getting the heat out is then harder. <bookmark mark='d'/> And "
            "there's a floor. Wiping one unknown bit must give off a little heat, at least three times ten to the "
            "minus twenty-one joules at room temperature. That's called Landauer's bound. <bookmark mark='e'/> "
            "Could you compute without wiping anything? In principle, yes. People study circuits that can run "
            "backwards. They don't break the bound. They avoid the erasing, and sooner or later something has to "
            "be wiped."
        )
        ) as vo:
            B.storyboard(self, vo, "abcde", [
                B.Panel(B.row(D.chip(2.2), B.pic("power_cut", 2.2), pix.math("?", HEAD, 180), buff=0.8), r"how little energy could it take?", HEAD),
                B.Panel(B.row(pix.math(r"V \downarrow", YES, 170), B.named(B.pic("clock", 1.7), r"slower", NO, 50), B.named(B.pic("stream", 1.7), r"noisier", NO, 50), buff=0.9), r"a lower voltage, at a price", GREY_A),
                B.Panel(B.row(D.chip(2.2, DATA), B.arrow(), pix.box(r"one job", DATA, 76), buff=0.8), r"circuits that do one job", DATA),
                B.Panel(B.row(pix.over(*[pix.box(t, c, 50, w=4.6, h=0.8) for t, c in ((r"memory", DATA), (r"memory", DATA), (r"logic", CTRL))], buff=0.12), B.pic("thermometer", 2.4), buff=1.0), r"stack them: shorter wires, harder cooling", GREY_A),
                B.Panel(B.row(pix.cells(("?",), color=FUNC, side=1.3, size=72), B.arrow(), pix.cells(("0",), color=FUNC, side=1.3, size=72), pix.math(r"kT\ln 2", FUNC, 140), buff=0.7), r"the least heat to erase one unknown bit", FUNC),
                B.Panel(B.row(pix.box(r"input", DATA, 70), pix.math(r"\rightleftarrows", HEAD, 150), pix.box(r"output", YES, 70), buff=0.6), r"or erase nothing: reversible computing", HEAD),
            ])
        self.clear_scene()
