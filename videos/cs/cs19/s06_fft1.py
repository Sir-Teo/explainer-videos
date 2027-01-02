from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

import numpy as np

from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs19.common import (BG, CODE, COST, CTRL, DATA, FUNC, HEAD, LAM, NO, PART, YES, code, load, mono, words)


class FftOne(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.two_ways()
        self.which_points()
        self.squaring()
        self.recursion()

    def way_in(self):
        with self.voiceover(
            "Multiply these two Roman numerals. <bookmark mark='a'/> Nobody would. You'd write them as "
            "forty-seven and twenty-three first, and then it's schoolwork. <bookmark mark='b'/> They're the same "
            "numbers in other clothes. <bookmark mark='c'/> Is there an outfit in which multiplying costs almost "
            "nothing? And how quickly can you change into it?"
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(B.row(B.say_(r'XLVII', '#5AC8FA', 120), B.say_(r'$\times$', '#FFFFFF', 120), B.say_(r'XXIII', '#FFD166', 120), buff=0.7), r"multiply these"),
                B.Panel(B.row(B.say_(r'47', '#5AC8FA', 150), B.say_(r'$\times$', '#FFFFFF', 150), B.say_(r'23', '#FFD166', 150), buff=0.7), r"now it's schoolwork"),
                B.Panel(B.row(D.tshirt(1.8), B.arrow(), D.jersey(1.8), buff=0.6), r"the same numbers in other clothes"),
                B.Panel(picture("clock + tshirt > ?"), r"how fast can you change?"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(5, r"The FFT, \ I: \ values instead of coefficients", r"Where should a polynomial be evaluated?", lit=(1965,), extra=((1805, r"Gauss, \ on the orbits of asteroids"), (1965, r"Cooley and Tukey")), part=PART, said="Chapter five. The fast Fourier transform, part one: values instead of coefficients.")

    def two_ways(self):
        head = label(r"Two ways to hold a polynomial", font_size=34).to_edge(UP, buff=0.3)
        coef = VGroup(
            label(r"\textbf{coefficients}", font_size=24, color=DATA),
            MathTex(r"A(x) = a_0 + a_1 x + \cdots + a_{n-1} x^{n-1}", font_size=32),
            label(r"multiply two: \ every $a_i$ times every $b_j$: \ $n^2$", font_size=21, color=NO),
        ).arrange(DOWN, buff=0.25)
        vals = VGroup(
            label(r"\textbf{values}", font_size=24, color=YES),
            MathTex(r"A(x_0),\ A(x_1),\ \ldots,\ A(x_{2n-1})", font_size=32),
            label('multiply values: $C(x_k)=A(x_k)B(x_k)$ at $N\\ge 2n-1$ distinct points', font_size=21, color=YES),
        ).arrange(DOWN, buff=0.25)
        VGroup(coef, vals).arrange(RIGHT, buff=1.0).next_to(head, DOWN, buff=0.7)
        # a parabola through three points: three values determine it
        ax = Axes(x_range=[-2, 2, 1], y_range=[-1, 4, 1], x_length=4.2, y_length=2.6,
                  axis_config={"color": GREY_D, "include_ticks": False}).to_edge(DOWN, buff=0.4).shift(LEFT * 3.4)
        f = ax.plot(lambda x: 0.6 * x * x - 0.4 * x + 0.5, color=DATA, x_range=[-1.9, 1.9])
        dots = VGroup(*[Dot(ax.c2p(x, 0.6 * x * x - 0.4 * x + 0.5), color=HEAD, radius=0.08) for x in (-1.2, 0.3, 1.5)])
        pts = VGroup(
            label(r"$n$ values pin down a polynomial of degree $< n$ \ (interpolation)", font_size=21, color=GREY_A),
            label(r"so: \ evaluate, \ multiply pointwise, \ interpolate back", font_size=22, color=HEAD),
            label(r"the catch: \ evaluating at $2n$ points costs $2n \cdot n$ the obvious way", font_size=21,
                  color=NO),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.25).next_to(ax, RIGHT, buff=0.7)
        with self.voiceover(
            
            "Take two polynomials and multiply them. <bookmark mark='a'/> Term by term, with n terms each, that's "
            "n squared small products. <bookmark mark='b'/> But pick a point, and work out each polynomial there. "
            "The product's value is just those two values multiplied. One multiplication per point. <bookmark "
            "mark='c'/> And enough points fix a polynomial completely. The product needs at least two n minus one "
            "of them. <bookmark mark='d'/> So here's a plan. Evaluate both at enough points, multiply point by "
            "point, and turn the values back into coefficients. <bookmark mark='e'/> Done carelessly, the "
            "evaluating costs n squared again. The trick is to choose points that can share their work."
        ) as vo:
            self.play(FadeIn(head))
            vo.wait_until("a")
            self.play(FadeIn(coef))
            vo.wait_until("b")
            self.play(FadeIn(vals))
            vo.wait_until("c")
            self.play(Create(ax), Create(f), FadeIn(dots), FadeIn(pts[0]))
            vo.wait_until("d")
            self.play(FadeIn(pts[1]))
            vo.wait_until("e")
            self.play(FadeIn(pts[2]))
        self.wait(0.3)
        self.clear_scene()

    def which_points(self):
        def points():
            ax = VGroup(Line(LEFT * 3.6, RIGHT * 3.6, stroke_width=4, color=GREY_B), Line(DOWN * 0.3, UP * 3.0, stroke_width=4, color=GREY_B))
            f = lambda x: 0.28 * x * x + 0.22 * x + 0.3
            c = FunctionGraph(f, x_range=[-3.2, 2.6], stroke_width=7, color=DATA)
            return VGroup(ax, c, *[DashedLine([x, 0, 0], [x, f(x), 0], color=HEAD, stroke_width=4) for x in (-2.2, 2.2)], *[Dot([x, f(x), 0], radius=0.15, color=HEAD) for x in (-2.2, 2.2)],
                          MathTex("-x", font_size=64, color=HEAD).move_to([-2.2, -0.45, 0]), MathTex("x", font_size=64, color=HEAD).move_to([2.2, -0.4, 0]))
        with self.voiceover(
            
            "Separate the even powers from the odd ones. <bookmark mark='a'/> Each half is now a polynomial in x "
            "squared. <bookmark mark='b'/> Now try two opposite points, x and minus x. <bookmark mark='c'/> Their "
            "squares are the same. So both use the same two values, and only the sign of the odd part flips. "
            "<bookmark mark='d'/> Two points for the work of one. <bookmark mark='e'/> To do it again, the "
            "squares have to come in opposite pairs too. <bookmark mark='f'/> Ordinary numbers can't do that, "
            "because a real square is never negative. We need numbers whose squares can be."
        ) as vo:
            B.storyboard(self, vo, "abcdef", [
                B.Panel(pix.cells(("$a_0$", "$a_1$", "$a_2$", "$a_3$", "$a_4$", "$a_5$"), colors=[DATA, LAM] * 3, side=1.4, size=60), r"split the coefficients: even and odd", HEAD),
                B.Panel(pix.math((("A(x) = ", WHITE), (r"A_{\text{even}}(x^2)", DATA), ("+\\, x\\,", WHITE), (r"A_{\text{odd}}(x^2)", LAM)), 110), r"two smaller polynomials, in $x^2$", GREY_A),
                B.Panel(points(), r"ask at $x$ and at $-x$", HEAD),
                B.Panel(B.row(pix.math(r"E + xO", DATA, 130), pix.math(r"E - xO", LAM, 130), buff=1.6), r"the same two values, one sign apart", YES),
                B.Panel(B.row(pix.math(r"\pm x", HEAD, 150), B.arrow(), pix.math(r"x^2", YES, 170), buff=0.9), r"two answers for the price of one", YES),
                B.Panel(B.row(pix.math(r"\pm x", HEAD, 130), B.arrow(), pix.math(r"\pm x^2\,?", HEAD, 130), B.arrow(), pix.math(r"\pm x^4\,?", HEAD, 130), buff=0.5), r"to go on, the squares must pair up too", HEAD),
                B.Panel(B.row(B.named(pix.math(r"x^2 \ge 0", NO, 120), r"real numbers cannot", NO, 52), B.named(pix.ring(8, 1.3, color=YES), r"these can", YES, 52), buff=1.6), r"so use the complex roots of 1", YES),
            ])
        self.clear_scene()

    def squaring(self):
        self.ask(r"Evaluate a degree-$n$ polynomial at $n$ chosen points. \\ With the right points, the cost?",
                 [r"$n^2$", r"$n \log n$", r"$n$"], 1,
                 say="Evaluating a polynomial at n points normally costs n squared. Choose the points cleverly. What's the cost?",
                 reveal="n log n: roots of unity square into each other, so the work halves at every level.")
        head = label(r"The roots of unity", font_size=34).to_edge(UP, buff=0.3)
        c0 = LEFT * 3.0 + DOWN * 0.3
        R = 2.4
        circle = Circle(radius=R, color=GREY_D, stroke_width=1.5).move_to(c0)
        axes = VGroup(Line(c0 + LEFT * 2.8, c0 + RIGHT * 2.8, color=GREY_D, stroke_width=1),
                      Line(c0 + DOWN * 2.8, c0 + UP * 2.8, color=GREY_D, stroke_width=1))
        cols = [DATA, YES, HEAD, LAM, CTRL, NO, FUNC, COST]

        def ring(n, rad=0.11):
            return VGroup(*[Dot(c0 + R * np.array([np.cos(2 * np.pi * k / n), np.sin(2 * np.pi * k / n), 0]),
                                radius=rad, color=cols[k % n % 8]) for k in range(n)])
        r8 = ring(8)
        lab = MathTex(r"\omega = e^{2\pi i / 8}", font_size=30, color=HEAD).next_to(circle, UP, buff=0.15)
        side = VGroup(
            MathTex(r"\omega^k = e^{2\pi i k/n}: \ \text{the } n \text{ solutions of } z^n = 1", font_size=28),
            label(r"opposite points: \ $\omega^{k + n/2} = -\omega^k$", font_size=22, color=GREY_A),
            label(r"squaring doubles the angle: \ 8 points land on 4, \ then 2, \ then 1", font_size=22,
                  color=YES),
            label(r"and each new set again comes in $\pm$ pairs", font_size=22, color=HEAD),
            MathTex(r"T(n) = 2\,T(n/2) + O(n) = O(n \log n)", font_size=32, color=LAM),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.3).to_edge(RIGHT, buff=0.5)
        if side.width > 6.0:
            side.scale_to_fit_width(6.0).to_edge(RIGHT, buff=0.5)
        with self.voiceover(
            
            "Complex numbers can do it. <bookmark mark='a'/> Put eight points evenly round a circle. These are "
            "the eighth roots of unity: raise any of them to the eighth power, and you get one. <bookmark "
            "mark='b'/> They come in opposite pairs. <bookmark mark='c'/> Squaring a point doubles its angle. "
            "Watch all eight. Opposite points land together, and eight become four. <bookmark mark='d'/> Those "
            "four are two opposite pairs again. Square them, and you have two points, then just one. At every "
            "level they pair up, exactly as we need. <bookmark mark='e'/> So each size costs two halves plus one "
            "quick pass: n log n. Working out the values at these points is called the discrete Fourier "
            "transform. Doing it this way is the fast Fourier transform."
        ) as vo:
            self.play(FadeIn(head), Create(circle), FadeIn(axes))
            vo.wait_until("a")
            self.play(LaggedStart(*[FadeIn(d, scale=0.5) for d in r8], lag_ratio=0.12), FadeIn(lab), FadeIn(side[0]))
            vo.wait_until("b")
            pairs = VGroup(*[DashedLine(r8[k].get_center(), r8[k + 4].get_center(), color=GREY_B, stroke_width=1.5)
                             for k in range(4)])
            self.play(Create(pairs), FadeIn(side[1]))
            vo.wait_until("c")
            self.play(FadeOut(pairs), FadeIn(side[2]))
            cur = r8
            for n in (4, 2, 1):
                target = ring(n, 0.14)
                self.play(*[cur[k].animate.move_to(target[k % n].get_center()).set_color(target[k % n].get_color())
                            for k in range(len(cur))], run_time=1.6)
                if n == 4:
                    vo.wait_until("d")
                    self.play(FadeIn(side[3]))
            vo.wait_until("e")
            self.play(FadeIn(side[4]))
        self.wait(0.3)
        self.clear_scene()

    def recursion(self):
        head = label(r"The whole algorithm", font_size=34).to_edge(UP, buff=0.3)
        prog = code([
            "def fft(a):",
            "    n = len(a)",
            "    if n == 1: return a",
            "    even, odd = fft(a[0::2]), fft(a[1::2])",
            "    out = [0] * n",
            "    for k in range(n // 2):",
            "        t = exp(-2j*pi*k/n) * odd[k]",
            "        out[k]        = even[k] + t",
            "        out[k + n//2] = even[k] - t",
            "    return out",
        ], size=20).scale_to_fit_width(7.4).to_edge(LEFT, buff=0.6).shift(DOWN * 0.2)
        pts = VGroup(
            label(r"ten lines, \ $n \log n$ time", font_size=24, color=YES),
            flush(r"the inverse is the same transform \\ with $\omega^{-1}$, \ divided by $n$", font_size=22,
                  color=GREY_A),
            flush('evaluate, multiply, invert: polynomial convolution \\\\ $O(n\\log n)$ arithmetic; bit work is a different metric', font_size=22,
                  color=HEAD),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.4).to_edge(RIGHT, buff=0.5)
        if pts.width > 4.9: pts.scale_to_fit_width(4.9)
        pts.move_to([3.95,0,0])
        with self.voiceover(
            
            "Here's the whole thing in code. <bookmark mark='a'/> Split into even and odd, transform each half, "
            "then put the pairs back together: one multiplication, one addition, one subtraction. It works for "
            "any length that's a power of two. <bookmark mark='b'/> The way back is the same program with the "
            "opposite sign, and a division at the end. <bookmark mark='c'/> Pad the inputs with zeros, and you "
            "can multiply two polynomials in n log n steps. The values are rounded, though. Whether the answer is "
            "exact is another question, and we'll come to it."
        ) as vo:
            self.play(FadeIn(head), FadeIn(prog))
            vo.wait_until("a")
            self.play(FadeIn(pts[0]))
            vo.wait_until("b")
            self.play(FadeIn(pts[1]))
            vo.wait_until("c")
            self.play(FadeIn(pts[2]))
        self.wait(0.3)
        self.clear_scene()
