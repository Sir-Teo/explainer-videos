from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs19.common import (BG, CODE, COST, CTRL, DATA, FUNC, HEAD, LAM, NO, PART, YES, grid_table, load,
                                   mono, words)


def t(s):
    return f"{s * 1e6:.0f} µs" if s < 1e-3 else (f"{s * 1000:.1f} ms" if s < 1 else f"{s:.2f} s")


class BigMul(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.numbers()
        self.precision()
        self.ntt()
        self.timeline()

    def way_in(self):
        with self.voiceover(
            "You're counting a big jar of coins. You could swap ten small ones for a large one every time you "
            "reach ten. <bookmark mark='a'/> Or you could make your piles first, let them grow as tall as they "
            "like, and do all the swapping at the end. <bookmark mark='b'/> Large numbers can be multiplied that "
            "way too. <bookmark mark='c'/> But if one pile is off by a single coin, the answer is wrong. How do "
            "you know it isn't?"
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(picture("coin*10 > coin"), r"swap ten for one as you go"),
                B.Panel(picture("coins_up"), r"or pile first, and swap later"),
                B.Panel(B.row(B.say_(r'4', '#5AC8FA', 100), B.say_(r'13', '#FFD166', 100), B.say_(r'22', '#FFD166', 100), B.say_(r'15', '#FFD166', 100), B.arrow(), B.say_(r'17{,}334', '#4CD98A', 100), buff=0.5), r"piles first, then carry"),
                B.Panel(picture("magnifier + coin > ?"), r"is one pile off by one?"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(7, r"What the FFT multiplies", r"How do you multiply numbers a million digits long?", lit=(1971,), extra=((1971, r"Sch\"onhage and Strassen"),
                                                (2019, r"Harvey and van der Hoeven")), part=PART, said="Chapter seven. What the FFT multiplies.")

    def numbers(self):
        d = load("fft")
        p, q, r = d["poly"]
        with self.voiceover(
            
            "A number is a polynomial in disguise. <bookmark mark='a'/> Three hundred and twenty-one is one, plus "
            "two tens, plus three hundreds. <bookmark mark='b'/> Multiply it by four plus five x, which stands "
            "for fifty-four, and you get four, thirteen, twenty-two and fifteen. <bookmark mark='c'/> Now carry: "
            "seventeen thousand three hundred and thirty-four. That's three hundred and twenty-one times "
            "fifty-four. <bookmark mark='d'/> For large numbers we put four digits in each pile, and use the fast "
            "transform. The time covers everything, the carrying too, and every answer is checked against an "
            "exact one."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.row(pix.math("321", DATA, 150), pix.math("=", WHITE, 110), pix.math(r"P(10)", HEAD, 150), buff=0.6), r"a number is a polynomial at $x = 10$", HEAD),
                B.Panel(B.row(pix.math("321", DATA, 130), B.arrow(), pix.cells(("1", "2", "3"), color=DATA, names=("$1$", "$x$", "$x^2$"), side=1.3, size=70), buff=0.8), r"its digits are the coefficients", GREY_A),
                B.Panel(pix.cells([str(v) for v in r], color=YES, names=("$1$", "$x$", "$x^2$", "$x^3$"), side=1.6, size=76), r"times $4 + 5x$: multiply the polynomials", YES),
                B.Panel(B.row(pix.cells([str(v) for v in r], color=GREY_B, side=1.0, size=52), B.arrow(), pix.math(r"17{,}334", HEAD, 140), buff=0.7), r"then carry", HEAD),
                B.Panel(B.row(*[x for t, c in ((r"digits", DATA), (r"FFT", LAM), (r"multiply", YES), (r"back", LAM), (r"carry", HEAD)) for x in (pix.box(t, c, 46), B.arrow(0.6))][:-1], buff=0.15), r"in practice: four digits at a time, and checked", GREY_A),
            ])
        self.clear_scene()

    def precision(self):
        self.ask(r"Multiply huge integers with a floating-point FFT. \\ Can rounding give a wrong digit?", [r"never",
                 r"yes, if the precision runs out"], 1,
                 say="Multiply enormous numbers with a floating-point FFT. Can rounding produce a wrong digit?",
                 reveal="Yes, once the numbers are big enough. The number-theoretic transform does the same work exactly.")
        c=load("fftcore")
        head=label("Certify every convolution coefficient",font_size=34).to_edge(UP,buff=.3)
        rows=[[f"{r['digits']:,}",t(r['fft_core_s']),f"{r['certificate']['coefficients']:,}",f"{r['max_residual']:.5f}"] for r in c['rows']]
        tab=grid_table(["decimal-digit equivalent","NumPy core + round","coefficients certified","nearest-integer distance"],rows,
                       widths=[3.0,2.8,3.0,3.6],row_h=.48,font_size=20,
                       colors=[[WHITE,YES,DATA,HEAD]]*len(rows)).next_to(head,DOWN,buff=.4)
        diagnostic=label("a small rounding distance alone does not prove the correct integer",font_size=21,color=HEAD).next_to(tab,DOWN,buff=.28)
        names=["rounded candidate","exact residues mod two primes","equal integer coefficients"]
        boxes=VGroup(*[VGroup(RoundedRectangle(width=3.7,height=.76,corner_radius=.10,color=color,stroke_width=1.5,fill_color=BG,fill_opacity=1),
                             label(name,font_size=19,color=color)).move_to([(i-1)*4.15,-.95,0])
                       for i,(name,color) in enumerate(zip(names,[HEAD,LAM,YES]))])
        for box in boxes:
            if box[1].width>3.35:box[1].scale_to_fit_width(3.35)
            box[1].move_to(box[0])
        arrows=VGroup(*[Arrow(boxes[i][0].get_right(),boxes[i+1][0].get_left(),buff=.08,color=GREY_B) for i in range(2)])
        proof=VGroup(boxes,arrows)
        uniqueness=VGroup(
            MathTex(r"0\le c_k,\widehat c_k\le \mathcal B<p_1p_2,\quad \widehat c_k\equiv c_k\pmod{p_1,p_2}\ \Longrightarrow\ \widehat c_k=c_k",font_size=27,color=YES),
            MathTex(r"p_1=998244353,\quad p_2=469762049,\quad \mathcal B=\min(|A|,|B|)\max A\max B",font_size=23,color=LAM),
            label("all coefficients and zero padding checked; reference and validation outside timer",font_size=20,color=GREY_A),
        ).arrange(DOWN,buff=.18).to_edge(DOWN,buff=.3)
        pts=[diagnostic,proof,uniqueness]
        with self.voiceover(
            
            "But the transform rounds. Can we trust the answer? <bookmark mark='a'/> The yellow column shows how "
            "far the results were from a whole number. That's comforting, but a pile could still be off by "
            "exactly one. <bookmark mark='b'/> So a second program works out every pile again, in exact whole "
            "numbers, and keeps the remainders after dividing by two large primes. <bookmark mark='c'/> The two "
            "primes multiplied together are larger than any pile could be. So if both remainders match, the pile "
            "is right, and there's no room for doubt. That proves these answers, and no others. For longer "
            "numbers you'd have to check again."
        ) as vo:
            self.play(FadeIn(head), FadeIn(tab))
            for mk, p in zip("abc", pts):
                vo.wait_until(mk)
                self.play(FadeIn(p))
        self.wait(0.3)
        self.clear_scene()

    def ntt(self):
        head = label(r"An exact FFT: \ the number-theoretic transform", font_size=34).to_edge(UP, buff=0.3)
        pts = VGroup(
            MathTex(r"p = 998244353 = 119 \cdot 2^{23} + 1", font_size=34, color=YES),
            label(r"in arithmetic modulo $p$, \ $3^{119 \cdot 2^{23 - k}}$ is a primitive $2^k$-th root of unity",
                  font_size=22, color=GREY_A),
            label(r"the same butterflies, \ with whole numbers mod $p$: \ no rounding at all", font_size=22,
                  color=HEAD),
            label(r"Python's \texttt{decimal} module \ (libmpdec) \ multiplies huge numbers this way:", font_size=22,
                  color=LAM),
        ).arrange(DOWN, buff=0.3).next_to(head, DOWN, buff=0.55)
        d = load("pi")
        rows = [[f"{r['digits']:,}", t(r["python_int_s"]), t(r["decimal_s"])] for r in d["rows"]]
        tab = grid_table([r"digits", r"Python \texttt{int} \ (Karatsuba)", r"\texttt{decimal} \ (NTT)"], rows,
                         widths=[2.4, 3.6, 3.6], row_h=0.42, font_size=20,
                         colors=[[WHITE, DATA, LAM]] * len(rows)).next_to(pts, DOWN, buff=0.35)
        with self.voiceover(
            
            "You can also avoid rounding altogether. <bookmark mark='a'/> The transform only needs numbers that "
            "come back to one after enough steps. Some primes have them, if you count in circles and keep only "
            "the remainder. <bookmark mark='b'/> For this prime, powers of three do the job. <bookmark mark='c'/> "
            "Now every butterfly is exact. You still have to know how large a pile can get, or the remainder "
            "could hide something. <bookmark mark='d'/> Python's decimal library uses this for large numbers. "
            "Here it is next to ordinary Python integers, on the same numbers. Read off the table where it pulls "
            "ahead."
        ) as vo:
            self.play(FadeIn(head))
            for mk, p in zip("abcd", pts):
                vo.wait_until(mk)
                self.play(FadeIn(p))
            self.play(FadeIn(tab))
        self.wait(0.3)
        self.clear_scene()

    def timeline(self):
        d = load("pi")
        head = label(r"How fast can we multiply?", font_size=34).to_edge(UP, buff=0.3)
        rows = [
            [r"antiquity", r"school method", r"$n^2$"],
            [r"1960", r"Karatsuba", r"$n^{1.585}$"],
            [r"1963--66", r"Toom--Cook", r"$n^{1 + \varepsilon}$"],
            [r"1971", r"Sch\"onhage and Strassen, \ FFT over rings", r"$n \log n \log\log n$"],
            [r"2007", r"F\"urer", r"$n \log n \, 2^{O(\log^* n)}$"],
            [r"2019", r"Harvey and van der Hoeven", r"$n \log n$"],
        ]
        tab = grid_table([r"year", r"method", r"time"], rows, widths=[2.0, 6.0, 3.6], row_h=0.5, font_size=21,
                         mono_cols=(), colors=[[GREY_B, GREY_A, NO]] + [[GREY_B, GREY_A, GREY_A]] * 4 +
                         [[YES, YES, YES]]).next_to(head, DOWN, buff=0.5)
        pts = VGroup(
            label('2019 theorem: $O(n\\log n)$ bit-complexity upper bound; no matching general lower bound claimed', font_size=21, color=HEAD),
            label(rf"certified $\lfloor\pi 10^D\rfloor$, $D=10^6$: {d['seconds']:.0f} s; this run, not a record claim", font_size=21, color=LAM),
        ).arrange(DOWN, buff=0.22).to_edge(DOWN, buff=0.5)
        with self.voiceover(
            
            "So how fast can it get? <bookmark mark='a'/> Karatsuba and Toom beat the school method. In 1971, "
            "Schönhage and Strassen brought it down to n log n, times a tiny extra factor. Martin Fürer later "
            "made that factor smaller. <bookmark mark='b'/> In 2019, David Harvey and Joris van der Hoeven "
            "removed it altogether: n log n. It's a theorem, and says nothing about how fast our program runs. "
            "<bookmark mark='c'/> The million digits of pi at the start used exact whole numbers all the way, "
            "with a proven bound on the error at the end."
        ) as vo:
            self.play(FadeIn(head))
            vo.wait_until("a")
            self.play(FadeIn(tab))
            vo.wait_until("b")
            self.play(FadeIn(pts[0]))
            vo.wait_until("c")
            self.play(FadeIn(pts[1]))
        self.wait(0.3)
        self.clear_scene()
