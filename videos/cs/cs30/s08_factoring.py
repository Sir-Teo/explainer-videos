from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

import math

from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs30.common import (BG, CTRL, DATA, HEAD, LAM, NO, PART, YES, fit_right, load, mono)


class Factoring(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.rho()
        self.race()
        self.sieve()
        self.records()

    def way_in(self):
        with self.voiceover(
            "Two numbers multiplied together make eight thousand and fifty-one. Which two? Go on, take your time. "
            "<bookmark mark='a'/> You could be at it for a while. <bookmark mark='b'/> Now I'll tell you: "
            "eighty-three and ninety-seven. You can check that on the back of an envelope. <bookmark mark='c'/> "
            "Going one way is a minute's work, and going back is a hunt. And with numbers of six hundred digits? "
            "A lot of money rides on how hard that hunt is."
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(B.say_(r"$? \times {?} = 8051$","#FFD166",140), r"which two numbers?"),
                B.Panel(picture("person + hourglass"), r"this may take a while"),
                B.Panel(B.say_(r"$83 \times 97 = 8051$","#4ADE80",140), r"easy to check"),
                B.Panel(picture("magnifier + note_bill"), r"money rides on this hunt"),
            ])
        self.clear_scene()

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
            
            "Here's a lovely way to hunt, from John Pollard in 1975. <bookmark mark='a'/> Pick a number. Square "
            "it, add one, and wrap it round the clock. Do that over and over. It looks random. <bookmark "
            "mark='b'/> Somewhere in there hides the prime we want, one thousand and nine. Imagine watching the "
            "same numbers on a clock of that size. There are only so many hours on it, so, like birthdays, they "
            "soon repeat. <bookmark mark='c'/> Here they run along for seven steps and then go round a loop of "
            "fourteen. Draw it, and it looks like the Greek letter rho. <bookmark mark='d'/> We can't see that "
            "small clock. But when two numbers land on the same hour, their difference is a multiple of the "
            "prime. Euclid can pull that out. <bookmark mark='e'/> And there it is: one thousand and nine. "
            "<bookmark mark='f'/> You don't even have to write the numbers down. Send a tortoise and a hare round "
            "the loop, and wait until they meet."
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
            
            "How far does that get you? We tried numbers from ten digits to thirty-four. <bookmark mark='a'/> For "
            "every few digits more, rho takes several times as long. On this kind of chart that's a straight line "
            "going up. <bookmark mark='b'/> The other method, called the quadratic sieve, comes next. Its line "
            "bends over. <bookmark mark='c'/> At these sizes they're close. At thirty-four digits rho took "
            "forty-three seconds, and our sieve took eighty-seven. <bookmark mark='d'/> Past about forty digits "
            "the sieve wins, and after that it's never close again. For real keys, nothing but sieves will do."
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
            
            "The sieve starts from an old idea of Fermat's, which Carl Pomerance sharpened in 1981. <bookmark "
            "mark='a'/> Find two squares that land on the same hour of our clock. Then n divides x minus y times "
            "x plus y, and with some luck each bracket holds one of the primes. Euclid pulls it out. <bookmark "
            "mark='b'/> How do you find such squares? Look just above the square root of n. There x squared minus "
            "n is fairly small. Keep the ones that fall apart into small primes. <bookmark mark='c'/> Here's one "
            "from our run: twelve digits, and all its primes are below thirteen hundred. <bookmark mark='d'/> You "
            "don't test them one by one. You strike out multiples, the way you find primes at school. <bookmark "
            "mark='e'/> Now choose some of them that multiply to a square. For that, every prime has to turn up "
            "an even number of times, so it's a puzzle of noughts and ones. <bookmark mark='f'/> For our "
            "twenty-digit number we used a hundred and sixteen small primes and found a hundred and twenty-seven "
            "good values. Forty-six of them together gave us the factor."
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
            
            "The fastest method we know, the number field sieve, came in the early nineties. <bookmark mark='a'/> "
            "Its line bends even more. <bookmark mark='b'/> You can follow it in the records. In 1991 it was a "
            "hundred digits. In 1999 a key of five hundred and twelve bits fell. In 2020 it was eight hundred and "
            "twenty-nine bits, and that took as much work as one processor core does in two thousand seven "
            "hundred years. <bookmark mark='c'/> The keys on the web have at least two thousand and forty-eight "
            "bits, and that's far beyond this line. <bookmark mark='d'/> But because the line bends, each bit of "
            "extra safety costs you more and more. For the strongest level you'd need fifteen thousand bits. "
            "Curves do it with far fewer."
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
