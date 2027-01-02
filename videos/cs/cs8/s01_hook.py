from __future__ import annotations

import numpy as np

from explainer import storyboard as B
from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs8.common import (BG, CODE, COST, CTRL, DATA, FUNC, HEAD, INF, NO, PART, YES, OooChart, bar_chart,
                                  fmt, load, phase_legend)


SHOWN = slice(3, 12)        # the load, the add that needs it and what stands behind them, big enough to read


def big_chart(d):
    """Instructions 4 to 12 of the program, each with its number; time is the whole program's."""
    tl = [{**u, "text": f"{k + 4} {u['text']}"} for k, u in enumerate(d["timeline"][SHOWN])]
    ch = OooChart(tl, cw=0.099, ch=0.56, label_width=4.6, label_size=29, c0=0, c1=d["cycles"],
                  heads_every=10, head_size=28)
    for m in ch.commits:
        m.stretch_to_fit_width(ch.cw)       # one cycle wide
    return ch


class Hook(WatchScene):
    def construct(self):
        self.in_line()
        self.waiting()
        self.overtake()
        self.title(PART)

    def in_line(self):
        with self.voiceover(
            "You're in the queue at a supermarket with one bottle of milk. <bookmark mark='a'/> The person at the "
            "front needs a price check, and someone has walked off to find it. Nobody moves. You have your money "
            "ready, and you wait. <bookmark mark='b'/> A processor stands in that queue all day long. One "
            "instruction needs a number from far away in memory. The ones behind it have everything they need, "
            "and they wait too. <bookmark mark='c'/> So a modern chip does what no shop would dare to do. It lets "
            "the ready ones go first, and then makes it look as if nobody ever jumped the queue."
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(picture("bottle > p5/1"), r"one bottle of milk, and a long wait"),
                B.Panel(picture("p1 > magnifier > price_tag"), r"one person holds up everybody"),
                B.Panel(picture("chip > hourglass"), r"a chip waits in line too"),
                B.Panel(picture("shuffle > chip"), r"let the ready ones go first"),
            ])
        self.clear_scene()

    # ------------------------------------------------------------------
    def waiting(self):
        d = load("hook")["miss"]["in order"]
        head = label("In order: \\ when one waits, the rest wait", font_size=40).to_edge(
            UP, buff=0.3)
        ch = big_chart(d)
        ch.move_to(DOWN * 0.1)
        leg = phase_legend(font_size=28).to_edge(DOWN, buff=0.25)
        lw = ch.rows[1]
        miss = label(r"a cache miss: \ 60 cycles", font_size=32, color=INF).next_to(ch.bars[1], UP, buff=0.06)
        total = label(rf"{d['cycles']} cycles", font_size=72, color=NO).move_to([ch.bars[1].get_center()[0], ch.rows[6].get_center()[1], 0])
        with self.voiceover(
            "One slow instruction can hold up a queue of others that don't need it. Here is a short program on a "
            "processor that must start its instructions in order. Each row is an instruction; time runs to the "
            "right. <bookmark mark='a'/> The fifth one loads a value that isn't in the cache, and in this model "
            "that takes sixty cycles. <bookmark mark='b'/> The next add needs that value, so it waits. <bookmark "
            "mark='c'/> Several of the instructions behind it don't need the value at all. They have inputs of "
            "their own to wait for, but nothing here may pass the waiting add, so their useful work waits too. "
            "<bookmark mark='d'/> Eighty-one cycles, for sixteen instructions, setup and halt included. Could the "
            "ready ones have gone round?"
        ) as vo:
            self.play(FadeIn(head), FadeIn(ch.heads), LaggedStart(*[FadeIn(r) for r in ch.rows], lag_ratio=0.05))
            self.play(FadeIn(leg), LaggedStart(*[FadeIn(VGroup(ch.bars[i], ch.commits[i])) for i in range(1)],
                                               lag_ratio=0.2))
            vo.wait_until("a")
            self.play(FadeIn(VGroup(ch.bars[1], ch.commits[1])), Indicate(lw, color=INF), FadeIn(miss))
            vo.wait_until("b")
            self.play(FadeIn(VGroup(ch.bars[2], ch.commits[2])))
            vo.wait_until("c")
            self.play(LaggedStart(*[FadeIn(VGroup(ch.bars[i], ch.commits[i])) for i in range(3, ch.n)],
                                  lag_ratio=0.15), run_time=2.0)
            vo.wait_until("d")
            self.play(FadeIn(total))
        self.wait(0.3)
        self.play(FadeOut(VGroup(head, leg, ch, miss, total)))

    # ------------------------------------------------------------------
    def overtake(self):
        d = load("hook")["miss"]["out of order"]
        head = label("Out of order: \\ what is ready can start", font_size=40).to_edge(
            UP, buff=0.25)
        ch = big_chart(d)
        ch.move_to(UP * 0.1)
        total = VGroup(label(rf"in order: \ {load('hook')['miss']['in order']['cycles']} cycles", font_size=36, color=NO),
                       label(rf"out of order: \ {d['cycles']} cycles", font_size=36, color=YES)
                       ).arrange(RIGHT, buff=1.4).to_edge(DOWN, buff=0.35)
        keys = VGroup(label(r"the independent work runs \textit{during} the miss", font_size=34, color=FUNC),
                      label("results retire in program order", font_size=34, color=YES))
        for m in keys:
            m.to_edge(DOWN, buff=0.4)
        with self.voiceover(
            
            "Now let the ready ones go. <bookmark mark='a'/> The load still misses, and the add that needs it "
            "still waits. But the instructions behind them start as soon as their own inputs arrive, while the "
            "miss is still going on. <bookmark mark='b'/> Finished results wait their turn, and are handed over "
            "in the original order, shown in blue, so the program can never tell. <bookmark mark='c'/> Seventy "
            "cycles instead of eighty-one, for the same sixteen instructions. All that changed is who may go "
            "first, and how many can stand waiting."
        ) as vo:
            self.play(FadeIn(head))
            self.play(FadeIn(ch.heads), LaggedStart(*[FadeIn(r) for r in ch.rows], lag_ratio=0.04))
            vo.wait_until("a")
            self.play(LaggedStart(*[FadeIn(b) for b in ch.bars], lag_ratio=0.08), run_time=2.0)
            self.play(FadeIn(keys[0]))
            vo.wait_until("b")
            self.play(LaggedStart(*[FadeIn(c) for c in ch.commits], lag_ratio=0.08), FadeOut(keys[0]), FadeIn(keys[1]))
            vo.wait_until("c")
            self.play(FadeOut(keys[1]), FadeIn(total))
        self.wait(0.3)
        self.clear_scene()
