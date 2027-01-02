from __future__ import annotations

from explainer import storyboard as B
from explainer.boards import picture
from explainer.industry import draw as D
from explainer.cs import *  # noqa: F403
from videos.cs.cs21.common import (CTRL, DATA, HEAD, LAM, NO, PART, YES, grid_table, load, mono, words)


class RabinKarp(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.rolling()
        self.measured()

    def way_in(self):
        with self.voiceover(
            "You're looking for five books that stand side by side, somewhere on a very long shelf. You know what "
            "they weigh together. <bookmark mark='a'/> So weigh the first five. Not right? <bookmark mark='b'/> "
            "Move one along: take off the book on the left, and add the one on the right. <bookmark mark='c'/> "
            "Only when the weight is right do you need to read the titles."
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(picture("bookshelf + ?"), r"five books, side by side"),
                B.Panel(B.row(D.bookshelf(2.4), B.arrow(), picture('scales').scale_to_fit_height(2.2), buff=0.7), r"weigh five at a time"),
                B.Panel(B.row(D.book(1.8), B.arrow(), picture('scales').scale_to_fit_height(2.2), B.arrow(), D.book(1.8), buff=0.5), r"one on, one off"),
                B.Panel(picture("scales > eye"), r"right weight? Then read the titles"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(2, r"Rolling hashes", r"Can one number stand for a whole window?", lit=(1987,), extra=((1987, r"Karp--Rabin"),), part=PART, said="Chapter two. Rolling hashes.")

    def rolling(self):
        self.ask(r"A rolling hash. \\ Moving to the next window costs...", [r"$m$ operations", r"a constant"], 1,
                 say="With a rolling hash, what does it cost to move from one window to the next?",
                 reveal="A constant: drop the old character, add the new one.")
        head = label(r"Compare fingerprints, \ not characters", font_size=34).to_edge(UP, buff=0.35)
        lines = VGroup(
            label(r"read a window of $m$ characters as a number in base $b$, \ modulo a prime $p$", font_size=22,
                  color=WHITE),
            MathTex(r"h(t_i \dots t_{i+m-1}) = \Big(\sum_{k=0}^{m-1} t_{i+k}\, b^{\,m-1-k}\Big) \bmod p", font_size=34,
                    color=LAM),
            label(r"slide by one: \ drop the first character, \ shift, \ add the next", font_size=22, color=WHITE),
            MathTex(r"h_{i+1} = \big( (h_i - t_i\, b^{\,m-1})\, b + t_{i+m} \big) \bmod p", font_size=36, color=YES),
            label(r"$O(1)$ per position; \ compare characters only when the fingerprints agree", font_size=22,
                  color=HEAD),
            label('fixed unequal byte windows, \\ prime $p>255$, \\ uniform $b\\in\\mathbb F_p$: \\ collision $\\le(m-1)/p$', font_size=20, color=GREY_A),
        ).arrange(DOWN, buff=0.26).next_to(head, DOWN, buff=0.35)
        digits, m, p = "2359023141526739921", 5, 13
        strip = VGroup(*[VGroup(Square(side_length=0.48, stroke_color=GREY_B, stroke_width=1.5), mono(c, 22, WHITE))
                         for c in digits]).arrange(RIGHT, buff=0)
        for c in strip:
            c[1].move_to(c[0])
        strip.to_edge(DOWN, buff=1.05)
        win = SurroundingRectangle(VGroup(*strip[0:m]), color=YES, buff=0.03, stroke_width=3)

        def tag(i):
            v = int(digits[i:i + m])
            return label(rf"${v} \bmod {p} = {v % p}$", font_size=22, color=YES if v % p == 31415 % p else LAM
                         ).next_to(VGroup(*strip[i:i + m]), DOWN, buff=0.15)
        pt = label(rf"looking for $31415$: \ $31415 \bmod {p} = {31415 % p}$ \ (base $b = 10$, \ $m = {m}$)",
                   font_size=19, color=GREY_A).next_to(strip, UP, buff=0.2)
        with self.voiceover(
            
            "In 1987 Richard Karp and Michael Rabin did the same with text. <bookmark mark='a'/> Read a window of "
            "letters as one large number, and keep only the remainder after dividing by a prime. Compare it with "
            "the number for your word. <bookmark mark='b'/> When the window slides along, you don't have to start "
            "again. <bookmark mark='c'/> Take away the letter that leaves, multiply by the base, and add the one "
            "that arrives. <bookmark mark='d'/> That's the same small amount of work at every step. Only if the "
            "numbers agree do you compare the letters. <bookmark mark='e'/> Two different windows can share a "
            "number by accident. But if you pick the base at random, that has a chance of at most the length of "
            "the word, over the prime."
        ) as vo:
            self.play(FadeIn(head))
            vo.wait_until("a")
            self.play(FadeIn(lines[0]), FadeIn(lines[1]))
            t = tag(0)
            self.play(FadeIn(strip), FadeIn(pt), Create(win), FadeIn(t))
            vo.wait_until("b")
            self.play(FadeIn(lines[2], shift=UP * 0.1))
            vo.wait_until("c")
            self.play(FadeIn(lines[3], shift=UP * 0.1))
            for i in range(1, 8):
                nt = tag(i)
                self.play(win.animate.move_to(VGroup(*strip[i:i + m])), Transform(t, nt), run_time=0.45)
                if digits[i:i + m] == "31415":
                    self.play(Indicate(win, color=YES), run_time=0.6)
            vo.wait_until("d")
            self.play(FadeIn(lines[4], shift=UP * 0.1))
            for i in range(8, len(digits) - m + 1):
                nt = tag(i)
                self.play(win.animate.move_to(VGroup(*strip[i:i + m])), Transform(t, nt), run_time=0.3)
                if digits[i:i + m] != "31415" and int(digits[i:i + m]) % p == 31415 % p:
                    self.play(Indicate(win, color=NO), run_time=0.5)
                if digits[i:i + m] == "31415":
                    self.play(Indicate(win, color=YES), run_time=0.6)
            vo.wait_until("e")
            self.play(FadeIn(lines[5], shift=UP * 0.1))
        self.wait(0.3)
        self.clear_scene()

    def measured(self):
        d = load("rk")
        head = label(rf"\texttt{{{d['pattern']}}} \ in \textit{{Moby-Dick}}, \ by fingerprint", font_size=32
                     ).to_edge(UP, buff=0.35)
        rows = [[words(r["mod"]), words(r["spurious"]), f"{r['expected']:,.1f}", words(r["cmp"]), words(r["hits"])]
                for r in d["rows"]]
        tab = grid_table([r"modulus $p$", r"false alarms", 'heuristic windows/$p$', r"character comparisons",
                          r"found"], rows, widths=[2.4, 2.2, 2.8, 3.4, 1.4], row_h=0.44, font_size=20, mono_cols=(),
                         colors=[[LAM, NO, HEAD, GREY_A, YES]] * len(rows)).next_to(head, DOWN, buff=0.45)
        tab.set_x(0)
        notes = VGroup(
            label('fixed base 256 here; \\ every fingerprint match is checked exactly', font_size=21,
                  color=WHITE),
            label(r"its strength: \ many patterns of one length at once \ (a hash set of fingerprints), \ and "
                  r"the 2D version for images", font_size=21, color=GREY_A),
            label(r"its descendants: \ rsync, \ deduplication, \ plagiarism detection \ (chapter 14)", font_size=21,
                  color=CTRL),
        ).arrange(DOWN, buff=0.22).to_edge(DOWN, buff=0.45)
        with self.voiceover(
            f"Let's look for Queequeg in Moby-Dick, {words(d['n'])} letters. <bookmark mark='a'/> "
            f"With a small modulus, the fingerprints often match by accident. Each false alarm costs "
            f"a real comparison, and then it's thrown out. <bookmark mark='b'/> Take a bigger "
            f"modulus, and the false alarms nearly vanish. We used one fixed base. If you pick the "
            f"base at random, the promise from the last screen holds, whatever the text. "
            f"<bookmark mark='c'/> Here's the best part. You can look for a thousand words of the "
            f"same length at once, just by keeping all their fingerprints in one table. "
            f"<bookmark mark='d'/> And a fingerprint that rolls along comes back in every backup "
            f"program that only sends what has changed."
        ) as vo:
            self.play(FadeIn(head), FadeIn(VGroup(*tab.cells[0])), FadeIn(tab.rule))
            vo.wait_until("a")
            self.play(LaggedStart(*[FadeIn(VGroup(*r)) for r in tab.cells[1:3]], lag_ratio=0.4))
            vo.wait_until("b")
            self.play(LaggedStart(*[FadeIn(VGroup(*r)) for r in tab.cells[3:]], lag_ratio=0.3), FadeIn(notes[0]))
            vo.wait_until("c")
            self.play(FadeIn(notes[1]))
            vo.wait_until("d")
            self.play(FadeIn(notes[2]))
        self.wait(0.3)
        self.clear_scene()
