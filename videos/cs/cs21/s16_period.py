from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from explainer.cs.algo import strings as St
from videos.cs.cs21.common import (CTRL, DATA, HEAD, LAM, NO, PART, YES, grid_table, load, mono, words)


class Period(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.fine_wilf()
        self.palindromes()
        self.lyndon()

    def way_in(self):
        with self.voiceover(
            "Trace the pattern of some striped wallpaper, and slide the tracing along until it fits again. "
            "<bookmark mark='a'/> This one fits after five stripes. <bookmark mark='b'/> It also fits after "
            "eight. <bookmark mark='c'/> That sounds harmless. But if both are true over a long enough stretch, "
            "every stripe must be the same. Why?"
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(B.row(pix.cells(list('abaababa'), colors=['#5AC8FA' if c == 'a' else '#FFD166' for c in 'abaababa'], side=1.0)), r"a pattern of stripes"),
                B.Panel(B.row(B.say_('5', '#4CD98A', 150), B.arrow(), pix.tick(1.3), buff=0.6), r"it fits after five"),
                B.Panel(B.row(B.say_('8', '#4CD98A', 150), B.arrow(), pix.tick(1.3), buff=0.6), r"and after eight"),
                B.Panel(B.row(pix.cells(['a']*12, side=0.9)), r"then all stripes are alike?"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(15, r"Periods, \ palindromes and Lyndon words", r"What structure hides inside one string?", lit=(1965, 1975), extra=((1965, r"Fine--Wilf"), (1975, r"Manacher")), part=PART, said="Chapter fifteen. Periods, palindromes and Lyndon words.")

    def fine_wilf(self):
        self.ask(r"A long string with periods 4 and 6. \\ It must also have period...", [r"2", r"10", r"24"], 0,
                 say="A long enough string has periods four and six. What other period must it have?",
                 reveal="Two, their greatest common divisor: the Fine and Wilf theorem.")
        head = label(r"Periods", font_size=36).to_edge(UP, buff=0.35)
        w = "abaababaaba"
        per = St.periods(w.encode())
        cells = VGroup(*[VGroup(Square(side_length=0.62, stroke_color=DATA, stroke_width=1.5), mono(c, 26, WHITE))
                         for c in w]).arrange(RIGHT, buff=0)
        for c in cells:
            c[1].move_to(c[0])
        cells.move_to(UP * 1.15)
        arcs5 = VGroup(*[ArcBetweenPoints(cells[i].get_top(), cells[i + 5].get_top(), angle=-0.8, color=YES,
                                          stroke_width=1.6) for i in range(len(w) - 5)])
        arcs8 = VGroup(*[ArcBetweenPoints(cells[i].get_bottom(), cells[i + 8].get_bottom(), angle=0.6, color=HEAD,
                                          stroke_width=1.6) for i in range(len(w) - 8)])
        t5 = mono("p = 5", 18, YES).next_to(arcs5, UP, buff=0.08)
        t8 = mono("p = 8", 18, HEAD).next_to(arcs8, DOWN, buff=0.08)
        lines = VGroup(
            label(rf"$p$ is a period if $s_i = s_{{i+p}}$ wherever both exist: \ \texttt{{{w}}} has periods "
                  rf"{', '.join(str(p) for p in per)}", font_size=21, color=WHITE),
            label(r"the periods are $n$ minus the borders: \ KMP's failure function lists them all", font_size=21,
                  color=GREY_A),
            MathTex(r"\text{periods } p, q \text{ and } n \ge p + q - \gcd(p, q) \;\Longrightarrow\; \gcd(p, q) "
                    r"\text{ is a period}", font_size=32, color=LAM),
            label(r"Fine and Wilf (1965): \ and this string, \ one character shorter than the bound, \ shows it is "
                  r"tight", font_size=21, color=HEAD),
            label("periodicity supports safe skips: \\ Galil's refinement and the two-way matching strategy", font_size=20, color=GREY_A),
        ).arrange(DOWN, buff=0.28).to_edge(DOWN, buff=0.45)
        with self.voiceover(
            
            "Now look inside a single piece of text. <bookmark mark='a'/> It has period p if every letter is the "
            "same as the one p places later. This one has periods five and eight. <bookmark mark='b'/> They come "
            "straight from the borders in chapter three. <bookmark mark='c'/> In 1965 Nathan Fine and Herbert "
            "Wilf proved when two periods force a third. If the text is at least p plus q long, less their "
            "greatest common divisor, then that divisor is a period too. <bookmark mark='d'/> Five and eight "
            "share only one. So with twelve letters, they'd all have to be the same. Ours has eleven, and just "
            "escapes. <bookmark mark='e'/> Search programs use this to know how far they can safely skip."
        ) as vo:
            self.play(FadeIn(head), FadeIn(cells))
            vo.wait_until("a")
            self.play(Create(arcs5), FadeIn(t5), FadeIn(lines[0]))
            self.play(Create(arcs8), FadeIn(t8))
            for mk, ln in zip("bcde", lines[1:]):
                vo.wait_until(mk)
                self.play(FadeIn(ln, shift=UP * 0.1))
        self.wait(0.3)
        self.clear_scene()

    def palindromes(self):
        d = load("period")
        head = label('Longest normalized palindrome, \\ at least 4 distinct letters', font_size=34).to_edge(UP, buff=0.35)
        lines = VGroup(
            label(r"expanding around each of $2n$ centres is quadratic in the worst case \ (\texttt{aaaa}\dots)",
                  font_size=22, color=WHITE),
            label('Manacher: \\ reuse the mirror radius, \\ clipped at the known right edge; \\ then extend',
                  font_size=22, color=LAM),
            label(r"the right edge of the known palindrome only moves right: \ $O(n)$", font_size=22, color=YES),
        ).arrange(DOWN, buff=0.25).next_to(head, DOWN, buff=0.45)
        pal = d["palindrome"]
        big_ = label(r"\textit{Able was I ere I saw Elba.}", font_size=44, color=HEAD).next_to(lines, DOWN, buff=0.6)
        src = label(r"Lenehan, \ in \textit{Ulysses} \ (1922)", font_size=22, color=GREY_A).next_to(big_, DOWN,
                                                                                                buff=0.2)
        stats = label(rf"letters only: \ {words(d['scanned'])} of them, \ {d['t_manacher']:.0f} s in Python; \ "
                      rf"{d['pal_len']} letters, \ \texttt{{{pal}}} \ (at least 4 distinct letters)", font_size=20,
                      color=WHITE).to_edge(DOWN, buff=0.6)
        if stats.width > 13:
            stats.width = 13
        with self.voiceover(
            
            "What's the longest palindrome in all thirty novels? We keep only the letters, and ask for at least "
            "four different ones. <bookmark mark='a'/> You could try every middle, and grow outwards. For a long "
            "row of a's, that's very slow. <bookmark mark='b'/> In 1975 Glenn Manacher noticed something. Inside "
            "a palindrome, the left half mirrors the right. So much of what you find on one side you already know "
            "from the other. <bookmark mark='c'/> The right-hand edge only ever moves forward, so a single pass "
            "is enough. <bookmark mark='d'/> We ran it over nineteen million letters. The winner has nineteen, "
            "and it's Lenehan in Ulysses: able was I ere I saw Elba."
        ) as vo:
            self.play(FadeIn(head), FadeIn(lines[0]))
            for mk, ln in zip("abc", lines):
                vo.wait_until(mk)
                self.play(Indicate(ln, color=WHITE) if mk == "a" else FadeIn(ln, shift=UP * 0.1))
            vo.wait_until("d")
            self.play(FadeIn(stats))
            self.play(Write(big_), FadeIn(src))
        self.wait(0.5)
        self.clear_scene()

    def lyndon(self):
        d = load("period")
        ex = d["lyndon"]
        with self.voiceover(
            
            "One last curiosity. <bookmark mark='a'/> A Lyndon word is one that comes before all its own "
            "rotations in the dictionary. <bookmark mark='b'/> Chen, Fox and Lyndon proved that any text splits "
            "into such words in exactly one way, if each may not be larger than the one before. <bookmark "
            "mark='c'/> Banana is b, an, an, a. Mississippi is m, iss, iss, ipp, i. <bookmark mark='d'/> "
            "Jean-Pierre Duval found the split in a single pass, with hardly any memory. <bookmark mark='e'/> It "
            "gives a Burrows–Wheeler transform that needs no end marker. And in 2017 it was the key to a proof "
            "that a text of n letters has fewer than n repeating stretches that can't be made longer."
        ) as vo:
            B.storyboard(self, vo, "abcde", [
                B.Panel(pix.box(r"Lyndon words", HEAD, 90), r"one more piece of structure", HEAD),
                B.Panel(B.row(pix.mono("iss", YES, 120), pix.math("<", HEAD, 130), pix.over(pix.mono("ssi", GREY_B, 90), pix.mono("sis", GREY_B, 90), buff=0.3), buff=0.8), r"smaller than each of its rotations", WHITE),
                B.Panel(B.row(pix.cells([""] * 8, color=GREY_B, side=0.7), B.arrow(), pix.cells([""] * 3, color=HEAD, side=0.7), pix.math(r"\ge", GREY_A, 80), pix.cells([""] * 3, color=LAM, side=0.7), pix.math(r"\ge", GREY_A, 80), pix.cells([""] * 2, color=YES, side=0.7), buff=0.25), r"every string splits into them, in one way", HEAD),
                B.Panel(pix.over(*[VGroup(*[pix.box(f, c, 60, h=1.0) for f in fs]).arrange(RIGHT, buff=0.15) for (w, fs), c in list(zip(ex.items(), (DATA, LAM, YES)))[:2]], buff=0.45), r"banana, and Mississippi", LAM),
                B.Panel(B.row(B.pic("clock", 2.2), pix.math(r"O(n)", YES, 150), buff=1.0), r"found in one pass, with constant memory", GREY_A),
                B.Panel(B.row(pix.mono("abaabaab", GREY_A, 96), pix.math(r"\#\text{runs} < n", HEAD, 120), buff=1.0), r"and the key to a theorem on repetitions, 2017", GREY_A),
            ])
        self.clear_scene()
