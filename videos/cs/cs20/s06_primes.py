from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs20.common import (CTRL, DATA, HEAD, LAM, NO, PART, YES, grid_table, load, mono)


class Primes(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.fermat()
        self.carmichael()
        self.miller_rabin()

    def way_in(self):
        with self.voiceover(
            "A guard has to tell honest travellers from liars. <bookmark mark='a'/> There's a question that "
            "honest people always get right. Most liars get it wrong, but not all of them. <bookmark mark='b'/> "
            "So one wrong answer settles it. A right answer leaves a doubt. <bookmark mark='c'/> Now ask forty "
            "questions. And let the travellers be numbers, where the honest ones are the primes."
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(picture("barrier + p1 > ?"), r"honest, or a liar?"),
                B.Panel(picture("p1 > speech"), r"liars usually slip"),
                B.Panel(B.row(pix.cross(1.3), B.arrow(), B.say_('caught', '#FF7A7A', 80), buff=0.6), r"one wrong answer settles it"),
                B.Panel(B.row(B.say_(r'561', '#FFD166', 130), B.say_(r'?', '#FFFFFF', 130), B.say_(r'563', '#5AC8FA', 130), B.say_(r'?', '#FFFFFF', 130), buff=0.7), r"now the travellers are numbers"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(5, r"Probable primes and primality tests", r"Is a 300-digit number prime?", lit=(1976, 2002), extra=((1976, r"Miller's test"), (2002, r"PRIMES is in P")), part=PART, said='Chapter five. Probable primes and primality tests.')

    def fermat(self):
        with self.voiceover(
            (
            
            "Secret codes need prime numbers three hundred digits long. Looking for a divisor would take about "
            "ten to the hundred and fifty tries. <bookmark mark='a'/> Fermat found a shortcut. If n is prime, "
            "take any a that n doesn't divide. Raise it to the power n minus one, divide by n, and the remainder "
            "is one. Always. <bookmark mark='b'/> So if the remainder is anything else, n can't be prime. Try two "
            "with ninety-one. The remainder is sixty-four. <bookmark mark='c'/> So ninety-one isn't prime, and we "
            "know it without finding a divisor. <bookmark mark='d'/> But some numbers cover for it. Try three, "
            "and the remainder is one, just as if ninety-one were prime. <bookmark mark='e'/> And it's fast. Keep "
            "squaring, and you need only about one squaring for each bit of n."
        )
        ) as vo:
            B.storyboard(self, vo, "abcde", [
                B.Panel(B.row(pix.mono("29384...70237", CTRL, 66), B.arrow(), pix.math(r"10^{150}", NO, 150), buff=0.6), r"300 digits: trial division is hopeless", HEAD),
                B.Panel(pix.math(r"a^{\,n-1} \equiv 1 \pmod{n}", YES, 150), r"Fermat: true whenever $n$ is prime", YES),
                B.Panel(B.row(pix.math(r"2^{90} \equiv 64 \pmod{91}", NO, 120), pix.cross(1.1), buff=0.7), r"not 1, so 91 is not prime", NO),
                B.Panel(B.row(pix.math("91", DATA, 200), label(r"composite", font_size=76, color=NO), buff=0.9), r"and no factor was ever found", WHITE),
                B.Panel(B.row(pix.math(r"3^{90} \equiv 1 \pmod{91}", HEAD, 120), B.pic("mask", 1.8), buff=0.7), r"but 3 lies", HEAD),
                B.Panel(B.row(*[x for t in ("a", "a^2", "a^4", "a^8") for x in (pix.math(t, LAM, 110), B.arrow())][:-1], label(r"$\cdots$", font_size=90), buff=0.45), r"cheap: one squaring for each bit of $n$", LAM),
            ])
        self.clear_scene()

    def carmichael(self):
        self.ask(r"$561 = 3 \cdot 11 \cdot 17$. \\ Fermat's test, with every base coprime to it, says...",
                 [r"composite", r"probably prime"], 1,
                 say="Five hundred and sixty-one is three times eleven times seventeen. What does Fermat's test say, with every "
                     "base that shares no factor?",
                 reveal="Probably prime, every time. It's a Carmichael number, and Miller and Rabin fixed the test.")
        d = load("primes")
        head = label('Composites that fool every coprime base', font_size=34).to_edge(UP, buff=0.35)
        n = d["n"]
        cells = VGroup()
        for a in range(1, 561):
            import math
            ok = math.gcd(a, n) == 1
            cells.add(Square(side_length=0.155, stroke_width=0, fill_color=NO if ok else GREY_D,
                             fill_opacity=0.85 if ok else 0.6))
        cells.arrange_in_grid(rows=14, cols=40, buff=0.025).next_to(head, DOWN, buff=0.45)
        cap = label(rf"$a = 1, \dots, 560$: \ red passes Fermat's test for $561 = 3 \cdot 11 \cdot 17$ \ "
                    rf"(all {d['fermat_liars']} bases coprime to it)", font_size=20, color=GREY_A
                    ).next_to(cells, DOWN, buff=0.2)
        facts = VGroup(
            label(r"Korselt (1899): \ $n$ is such a number iff it is squarefree and $p - 1 \mid n - 1$ for every "
                  r"prime $p \mid n$", font_size=20, color=WHITE),
            label(r"$560$ is divisible by $2$, \ $10$ and $16$", font_size=20, color=GREY_A),
            label(rf"Carmichael numbers below a million: \ {d['carmichael_count']}; \ infinitely many "
                  r"(Alford, Granville and Pomerance, 1994)", font_size=20, color=HEAD),
        ).arrange(DOWN, buff=0.18).to_edge(DOWN, buff=0.35)
        with self.voiceover(
            (
            f"Worse, some composites fool every coprime base. <bookmark mark='a'/> Here are the bases from one to "
            f'five hundred and sixty for n equals five hundred and sixty-one, which is three times eleven times '
            f'seventeen. Every base that shares no factor with it, all '
            f"{d['fermat_liars']}"
            f" of them, passes Fermat's test. <bookmark mark='b'/> Alwin Korselt explained why in 1899: this happens "
            f'exactly when n is squarefree and p minus one divides n minus one for each of its prime factors p. Five '
            f"hundred and sixty is divisible by two, ten and sixteen. <bookmark mark='c'/> Robert Carmichael found "
            f'the first examples in 1910. There are '
            f"{d['carmichael_count']}"
            f' below a million, and in 1994 Alford, Granville and Pomerance proved there are infinitely many. '
            f"Fermat's test needs repairing."
        )
        ) as vo:
            self.play(FadeIn(head))
            vo.wait_until("a")
            self.play(LaggedStart(*[FadeIn(c) for c in cells], lag_ratio=0.004), run_time=3.0)
            self.play(FadeIn(cap))
            vo.wait_until("b")
            self.play(FadeIn(facts[0]), FadeIn(facts[1]))
            vo.wait_until("c")
            self.play(FadeIn(facts[2]))
        self.wait(0.3)
        self.clear_scene()

    def miller_rabin(self):
        d = load("primes")
        head = label(r"Miller--Rabin: \ listen to the square roots", font_size=34).to_edge(UP, buff=0.35)
        lines = VGroup(
            label(r"modulo a prime, \ $x^2 \equiv 1$ only for $x \equiv \pm 1$ \ (a field has no zero divisors: "
                  r"$(x-1)(x+1) = 0$)", font_size=21, color=WHITE),
            MathTex(r"n - 1 = 2^s d,\ d \text{ odd}: \qquad a^d,\ a^{2d},\ a^{4d},\ \dots,\ a^{2^s d} = a^{n-1}",
                    font_size=32, color=LAM),
            label(r"for a prime, \ the sequence is all $1$s, \ or reaches $-1$ before the first $1$", font_size=21,
                  color=WHITE),
            MathTex(r"561 - 1 = 2^4 \cdot 35: \quad 2^{35} \equiv 263,\ \ 263^2 \equiv 166,\ \ 166^2 \equiv 67,\ \ "
                    r"67^2 \equiv 1", font_size=30, color=CTRL),
            label(r"$67 \not\equiv \pm 1$ squares to 1: \ a square root of 1 that a prime can't have, \ so 561 is "
                  r"composite", font_size=21, color=NO),
            label(rf"Rabin (1980): \ at most $\tfrac14$ of the bases lie; \ for 561, \ {d['strong_liars']} of 560",
                  font_size=22, color=YES),
            label(rf"worst odd composite below 20{{,}}000: \ $n = {d['worst_n']}$, \ exactly $\tfrac14$", font_size=20,
                  color=GREY_A),
        ).arrange(DOWN, buff=0.25).next_to(head, DOWN, buff=0.35)
        with self.voiceover(
            (
            f"Gary Miller in 1976 and Michael Rabin in 1980 found the repair. <bookmark mark='a'/> Modulo a prime, "
            f'the only square roots of one are one and minus one, because x squared minus one factors as x minus one '
            f"times x plus one, and in a field a product is zero only if a factor is. <bookmark mark='b'/> Write n "
            f'minus one as a power of two times an odd number d, and compute a to the d, then keep squaring until we '
            f"reach a to the n minus one. <bookmark mark='c'/> For a prime, the sequence is all ones, or it hits "
            f"minus one somewhere before the first one. <bookmark mark='d'/> Watch five hundred and sixty-one with "
            f'base two: two hundred and sixty-three, one hundred and sixty-six, sixty-seven, then one. <bookmark '
            f"mark='e'/> Sixty-seven squares to one but isn't plus or minus one: a square root of one that no prime "
            f"can have. Fermat was fooled; this test isn't. <bookmark mark='f'/> Rabin proved that for every odd "
            f'composite, at most a quarter of the bases in our stated range, one through n minus one, lie. Five '
            f'hundred and sixty-one has only '
            f"{d['strong_liars']}"
            f". <bookmark mark='g'/> Searching every odd composite below twenty thousand, the worst was nine, with "
            f"exactly a quarter, so the bound can't be improved. Forty random bases give false acceptance of any "
            f'fixed odd composite at most four to the minus forty, about ten to the minus twenty-four.'
        )
        ) as vo:
            self.play(FadeIn(head))
            for mk, ln in zip("abcdefg", lines):
                vo.wait_until(mk)
                self.play(FadeIn(ln, shift=UP * 0.1))
        self.wait(0.3)
        self.clear_scene()
        self.checkpoint(
            [(r"Las Vegas or Monte Carlo: which is always right?", r"Las Vegas"),
             (r"Why does Freivalds' test catch a wrong product?", r"$D r = 0$ for a random $r$ has probability at most $\tfrac12$")],
            narration="Checkpoint. Which kind of randomized algorithm is always right? And why does Freivalds' test catch a "
                      "wrong product?",
            answers_narration="Las Vegas. And if C is wrong, a random vector exposes the difference with probability at least "
                              "a half.")
