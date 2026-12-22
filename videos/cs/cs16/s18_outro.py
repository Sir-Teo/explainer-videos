from __future__ import annotations

from explainer.endscreen import end_screen
from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

from explainer import narration_credit
from explainer.cs import *  # noqa: F403
from videos.cs.cs16.common import (BG, CODE, COST, CTRL, DATA, FUNC, HEAD, LAM, NO, PART, YES, load, mono,
                                   value_bars)


def tile(content, caption, color, TW=3.6, TH=2.3):
    frame = RoundedRectangle(width=TW + 0.3, height=TH + 0.75, corner_radius=0.15, stroke_color=GREY_D,
                             stroke_width=1.5, fill_color=BG, fill_opacity=1)
    if content.width > TW:
        content.scale_to_fit_width(TW)
    if content.height > TH:
        content.scale_to_fit_height(TH)
    content.move_to(frame.get_center() + UP * 0.25)
    cap = label(caption, font_size=22, color=color).move_to(frame.get_bottom() + UP * 0.3)
    return Group(frame, content, cap)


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
        tiles = Group(
            tile(MathTex(r"f = \Theta(g)", font_size=44, color=DATA), r"orders of growth", DATA),
            tile(value_bars([1, 2, 4, 5, 6, 3], labels=False), r"invariants and inversions", YES),
            tile(MathTex(r"T(n) = aT(n/b) + f(n)", font_size=34, color=LAM), r"the master theorem", LAM),
            tile(MathTex(r"\lg n! \approx n \lg n - 1.44n", font_size=34, color=HEAD), r"the lower bound", HEAD),
            tile(MathTex(r"\tfrac{2}{j - i + 1}", font_size=48, color=CTRL), r"quicksort's $2n \ln n$", CTRL),
            tile(MathTex(r"T(n/5) + T(7n/10) + n", font_size=32, color=FUNC), r"linear selection", FUNC),
        ).arrange_in_grid(rows=2, cols=3, buff=(0.35, 0.35)).move_to(DOWN * 0.2)
        head = label(rf"Part {PART}: \ Counting Steps", font_size=38).to_edge(UP, buff=0.3)
        with self.voiceover(
            (
            "We built a toolkit for counting the resource that matters. Invariants establish sorted output. "
            "Recursion trees turn repeated work into a sum, with base costs retained. Comparison trees bound "
            "sorting distinct keys; random pivots produce an analyzable distribution. Reading digits changes the "
            "model, selection avoids sorting all ranks, generating functions expose coefficients, and amortized "
            "analysis bounds whole sequences. The revised Job replaces repeated scans with a stable sort. Its "
            "ledger improvement is a checked projection, with corpus counts, fitted instructions and sampled IPC "
            "kept separate."
        )
        ):
            self.play(FadeIn(head))
            self.play(LaggedStart(*[FadeIn(t, shift=UP * 0.15) for t in tiles], lag_ratio=0.25), run_time=4.0)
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
            "Where this comes back. Part 17 replaces the sort with a hash table, for ledger row eight. Part 18's "
            "graph algorithms run on heaps. Part 19 generalizes divide and conquer, and adds dynamic programming. "
            "Part 20 builds the probability tools that chapter nine only previewed. Part 21 sorts all the suffixes "
            "of a text to search it. Part 26 asks which lower bounds can be proved at all. Part 35's database "
            "sorts and joins tables larger than memory, and Part 39's MapReduce is, at heart, a distributed sort."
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
            "In practice, know your library sort's stability, key interface and worst-case contract. When "
            "reviewing nested loops, sum their actual iteration counts: nested syntax alone does not imply "
            "quadratic work. Two-pointer scans or shrinking bounds can change the total. Database sorting may use "
            "in-memory or external algorithms depending on the plan and data size. Measure representative inputs, "
            "check the output, record the protocol, and distinguish an asymptotic bound from a finite timing."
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
            "The notes contain four worked analysis problems, a radix-sort build plan, and a research starting "
            "point. The counting exercises state their distinct-key and random-pivot assumptions. The build "
            "problem requires an implemented program, correct output and measured instruction counts. The starred "
            "direction first fixes word width, instructions and randomness, then checks what the cited results "
            "already establish before proposing an extension. It is not presented as a solved exercise."
        )
        ):
            self.play(FadeIn(ps.head), LaggedStart(*[FadeIn(r) for r in ps.rows], lag_ratio=0.3), run_time=3.0)
        self.wait(6.0)
        self.clear_scene()

    def next_time(self):
        with self.voiceover(
            "Next time: dictionaries. Insert a word, look it up, add one. <bookmark mark='a'/> Hashing gives expected constant probes under its hash and load assumptions; reading and hashing a string still costs its letters. <bookmark mark='b'/> Balanced search trees bound the number of comparisons logarithmically. <bookmark mark='c'/> With union by rank and path compression, union-find has an inverse-Ackermann amortized bound over operation sequences. <bookmark mark='d'/> Part 17, Data Structures, develops those guarantees and their conditions."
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
