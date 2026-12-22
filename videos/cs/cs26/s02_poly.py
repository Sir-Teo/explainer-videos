from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

from explainer.cs import *  # noqa: F403
from videos.cs.cs26.common import (CTRL, DATA, HEAD, LAM, NO, PART, YES, grid_table, load, sci)


def dur(s):
    """A duration in seconds as words."""
    if s < 1e-3:
        return rf"{s * 1e6:.0f} $\mu$s"
    if s < 1:
        return rf"{s * 1e3:.0f} ms"
    if s < 60:
        return rf"{s:.1f} s"
    if s < 3600:
        return rf"{s / 60:.0f} min"
    if s < 86400 * 365.25:
        return rf"{s / 86400:.0f} days"
    y = s / (86400 * 365.25)
    if y < 1e4:
        return rf"{y:,.0f} years"
    return rf"${sci(y, 1)}$ years"


class Polynomial(WatchScene):
    def construct(self):
        self.card()
        self.table()
        self.robust()

    def card(self):
        self.chapter(1, r"What counts as efficient", r"Why polynomial time?", lit=(1965,), extra=((1965, r"Edmonds; \ Cobham"),), part=PART, said="Chapter one. What counts as efficient.")

    def table(self):
        self.ask(r"One step a microsecond, $n = 100$. \\ A $2^n$ algorithm takes...", [r"about a second", r"about a year",
                 r"far longer than the age of the universe"], 2,
                 say="A microsecond per step, a hundred items. How long does a two-to-the-n algorithm take?",
                 reveal="Far longer than the age of the universe. n squared takes ten milliseconds.")
        g = load("growth")
        head = label(r"One step per microsecond", font_size=34).to_edge(UP, buff=0.35)
        rows = [[str(r["n"]), dur(r["n2"]), dur(r["n3"]), dur(r["2n"]), dur(r["fact"])] for r in g["rows"]]
        tab = grid_table([r"$n$", r"$n^2$", r"$n^3$", r"$2^n$", r"$n!$"], rows, widths=[1.2, 2.0, 2.0, 3.4, 3.4],
                         row_h=0.46, font_size=20, mono_cols=(),
                         colors=[[WHITE, YES, YES, NO, NO]] * len(rows))
        tab.next_to(head, DOWN, buff=0.45).set_x(0)
        age = g["age_universe_s"] / (86400 * 365.25)
        notes = VGroup(
            label(rf"the universe is about ${sci(age, 2)}$ years old", font_size=22, color=GREY_A),
            label('at fixed step cost: $1{,}000\\times$ speed gives $\\sqrt{1000}\\approx31.6\\times$ size for $n^2$; about 10 more for $2^n$', font_size=22, color=HEAD),
        ).arrange(DOWN, buff=0.22).next_to(tab, DOWN, buff=0.4)
        with self.voiceover(
            "Suppose a computer takes a microsecond per step. <bookmark mark='a'/> An algorithm taking n squared "
            "steps handles a hundred items in ten milliseconds. N cubed takes a second. <bookmark mark='b'/> Two to "
            "the n is fine at twenty and hopeless at sixty: thirty-six thousand years. At a hundred, it is "
            "four times ten to the sixteen years. And n factorial at sixty is beyond any number of universes. "
            "<bookmark mark='c'/> The universe is fourteen billion years old. <bookmark mark='d'/> Faster hardware "
            "does not rescue exponential algorithms. A computer a thousand times faster lets an n squared algorithm "
            "handle inputs thirty-one times larger, but a two to the n algorithm only ten items more."
        ) as vo:
            self.play(FadeIn(head), FadeIn(VGroup(*tab.cells[0])), FadeIn(tab.rule))
            vo.wait_until("a")
            self.play(*[FadeIn(VGroup(*[r[c] for r in tab.cells[1:]])) for c in (0, 1, 2)])
            vo.wait_until("b")
            self.play(*[FadeIn(VGroup(*[r[c] for r in tab.cells[1:]])) for c in (3, 4)])
            vo.wait_until("c")
            self.play(FadeIn(notes[0]))
            vo.wait_until("d")
            self.play(FadeIn(notes[1]))
        self.wait(0.3)
        self.clear_scene()

    def robust(self):
        with self.voiceover(
            "Polynomial time is a useful mathematical boundary. <bookmark mark='a'/> Edmonds's 1965 matching work helped establish this viewpoint. <bookmark mark='b'/> Cobham studied its independence from standard machine details. <bookmark mark='c'/> Deterministic multitape Turing machines and appropriately costed RAM models simulate one another with polynomial overhead. Unbounded integer arithmetic at unit cost would require a different analysis. <bookmark mark='d'/> Polynomially many calls to polynomial-time subroutines still take polynomial time, including the cost of writing their inputs. <bookmark mark='e'/> The extended Church-Turing thesis is a broader physical claim, commonly phrased using efficient probabilistic classical simulation. Quantum computation challenges that claim; it is not a theorem equating every model with P. <bookmark mark='f'/> Asymptotic membership also does not promise practical speed: large exponents and constants matter."
        ) as vo:
            B.storyboard(self, vo, "abcdef", [
                B.Panel(B.plot((lambda x: 0.03 + 0.55 * x ** 2, YES), (lambda x: min(1.0, 0.03 * 2 ** (7.2 * x)), NO), w=7, h=3.2), r"a line between feasible and not", HEAD),
                B.Panel(B.row(pix.math(r"n^k", YES, 170), B.named(label(r"Edmonds", font_size=76, color=HEAD), r"1965", GREY_A, 52), buff=1.2), r"a ``good'' algorithm: polynomial time", WHITE),
                B.Panel(B.row(pix.tape("101", 1, side=0.9), label(r"$\approx$", font_size=110, color=DATA), D.laptop(2.4), buff=0.7), r"Cobham: the machine hardly matters", WHITE),
                B.Panel(B.row(pix.over(pix.cells(tuple("10110"), color=GREY_A, side=0.8), pix.cells(tuple("01001"), color=GREY_A, side=0.8), buff=0.2), B.arrow(), pix.math(r"T \to T^2", DATA, 130), buff=0.7), r"many tapes on one: a square at most", DATA),
                B.Panel(B.row(pix.math(r"n^a", DATA, 130), label(r"inside", font_size=60, color=GREY_A), pix.math(r"n^b", LAM, 130), B.arrow(), pix.math(r"n^{ab}", YES, 150), buff=0.6), r"polynomials call polynomials, and stay so", DATA),
                B.Panel(B.row(pix.orbit(2.2), B.arrow(), D.laptop(2.2), B.pic("qubit", 2.2), pix.math(r"?", HEAD, 150), buff=0.6), r"can a computer copy all of physics cheaply?", LAM),
                B.Panel(B.row(pix.math(r"n^{100}", NO, 170), B.pic("hourglass", 2.4), buff=1.2), r"polynomial need not mean practical", GREY_A),
            ])
        self.clear_scene()
