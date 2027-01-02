from __future__ import annotations

from explainer.endscreen import end_screen
from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

from explainer import narration_credit
from explainer.cs import *  # noqa: F403
from videos.cs.cs24.common import (BG, COST, CTRL, DATA, HEAD, LAM, NO, PART, YES, load)


class Outro(WatchScene):
    def construct(self):
        self.recap()
        self.payoffs()
        self.practice()
        self.problems()
        self.next_time()
        self.references()
        end_screen(self)

    def recap(self):
        head = label(rf"Part {PART}: \ Algorithms in Practice", font_size=38).to_edge(UP, buff=0.3)
        with self.voiceover(
            
            "So, what did we build? Prefix sums, which answer a question with one subtraction. Fenwick and "
            "segment trees, for when the numbers keep changing. Two overlapping windows for a static range. "
            "Candidates you can safely forget, and word packing, which asks sixty-four questions at once. Then we "
            "timed concrete native programs, and saw the same big O cost very different amounts. The Job's new "
            "version is the fastest we've made, and we checked every word it counted."
        ) as vo:
            self.play(FadeIn(head), run_time=0.4)
            B.mosaic(self, [
                (pix.cells(("1", "3", "6", "10", "15"), lit=(4,)), r"prefix sums", DATA),
                (pix.tree(("10", ("3", "1", "2"), ("7", "3", "4"))), r"Fenwick; \ segment trees", LAM),
                (pix.cells(("5", "2", "8", "6", "9"), lit=(1,)), r"sparse tables; \ LCA", HEAD),
                (pix.over(pix.bits("10110100"), pix.bits("01101001"), buff=0.3), r"bits; \ the Four Russians", CTRL),
                (B.pic("bars_two"), r"same big-O, \ measured", NO),
                (pix.job(), r"the Job: \ ledger row 10", COST),
            ], cols=3, vo=vo, marks=["Prefix sums", "Fenwick and", "static range", "word packing", "concrete native", "The Job's"])
        self.wait(0.5)
        self.clear_scene()
        self.checkpoint(
            [(r"Why can benchmarks mislead?", r"Layout, alignment and noise shift the timings"),
             (r"What did the engineered Job keep the same?", r"Its big-O")],
            narration="Last checkpoint. Why can a benchmark mislead? And what did the engineered Job keep the same?",
            answers_narration="Layout, alignment and noise can move timings more than the change you're measuring. And its "
                              "big-O: everything else changed.")

    def payoffs(self):
        card = payoff_card([
            (r"B+ trees and vectorized query execution", [35]),
            (r"ancestor queries and DAG merge bases", [41]),
            (r"columnar files and SIMD scans", [46]),
            (r"galloping intersection and SIMD posting-list codecs", [47]),
            (r"caches, \ tail latency and p99 against load", [48]),
            (r"the roofline: \ when memory, \ not arithmetic, \ is the limit", [60]),
        ], font_size=23)
        with self.voiceover(
            
            "Where this comes back. Databases lay out their trees and bitmaps like this. Version control looks "
            "for shared ancestors. Search engines skip through lists and unpack numbers many at a time. Large "
            "services care about the slowest requests, and have to measure them honestly. And one day the limit "
            "won't be arithmetic at all, but how fast memory can feed it."
        ):
            self.play(FadeIn(card.head), LaggedStart(*[FadeIn(r, shift=RIGHT * 0.15) for r in card.rows],
                                                     lag_ratio=0.3), run_time=3.0)
        self.wait(0.5)
        self.clear_scene()

    def practice(self):
        card = practice_card([
            (r"interviews", r"the twenty patterns of chapter 13, \ with complexity and edge cases"),
            (r"databases", r"B+ trees, \ bitmaps, \ vectorized scans, \ radix-partitioned joins"),
            (r"search", r"posting lists, \ galloping, \ SIMD decoding, \ top-$k$ heaps"),
            (r"games, \ finance", r"Fenwick trees for leaderboards and order books; \ segment trees for ranges"),
            (r"performance work", r"profilers, \ microbenchmarks with confidence intervals, \ layouts before "
                                  r"algorithms"),
        ])
        with self.voiceover(
            
            "In practice, interviews test these patterns. Databases and search engines are built from wide trees, "
            "bitmaps and vector scans. Games and stock exchanges keep their rankings in Fenwick and segment "
            "trees. And making a program faster starts with a profiler and an honest benchmark, and usually ends "
            "with a better memory layout."
        ):
            self.play(FadeIn(card.head), LaggedStart(*[FadeIn(r, shift=RIGHT * 0.15) for r in card.rows],
                                                     lag_ratio=0.35), run_time=3.0)
        self.wait(0.3)
        self.clear_scene()

    def problems(self):
        ps = problem_set([
            r"Prove that a Fenwick prefix query visits at most $\lfloor \log_2 n \rfloor + 1$ cells, \ and that its "
            r"ranges tile $[1, i]$.",
            r"Prove that the sliding-window maximum's deque does at most $2n$ pushes and pops in total.",
            r"Show that every range-minimum query is a lowest-common-ancestor query in the Cartesian tree, \ and "
            r"build the tree in $O(n)$.",
            r"Prove that enumerating every submask of every mask of $n$ bits takes exactly $3^n$ steps.",
            r"\textit{Build.} \ Specify a bounded Pebble Fenwick design: fixed vocabulary, word lengths, counter width. \ "
            r"Check the notes' arithmetic trace before attempting a port.",
            r"$\bigstar$ \textit{Research.} \ Reproduce the IID fixed-slope mean-exit baseline; \ "
            r"compare real and shuffled gaps across scales. \ A finite anchored-fit slope is not a new asymptotic law.",
        ], font_size=22)
        with self.voiceover(
            
            "Six exercises are in the notes, each with guidance. Try one before you read it. The fifth asks you "
            "to design a Fenwick tree that would fit on Pebble, our own computer. The last is a small research "
            "project: make a known result appear first, then test real data, and write down what fails as well as "
            "what works."
        ):
            self.play(FadeIn(ps.head), LaggedStart(*[FadeIn(r) for r in ps.rows], lag_ratio=0.3), run_time=3.0)
        self.wait(6.0)
        self.clear_scene()

    def next_time(self):
        with self.voiceover(
            
            "Next time, we meet the limits. There's one problem no program can solve. <bookmark mark='a'/> And it "
            "isn't alone. The same wall stands in front of almost every question about what a program does, in "
            "front of equations in whole numbers, <bookmark mark='b'/> in front of tilings of the plane, and in "
            "<bookmark mark='c'/> Gödel's theorem. It all comes from one small fact: a program can print its own "
            "source. <bookmark mark='d'/> And the busy beaver marks the place where proof itself runs out. Part "
            "25, Undecidable."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.row(B.pic("maze", 2.4), pix.cross(1.2), buff=0.9), r"next: limits", HEAD),
                B.Panel(B.row(B.pic("code_page", 2.4), D.magnifier(1.0), pix.cross(1.1), buff=0.8), r"what programs do: never decidable in general", DATA),
                B.Panel(B.row(B.pic("tiles", 2.8), pix.math(r"p(x, y) = 0\,?", YES, 100), buff=1.0), r"equations, and tilings of the plane", YES),
                B.Panel(B.row(B.pic("code_page", 2.2), B.arrow(), B.pic("code_page", 2.2), pix.math("G", LAM, 170), buff=0.7), r"G\"odel, from a program that prints itself", LAM),
                B.Panel(B.row(pix.math(r"BB(n)", HEAD, 170), pix.math("?", HEAD, 180), buff=0.6), r"and the place where proof runs out", HEAD),
            ])
        self.clear_scene()

    def references(self):
        card = reference_card(
            [r"Skiena, \textit{The Algorithm Design Manual}; \ Bentley, \textit{Programming Pearls}; \ Warren, "
             r"\textit{Hacker's Delight}",
             r"Laaksonen, \textit{Guide to Competitive Programming}; \ Halim and Halim, \textit{Competitive "
             r"Programming}",
             r"M\"uller-Hannemann and Schirra (eds.), \textit{Algorithm Engineering}; \ P\'olya, \textit{How to Solve "
             r"It}"],
            [r"Fenwick (1994); \ Bender and Farach-Colton (2000); \ Fischer and Heun (2011); \ Horowitz and Sahni "
             r"(1974)",
             r"Arlazarov, Dinic, Kronrod and Faradzev (1970); \ Allison and Dix (1986); \ Hyyr\"o (2004)",
             r"Khuong and Morin (2017); \ Langdale and Lemire (2019); \ Mytkowicz et al. (2009); \ Curtsinger and "
             r"Berger (2013)",
             r"Kraska et al. (2018); \ Ferragina and Vinciguerra (2020); \ Purohit, Svitkina and Kumar (2018); \ "
             r"Lykouris and Vassilvitskii (2018)"])
        credit = note(rf"narration: \ {narration_credit()}", font_size=18).to_edge(DOWN, buff=0.15)
        with self.voiceover("The books and papers this part follows are on screen and in the notes. Thank you for "
                            "watching."):
            self.play(FadeIn(card), FadeIn(credit))
        self.wait(4.0)
        self.clear_scene()
