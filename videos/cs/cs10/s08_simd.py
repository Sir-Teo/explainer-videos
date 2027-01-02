from __future__ import annotations

import numpy as np

from explainer import storyboard as B
from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs10.common import (BG, CODE, CORE_COLORS, CTRL, DATA, FUNC, HEAD, NO, PART, YES, bar_chart, load,
                                   mono)


class Simd(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.flynn()
        self.lanes()
        self.measured()

    def way_in(self):
        with self.voiceover(
            "A sports teacher wants thirty children to raise their arms. <bookmark mark='a'/> You could go to "
            "each child in turn and ask. <bookmark mark='b'/> Or you could say it once, out loud, and thirty "
            "pairs of arms go up. <bookmark mark='c'/> It costs the teacher one sentence either way. But it only "
            "works when everybody has to do the same thing."
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(B.people(30, cols=10), r"thirty children"),
                B.Panel(picture("p1 > p1 > p1"), r"ask them one by one"),
                B.Panel(B.row(B.pic('megaphone', 2.4), B.arrow(), B.people(30, cols=10, color='#FFD166', lit=range(30)), buff=0.6), r"or say it once"),
                B.Panel(B.many(lambda k: B.pic('hand', 1.2), 10, 5), r"everyone, the same thing"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(7, r"SIMD and vectors", r"Can one instruction do thirty-two things at once?", lit=(1966, 1976), extra=((1966, r"Flynn's taxonomy"), (1976, r"the Cray-1")), part=PART, said="Chapter seven. SIMD and vectors.")

    # ------------------------------------------------------------------
    def flynn(self):
        head = label(r"Flynn's taxonomy \ (1966)", font_size=36).to_edge(UP, buff=0.35)
        cells = {(0, 0): (r"SISD", r"one instruction stream, \\ one data stream: \\ a plain core", GREY_A),
                 (1, 0): (r"SIMD", r"one instruction, \\ many data: \\ vector units, \ GPUs", YES),
                 (0, 1): (r"MISD", r"many instructions, \\ one data: \\ (rare)", GREY_D),
                 (1, 1): (r"MIMD", r"many instruction streams: \\ multicores, \ clusters", DATA)}
        g = VGroup()
        for (c, r), (name, desc, col) in cells.items():
            box = RoundedRectangle(width=4.2, height=1.9, corner_radius=0.12, stroke_color=col, stroke_width=2.2)
            box.move_to([c * 4.5 - 2.25, -r * 2.1 + 0.6, 0])
            t = VGroup(label(name, font_size=30, color=col), label(desc, font_size=19, color=GREY_A)).arrange(
                DOWN, buff=0.15).move_to(box)
            g.add(VGroup(box, t))
        xl = label(r"one data stream $\to$ many", font_size=18, color=GREY_B).next_to(g, DOWN, buff=0.2)
        yl = label(r"one instruction stream $\to$ many", font_size=18, color=GREY_B).rotate(PI / 2).next_to(
            g, LEFT, buff=0.2)
        xl = VGroup(xl, yl)
        with self.voiceover(
            "In 1966 Michael Flynn sorted computers with two questions: how many lists of "
            "instructions, and how many streams of data? <bookmark mark='a'/> One list and one "
            "stream is the simplest: one cook, one pot. <bookmark mark='b'/> Many lists, each with "
            "data of its own, is a kitchen full of cooks who each follow their own recipe. That's "
            "your computer's cores. <bookmark mark='c'/> And then there's one list for many pieces "
            "of data: a single cook with a knife that has eight blades. One chop, eight slices. It's "
            "called SIMD, and it saves the trouble of giving the same order eight times. Modern "
            "chips mix all three."
        ) as vo:
            self.play(FadeIn(head), run_time=0.5)
            for mk, k in zip('abc', (0, 3, 1)):
                if mk != 'a':
                    vo.wait_until(mk)
                self.play(FadeIn(g[k]), run_time=0.6 if mk == 'a' else 1.0)
                if mk == 'a':
                    vo.wait_until(mk)
            self.play(FadeIn(g[2]), FadeIn(xl))
        self.wait(0.3)
        self.clear_scene()


    # ------------------------------------------------------------------
    def lanes(self):
        self.ask(r"One 256-bit vector instruction compares byte lengths. \\ How many at once?", [r"1", r"8", r"32"], 2,
                 say="One two-hundred-and-fifty-six-bit vector instruction compares byte-sized lengths. How many at once?",
                 reveal="Thirty-two.")
        head = label(r"The Job's scan, \ thirty-two entries at a time", font_size=32).to_edge(UP, buff=0.3)
        lens = [3, 5, 2, 4, 7, 3, 5, 9, 4, 2, 6, 5, 3, 8, 4, 5, 2, 3, 6, 4, 5, 7, 3, 2, 4, 10, 5, 3, 6, 4, 2, 5]
        key = 5
        cell = 0.36
        row = VGroup(*[VGroup(Square(side_length=cell, stroke_color=GREY_C, stroke_width=1.2),
                              Text(str(v), font="DejaVu Sans Mono", font_size=15, color=WHITE)) for v in lens])
        for c in row:
            c[1].move_to(c[0])
        row.arrange(RIGHT, buff=0.02).shift(UP * 1.0)
        rl = label(r"32 entry lengths \ (one byte each, \ in their own array)", font_size=18, color=GREY_B).next_to(
            row, UP, buff=0.15)
        bc = VGroup(*[VGroup(Square(side_length=cell, stroke_color=CTRL, stroke_width=1.2),
                             Text(str(key), font="DejaVu Sans Mono", font_size=15, color=CTRL)) for _ in lens])
        for c in bc:
            c[1].move_to(c[0])
        bc.arrange(RIGHT, buff=0.02).next_to(row, DOWN, buff=0.35)
        bl = label(r"the word's length, \ copied into every lane", font_size=18, color=CTRL).next_to(bc, DOWN,
                                                                                                    buff=0.12)
        mask = VGroup(*[VGroup(Square(side_length=cell, stroke_color=YES if v == key else GREY_D, stroke_width=1.2,
                                      fill_color=YES, fill_opacity=0.5 if v == key else 0),
                               Text("1" if v == key else "0", font="DejaVu Sans Mono", font_size=15,
                                    color=WHITE if v == key else GREY_D)) for v in lens])
        for c in mask:
            c[1].move_to(c[0])
        mask.arrange(RIGHT, buff=0.02).next_to(bl, DOWN, buff=0.35)
        ml = label(r"one compare instruction: \ a 32-bit mask of the candidates", font_size=18, color=YES).next_to(
            mask, DOWN, buff=0.12)
        code = VGroup(mono("m = movemask(cmpeq(load32(len + i), set1(L)));", 18),
                      mono("while (m) { j = i + ctz(m); if (same letters) return j; m &= m - 1; }", 18)).arrange(
            DOWN, aligned_edge=LEFT, buff=0.08).to_edge(DOWN, buff=0.3)
        with self.voiceover(
            "Here is SIMD applied to the Job. Most of its time goes into scanning the table, and most entries are "
            "rejected on their length alone. <bookmark mark='a'/> So keep the lengths in an array of their own, one "
            "byte each: Part 9's structure of arrays. <bookmark mark='b'/> Copy the length of the word being looked "
            "up into all thirty-two lanes of a 256-bit register. <bookmark mark='c'/> One AVX2 instruction compares "
            "all thirty-two pairs at once, and another squeezes the results into a thirty-two-bit mask. <bookmark "
            f"mark='d'/> Only the entries whose bit is set, here {sum(v == key for v in lens)}, are compared letter "
            "by letter. One iteration "
            "of the loop now does the work of thirty-two."
        ) as vo:
            self.play(FadeIn(head), run_time=0.5)
            self.play(FadeIn(row), FadeIn(rl), run_time=0.6)
            vo.wait_until('a')
            vo.wait_until("b")
            self.play(FadeIn(bc), FadeIn(bl))
            vo.wait_until("c")
            self.play(LaggedStart(*[FadeIn(m) for m in mask], lag_ratio=0.02), FadeIn(ml))
            vo.wait_until("d")
            self.play(*[Indicate(row[k], color=YES) for k, v in enumerate(lens) if v == key], FadeIn(code))
        self.wait(0.3)
        self.clear_scene()

    # ------------------------------------------------------------------
    def measured(self):
        jc = {(r["threads"], r["simd"]): r for r in load("jobc")["rows"]}
        head = label(r"The Job in C, \ on this computer, \ one core", font_size=34).to_edge(UP, buff=0.3)
        a, b = jc[(1, False)]["seconds"], jc[(1, True)]["seconds"]
        ch = bar_chart([a, b], [r"scalar: \ one entry \\ per iteration", r"AVX2: \ thirty-two \\ per iteration"],
                       [GREY_B, YES], height=3.2, bar_w=1.6, gap=1.6, fmt_=lambda v: f"{v:.1f} s",
                       font_size=22).move_to(DOWN * 0.3 + LEFT * 2.2)
        why = VGroup(
            label(rf"{a / b:.1f} times faster, \ not 32", font_size=26, color=HEAD),
            flush(r"same-length entries are still \\ compared letter by letter", font_size=20, color=GREY_A),
            flush(r"the lengths array uses cache capacity; \\ serving levels were not isolated", font_size=20, color=GREY_A),
            flush(r"the rest of the program \ (reading, \\ appending) \ is not vectorized: \\ Amdahl again",
                  font_size=20, color=GREY_A),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.25).next_to(ch, RIGHT, buff=0.8)
        auto = note(r"linear-scan strategy, \ different layout; \ top twenty checked against the reference",
                    font_size=17).to_edge(DOWN, buff=0.3)
        with self.voiceover(
            f"We wrote the Job in C, looking through the words one after another, and ran it on all "
            f"thirty novels. Both versions get the top twenty exactly right. <bookmark mark='a'/> One "
            f"word at a time, it takes {a:.0f} seconds. <bookmark mark='b'/> With the wide "
            f"instructions of AVX2, {b:.0f}. <bookmark mark='c'/> That's {a / b:.0f} times faster. "
            f"But each instruction checks thirty-two entries at once, so why not thirty-two times? "
            f"Because finding a word of the right length is only the start. Then the letters have to "
            f"be compared, and the rest of the program still goes one step at a time. We also had to "
            f"write the wide instructions ourselves. A loop that may stop at any moment is hard for a "
            f"compiler to widen."
        ) as vo:
            self.play(FadeIn(head), FadeIn(ch[0]), FadeIn(ch.names), FadeIn(auto))
            vo.wait_until("a")
            self.play(GrowFromEdge(ch.bars[0], DOWN), FadeIn(ch.vals[0]))
            vo.wait_until("b")
            self.play(GrowFromEdge(ch.bars[1], DOWN), FadeIn(ch.vals[1]))
            vo.wait_until("c")
            self.play(LaggedStart(*[FadeIn(w) for w in why], lag_ratio=0.4), run_time=3)
        self.wait(0.3)
        self.clear_scene()
