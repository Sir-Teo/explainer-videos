from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

import numpy as np

from explainer.boards import picture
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
        self.way_in()
        self.idea()
        self.bundles()
        self.why()

    def way_in(self):
        with self.voiceover(
            "There are two ways to run a school trip. You can plan every minute at home, and hand the driver a "
            "sheet. <bookmark mark='a'/> Or you can send along a clever guide, who decides everything on the "
            "spot. <bookmark mark='b'/> The sheet costs almost nothing. The guide wants paying all day. <bookmark "
            "mark='c'/> Then the first bus is twenty minutes late. Which would you rather have?"
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(B.row(B.pic('clipboard', 2.5), B.arrow(), B.pic('bus', 2.6), buff=0.7), r"plan it all at home"),
                B.Panel(B.row(D.person(2.4, '#FFD166'), B.pic('compass', 2.1), buff=0.8), r"or decide on the spot"),
                B.Panel(B.row(B.named(B.pic('clipboard', 2.0), r'cheap', '#4CD98A', 54), B.named(B.row(D.person(2.0, '#FFD166'), D.coin_stack(6, 0.45), buff=0.3), r'paid all day', '#FF7A7A', 54), buff=1.6), r"one is cheap, one isn't"),
                B.Panel(B.row(B.pic('bus', 2.8), B.pic('clock', 2.1), B.say_(r'+20 min', '#FF7A7A', 100), buff=0.6), r"then the bus is late"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(10, r"The compiler's alternative: \ VLIW", r"What if the compiler did the scheduling?", lit=(1981, 2001), extra=((1981, r"Fisher: \ trace scheduling"), (2001, r"Itanium")), part=PART, said="Chapter ten. The compiler's alternative.")

    # ------------------------------------------------------------------
    def idea(self):
        with self.voiceover(
            
            "All this cleverness costs a lot of hardware. <bookmark mark='a'/> Rename four instructions at once, "
            "and each has to be compared with the others. Double the number, and you have roughly four times the "
            "comparisons. <bookmark mark='b'/> Every waiting instruction has to listen for its numbers. And if "
            "several are ready at once, somebody has to choose. <bookmark mark='c'/> So here's another idea. Let "
            "the compiler do the choosing, once, in advance. It packs instructions that can run together into one "
            "long word. That's VLIW: very long instruction word. <bookmark mark='d'/> The hardware still has "
            "plenty to do. But the decisions have moved."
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
            
            
            "Let's pack our six instructions by hand, up to four in a column. <bookmark mark='a'/> In the first "
            "column go the load, the test for the end, and the two steps forward. They all read the old values, "
            "so they don't get in each other's way. A real machine would have to promise that. <bookmark "
            "mark='b'/> The second column is empty. The load takes two cycles, and there's nothing else to do. "
            "<bookmark mark='c'/> Then the comparison and the jump. Three columns, and half of the twelve places "
            "are wasted. This is a sketch, not a finished program. But you can see the trouble: when the compiler "
            "finds nothing to do, the space stays empty."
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
            
            "So which is better: plan ahead, or decide on the day? <bookmark mark='a'/> A plan assumes that the "
            "load takes two cycles. Sometimes it takes sixty, and then everything waits. <bookmark mark='b'/> "
            "Many branches depend on the data, and the compiler can't see the data. It needs tricks to get round "
            "that. <bookmark mark='c'/> A plan made for one chip can be a poor one for the next. <bookmark "
            "mark='d'/> Itanium was the big attempt, in 2001. It had clever tricks for all of this, and it still "
            "ran into trouble, technical and commercial. <bookmark mark='e'/> But where the work is regular, as "
            "in processing sound or in AI chips, planning ahead works very well."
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
