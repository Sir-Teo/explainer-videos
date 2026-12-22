from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

from explainer.cs import *  # noqa: F403
from videos.cs.cs27.common import (BG, CTRL, DATA, HEAD, LAM, NO, PART, YES, fit_right, grid_table, load, mono,
                                   words)


class Communication(WatchScene):
    def construct(self):
        self.card()
        self.equality()
        self.lower()
        self.streaming()

    def card(self):
        self.chapter(4, r"Communication complexity", r"How many bits must two people exchange?", lit=(1979,), extra=((1979, r"Yao"),), part=PART, said="Chapter four. Communication complexity.")

    def equality(self):
        self.ask(r"Alice and Bob each hold $n$ bits. Are they equal? \\ Deterministically: $n$ bits. With shared coins...",
                 [r"still about $n$", r"about $\log n$"], 1,
                 say="Alice and Bob each hold n bits. Deterministically, deciding equality costs n bits. With randomness?",
                 reveal="About log n bits: send a fingerprint, a polynomial evaluated at a random point.")
        e = load("equality")
        head = label(r"Are our strings equal?", font_size=34).to_edge(UP, buff=0.3)
        alice = VGroup(RoundedRectangle(width=2.4, height=1.0, corner_radius=0.1, color=DATA).set_fill(DATA, 0.12),
                       label(r"Alice: \ $x \in \{0,1\}^n$", font_size=20, color=DATA))
        bob = VGroup(RoundedRectangle(width=2.4, height=1.0, corner_radius=0.1, color=HEAD).set_fill(HEAD, 0.12),
                     label(r"Bob: \ $y \in \{0,1\}^n$", font_size=20, color=HEAD))
        for g in (alice, bob):
            g[1].move_to(g[0])
        VGroup(alice, bob).arrange(RIGHT, buff=4.0).next_to(head, DOWN, buff=0.5)
        msg = Arrow(alice.get_right(), bob.get_left(), buff=0.1, color=YES)
        ml = label(r"$r$, \ $x(r) \bmod q$", font_size=20, color=YES).next_to(msg, UP, buff=0.08)
        rows = [[words(r["n"]), words(r["det_bits"]), str(r["rand_bits"])] for r in e["rows"]]
        tab = grid_table([r"$n$ bits each", r"deterministic", r"randomized"], rows, widths=[2.8, 3.0, 2.4],
                         row_h=0.42, font_size=20, mono_cols=(), colors=[[WHITE, NO, YES]] * len(rows))
        tab.next_to(VGroup(alice, bob), DOWN, buff=0.5).to_edge(LEFT, buff=0.9)
        notes = VGroup(
            label(r"read each string as a polynomial; \\ send one random point and its value \\ (Part 20's "
                  r"fingerprints, \ as a protocol)", font_size=20, color=WHITE),
            label(rf"strings of {words(e['n'])} bits differing in one place, \\ $q$ = {words(e['q'])}: \ "
                  rf"{e['wrong']} wrong in {words(e['trials'])} trials \\ (bound $n/q$ = 0.001)", font_size=20,
                  color=YES),
            label(r"deterministically, \ $n$ bits are \textbf{necessary}: \\ next slide", font_size=20, color=NO),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.3).next_to(tab, RIGHT, buff=0.6).align_to(tab, UP)
        fit_right(notes)
        with self.voiceover(
            "Equality illustrates how randomness can reduce communication. Assume equal-length n-bit strings and a prime field. <bookmark mark='a'/> Alice chooses a uniform field element, evaluates her string polynomial there, and sends the point and value. Bob evaluates his own polynomial at that point. This is a private-coin one-way protocol. <bookmark mark='b'/> Each field element uses the ceiling of log base two of the field size bits. The large-input rows are analytic communication bounds, not experiments on trillion-bit inputs. <bookmark mark='c'/> Equal strings always agree. For unequal strings, the difference polynomial has degree at most n minus one, so the error is at most that degree divided by the field size. <bookmark mark='d'/> Deterministic equality needs linear communication in the standard model. Randomization trades this communication for explicitly bounded one-sided error."
        ) as vo:
            self.play(FadeIn(head), FadeIn(alice), FadeIn(bob))
            vo.wait_until("b")
            self.play(GrowArrow(msg), FadeIn(ml), FadeIn(notes[0]))
            vo.wait_until("c")
            self.play(FadeIn(tab), FadeIn(notes[1]))
            vo.wait_until("d")
            self.play(FadeIn(notes[2]))
        self.wait(0.3)
        self.clear_scene()

    def lower(self):
        head = label(r"Lower bounds: \ fooling sets and rank", font_size=34).to_edge(UP, buff=0.3)
        n = 3
        N = 1 << n
        cells = VGroup()
        for i in range(N):
            for j in range(N):
                sq = Square(side_length=0.42, stroke_color=GREY_B, stroke_width=1,
                            fill_color=YES if i == j else BG, fill_opacity=0.7)
                sq.move_to(LEFT * 4.8 + RIGHT * j * 0.42 + UP * 1.4 + DOWN * i * 0.42)
                cells.add(VGroup(sq, mono("1" if i == j else "0", 14, WHITE).move_to(sq)))
        cl = label(r"the matrix $M_{xy} = [x = y]$ \ for $n = 3$", font_size=19, color=GREY_A).next_to(cells, DOWN,
                                                                                                    buff=0.15)
        lines = VGroup(
            label(r"a protocol exchanging $c$ bits splits the matrix into $\le 2^c$ \textbf{rectangles}, \\ each "
                  r"all-0 or all-1", font_size=21, color=WHITE),
            label(r"no rectangle can hold two diagonal 1s: \ $(x, x)$ and $(y, y)$ would force $(x, y)$ to be 1 too",
                  font_size=21, color=DATA),
            label(r"so $2^n$ rectangles are needed: \ $c \ge n$ \ (a \textbf{fooling set})", font_size=21, color=NO),
            label(r"the same from linear algebra: \ $c \ge \log_2 \operatorname{rank} M$ \ (Mehlhorn and Schmidt, "
                  r"1982)", font_size=21, color=HEAD),
            label(r"\textbf{disjointness}: \ do our sets intersect? \ $\Omega(n)$ bits even \textbf{with} "
                  r"randomness \\ (Kalyanasundaram and Schnitger; \ Razborov)", font_size=21, color=LAM),
            label(r"the \textbf{log-rank conjecture} \ (Lov\'asz and Saks, 1988): \ is $\log \operatorname{rank}$ "
                  r"always close to the truth? \ Open", font_size=21, color=GREY_A),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.28).next_to(cells, RIGHT, buff=0.6).align_to(cells, UP)
        fit_right(lines)
        with self.voiceover(
            "How do you prove that a protocol needs many bits? <bookmark mark='a'/> Write the function as a matrix, "
            "Alice's input for the row, Bob's for the column. A protocol that exchanges c bits cuts this matrix into "
            "at most two to the c rectangles, each constant. <bookmark mark='b'/> For equality the matrix is the "
            "identity. No rectangle can contain two diagonal ones, because a rectangle containing x, x and y, y also "
            "contains x, y, which is zero. <bookmark mark='c'/> So two to the n rectangles are needed, and n bits. "
            "<bookmark mark='d'/> Linear algebra gives the same bound through the rank of the matrix. <bookmark "
            "mark='e'/> Some functions resist even randomness. Deciding whether two sets intersect needs a linear "
            "number of bits, randomized or not. <bookmark mark='f'/> And whether the logarithm of the rank always "
            "predicts the true cost, up to a polynomial, is the log-rank conjecture, open since 1988."
        ) as vo:
            self.play(FadeIn(head), FadeIn(cells), FadeIn(cl))
            for mk, ln in zip("abcdef", lines):
                vo.wait_until(mk)
                self.play(FadeIn(ln, shift=UP * 0.1))
        self.wait(0.3)
        self.clear_scene()
        self.checkpoint(
            [(r"Why does majority vote amplify?", r"Errors are independent: the tail falls exponentially"),
             (r"What does the switching lemma do?", r"Random restrictions collapse a DNF to a shallow tree")],
            narration="Checkpoint. Why does a majority vote amplify a randomized algorithm? And what does the switching lemma do?",
            answers_narration="Independent errors make the binomial tail fall exponentially. And random restrictions "
                              "collapse a small-width formula to a shallow decision tree.")

    def streaming(self):
        with self.voiceover(
            "Communication lower bounds explain some streaming-space limits. <bookmark mark='a'/> In a one-pass protocol, Alice processes the first portion of a stream and sends its memory state to Bob, who processes the rest. A streaming algorithm using s bits therefore yields a one-way communication protocol using s bits. <bookmark mark='b'/> For a suitably encoded disjointness problem over a growing universe, this yields linear worst-case space bounds even with bounded error. <bookmark mark='c'/> Exact distinct counting and higher frequency moments have hard instances in the relevant models. The first frequency moment in an insertion-only stream is simply the stream length and needs only a counter. <bookmark mark='d'/> The Alon–Matias–Szegedy results establish specific approximation and space trade-offs, rather than a universal lower bound for every statistic. <bookmark mark='e'/> HyperLogLog and Count-Min choose approximation to obtain useful small-space guarantees. The pass count, update model, universe size and desired error remain part of each statement."
        ) as vo:
            B.storyboard(self, vo, "abcde", [
                B.Panel(B.row(B.pic("stream", 2.6), pix.box(r"small memory", HEAD, 56), buff=0.9), r"why must a sketch approximate?", HEAD),
                B.Panel(B.row(B.named(D.person(2.2, DATA), r"Alice", DATA, 48), VGroup(a := B.arrow(2.4, HEAD), label(r"$s$ bits", font_size=60, color=HEAD).next_to(a, UP, buff=0.2)), B.named(D.person(2.2, LAM), r"Bob", LAM, 48), buff=0.7), r"half a stream each: send the memory across", WHITE),
                B.Panel(B.row(pix.over(pix.cells("10110", colors=[YES if c == "1" else GREY_D for c in "10110"], side=0.95), pix.cells("01001", colors=[LAM if c == "1" else GREY_D for c in "01001"], side=0.95), buff=0.3), pix.math(r"s = \Omega(n)", DATA, 130), buff=1.0), r"do they share an item? that needs $n$ bits", DATA),
                B.Panel(B.row(B.named(pix.cross(1.3), r"distinct items, exactly", NO, 48), B.named(pix.tick(1.4), r"length: just a counter", YES, 48), buff=1.6), r"some statistics are hard, one is trivial", NO),
                B.Panel(B.row(pix.box(r"memory", DATA, 60), pix.over(B.arrow(1.6), B.arrow(1.6).rotate(PI), buff=0.3), pix.box(r"error", NO, 60), buff=0.6), r"Alon, Matias, Szegedy: space against error", HEAD),
                B.Panel(B.row(pix.mono("1,000,000", GREY_B, 70), label(r"$\approx$", font_size=130, color=YES), pix.mono("1,013,000", YES, 70), buff=0.5), r"so HyperLogLog estimates, because it must", YES),
            ])
        self.clear_scene()
