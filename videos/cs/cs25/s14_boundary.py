from __future__ import annotations

from explainer import storyboard as B
from explainer.boards import picture
from explainer.industry import draw as D
from explainer.cs import *  # noqa: F403
from videos.cs.cs25.common import (fit_right, CTRL, DATA, HEAD, LAM, NO, PART, YES, grid_table, load, mono, words)

PRIMEGAME = ["17/91", "78/85", "19/51", "23/38", "29/33", "77/29", "95/23", "77/19", "1/17", "11/13", "13/11", "15/2",
             "1/7", "55/1"]


class Boundary(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.theories()
        self.algebra()
        self.fractran()
        self.collatz()

    def way_in(self):
        with self.voiceover(
            "There's a bottle of bleach under the sink, and a bottle of vinegar in the cupboard. <bookmark "
            "mark='a'/> You clean with one, and you cook with the other. <bookmark mark='b'/> Pour them together, "
            "and the fumes can poison you. <bookmark mark='c'/> Numbers have a mixture like that. With plus "
            "alone, a machine can settle every question. Then somebody pours in one more ordinary thing."
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(picture("bottle + bottle"), r"two ordinary bottles"),
                B.Panel(B.row(D.mop_bucket(2.2), B.say_('and'), D.burger(2.2), buff=0.7), r"safe on their own"),
                B.Panel(picture("explosion"), r"dangerous together"),
                B.Panel(B.row(B.say_(r'$+$', '#4CD98A', 190), B.say_(r'and ?', '#FF7A7A', 120), buff=0.8), r"plus is safe. Plus what?"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(13, r"Where decidability ends", r"How little does it take to be undecidable?", lit=(1929, 1972), extra=((1929, r"Presburger"), (1955, r"Novikov"), (1972, r"Conway")), part=PART, said="Chapter thirteen. Where decidability ends.")

    def theories(self):
        self.ask(r"Arithmetic with addition only (Presburger). \\ Decidable?", [r"yes", r"no"], 0,
                 say="Arithmetic with addition, but no multiplication. Is its truth decidable?",
                 reveal="Yes: Presburger, 1929. Add multiplication, and it's undecidable.")
        head = label(r"Which theories can a machine decide?", font_size=32).to_edge(UP, buff=0.35)
        rows = [[r"whole numbers with $+$", r"\textbf{decidable}", 'Presburger (1929); Fischer--Rabin: doubly exponential WORST CASE in formula length'],
                [r"real numbers with $+, \times, <$", r"\textbf{decidable}", r"Tarski \ (1948): \ so is Euclid's "
                 r"geometry; \ Collins \ (1975)"],
                [r"whole numbers with $+, \times$", r"undecidable", r"G\"odel, \ Church, \ Turing \ (1931--36)"],
                [r"rational numbers with $+, \times$", r"undecidable", r"Julia Robinson \ (1949): \ $\mathbb{Z}$ is "
                 r"definable inside $\mathbb{Q}$"],
                [r"just the \textbf{equations} over $\mathbb{Q}$", r"\textbf{open}", r"the frontier \ (chapter 15)"]]
        tab = grid_table([r"first-order truths about", r"status", r"by"], rows, widths=[4.6, 2.2, 6.2], row_h=0.58,
                         font_size=20, mono_cols=(), colors=[[WHITE, YES, GREY_A], [WHITE, YES, GREY_A],
                                                              [WHITE, NO, GREY_A], [WHITE, NO, GREY_A],
                                                              [WHITE, HEAD, GREY_A]])
        tab.next_to(head, DOWN, buff=0.45).set_x(0)
        notes = VGroup(
            label(r"multiplication is the dangerous ingredient: \ with it, \ numbers can encode computations",
                  font_size=22, color=DATA),
            label(r"the reals escape because they cannot single out the whole numbers", font_size=22, color=LAM),
        ).arrange(DOWN, buff=0.2).next_to(tab, DOWN, buff=0.45)
        with self.voiceover(
            
            
            "Where is the edge? <bookmark mark='a'/> Whole numbers with only plus: every statement can be settled "
            "by machine. Mojżesz Presburger showed that in 1929, though it can be terribly slow. <bookmark "
            "mark='b'/> The real numbers, with plus and times: settled too, by Alfred Tarski. <bookmark "
            "mark='c'/> Whole numbers, with plus and times: no machine can do it. Times was the ingredient. "
            "<bookmark mark='d'/> Fractions: impossible as well, because the whole numbers can be picked out from "
            "among them. <bookmark mark='e'/> And if you ask only whether an equation has a solution in "
            "fractions? Nobody knows. <bookmark mark='f'/> The real numbers escape for a surprising reason. In "
            "their language, you can't say: this one is whole."
        ) as vo:
            self.play(FadeIn(head), FadeIn(VGroup(*tab.cells[0])), FadeIn(tab.rule))
            for mk, r in zip("abcde", tab.cells[1:]):
                vo.wait_until(mk)
                self.play(FadeIn(VGroup(*r)))
            vo.wait_until("f")
            self.play(FadeIn(notes))
        self.wait(0.3)
        self.clear_scene()

    def algebra(self):
        head = label(r"Undecidable algebra", font_size=34).to_edge(UP, buff=0.35)
        gp = VGroup(
            label(r"\textbf{the word problem}", font_size=24, color=HEAD),
            MathTex(r"\langle\, a, b \;\mid\; aba^{-1}b^{-1} = 1,\ \ldots \,\rangle", font_size=32, color=WHITE),
            label(r"given finitely many generators and relations, \\ does a word equal 1?", font_size=20,
                  color=GREY_A),
            label(r"undecidable for groups \\ (Novikov 1955; \ Boone 1958)", font_size=20, color=NO),
            label(r"Dehn \ (1911) \ asked it, \\ for the groups of surfaces", font_size=18, color=GREY_A),
        ).arrange(DOWN, buff=0.22).shift(LEFT * 3.4 + DOWN * 0.2)
        mm = VGroup(
            label(r"\textbf{matrix mortality}", font_size=24, color=HEAD),
            MathTex(r"M_{i_1} M_{i_2} \cdots M_{i_k} \;=\; 0\ ?", font_size=32, color=WHITE),
            label(r"given a few $3 \times 3$ integer matrices, \\ does some product vanish?", font_size=20,
                  color=GREY_A),
            label(r"undecidable \ (Paterson 1970, \\ by encoding Post's dominoes)", font_size=20, color=NO),
            label('$2\\times2$: open in cited Neary (2015) discussion; dated status', font_size=18, color=YES),
        ).arrange(DOWN, buff=0.22).shift(RIGHT * 3.4 + DOWN * 0.2)
        div = DashedLine(UP * 2.4, DOWN * 2.8, color=GREY_D)
        with self.voiceover(
            "Undecidability also hides in pure algebra. <bookmark mark='a'/> Max Dehn asked in 1911: given a group by finitely many generators and relations, can you decide whether a word in the generators equals the identity? Pyotr Novikov in 1955 and William Boone in 1958 found groups where no algorithm can. <bookmark mark='b'/> Or take a handful of three-by-three integer matrices. Does some product of them, in some order, with repetition, give the zero matrix? Michael Paterson proved in 1970 that this is undecidable, by turning Post's dominoes into matrices. <bookmark mark='c'/> The cited Neary 2015 paper records unrestricted two-by-two integer mortality as open. This is a dated literature status, not a claimed new 2026 survey."
        ) as vo:
            self.play(FadeIn(head), Create(div))
            vo.wait_until("a")
            self.play(LaggedStart(*[FadeIn(x) for x in gp], lag_ratio=0.3), run_time=2.5)
            vo.wait_until("b")
            self.play(LaggedStart(*[FadeIn(x) for x in mm[:4]], lag_ratio=0.3), run_time=2.5)
            vo.wait_until("c")
            self.play(FadeIn(mm[4]))
        self.wait(0.3)
        self.clear_scene()

    def fractran(self):
        f = load("fractran")
        head = label(r"Conway's PRIMEGAME \ (1987)", font_size=34).to_edge(UP, buff=0.3)
        fr = VGroup(*[MathTex(rf"\tfrac{{{a.split('/')[0]}}}{{{a.split('/')[1]}}}", font_size=40, color=HEAD)
                      for a in PRIMEGAME]).arrange(RIGHT, buff=0.32).next_to(head, DOWN, buff=0.4)
        rule = label(r"start with $n = 2$. \ Repeatedly: \ multiply $n$ by the \textbf{first} fraction that gives a "
                     r"whole number", font_size=21, color=WHITE).next_to(fr, DOWN, buff=0.3)
        ps, st = f["primes"][:12], f["steps"][:12]
        rows = [[rf"$2^{{{p}}}$", words(s)] for p, s in zip(ps, st)]
        tab = grid_table([r"power of 2 reached", r"after step"], rows, widths=[2.8, 2.2], row_h=0.34, font_size=19,
                         mono_cols=(), colors=[[YES, DATA]] * len(rows))
        tab.next_to(rule, DOWN, buff=0.35).to_edge(LEFT, buff=1.0)
        notes = VGroup(
            flush('after POSITIVE steps, powers of 2 \\\\ have prime exponents, in order; initial $2^1$ excluded', font_size=21,
                  color=YES),
            flush(rf"our run: \ every prime up to {f['primes'][-1]} \\ in {words(f['steps'][-1])} steps", font_size=21,
                  color=GREY_A),
            flush(r"\textbf{FRACTRAN} is universal: \\ exponents of primes are registers, \\ fractions are rules", font_size=21,
                  color=HEAD),
            flush(r"so ``does this list of fractions \\ ever stop?'' \ is undecidable", font_size=21, color=NO),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.25).next_to(tab, RIGHT, buff=0.7).align_to(tab, UP)
        fit_right(notes)
        with self.voiceover(
            "John Conway invented the strangest programming language of all. <bookmark mark='a'/> A program is a list of fractions. Start with a POSITIVE INTEGER; repeatedly multiply it by the first fraction in the list that gives a whole number; stop when none does. <bookmark mark='b'/> This list, PRIMEGAME, starts from two. Record powers of two reached AFTER positive steps, excluding the initial two to the first power. After nineteen steps, four, which is two squared. After sixty-nine, eight. Then thirty-two, a hundred and twenty-eight, two to the eleven. <bookmark mark='c'/> The exponents are exactly the primes, in order. Our run reached every prime up to a hundred and twenty-seven in under three million steps. <bookmark mark='d'/> Why does this work? The exponents of the primes in n act as registers, and each fraction is an instruction that decrements some registers and increments others. That is Part 1's counter machine, and it is universal. <bookmark mark='e'/> So whether a list of fractions ever stops is undecidable."
        ) as vo:
            self.play(FadeIn(head))
            vo.wait_until("a")
            self.play(LaggedStart(*[FadeIn(x) for x in fr], lag_ratio=0.08), FadeIn(rule))
            vo.wait_until("b")
            self.play(FadeIn(VGroup(*tab.cells[0])), FadeIn(tab.rule),
                      LaggedStart(*[FadeIn(VGroup(*r)) for r in tab.cells[1:]], lag_ratio=0.2), run_time=3.0)
            for mk, n_ in zip("cde", [VGroup(notes[0], notes[1]), notes[2], notes[3]]):
                vo.wait_until(mk)
                self.play(FadeIn(n_))
        self.wait(0.3)
        self.clear_scene()

    def collatz(self):
        c = load("collatz")
        head = label(r"Collatz, \ on the boundary", font_size=34).to_edge(UP, buff=0.3)
        tr = c["traj27"]
        ax = Axes(x_range=[0, len(tr), 20], y_range=[0, 4.0, 1], x_length=6.2, y_length=3.8,
                  axis_config={"color": GREY_D, "include_numbers": False}).next_to(head, DOWN, buff=0.5).to_edge(
            LEFT, buff=0.9)
        pts = [ax.c2p(i, np.log10(v)) for i, v in enumerate(tr)]
        path = VMobject(color=HEAD, stroke_width=2.5).set_points_as_corners(pts)
        yt = VGroup(*[label(rf"$10^{k}$", font_size=15, color=GREY_A).next_to(ax.c2p(0, k), LEFT, buff=0.1)
                      for k in range(1, 4)])
        xl = label(rf"the {len(tr) - 1} steps from 27 to 1 \ (peak {max(tr):,})", font_size=18,
                   color=GREY_A).next_to(ax, DOWN, buff=0.15)
        rule = MathTex(r"n \mapsto \begin{cases} n/2 & n \text{ even} \\ 3n + 1 & n \text{ odd} \end{cases}",
                       font_size=32, color=WHITE)
        notes = VGroup(
            flush(rf"below a million, \ {c['longest_n']:,} takes longest: \\ {c['longest']} steps", font_size=20,
                  color=DATA),
            flush(rf"{c['peak_n']:,} climbs to \\ {c['peak']:,}", font_size=20, color=DATA),
            flush('this run: all positive starts below $10^6$ \\\\ complete lengths and peaks independently replayed', font_size=20, color=GREY_A),
            flush(r"Conway \ (1972): \ rules of the same shape, \\ ``$n \bmod m$ picks $a n + b$'', \\ can be "
                  r"\textbf{undecidable}", font_size=20, color=NO),
            flush('ordinary Collatz: true and provable, independent, or false? \\\\ no independence result is proved here',
                  font_size=20, color=YES),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.22)
        right = VGroup(rule, notes).arrange(DOWN, aligned_edge=LEFT, buff=0.35).next_to(ax, RIGHT, buff=0.5).align_to(
            ax, UP)
        fit_right(right)
        with self.voiceover(
            
            
            "Here's a question that lives right on the edge. <bookmark mark='a'/> Take a number. If it's even, "
            "halve it. If it's odd, triple it and add one. Twenty-seven climbs and falls for a hundred and eleven "
            "steps, and then it reaches one. Does every number? <bookmark mark='b'/> We tried every start below a "
            "million. The slowest is eight hundred and thirty-seven thousand, seven hundred and ninety-nine, with "
            "five hundred and twenty-four steps. <bookmark mark='c'/> They all arrive, which proves nothing about "
            "the next one. <bookmark mark='d'/> John Conway showed that rules of this same shape can run any "
            "program. So for the whole family, no method can always tell. <bookmark mark='e'/> For this one rule "
            "it may be true and provable, or true and beyond our axioms, or false. Nobody knows which."
        ) as vo:
            self.play(FadeIn(head), Create(ax), FadeIn(yt), FadeIn(rule))
            vo.wait_until("a")
            self.play(Create(path), FadeIn(xl), run_time=3.0)
            vo.wait_until("b")
            self.play(FadeIn(notes[0]), FadeIn(notes[1]))
            vo.wait_until("c")
            self.play(FadeIn(notes[2]))
            vo.wait_until("d")
            self.play(FadeIn(notes[3]))
            vo.wait_until("e")
            self.play(FadeIn(notes[4]))
        self.wait(0.3)
        self.clear_scene()
