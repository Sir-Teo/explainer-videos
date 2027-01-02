from __future__ import annotations

from explainer import storyboard as B
from explainer.boards import picture
from explainer.industry import draw as D
from explainer.cs import pics as pix
from explainer.cs import *  # noqa: F403
from videos.cs.cs16.common import (CODE, COST, CTRL, DATA, FUNC, HEAD, LAM, NO, PART, YES, grid_table, load, mono,
                                   words)


class Generating(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.fibonacci()
        self.catalan()

    def way_in(self):
        with self.voiceover(
            "Take a calculator, and divide one by nine thousand eight hundred and ninety-nine. <bookmark "
            "mark='a'/> Now read the digits in pairs. One, one, two, three, five, eight, thirteen, twenty-one, "
            "thirty-four, fifty-five. <bookmark mark='b'/> Each one is the sum of the two before it. <bookmark "
            "mark='c'/> A plain fraction has a famous list inside it. Could you hide other lists in the same way?"
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(B.row(D.calculator(2.6), pix.math(r'\frac{1}{9899}', '#FFD166', 150), buff=0.9), r"an ordinary fraction"),
                B.Panel(B.say_(r'0.00 01 01 02 03 05 08 13 21 34 55', '#5AC8FA', 64), r"read it in pairs"),
                B.Panel(B.say_(r'$5 + 8 = 13$', '#4CD98A', 150), r"each is the sum of two"),
                B.Panel(picture("gift > ?"), r"hide another list this way?"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(12, r"Generating functions", r"Can a sequence be a single function?", lit=(1730,), extra=((1730, r"de Moivre's generating functions"),), part=PART, said="Chapter twelve. Generating functions.")

    def fibonacci(self):
        self.ask(r"Fibonacci numbers grow like...", [r"$n^2$", r"$\varphi^n$, $\varphi \approx 1.618$", r"$2^n$"], 1,
                 say="How fast do the Fibonacci numbers grow?",
                 reveal="Like the golden ratio to the n, and a generating function proves it.")
        d = load("gf")
        head = label(r"A sequence, \ packed into a function", font_size=34).to_edge(UP, buff=0.3)
        steps = VGroup(
            MathTex(r"F(z) = \sum_{n \ge 0} F_n z^n = 0 + z + z^2 + 2z^3 + 3z^4 + 5z^5 + \cdots", font_size=32),
            MathTex(r"F_n = F_{n-1} + F_{n-2} \;\Longrightarrow\; F(z) = z + zF(z) + z^2 F(z)", font_size=32),
            MathTex(r"F(z) = \frac{z}{1 - z - z^2} = \frac{1}{\sqrt5}\left(\frac{1}{1 - \varphi z} - "
                    r"\frac{1}{1 - \hat\varphi z}\right)", font_size=32),
            MathTex(r"F_n = \frac{\varphi^n - \hat\varphi^n}{\sqrt5}, \qquad \varphi = \tfrac{1 + \sqrt5}{2}",
                    font_size=34, color=YES),
        ).arrange(DOWN, buff=0.3).next_to(head, DOWN, buff=0.4)
        chk = label(rf"checked against the recurrence for $n \le 61$: \ {'all equal' if d['fib_ok'] else 'mismatch'}",
                    font_size=20, color=GREY_B).to_edge(DOWN, buff=0.45)
        with self.voiceover(
            "Recurrences like quicksort's are often solved by a trick from the eighteenth century: turn the whole "
            "sequence into one function. <bookmark mark='a'/> Make the Fibonacci numbers the coefficients of a "
            "power series, F of z. <bookmark mark='b'/> The recurrence, each term the sum of the two before, becomes "
            "an equation about the function itself: F equals z plus z F plus z squared F. <bookmark mark='c'/> "
            "Solve it like algebra: F is z over one minus z minus z squared, and partial fractions split it into "
            "two geometric series. <bookmark mark='d'/> Read off the coefficient, and out comes Binet's formula, "
            "with the golden ratio. We checked it against the recurrence for every n up to sixty-one."
        ) as vo:
            self.play(FadeIn(head), FadeIn(steps[0]))
            vo.wait_until("a")
            self.play(Indicate(steps[0], color=DATA))
            for mk, s in zip("bcd", steps[1:]):
                vo.wait_until(mk)
                self.play(Write(s))
            self.play(FadeIn(chk))
        self.wait(0.3)
        self.clear_scene()

    def catalan(self):
        d = load("gf")
        head = label(r"Catalan numbers, \ and reading the singularity", font_size=34).to_edge(UP, buff=0.3)
        steps = VGroup(
            label(r"ordered binary trees, $n$ nonempty nodes: \ " + r", \ ".join(str(c) for c in d["catalan"][:9]) + r", \ \ldots",
                  font_size=22, color=GREY_A),
            MathTex(r"C(z) = 1 + z\,C(z)^2 \;\Longrightarrow\; C(z) = \frac{1 - \sqrt{1 - 4z}}{2z} \;\Longrightarrow\; "
                    r"C_n = \frac{1}{n+1}\binom{2n}{n}", font_size=30),
            label(r"location $1/4$ gives base $4$; \ local square-root type gives the $n^{-3/2}$ factor", font_size=22,
                  color=YES),
            MathTex(r"C_n \sim \frac{4^n}{\sqrt{\pi}\, n^{3/2}}", font_size=36, color=HEAD),
        ).arrange(DOWN, buff=0.25).next_to(head, DOWN, buff=0.45)
        rows = [[str(a["n"]), f"{a['ratio']:.4f}"] for a in d["asym"] if a["n"] in (5, 10, 20, 40, 60)]
        tab = grid_table([r"$n$", r"$C_n \,/\, \text{asymptotic}$"], rows, widths=[1.4, 3.0], row_h=0.38,
                         font_size=18).next_to(steps, DOWN, buff=0.3)
        note = label(r"analytic combinatorics \ (Flajolet and Sedgewick, \ 2009): \ the growth of a sequence "
                     r"is written in its function's nearest singularity", font_size=19, color=GREY_B).to_edge(
            DOWN, buff=0.35)
        if note.width > 8.0:
            note.scale_to_fit_width(8.0)
        with self.voiceover(
            (
            
            
            "Now count something harder: trees. <bookmark mark='a'/> With no nodes there's one. With one node, "
            "one. Then two, five, fourteen, forty-two. <bookmark mark='b'/> A tree is either nothing, or a top "
            "with a tree on the left and a tree on the right. Written as an equation, that's C equals one plus z "
            "C squared. It's a quadratic, as at school. <bookmark mark='c'/> The answer stops making sense when z "
            "passes one quarter. And that edge tells you how fast the numbers grow: about four times bigger each "
            "time, held back a little by the kind of edge it is. <bookmark mark='d'/> The exact rule is on the "
            "screen, and the ratios creep up to one."
        )
        ) as vo:
            self.play(FadeIn(head))
            for mk, s in zip("abcd", steps):
                vo.wait_until(mk)
                self.play(FadeIn(s))
            self.play(FadeIn(tab), FadeIn(note))
        self.wait(0.3)
        self.clear_scene()
