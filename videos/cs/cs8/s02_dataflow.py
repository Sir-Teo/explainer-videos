from __future__ import annotations

import numpy as np

from explainer import storyboard as B
from explainer.boards import picture
from explainer.industry import draw as D
from explainer.cs import *  # noqa: F403
from videos.cs.cs8.common import (BG, CODE, COST, CTRL, DATA, FUNC, HEAD, INF, KIND_COLOR, NO, PART, YES, dag_figure,
                                  fmt, load, mono, slot_grid)

SCAN = ["scan:  beq  a2, s1, insert   # every entry looked at?",
        "       lw   t1, 4(t0)        # this entry's length",
        "       bne  t1, a1, next     # not the word's length: skip it",
        "next:  addi t0, t0, 12       # the next entry",
        "       addi a2, a2, 1",
        "       j    scan"]


class Dataflow(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.loop()
        self.graph()
        self.widths()
        self.bounds()

    def way_in(self):
        with self.voiceover(
            "Thirty people turn up to help you bake one birthday cake. <bookmark mark='a'/> One weighs the flour, "
            "one cracks the eggs, one lights the candles. Great. <bookmark mark='b'/> But the cake is in the oven "
            "for forty minutes, and nobody can ice it until it's cooled. <bookmark mark='c'/> However many "
            "helpers you have, there's a time you can't beat. How do you find it, for a program?"
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(B.row(B.people(30, '#5AC8FA', h=0.7, cols=10), VGroup(Rectangle(width=2.6, height=1.3, stroke_width=0, fill_color='#C98B5A', fill_opacity=1), Rectangle(width=2.6, height=0.4, stroke_width=0, fill_color='#FFE3EC', fill_opacity=1).shift(UP * 0.65), *[VGroup(Rectangle(width=0.1, height=0.5, stroke_width=0, fill_color='#5AC8FA', fill_opacity=1), Ellipse(width=0.14, height=0.24, stroke_width=0, fill_color='#FFD166', fill_opacity=1).shift(UP * 0.38)).move_to([x, 1.2, 0]) for x in (-0.8, 0, 0.8)]), buff=0.9), r"thirty helpers, one cake"),
                B.Panel(B.row(D.sack(1.7), Ellipse(width=1.0, height=1.35, color='#F2E6D0', fill_opacity=1), VGroup(Rectangle(width=0.35, height=1.4, stroke_width=0, fill_color='#5AC8FA', fill_opacity=1), Ellipse(width=0.35, height=0.6, stroke_width=0, fill_color='#FFD166', fill_opacity=1).shift(UP * 1.05)), buff=1.0), r"small jobs, all at once"),
                B.Panel(B.row(B.pic('thermometer', 2.3), B.pic('hourglass', 2.3), B.say_(r'40 min', '#FF7A7A', 120), buff=0.7), r"but the oven won't hurry"),
                B.Panel(B.row(B.pic('code_page', 2.4), B.arrow(), B.pic('clock', 2.3), B.say_(r'?', '#FFD166', 140), buff=0.7), r"what can't a program beat?"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(1, r"The dataflow limit", "What do explicit dependencies and resources permit?", lit=(1966, 1974), extra=((1966, r"Graham's bound"), (1974, r"Dennis's dataflow machine")), part=PART, said="Chapter one. The dataflow limit.")

    # ------------------------------------------------------------------
    def loop(self):
        head = label(r"The loop where the Job spends its time", font_size=36).to_edge(UP, buff=0.35)
        code = VGroup(*[mono(s, 20) for s in SCAN]).arrange(DOWN, aligned_edge=LEFT, buff=0.14).move_to(UP * 0.6)
        facts = VGroup(
            label("six instructions: \\ the mismatched-length fast path", font_size=24, color=GREY_A),
            label("pipeline: \\ 7 steady-state cycles; \\ warm correct prediction", font_size=24, color=NO),
            label("question: how fast under the stated oracle model?", font_size=26, color=HEAD),
        ).arrange(DOWN, buff=0.22).to_edge(DOWN, buff=0.45)
        with self.voiceover(
            
            "Here is the loop where the Job spends its life: looking down a list for a word. This is what it does "
            "when the lengths don't match. <bookmark mark='a'/> Six instructions. Are we at the end? Load a "
            "length, compare it, move two pointers on, and jump back. <bookmark mark='b'/> The pipeline from Part "
            "7 needs seven cycles for that, when every guess is right. One of them is a wasted bubble. <bookmark "
            "mark='c'/> Now pretend we know the whole path in advance, and every address in memory. Then only one "
            "thing can hold an instruction up: waiting for a number that another one is still making. How fast "
            "could it go?"
        ) as vo:
            self.play(FadeIn(head), LaggedStart(*[FadeIn(c) for c in code], lag_ratio=0.15))
            vo.wait_until("a")
            self.play(FadeIn(facts[0]))
            vo.wait_until("b")
            self.play(FadeIn(facts[1]))
            vo.wait_until("c")
            self.play(FadeIn(facts[2]))
        self.wait(0.3)
        self.clear_scene()

    # ------------------------------------------------------------------
    def graph(self):
        d = load("dataflow")
        head = label(r"Four trips as a dataflow graph", font_size=36).to_edge(UP, buff=0.3)
        g = dag_figure(d, dx=1.55, dy=0.62, font_size=15).move_to(DOWN * 0.1)
        T = max(d["asap"][i] for i in g.nodes) + 1
        x0 = min(n.get_x() for n in g.nodes.values())
        axis = VGroup(*[label(rf"cycle {t}", font_size=18, color=GREY_B).move_to([x0 + t * 1.55, -2.75, 0])
                        for t in range(T)])
        leg = VGroup(*[VGroup(Square(side_length=0.2, stroke_width=0, fill_color=c, fill_opacity=0.8),
                              label(t, font_size=17, color=GREY_A)).arrange(RIGHT, buff=0.1)
                       for t, c in ((r"load", KIND_COLOR["load"]), (r"branch", KIND_COLOR["branch"]),
                                    (r"arithmetic", KIND_COLOR["alu"]))]).arrange(RIGHT, buff=0.4)
        jumps = note("(four register-independent jumps; \\ path supplied by the oracle)", font_size=18)
        foot = VGroup(leg, jumps).arrange(RIGHT, buff=0.8).to_edge(DOWN, buff=0.15)
        trips = VGroup()
        for k in range(4):
            trips.add(VGroup(*[g.nodes[i] for i in range(6 * k, 6 * k + 6) if i in g.nodes]))
        cp = d["critical"]
        cp_len = d["asap"][cp[-1]] + d["nodes"][cp[-1]]["lat"]
        crit = label(rf"the critical path: \ {cp_len} cycles, \ through \texttt{{addi t0, t0, 12}}", font_size=26,
                     color=HEAD).next_to(head, DOWN, buff=0.12)
        with self.voiceover(
            
            "Every dot is an instruction. An arrow means: this one makes a number that that one needs. <bookmark "
            "mark='a'/> Here are four trips round the loop. Each dot starts as early as it possibly can, on a "
            "machine with no limits. A load takes two cycles, and everything else takes one. <bookmark mark='b'/> "
            "To load a length you need its address, and to compare it you need the length. <bookmark mark='c'/> "
            "The address for the next trip is ready one cycle after this one. <bookmark mark='d'/> Now find the "
            "longest chain. It takes six cycles, and no machine can beat that, unless it changes the rules. Doing "
            "one thing at a time, in order, takes twenty-eight."
        ) as vo:
            self.play(FadeIn(head), FadeIn(foot))
            self.play(FadeIn(axis), LaggedStart(*[FadeIn(t) for t in trips], lag_ratio=0.4), run_time=2.5)
            vo.wait_until("a")
            vo.wait_until("b")
            self.play(Create(g.edge_group), run_time=2.0)
            vo.wait_until("c")
            chain = VGroup(*[g.nodes[6 * k + 3] for k in range(4)])
            self.play(LaggedStart(*[Indicate(n, color=HEAD, scale_factor=1.15) for n in chain], lag_ratio=0.3))
            vo.wait_until("d")
            self.play(Create(g.critical), run_time=1.5)
            self.play(FadeIn(crit))
        self.wait(0.3)
        self.clear_scene()

    # ------------------------------------------------------------------
    def widths(self):
        d = load("dataflow")
        head = label(r"A machine of width $W$: \ $W$ slots a cycle", font_size=36).to_edge(UP, buff=0.3)
        rows = [("1", d["widths"]["1"]["cycles"]), ("2", d["widths"]["2"]["cycles"]),
                ("4", d["widths"]["4"]["cycles"]), ("8", d["widths"]["8"]["cycles"]),
                (r"$\infty$", d["widths"]["inf"]["cycles"]), (r"in order, \ 1 wide", d["in_order"]["cycles"])]
        table = VGroup()
        for w, c in rows:
            table.add(VGroup(label(rf"width {w}" if "order" not in w else w, font_size=22, color=GREY_A),
                             label(rf"{c} cycles", font_size=22, color=HEAD)).arrange(RIGHT, buff=0.4))
        table.arrange(DOWN, aligned_edge=RIGHT, buff=0.12).to_corner(DR, buff=0.4)
        grids = {}
        for key in ("1", "2", "4", "8"):
            w = int(key)
            cw = 0.5 if w == 1 else 0.8
            gr = slot_grid(d, d["widths"][key]["start"], w, cw=cw, ch=0.5, font_size=14)
            gr.move_to(UP * 0.3).to_edge(LEFT, buff=0.5)
            grids[key] = gr
        cap = {k: label(rf"width {k}: \ {d['widths'][k]['cycles']} cycles", font_size=26, color=HEAD) for k in grids}
        for k, c in cap.items():
            c.next_to(grids[k], DOWN, buff=0.3).align_to(grids[k], LEFT)
        with self.voiceover(
            
            "Real machines can only start so many instructions at once. That number is called the width. "
            "<bookmark mark='a'/> One a cycle, and our twenty-four instructions take twenty-four cycles. "
            "<bookmark mark='b'/> Two a cycle: twelve. <bookmark mark='c'/> Four: seven. <bookmark mark='d'/> "
            "Eight: six. And that's the longest chain, so more width won't help. <bookmark mark='e'/> So two "
            "things hold you back. You can't start instructions faster than the width allows. And you can't "
            "finish before the longest chain does. A real core has more limits than these."
        ) as vo:
            self.play(FadeIn(head))
            prev = None
            for mk, key, row in (("a", "1", 0), ("b", "2", 1), ("c", "4", 2), ("d", "8", 3)):
                if mk != "a":
                    vo.wait_until(mk)
                gr = grids[key]
                if prev is None:
                    self.play(FadeIn(gr.frame), LaggedStart(*[FadeIn(gr.cells[i]) for i in range(24)],
                                                            lag_ratio=0.05), FadeIn(cap[key]), FadeIn(table[row]))
                else:
                    p = grids[prev]
                    self.play(FadeOut(p.frame), FadeIn(gr.frame), *[Transform(p.cells[i], gr.cells[i])
                                                                    for i in range(24)],
                              Transform(cap[prev], cap[key]), FadeIn(table[row]), run_time=1.6)
                    grids[key] = p
                    p.frame = gr.frame
                    cap[key] = cap[prev]
                prev = key
                if mk == "a":
                    vo.wait_until(mk)
            vo.wait_until("e")
            self.play(FadeIn(table[4]), FadeIn(table[5]))
        self.wait(0.3)
        self.clear_scene()

    # ------------------------------------------------------------------
    def bounds(self):
        self.ask(r"$N$ instructions, the longest weighted path $L$, \\ at most $W$ starts a cycle. \\ The schedule takes at least...",
                 [r"$\max(N/W,\ L)$ cycles", r"$N/W + L$ cycles", r"$N \cdot L / W$ cycles"], 0,
                 say="N instructions, a longest dependency path of L cycles, and W starts per cycle. What's the least time any "
                     "schedule can take?",
                 reveal="The larger of N over W and L: you can't start faster than the width allows, or finish before the "
                        "longest chain.")
        d = load("dataflow")
        head = label(r"Work, \ span, \ and width", font_size=38).to_edge(UP, buff=0.35)
        law = MathTex(r"\max\!\left(\left\lceil\frac{N}{W}\right\rceil,\; L\right) \le T_W",
                      font_size=42, color=FUNC).move_to(UP * 1.85)
        graham = MathTex(r"T_G \le \frac{A}{W}+\left(1-\frac{1}{W}\right)L",
                         font_size=40, color=CTRL).move_to(UP * 0.2)
        keys = VGroup(
            label(r"start-slot model: $N=24$ instructions, $L=6$ cycles; $W$ starts/cycle",
                  font_size=22, color=GREY_A).next_to(law, DOWN, buff=0.22),
            label(r"Graham: nonpreemptive jobs on $W$ processors; $A=28$ processing cycles",
                  font_size=22, color=GREY_A).next_to(graham, DOWN, buff=0.22),
        )
        check = VGroup(*[MathTex(rf"W={w}:\quad {max((24+w-1)//w,6)}\le {d['widths'][str(w)]['cycles']}",
                                  font_size=26, color=c)
                         for w, c in ((1, GREY_B), (2, GREY_B), (4, HEAD), (8, GREY_B))]).arrange(RIGHT, buff=0.45)
        check.move_to(DOWN * 1.6)
        loop = label(r"fixed fast path, unlimited resources and known path: \\ one trip/cycle after startup; not whole-program IPC",
                     font_size=23, color=YES).to_edge(DOWN, buff=0.4)
        with self.voiceover(
            
            "Let's write that down. N is the number of instructions. L is the longest chain, in cycles. And W is "
            "how many may start in each cycle. <bookmark mark='a'/> The time is at least N over W, rounded up, "
            "and at least L. Whichever is bigger. <bookmark mark='b'/> Is there a promise in the other direction? "
            "Ronald Graham found one, for jobs shared among W machines. Never leave a machine idle while a job is "
            "ready, and the time is at most this. His A counts all the working time, so a two-cycle load counts "
            "twice. <bookmark mark='c'/> Our four schedules keep the first rule: twenty-four instructions, and a "
            "chain of six. <bookmark mark='d'/> If the loop runs on and on, each trip starts one cycle after the "
            "last. That's six instructions per cycle, if nothing else gets in the way."
        ) as vo:
            self.play(FadeIn(head))
            self.play(FadeIn(law), FadeIn(keys[0]))
            vo.wait_until("a")
            vo.wait_until("b")
            self.play(FadeIn(graham), FadeIn(keys[1]))
            vo.wait_until("c")
            self.play(LaggedStart(*[FadeIn(c) for c in check], lag_ratio=0.2))
            vo.wait_until("d")
            self.play(FadeIn(loop))
        self.wait(0.3)
        self.clear_scene()
