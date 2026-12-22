from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

from explainer.cs import *  # noqa: F403
from videos.cs.cs25.common import (CTRL, DATA, HEAD, LAM, NO, PART, YES, grid_table, mono)


class Frontier(WatchScene):
    def construct(self):
        self.card()
        self.rings()
        self.rationals()
        self.unknowns()
        self.open_()

    def card(self):
        self.chapter(15, r"Frontier: \ Hilbert's tenth over other rings", r"Which number systems can a machine "
                            r"solve equations in?", lit=(1978, 2025), extra=((1978, r"Denef--Lipshitz"), (2024, r"Koymans--Pagano")), part=PART, said="Chapter fifteen, the frontier. Hilbert's tenth problem over other rings.")

    def rings(self):
        def lattice(n=2):
            return VGroup(Line(LEFT * 2.3, RIGHT * 2.3, stroke_width=3, color=GREY_C), Line(DOWN * 1.7, UP * 1.7, stroke_width=3, color=GREY_C),
                          *[Dot([0.9 * a, 0.7 * b, 0], radius=0.13, color=DATA) for a in range(-n, n + 1) for b in range(-n, n + 1)])
        
        
        def elliptic():
            # y^2 = x^3 - x + 1
            f = lambda x: np.sqrt(max(x ** 3 - x + 1, 0))
            a = -1.3247
            return VGroup(*[VMobject(stroke_width=7, color=LAM).set_points_smoothly([[x, s * f(x) * 0.8, 0] for x in np.concatenate([a + 0.6 * np.linspace(0, 1, 12) ** 2, np.linspace(a + 0.7, 1.7, 14)])]) for s in (1, -1)])
        with self.voiceover(
            "Hilbert's tenth extends to effectively presented rings of integers. <bookmark mark='a'/> For a number field K, ask for solutions in its ring of integers, with coefficients in that ring. <bookmark mark='b'/> A Diophantine definition of the ordinary integers transfers undecidability. <bookmark mark='c'/> Earlier all-field conditional results used conjectural finiteness of Shafarevich groups, not merely an unspecified elliptic-curve claim. <bookmark mark='d'/> Koymans and Pagano's December 2024 work gives an unconditional result for every number field. <bookmark mark='e'/> Their tools include elliptic rank stability and additive combinatorics. <bookmark mark='f'/> Independently, Alpoge, Bhargava, Ho and Shnidman's 2025 work uses positive-rank abelian varieties stable in quadratic extensions. The two routes should not be conflated. <bookmark mark='g'/> Combined with earlier reductions, Hilbert's tenth is undecidable over every infinite commutative unital ring finitely generated as a Z algebra, with an effective presentation."
        ) as vo:
            B.storyboard(self, vo, "abcdefg", [
                B.Panel(B.row(pix.math(r"\mathbb{Z}", YES, 170), B.arrow(), pix.math(r"\mathcal{O}_K", HEAD, 170), pix.math("?", HEAD, 150), buff=0.8), r"Hilbert's tenth, in other number systems", HEAD),
                B.Panel(B.row(lattice(), pix.math(r"a + bi", DATA, 130), buff=1.2), r"for example, the Gaussian integers", WHITE),
                B.Panel(B.row(pix.math(r"\mathbb{Z} \subset \mathcal{O}_K", GREY_A, 130), pix.box(r"Diophantine?", HEAD, 56), buff=0.9), r"pick out the plain integers by a polynomial", GREY_A),
                B.Panel(B.row(pix.box(r"conjecture", GREY_B, 60), B.arrow(), pix.box(r"undecidable", NO, 60), buff=0.7), r"until 2024 it leaned on a conjecture", GREY_A),
                B.Panel(B.row(pix.math(r"\forall K", HEAD, 170), pix.box(r"undecidable", NO, 70), buff=0.9), r"Koymans and Pagano: every number field", HEAD),
                B.Panel(B.row(elliptic(), pix.cells(("5", "11", "17", "23", "29"), color=LAM, side=0.95, size=46), buff=1.1), r"with elliptic curves, and patterns in the primes", LAM),
                B.Panel(B.row(B.named(B.arrow(3.0, HEAD), r"one route", HEAD, 50), B.named(B.arrow(3.0, DATA), r"another, 2025", DATA, 50), buff=1.0), r"found twice, independently", DATA),
                B.Panel(B.row(pix.box(r"finitely generated rings", NO, 60), pix.cross(1.2), buff=0.8), r"so no process for any infinite one of these", NO),
            ])
        self.clear_scene()

    def rationals(self):
        self.ask(r"Hilbert's tenth problem over the rationals. \\ Decidable?", [r"yes", r"no", r"nobody knows"], 2,
                 say="Hilbert's tenth problem asks about integer solutions. Over the rationals, is it decidable?",
                 reveal="Nobody knows. It's one of the great open problems at the border of logic and number theory.")
        head = label(r"Still open: \ the rational numbers", font_size=32).to_edge(UP, buff=0.35)
        eq = MathTex(r"y^2 = x^3 - 2 \quad\text{over } \mathbb{Q}:\ \ (3, 5),\ \left(\tfrac{129}{100}, "
                     r"\tfrac{383}{1000}\right),\ \ldots", font_size=34, color=HEAD).next_to(head, DOWN, buff=0.45)
        lines = VGroup(
            label(r"over $\mathbb{Q}$ every equation in many unknowns is a question about rational points: \ "
                  r"\textbf{arithmetic geometry}", font_size=21, color=WHITE),
            label(r"if $\mathbb{Z}$ were Diophantine in $\mathbb{Q}$, \ the problem would be undecidable, \ as "
                  r"before", font_size=21, color=GREY_A),
            label(r"Mazur's conjecture \ (1992) \ would forbid that: \ rational points can't be that scattered",
                  font_size=21, color=LAM),
            label('Koenigsmann: universal definition; DIFFERENT $\\forall\\exists$ definition with one universal variable', font_size=21, color=DATA),
            label(r"so the full theory of $\mathbb{Q}$ is undecidable, \ but the purely existential part may not "
                  r"be: \ nobody knows", font_size=21, color=YES),
            label(r"the same question for \textbf{one} equation in \textbf{two} unknowns over $\mathbb{Z}$ is open "
                  r"too", font_size=21, color=HEAD),
        ).arrange(DOWN, buff=0.27).next_to(eq, DOWN, buff=0.45)
        with self.voiceover(
            "Hilbert's tenth over the rationals remains a separate question. <bookmark mark='a'/> The displayed rational points satisfy y squared equals x cubed minus two; their exact fraction identities can be checked directly. <bookmark mark='b'/> A Diophantine definition of integers in rationals would transfer integer undecidability. <bookmark mark='c'/> Mazur's topological conjecture would obstruct such a definition; it does not itself give a decision algorithm. <bookmark mark='d'/> Integers ARE first-order definable in rationals. Koenigsmann gives a universal definition, and a DIFFERENT forall-exists definition with only one universally quantified variable. These are distinct quantifier claims. <bookmark mark='e'/> Thus the full first-order theory is undecidable, while the purely existential polynomial-equation fragment remains open. <bookmark mark='f'/> General integer equations restricted to two unknowns present another unresolved decision question in the cited literature."
        ) as vo:
            self.play(FadeIn(head), FadeIn(eq))
            for mk, ln in zip("abcdef", lines):
                vo.wait_until(mk)
                self.play(FadeIn(ln, shift=UP * 0.1))
        self.wait(0.3)
        self.clear_scene()

    def unknowns(self):
        head = label(r"How small can an undecidable problem be?", font_size=32).to_edge(UP, buff=0.35)
        rows = [[r"Diophantine equations over $\mathbb{N}$", r"9 unknowns", r"1 unknown: \ decidable",
                 r"Matiyasevich; \ Jones \ (1982)"],
                [r"Diophantine equations over $\mathbb{Z}$", r"11 unknowns", r"2 unknowns: \ open", r"Sun \ (2021)"],
                [r"Post's dominoes", r"5 dominoes", r"2: \ decidable; \ 3, 4: \ open", r"Neary \ (2015)"],
                [r"universal Turing machines", '2 states, 3 symbols; nonstandard background', r"--", r"Wolfram's prize "
                 r"machine \ (Smith, 2007)"],
                [r"busy beaver independent of ZFC", r"432 states \ (claimed)", r"5: \ known", r"chapter 12; \ Part 1"],
                [r"matrix mortality", r"$3 \times 3$", '$2\\times2$: open in cited 2015 account', r"Paterson \ (1970)"]]
        tab = grid_table([r"problem", 'sufficient bound / model', r"below that", r"by"], rows,
                         widths=[4.2, 2.8, 3.0, 3.4], row_h=0.52, font_size=18, mono_cols=(),
                         colors=[[WHITE, NO, YES, GREY_A]] * len(rows))
        tab.next_to(head, DOWN, buff=0.45).set_x(0)
        note_ = label('compare constructions, decision results and verification status under their stated models',
                      font_size=22, color=HEAD).next_to(tab, DOWN, buff=0.45)
        with self.voiceover(
            "Small universality claims require model labels. <bookmark mark='a'/> The cited constructions give undecidability bounds of nine natural-number unknowns and eleven integer unknowns. These are sufficient bounds, not proved minimal counts. <bookmark mark='b'/> Neary's published theorem uses five dominoes. Smith's two-state three-symbol 2007 machine uses a nonstandard infinite-background convention; it is not ordinary blank-background universality. The smaller ZFC busy-beaver encoding is explicitly conditional on verification, and the matrix row records the cited mortality literature's scope. <bookmark mark='c'/> Gaps between sufficient constructions and decision results motivate research, but the models and evidence must remain visible."
        ) as vo:
            self.play(FadeIn(head))
            vo.wait_until("a")
            self.play(FadeIn(VGroup(*tab.cells[0])), FadeIn(tab.rule), FadeIn(VGroup(*tab.cells[1])),
                      FadeIn(VGroup(*tab.cells[2])))
            vo.wait_until("b")
            self.play(LaggedStart(*[FadeIn(VGroup(*r)) for r in tab.cells[3:]], lag_ratio=0.4), run_time=3.0)
            vo.wait_until("c")
            self.play(FadeIn(note_))
        self.wait(0.3)
        self.clear_scene()

    def open_(self):
        def domino(a, b):
            return VGroup(pix.box(rf"\texttt{{{a}}}", DATA, 56, w=1.5, h=1.15), pix.box(rf"\texttt{{{b}}}", LAM, 56, w=1.5, h=1.15)).arrange(DOWN, buff=0.05)
        with self.voiceover(
            "Five open problems from this part. <bookmark mark='a'/> Hilbert's tenth over the rationals. <bookmark mark='b'/> Post's problem for three or four dominoes. <bookmark mark='c'/> Convincing natural intermediate computably enumerable degrees, with naturalness understood informally. <bookmark mark='d'/> The exact point where set theory loses track of the busy beaver. <bookmark mark='e'/> And whether the Collatz conjecture, if true, can be proved from the ordinary axioms of arithmetic. <bookmark mark='f'/> This part's research problem takes the second, for three dominoes."
        ) as vo:
            B.storyboard(self, vo, "abcdef", [
                B.Panel(B.row(B.pic("light_bulb", 2.8), label("?", font_size=180, color=HEAD), buff=0.7), r"five open problems", HEAD),
                B.Panel(B.row(pix.math(r"p(\vec{x}) = 0,\ \ \vec{x} \in \mathbb{Q}", DATA, 130), pix.math("?", HEAD, 150), buff=0.5), r"Hilbert's tenth, for fractions", WHITE),
                B.Panel(B.row(*[domino(a, b) for a, b in (("ab", "a"), ("b", "ab"), ("a", "ba"))], pix.math("?", HEAD, 150), buff=0.4), r"Post's problem with three dominoes", WHITE),
                B.Panel(B.row(pix.box(r"decidable", YES, 56), pix.math("?", HEAD, 170), pix.box(r"halting", NO, 56), buff=0.8), r"something natural in between", WHITE),
                B.Panel(B.row(pix.math(r"S(n)", HEAD, 160), D.book(2.0, GREY_B), pix.math("?", HEAD, 150), buff=0.8), r"where does set theory lose the busy beaver?", WHITE),
                B.Panel(B.row(*[x for v in ("7", "22", "11", "34", r"\cdots", "1") for x in (pix.math(v, DATA if v != "1" else YES, 90), B.arrow(0.6))][:-1], buff=0.15), r"if Collatz is true, can we prove it?", WHITE),
                B.Panel(B.row(*[domino(a, b) for a, b in (("ab", "a"), ("b", "ab"), ("a", "ba"))], B.pic("clipboard", 2.2), buff=0.5), r"the research problem: three dominoes", GREY_A),
            ])
        self.clear_scene()
