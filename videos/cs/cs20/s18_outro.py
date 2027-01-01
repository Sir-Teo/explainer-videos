from __future__ import annotations

from explainer.endscreen import end_screen
from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

from explainer import narration_credit
from explainer.cs import *  # noqa: F403
from videos.cs.cs20.common import (BG, CODE, COST, CTRL, DATA, FUNC, HEAD, LAM, NO, PART, YES, load, mono)


class Outro(WatchScene):
    def construct(self):
        self.recap()
        self.payoffs()
        self.problems()
        self.next_time()
        self.references()
        end_screen(self)

    def recap(self):
        head = label(rf"Part {PART}: \ Randomness as a Resource", font_size=38).to_edge(UP, buff=0.3)
        with self.voiceover(
            (
            "What we built in this part. Las Vegas and Monte Carlo, and amplification. Freivalds' check and the "
            "Schwartz–Zippel lemma, with perfect matchings and fingerprints. Karger's random contractions. "
            'Miller–Rabin. Random walks for satisfiability, balls in bins and the power of two choices. Bloom '
            'filters, reservoirs, Misra–Gries and Count-Min, and the Job in eighteen kilobytes. HyperLogLog, the AMS'
            ' sketch and MinHash. The probabilistic method, and the ways to remove the coins.'
        )
        ) as vo:
            self.play(FadeIn(head), run_time=0.4)
            B.mosaic(self, [
                (B.row(B.pic("matrix", 2.2), pix.tick(1.3), buff=0.6), r"Freivalds; \ Schwartz--Zippel", DATA),
                (B.row(B.pic("graph", 2.2), B.pic("snip", 1.7), buff=0.6), r"Karger's contraction", LAM),
                (B.row(pix.mono("561"), pix.cross(0.8), buff=0.5), r"Miller--Rabin", YES),
                (pix.cells("01101001", lit=(1, 2, 4, 7)), r"Bloom filters", HEAD),
                (pix.grid(((1, 0, 2, 0, 1), (0, 2, 1, 1, 0), (2, 0, 0, 1, 1)), side=0.6, colors={0: "#263044", 1: "#5BA8FF", 2: "#F6C453"}), r"Count-Min: \ ledger row 9", COST),
                (pix.bits("00001"), r"HyperLogLog", CTRL),
            ], cols=3, vo=vo, marks=["Freivalds' check", "Karger's random", "Miller–Rabin", "Bloom filters", "and Count-Min", "HyperLogLog the"])
        self.wait(0.5)
        self.clear_scene()
        self.checkpoint(
            [(r"Why is Fermat's test not enough?", r"Carmichael numbers fool every coprime base"),
             (r"MinHash agreement estimates...?", r"Jaccard similarity")],
            narration="Last checkpoint. Why isn't Fermat's test enough? And what does MinHash agreement estimate?",
            answers_narration="Carmichael numbers fool every coprime base. And the Jaccard similarity of two sets.")

    def payoffs(self):
        card = payoff_card([
            (r"fingerprints: \ Rabin--Karp string search", [21]),
            (r"LSH for nearest neighbours in high dimensions", [22]),
            (r"randomized rounding; \ MAX-CUT's 0.878", [23]),
            (r"BPP, \ hardness against randomness, \ streaming lower bounds", [27]),
            (r"pseudorandom generators; \ big primes", [29, 30]),
            (r"Bloom filters per run in LSM trees", [34]),
            (r"sketches in production; \ SimHash in a crawler", [46, 47]),
            (r"two choices in load balancers; \ expanders", [48, 56]),
        ], font_size=23)
        with self.voiceover(
            (
            "Where this comes back. Part 21 turns fingerprints into Rabin and Karp's string search, and Part 22 uses"
            ' locality-sensitive hashing for nearest neighbours. Part 23 rounds linear programs at random, including'
            " MAX-CUT's famous 0.878. Part 27 develops BPP, hardness against randomness and the lower bounds for "
            "streams. Part 29 builds cryptographic generators, and Part 30 needs the big primes. Part 34's storage "
            'engines keep a Bloom filter per file; Parts 46 and 47 run sketches and SimHash in production; and Part '
            "48's load balancers use two choices, while Part 56 builds the expanders."
        )
        ):
            self.play(FadeIn(card.head), LaggedStart(*[FadeIn(r, shift=RIGHT * 0.15) for r in card.rows],
                                                     lag_ratio=0.3), run_time=3.0)
        self.wait(0.5)
        self.clear_scene()


    def problems(self):
        ps = problem_set([
            r"Exact-arithmetic Freivalds with $r$ uniform in $\{0, \dots, q - 1\}^n$: \ prove a wrong $C$ passes with probability "
            r"$\le 1/q$, \ and that this is tight.",
            r"For fixed $\alpha\ge1$, \ prove an $O_\alpha(n^{2\alpha})$ bound on cuts within factor $\alpha$ "
            r"of a positive minimum cut, \ using contraction.",
            r"A Bloom filter with false-positive rate $\varepsilon$: \ show the optimum needs $m = n \log_2(1/\varepsilon)"
            r"/ \ln 2 \approx 1.44\, n \log_2 (1/\varepsilon)$ bits.",
            r"Weighted sampling in one pass: \ keep the $k$ items with the largest $u_i^{1/w_i}$, \ $u_i$ uniform, \ "
            r"and prove ordered sampling without replacement, \ each next choice proportional to remaining weight.",
            r"\textit{Design.} \ Sketch 256-register HyperLogLog in Pebble using repeated halving; \ explain finite-hash "
            r"limits. \ The notes' pseudocode is unexecuted.",
            r"$\bigstar$ \textit{Research.} \ Give a deterministic polynomial-time algorithm that decides whether an "
            r"arithmetic circuit computes the zero polynomial.",
        ], font_size=22)
        with self.voiceover(
            (
            'Six problems, with worked arguments in the notes. The fifth is a design exercise: a Pebble HyperLogLog '
            'sketch using repeated halving, with finite-hash limitations. Its pseudocode has not been compiled or '
            'benchmarked as a finished program. The last is a research problem, marked with a star: general '
            'deterministic polynomial identity testing. Its solution is unknown, and the notes give a starting '
            'point.'
        )
        ):
            self.play(FadeIn(ps.head), LaggedStart(*[FadeIn(r) for r in ps.rows], lag_ratio=0.3), run_time=3.0)
        self.wait(6.0)
        self.clear_scene()

    def next_time(self):
        with self.voiceover(
            (
            'Next time, the oldest data of all, text. Searching it efficiently leads <bookmark mark=\'a\'/> to automata built from '
            'patterns, <bookmark mark=\'b\'/> to indexes of every suffix, <bookmark mark=\'c\'/> and to a reversible transform that sorts a book into compressible'
            ' runs, <bookmark mark=\'d\'/> so that we can search the novels while they stay compressed. <bookmark mark=\'e\'/> And every git diff turns out to be '
            'a shortest path on a grid. Part 21, Strings.'
        )
        ) as vo:
            B.storyboard(self, vo, "abcde", [
                B.Panel(B.row(D.book(1.8, HEAD), D.magnifier(0.9), buff=0.9), r"next: Part 21, Strings", HEAD),
                B.Panel(pix.graph({k: (1.8 * k, 0) for k in range(5)}, [(k, k + 1) for k in range(4)], directed=True, lit=(4,), names={0: "", 1: "k", 2: "i", 3: "n", 4: "g"}, r=0.5, size=56), r"automata built from a pattern", DATA),
                B.Panel(pix.over(*[pix.mono(t, LAM, 54) for t in ("a$", "ana$", "anana$", "banana$")], buff=0.25, align=LEFT), r"an index of every suffix", LAM),
                B.Panel(B.row(pix.mono("banana", GREY_B, 76), B.arrow(), pix.mono("nnbaaa", YES, 76), buff=0.7), r"sorted into runs, and reversible", YES),
                B.Panel(B.row(D.bookshelf(3.0), B.arrow(), D.book(0.9, COST), D.magnifier(0.7), buff=0.6), r"search the novels while they stay compressed", COST),
                B.Panel(pix.code("- a shortest path", "+ on a grid", size=54, hot=(1,), hue="#5BC98C", color="#F25F5C"), r"and every git diff is one", GREY_A),
            ])
        self.clear_scene()

    def references(self):
        card = reference_card(
            [r"Motwani and Raghavan, \textit{Randomized Algorithms}; \ Mitzenmacher and Upfal, \textit{Probability "
             r"and Computing}",
             r"Alon and Spencer, \textit{The Probabilistic Method}",
             r"Cormode and Yi, \textit{Small Summaries for Big Data}; \ Muthukrishnan, \textit{Data Streams}",
             r"Knuth, \textit{The Art of Computer Programming}, \ volume 2, \ chapter 3"],
            [r"Freivalds (1977); \ Schwartz (1980); \ Zippel (1979); \ Lov\'asz (1979); \ Karger (1993); \ Karger "
             r"and Stein (1996)",
             r"Miller (1976); \ Rabin (1980); \ Agrawal, Kayal and Saxena (2004); \ Sch\"oning (1999); \ Azar et al. "
             r"(1999)",
             r"Bloom (1970); \ Vitter (1985); \ Misra and Gries (1982); \ Cormode and Muthukrishnan (2005); \ Estan "
             r"and Varghese (2002)",
             r"Flajolet and Martin (1985); \ Flajolet et al. (2007); \ Alon, Matias and Szegedy (1996); \ Broder "
             r"(1997); \ Indyk and Motwani (1998)",
             r"Erd\H{o}s (1947); \ Moser and Tardos (2010); \ Impagliazzo and Wigderson (1997); \ Kabanets and "
             r"Impagliazzo (2004)"])
        credit = note(rf"narration: \ {narration_credit()}", font_size=18).to_edge(DOWN, buff=0.15)
        with self.voiceover((
            'The books and papers this part follows are on screen and in the notes. Thank you for watching.'
        )):
            self.play(FadeIn(card), FadeIn(credit))
        self.wait(4.0)
        self.clear_scene()
