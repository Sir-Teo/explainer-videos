from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs13.common import CODE, CTRL, DATA, FUNC, HEAD, NO, PART, YES, code, load


class Hook(WatchScene):
    def construct(self):
        self.coders()
        self.race()
        self.title(PART)

    def coders(self):
        with self.voiceover(
            "In the nineteen fifties, people who wrote programs did it in the machine's own numbers, and they "
            "were proud of it. <bookmark mark='a'/> When a team at IBM said that a machine could write those "
            "numbers for them, most of them didn't believe it. A machine could never be as clever as a person who "
            "knew every trick. <bookmark mark='b'/> In 1957 the team delivered. You wrote a formula, and out came "
            "a program nearly as fast as an expert's. <bookmark mark='c'/> Almost everything you run today was "
            "written that way. So who would win now?"
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(B.row(B.say_(r'01001101', '#4CD98A', 120)), r"programs, written in numbers"),
                B.Panel(picture("robot_arm > code_page"), r"``a machine could never do it''"),
                B.Panel(B.row(B.say_(r'$y = a x + b$', '#FFD166', 110), B.arrow(), D.chip(2.4), buff=0.7), r"1957: write a formula instead"),
                B.Panel(picture("p1 vs laptop"), r"who would win now?"),
            ])
        self.clear_scene()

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
