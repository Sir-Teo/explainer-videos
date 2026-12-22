from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

from explainer.cs import *  # noqa: F403
from videos.cs.cs16.common import (CODE, COST, CTRL, DATA, FUNC, HEAD, LAM, NO, PART, YES, grid_table, load, mono,
                                   words)


class Practice(WatchScene):
    def construct(self):
        self.card()
        self.timsort()
        self.bug()
        self.external()

    def card(self):
        self.chapter(14, r"Sorting in practice", r"What do real libraries do?", lit=(2002,), extra=((2002, r"Peters: \ Timsort"),), part=PART, said="Chapter fourteen. Sorting in practice.")

    def timsort(self):
        self.ask(r"Python's sort, on data that's already sorted. \\ Comparisons?", [r"about $n \log n$", r"about $n$"], 1,
                 say="Python's sort on a list that's already sorted. How many comparisons?",
                 reveal="About n: Timsort finds the existing run and stops.")
        d = load("practice")
        head = label(r"Timsort: \ use the order that is already there", font_size=34).to_edge(UP, buff=0.3)
        rows = [[r["input"].replace("%", r"\%"), words(r["timsort"]), words(r["merge"])] for r in d["rows"]]
        tab = grid_table([rf"$n = {words(d['n'])}$", r"Python's \texttt{sorted}", r"our merge sort"], rows,
                         widths=[3.8, 3.2, 3.0], row_h=0.48, font_size=20, mono_cols=(),
                         colors=[[WHITE, YES, GREY_B]] * len(rows)).next_to(head, DOWN, buff=0.45)
        pts = VGroup(
            label(r"Timsort family, powersort merge policy here: \ find runs, \ extend short ones by "
                  r"insertion sort, \ merge them cleverly", font_size=20, color=GREY_A),
            label(r"sorted or reversed input: \ $n - 1$ comparisons; \ ten runs: \ a few merges", font_size=21,
                  color=YES),
            label(r"measured interpreter: \ " + d["python"].split(" (")[0]+r"; \ comparison wrapper, not elapsed time", font_size=20,
                  color=GREY_B),
            label(r"Rust changed both standard sorts in 1.81 (2024); \ inspected Go source uses a pdqsort variant", font_size=20,
                  color=GREY_B),
        ).arrange(DOWN, buff=0.13).to_edge(DOWN, buff=0.35)
        with self.voiceover(
            (
            "Existing order is useful information. <bookmark mark='a'/> We count comparisons made by this Python "
            "interpreter's sorted function through a comparison wrapper. These are comparison counts, not elapsed "
            "times. One input uses exactly a thousand random transpositions of an initially sorted "
            "hundred-thousand-element array; that is not exactly one percent of positions shuffled. <bookmark "
            "mark='b'/> Python's sort detects natural runs, extends short runs and merges them. Current "
            "measurements here use the interpreter reported on screen; its modern merge policy is powersort, "
            "within the Timsort family. <bookmark mark='c'/> Implementations evolve. Rust changed both standard "
            "sorting implementations in version one point eight one, so the old Timsort and pattern-defeating "
            "quicksort labels should not be read as current Rust guarantees. Go's inspected sort source uses a "
            "pattern-defeating quicksort variant with a heapsort fallback."
        )
        ) as vo:
            self.play(FadeIn(head))
            vo.wait_until("a")
            self.play(FadeIn(tab))
            vo.wait_until("b")
            self.play(FadeIn(pts[:2]))
            vo.wait_until("c")
            self.play(FadeIn(pts[2:]))
        self.wait(0.3)
        self.clear_scene()

    def bug(self):
        def runs(v, bad=()):
            # the stack of runs, the newest on top
            return VGroup(*[Rectangle(width=0.62 * x, height=0.46, stroke_width=0, fill_color=NO if k in bad else YES, fill_opacity=0.9) for k, x in reversed(list(enumerate(v)))]).arrange(DOWN, buff=0.1)
        with self.voiceover(
            (
            "The historical Timsort bug shows why an invariant must hold everywhere it is needed. <bookmark "
            "mark='a'/> The old merge policy intended run lengths to grow fast enough down the pending stack to "
            "keep its height logarithmic. <bookmark mark='b'/> In 2015, de Gouw and colleagues found that local "
            "repairs near the top did not always restore the required invariant deeper down. Their verification "
            "work led to a constructed input that exhausted the allocated Java run stack. <bookmark mark='c'/> "
            "Implementations adopted repairs, and merge policies later evolved; this is a historical case study, "
            "not a claim that the measured modern Python sort still has that failure. Part 54 returns to the role "
            "of machine-checked proofs."
        )
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(B.row(B.pic("code_page", 2.6), D.magnifier(0.9), buff=0.9), r"a bug in Timsort, found by proof", HEAD),
                B.Panel(B.row(runs((8, 5, 2.6, 1.4)), pix.math(r"r_{i-2} > r_{i-1} + r_i", YES, 100), buff=1.0), r"the rule: runs shrink fast up the stack", GREY_A),
                B.Panel(B.row(runs((8, 4.2, 4.8, 2.6, 1.4), bad=(1, 2)), B.arrow(), B.pic("explosion", 2.4), buff=0.8), r"broken lower down: one input overflowed the stack", NO),
                B.Panel(B.row(D.wrench(2.0), B.pic("shield_check", 2.4), buff=1.0), r"repaired since; Part 54 returns to proof", HEAD),
            ])
        self.clear_scene()

    def external(self):
        d = load("practice")
        head = label(r"When the data does not fit: \ external merge sort", font_size=34).to_edge(UP, buff=0.3)
        pts = VGroup(
            label(r"1. \ read what fits in memory, \ sort it, \ write it out as a \textbf{run}", font_size=22,
                  color=GREY_A),
            label(r"2. \ merge $k$ runs at once with a heap, \ one block of each in memory", font_size=22,
                  color=GREY_A),
            label(r"\textbf{replacement selection}: \ iid continuous input, long-run expected run length about $2M$ "
                  r"\ (Knuth)", font_size=22, color=YES),
            label(rf"ours: \ $M = {words(d['rs_m'])}$, \ {words(d['rs_records'])} random records: \ {d['rs_runs']} runs, "
                  rf"\ the inner ones average {d['rs_mean']:,.0f}", font_size=22, color=YES),
            label(r"on sorted input, \ a single run: \ the whole file", font_size=21, color=GREY_B),
            label(r"the cost that matters is passes over the disk: \ the external-memory model of chapter 1",
                  font_size=21, color=HEAD),
        ).arrange(DOWN, buff=0.2).next_to(head, DOWN, buff=0.55)
        with self.voiceover(
            "Sorting a file larger than memory changes what is expensive. <bookmark mark='a'/> Read as much as "
            "fits, sort it, and write it back as a sorted run. <bookmark mark='b'/> Then merge many runs at once, "
            "keeping one block of each in memory and a heap to pick the smallest head. <bookmark mark='c'/> A "
            "classic trick makes the runs longer than memory. Replacement selection keeps a heap of M records: "
            "output the smallest, read the next record, and if it is still at least the last output, it joins the "
            "current run. Knuth showed that on random input the runs average two M. <bookmark mark='d'/> Ours, "
            "with a thousand records of memory, made runs averaging two thousand. <bookmark mark='e'/> On sorted "
            "input it makes one run: the whole file. <bookmark mark='f'/> Fewer runs means fewer passes over the "
            "disk, which is the cost that matters in the external-memory model, and in every database's sort."
        ) as vo:
            self.play(FadeIn(head))
            for mk, p in zip("abcdef", pts):
                vo.wait_until(mk)
                self.play(FadeIn(p))
        self.wait(0.3)
        self.clear_scene()
