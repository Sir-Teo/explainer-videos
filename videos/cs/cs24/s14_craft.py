from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs24.common import (CTRL, DATA, HEAD, LAM, NO, PART, YES, grid_table, load, mono, words)


class Craft(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.polya()
        self.worked()
        self.repertoire()

    def way_in(self):
        with self.voiceover(
            "You can't find your keys. <bookmark mark='a'/> One way is to run round the house, lifting every "
            "cushion. <bookmark mark='b'/> The other is to sit down for a moment. When did I last have them? What "
            "did I do next? <bookmark mark='c'/> Good programmers sit down first too. What do they ask "
            "themselves?"
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(picture("!key"), r"lost"),
                B.Panel(picture("house > repeat"), r"run around and look"),
                B.Panel(picture("brain > key"), r"or sit down and think"),
                B.Panel(picture("p1 > laptop"), r"what do programmers ask first?"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(13, r"Problem solving as a craft", r"What do you do with a problem you have never seen?", lit=(1945,), extra=((1945, r"P\'olya, \textit{How to Solve It}"),), part=PART, said="Chapter thirteen. Problem solving as a craft.")

    def polya(self):
        with self.voiceover(
            
            "A mathematician, George Pólya, wrote down four steps for solving problems, and they work for "
            "programs too. <bookmark mark='a'/> First, understand it. Do tiny cases by hand, and don't forget the "
            "empty one. <bookmark mark='b'/> Second, make a plan. Have you met this problem before, in other "
            "clothes? <bookmark mark='c'/> Third, write the simplest version that could possibly work, even if "
            "it's slow. <bookmark mark='d'/> Fourth, look back. Compare the fast one with the slow one on lots of "
            "random cases. That can catch a mistake. It can't prove there are none, so also say why it's right. "
            "<bookmark mark='e'/> And be honest about what you really checked."
        ) as vo:
            B.storyboard(self, vo, "abcde", [
                B.Panel(B.row(*[pix.box(str(k), HEAD, 90, w=1.6, h=1.6) for k in range(1, 5)], buff=0.5), r"P\'olya's four steps, for programs", HEAD),
                B.Panel(B.row(pix.cells(("",), color=DATA, side=1.1), pix.cells(("7",), color=DATA, side=1.1, size=60), pix.cells(("7", "7"), color=DATA, side=1.1, size=60), D.magnifier(1.0), buff=0.7), r"1. understand: tiny cases, by hand", WHITE),
                B.Panel(B.row(B.pic("mask", 1.8), B.arrow(), pix.graph({"a": (-1.3, 0.8), "b": (1.3, 0.8), "c": (0, -1)}, ["ab", "bc", "ca"], names={k: "" for k in "abc"}, r=0.34), buff=0.8), r"2. plan: have you seen it in disguise?", DATA),
                B.Panel(B.row(pix.box(r"simple and slow", HEAD, 64), B.arrow(), pix.box(r"fast", YES, 64), buff=0.7), r"3. carry it out: the plain version first", HEAD),
                B.Panel(B.row(pix.box(r"slow", HEAD, 60), pix.math("=\\,?", YES, 130), pix.box(r"fast", YES, 60), B.pic("dice", 2.0), buff=0.6), r"4. look back: compare them on random cases", YES),
                B.Panel(B.row(B.pic("clipboard", 2.4), pix.tick(1.2), buff=0.8), r"and say what was really checked", GREY_A),
            ])
        self.clear_scene()

    def worked(self):
        self.ask(r"Count pairs whose sum is at most $T$. \\ Sort, then two pointers. The time?", [r"$n^2$", r"$n \log n$"],
                 1,
                 say="Count the pairs whose sum is at most T, by sorting and walking two pointers inward. How long?",
                 reveal="n log n for the sort, then linear: each step retires one pointer's worth of pairs.")
        d = load("pairs")
        head = label(r"The four steps on one problem", font_size=34).to_edge(UP, buff=0.35)
        prob = label(r"count the pairs $i < j$ with $a_i + a_j \le T$", font_size=26, color=WHITE).next_to(
            head, DOWN, buff=0.4)
        b = sorted([7, 2, 9, 4, 1, 6, 3])
        T = 8
        cw = 0.6
        cells = VGroup(*[VGroup(Rectangle(width=cw, height=0.5, stroke_color=GREY_B, stroke_width=1.2),
                                mono(str(v), 20, WHITE)) for v in b])
        for c in cells:
            c[1].move_to(c[0])
        cells.arrange(RIGHT, buff=0).next_to(prob, DOWN, buff=0.45)
        tl = label(rf"sorted, \ $T = {T}$", font_size=18, color=GREY_A).next_to(cells, LEFT, buff=0.25)
        pi = Triangle(color=YES, fill_opacity=1).scale(0.1).next_to(cells[0], DOWN, buff=0.06)
        pj = Triangle(color=NO, fill_opacity=1).scale(0.1).next_to(cells[-1], DOWN, buff=0.06)
        rows = [[words(r["n"]), f"{r['brute_s'] * 1000:.0f} ms", f"{r['fast_s'] * 1000:.2f} ms"] for r in d["rows"]]
        tab = grid_table([r"$n$", r"brute force, \ $O(n^2)$", r"sort + two pointers"], rows, widths=[1.6, 3.4, 3.4],
                         row_h=0.38, font_size=20, mono_cols=(), colors=[[WHITE, NO, YES]] * len(rows))
        notes = VGroup(
            label(r"\textbf{understand}: \ $[1, 2, 3]$, $T = 4$: \ pairs $(1,2), (1,3)$; \ empty input: \ 0", font_size=21,
                  color=WHITE),
            label(r"\textbf{plan}: \ order doesn't matter, \ so sort; \ if $a_i + a_j \le T$, \ every partner of $a_i$ up "
                  r"to $j$ works too", font_size=21, color=DATA),
            label(r"\textbf{carry out}: \ the brute force first, \ then two pointers: \ add $j - i$ and advance $i$, \ "
                  r"or retreat $j$", font_size=21, color=HEAD),
            label(rf"\textbf{{look back}}: \ {words(d['tests'])} random small inputs, \ {d['fails']} disagreements; "
                  r"\ then time both", font_size=21, color=YES),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.16).next_to(cells, DOWN, buff=0.4)
        tab.next_to(notes, DOWN, buff=0.3).set_x(0)
        with self.voiceover(
            
            "Let's use the four steps. How many pairs in this list add up to T or less? <bookmark mark='a'/> A "
            "tiny case first. With one, two and three, and a limit of four, there are two pairs: one with two, "
            "and one with three. <bookmark mark='b'/> A plan: sort. If the smallest plus the largest fits, then "
            "the smallest fits with everything in between. <bookmark mark='c'/> So count all those pairs at once "
            "and move the left pointer in. Otherwise move the right one. <bookmark mark='d'/> Look back: on two "
            "thousand small random lists, it agrees with the slow version. And here's how long each one takes."
        ) as vo:
            self.play(FadeIn(head), FadeIn(prob))
            vo.wait_until("a")
            self.play(FadeIn(notes[0]))
            vo.wait_until("b")
            self.play(FadeIn(cells), FadeIn(tl), FadeIn(notes[1]))
            vo.wait_until("c")
            self.play(FadeIn(pi), FadeIn(pj), FadeIn(notes[2]))
            i, j = 0, len(b) - 1
            while i < j:
                if b[i] + b[j] <= T:
                    i += 1
                    self.play(pi.animate.next_to(cells[i], DOWN, buff=0.06), run_time=0.4)
                else:
                    j -= 1
                    self.play(pj.animate.next_to(cells[j], DOWN, buff=0.06), run_time=0.4)
            vo.wait_until("d")
            self.play(FadeIn(notes[3]), FadeIn(VGroup(*tab.cells[0])), FadeIn(tab.rule),
                      LaggedStart(*[FadeIn(VGroup(*r)) for r in tab.cells[1:]], lag_ratio=0.2))
        self.wait(0.3)
        self.clear_scene()

    def repertoire(self):
        head = label(r"A pattern catalogue, \ with related course parts", font_size=32).to_edge(UP, buff=0.3)
        rows = [
            [r"hash maps, \ counting, \ dedup", r"Part 17", r"two pointers, \ sliding windows", r"24 ch. 5"],
            [r"stacks, \ queues, \ monotonic stacks", r"17, \ 24", r"binary search on the answer", r"24 ch. 6"],
            [r"heaps, \ top-$k$, \ merge $k$ lists", r"Part 17", r"prefix sums, \ difference arrays", r"24 ch. 1"],
            [r"BFS, \ DFS, \ topological sort", r"Part 18", r"intervals, \ sweeps, \ greedy", r"19, \ 22"],
            [r"shortest paths, \ union-find, \ MST", r"17, \ 18", r"dynamic programming", r"Part 19"],
            [r"tries, \ string matching", r"Part 21", r"backtracking, \ subsets, \ bitmasks", r"19, \ 24"],
            [r"an LRU cache", r"9, \ 17, \ 23", r"Fenwick and segment trees", r"24 ch. 2--3"],
        ]
        tab = grid_table([r"pattern", r"related parts", r"pattern", r"related parts"], rows, widths=[4.6, 1.8, 4.6, 1.8],
                         row_h=0.46, font_size=20, mono_cols=(), colors=[[WHITE, DATA, WHITE, DATA]] * len(rows))
        tab.next_to(head, DOWN, buff=0.45).set_x(0)
        notes = VGroup(
            label(r"interviews test fluency with about twenty patterns; \ the job tests judgment: \ which one, \ and "
                  r"what it costs on the machine", font_size=21, color=YES),
            label(r"Skiena's \textit{Algorithm Design Manual}: \ a catalogue of problems in disguise", font_size=20,
                  color=GREY_A),
        ).arrange(DOWN, buff=0.18).next_to(tab, DOWN, buff=0.35)
        with self.voiceover(
            
            "Most problems are old friends in new clothes. <bookmark mark='a'/> Here's the wardrobe: counting "
            "with a map, sliding windows, heaps, walks through graphs, tables of smaller answers, and searching "
            "text. <bookmark mark='b'/> An interview tests whether you recognize them. A job also asks how big "
            "the input is, which operations come most often, and how you'll measure. <bookmark mark='c'/> "
            "Skiena's Algorithm Design Manual is a catalogue of such disguises."
        ) as vo:
            self.play(FadeIn(head))
            vo.wait_until("a")
            self.play(FadeIn(VGroup(*tab.cells[0])), FadeIn(tab.rule),
                      LaggedStart(*[FadeIn(VGroup(*r)) for r in tab.cells[1:]], lag_ratio=0.3), run_time=4.0)
            vo.wait_until("b")
            self.play(FadeIn(notes[0]))
            vo.wait_until("c")
            self.play(FadeIn(notes[1]))
        self.wait(0.3)
        self.clear_scene()
