from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

import math

from explainer.cs import *  # noqa: F403
from videos.cs.cs30.common import (BG, CTRL, DATA, HEAD, LAM, NO, PART, YES, fit_right, load, mono)


class DiscreteLogs(WatchScene):
    def construct(self):
        self.card()
        self.bsgs()
        self.pohlig()
        self.index()

    def card(self):
        self.chapter(8, r"Discrete logarithms", r"How hard is it to undo $g^x$?", lit=(1971, 1978, 2015), extra=((1971, r"Shanks: \ baby-step giant-step"), (1978, r"Pohlig--Hellman; \ rho"),
                                   (2015, r"Logjam")), part=PART, said="Chapter eight. Discrete logarithms.")

    def bsgs(self):
        self.ask(r"Discrete log in a group of order $p$. \\ Baby-step giant-step takes about...", [r"$p$",
                 r"$\sqrt{p}$", r"$\log p$"], 1,
                 say="A discrete logarithm in a group with p elements. How many steps does baby-step giant-step need?",
                 reveal="About the square root of p, in time and in memory.")
        d = load("dlog")
        head = label(r"Baby steps, \ giant steps", font_size=34).to_edge(UP, buff=0.3)
        m = 6
        baby = VGroup(*[VGroup(Square(side_length=0.6, stroke_color=DATA, fill_color=DATA, fill_opacity=0.2),
                               ).add(label(rf"$g^{{{j}}}$", font_size=18).move_to([0, 0, 0])) for j in range(m)])
        for j, b in enumerate(baby):
            b[1].move_to(b[0])
        baby.arrange(RIGHT, buff=0.08).next_to(head, DOWN, buff=0.7).to_edge(LEFT, buff=1.0)
        bl = label(r"baby steps: \ a table of $g^0 \ldots g^{m-1}$", font_size=19, color=DATA).next_to(baby, UP,
                                                                                                   buff=0.15)
        giant = VGroup(*[label(t, font_size=20, color=HEAD) for t in
                         (r"$h$", r"$h g^{-m}$", r"$h g^{-2m}$", r"$h g^{-3m}$")]).arrange(RIGHT, buff=0.7)
        giant.next_to(baby, DOWN, buff=0.9).align_to(baby, LEFT)
        gl = label(r"giant steps: \ until one lands in the table", font_size=19, color=HEAD).next_to(giant, DOWN,
                                                                                                buff=0.15)
        hit = SurroundingRectangle(giant[3], color=YES, buff=0.08)
        hl = label(r"$h g^{-3m} = g^{j}$ \ $\Rightarrow$ \ $x = 3m + j$", font_size=22, color=YES).next_to(gl, DOWN,
                                                                                                      buff=0.3)
        rows = d["rows"]
        ax = Axes(x_range=[22, 42, 4], y_range=[0, 4, 1], x_length=4.4, y_length=2.8,
                  axis_config={"color": GREY_D, "include_numbers": False}).to_edge(RIGHT, buff=0.8).shift(UP * 0.4)
        lg = lambda s: math.log10(s) + 4     # noqa: E731
        line = VMobject(color=HEAD, stroke_width=3).set_points_as_corners([ax.c2p(r["bits"], lg(r["seconds"]))
                                                                           for r in rows])
        dts = VGroup(*[Dot(ax.c2p(r["bits"], lg(r["seconds"])), radius=0.05, color=HEAD) for r in rows])
        xt = VGroup(*[label(str(x), font_size=14, color=GREY_A).next_to(ax.c2p(x, 0), DOWN, buff=0.08)
                      for x in (24, 32, 40)])
        yt = VGroup(*[label(t, font_size=14, color=GREY_A).next_to(ax.c2p(22, y), LEFT, buff=0.08)
                      for y, t in ((1, "1 ms"), (3, "0.1 s"))])
        axl = label(r"bits of $p$; \ time \ (ours)", font_size=16, color=GREY_A).next_to(ax, DOWN, buff=0.4)
        note = label(r"$m = \lceil\sqrt{n}\rceil$: \ about $2\sqrt{n}$ work and $\sqrt{n}$ memory: \ every 2 bits of $p$ "
                     r"double the time", font_size=21, color=WHITE).to_edge(DOWN, buff=0.4)
        with self.voiceover(
            "Chapter three left a question: how fast can g to the x be undone? Trying every x takes p steps. Daniel "
            "Shanks found a square root in 1971. <bookmark mark='a'/> Write the unknown x as i times m plus j, with m "
            "about the square root of p. First take baby steps: store g to the j for every j below m. <bookmark "
            "mark='b'/> Then take giant steps from the target: h, h divided by g to the m, by g to the two m, and so "
            "on, looking each one up in the table. <bookmark mark='c'/> When one matches, x is read off. About two "
            "square roots of p operations, and a square root's worth of memory. <bookmark mark='d'/> Our runs: each "
            "four more bits of p multiply the time by about five, close to the four a square root predicts. Pollard's rho does the same "
            "with almost no memory."
        ) as vo:
            self.play(FadeIn(head))
            vo.wait_until("a")
            self.play(LaggedStart(*[FadeIn(b) for b in baby], lag_ratio=0.2), FadeIn(bl))
            vo.wait_until("b")
            self.play(LaggedStart(*[FadeIn(g_) for g_ in giant], lag_ratio=0.4), FadeIn(gl))
            vo.wait_until("c")
            self.play(Create(hit), FadeIn(hl), FadeIn(note))
            vo.wait_until("d")
            self.play(Create(ax), FadeIn(xt), FadeIn(yt), FadeIn(axl), Create(line), FadeIn(dts))
        self.wait(0.3)
        self.clear_scene()

    def pohlig(self):
        d = load("dlog")
        fac = r" \cdot ".join(sorted(d["smooth_factors"], key=int))
        with self.voiceover(
            "The square root is of the group's order, and the order's structure matters. <bookmark mark='a'/> Stephen "
            "Pohlig and Martin Hellman showed in 1978 that a discrete logarithm splits into one smaller logarithm for "
            "each prime factor of p minus one, glued back together by the Chinese remainder theorem. <bookmark "
            "mark='b'/> Here is an eighty-four-bit prime whose p minus one is a product of small primes. <bookmark "
            "mark='c'/> The largest is a hundred and nine, so every piece is tiny, and the whole logarithm takes under "
            "a millisecond. <bookmark mark='d'/> A safe prime is twice a prime plus one. Then p minus one has a huge "
            "prime factor, and nothing beats the full square root. <bookmark mark='e'/> So Diffie-Hellman groups are "
            "built from safe primes, or work in a subgroup of large prime order."
        ) as vo:
            B.storyboard(self, vo, "abcde", [
                B.Panel(B.row(pix.math(r"\sqrt{q}", HEAD, 200), label(r"of what?", font_size=80, color=GREY_A), buff=0.9), r"the group's structure matters", HEAD),
                B.Panel(B.row(pix.box(r"one big log", NO, 56), B.arrow(), *[pix.box("log", YES, 44) for _ in range(4)], buff=0.3), r"one small log for each factor of $p - 1$", WHITE),
                B.Panel(pix.over(pix.math(r"p - 1 =", WHITE, 90), pix.math(r" \cdot ".join([*fac.split(r" \cdot ")[:4], r"\cdots", *fac.split(r" \cdot ")[-2:]]), NO, 110), buff=0.5), r"84 bits, but built from small primes", NO),
                B.Panel(B.row(B.pic("explosion", 2.4), label(r"under 1 ms", font_size=110, color=NO), buff=0.9), r"every piece is tiny, so the log falls out", NO),
                B.Panel(pix.math((("p", HEAD), ("\\;=\\; 2\\,", GREY_A), ("q", YES), ("\\;+\\; 1", GREY_A)), 200), r"a safe prime leaves one huge factor", YES),
                B.Panel(B.row(B.pic("shield_check", 2.6), pix.math(r"g^{q} = 1", HEAD, 150), buff=1.0), r"so real groups have a large prime order", HEAD),
            ])
        self.clear_scene()

    def index(self):
        d = load("dlog")
        def ec():
            f = [ParametricFunction(lambda t, s=s: np.array([t, s * np.sqrt(max(t ** 3 - 2 * t + 2, 0)), 0]), t_range=[-1.7692, 1.9, 0.01], stroke_width=8, color=LAM) for s in (1, -1)]
            return VGroup(*f, *[Dot([x, s * np.sqrt(x ** 3 - 2 * x + 2), 0], radius=0.13, color=HEAD) for x, s in ((-1.2, 1), (0.4, 1), (1.5, -1))]).scale_to_fit_height(3.4)
        with self.voiceover(
            "For the numbers modulo p there is something better than square roots, because numbers can be factored. "
            "<bookmark mark='a'/> If some power of g happens to factor into small primes, its exponent is a linear "
            "combination of the logarithms of those primes. <bookmark mark='b'/> Collect enough such smooth powers and "
            "solve the linear system, and you know the logarithm of every small prime. <bookmark mark='c'/> Then "
            "multiply the target by random powers of g until the product is smooth, and its logarithm falls out. Ours "
            "works on a thirty-bit prime in a tenth of a second. <bookmark mark='d'/> Index calculus is "
            "sub-exponential, like the sieves, which is why Diffie-Hellman over integers needs primes of two thousand "
            "bits. <bookmark mark='e'/> Worse, the expensive first stage depends only on the prime, not on the "
            "exchange. <bookmark mark='f'/> In 2015 the Logjam researchers showed that servers still accepting old "
            "five-hundred-and-twelve-bit export groups could be broken in minutes after one precomputation, and that a "
            "handful of shared thousand-bit primes were within reach of a national agency. <bookmark mark='g'/> "
            "Elliptic curve points cannot be factored into small pieces. There, only the generic square-root attacks "
            "are known."
        ) as vo:
            B.storyboard(self, vo, "abcdefg", [
                B.Panel(B.row(pix.math("60", DATA, 150), label("=", font_size=120), pix.math(r"2^2 \cdot 3 \cdot 5", YES, 150), buff=0.6), r"numbers can be factored: use it", HEAD),
                B.Panel(B.row(pix.math(r"g^k = 2^a\, 3^b\, 5^c", DATA, 96), B.arrow(), pix.math(r"k = a\,\ell_2 + b\,\ell_3 + c\,\ell_5", YES, 96), buff=0.5), r"a smooth power is an equation in logs", WHITE),
                B.Panel(B.row(pix.cells(("$\\ell_2$", "$\\ell_3$", "$\\ell_5$", "$\\ell_7$", "$\\cdots$"), color=YES, side=1.5, size=64), pix.tick(1.2), buff=0.8), r"solve them: the log of every small prime", DATA),
                B.Panel(B.row(pix.math(r"h\,g^{s}", HEAD, 130), B.arrow(), pix.box(r"smooth", YES, 60), B.arrow(), pix.math(r"\log h", YES, 120), buff=0.5), r"ours: a 30-bit prime in a tenth of a second", YES),
                B.Panel(B.row(B.bars([(256, "256", r"curve", YES), (2048, "2048", r"integers", NO)], 2.2, 1.6)), r"bits needed: why integer groups are so big", HEAD),
                B.Panel(B.row(B.named(B.pic("hourglass", 2.0), r"once, for $p$", NO, 48), B.arrow(), *[B.pic("lock", 1.5) for _ in range(4)], buff=0.45), r"the slow part is paid once per prime", NO),
                B.Panel(B.row(*[B.named(B.pic(n, 1.9), t, NO, 46) for n, t in (("lock", r"512 bits: minutes"), ("eye", r"1024 bits: a nation"))], buff=1.8), r"Logjam, 2015: shared primes", NO),
                B.Panel(B.row(ec(), B.crossed(pix.math(r"2^a\, 3^b\, 5^c", GREY_B, 100)), buff=1.0), r"points on a curve do not factor", LAM),
            ])
        self.clear_scene()
