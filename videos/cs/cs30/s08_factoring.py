from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

import math

from explainer.cs import *  # noqa: F403
from videos.cs.cs30.common import (BG, CTRL, DATA, HEAD, LAM, NO, PART, YES, fit_right, load, mono)


class Factoring(WatchScene):
    def construct(self):
        self.card()
        self.rho()
        self.race()
        self.sieve()
        self.records()

    def card(self):
        self.chapter(7, r"Factoring", r"How hard is it to split $n$ into $p$ and $q$?", lit=(1975, 1981, 1990), extra=((1975, r"Pollard's rho"), (1981, r"Pomerance: \ quadratic sieve"),
                                   (1990, r"the number field sieve")), part=PART, said="Chapter seven. Factoring.")

    def rho(self):
        w = load("rhowalk")
        head = label(r"Pollard's rho", font_size=34).to_edge(UP, buff=0.3)
        walk, tail, cyc = w["walk"], w["tail"], w["cycle"]
        c0 = np.array([-4.0, 1.25, 0])
        R = 1.45
        pos = []
        for i in range(tail):
            pos.append(c0 + np.array([0, -R - 0.37 * (tail - i), 0]))
        for j in range(cyc):
            ang = -math.pi / 2 + 2 * math.pi * j / cyc
            pos.append(c0 + R * np.array([math.cos(ang), math.sin(ang), 0]))
        dots = VGroup(*[Dot(p, radius=0.07, color=HEAD if i >= tail else DATA) for i, p in enumerate(pos)])
        labs = VGroup(*[mono(str(walk[i]), 14, GREY_A).next_to(p, LEFT if i < tail or p[0] < c0[0] else RIGHT,
                                                               buff=0.08) for i, p in enumerate(pos)])
        links = VGroup(*[Arrow(pos[i], pos[i + 1], buff=0.08, stroke_width=1.8, color=GREY_B,
                               max_tip_length_to_length_ratio=0.25) for i in range(len(pos) - 1)])
        links.add(Arrow(pos[-1], pos[tail], buff=0.08, stroke_width=1.8, color=GREY_B, max_tip_length_to_length_ratio=0.25))
        notes = VGroup(
            label(rf"$n = {w['n']:,}$; \ iterate $x \mapsto x^2 + 1 \bmod n$".replace(",", "{,}"), font_size=21,
                  color=WHITE),
            flush(rf"look at the values mod the unknown factor $p = {w['p']}$: \\ only $p$ possible values, \ so they "
                  r"must repeat", font_size=21, color=DATA),
            label(rf"a tail of {tail}, \ then a cycle of {cyc}: \ the Greek letter $\rho$", font_size=21, color=HEAD),
            label(r"a repeat mod $p$ means $p \mid x_i - x_j$, \ so $\gcd(x_i - x_j, n)$ reveals $p$", font_size=21,
                  color=YES),
            label(rf"here: \ $\gcd = {w['gcd']}$; \ by the birthday bound, \ about $\sqrt{{p}}$ steps", font_size=21,
                  color=YES),
            label(r"Floyd's tortoise and hare \ (Part 17) \ finds the cycle in constant memory", font_size=21,
                  color=GREY_A),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.26)
        notes.move_to([-1.6 + notes.width / 2, 0.3, 0])
        fit_right(notes)
        with self.voiceover(
            "The simplest fast factoring method is John Pollard's, from 1975. <bookmark mark='a'/> Pick a starting "
            "number and iterate: square it, add one, reduce modulo n. The values look random. <bookmark mark='b'/> Now "
            "imagine reducing them, also, modulo the factor p we are looking for, one thousand and nine. There are only "
            "p possible values, so by the birthday paradox they start repeating after about the square root of p "
            "steps. <bookmark mark='c'/> Here, after a tail of seven values, the sequence falls into a cycle of "
            "fourteen. Drawn out, it has the shape of the Greek letter rho. <bookmark mark='d'/> We cannot see the "
            "values mod p, but we don't need to. A repeat mod p means p divides the difference of two values, so the "
            "gcd of that difference with n is p. <bookmark mark='e'/> And it is: one thousand and nine. <bookmark "
            "mark='f'/> Part 17's tortoise-and-hare trick detects the cycle without storing the sequence."
        ) as vo:
            self.play(FadeIn(head), FadeIn(notes[0]))
            vo.wait_until("b")
            self.play(FadeIn(notes[1]))
            self.play(LaggedStart(*[AnimationGroup(FadeIn(d_), FadeIn(l_)) for d_, l_ in zip(dots, labs)],
                                  lag_ratio=0.3), LaggedStart(*[GrowArrow(a) for a in links], lag_ratio=0.3),
                      run_time=5.0)
            vo.wait_until("c")
            self.play(FadeIn(notes[2]))
            vo.wait_until("d")
            self.play(FadeIn(notes[3]))
            vo.wait_until("e")
            self.play(FadeIn(notes[4]), Indicate(dots[tail], color=YES))
            vo.wait_until("f")
            self.play(FadeIn(notes[5]))
        self.wait(0.3)
        self.clear_scene()

    def race(self):
        self.ask(r"Pollard's rho finds a prime factor $p$ \\ in about how many steps?", [r"$p$", r"$\sqrt{p}$",
                 r"$\log p$"], 1,
                 say="Pollard's rho method hunts for a prime factor p. About how many steps does it take?",
                 reveal="About the square root of p, the birthday bound again.")
        f = load("factoring")
        head = label(r"Rho against the sieve, \ measured", font_size=34).to_edge(UP, buff=0.3)
        rows = f["rows"]
        ax = Axes(x_range=[8, 36, 4], y_range=[0, 7, 1], x_length=6.2, y_length=3.8,
                  axis_config={"color": GREY_D, "include_numbers": False}).next_to(head, DOWN, buff=0.6).to_edge(
            LEFT, buff=1.0)
        lg = lambda s: math.log10(s) + 4      # noqa: E731
        rho = VMobject(color=DATA, stroke_width=3).set_points_as_corners([ax.c2p(r["digits"], lg(r["rho_s"]))
                                                                          for r in rows])
        qs = VMobject(color=HEAD, stroke_width=3).set_points_as_corners([ax.c2p(r["digits"], lg(r["qs_s"]))
                                                                         for r in rows])
        dr = VGroup(*[Dot(ax.c2p(r["digits"], lg(r["rho_s"])), radius=0.05, color=DATA) for r in rows])
        dq = VGroup(*[Dot(ax.c2p(r["digits"], lg(r["qs_s"])), radius=0.05, color=HEAD) for r in rows])
        xt = VGroup(*[label(str(x), font_size=15, color=GREY_A).next_to(ax.c2p(x, 0), DOWN, buff=0.08)
                      for x in (10, 18, 26, 34)])
        yt = VGroup(*[label(t, font_size=15, color=GREY_A).next_to(ax.c2p(8, y), LEFT, buff=0.08)
                      for y, t in ((1, "1 ms"), (4, "1 s"), (5.78, "1 min"))])
        xl = label(r"digits of $n = pq$", font_size=17, color=GREY_A).next_to(xt, DOWN, buff=0.12)
        keys = VGroup(label(r"Pollard's rho", font_size=18, color=DATA), label(r"our quadratic sieve", font_size=18,
                                                                               color=HEAD)).arrange(
            DOWN, aligned_edge=LEFT, buff=0.1).move_to(ax.c2p(14, 6.2))
        last = rows[-1]
        notes = VGroup(
            flush(r"rho: \ about $\sqrt{p} \approx n^{1/4}$ steps: \\ exponential in the digits", font_size=20,
                  color=DATA),
            flush(r"the sieve: \ $e^{\sqrt{\ln n \ln \ln n}}$: \\ \textbf{sub}-exponential", font_size=20, color=HEAD),
            flush(rf"at {last['digits']} digits: \ rho {last['rho_s']:.0f} s, \\ sieve {last['qs_s']:.0f} s "
                  r"\ (Python)", font_size=20, color=WHITE),
            flush(r"the sieve's lead appears past \\ about 40 digits, \ and grows \\ without limit", font_size=20,
                  color=YES),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.3).next_to(ax, RIGHT, buff=0.6).align_to(ax, UP)
        fit_right(notes)
        with self.voiceover(
            "How does rho scale? We factored products of two equal-sized primes, from ten digits to thirty-four. "
            "<bookmark mark='a'/> Rho needs about the square root of the smaller prime, the fourth root of n, so its "
            "time grows exponentially in the number of digits: a straight line on this logarithmic scale. <bookmark "
            "mark='b'/> The quadratic sieve, which we build next, grows more slowly than any exponential: "
            "sub-exponentially. <bookmark mark='c'/> In our Python, at these small sizes, the two are close: at "
            "thirty-four digits rho took forty-three seconds and the sieve eighty-seven. <bookmark mark='d'/> But the "
            "sieve's curve bends. Past about forty digits it wins, and the gap then grows without limit. For RSA-sized "
            "numbers, only the sieves matter."
        ) as vo:
            self.play(FadeIn(head), Create(ax), FadeIn(xt), FadeIn(yt), FadeIn(xl))
            vo.wait_until("a")
            self.play(Create(rho), FadeIn(dr), FadeIn(keys[0]), FadeIn(notes[0]))
            vo.wait_until("b")
            self.play(Create(qs), FadeIn(dq), FadeIn(keys[1]), FadeIn(notes[1]))
            vo.wait_until("c")
            self.play(FadeIn(notes[2]))
            vo.wait_until("d")
            self.play(FadeIn(notes[3]))
        self.wait(0.3)
        self.clear_scene()

    def sieve(self):
        f = load("factoring")
        ex = f["qs_example"]
        st = f["qs_stats"]
        fac = r" \cdot ".join(f"{p}^{{{e}}}" if e > 1 else str(p) for p, e in sorted(ex["factors"].items(),
                                                                                    key=lambda kv: int(kv[0])))
        def sieve_axis():
            ax = Line(LEFT * 5, RIGHT * 5, stroke_width=6, color=GREY_B)
            r = Line(LEFT * 3.4 + DOWN * 0.3, LEFT * 3.4 + UP * 0.3, stroke_width=8, color=HEAD)
            g = VGroup(ax, r, label(r"$\sqrt n$", font_size=80, color=HEAD).next_to(r, DOWN, buff=0.25))
            for k in range(9):
                x = -3.0 + 0.75 * k
                g.add(Line([x, 0, 0], [x, 0.35 + 0.23 * k, 0], stroke_width=16, color=YES if k in (1, 4) else GREY_D))
            return g
        with self.voiceover(
            "The sieve rests on an old idea of Fermat's, sharpened by Carl Pomerance in 1981. <bookmark mark='a'/> If "
            "you can find x and y whose squares agree modulo n, but which are not equal or opposite, then n divides "
            "x minus y times x plus y, and a gcd splits it. <bookmark mark='b'/> To build such squares, take x just "
            "above the square root of n, so that x squared minus n is fairly small, and keep only the x for which it "
            "is smooth: a product of small primes. <bookmark mark='c'/> Here is one from our run: a twelve-digit value "
            "that factors entirely into primes below thirteen hundred. <bookmark mark='d'/> Finding them is a sieve, "
            "like Eratosthenes': for each small prime, mark the positions it divides, rather than testing each value. "
            "<bookmark mark='e'/> Write each smooth value's exponents mod two as a vector. A set of vectors summing to "
            "zero, which Gaussian elimination over the two-element field finds, multiplies to a perfect square on both "
            "sides. <bookmark mark='f'/> For our twenty-digit number: a hundred and sixteen small primes, a hundred and "
            "twenty-seven relations, a combination of forty-six of them, and the factor."
        ) as vo:
            B.storyboard(self, vo, "abcdef", [
                B.Panel(B.row(pix.math(r"x^2 - y^2", DATA, 130), label("=", font_size=110), pix.math(r"(x - y)(x + y)", HEAD, 130), buff=0.4), r"Fermat's idea, sharpened in 1981", HEAD),
                B.Panel(B.row(pix.math(r"x^2 \equiv y^2", DATA, 120), B.arrow(), pix.math(r"\gcd(x - y,\, n)", YES, 120), buff=0.6), r"two equal squares split $n$", WHITE),
                B.Panel(sieve_axis(), r"just above $\sqrt n$, $x^2 - n$ is small", DATA),
                B.Panel(pix.over(pix.math(f"x^2 - n = {ex['value']:,}".replace(",", "{,}"), WHITE, 90), pix.math("= " + fac, HEAD, 90), buff=0.6), r"smooth: nothing but small primes", HEAD),
                B.Panel(pix.over(*[pix.cells([p if k % p == 0 else "" for k in range(1, 15)], colors=[c if k % p == 0 else GREY_D for k in range(1, 15)], side=0.72, size=34) for p, c in ((2, DATA), (3, YES), (5, HEAD))], buff=0.18), r"mark the multiples of each prime", GREY_A),
                B.Panel(B.row(pix.over(pix.bits("10110"), pix.bits("01101"), pix.bits("11011"), buff=0.25), B.arrow(), pix.bits("00000", size=80), buff=0.8), r"rows that cancel mod 2 multiply to a square", LAM),
                B.Panel(B.row(*[B.named(B.say_(str(v), c, 130), t, GREY_A, 48) for v, t, c in ((st['base'], r"small primes", DATA), (st['relations'], r"relations", LAM), (st['dependency'], r"combined", YES))], buff=1.3), r"and our twenty-digit $n$ falls apart", YES),
            ])
        self.clear_scene()

    def records(self):
        head = label(r"How big a key?", font_size=34).to_edge(UP, buff=0.3)
        recs = [(1991, 100, r"RSA-100"), (1999, 155, r"RSA-155 \ (512 bits)"), (2009, 232, r"RSA-768"),
                (2020, 250, r"RSA-250 \ (829 bits)")]
        ax = Axes(x_range=[1985, 2030, 5], y_range=[0, 650, 100], x_length=6.4, y_length=3.6,
                  axis_config={"color": GREY_D, "include_numbers": False}).next_to(head, DOWN, buff=0.6).to_edge(
            LEFT, buff=1.0)
        dots = VGroup(*[Dot(ax.c2p(y, d), radius=0.07, color=HEAD) for y, d, _ in recs])
        labs = VGroup(*[label(t, font_size=16, color=HEAD).next_to(ax.c2p(y, d), UP + LEFT * 0.3, buff=0.1)
                        for y, d, t in recs])
        rsa2048 = DashedLine(ax.c2p(1985, 617), ax.c2p(2030, 617), color=NO, stroke_width=2)
        rl = label(r"RSA-2048: \ 617 digits", font_size=17, color=NO).next_to(rsa2048, DOWN, buff=0.08).align_to(
            ax, RIGHT)
        xt = VGroup(*[label(str(x), font_size=15, color=GREY_A).next_to(ax.c2p(x, 0), DOWN, buff=0.08)
                      for x in (1990, 2000, 2010, 2020)])
        yl = label(r"digits factored", font_size=17, color=GREY_A).next_to(ax, UP, buff=0.1).align_to(ax, LEFT)
        notes = VGroup(
            flush(r"the \textbf{number field sieve} \ (1990s): \\ $\exp\bigl(1.92 (\ln n)^{1/3} "
                  r"(\ln\ln n)^{2/3}\bigr)$", font_size=20, color=WHITE),
            flush(r"RSA-250: \ about 2{,}700 \\ core-years \ (2020)", font_size=20, color=HEAD),
            flush(r"2048-bit RSA: \ far out of reach; \\ about 112 bits of security", font_size=20, color=YES),
            flush(r"keys must grow fast: \ 3072 bits \\ for 128-bit security, \ 15360 for 256", font_size=20,
                  color=NO),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.3).next_to(ax, RIGHT, buff=0.6).align_to(ax, UP)
        fit_right(notes)
        with self.voiceover(
            "The fastest known method is the number field sieve, from the early nineteen-nineties, which takes the "
            "same idea into algebraic number fields. <bookmark mark='a'/> Its running time grows like the exponential "
            "of the cube root of the number of digits, roughly. <bookmark mark='b'/> Public records track it: a "
            "hundred digits in 1991; RSA-155, a five-hundred-and-twelve-bit key, in 1999; RSA-250, eight hundred and "
            "twenty-nine bits, in 2020, at a cost of about two thousand seven hundred core-years. <bookmark mark='c'/> "
            "A two-thousand-and-forty-eight-bit key, six hundred and seventeen digits, is far beyond this line, and is "
            "rated at about a hundred and twelve bits of security. <bookmark mark='d'/> But the curve is "
            "sub-exponential, so key sizes must grow quickly for more security: three thousand and seventy-two bits for "
            "a hundred and twenty-eight, fifteen thousand for two hundred and fifty-six. Elliptic curves, chapter "
            "nine, do much better."
        ) as vo:
            self.play(FadeIn(head), Create(ax), FadeIn(xt), FadeIn(yl), FadeIn(notes[0]))
            vo.wait_until("b")
            self.play(LaggedStart(*[AnimationGroup(FadeIn(d_), FadeIn(l_)) for d_, l_ in zip(dots, labs)],
                                  lag_ratio=0.4), FadeIn(notes[1]), run_time=2.5)
            vo.wait_until("c")
            self.play(Create(rsa2048), FadeIn(rl), FadeIn(notes[2]))
            vo.wait_until("d")
            self.play(FadeIn(notes[3]))
        self.wait(0.3)
        self.clear_scene()
