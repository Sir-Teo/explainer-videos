from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

import numpy as np

from explainer.cs import *  # noqa: F403
from videos.cs.cs8.common import (BG, CODE, COST, CTRL, DATA, FUNC, HEAD, HIST, INF, KIND_COLOR, NO, PART, YES, box,
                                  fmt, load, mono)

KINDS = ["branch", "load", "branch", "alu", "alu", "jump"]


def bundle_grid(starts, ops, width, cycles, cw=2.4, ch=0.55, trips=1, ii=None, font_size=15):
    """VLIW bundles: one column per cycle (a long instruction word), one row per slot; ``trips`` copies of the loop
    body, each started ``ii`` cycles after the last (software pipelining)."""
    g = VGroup()
    g.cells = VGroup()
    frame = VGroup()
    for c in range(cycles):
        for w in range(width):
            frame.add(Rectangle(width=cw, height=ch, stroke_color=GREY_D, stroke_width=1).move_to([c * cw, -w * ch, 0]))
    g.add(frame)
    g.frame = frame
    used: dict[int, int] = {}
    trip_cols = [YES, DATA, CTRL, INF]
    for k in range(trips):
        off = (ii or 0) * k
        for i, t in enumerate(starts):
            c = t + off
            if c >= cycles:
                continue
            slot = used.get(c, 0)
            used[c] = slot + 1
            col = KIND_COLOR[KINDS[i]] if trips == 1 else trip_cols[k % 4]
            r = Rectangle(width=cw * 0.94, height=ch * 0.84, stroke_width=0, fill_color=col, fill_opacity=0.45)
            txt = Text(ops[i], font="DejaVu Sans Mono", font_size=font_size, color=WHITE)
            if txt.width > cw * 0.9:
                txt.width = cw * 0.9
            cell = VGroup(r, txt.move_to(r)).move_to([c * cw, -slot * ch, 0])
            g.cells.add(cell)
    g.nops = VGroup()
    for c in range(cycles):
        for w in range(used.get(c, 0), width):
            t = Text("nop", font="DejaVu Sans Mono", font_size=font_size, color=GREY_D).move_to([c * cw, -w * ch, 0])
            g.nops.add(t)
    g.add(g.cells, g.nops)
    return g


