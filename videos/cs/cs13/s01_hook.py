from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

from explainer.cs import *  # noqa: F403
from videos.cs.cs13.common import CODE, CTRL, DATA, FUNC, HEAD, NO, PART, YES, code, load


class Hook(WatchScene):
    def construct(self):
        self.race()
        self.preview()
        self.title(PART)

    def race(self):
        lp = load("loops")
        p = load("passes")
        head = label(r"Who writes the faster loop?", font_size=36).to_edge(UP, buff=0.3)
        hand = code(["word:  mv   t0, s0          # the table", "       li   a2, 0", "scan:  beq  a2, s1, insert",
                     "       lw   t1, 4(t0)       # same length?", "       bne  t1, a1, next", "       ...",
                     "next:  addi t0, t0, 12      # step to the next entry", "       addi a2, a2, 1",
                     "       j    scan"], size=15).to_edge(LEFT, buff=0.5).shift(UP * 0.4)
        hl = label(r"Part 6: \ written by hand", font_size=20, color=DATA).next_to(hand, UP, buff=0.15).align_to(
            hand, LEFT)
        src = code(["while i < entries {", "    if table[i].length == n {", "        ...", "    }", "    i = i + 1;",
                    "}"], size=15, color=YES).to_edge(RIGHT, buff=0.6).shift(UP * 1.7)
        sl = label(r"the same loop, \ in the Pebble language", font_size=20, color=YES).next_to(src, UP, buff=0.15)
        sl.align_to(src, LEFT)
        asm = lp["asm"]["with"]

        def after(lab, n):
            k = asm.index(lab + ":")
            return [asm[k]] + ["    " + l for l in asm[k + 1:k + 1 + n]]
        loop = after("word.body5", 2) + ["    ..."] + after("word.endif12", 2) + after("word.latch6", 1)
        comp = code(loop, size=14, color=CODE).next_to(src, DOWN, buff=0.45).align_to(src, LEFT)
        cl = label(r"what our compiler writes from it", font_size=18, color=FUNC).next_to(comp, UP, buff=0.08)
        cl.align_to(comp, LEFT)
        rows = p["rows"]
        res = VGroup(
            label(rf"on the first chapter of \textit{{Pride and Prejudice}}: \ by hand \ {p['hand']:,} instructions",
                  font_size=24, color=DATA),
            label(rf"compiled, \ no optimization: \ {rows[0]['array']:,}", font_size=24, color=NO),
            label(rf"compiled, \ optimized: \ {rows[-1]['array']:,}; \ {100 * (rows[-1]['array'] / p['hand'] - 1):+.1f}\% relative to hand-written", font_size=24, color=YES if rows[-1]['array'] < p['hand'] else NO),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.12).to_edge(DOWN, buff=0.3)
        with self.voiceover(f"Can a compiler write a faster loop than a person? In Part 6 we wrote the Job's inner loop by hand. "
            f"<bookmark mark='a'/> Each array entry takes twelve bytes, so our loop steps a pointer by twelve. "
            f"<bookmark mark='b'/> The same loop in a high-level language says something else: table, entry number "
            f"i. <bookmark mark='c'/> Our compiler has to discover the pointer for itself. Compare the highlighted "
            f"address updates. <bookmark mark='d'/> On the first chapter, the hand-written program executes "
            f"{p['hand']:,} instructions. The compiler's first attempt executes {rows[0]['array']:,}. Its best "
            f"executes {rows[-1]['array']:,}: {100 * (rows[-1]['array'] / p['hand'] - 1):+.1f} percent against "
            f"ours. These are counts of instructions; cycles and seconds come later.") as vo:
            self.play(FadeIn(head), run_time=0.5)
            self.play(FadeIn(hand), FadeIn(hl), run_time=0.6)
            vo.wait_until('a')
            self.play(Indicate(hand[6], color=DATA))
            vo.wait_until('b')
            self.play(FadeIn(src), FadeIn(sl))
            vo.wait_until('c')
            self.play(FadeIn(comp), FadeIn(cl))
            vo.wait_until('d')
            self.play(LaggedStart(*[FadeIn(r) for r in res], lag_ratio=0.5), run_time=3)
        self.wait(0.3)
        self.clear_scene()

    def preview(self):
        def cfg(lit=(), hot=()):
            # a control-flow graph with a loop
            at = {"a": (0, 1.5), "b": (0, 0.4), "c": (-1.4, -0.8), "d": (1.4, -0.8)}
            return pix.graph(at, ["ab", "bc", "bd", "cb"], directed=True, lit=lit, hot=hot, hue=CTRL, names={k: "" for k in at}, r=0.34)
        with self.voiceover(
            "Here is where we are going. <bookmark mark='a'/> A whole compiler, from the tree Part 12's parser "
            "builds down to Pebble machine code. <bookmark mark='b'/> The program as a graph, with dominators, the "
            "static single assignment form, and dataflow analysis as the search for a fixed point. <bookmark "
            "mark='c'/> A sequence of optimizations, each switched on in turn and measured on the Job. <bookmark "
            "mark='d'/> Register allocation as graph colouring, a hard problem in general, and the theorem that "
            "makes it easy on SSA programs. <bookmark mark='e'/> And the questions at the edge: how do we know a "
            "compiler is right, and can a machine search for the best possible program?"
        ) as vo:
            B.storyboard(self, vo, "abcde", [
                B.Panel(B.row(B.pic("code_page", 2.4), B.arrow(), D.chip(2.2), buff=0.9), r"from what you write to what runs", HEAD),
                B.Panel(B.row(pix.tree(("$+$", "x", ("$*$", "2", "y")), dx=1.4, dy=1.1, color=DATA, r=0.42, size=46), B.arrow(), pix.code("slli t0, a1, 1", "add  a0, a0, t0", color=CODE, size=56), buff=0.7), r"a whole compiler: tree in, machine code out", DATA),
                B.Panel(B.row(cfg(lit=("b",), hot=("bc", "cb")), pix.math(r"x_1,\ x_2,\ x_3", CTRL, 110), buff=1.0), r"the program as a graph", CTRL),
                B.Panel(B.row(*[D.gear(0.75, color=YES) for _ in range(5)], D.bookshelf(2.2), B.pic("clock", 1.9), buff=0.4), r"one optimization at a time, timed on the Job", YES),
                B.Panel(pix.graph({"a": (-1.8, 0.9), "b": (0, 1.4), "c": (1.8, 0.9), "d": (-1.0, -1.1), "e": (1.0, -1.1)}, ["ab", "bc", "ad", "bd", "be", "ce"], names={k: "" for k in "abcde"}, colors={"a": YES, "b": DATA, "c": CTRL, "d": CTRL, "e": YES}, lit=(), r=0.42), r"registers, by colouring a graph", FUNC),
                B.Panel(B.row(B.pic("shield_check", 2.4), D.magnifier(1.1), pix.math("?", HEAD, 180), buff=0.8), r"is it right? Is there a better one?", HEAD),
            ])
        self.clear_scene()

