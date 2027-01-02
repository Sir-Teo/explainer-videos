from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs24.common import (CTRL, DATA, HEAD, LAM, NO, PART, YES, curve, grid_table, load, mono, words)


class Sorting(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.inside()
        self.crossover()
        self.topk()

    def way_in(self):
        with self.voiceover(
            "A sorting office gets ten thousand letters. <bookmark mark='a'/> You could compare them two at a "
            "time: does this street come before that one? <bookmark mark='b'/> Nobody does that. There's a wall "
            "of pigeonholes, and each letter goes straight into the hole with its number. No letter is ever "
            "compared with another. <bookmark mark='c'/> So is comparing the slow way? And why do most programs "
            "still sort like that?"
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(picture("envelope*12"), r"ten thousand letters"),
                B.Panel(picture("envelope vs envelope"), r"which comes first?"),
                B.Panel(B.row(B.pic('envelope', 2.0), B.arrow(), pix.cells(tuple('0123'), color='#FFD166', lit=(2,), side=1.1, size=56), buff=0.6), r"straight into its hole"),
                B.Panel(picture("scales > ?"), r"so why compare at all?"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(11, r"Sorting in practice", r"When does $n \log n$ lose to $n$?", lit=(1887, 2021), extra=((1887, r"Hollerith's tabulator"), (2021, r"vqsort, \ IPS$^4$o")), part=PART, said="Chapter eleven. Sorting in practice.")

    def crossover(self):
        d = load("sorting")
        rows = d["rows"]
        head = label(r"Comparison sort against radix sort", font_size=32).to_edge(UP, buff=0.3)
        ax = Axes(x_range=[4, 24, 4], y_range=[0, 110, 20], x_length=6.6, y_length=4.2,
                  axis_config={"color": GREY_D, "include_numbers": False}).to_edge(LEFT, buff=1.0).shift(DOWN * 0.3)
        yt = VGroup(*[mono(str(v), 15, GREY_B).next_to(ax.c2p(4, v), LEFT, buff=0.1) for v in range(0, 101, 20)])
        xt = VGroup(*[MathTex(rf"2^{{{k}}}", font_size=20, color=GREY_B).next_to(ax.c2p(k, 0), DOWN, buff=0.12)
                      for k in range(4, 25, 4)])
        yl = label(r"ns per key", font_size=18, color=GREY_A).next_to(ax, UP, buff=0.1).align_to(ax, LEFT)
        xl = label(r"keys \ (random 32-bit)", font_size=18, color=GREY_A).next_to(xt, DOWN, buff=0.1)
        xs = [r["logn"] for r in rows]
        cs = curve(ax, xs, [min(r["std_sort"], 110) for r in rows], NO)
        cr = curve(ax, xs, [min(r["radix"], 110) for r in rows], YES)
        kl = VGroup(label(r"\texttt{std::sort} \ (introsort)", font_size=18, color=NO),
                    label(r"LSD radix, \ 4 passes of 8 bits", font_size=18, color=YES)).arrange(
            DOWN, aligned_edge=LEFT, buff=0.08).next_to(ax.c2p(4.3, 108), DR, buff=0.05)
        big_ = rows[-1]
        small = rows[0]
        side = VGroup(
            flush('comparison lower bound: $\\lceil\\log_2(n!)\\rceil$ in the worst case; \\\\ radix uses fixed-width digits and extra counters', font_size=20, color=WHITE),
            flush(rf"{small['n']} keys: \ \texttt{{std::sort}} {small['std_sort']:.0f} ns a key, \ radix "
                  rf"{small['radix']:.0f}: \\ counting 256 buckets four times is overhead", font_size=20, color=NO),
            label(rf"crossover: \ about {d['crossover']} keys", font_size=20, color=HEAD),
            label('three fixed repetitions; every batch checked; cache effects not isolated', font_size=20, color=YES),
            flush(r"in practice: \ hybrids. \ ska\_sort, \ vqsort \ (Google, 2021, SIMD), \\ IPS$^4$o \ (parallel, "
                  r"in place); \ Timsort for nearly sorted data", font_size=20, color=LAM),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.24).to_edge(RIGHT, buff=0.3)
        if side.width > 5.4:
            side.width = 5.4
            side.to_edge(RIGHT, buff=0.3)
        with self.voiceover(
            
            "Can you beat a sort that compares? If comparing is all you may do, no: some order will always cost "
            "about n log n. <bookmark mark='a'/> But these keys are thirty-two-bit numbers, so we can drop them "
            "into pigeonholes instead: two hundred and fifty-six holes, four passes, one for each byte. That's a "
            "radix sort. <bookmark mark='b'/> For a handful of keys, setting up the holes costs more than the "
            "sorting. <bookmark mark='c'/> As the pile grows, the two lines cross, around here on this machine. "
            "<bookmark mark='d'/> Every sorted list was checked, and each time is the best of three. <bookmark "
            "mark='e'/> And it depends on the keys. Longer ones need more passes, and very large piles stop "
            "fitting in the fast memory."
        ) as vo:
            self.play(FadeIn(head), Create(ax), FadeIn(yt), FadeIn(xt), FadeIn(yl), FadeIn(xl))
            vo.wait_until("a")
            self.play(FadeIn(side[0]))
            vo.wait_until("b")
            self.play(Create(cs), Create(cr), FadeIn(kl), FadeIn(side[1]), run_time=2.5)
            for mk, n_ in zip("cde", side[2:]):
                vo.wait_until(mk)
                self.play(FadeIn(n_))
        self.wait(0.3)
        self.clear_scene()

    def inside(self):
        with self.voiceover(
            
            "So what's inside the sort you actually call? <bookmark mark='a'/> The one in this C++ library starts "
            "as a quicksort, and keeps an eye on how deep it goes. <bookmark mark='b'/> If it goes too deep, it "
            "switches to a method that can't turn quadratic. So the famous worst case never happens. <bookmark "
            "mark='c'/> When a piece gets small, plain insertion sort finishes it off. <bookmark mark='d'/> Newer "
            "libraries use relatives of this, which notice patterns in the data. <bookmark mark='e'/> Python went "
            "another way. Its sort, Timsort, looks for stretches that are already in order and merges them. "
            "<bookmark mark='f'/> So before you say what the built-in sort does, check which language, which "
            "version and which kind of data."
        ) as vo:
            B.storyboard(self, vo, "abcdef", [
                B.Panel(B.row(pix.mono("std::sort", LAM, 96), D.magnifier(1.1), buff=0.8), r"what is inside?", HEAD),
                B.Panel(B.row(pix.cells(("3", "1", "2"), color=DATA, side=1.0, size=56), pix.cells(("5",), color=HEAD, lit=(0,), side=1.0, size=56), pix.cells(("8", "6", "9"), color=CTRL, side=1.0, size=56), buff=0.4), r"quicksort, with one eye on the depth", WHITE),
                B.Panel(B.row(B.crossed(pix.math(r"n^2", GREY_B, 150)), B.arrow(), pix.tree(("9", ("7", "3", "5"), ("8", "2", "6")), dx=1.1, dy=1.0, color=YES, r=0.36, size=40), buff=0.8), r"too deep? Switch to a heap", NO),
                B.Panel(B.row(pix.cells(("2", "4", "7"), color=HEAD, side=1.2, size=62), B.arrow(1.2, HEAD).rotate(PI), pix.cells(("5",), color=HEAD, lit=(0,), side=1.2, size=62), buff=0.4), r"small pieces: insert one by one", HEAD),
                B.Panel(B.row(B.pic("maze", 2.0), pix.math(r"\rightarrow", WHITE, 110), B.pic("shuffle", 2.0), buff=0.7), r"pdqsort: break up the bad patterns", LAM),
                B.Panel(B.row(pix.cells(("1", "4", "9"), color=YES, side=1.0, size=56), pix.cells(("2", "3", "8"), color=DATA, side=1.0, size=56), B.arrow(), pix.cells(("1", "2", "3", "4", "8", "9"), colors=[YES, DATA, DATA, YES, DATA, YES], side=1.0, size=56), buff=0.4), r"Timsort: merge what is already in order", YES),
                B.Panel(B.row(B.pic("clipboard", 2.4), B.named(label(r"which version?", font_size=70, color=GREY_A), r"which type?", GREY_A, 60), buff=0.9), r"so always say which library you measured", GREY_A),
            ])
        self.clear_scene()

    def topk(self):
        self.ask(r"The twenty largest of sixteen million keys. \\ Sort them all, or keep a heap of twenty?",
                 [r"sort them all", r"keep a heap of twenty"], 1,
                 say="You want the twenty largest of sixteen million keys. Sort everything, or keep a small heap?",
                 reveal="The heap: n log twenty instead of n log n, and most keys are rejected in one comparison.")
        t = load("topk")
        head = label(r"The top 20 of 16 million", font_size=34).to_edge(UP, buff=0.35)
        rows = [[r"sort everything", r"$O(n \log n)$", f"{t['sort'] * 1000:,.0f} ms"],
                [r"\texttt{nth\_element}, \ then sort 20", r"$O(n)$ expected", f"{t['nth_element'] * 1000:.0f} ms"],
                [r"\texttt{partial\_sort}", r"$O(n \log k)$", f"{t['partial_sort'] * 1000:.0f} ms"],
                [r"a heap of 20, \ one pass", r"$O(n \log k)$", f"{t['heap'] * 1000:.0f} ms"]]
        tab = grid_table([r"", r"cost", r"time"], rows, widths=[5.2, 2.8, 2.2], row_h=0.5, font_size=22,
                         mono_cols=(), colors=[[NO] * 3, [HEAD] * 3, [YES] * 3, [YES] * 3])
        tab.next_to(head, DOWN, buff=0.5).set_x(0)
        notes = VGroup(
            label(r"the Job's last step is exactly this: \ the 20 most frequent of 58,000 words", font_size=22,
                  color=WHITE),
            label(rf"the heap compares each key with its smallest member and almost always stops there: \ "
                  rf"{t['sort'] / t['heap']:.0f}$\times$ faster than sorting", font_size=22, color=YES),
            label('\\texttt{nth\\_element}: linear average complexity; \\\\ timings include extracting and sorting the selected twenty',
                  font_size=22, color=HEAD),
            label(r"ask for what you need: \ ``the top $k$'' is a different, \ easier problem than ``sorted''",
                  font_size=22, color=GREY_A),
        ).arrange(DOWN, buff=0.22).next_to(tab, DOWN, buff=0.45)
        with self.voiceover(
            
            "And often you don't need the whole list in order. <bookmark mark='a'/> Say you want only the twenty "
            "largest of sixteen million numbers, which is just how our Job ends. <bookmark mark='b'/> Here are "
            "four ways. Sorting everything does far too much. A small heap of twenty turns almost every number "
            "away at the door. All four give the same twenty. <bookmark mark='c'/> One library call, nth element, "
            "splits the big from the small in linear time on average, and then only twenty are left to sort. "
            "<bookmark mark='d'/> Which one wins depends on how many you want, and on the data. But before you "
            "tune a sort, ask whether you need one."
        ) as vo:
            self.play(FadeIn(head), FadeIn(VGroup(*tab.cells[0])), FadeIn(tab.rule))
            vo.wait_until("a")
            self.play(FadeIn(notes[0]))
            vo.wait_until("b")
            self.play(LaggedStart(*[FadeIn(VGroup(*r)) for r in tab.cells[1:]], lag_ratio=0.3), FadeIn(notes[1]))
            vo.wait_until("c")
            self.play(FadeIn(notes[2]))
            vo.wait_until("d")
            self.play(FadeIn(notes[3]))
        self.wait(0.3)
        self.clear_scene()
