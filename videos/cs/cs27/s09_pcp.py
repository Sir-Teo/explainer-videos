from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

from explainer.cs import *  # noqa: F403
from videos.cs.cs27.common import (BG, CTRL, DATA, HEAD, LAM, NO, PART, YES, fit_right, grid_table, load, mono)


class Pcp(WatchScene):
    def construct(self):
        self.card()
        self.theorem()
        self.linearity()
        self.dinur()

    def card(self):
        self.chapter(8, r"The PCP theorem", r"How few bits of a proof must you read?", lit=(1992, 2005), extra=((1992, r"Arora--Safra; \ ALMSS"), (2005, r"Dinur")), part=PART, said="Chapter eight. The PCP theorem.")

    def theorem(self):
        head = label(r"Probabilistically checkable proofs", font_size=34).to_edge(UP, buff=0.3)
        bits = VGroup(*[Square(side_length=0.2, stroke_color=GREY_D, stroke_width=0.5,
                               fill_color=DATA if (i * 37 + 11) % 5 < 2 else BG, fill_opacity=0.9)
                        for i in range(320)]).arrange_in_grid(rows=5, cols=64, buff=0.02)
        bits.scale_to_fit_width(12.6).next_to(head, DOWN, buff=0.45)
        picks = [17, 141, 290]
        marks = VGroup(*[SurroundingRectangle(bits[i], color=HEAD, buff=0.03, stroke_width=3) for i in picks])
        bl = label(r"a proof of polynomial length, \ written in a special robust format", font_size=19,
                   color=GREY_A).next_to(bits, DOWN, buff=0.12)
        lines = VGroup(
            label(r"\textbf{PCP}$(O(\log n), O(1))$: \ the verifier uses $O(\log n)$ random bits \ and reads only "
                  r"\textbf{a constant number} of bits of the proof", font_size=22, color=WHITE),
            label(r"a correct proof of a true statement is always accepted", font_size=22, color=YES),
            label(r"for a false statement, \ \textbf{every} purported proof is rejected with probability $\ge "
                  r"\tfrac12$", font_size=22, color=NO),
            label(r"\textbf{the PCP theorem}: \ NP = PCP$(O(\log n), O(1))$ \ (Arora--Safra; \ Arora, \ Lund, \ "
                  r"Motwani, \ Sudan, \ Szegedy, \ 1992)", font_size=22, color=HEAD),
            label('H\\aa stad: 3 queries; completeness $1-\\varepsilon$, soundness $\\tfrac12+\\varepsilon$', font_size=22,
                  color=LAM),
        ).arrange(DOWN, buff=0.25).next_to(bl, DOWN, buff=0.4)
        with self.voiceover(
            "The PCP theorem is a statement about specially encoded proofs and precise acceptance probabilities. <bookmark mark='a'/> A polynomial-time verifier uses logarithmically many random bits and queries a constant number of bits of a polynomial-length proof. <bookmark mark='b'/> For each true input there exists a proof accepted with probability one. <bookmark mark='c'/> For each false input every purported proof is accepted with probability at most one half. This does not promise to detect every isolated changed bit. <bookmark mark='d'/> Arora and Safra, and Arora, Lund, Motwani, Sudan and Szegedy established the theorem; later work refined its parameters. <bookmark mark='e'/> Håstad’s three-query refinement has completeness arbitrarily close to one and soundness just above one half. The near-perfect completeness qualifier matters; it cannot simply inherit the preceding perfect-completeness statement."
        ) as vo:
            self.play(FadeIn(head), FadeIn(bits), FadeIn(bl))
            vo.wait_until("a")
            self.play(Create(marks), FadeIn(lines[0]))
            for mk, ln in zip("bcde", lines[1:]):
                vo.wait_until(mk)
                self.play(FadeIn(ln, shift=UP * 0.1))
        self.wait(0.3)
        self.clear_scene()

    def linearity(self):
        self.ask(r"Test $f(x) + f(y) = f(x + y)$ at random $x, y$. \\ A function far from linear...",
                 [r"may pass almost always", r"fails at least as often as its distance"], 1,
                 say="Check whether f of x plus f of y equals f of x plus y, at random points. Can a far-from-linear function pass?",
                 reveal="No: it fails at least as often as its distance from every linear function.")
        b = load("blr")
        head = label(r"A 3-bit test you can run: \ linearity", font_size=32).to_edge(UP, buff=0.3)
        ax = Axes(x_range=[0, 0.45, 0.1], y_range=[0, 0.55, 0.1], x_length=5.4, y_length=3.6,
                  axis_config={"color": GREY_D, "include_numbers": False}).next_to(head, DOWN, buff=0.6).to_edge(
            LEFT, buff=1.0)
        pts = VGroup(*[Dot(ax.c2p(r["distance"], r["reject"]), radius=0.06, color=HEAD) for r in b["rows"]])
        curve = ax.plot(lambda d: 3 * d - 6 * d * d, x_range=[0, 0.25], color=YES, stroke_width=2.5)
        xl = label(r"distance from the nearest linear function", font_size=17, color=GREY_A).next_to(ax, DOWN,
                                                                                                   buff=0.3)
        yl = label(r"rejection probability", font_size=17, color=GREY_A).rotate(PI / 2).next_to(ax, LEFT, buff=0.3)
        ticks = VGroup(*[label(f"{x:g}", font_size=14, color=GREY_A).next_to(ax.c2p(x, 0), DOWN, buff=0.08)
                         for x in (0.1, 0.2, 0.3, 0.4)],
                       *[label(f"{y:g}", font_size=14, color=GREY_A).next_to(ax.c2p(0, y), LEFT, buff=0.08)
                         for y in (0.1, 0.3, 0.5)])
        cl = label(r"$3\delta - 6\delta^2$", font_size=20, color=YES).next_to(ax.c2p(0.25, 0.375), DR, buff=0.1)
        notes = VGroup(
            label(r"is $f: \{0,1\}^8 \to \{0,1\}$ a parity of some subset of bits?", font_size=20, color=WHITE),
            label(r"\textbf{BLR test} \ (Blum, \ Luby, \ Rubinfeld, 1990): \\ pick random $x, y$; \ check $f(x) + "
                  r"f(y) = f(x \oplus y)$", font_size=20, color=DATA),
            label(r"three queries; \ linear functions always pass", font_size=20, color=YES),
            label(r"we corrupted a linear function in $t$ places \\ and computed the exact rejection rate", font_size=20,
                  color=GREY_A),
            label('Bellare et al.: rejection $\\ge 3\\delta-6\\delta^2$; bound in the stated distance range', font_size=20, color=HEAD),
            label(r"far from linear $\Rightarrow$ caught often: \\ the kind of robustness PCPs are built from",
                  font_size=20, color=NO),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.25).next_to(ax, RIGHT, buff=0.6).align_to(ax, UP)
        fit_right(notes)
        with self.voiceover(
            "The BLR test provides an executable local-testing example, rather than a complete PCP construction. <bookmark mark='a'/> The target is a linear Boolean function: parity of a subset of the input bits, including the zero function. A constant-one offset is not linear in this convention. <bookmark mark='b'/> Draw x and y independently and uniformly, then test whether f of x plus f of y equals f of x exclusive-or y, with output addition in the field of two elements. <bookmark mark='c'/> Linear functions always pass. <bookmark mark='d'/> Independent Walsh-spectrum identities check both results. <bookmark mark='e'/> The curve three delta minus six delta squared is a lower bound in its stated distance range, not an asserted exact value for every corrupted function. Our exercise exhaustively determines all four-bit minima. <bookmark mark='f'/> Local robustness is a component used in PCP constructions; this experiment does not by itself establish the PCP theorem."
        ) as vo:
            self.play(FadeIn(head), Create(ax), FadeIn(xl), FadeIn(yl), FadeIn(ticks), FadeIn(notes[0]))
            for mk, n_ in zip("bcd", notes[1:4]):
                vo.wait_until(mk)
                self.play(FadeIn(n_))
            self.play(LaggedStart(*[FadeIn(p) for p in pts], lag_ratio=0.1))
            vo.wait_until("e")
            self.play(Create(curve), FadeIn(cl), FadeIn(notes[4]))
            vo.wait_until("f")
            self.play(FadeIn(notes[5]))
        self.wait(0.3)
        self.clear_scene()

    def dinur(self):
        def cons(bad):
            return pix.ring(9, 1.7, chords=[(0, 3), (2, 6), (4, 7), (1, 5), (3, 8)], edge=YES, color=DATA) if not bad else VGroup(*[g for g in (pix.ring(9, 1.7, chords=[(0, 3), (2, 6), (4, 7), (1, 5), (3, 8)], edge=GREY_D, color=DATA, hot=bad, hue=NO),)])
        with self.voiceover(
            "Dinur’s combinatorial PCP proof amplifies a constraint-satisfaction gap. <bookmark mark='a'/> A constraint graph represents a verifier: an assignment to its labels must satisfy all constraints in a yes-instance. <bookmark mark='b'/> Initially, a no-instance may force only an inverse-polynomial fraction of constraints to fail. <bookmark mark='c'/> Expander-based powering increases a sufficiently small gap by a controlled constant factor; it also changes the alphabet and graph size. <bookmark mark='d'/> Alphabet reduction and composition control that growth. These steps require careful completeness and size analysis; the gap does not double without limits. <bookmark mark='e'/> After logarithmically many amplification stages, the no-instance has a constant unsatisfied fraction while the total construction remains polynomial. <bookmark mark='f'/> This gives the PCP theorem through a combinatorial route."
        ) as vo:
            B.storyboard(self, vo, "abcdef", [
                B.Panel(B.row(pix.box(r"tiny gap", NO, 50), B.arrow(), pix.box(r"big gap", NO, 100), buff=0.8), r"Dinur's proof: amplify the gap", HEAD),
                B.Panel(cons(()), r"a graph of constraints, one for each edge", WHITE),
                B.Panel(cons(((0, 1),)), r"a false case may break only one", DATA),
                B.Panel(cons(((0, 1), (2, 6), (4, 7), (1, 2))), r"powering an expander spreads the failure", HEAD),
                B.Panel(B.row(pix.cells("abcdefgh", color=LAM, side=0.75, size=36), B.arrow(), pix.cells("01", color=YES, side=1.1), buff=0.6), r"then shrink the alphabet again", LAM),
                B.Panel(B.plot((lambda x: min(0.85, 0.02 * 2 ** (7 * x)), YES), w=7, h=3.2), r"after $\log n$ stages: a constant share fails (schematic)", YES),
                B.Panel(B.row(pix.box(r"PCP theorem", YES, 80), pix.tick(1.3), buff=0.7), r"proved by combinatorics alone", GREY_A),
            ])
        self.clear_scene()
