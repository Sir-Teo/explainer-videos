from __future__ import annotations

from explainer.endscreen import end_screen
from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

from explainer import narration_credit
from explainer.cs import *  # noqa: F403
from videos.cs.cs16.common import (BG, CODE, COST, CTRL, DATA, FUNC, HEAD, LAM, NO, PART, YES, load, mono,
                                   value_bars)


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
        head = label(rf"Part {PART}: \ Counting Steps", font_size=38).to_edge(UP, buff=0.3)
        with self.voiceover(
            (
            
            
            
            "So this is how you count. Say what a step is. Watch how it grows. Count what's out of order. Cut a "
            "problem in pieces, and add up the levels. We proved that no sort by comparing can beat n log n, and "
            "then got round it by not comparing. We trusted luck, and measured how far it can be trusted. We "
            "found the middle of a crowd without lining it up. And the Job, which nine films of better machines "
            "had sped up, got faster again on the same machine, because of a better idea."
        )
        ) as vo:
            self.play(FadeIn(head), run_time=0.4)
            B.mosaic(self, [
                (B.pic("curves_race"), r"orders of growth", DATA),
                (value_bars([1, 2, 4, 5, 6, 3], labels=False), r"invariants and inversions", YES),
                (pix.tree((r"$n$", (r"$\frac{n}{2}$", r"$\frac{n}{4}$", r"$\frac{n}{4}$"), (r"$\frac{n}{2}$", r"$\frac{n}{4}$", r"$\frac{n}{4}$"))), r"the master theorem", LAM),
                (pix.tree(("?", ("?", "1", "2"), ("?", "3", "4")), lit=(0, 1, 3)), r"the lower bound", HEAD),
                (pix.cells(("2", "1", "3", "9", "7", "8"), lit=(2,)), r"quicksort's $2n \ln n$", CTRL),
                (pix.tape(("", "", "?", "", ""), head=2), r"linear selection", FUNC),
            ], cols=3, vo=vo, marks=["Watch how", "out of order", "Cut a problem", "We proved", "We trusted", "We found"])
        self.wait(0.5)
        self.clear_scene()
        self.checkpoint(
            [(r"Amortized cost: average over what?", r"Any sequence of operations, not random inputs"),
             (r"What does the master theorem compare?", r"The work at the root against the number of leaves")],
            narration="Last checkpoint. Amortized cost is an average over what? And what does the master theorem compare?",
            answers_narration="Over any sequence of operations, with no randomness. And the work at the root against the "
                              "number of leaves.")

    def payoffs(self):
        card = payoff_card([
            (r"hash tables: \ the Job in expected linear time, \ ledger row 8", [17]),
            (r"heaps in Dijkstra's algorithm; \ graph search", [18]),
            (r"divide and conquer, \ dynamic programming", [19]),
            (r"randomized algorithms and concentration", [20]),
            (r"suffix arrays: \ sorting all the suffixes", [21]),
            (r"lower bounds, \ and P against NP", [26]),
            (r"sort-merge joins and external sorting", [35]),
            (r"MapReduce's shuffle: \ a distributed sort", [39]),
        ], font_size=24)
        with self.voiceover(
            "This comes back. In the next film we get rid of the sort as well. Heaps will find the shortest way "
            "across a map. Cutting problems into pieces gets a film of its own, and so does luck. And when a "
            "table is too big for one computer's memory, or for one computer, it's sorting again that saves the "
            "day."
        ):
            self.play(FadeIn(card.head), LaggedStart(*[FadeIn(r, shift=RIGHT * 0.15) for r in card.rows],
                                                     lag_ratio=0.3), run_time=3.0)
        self.wait(0.5)
        self.clear_scene()

    def practice(self):
        card = practice_card([
            (r"libraries", r"know your language's sort: \ stable or not, \ by key, \ worst case"),
            (r"review", r"sum actual iteration counts: \ nested syntax alone does not determine complexity"),
            (r"interviews", r"the first questions: \ complexity, \ an invariant, \ a recursion tree"),
            (r"data", r"database sorts depend on the execution plan, data size and memory budget"),
            (r"choosing", r"measure on real data: \ presorted input changes the winner"),
        ])
        with self.voiceover(
            (
            
            "In practice, don't write your own sort. Use the one in your library, and know two things about it: "
            "what it does with equal items, and how bad it can get. When you see one loop inside another, don't "
            "say n squared at once. Count how often the inner one really runs. And when you time something, use "
            "data like your own, and check that the answer is right. A fast wrong answer is worth nothing."
        )
        ):
            self.play(FadeIn(card.head), LaggedStart(*[FadeIn(r, shift=RIGHT * 0.15) for r in card.rows],
                                                     lag_ratio=0.35), run_time=3.0)
        self.wait(0.3)
        self.clear_scene()

    def problems(self):
        ps = problem_set([
            r"Show that insertion sort makes at most $I + n - 1$ comparisons, \ where $I$ is the number of "
            r"inversions, \ and that $\mathbb{E}[I] = n(n-1)/4$ for a random order.",
            r"Solve $T(n) = 4T(n/2) + n^2 \lg n$, \ where the master theorem's three cases do not apply, \ with a "
            r"recursion tree.",
            r"Prove that finding both the minimum and the maximum of $n$ items needs $\lceil 3n/2 \rceil - 2$ "
            r"comparisons, \ and give an algorithm that uses exactly that many.",
            r"Show that quickselect, \ asked for the minimum, \ makes $2n - 2H_n$ comparisons on average.",
            r"\textit{Build.} \ Rewrite the Job v1 with a radix sort on letters, \ in the Pebble language, \ and "
            r"compare its instruction count with the merge sort on our passages.",
            r"$\bigstar$ \textit{Research.} \ Sort $n$ word-size integers in $O(n)$ time on a word-RAM, \ or prove "
            r"that a specified restriction is necessary; \ fix word width, instructions and randomness first.",
        ], font_size=22)
        with self.voiceover(
            (
            
            "Here are six problems. Pause on any of them. Four are about counting, with a hint for each. In the "
            "fifth you build a radix sort for our own machine, make sure it's right, and count its instructions. "
            "And the starred one goes to the edge of what's known about sorting whole numbers. Nobody can give "
            "you the answer to that one."
        )
        ):
            self.play(FadeIn(ps.head), LaggedStart(*[FadeIn(r) for r in ps.rows], lag_ratio=0.3), run_time=3.0)
        self.wait(6.0)
        self.clear_scene()

    def next_time(self):
        with self.voiceover(
            "Next time: dictionaries. Insert a word, look it up, add one. <bookmark mark='a'/> With hashing you "
            "go almost straight to the right place, as long as the table isn't too full and the words spread out "
            "well. You still have to read the word. <bookmark mark='b'/> With a balanced tree, you find it in "
            "about log n questions. <bookmark mark='c'/> And there's a structure for joining groups whose cost "
            "per step is almost constant, for ever. <bookmark mark='d'/> That's Part 17, Data Structures."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.row(D.book(1.9, HEAD), pix.over(*[label(t, font_size=60, color=HEAD) for t in (r"insert", r"look up", r"add one")], buff=0.3, align=LEFT), buff=1.0), r"next time: dictionaries", HEAD),
                B.Panel(B.pic("hash", 3.0), r"hashing: straight to the slot, as a rule", DATA),
                B.Panel(pix.tree(("m", ("f", "b", "h"), ("t", "p", "w")), dx=1.3, dy=1.25, color=LAM, r=0.42, size=50), r"balanced trees: a few questions, always", LAM),
                B.Panel(pix.graph({"r": (0, 1.2), "a": (-2, -0.6), "b": (-0.7, -0.6), "c": (0.7, -0.6), "d": (2, -0.6)}, ["ar", "br", "cr", "dr"], directed=True, names={k: "" for k in "rabcd"}, lit=("r",), hue=YES, r=0.38), r"union-find: almost constant, for ever", YES),
                B.Panel(B.row(D.bookshelf(3.0), B.arrow(), B.pic("hash", 2.4), buff=0.9), r"Part 17, Data Structures", COST),
            ])
        self.clear_scene()

    def references(self):
        card = reference_card(
            [r"Cormen, Leiserson, Rivest and Stein, \textit{Introduction to Algorithms}, \ chapters 1--9",
             r"Knuth, \textit{The Art of Computer Programming}, \ volume 3, \ \textit{Sorting and Searching}",
             r"Sedgewick and Flajolet, \textit{An Introduction to the Analysis of Algorithms}",
             r"Graham, Knuth and Patashnik, \textit{Concrete Mathematics}; \ Flajolet and Sedgewick, "
             r"\textit{Analytic Combinatorics}",
             r"Kleinberg and Tardos, \textit{Algorithm Design}; \ Erickson, \textit{Algorithms}"],
            [r"Hoare, ``Quicksort'' (1961, 1962); \ Williams (1964); \ Floyd (1964)",
             r"Ford and Johnson (1959); \ Wells (1965); \ Blum, Floyd, Pratt, Rivest and Tarjan (1973)",
             r"Bentley, Haken and Saxe (1980); \ Akra and Bazzi (1998); \ Tarjan, ``Amortized complexity'' (1985)",
             r"McDiarmid and Hayward (1996); \ Yaroslavskiy (2009); \ Peters, Timsort (2002), \ pdqsort (2021)",
             r"de Gouw et al., ``OpenJDK's java.utils.Collection.sort() is broken'' (2015)",
             r"Han and Thorup (2002); \ Spielman and Teng (2001); \ Backurs and Indyk (2015)"])
        credit = note(rf"narration: \ {narration_credit()}", font_size=18).to_edge(DOWN, buff=0.15)
        with self.voiceover("The books and papers this part follows are on screen and in the notes. Thank you for "
                            "watching."):
            self.play(FadeIn(card), FadeIn(credit))
        self.wait(4.0)
        self.clear_scene()
