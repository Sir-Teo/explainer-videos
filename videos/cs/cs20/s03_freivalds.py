from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as SB
from explainer.cs import pics as pix

from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs20.common import (CTRL, DATA, HEAD, LAM, NO, PART, YES, big, grid_table, load, mono)


def mat(n, color, s=0.28, name=None):
    cells = VGroup(*[Square(side_length=s, stroke_color=color, stroke_width=1, fill_color=color, fill_opacity=0.15)
                     for _ in range(n * n)]).arrange_in_grid(rows=n, cols=n, buff=0)
    g = VGroup(cells)
    if name:
        g.add(MathTex(name, font_size=34, color=color).next_to(cells, DOWN, buff=0.15))
    g.cells = cells
    return g


def vec(vals, color, s=0.28):
    cells = VGroup(*[VGroup(Square(side_length=s, stroke_color=color, stroke_width=1.2, fill_color=color,
                                   fill_opacity=0.15), mono(str(v), 14, WHITE)) for v in vals]).arrange(DOWN, buff=0)
    for c in cells:
        c[1].move_to(c[0])
    return cells


class Freivalds(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.trick()
        self.proof()
        self.measured()

    def way_in(self):
        with self.voiceover(
            "A lorry brings a thousand boxes, and a list with the weight of each. One of the weights may be "
            "wrong. <bookmark mark='a'/> Toss a coin for every box, and put the chosen ones on the scale all "
            "together. <bookmark mark='b'/> If the total doesn't match the list, you've caught it. A single wrong "
            "box gets caught half the time. <bookmark mark='c'/> And if you do it ten times?"
        ) as vo:
            SB.storyboard(self, vo, "abc", [
                SB.Panel(picture("parcel*12 > clipboard"), r"is every weight on the list right?"),
                SB.Panel(picture("coin > parcel*6 > scales"), r"weigh a random half, together"),
                SB.Panel(SB.donut(50, '#4CD98A', r=1.5, says='1 in 2'), r"half the time, you catch it"),
                SB.Panel(picture("scales*10 > ?"), r"and after ten tries?"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(2, r"Checking a product with a coin", r"Can you check $AB = C$ faster than computing $AB$?", lit=(1977,), extra=((1977, r"Freivalds' check"),), part=PART, said='Chapter two. Checking a product with a coin.')

    def trick(self):
        self.ask(r"Check a claimed product $C = AB$ \\ with one random vector. The cost?", [r"$n^3$", r"$n^2$"], 1,
                 say="Someone claims C equals A times B. Check it with one random vector. How much work?",
                 reveal="n squared: three matrix-vector products, no matrix product at all.")
        head = label(r"Someone hands you $C$ and claims $C = AB$", font_size=34).to_edge(UP, buff=0.35)
        n = 6
        r = [1, 0, 1, 1, 0, 1]
        A, B, Cm = mat(n, DATA, name="A"), mat(n, LAM, name="B"), mat(n, CTRL, name="C")
        rv = vec(r, YES)
        rv2 = vec(r, YES)
        lhs = VGroup(A, B, rv).arrange(RIGHT, buff=0.25)
        rhs = VGroup(Cm, rv2).arrange(RIGHT, buff=0.25)
        eq = MathTex(r"\overset{?}{=}", font_size=44)
        VGroup(lhs, eq, rhs).arrange(RIGHT, buff=0.5).move_to(UP * 0.9)
        rv_lab = label(r"$r$: \ $n$ coin flips", font_size=20, color=YES).next_to(rv, UP, buff=0.3).align_to(rv, LEFT)
        steps = VGroup(
            label(r"classical $AB$: \ $n^3$ scalar multiplications; \ arithmetic-operation model", font_size=22,
                  color=NO),
            label(r"instead: \ $Br$, \ then $A(Br)$, \ then $Cr$: \ three matrix-vector products, \ $3n^2$",
                  font_size=22, color=YES),
            label(r"if $A(Br) \ne Cr$, \ then certainly $AB \ne C$", font_size=22, color=WHITE),
            label(r"agreement passes one round; \ use fresh independent coins to amplify", font_size=22, color=HEAD),
        ).arrange(DOWN, buff=0.25).to_edge(DOWN, buff=0.45)
        with self.voiceover(
            (
            
            "Somebody hands you three tables of numbers, A, B and C, and says that A times B is C. <bookmark "
            "mark='a'/> You could multiply A by B yourself. Done the ordinary way, that takes about n cubed "
            "steps. <bookmark mark='b'/> In 1977 Rūsiņš Freivalds had a better idea. Toss a coin for every "
            "column, and write down a list r of zeros and ones. Multiply B by r, and then A by the result. "
            "Multiply C by r too. That's only about three n squared steps. Everything here is in exact whole "
            "numbers. <bookmark mark='c'/> If the two lists differ, C is wrong, for certain. <bookmark mark='d'/> "
            "If they agree, C has passed one round. How easily could a wrong C slip through?"
        )
        ) as vo:
            self.play(FadeIn(head), FadeIn(A), FadeIn(B), FadeIn(Cm), FadeIn(eq))
            vo.wait_until("a")
            self.play(FadeIn(steps[0]))
            vo.wait_until("b")
            self.play(FadeIn(rv), FadeIn(rv2), FadeIn(rv_lab), FadeIn(steps[1]))
            self.play(Indicate(B.cells, color=YES), Indicate(rv, color=YES))
            vo.wait_until("c")
            self.play(FadeIn(steps[2]))
            vo.wait_until("d")
            self.play(FadeIn(steps[3]))
        self.wait(0.3)
        self.clear_scene()

    def proof(self):
        with self.voiceover(
            (
            "Suppose C is wrong. <bookmark mark='a'/> Then the difference D, A B minus C, is not the zero matrix. "
            "<bookmark mark='b'/> Some entry, d i j, is nonzero, and the test passes only if D r is the zero vector,"
            " so in particular only if its i-th entry is zero. <bookmark mark='c'/> That entry is d i j times r j, "
            "plus a sum s over the other coins. <bookmark mark='d'/> Imagine flipping every coin except r j first. "
            "The coins are independent, so this changes nothing, but now s is a fixed number. <bookmark mark='e'/> "
            'For the entry to vanish, r j must equal minus s over d i j: one particular value. At most one of the '
            "two outcomes of r j can do that. <bookmark mark='f'/> So a wrong C passes with probability at most a "
            'half, whatever A, B and C are, and k independent rounds let it through with probability at most two to '
            "the minus k. <bookmark mark='g'/> The trick of revealing the coins in a convenient order is called the "
            'principle of deferred decisions, and we will use it again.'
        )
        ) as vo:
            SB.storyboard(self, vo, "abcdefg", [
                SB.Panel(SB.row(pix.math(r"A(Br) \stackrel{?}{=} Cr", DATA, 150), pix.math("C", NO, 200), pix.cross(1.1), buff=0.8), r"suppose $C$ is wrong", HEAD),
                SB.Panel(SB.row(pix.math(r"D = AB - C", NO, 130), pix.grid(["0000", "0010", "0000", "0000"], on=NO, side=0.7), buff=1.1), r"then the difference is not zero", NO),
                SB.Panel(SB.row(pix.grid(["0010"], on=NO, side=1.0), pix.math(r"\cdot\, r \;=\; 0\,?", WHITE, 140), buff=0.5), r"passing needs this row to give zero", WHITE),
                SB.Panel(pix.math((("d_{ij}", NO), ("r_j", HEAD), ("\\;+\\;", GREY_A), ("s", LAM)), 220), r"one entry, and the sum of the others", LAM),
                SB.Panel(SB.row(*[D.coin(0.6, GREY_B) for _ in range(3)], SB.arrow(), D.coin(1.0, HEAD), buff=0.5), r"flip every other coin first: $s$ is fixed", GREY_A),
                SB.Panel(SB.row(pix.box("$r_j = 0$", DATA, 64), pix.box("$r_j = 1$", DATA, 64), SB.arrow(), label(r"at most one works", font_size=60, color=NO), buff=0.6), r"the last coin must hit one exact value", WHITE),
                SB.Panel(SB.row(pix.math(r"\tfrac12", NO, 150), SB.arrow(), pix.math(r"\tfrac14", HEAD, 150), SB.arrow(), pix.math(r"2^{-k}", YES, 150), buff=0.6), r"a lie survives half the time; $k$ rounds, almost never", YES),
                SB.Panel(SB.row(D.coin(0.9), SB.pic("hourglass", 2.2), D.coin(0.9, GREY_C), buff=0.9), r"deferred decisions: reveal coins when it suits", HEAD),
            ])
        self.clear_scene()

    def measured(self):
        d = load("freivalds")
        head = label(rf"Measured: \ $n = {d['n']}$", font_size=34).to_edge(UP, buff=0.35)
        cost = grid_table([r"", r"leading FLOPs", r"minimum of 3"], [
            [r"$AB$ \ (optimized BLAS)", big(d["flops_mul"]), rf"{d['t_mul']:.2f} s"],
            [r"$A(Br)$ and $Cr$", big(d["flops_check"]), rf"{d['t_check'] * 1000:.0f} ms"],
        ], widths=[4.2, 2.6, 2.2], row_h=0.5, font_size=22, mono_cols=(), colors=[[NO] * 3, [YES] * 3])
        cost.next_to(head, DOWN, buff=0.45)
        why = label(r"1 BLAS thread; \ exact bounded-integer float64 intermediates; \ pre-sampled vector; \ "
                    rf"observed ratio {d['ratio']:.0f}$\times$", font_size=18, color=GREY_A).next_to(cost, DOWN, buff=0.25)
        rows = [[str(r["rounds"]), f"{r['measured']:.4f}", f"{r['bound']:.4f}"] for r in d["rounds"]]
        tab = grid_table([r"rounds", r"empirical pass fraction", r"probability bound $2^{-k}$"], rows, widths=[1.6, 3.2, 2.4],
                         row_h=0.4, font_size=20, mono_cols=(), colors=[[LAM, YES, HEAD]] * len(rows))
        tab.next_to(why, DOWN, buff=0.45).shift(LEFT * 2.6)
        side = VGroup(
            label(rf"one wrong entry, \ {d['trials']:,} trials per row", font_size=20, color=GREY_A),
            label(r"the bound is tight: \ only one coin matters", font_size=20, color=WHITE),
            label(rf"many wrong entries: \ passed {d['pass_many_wrong'] * 100:.0f}\% of the time", font_size=20,
                  color=YES),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.3).next_to(tab, RIGHT, buff=0.6)
        with self.voiceover(
            (
            f'On this shared host, with matrices of size '
            f"{d['n']}"
            f". <bookmark mark='a'/> The leading operation counts are sixteen billion floating-point operations for "
            f'the full product and twenty-four million for the three matrix-vector products. We report the minimum of'
            f' three runs; validate every result outside the timer; and exclude generation of the reused test vector.'
            f" <bookmark mark='b'/> The observed speed ratio is "
            f"{d['ratio']:.0f}"
            f', with one configured BLAS thread. Operation counts alone do not predict elapsed time, and this '
            f"experiment does not isolate a hardware cause. <bookmark mark='c'/> We also corrupted one product entry "
            f'and used four thousand independent trials per row. The displayed fractions fluctuate around their '
            f"probabilities and may exceed the probability bound through sampling noise. <bookmark mark='d'/> For a "
            f'single erroneous entry, exactly one coin determines acceptance, so the theoretical bound is tight. '
            f"<bookmark mark='e'/> The many-error example passed no observed trials; that is a finite observation, "
            f'not a zero-probability theorem.'
        )
        ) as vo:
            self.play(FadeIn(head))
            vo.wait_until("a")
            self.play(FadeIn(VGroup(*cost.cells[0])), FadeIn(cost.rule), FadeIn(VGroup(*cost.cells[1])),
                      FadeIn(VGroup(*cost.cells[2])))
            vo.wait_until("b")
            self.play(FadeIn(why))
            vo.wait_until("c")
            self.play(FadeIn(VGroup(*tab.cells[0])), FadeIn(tab.rule), FadeIn(side[0]))
            self.play(LaggedStart(*[FadeIn(VGroup(*r)) for r in tab.cells[1:]], lag_ratio=0.3), run_time=2.0)
            vo.wait_until("d")
            self.play(FadeIn(side[1]))
            vo.wait_until("e")
            self.play(FadeIn(side[2]))
        self.wait(0.3)
        self.clear_scene()
