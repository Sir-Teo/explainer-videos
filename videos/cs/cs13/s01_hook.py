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
        rows = p["rows"]
        head = label(r"Who writes the faster loop?", font_size=40).to_edge(UP, buff=0.35)
        hand = pix.code("word:  mv   t0, s0", "       li   a2, 0", "scan:  beq  a2, s1, insert", "       lw   t1, 4(t0)",
                        "       bne  t1, a1, next", "       ...", "next:  addi t0, t0, 12", "       addi a2, a2, 1",
                        "       j    scan", color=CODE, size=30).move_to([-2.2, -0.45, 0])
        hl = label(r"Part 6: \\ by hand", font_size=40, color=DATA).move_to([4.6, 1.6, 0])
        step = label(r"12 bytes \\ an entry", font_size=40, color=HEAD).move_to([4.6, -1.4, 0])
        src = pix.code("while i < entries {", "    if table[i].length == n {", "        ...", "    }", "    i = i + 1;", "}",
                       color=YES, size=36).move_to([0, -0.1, 0])
        sl = label(r"the same loop, \ in the Pebble language", font_size=38, color=YES).next_to(src, DOWN, buff=0.4)
        asm = lp["asm"]["with"]
        k = asm.index("word.endif12:")
        ours = pix.code("next:  addi t0, t0, 12", "       addi a2, a2, 1", color=CODE, size=30, hot=(0,), hue=HEAD)
        its = pix.code("word.endif12:", *["       " + x for x in asm[k + 1:k + 3]], color=CODE, size=30, hot=(2,), hue=HEAD)
        both = VGroup(VGroup(label(r"ours", font_size=40, color=DATA), ours).arrange(DOWN, buff=0.3),
                      VGroup(label(r"the compiler's", font_size=40, color=FUNC), its).arrange(DOWN, buff=0.3))
        both.arrange(RIGHT, buff=0.7, aligned_edge=UP)
        both.scale(min(1, 13 / both.width)).move_to([0, 0.2, 0])
        found = label(r"it found the pointer", font_size=40, color=HEAD).next_to(both, DOWN, buff=0.6)
        full = 7.6 / rows[0]["array"]
        res = VGroup()
        for y, name, n, col in ((1.7, r"by hand", p["hand"], DATA), (0.0, r"compiled, first try", rows[0]["array"], NO),
                                (-1.7, r"compiled, at its best", rows[-1]["array"], YES)):
            bar = Rectangle(width=n * full, height=0.8, stroke_width=0, fill_color=col, fill_opacity=0.9)
            bar.move_to([-3.4, y, 0], aligned_edge=LEFT)
            num = label(rf"{n:,}", font_size=36, color=col).next_to(bar, RIGHT, buff=0.2)
            res.add(VGroup(label(name, font_size=32, color=col).move_to([-3.6, y, 0], aligned_edge=RIGHT), bar, num))
        res.shift(LEFT * res.get_center()[0])
        what = label(r"instructions executed, \ on the first chapter of \textit{Pride and Prejudice}", font_size=32,
                     color=GREY_A).to_edge(DOWN, buff=0.45)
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
            self.play(hand[1][6].animate.set_color(HEAD), FadeIn(step, shift=LEFT * 0.2))
            vo.wait_until('b')
            self.play(FadeOut(VGroup(hand, hl, step)), run_time=0.4)
            self.play(FadeIn(src), FadeIn(sl), run_time=0.6)
            vo.wait_until('c')
            self.play(FadeOut(VGroup(src, sl)), run_time=0.4)
            self.play(FadeIn(both[0]), FadeIn(both[1]), run_time=0.6)
            self.play(FadeIn(found, shift=UP * 0.2))
            vo.wait_until('d')
            self.play(FadeOut(VGroup(both, found)), FadeIn(what), run_time=0.5)
            for r, cue in zip(res, ("", "The compiler's first attempt", "Its best executes")):
                if cue:
                    vo.wait_until(cue)
                self.play(FadeIn(r[0]), GrowFromEdge(r[1], LEFT), FadeIn(r[2]), run_time=0.9)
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

