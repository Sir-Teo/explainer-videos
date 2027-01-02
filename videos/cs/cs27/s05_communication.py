from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs27.common import (BG, CTRL, DATA, HEAD, LAM, NO, PART, YES, fit_right, grid_table, load, mono,
                                   words)


class Communication(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.equality()
        self.lower()
        self.streaming()

    def way_in(self):
        with self.voiceover(
            "Two people copied the same thousand-page book by hand, in two different cities. Are the copies "
            "identical? <bookmark mark='a'/> One of them could read the whole thing aloud down the phone. That "
            "would take weeks. <bookmark mark='b'/> They'd rather say a few words and hang up. <bookmark "
            "mark='c'/> What's the least they have to tell each other to be sure?"
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(B.row(D.book(2.4),B.say_(r"$\stackrel{?}{=}$","#FFD166",130),D.book(2.4),buff=0.8), r"two copies, two cities"),
                B.Panel(B.row(D.book(2.2),B.arrow(),D.desk_phone(2.2),B.arrow(),B.pic("hourglass",2.2),buff=0.5), r"weeks on the phone"),
                B.Panel(picture("phone > speech > phone"), r"a few words would be nice"),
                B.Panel(picture("speech > ?"), r"how little is enough?"),
            ])
        self.clear_scene()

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
            flush(r"read each string as a polynomial; \\ send one random point and its value \\ (Part 20's "
                  r"fingerprints, \ as a protocol)", font_size=20, color=WHITE),
            flush(rf"strings of {words(e['n'])} bits differing in one place, \\ $q$ = {words(e['q'])}: \ "
                  rf"{e['wrong']} wrong in {words(e['trials'])} trials \\ (bound $n/q$ = 0.001)", font_size=20,
                  color=YES),
            flush(r"deterministically, \ $n$ bits are \textbf{necessary}: \\ next slide", font_size=20, color=NO),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.3).next_to(tab, RIGHT, buff=0.6).align_to(tab, UP)
        fit_right(notes)
        with self.voiceover(
            
            
            "Alice has one copy, and Bob has the other. <bookmark mark='a'/> Alice treats her text as the "
            "coefficients of a polynomial. She picks a random point, works out the value there, and sends Bob "
            "just those two numbers. Bob does the same sum with his own text. <bookmark mark='b'/> Each number is "
            "short: its length grows like the logarithm of the text. For a trillion bits you'd send fewer than "
            "two hundred. That's arithmetic, and we didn't run it. <bookmark mark='c'/> If the copies match, the "
            "values match. If they differ, the two polynomials can agree at only a few points, so the chance of "
            "being fooled is tiny. <bookmark mark='d'/> Without chance, they'd have to send about the whole text. "
            "Nothing shorter would work for every pair, and we'll see why in a moment."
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
            flush(r"a protocol exchanging $c$ bits splits the matrix into $\le 2^c$ \textbf{rectangles}, \\ each "
                  r"all-0 or all-1", font_size=21, color=WHITE),
            label(r"no rectangle can hold two diagonal 1s: \ $(x, x)$ and $(y, y)$ would force $(x, y)$ to be 1 too",
                  font_size=21, color=DATA),
            label(r"so $2^n$ rectangles are needed: \ $c \ge n$ \ (a \textbf{fooling set})", font_size=21, color=NO),
            label(r"the same from linear algebra: \ $c \ge \log_2 \operatorname{rank} M$ \ (Mehlhorn and Schmidt, "
                  r"1982)", font_size=21, color=HEAD),
            flush(r"\textbf{disjointness}: \ do our sets intersect? \ $\Omega(n)$ bits even \textbf{with} "
                  r"randomness \\ (Kalyanasundaram and Schnitger; \ Razborov)", font_size=21, color=LAM),
            label(r"the \textbf{log-rank conjecture} \ (Lov\'asz and Saks, 1988): \ is $\log \operatorname{rank}$ "
                  r"always close to the truth? \ Open", font_size=21, color=GREY_A),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.28).next_to(cells, RIGHT, buff=0.6).align_to(cells, UP)
        fit_right(lines)
        with self.voiceover(
            
            "How do you prove they can't do better? <bookmark mark='a'/> Draw a table, with Alice's texts down "
            "the side and Bob's along the top. Every bit they say cuts the table in two, so after c bits there "
            "are at most two to the c rectangles. In each one the answer is settled. <bookmark mark='b'/> For are "
            "they equal, the ones lie on the diagonal. No rectangle can hold two of them, because it would also "
            "hold a zero. <bookmark mark='c'/> So you need two to the n rectangles, which means n bits. <bookmark "
            "mark='d'/> The rank of the table gives the same answer. <bookmark mark='e'/> Some questions resist "
            "even with coins, such as whether two lists share anything. <bookmark mark='f'/> Does the rank always "
            "tell you roughly the true cost? That's been open since 1988."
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
            
            "This tells us something about memory. <bookmark mark='a'/> A program reads a long stream once. "
            "Halfway through, Alice hands its memory to Bob, and he carries on. So its memory is a message. "
            "<bookmark mark='b'/> If the message has to be long, so does the memory. And some questions really do "
            "need long messages, even with coins. <bookmark mark='c'/> Counting the different visitors to a site, "
            "exactly, is one of them. Counting all the visits is easy: that's just a counter. <bookmark "
            "mark='d'/> Alon, Matias and Szegedy worked out how much memory you can save if you accept an error. "
            "<bookmark mark='e'/> So the small counters inside big websites aren't being lazy. They estimate "
            "because an exact answer wouldn't fit."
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
