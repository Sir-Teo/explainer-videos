from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs25.common import (CTRL, DATA, HEAD, LAM, NO, PART, YES, grid_table, load, mono, words)


class Hilbert(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.pell()
        self.dprm()
        self.primes()

    def way_in(self):
        with self.voiceover(
            "An old puzzle has soldiers standing in equal square blocks. One general joins them, and together "
            "they form one big square. <bookmark mark='a'/> With two blocks it's easy. Four and four, plus one, "
            "is nine. <bookmark mark='b'/> With three blocks it's easier still. <bookmark mark='c'/> Now make it "
            "sixty-one blocks. You try for hours, and nothing fits. Do you keep going, or is there no answer?"
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(B.row(VGroup(*[Circle(radius=0.15, stroke_width=0).set_fill('#5AC8FA', 1) for _ in range(9)]).arrange_in_grid(3, 3, buff=0.1), VGroup(*[Circle(radius=0.15, stroke_width=0).set_fill('#5AC8FA', 1) for _ in range(9)]).arrange_in_grid(3, 3, buff=0.1), B.say_('+ 1', '#FFD166', 110), B.arrow(), B.say_('?', '#FFD166', 150), buff=0.5), r"squares, and one general"),
                B.Panel(B.row(VGroup(*[Circle(radius=0.15, stroke_width=0).set_fill('#5AC8FA', 1) for _ in range(4)]).arrange_in_grid(2, 2, buff=0.1), VGroup(*[Circle(radius=0.15, stroke_width=0).set_fill('#5AC8FA', 1) for _ in range(4)]).arrange_in_grid(2, 2, buff=0.1), B.say_('+ 1 =', '#FFD166', 100), VGroup(*[Circle(radius=0.15, stroke_width=0).set_fill('#4CD98A', 1) for _ in range(9)]).arrange_in_grid(3, 3, buff=0.1), buff=0.5), r"4 + 4 + 1 = 9"),
                B.Panel(B.row(VGroup(*[Circle(radius=0.15, stroke_width=0).set_fill('#5AC8FA', 1) for _ in range(1)]).arrange_in_grid(1, 1, buff=0.1), VGroup(*[Circle(radius=0.15, stroke_width=0).set_fill('#5AC8FA', 1) for _ in range(1)]).arrange_in_grid(1, 1, buff=0.1), VGroup(*[Circle(radius=0.15, stroke_width=0).set_fill('#5AC8FA', 1) for _ in range(1)]).arrange_in_grid(1, 1, buff=0.1), B.say_('+ 1 =', '#FFD166', 100), VGroup(*[Circle(radius=0.15, stroke_width=0).set_fill('#4CD98A', 1) for _ in range(4)]).arrange_in_grid(2, 2, buff=0.1), buff=0.5), r"1 + 1 + 1 + 1 = 4"),
                B.Panel(B.row(B.say_(r'61 $\times$', '#FF7A7A', 130), VGroup(*[Circle(radius=0.15, stroke_width=0).set_fill('#5AC8FA', 1) for _ in range(9)]).arrange_in_grid(3, 3, buff=0.1), B.say_('+ 1 = ?', '#FFD166', 120), buff=0.5), r"keep trying, or give up?"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(7, r"Hilbert's tenth problem", r"Can you decide whether an equation has whole-number "
                            r"solutions?", lit=(1900, 1970), extra=((1900, r"Hilbert"), (1970, r"Matiyasevich")), part=PART, said="Chapter seven. Hilbert's tenth problem.")

    def pell(self):
        self.ask(r"$x^2 - 61 y^2 = 1$. \\ The smallest positive solution has $x$ about...", [r"under 100",
                 r"about 1.8 billion"], 1,
                 say="x squared minus sixty-one y squared equals one. How big is the smallest solution?",
                 reveal="x is about one point eight billion. Witnesses can be astronomically far away.")
        h = load("hilbert")
        head = label(r"Searching is not deciding", font_size=34).to_edge(UP, buff=0.35)
        rows = [[str(r["D"]), r["x"] if len(r["x"]) < 22 else r["x"][:20] + "...", str(r["digits"])]
                for r in h["rows"]]
        tab = grid_table([r"$D$", 'least $x$ ($y>0$), $x^2-Dy^2=1$', r"digits"], rows, widths=[1.2, 6.2, 1.4],
                         row_h=0.38, font_size=19, mono_cols=(1,), colors=[[WHITE, HEAD, GREY_A]] * len(rows))
        tab.next_to(head, DOWN, buff=0.4).set_x(0)
        b = {r["D"]: r for r in h["brute"]}
        notes = VGroup(
            label(rf"brute force over $y$: \ $D = 13$ in {b[13]['tried']} tries, \ $D = 29$ in {words(b[29]['tried'])}; "
                  rf"\ $D = 61$: \ {words(b[61]['tried'])} tries, \ nothing", font_size=21, color=NO),
            label('positive nonsquare $D$, $y>0$: a solution exists; all convergents and nine timing runs retained', font_size=21, color=YES),
            label('a bounded unsuccessful search excludes its searched range; a general no-solution claim needs proof', font_size=21,
                  color=WHITE),
        ).arrange(DOWN, buff=0.22).next_to(tab, DOWN, buff=0.35)
        with self.voiceover(
            
            
            "In 1900 David Hilbert asked for such a method, for every equation in whole numbers. Here's why it's "
            "hard. <bookmark mark='a'/> These are the smallest answers to the soldiers' puzzle, for different "
            "numbers of blocks. For nine hundred and ninety-one, x has thirty digits. <bookmark mark='b'/> Trying "
            "numbers one by one, thirteen takes a hundred and eighty tries. Twenty-nine takes one thousand, eight "
            "hundred and twenty. And for sixty-one, a million tries find nothing. <bookmark mark='c'/> For this "
            "puzzle there's a cleverer way, and there's always an answer unless the number is itself a square. "
            "<bookmark mark='d'/> But for equations in general, an empty search proves nothing. The answer may be "
            "one step further on."
        ) as vo:
            self.play(FadeIn(head))
            vo.wait_until("a")
            self.play(FadeIn(VGroup(*tab.cells[0])), FadeIn(tab.rule),
                      LaggedStart(*[FadeIn(VGroup(*r)) for r in tab.cells[1:]], lag_ratio=0.15))
            for mk, n_ in zip("bcd", notes):
                vo.wait_until(mk)
                self.play(FadeIn(n_))
        self.wait(0.3)
        self.clear_scene()

    def dprm(self):
        with self.voiceover(
            
            "The answer took seventy years and four people. <bookmark mark='a'/> Say that an equation describes a "
            "set of numbers, if putting a number in gives an equation with a solution exactly when the number "
            "belongs. <bookmark mark='b'/> In 1961 Martin Davis, Hilary Putnam and Julia Robinson came within one "
            "step. If some equation could describe powers, then equations could describe everything a machine can "
            "recognize. <bookmark mark='c'/> In 1970 Yuri Matiyasevich, aged twenty-two, found one, hidden in the "
            "Fibonacci numbers. <bookmark mark='d'/> So equations can describe whatever programs can confirm. "
            "<bookmark mark='e'/> In particular, there's an equation that has a solution exactly when machine "
            "number n stops on itself. <bookmark mark='f'/> A method for Hilbert's equations would solve the "
            "halting problem. So there isn't one."
        ) as vo:
            B.storyboard(self, vo, "abcdef", [
                B.Panel(B.row(pix.math(r"p(x, y, z) = 0\,?", HEAD, 130), B.pic("hourglass", 2.3), buff=1.0), r"seventy years, four people", HEAD),
                B.Panel(pix.math(r"n \in S \iff \exists\, \vec{x}:\ p(n, \vec{x}) = 0", WHITE, 120), r"Diophantine: members make a polynomial vanish", WHITE),
                B.Panel(B.row(*[D.person(1.9, DATA) for _ in range(3)], pix.math(r"y = 2^x\,?", HEAD, 130), buff=0.5), r"1961: Davis, Putnam, Robinson: true, if powers are", DATA),
                B.Panel(B.row(pix.cells(("1", "1", "2", "3", "5", "8", "13"), color=HEAD, side=0.95, size=48), B.arrow(), pix.math(r"2^x", YES, 150), buff=0.6), r"1970: Matiyasevich, with Fibonacci numbers", HEAD),
                B.Panel(B.row(pix.box(r"recognizable", YES, 60), pix.math("=", WHITE, 130), pix.box(r"Diophantine", YES, 60), buff=0.6), r"the two kinds of set are one", YES),
                B.Panel(B.row(pix.math(r"p_K(n, \vec{x}) = 0", DATA, 110), pix.math(r"\iff", WHITE, 100), label(r"$n$ halts on itself", font_size=70, color=HEAD), buff=0.5), r"a polynomial that knows about halting", WHITE),
                B.Panel(B.row(pix.math(r"p(\vec{x}) = 0\,?", GREY_B, 130), pix.cross(1.3), buff=0.9), r"so Hilbert's process cannot exist", NO),
            ])
        self.clear_scene()

    def primes(self):
        with self.voiceover(
            
            "So there has to be an equation for the primes. Somebody wrote it down. <bookmark mark='a'/> Jones, "
            "Sato, Wada and Wiens found a formula with twenty-six letters in it. <bookmark mark='b'/> Put whole "
            "numbers, zero or more, in for all the letters. Whenever the result is positive, it's a prime, and "
            "every prime turns up. <bookmark mark='c'/> Here's the secret. It's k plus two, times one minus "
            "fourteen squares. It can only be positive if all fourteen squares are zero, and those fourteen "
            "conditions together say that k plus two is prime. <bookmark mark='d'/> Don't try to find primes with "
            "it. It only says what prime means."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(pix.cells(("2", "3", "5", "7", "11", "13", "17"), color=YES, side=1.3, size=64), r"a polynomial whose positive values are the primes", HEAD),
                B.Panel(B.row(B.named(B.say_("26", HEAD, 170), r"variables", GREY_A, 54), B.named(B.say_("25", HEAD, 170), r"degree", GREY_A, 54), buff=1.8), r"Jones, Sato, Wada and Wiens, 1976", WHITE),
                B.Panel(B.row(B.named(pix.math(r"> 0", YES, 150), r"always a prime", YES, 54), B.named(pix.math(r"\le 0", GREY_B, 150), r"says nothing", GREY_B, 54), buff=1.6), r"and every prime appears", YES),
                B.Panel(pix.math(r"(k+2)\left(1 - \sum_{i=1}^{14} E_i^2\right)", DATA, 140), r"positive only if all fourteen squares vanish", DATA),
                B.Panel(B.row(B.pic("hourglass", 2.2), pix.math(r"\neq", NO, 130), B.pic("key", 2.2), buff=0.8), r"a way to \emph{say} prime, not to find one", GREY_A),
            ])
        self.clear_scene()