class Vliw(WatchScene):
    def construct(self):
        self.card()
        self.idea()
        self.bundles()
        self.why()

    def card(self):
        self.chapter(10, r"The compiler's alternative: \ VLIW", r"What if the compiler did the scheduling?", lit=(1981, 2001), extra=((1981, r"Fisher: \ trace scheduling"), (2001, r"Itanium")), part=PART, said="Chapter ten. The compiler's alternative.")

    # ------------------------------------------------------------------
    def idea(self):
        with self.voiceover(
            "Dynamic scheduling spends hardware on dependency checking, wakeup and selection. <bookmark mark='a'/> "
            "A straightforward W-wide rename stage compares destinations and sources within the incoming group, "
            "giving a quadratic family of comparisons. Implementations can organize that logic differently. "
            "<bookmark mark='b'/> Waiting instructions must learn when their operands become available, and ready "
            "operations must compete for resources. <bookmark mark='c'/> Very Long Instruction Word designs move "
            "more scheduling decisions into the compiler, which places operations into explicit issue groups. "
            "<bookmark mark='d'/> The hardware still decodes, executes and handles the ISA's timing, memory and "
            "exception rules. Some designs retain interlocks, caches and variable-latency operations. Static "
            "scheduling changes where decisions are made; it does not eliminate every hardware scheduling or "
            "correctness mechanism."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.row(D.chip(2.2), D.price_tag("$$$", 1.8, NO), buff=1.0), r"scheduling in hardware is expensive", HEAD),
                B.Panel(B.row(pix.ring(6, 1.6, chords=[(0, 2), (0, 3), (0, 4), (1, 3), (1, 4), (1, 5), (2, 4), (2, 5), (3, 5)], color=CTRL), pix.math(r"W^2", CTRL, 190), buff=1.2), r"compare every pair, every cycle", CTRL),
                B.Panel(B.row(*[pix.box(t, c, 46) for t, c in ((r"ready", YES), (r"waiting", GREY_C), (r"ready", YES))], B.arrow(), pix.box(r"oldest first", INF, 54), buff=0.4), r"wake the ready ones, and choose", FUNC),
                B.Panel(B.row(pix.box(r"compiler", HEAD, 58), B.arrow(), pix.cells((r"$+$", r"$\times$", r"load", r"branch"), colors=[DATA, FUNC, YES, CTRL], side=1.6, size=48), buff=0.6), r"VLIW: the compiler packs them side by side", HEAD),
                B.Panel(B.row(pix.box(r"when?", HEAD, 60), B.arrow(), pix.over(pix.box(r"compiler", YES, 50, w=3), pix.box(r"hardware", DATA, 50, w=3), buff=0.3), buff=0.7), r"the decisions move; they do not vanish", GREY_A),
            ])
        self.clear_scene()

    # ------------------------------------------------------------------
    def bundles(self):
        self.ask(r"In a VLIW machine, \\ who finds the operations that can run together?", [r"the hardware",
                 r"the compiler"], 1,
                 say="In a very long instruction word machine, who finds the operations that can run together?",
                 reveal="The compiler, ahead of time. The hardware just does what each bundle says.")
        d = load("vliw")
        head = label("Fixed-path scheduling illustration: \\ four start slots", font_size=32).to_edge(UP, buff=0.3)
        ops = [o.split("#")[0].strip() for o in d["ops"]]
        g = bundle_grid(d["start"], ops, d["width"], d["block_cycles"], cw=3.0, ch=0.6, font_size=17).move_to(UP * 0.5)
        heads = VGroup(*[label(rf"bundle {c}", font_size=20, color=GREY_B).next_to(g.frame[c * d['width']], UP,
                                                                                   buff=0.15)
                         for c in range(d["block_cycles"])])
        facts = VGroup(
            label(rf"{d['block_cycles']} cycles a trip \ (the pipeline: 7); \ {d['nops']} of {d['slots']} slots are "
                  r"\texttt{nop}", font_size=24, color=HEAD),
            label(r"bundle 1 is empty: \ the load needs two cycles, \ and nothing else is ready", font_size=24,
                  color=GREY_A),
        ).arrange(DOWN, buff=0.2).to_edge(DOWN, buff=0.6)
        with self.voiceover(
            "Use the six-operation mismatched-length path as a scheduling illustration with four start slots. This "
            "is not an executable VLIW translation of the whole search. <bookmark mark='a'/> Under the chart's "
            "same-bundle read-before-write convention, the load and table-end test read old register versions while "
            "the increments produce later versions. That convention must be part of a real target's semantics. "
            "<bookmark mark='b'/> With a two-cycle load and these fixed data dependencies, the comparison cannot "
            "start in the next cycle, leaving an empty bundle in this candidate schedule. <bookmark mark='c'/> The "
            "displayed operations occupy three cycles and six of twelve slots. Actual exits, multiple control "
            "operations in a bundle, safe early loads and side effects need a complete control and guard policy "
            "before this could replace the original program."
        ) as vo:
            self.play(FadeIn(head), FadeIn(g.frame), FadeIn(heads))
            vo.wait_until("a")
            first = [c for c in g.cells if abs(c.get_x() - g.frame[0].get_x()) < 0.1]
            self.play(LaggedStart(*[FadeIn(c) for c in first], lag_ratio=0.2))
            vo.wait_until("b")
            mid = [n for n in g.nops if abs(n.get_x() - g.frame[d["width"]].get_x()) < 0.1]
            self.play(FadeIn(VGroup(*mid)))
            vo.wait_until("c")
            rest = [c for c in g.cells if c not in first]
            self.play(LaggedStart(*[FadeIn(c) for c in rest], lag_ratio=0.2), FadeIn(VGroup(*[n for n in g.nops
                                                                                               if n not in mid])))
            self.play(FadeIn(facts))
        self.wait(0.3)
        self.clear_scene()


    # ------------------------------------------------------------------
    def why(self):
        def lanes(rows, w=0.62, h=0.42):
            # instructions as bars in time: each row is (start, length, colour)
            n = max(a + b for a, b, _ in rows)
            return VGroup(*[Rectangle(width=w * b, height=h, stroke_width=0, fill_color=c, fill_opacity=0.9).move_to([w * (a + b / 2 - n / 2), -0.58 * k, 0]) for k, (a, b, c) in enumerate(rows)])
        with self.voiceover(
            "Static and dynamic scheduling make different trade-offs. <bookmark mark='a'/> Cache misses and "
            "variable execution times can invalidate a compiler's preferred timing. Depending on the ISA, "
            "interlocks or other mechanisms preserve correctness, sometimes by stalling. <bookmark mark='b'/> "
            "Data-dependent branches require control flow, predication, speculation or guarded schedules; a "
            "compiler need not know every runtime outcome in advance. <bookmark mark='c'/> A schedule tuned for one "
            "implementation can perform poorly on another. <bookmark "
            "mark='d'/> Itanium's EPIC approach included features such as predication and advanced loads and faced "
            "several commercial and technical challenges. One simple bundle chart cannot explain its whole history. "
            "<bookmark mark='e'/> VLIW remains useful in some DSPs and accelerators, where workload knowledge and "
            "implementation choices can make static scheduling attractive, even when real systems still contain "
            "caches or variable-latency events."
        ) as vo:
            B.storyboard(self, vo, "abcde", [
                B.Panel(B.row(D.blueprint(2.4), label(r"or", font_size=60, color=GREY_B), D.person(2.2, HEAD), buff=1.0), r"plan ahead, or decide on the day?", HEAD),
                B.Panel(lanes([(0, 2, DATA), (0, 7, NO), (7, 2, GREY_B), (7, 2, GREY_B)]), r"one cache miss spoils the plan", NO),
                B.Panel(B.row(B.pic("two_paths", 2.6), B.pic("dice", 2.0), buff=1.0), r"some branches are only known at run time", NO),
                B.Panel(B.row(D.chip(1.4), pix.tick(0.9), D.chip(2.2, COST), pix.math("?", HEAD, 150), buff=0.7), r"tuned for one chip, slow on the next", NO),
                B.Panel(B.row(pix.box(r"Itanium", HIST, 80), label(r"2001", font_size=100, color=GREY_A), buff=0.9), r"the big attempt, with many troubles", HIST),
                B.Panel(B.row(B.named(B.pic("wave", 1.8), r"signals", YES, 48), B.named(D.gpu_board(3.0), r"accelerators", YES, 48), buff=1.6), r"still useful where the work is predictable", YES),
            ])
        self.clear_scene()
