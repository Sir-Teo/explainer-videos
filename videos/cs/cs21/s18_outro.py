from __future__ import annotations

from explainer.endscreen import end_screen
from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

from explainer import narration_credit
from explainer.cs import *  # noqa: F403
from videos.cs.cs21.common import (BG, CODE, COST, CTRL, DATA, FUNC, HEAD, LAM, NO, PART, YES, load, mono)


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
        head = label(rf"Part {PART}: \ Strings", font_size=38).to_edge(UP, buff=0.3)
        with self.voiceover(
            
            "So that's how your computer finds a word in a blink. It learns from its mistakes, and skips what "
            "can't matter. It follows a whole list of words at once. Or it prepares the text: a tree, a sorted "
            "list, or a strange transform that packs a book and still answers questions. From there we came to "
            "zip files, to genes and to git, and to sending only what changed. And to a palindrome in Ulysses."
        ) as vo:
            self.play(FadeIn(head), run_time=0.4)
            B.mosaic(self, [
                (pix.graph({"0": (0, 0), "1": (1.6, 0), "2": (3.2, 0), "3": (4.8, 0)}, ["01", "12", "23"], directed=True, lit=("3",)), r"KMP's automaton", DATA),
                (pix.over(pix.cells("thewhale", side=0.7, lit=(3, 4, 5, 6, 7)), pix.cells("whale", side=0.7, lit=(0, 1, 2, 3, 4)), buff=0.3, align=RIGHT), 'Boyer--Moore: favorable text', YES),
                (D.bookshelf(2.4), r"suffix arrays", LAM),
                (mono("annb$aa", 40, HEAD), r"the BWT and FM-index", HEAD),
                (B.row(D.book(2.2), B.arrow(0.9), D.book(1.0), buff=0.35), r"Lempel--Ziv; \ ANS", CTRL),
                (B.pic("two_docs"), 'Myers: \\ insertions/deletions', COST),
            ], cols=3, vo=vo, marks=["learns from", "skips what", "a sorted list", "a strange transform", "zip files", "to git"])
        self.wait(0.5)
        self.clear_scene()
        self.checkpoint(
            [(r"How does an FM-index count a pattern?", r"Backward search: one rank step per character"),
             (r"What does Myers' diff find?", r"A shortest edit script")],
            narration="Last checkpoint. How does an FM-index count a pattern? And what does Myers' algorithm find?",
            answers_narration="By backward search, one rank step per pattern character. And a shortest script of insertions "
                              "and deletions.")

    def payoffs(self):
        card = payoff_card([
            (r"edit distance and SETH: \ conditional lower bounds", [27]),
            (r"information theory with noise: \ error-correcting codes", [28]),
            (r"compression in storage engines and column stores", [34, 35]),
            (r"diff, \ three-way merge and packfile deltas", [41]),
            (r"inverted indexes, \ near-duplicates, \ crawling", [47]),
            (r"Occam's razor and compression bounds", [57]),
        ], font_size=23)
        with self.voiceover(
            
            "Where this comes back. Part 27 looks at why comparing two texts stays slow. Part 28 adds noise, and "
            "codes that repair it. Parts 34 and 35 pack databases. Part 41 builds git's merges on Myers' diff. "
            "Part 47 makes a search engine, and Part 57 connects learning with packing."
        ):
            self.play(FadeIn(card.head), LaggedStart(*[FadeIn(r, shift=RIGHT * 0.15) for r in card.rows],
                                                     lag_ratio=0.3), run_time=3.0)
        self.wait(0.5)
        self.clear_scene()

    def practice(self):
        card = practice_card([
            (r"search", r"\texttt{grep} and \texttt{ripgrep}: \ Boyer--Moore loops, \ automata, \ and SIMD"),
            (r"compression", r"gzip and zlib \ (DEFLATE), \ bzip2 \ (BWT), \ xz \ (LZMA), \ zstd \ (LZ + ANS)"),
            (r"genomes", r"BWA and Bowtie \ (FM-index), \ BLAST \ (seeds), \ pangenome r-indexes"),
            (r"versions", r"\texttt{git diff} \ (Myers, \ patience, \ histogram), \ three-way merge"),
            (r"sync", r"rsync, \ restic and Borg \ (content-defined chunks), \ Dropbox"),
        ])
        with self.voiceover(
            "Where do you meet all this? When you press find, a program is skipping through your "
            "page. When you open a zip file, it's copying from a few pages back. When doctors read "
            "somebody's DNA, each little piece is looked up in an index like ours, built from that "
            "strange transform. Every time a programmer saves a change, there's a shortest path "
            "inside. And when your phone backs itself up, it sends only what's new."
        ):
            self.play(FadeIn(card.head), LaggedStart(*[FadeIn(r, shift=RIGHT * 0.15) for r in card.rows],
                                                     lag_ratio=0.35), run_time=3.0)
        self.wait(0.3)
        self.clear_scene()

    def problems(self):
        ps = problem_set([
            r"Prove that the KMP failure function of a pattern of length $m$ is computed in $O(m)$ time, \ and that "
            r"the search makes at most $2n$ comparisons.",
            r"Prove the LF property: \ the $k$-th occurrence of $c$ in $L$ and in $F$ are the same character of the "
            r"text, \ and deduce that inverting the BWT is correct.",
            r"Show that a text of length $n$ has exactly $\frac{n(n+1)}{2} - \sum_i \mathrm{LCP}[i]$ distinct "
            r"substrings.",
            r"Prove the Fine--Wilf theorem, \ and show the bound $p + q - \gcd(p, q)$ cannot be lowered.",
            r"\textit{Build.} \ Horspool's algorithm in the Pebble language: \ count \texttt{Queequeg} in the corpus "
            r"on the emulator, \ and compare its instructions per byte with Part 17's Job.",
            '$\\bigstar$ \\textit{Research.} \\ Reproduce a repetitive-index tradeoff: \\ allocated space, \\ count and locate; \\ audit newer results and their assumptions.',
        ], font_size=22)
        with self.voiceover(
            
            "There are six problems in the notes, with solutions or clear steps for building. The fifth is a fast "
            "search that reads its text as it arrives. We give a tested version, and moving it to Pebble is up to "
            "you. The one with a star repeats the comparison of indexes, and checks it against newer papers."
        ):
            self.play(FadeIn(ps.head), LaggedStart(*[FadeIn(r) for r in ps.rows], lag_ratio=0.3), run_time=3.0)
        self.wait(6.0)
        self.clear_scene()

    def next_time(self):
        def shadow():
            # points lifted to a parabola: the edges of the hull below, dropped back to the line
            f = lambda x: 0.32 * x * x
            xs = (-2.8, -1.5, -0.2, 1.1, 2.7)
            g = VGroup(FunctionGraph(f, x_range=[-3.1, 3.1], stroke_width=4, color=GREY_C), VMobject(stroke_width=8, color=YES).set_points_as_corners([[x, f(x), 0] for x in xs]),
                       Line([-3.3, -1.0, 0], [3.3, -1.0, 0], stroke_width=8, color=DATA))
            for x in xs:
                g.add(DashedLine([x, f(x), 0], [x, -1.0, 0], stroke_width=4, color=HEAD), Dot([x, f(x), 0], radius=0.14, color=YES), Dot([x, -1.0, 0], radius=0.14, color=DATA))
            return g
        with self.voiceover(
            "Next time, geometry. It looks easy until a computer gets it wrong: <bookmark mark='a'/> a floating-point orientation test "
            "can say a point lies on both sides of a line. Get the predicates right and beautiful structure "
            "follows: <bookmark mark='b'/> convex hulls, Voronoi diagrams grown by a parabolic beach line, <bookmark mark='c'/> and Delaunay triangulations "
            "that are the shadow of a convex hull on a paraboloid. <bookmark mark='d'/> Part 22, Geometry."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.row(B.pic("polytope", 2.8), buff=0), r"next time, geometry", HEAD),
                B.Panel(B.row(VGroup(Line(LEFT * 3 + DOWN * 0.8, RIGHT * 3 + UP * 0.8, stroke_width=6, color=GREY_A), Dot(radius=0.18, color=HEAD)), pix.math(r"\text{left? right?}", NO, 80), buff=0.8), r"the point that lies on both sides of a line", NO),
                B.Panel(VGroup(Line([-3.6, -1.614, 0], [3.6, -1.614, 0], stroke_width=5, color=GREY_A), *[FunctionGraph(lambda x, a=a: -0.9 + 0.35 * (x - a) ** 2, x_range=[a - 2.2, a + 2.2], stroke_width=6, color=LAM) for a in (-1.6, 1.4)], *[Dot([a, -0.186, 0], radius=0.13, color=DATA) for a in (-1.6, 1.4)]), r"hulls, and a beach line that grows diagrams", DATA),
                B.Panel(shadow(), r"triangles, cast as the shadow of a hull", YES),
                B.Panel(B.row(pix.tick(1.4), B.arrow(), B.pic("polytope", 2.4), buff=0.9), r"get the test right, and the structure follows", GREY_A),
            ])
        self.clear_scene()

    def references(self):
        card = reference_card(
            [r"Gusfield, \textit{Algorithms on Strings, Trees, and Sequences}; \ Crochemore, Hancart and Lecroq, "
             r"\textit{Algorithms on Strings}",
             r"Navarro, \textit{Compact Data Structures}; \ M\"akinen, Belazzougui, Cunial and Tomescu, "
             r"\textit{Genome-Scale Algorithm Design}",
             r"Salomon and Motta, \textit{Handbook of Data Compression}; \ Knuth, \textit{TAOCP}, \ volume 3"],
            [r"Knuth, Morris and Pratt (1977); \ Boyer and Moore (1977); \ Karp and Rabin (1987); \ Aho and Corasick "
             r"(1975)",
             r"Weiner (1973); \ Ukkonen (1995); \ Manber and Myers (1990); \ Kasai et al. (2001); \ Nong, Zhang and "
             r"Chan (2009)",
             r"Burrows and Wheeler (1994); \ Ferragina and Manzini (2000); \ Ziv and Lempel (1977, 1978); \ Duda "
             r"(2013)",
             r"Needleman and Wunsch (1970); \ Smith and Waterman (1981); \ Myers (1986); \ Tridgell and Mackerras "
             r"(1996)",
             r"Fine and Wilf (1965); \ Manacher (1975); \ Gagie, Navarro and Prezza (2018); \ Kempa and Kociumaka "
             r"(2020)"])
        credit = note(rf"narration: \ {narration_credit()}", font_size=18).to_edge(DOWN, buff=0.15)
        with self.voiceover("The books and papers this part follows are on screen and in the notes. Thank you for "
                            "watching."):
            self.play(FadeIn(card), FadeIn(credit))
        self.wait(4.0)
        self.clear_scene()
