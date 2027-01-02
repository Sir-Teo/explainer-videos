from __future__ import annotations

from explainer import storyboard as B
from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs20.common import (CTRL, DATA, HEAD, LAM, NO, PART, YES, draw_graph, grid_table, load, mono, words)


class Identity(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.lemma()
        self.claim()
        self.fingerprint()

    def way_in(self):
        with self.voiceover(
            "Two taxi firms have complicated rules for the price of a ride. Are the rules really the same? "
            "<bookmark mark='a'/> You could compare the small print, line by line. <bookmark mark='b'/> Or you "
            "could ring both, and ask what one ride of some odd length would cost. <bookmark mark='c'/> Different "
            "rules can agree by chance. But how often could that happen?"
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(picture("taxi vs taxi"), r"do they charge the same?"),
                B.Panel(picture("two_docs + magnifier"), r"compare the small print"),
                B.Panel(picture("phone > price_tag vs price_tag"), r"or ask for one odd trip"),
                B.Panel(picture("dice > ?"), r"how often could chance fool you?"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(3, r"Is this polynomial zero?", r"How do you test an identity you can't expand?", lit=(1979, 1980), extra=((1979, r"Lov\'asz's matchings"), (1980, r"Schwartz--Zippel")), part=PART, said='Chapter three. Is this polynomial zero?')

    def lemma(self):
        head = label(r"The Schwartz--Zippel lemma", font_size=36).to_edge(UP, buff=0.35)
        stmt = MathTex(r"p\ne0\text{ over a field},\ \deg p=d,\quad r_i\overset{\rm iid}{\sim}\mathrm{Unif}(S)"
                       r"\quad\Longrightarrow\quad \Pr[\,p(r_1, \dots, r_n) = 0\,] \le \frac{d}{|S|}",
                       font_size=34, color=YES)
        stmt.next_to(head, DOWN, buff=0.5)
        ax = Axes(x_range=[-3, 3, 1], y_range=[-3, 3, 1], x_length=4.4, y_length=2.6,
                  axis_config={"color": GREY_D, "include_ticks": False}).to_edge(LEFT, buff=0.7).shift(DOWN * 1.3)
        curve = ax.plot(lambda x: 0.25 * (x + 2.2) * (x - 0.4) * (x - 2.0), x_range=[-2.9, 2.9], color=DATA)
        roots = VGroup(*[Dot(ax.c2p(r, 0), color=NO, radius=0.07) for r in (-2.2, 0.4, 2.0)])
        one = label(r"one variable: \ a nonzero polynomial of degree $d$ \\ has at most $d$ roots", font_size=20,
                    color=GREY_A).next_to(ax, UP, buff=0.2)
        induct = VGroup(
            label(r"$n$ variables, \ by induction:", font_size=22, color=WHITE),
            MathTex(r"p = \sum_{i=0}^{k} x_1^{\,i}\; q_i(x_2, \dots, x_n), \quad q_k \ne 0", font_size=30,
                    color=LAM),
            label(r"$q_k(r_2, \dots) = 0$: \ probability $\le (d - k)/|S|$", font_size=20, color=GREY_A),
            label(r"otherwise $p$ is a nonzero polynomial in $x_1$ of degree $k$: \ $\le k/|S|$", font_size=20,
                  color=GREY_A),
            label(r"total: \ $\le d/|S|$", font_size=22, color=YES),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.22).to_edge(RIGHT, buff=0.5).shift(DOWN * 1.1)
        with self.voiceover(
            (
            
            "The same idea works far beyond tables of numbers. <bookmark mark='a'/> Take any formula built from "
            "adding and multiplying, a polynomial that isn't zero. Put in random numbers from a set S. The chance "
            "of getting zero is at most the degree, divided by the size of S. This is the Schwartz–Zippel lemma, "
            "from around 1980. DeMillo and Lipton found it too. <bookmark mark='b'/> With one unknown, it's what "
            "you learned at school: a polynomial of degree d has at most d roots. <bookmark mark='c'/> With "
            "several, take them one at a time. Look at the highest power of the first unknown, k. Either the part "
            "that multiplies it happens to be zero, which has a chance of at most d minus k over the size of S. "
            "Or you're left with one unknown, and at most k roots. Add the two, and you get d over the size of S."
        )
        ) as vo:
            self.play(FadeIn(head), FadeIn(stmt))
            vo.wait_until("a")
            self.play(Indicate(stmt, color=YES))
            vo.wait_until("b")
            self.play(Create(ax), Create(curve), FadeIn(one))
            self.play(LaggedStart(*[GrowFromCenter(r) for r in roots], lag_ratio=0.3))
            vo.wait_until("c")
            self.play(LaggedStart(*[FadeIn(x, shift=UP * 0.1) for x in induct], lag_ratio=0.5), run_time=6.0)
        self.wait(0.3)
        self.clear_scene()

    def claim(self):
        self.ask(r"Test a claimed polynomial identity at random points. \\ If it's false, the chance it passes once?",
                 [r"about a half", r"at most degree over the size of the set"], 1,
                 say="Test a claimed identity by plugging in random numbers from a large set. If it's false, what's the chance "
                     "it still passes?",
                 reveal="At most its degree over the size of the set: the Schwartz-Zippel lemma.")
        d = load("pit")
        head = label(r"Testing an identity without expanding it", font_size=34).to_edge(UP, buff=0.35)
        claim = MathTex(r"(x - y)(y - z)(z - x)", r"\overset{?}{=}",
                        r"x^2 z - x^2 y + y^2 x - y^2 z + z^2 y", r"+ z^2 x", font_size=34)
        claim[0].set_color(DATA)
        claim[2].set_color(LAM)
        claim[3].set_color(LAM)
        claim.next_to(head, DOWN, buff=0.45)
        rows = [[str(r["S"]), f"{r['agree']:.4f}", f"{min(r['bound'], 1):.4f}"] for r in d["sz"]]
        tab = grid_table([r"$|S|$", r"the sides agreed", r"bound $3/|S|$"], rows, widths=[1.6, 3.0, 2.4],
                         row_h=0.4, font_size=20, mono_cols=(), colors=[[GREY_A, YES, HEAD]] * len(rows))
        tab.next_to(claim, DOWN, buff=0.5).shift(LEFT * 3.0)
        v = d["vandermonde"]
        side = VGroup(
            label(r"20{,}000 random points per row", font_size=20, color=GREY_A),
            label(r"one sign is wrong: \ the difference is $2xz^2$", font_size=20, color=NO),
            label(r"it vanishes when $x = 0$ or $z = 0$", font_size=20, color=GREY_A),
            label(rf"Vandermonde, \ $n = {v['n']}$: \ $\det V = \prod_{{i<j}} (x_j - x_i)$", font_size=20,
                  color=WHITE),
            label(rf"{words(v['terms'])} terms if expanded; \ {v['ok']} of {v['trials']} random points agree",
                  font_size=20, color=YES),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.25).next_to(tab, RIGHT, buff=0.6)
        with self.voiceover(
            (
            
            "Somebody claims that these two formulas are the same. <bookmark mark='a'/> We don't multiply it out. "
            "We put in random numbers and compare, twenty thousand times for each size of S. <bookmark mark='b'/> "
            "The claim is false. One sign is wrong, and the two sides differ by two x z squared. That only "
            "vanishes when x or z is zero, so the rates sit a little under the limit of three over S. Pick from a "
            "thousand values, and one test in five hundred is fooled. Twenty tests in a row are fooled with a "
            "chance below ten to the minus fifty. <bookmark mark='c'/> It works for monsters too. This "
            "determinant would have forty thousand terms written out. Checking it at fifty random points took a "
            "fraction of a millisecond each, and both sides agreed every time."
        )
        ) as vo:
            self.play(FadeIn(head), FadeIn(claim))
            vo.wait_until("a")
            self.play(FadeIn(VGroup(*tab.cells[0])), FadeIn(tab.rule), FadeIn(side[0]))
            self.play(LaggedStart(*[FadeIn(VGroup(*r)) for r in tab.cells[1:]], lag_ratio=0.3), run_time=2.0)
            vo.wait_until("b")
            self.play(Indicate(claim[3], color=NO), FadeIn(side[1]), FadeIn(side[2]))
            vo.wait_until("c")
            self.play(FadeIn(side[3]), FadeIn(side[4]))
        self.wait(0.3)
        self.clear_scene()


    def fingerprint(self):
        d = load("pit")
        head = label(r"Fingerprints: \ are two files the same?", font_size=34).to_edge(UP, buff=0.35)
        alice = VGroup(Rectangle(width=2.6, height=1.5, stroke_color=DATA, fill_color=DATA, fill_opacity=0.1),
                       label(r"Alice: \ the novels", font_size=20, color=DATA),
                       label(rf"{d['bytes'] / 1e6:.0f} MB", font_size=18, color=GREY_A))
        alice[1].move_to(alice[0].get_center() + UP * 0.25)
        alice[2].move_to(alice[0].get_center() + DOWN * 0.3)
        bob = alice.copy()
        bob[0].set_stroke(LAM)
        bob[1].become(label(r"Bob: \ his copy", font_size=20, color=LAM).move_to(bob[1]))
        bob[2].become(label(r"one bit flipped", font_size=18, color=NO).move_to(bob[2]))
        VGroup(alice, bob).arrange(RIGHT, buff=5.0).shift(UP * 1.1)
        msg = VGroup(label(r"$p$, \ and $a \bmod p$", font_size=22, color=HEAD),
                     label(r"16 bytes", font_size=18, color=GREY_A)).arrange(DOWN, buff=0.1).move_to(UP * 1.4)
        arrow = Arrow(alice.get_right(), bob.get_left(), color=HEAD, buff=0.2).shift(UP * 0.0)
        res = VGroup(
            label(rf"$p$: \ fixed 61-bit prime, \ {d['fp_prime']:,}".replace(",", "{,}"), font_size=20,
                  color=GREY_A),
            label(rf"$a \bmod p = {d['fp_a']}$ \quad against \quad $b \bmod p = {d['fp_b']}$", font_size=20,
                  color=YES),
            label(rf"computing it: \ {d['fp_seconds']:.2f} s", font_size=20, color=GREY_A),
        ).arrange(DOWN, buff=0.2).move_to(DOWN * 0.5)
        why = VGroup(
            label(r"injective encoding: \ prepend byte 1; \ a collision needs $p\mid(a-b)$", font_size=20,
                  color=WHITE),
            MathTex(r"\Pr[\text{collision}]\le"
                    r"\frac{\lfloor L/60\rfloor}{\pi(2^{61})-\pi(2^{60})},\quad L=8\,\max(|A|,|B|)+1",
                    font_size=30, color=YES),
            label(rf"prime-count asymptotic estimate: \ {d['fp_false_estimate']:.2g}; \ not a certified finite bound",
                  font_size=19, color=HEAD),
        ).arrange(DOWN, buff=0.2).to_edge(DOWN, buff=0.4)
        with self.voiceover(
            (
            
            "One more use. <bookmark mark='a'/> Alice and Bob each have a copy of the thirty novels. Are they the "
            "same? They don't want to send the whole text to find out. <bookmark mark='b'/> So read the text as "
            "one gigantic number. Alice divides it by a large prime, and sends Bob the prime and the remainder: "
            "sixteen bytes. Bob does the same with his copy. We add a one in front, so that different texts "
            "always give different numbers. <bookmark mark='c'/> Here Bob's copy has a single bit flipped, and "
            "the remainders don't match. Each was worked out in two ways. <bookmark mark='d'/> Two different "
            "texts can have the same remainder only if the prime divides their difference. Very few primes do. So "
            "if the prime is picked at random, that's extremely unlikely. The figure on the screen is an "
            "estimate, and not a proven limit. The same idea comes back in the next part, to search text."
        )
        ) as vo:
            self.play(FadeIn(head), FadeIn(alice), FadeIn(bob))
            vo.wait_until("a")
            self.play(Indicate(bob[2], color=NO))
            vo.wait_until("b")
            self.play(GrowArrow(arrow), FadeIn(msg))
            vo.wait_until("c")
            self.play(LaggedStart(*[FadeIn(r) for r in res], lag_ratio=0.3))
            vo.wait_until("d")
            self.play(LaggedStart(*[FadeIn(r) for r in why], lag_ratio=0.5), run_time=4.0)
        self.wait(0.3)
        self.clear_scene()
