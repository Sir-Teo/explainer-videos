from __future__ import annotations

from explainer import storyboard as B
from explainer.boards import picture
from explainer.industry import draw as D
from explainer.cs import *  # noqa: F403
from videos.cs.cs17.common import (BG, CODE, COST, CTRL, DATA, FUNC, HEAD, LAM, NO, PART, YES, bar_chart, grid_table,
                                   load, mono, words)


class Practice(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.libraries()
        self.native()

    def way_in(self):
        with self.voiceover(
            "Two recipes have the same number of steps. <bookmark mark='a'/> In one kitchen, everything you need "
            "is on the table in front of you. <bookmark mark='b'/> In the other, every ingredient is in a "
            "different room, and each step begins with a walk. <bookmark mark='c'/> Equal on paper, and not at "
            "all in the kitchen. It's the same with real hash tables."
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(B.row(D.book(2.2), B.say_(r'='), D.book(2.2), buff=0.8), r"the same number of steps"),
                B.Panel(picture("can + loaf + bottle + cheese"), r"all of it within reach"),
                B.Panel(B.row(B.door(2.4), B.arrow(), D.can(1.6), B.arrow(), B.door(2.4), B.arrow(), D.loaf(1.3), buff=0.4), r"every step is a walk"),
                B.Panel(picture("scales > clock"), r"equal on paper, not on the clock"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(14, r"Hash tables in practice", r"What do real systems build?", lit=(2017,), extra=((2012, r"SipHash"), (2017, r"Swiss tables")), part=PART, said="Chapter fourteen. Hash tables in practice.")

    def libraries(self):
        self.ask(r"Two hash tables with the same big-O. \\ What decides which is faster?",
                 [r"nothing: same big-O, same speed", r"constants and memory layout"], 1,
                 say="Two hash tables with the same big-O. What decides which one is faster?",
                 reveal="Constants and memory layout: probes that stay in one cache line win.")
        head = label(r"What the standard libraries chose", font_size=34).to_edge(UP, buff=0.3)
        rows = [
            [r"Python \texttt{dict}", r"open addressing, \ perturbed probing; \ compact entry array, \ insertion "
                                      r"order kept \ (3.7)", r"SipHash for strings"],
            [r"Java \texttt{HashMap}", r"chaining; \ a long chain becomes a red--black tree \ (Java 8)",
             r"key's \texttt{hashCode}"],
            [r"C++ \texttt{std::unordered\_map}", r"common node-based implementations; \ reference stability constrains layout",
             r"\texttt{std::hash}"],
            [r"Rust \texttt{HashMap}, \ Abseil", r"Swiss family: \ grouped metadata scans; \ width depends on target",
             r"SipHash, \ or a fast keyed hash"],
            [r"Go \texttt{map}", r"Swiss tables with 8-slot groups \ (Go 1.24)", r"per-map random seed; \ platform-dependent hash"],
        ]
        tab = grid_table([r"library", r"collisions", r"hash"], rows, widths=[3.6, 6.8, 3.0], row_h=0.66,
                         font_size=19, mono_cols=(), colors=[[DATA, GREY_A, GREY_B]] * len(rows)).next_to(
            head, DOWN, buff=0.5)
        note_ = label(r"randomization varies: \ ordinary Java hashCode and C++ std::hash are not secret-key defenses", font_size=22,
                      color=YES).next_to(tab, DOWN, buff=0.5)
        with self.voiceover(
            
            "What did the people who write the standard libraries choose? <bookmark mark='a'/> Python keeps "
            "everything in one table, and since version three point seven it promises to remember the order you "
            "added things. Java uses chains, and can turn a long one into a tree. C++ libraries usually give each "
            "entry a node of its own, so that it never has to move. Rust uses a design called a Swiss table, "
            "which checks a whole group of slots at once. Go has done so too since version one point twenty-four. "
            "<bookmark mark='b'/> Their defences differ as well. Python and Rust mix a random secret into the "
            "hash of a string. Java and ordinary C++ generally don't. So if strangers can choose your keys, find "
            "out what your own library does."
        ) as vo:
            self.play(FadeIn(head))
            vo.wait_until("a")
            self.play(FadeIn(tab.rule), LaggedStart(*[FadeIn(VGroup(*r)) for r in tab.cells], lag_ratio=0.35),
                      run_time=4)
            vo.wait_until("b")
            self.play(FadeIn(note_))
        self.wait(0.3)
        self.clear_scene()

    def native(self):
        d = load("practice")
        head = label(r"The Job, \ natively, \ on this machine", font_size=34).to_edge(UP, buff=0.3)
        vals = [d["python"], d["unordered_map"], d["open addressing"]]
        names = [r"Python \texttt{dict}", r"C++ \texttt{unordered\_map}", r"C, \ open addressing"]
        ch = bar_chart(vals, names, [GREY_A, LAM, YES], height=3.2, bar_w=1.2, gap=1.3,
                       fmt_=lambda v: f"{v:.2f} s" if v >= 1 else f"{1000 * v:.0f} ms", font_size=20).move_to(
            LEFT * 2.0 + DOWN * 0.3)
        side = VGroup(
            label(rf"all thirty novels, \ {d['bytes'] / 1e6:.1f} MB: \ count + top twenty; \ file input excluded", font_size=21,
                  color=GREY_A),
            label(r"every output checked against the reference", font_size=21, color=GREY_B),
            label(rf"C: \ {d['bytes'] / d['open addressing'] / 1e6:.0f} MB per second, \ about "
                  rf"{1e9 * d['open addressing'] / d['bytes']:.1f} ns per byte", font_size=22, color=YES),
            label(r"complete implementations differ; \ this does not isolate container cost", font_size=21, color=GREY_A),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.25).to_edge(RIGHT, buff=0.5)
        if side.width > 5.6:
            side.scale_to_fit_width(5.6).to_edge(RIGHT, buff=0.5)
        with self.voiceover(
            
            "So how fast is the whole chore, on a real machine? <bookmark mark='a'/> Each program counts all "
            "thirty novels and picks the top twenty, and every report matches. The bars show the best of several "
            "runs. <bookmark mark='b'/> Reading the files isn't included. <bookmark mark='c'/> These are whole "
            "programs, in different languages with different hash functions. So the gap isn't the cost of the "
            "hash table alone."
        ) as vo:
            self.play(FadeIn(head), FadeIn(ch[0]), FadeIn(ch.names))
            vo.wait_until("a")
            self.play(LaggedStart(*[GrowFromEdge(b, DOWN) for b in ch.bars], lag_ratio=0.3), FadeIn(ch.vals),
                      FadeIn(side[:2]), run_time=2)
            vo.wait_until("b")
            self.play(FadeIn(side[2]))
            vo.wait_until("c")
            self.play(FadeIn(side[3]))
        self.wait(0.3)
        self.clear_scene()
