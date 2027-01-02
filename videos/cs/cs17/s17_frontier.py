from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

import numpy as np

from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs17.common import (BG, CODE, COST, CTRL, DATA, FUNC, HEAD, LAM, NO, PART, YES, grid_table, load,
                                   mono, words)


class Frontier(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.yao()
        self.optimality()
        self.learned()
        self.open_()

    def way_in(self):
        with self.voiceover(
            "A theatre with a thousand seats is almost full. <bookmark mark='a'/> You feel your way through the "
            "dark, trying one seat after another at random. With ten of them free, expect about ninety tries. "
            "<bookmark mark='b'/> In 1985 a famous computer scientist guessed that, in a hash table, you couldn't "
            "do much better. <bookmark mark='c'/> In 2025 three researchers showed that you can. One of them had "
            "started on it as a student who had never heard of the guess."
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(picture("stage + crowd"), r"almost every seat is taken"),
                B.Panel(B.row(B.many(lambda k: pix.box(' ', color='#4CD98A' if k == 23 else '#6B7688', w=0.5, h=0.5), 40, 10, 0.12)), r"one try after another, in the dark"),
                B.Panel(picture("lock"), r"1985: no better way?"),
                B.Panel(picture("p3 > light_bulb"), r"2025: there is"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(16, r"Frontier: \ how good can a data structure be?", r"Are the textbook bounds the "
                            r"truth?", lit=(2025,), extra=((1985, r"Yao: \ uniform hashing is optimal?"),
                                                           (2025, r"Farach-Colton, \ Krapivin and Kuszmaul")), part=PART, said="Chapter sixteen. Frontier: how good can a data structure be?")

    def yao(self):
        d = load("frontier")
        head = label(r"Nearly full hashing: \ experiment and theorem have different models", font_size=31).to_edge(UP, buff=0.3)
        rows = d["rows"]
        ax = Axes(x_range=[0, 2.15, 0.5], y_range=[0, 2.15, 0.5], x_length=5.5, y_length=3.6,
                  axis_config={"color": GREY_D, "include_numbers": False}).to_edge(LEFT, buff=0.8).shift(DOWN * 0.05)
        xs = [np.log10(1 / r["delta"]) for r in rows]
        def line(key, col, dashed=False):
            pts = [ax.c2p(x, np.log10(r[key])) for x, r in zip(xs, rows)]
            curve = VMobject(color=col, stroke_width=3).set_points_as_corners(pts)
            return DashedVMobject(curve, num_dashes=24).set_color(col) if dashed else VGroup(curve, *[Dot(p, radius=0.05, color=col) for p in pts])
        measured = line("measured", DATA)
        expected = line("finite_expectation", HEAD, True)
        xt = VGroup(*[label(t, font_size=15, color=GREY_B).next_to(ax.c2p(v, 0), DOWN, buff=0.1)
                      for v, t in ((0.30103, r"$1/2$"), (1, r"$1/10$"), (2, r"$1/100$"))])
        yt = VGroup(*[label(t, font_size=15, color=GREY_B).next_to(ax.c2p(0, v), LEFT, buff=0.1)
                      for v, t in ((0, "1"), (1, "10"), (2, "100"))])
        xl = label(r"free fraction $\delta$ \ (log scale)", font_size=17, color=GREY_B).next_to(xt, DOWN, buff=0.12)
        yl = label(r"probes to first empty slot \ (log scale)", font_size=17, color=GREY_B).next_to(ax, UP, buff=0.1).align_to(ax, LEFT)
        experiment = VGroup(
            label(r"fixed occupancy; \ fresh uniform permutation per trial", font_size=19, color=DATA),
            MathTex(r"\mathbb E[P]=\frac{m+1}{f+1},\quad f=m\delta", font_size=29, color=HEAD),
            label(r"8,192 slots; \ 5,000 independent trials per point", font_size=18, color=GREY_B),
        ).arrange(DOWN, buff=0.15).next_to(xl, DOWN, buff=0.22)
        theorem = VGroup(
            label(r"2025: \ no reordering, \ per-key random probe sequences", font_size=20, color=LAM),
            label(r"funnel: \ $O(\log^2(1/\delta))$ worst-case expected query/insert", font_size=19, color=YES),
            label(r"elastic: \ $O(1)$ amortized expected positive-query probes", font_size=19, color=YES),
            label(r"$O(\log(1/\delta))$ worst-case expected query/insert", font_size=19, color=YES),
            label(r"load-range and random-probing assumptions apply", font_size=18, color=GREY_B),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.19).move_to([3.6, 1.3, 0])
        if theorem.width > 6.1: theorem.scale_to_fit_width(6.1)
        recent = VGroup(
            label(r"2026 preprints: \ model choices matter", font_size=21, color=HEAD),
            label(r"full occupancy: \ non-oblivious hashing under hash assumptions", font_size=18, color=GREY_A),
            label(r"incremental insertion: \ constant expected bounds with reordering", font_size=18, color=GREY_A),
            label(r"braided cuckoo: \ $1-\varepsilon$ load, \ logarithmic in $1/\varepsilon$ with high probability", font_size=18, color=GREY_A),
            label(r"selected abstracts checked 10 Nov 2026; \ no implementations benchmarked", font_size=17, color=GREY_B),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.18).move_to([3.6, -1.15, 0])
        if recent.width > 6.1: recent.scale_to_fit_width(6.1)
        note = label(r"query probes count sequence position; \ "
                     r"bounds are not benchmark curves", font_size=17, color=GREY_B).move_to([3.6, -2.9, 0])
        if note.width > 6.1: note.scale_to_fit_width(6.1)
        with self.voiceover(
            
            "How long does it take to find one of the last free places? <bookmark mark='a'/> Try the slots in a "
            "random order until one is free. With m slots and f of them free, you expect m plus one over f plus "
            "one tries. <bookmark mark='b'/> We ran five thousand trials for each point, and they sit on that "
            "line. <bookmark mark='c'/> The results of 2025 choose the order more cleverly, and never move a key "
            "once it's in. One is called funnel hashing. Even its worst search or insertion is expected to take "
            "only about the square of a logarithm. <bookmark mark='d'/> The other, elastic hashing, finds a key "
            "that's there in a constant number of tries, averaged over the table. These are promises about "
            "averages, under the paper's assumptions, and not limits on every single try. <bookmark mark='e'/> "
            "More has come in 2026, including ways to fill a table completely. Those are preprints. We've read "
            "what they claim, but we haven't checked every proof, or built any of them."
        ) as vo:
            self.play(FadeIn(head), Create(ax), FadeIn(xt), FadeIn(yt), FadeIn(xl), FadeIn(yl), FadeIn(experiment))
            vo.wait_until("a"); self.play(Create(expected))
            vo.wait_until("b"); self.play(Create(measured))
            vo.wait_until("c"); self.play(FadeIn(theorem[:2]))
            vo.wait_until("d"); self.play(FadeIn(theorem[2:]), FadeIn(note))
            vo.wait_until("e"); self.play(FadeIn(recent))
        self.wait(0.3)
        self.clear_scene()

    def optimality(self):
        self.ask(r"Is there a search tree within a constant factor \\ of the best, for every access sequence?",
                 [r"yes, proved", r"open since 1985"], 1,
                 say="Is there a binary search tree that is within a constant factor of the best possible, on every access "
                     "sequence?",
                 reveal="Nobody knows. Sleator and Tarjan conjectured that splay trees are, in 1985, and it's still open.")
        with self.voiceover(
            "Dynamic optimality remains a demanding sequence question. <bookmark mark='a'/> Can an online"
            " binary-search-tree algorithm stay within a constant factor of the best offline execution, "
            "under the same model and initialization convention? Splay and Greedy are central candidates."
            " <bookmark mark='b'/> Splay already has strong locality theorems; those do not establish "
            "constant competitiveness on every sequence. <bookmark mark='c'/> Tango's log-log competitive"
            " ratio is a historical benchmark for general trees. Selected 2026 preprints state improved "
            "sublogarithmic competitive bounds specifically for Splay and Greedy. We identify their "
            "preprint status and checked scope in the notes. <bookmark mark='d'/> The geometric view asks"
            " for arborally satisfied point sets, a precise rectangle condition, rather than saying every"
            " rectangle is nonempty. <bookmark mark='e'/> None of these selected statements resolves the "
            "constant-factor conjecture. This is a dated snapshot, not an exhaustive literature survey."
        ) as vo:
            B.storyboard(self, vo, ["a", "b", "c", "Selected 2026", "d", "e"], [
                B.Panel(B.pair(pix.tree(("", ("", "", ""), ("", "", ""))), B.pic("crystal"), h=2.6, w=3.6, buff=0.7), r"as good as seeing the future?"),
                B.Panel(B.pair(pix.tree(("", ("", "", ""), ("", "", ""))), B.say_(r"?", "#FF7A7A"), h=2.6, w=3.6, buff=0.7), r"splay: strong, but unproved"),
                B.Panel(B.pair(B.say_(r"$\log\log n$", "#4CD98A"), D.trophy(2.0), h=2.6, w=3.6, buff=0.7), r"Tango, long the best guarantee"),
                B.Panel(B.pair(D.newspaper(2.4), B.say_(r"2026", "#B79CFF"), h=2.6, w=3.6, buff=0.7), r"new bounds claimed: still preprints"),
                B.Panel(B.pair(B.pic("scatter"), pix.math(r"\square"), h=2.6, w=3.6, buff=0.7), r"the same question, in points and rectangles"),
                B.Panel(B.pair(B.say_(r"?", "#48D6C8"), B.pic("lock"), h=2.6, w=3.6, buff=0.7), r"still open"),
            ])
        self.clear_scene()

    def learned(self):
        with self.voiceover(
            
            "Two more directions are worth watching. <bookmark mark='a'/> The first is about limits. Say you want "
            "the nearest key below yours. How much memory must any method look at? It depends on how large the "
            "keys are, and how much space you allow. <bookmark mark='b'/> Running totals that keep changing have "
            "limits too. Past a certain point, faster updates mean slower answers. <bookmark mark='c'/> The "
            "second is learned indexes: train a small model to guess where a key sits. <bookmark mark='d'/> The "
            "guess still has to be checked and corrected, and the model has to keep up as the data change. It "
            "helps with some data, and can be thrown by others. <bookmark mark='e'/> So ask of any such structure "
            "what exactly it promises, and when."
        ) as vo:
            B.storyboard(self, vo, "abcde", [
                B.Panel(B.row(B.pic("light_bulb", 2.6), pix.math("?", HEAD, 180), buff=0.8), r"two directions", HEAD),
                B.Panel(B.row(B.named(pix.cells([""] * 5, color=GREY_B, side=0.8), r"space", GREY_A, 54), pix.math(r"\leftrightarrow", HEAD, 140), B.named(B.pic("clock", 1.8), r"time", GREY_A, 54), buff=0.9), r"finding a neighbour: what it must cost", GREY_A),
                B.Panel(B.row(B.named(pix.cells(("$+$",), color=CTRL, side=1.4, size=76), r"updates", GREY_A, 54), pix.math(r"\leftrightarrow", HEAD, 140), B.named(pix.math(r"\Sigma", YES, 150), r"sums", GREY_A, 54), buff=0.9), r"fast updates, or fast sums", GREY_A),
                B.Panel(B.row(pix.math(r"x", DATA, 130), B.arrow(), B.pic("ecdf", 2.6), B.arrow(), pix.math(r"\text{position}", YES, 90), buff=0.5), r"learn where the keys lie, and guess", YES),
                B.Panel(B.row(pix.cells([""] * 9, color=DATA, lit=(3, 4, 5), side=0.9), D.magnifier(0.9), buff=0.7), r"then check, and correct", YES),
                B.Panel(B.row(B.pic("seal", 2.4), pix.math(r"\text{if}\ldots", HEAD, 130), buff=0.8), r"which promises, under which assumptions?", HEAD),
            ])
        self.clear_scene()

    def open_(self):
        with self.voiceover(
            
            "These questions are still open. <bookmark mark='a'/> Is any search tree, splay or another, always "
            "within a constant factor of the best? <bookmark mark='b'/> How fast is a pairing heap? It depends on "
            "which kind you mean, and a result for one doesn't carry over to another. <bookmark mark='c'/> How "
            "full can a hash table get and stay fast? That depends on what you allow: moving keys, deleting them, "
            "or assuming a perfect hash. <bookmark mark='d'/> What has to be true of the data before you can rely "
            "on a learned index? <bookmark mark='e'/> The last exercise is a way into the first of these. It's a "
            "plan for exploring, and nobody has the answer yet."
        ) as vo:
            B.storyboard(self, vo, "abcde", [
                B.Panel(B.row(B.pic("light_bulb", 2.8), label("?", font_size=180, color=HEAD), buff=0.7), r"open questions", HEAD),
                B.Panel(B.row(pix.tree(("8", ("4", "2", "6"), ("12", "10", "14")), dx=1.4, dy=1.15, color=YES, r=0.42, size=44), pix.math(r"O(1)\times \text{best}\,?", HEAD, 90), buff=0.9), r"is one search tree nearly best for everything?", GREY_A),
                B.Panel(B.row(pix.tree(("1", "4", ("2", "7"), "5"), dx=1.3, dy=1.2, color=LAM, r=0.42, size=44), pix.math("?", HEAD, 180), buff=0.9), r"pairing heaps: which kind, and which rules?", GREY_A),
                B.Panel(B.row(pix.cells([""] * 10, color=DATA, lit=range(9), side=0.9), pix.math("?", HEAD, 170), buff=0.7), r"tables almost full: what is allowed?", GREY_A),
                B.Panel(B.row(B.pic("ecdf", 2.4), B.arrow(), B.pic("two_humps", 2.4), pix.math("?", HEAD, 170), buff=0.6), r"learned indexes, when the data move", GREY_A),
                B.Panel(B.row(pix.tree(("8", "4", "12"), dx=1.4, dy=1.15, color=YES, r=0.42, size=44), B.pic("clipboard", 2.4), buff=1.0), r"the research problem: the first one", HEAD),
            ])
        self.clear_scene()
