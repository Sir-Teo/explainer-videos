from __future__ import annotations

import math

import numpy as np

from explainer import storyboard as B
from explainer.boards import picture
from explainer.cs import pics as pix
from explainer.cs import *  # noqa: F403
from videos.cs.cs28.common import (BG, CTRL, DATA, HEAD, LAM, NO, PART, YES, fit_right, load, mono)


class Fields(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.prime()
        self.gf256()
        self.which()

    def way_in(self):
        with self.voiceover(
            "On a clock, nine plus five is two. Adding works, and so does taking away. <bookmark mark='a'/> Now "
            "try to share. What, times two, gives one o'clock? You can go round all day and never land on it. "
            "<bookmark mark='b'/> So on this clock you can't divide. <bookmark mark='c'/> On a clock with seven "
            "hours, you always can. Why seven? And why would anybody fixing damaged data care?"
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(B.row(B.pic("clock",2.6),B.say_(r"$9+5=2$","#4ADE80",110),buff=0.8), r"adding on a clock"),
                B.Panel(B.row(B.pic("clock",2.6),B.say_(r"$2 \times {?} = 1$","#FFD166",110),buff=0.8), r"you never land on one"),
                B.Panel(B.row(B.say_(r"$\div$","#FF7A7A",170),pix.cross(1.2),buff=0.8), r"no dividing here"),
                B.Panel(B.row(B.pic("clock",2.6),B.say_(r"7","#4ADE80",170),buff=0.8), r"with seven hours, it works"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(5, r"Finite fields", r"Can bytes be added, multiplied and divided?", lit=(1830, 1960), extra=((1830, r"Galois"), (1960, r"Reed--Solomon")), part=PART, said="Chapter five. Finite fields.")

    def prime(self):
        self.ask(r"Arithmetic modulo $10$. \\ Can you divide by every nonzero number?", [r"yes", r"no"], 1,
                 say="Arithmetic modulo ten. Can you divide by every number except zero?",
                 reveal="No: two times five is zero, so two has no inverse. Modulo a prime, every nonzero number does.")
        head = label(r"Arithmetic modulo a prime", font_size=34).to_edge(UP, buff=0.3)
        p = 7
        cells = VGroup()
        for a in range(p):
            for b in range(p):
                v = a * b % p
                sq = Square(side_length=0.48, stroke_color=GREY_D, stroke_width=1,
                            fill_color=YES if v == 1 else (BG if v else GREY_E), fill_opacity=0.6 if v == 1 else 1)
                sq.move_to([-5.3 + 0.5 * b, 1.6 - 0.5 * a, 0])
                cells.add(VGroup(sq, mono(str(v), 18, WHITE if v else GREY_B).move_to(sq)))
        rh = VGroup(*[mono(str(a), 18, DATA).move_to([-5.85, 1.6 - 0.5 * a, 0]) for a in range(p)])
        ch = VGroup(*[mono(str(b), 18, DATA).move_to([-5.3 + 0.5 * b, 2.15, 0]) for b in range(p)])
        tl = label(r"$a \times b \bmod 7$", font_size=20, color=GREY_A).next_to(cells, DOWN, buff=0.25)
        lines = VGroup(
            label(r"a \textbf{field}: \ add, \ subtract, \ multiply, \ and divide by anything but 0", font_size=22,
                  color=WHITE),
            flush(r"the integers mod a prime $p$ form one, \ $\mathrm{GF}(p)$: \\ every row has exactly one 1, \ so "
                  r"every nonzero number has an inverse", font_size=22, color=YES),
            label(r"mod 8 fails: \ $2 \times 4 = 0$, \ and 2 has no inverse", font_size=22, color=NO),
            flush(r"in a field, \ a nonzero polynomial of degree $d$ has at most $d$ roots: \\ the fact Reed--Solomon "
                  r"codes rest on", font_size=22, color=HEAD),
            label(r"Galois \ (1830): \ there is a field of every prime-power size, \ and only those", font_size=22,
                  color=GREY_A),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.35).next_to(VGroup(cells, rh), RIGHT, buff=0.8).align_to(ch, UP)
        fit_right(lines)
        with self.voiceover(
            
            "We need numbers we can calculate with, and only a limited supply of them. <bookmark mark='a'/> A "
            "field is a set where you can add, subtract, multiply, and divide by anything but zero. <bookmark "
            "mark='b'/> A clock with a prime number of hours is one. In this times table for seven, there's a one "
            "in every row, so every number has a partner to divide by. <bookmark mark='c'/> With eight hours it "
            "fails. Two times four is zero, and two has no partner. <bookmark mark='d'/> And here's the fact that "
            "repairs your data: in a field, a polynomial of degree d is zero at no more than d places. <bookmark "
            "mark='e'/> Évariste Galois found that there's a field for every power of a prime, and no others."
        ) as vo:
            self.play(FadeIn(head), FadeIn(rh), FadeIn(ch), LaggedStart(*[FadeIn(c) for c in cells], lag_ratio=0.01),
                      FadeIn(tl), run_time=2.0)
            for mk, ln in zip("abcde", lines):
                vo.wait_until(mk)
                self.play(FadeIn(ln, shift=UP * 0.1))
        self.wait(0.3)
        self.clear_scene()

    def gf256(self):
        f = load("field")
        head = label(r"$\mathrm{GF}(256)$: \ a field of bytes", font_size=34).to_edge(UP, buff=0.3)
        o = np.array([-3.8, -0.8, 0])
        R = 2.4
        ring = VGroup(*[Dot(o + R * np.array([math.cos(PI / 2 - 2 * PI * i / 255), math.sin(PI / 2 - 2 * PI * i / 255),
                                              0]), radius=0.025, color=DATA) for i in range(255)])
        def at(i, r):
            t = PI / 2 - 2 * PI * i / 255
            return o + r * np.array([math.cos(t), math.sin(t), 0])
        labs = VGroup(*[Dot(at(i, R), radius=0.06, color=HEAD) for i in range(9)],
                      Arrow(at(0, R + 0.35), at(14, R + 0.35), buff=0, color=HEAD, stroke_width=2,
                            max_tip_length_to_length_ratio=0.3),
                      label(r"$\times \alpha$", font_size=18, color=HEAD).move_to(at(7, R + 0.65)))
        alab = MathTex(r"\alpha^0, \alpha^1, \alpha^2, \ldots, \alpha^{254}", font_size=26, color=DATA).move_to(o)
        seq = ", ".join(f"{v}" for v in f["powers"][:12])
        lines = VGroup(
            flush(r"a byte is a polynomial with bits as coefficients: \\ \texttt{10000011} $= x^7 + x + 1$",
                  font_size=21, color=WHITE),
            flush(r"add = XOR; \ multiply polynomials, \ then reduce \\ modulo $x^8 + x^4 + x^3 + x^2 + 1$", font_size=21,
                  color=GREY_A),
            flush(rf"powers of $\alpha = x$: \ {seq}, \ $\ldots$ \\ at $\alpha^8$ the reduction kicks in: \ {f['alpha8']}",
                  font_size=21, color=HEAD),
            flush(rf"all {f['order']} nonzero bytes appear exactly once: \\ $\alpha$ \textbf{{generates}} the field",
                  font_size=21, color=YES),
            flush(rf"so multiply by adding logarithms: \ \texttt{{0x{f['a']:02x}}} $\times$ \texttt{{0x{f['b']:02x}}} "
                  rf"$= \alpha^{{{f['log_a']}}} \alpha^{{{f['log_b']}}}$ \\ $= \alpha^{{{(f['log_a'] + f['log_b']) % 255}}}$ "
                  rf"$=$ \texttt{{0x{f['product']:02x}}}: \ two table lookups", font_size=21, color=DATA),
            flush(r"multiplying by $\alpha$ is a shift and a conditional XOR: \\ Part 5's linear-feedback shift "
                  r"register", font_size=21, color=LAM),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.3).next_to(ring, RIGHT, buff=0.8).align_to(ring, UP).shift(UP * 0.4)
        fit_right(lines)
        with self.voiceover(
            
            "Computers like bytes, and there are two hundred and fifty-six of those. That's a power of two, so a "
            "field of bytes exists. <bookmark mark='a'/> Read the eight bits as the coefficients of a polynomial. "
            "<bookmark mark='b'/> To add two bytes, exclusive-or them. To multiply, multiply the polynomials, "
            "then keep the remainder after dividing by a fixed one that can't be factored. <bookmark mark='c'/> "
            "Start at one and keep doubling: two, four, up to a hundred and twenty-eight. The next would be too "
            "big, and the remainder is twenty-nine. <bookmark mark='d'/> Go on, and you meet every byte except "
            "zero, once each. <bookmark mark='e'/> So every byte is a power of two in this field, and to multiply "
            "you just add the exponents. Slide rules worked like that. <bookmark mark='f'/> And doubling is only "
            "a shift, with sometimes an exclusive-or. Hardware loves it."
        ) as vo:
            self.play(FadeIn(head), FadeIn(lines[0]))
            vo.wait_until("b")
            self.play(FadeIn(lines[1]))
            vo.wait_until("c")
            self.play(LaggedStart(*[FadeIn(d) for d in ring], lag_ratio=0.01), FadeIn(alab), run_time=3.0)
            self.play(FadeIn(labs), FadeIn(lines[2]))
            for mk, ln in zip("def", lines[3:]):
                vo.wait_until(mk)
                self.play(FadeIn(ln, shift=UP * 0.1))
        self.wait(0.3)
        self.clear_scene()

    def which(self):
        g = load("gfpoly")
        head = label(r"Which polynomial?", font_size=34).to_edge(UP, buff=0.35)
        bars = VGroup()
        for i, (n, txt, col) in enumerate(((g["total_monic"], r"polynomials of degree 8", GREY_B),
                                           (g["irreducible"], r"irreducible: \ a field", DATA),
                                           (g["primitive"], r"primitive: \ $x$ generates it", YES))):
            r = Rectangle(width=8.0 * n / g["total_monic"], height=0.55, stroke_width=0, fill_color=col,
                          fill_opacity=0.8).move_to([-6.5, 1.6 - 1.0 * i, 0], aligned_edge=LEFT)
            bars.add(VGroup(r, label(str(n), font_size=22, color=WHITE).next_to(r, RIGHT, buff=0.15),
                            label(txt, font_size=20, color=col).next_to(r, RIGHT, buff=0.9)))
        lines = VGroup(
            label(r"any \textbf{irreducible} polynomial of degree 8 gives the field of 256 elements: \ they are all "
                  r"the same field, \ written differently", font_size=22, color=WHITE),
            label(rf"QR codes use \texttt{{{g['qr']}}}: \ primitive, \ so the powers of $x$ run through every byte",
                  font_size=22, color=YES),
            label(rf"AES \ (Part 29) \ uses \texttt{{{g['aes']}}}: \ irreducible but \textbf{{not}} primitive; "
                  r"\ there the generator is $x + 1$", font_size=22, color=HEAD),
            label(r"we checked all 256 by brute force: \ Gauss's formula predicts 30 irreducible, \ and $\varphi(255)/8"
                  r" = 16$ primitive", font_size=22, color=GREY_A),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.3).next_to(bars, DOWN, buff=0.6).to_edge(LEFT, buff=0.8)
        with self.voiceover(
            
            "Why that polynomial? <bookmark mark='a'/> There are two hundred and fifty-six to choose from, and "
            "thirty of them can't be factored. Any of those gives you the same field, with the names shuffled. "
            "<bookmark mark='b'/> For sixteen of them, doubling also runs through every byte. QR codes use one of "
            "those. <bookmark mark='c'/> AES, the cipher in the next film, chose one where it doesn't. There you "
            "multiply by three instead. <bookmark mark='d'/> We checked every one by brute force, and the old "
            "counting formulas agree."
        ) as vo:
            self.play(FadeIn(head), FadeIn(bars[0]))
            vo.wait_until("a")
            self.play(FadeIn(bars[1]), FadeIn(lines[0]))
            vo.wait_until("b")
            self.play(FadeIn(bars[2]), FadeIn(lines[1]))
            for mk, ln in zip("cd", lines[2:]):
                vo.wait_until(mk)
                self.play(FadeIn(ln, shift=UP * 0.1))
        self.wait(0.3)
        self.clear_scene()
