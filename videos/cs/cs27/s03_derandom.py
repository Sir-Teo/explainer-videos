from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs27.common import (BG, CTRL, DATA, HEAD, LAM, NO, PART, YES, fit_right, grid_table, load, mono,
                                   words)


class Derandom(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.generator()
        self.identity()
        self.tradeoff()

    def way_in(self):
        with self.voiceover(
            "A magician shuffles the cards, and you'd swear the order was pure chance. In fact she knows every "
            "card. <bookmark mark='a'/> As long as nobody can spot the pattern, a fake shuffle does the job of a "
            "real one. <bookmark mark='b'/> So could a program run on fake coins, <bookmark mark='c'/> made by "
            "something too hard for it to see through? Then who needs luck?"
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(picture("four_cards > shuffle"), r"it looks like pure chance"),
                B.Panel(picture("eye > ?"), r"nobody spots the pattern"),
                B.Panel(picture("coin > laptop"), r"fake coins for a program"),
                B.Panel(picture("mask + dice"), r"who needs real luck?"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(2, r"Hardness against randomness", r"Could every coin be replaced by a hard function?", lit=(1988, 1997), extra=((1988, r"Nisan--Wigderson"), (1997, r"Impagliazzo--Wigderson")), part=PART, said="Chapter two. Hardness against randomness.")

    def generator(self):
        head = label(r"The Nisan--Wigderson generator", font_size=34).to_edge(UP, buff=0.3)
        seed = VGroup(*[Square(side_length=0.36, stroke_color=GREY_B, stroke_width=1.2,
                               fill_color=DATA if b else BG, fill_opacity=0.8)
                        for b in (1, 0, 1, 1, 0, 0, 1, 0, 1, 1, 1, 0)]).arrange(RIGHT, buff=0.04)
        seed.next_to(head, DOWN, buff=0.6).to_edge(LEFT, buff=1.0)
        sl = label(r"a short truly random seed \ ($O(\log n)$ bits)", font_size=19, color=DATA).next_to(seed, DOWN,
                                                                                                buff=0.12)
        sets = [(0, 1, 2, 3), (2, 4, 6, 8), (1, 5, 7, 10), (3, 6, 9, 11), (0, 5, 8, 11), (4, 7, 9, 10)]
        cols = [HEAD, YES, LAM, NO, CTRL, DATA]
        brackets = VGroup()
        outs = VGroup()
        for k, (S, col) in enumerate(zip(sets, cols)):
            marks = VGroup(*[Dot(seed[i].get_center() + DOWN * (0.75 + 0.4 * k), radius=0.05, color=col)
                             for i in S])
            box_ = RoundedRectangle(width=0.7, height=0.3, corner_radius=0.06, color=col).move_to(
                [seed.get_right()[0] + 0.7, marks[0].get_y(), 0])
            line = Line(marks[0].get_center(), box_.get_left(), stroke_width=1.2, color=col)
            fl = MathTex(r"f", font_size=22, color=col).move_to(box_)
            brackets.add(VGroup(line, marks, box_, fl))
            outs.add(Square(side_length=0.3, stroke_color=col, fill_color=col, fill_opacity=0.5))
        outs.arrange(RIGHT, buff=0.06).next_to(brackets, DOWN, buff=0.4).align_to(seed, LEFT)
        ol = label(r"many output bits \ (one per subset)", font_size=19, color=GREY_A).next_to(outs, DOWN, buff=0.12)
        lines = VGroup(
            label(r"apply a \textbf{hard} function $f$ to many overlapping subsets of the seed", font_size=21,
                  color=WHITE),
            label(r"the subsets share few bits \ (a combinatorial \textbf{design})", font_size=21, color=GREY_A),
            flush(r"if a small circuit could tell the output from coins, \\ it could be turned into a small circuit "
                  r"\textbf{computing} $f$", font_size=21, color=NO),
            flush(r"so: \ hard functions make good generators; \\ try all $\mathrm{poly}(n)$ seeds and take the "
                  r"majority", font_size=21, color=YES),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.32).next_to(seed, RIGHT, buff=1.6).align_to(seed, UP)
        fit_right(lines)
        with self.voiceover(
            
            "Here's how to make fake coins. Noam Nisan and Avi Wigderson found the recipe. <bookmark mark='a'/> "
            "Start with a few real random bits, the seed. Pick many overlapping groups of them, and feed each "
            "group to a function that's very hard to compute. Each answer is one fake coin. <bookmark mark='b'/> "
            "The fakes only have to fool programs of a certain size. <bookmark mark='c'/> Suppose a small program "
            "could tell them from real coins. Then you could turn it into a small program for the hard function, "
            "and there isn't one. <bookmark mark='d'/> And the seed is so short that you can try every seed there "
            "is, and take a vote. No luck needed at all, if functions that hard exist."
        ) as vo:
            self.play(FadeIn(head), FadeIn(seed), FadeIn(sl))
            vo.wait_until("a")
            self.play(LaggedStart(*[FadeIn(b) for b in brackets], lag_ratio=0.2), FadeIn(outs), FadeIn(ol),
                      FadeIn(lines[0]), run_time=3.0)
            for mk, ln in zip("bcd", lines[1:]):
                vo.wait_until(mk)
                self.play(FadeIn(ln, shift=UP * 0.1))
        self.wait(0.3)
        self.clear_scene()

    def identity(self):
        self.ask(r"Two polynomial expressions of degree $d$ differ. \\ A random point from a field of size $q$ fools you with probability...",
                 [r"about $1/2$", r"at most $d/q$"], 1,
                 say="Two polynomial expressions of degree d are different. You test them at one random point. How often can they agree there?",
                 reveal="At most d over q: the Schwartz-Zippel lemma. Nobody knows how to do it without the coin.")
        d = load("pit")
        head = label('General circuit PIT; a known identity as an example', font_size=34).to_edge(UP, buff=0.3)
        eq = MathTex(r"\det \begin{pmatrix} 1 & x_1 & x_1^2 & \cdots \\ 1 & x_2 & x_2^2 & \cdots \\ \vdots & & & "
                     r"\ddots \end{pmatrix} \;\overset{?}{=}\; \prod_{i < j} (x_j - x_i)", font_size=34, color=WHITE)
        eq.next_to(head, DOWN, buff=0.35)
        rows = [[words(r["p"]), f"{r['true_pass'] * 100:.0f}\\%",
                 f"{r['false_pass'] * 100:.2f}\\%", f"{r['bound'] * 100:.2f}\\%"] for r in d["rows"]]
        tab = grid_table([r"field size $p$", r"true identity passes", r"false identity passes",
                          r"bound $d/p$"], rows, widths=[2.4, 3.4, 3.4, 2.4], row_h=0.42, font_size=20,
                         mono_cols=(), colors=[[WHITE, YES, NO, GREY_A]] * len(rows))
        tab.next_to(eq, DOWN, buff=0.35).set_x(0)
        tl = label(rf"$n = {d['n']}$ variables, \ {words(d['trials'])} random points per row; \ the false identity "
                   r"has $(x_2 + x_1)$ in place of $(x_2 - x_1)$", font_size=18, color=GREY_A).next_to(
            tab, DOWN, buff=0.22)
        lines = VGroup(
            label(rf"expanding the determinant: \ {words(d['terms'])} terms; \ one random test: "
                  rf"{d['rows'][-1]['seconds'] * 1e6:.0f} $\mu$s", font_size=21, color=WHITE),
            label(r"\textbf{Schwartz--Zippel}: \ a nonzero polynomial of degree $d$ vanishes at a random point with "
                  r"probability $\le d/p$", font_size=21, color=HEAD),
            label('general arithmetic-circuit PIT: randomized; deterministic polynomial time remains open', font_size=21,
                  color=NO),
        ).arrange(DOWN, buff=0.2).next_to(tl, DOWN, buff=0.3)
        with self.voiceover(
            
            "Here's a job where luck works wonders. Are two enormous formulas really the same? <bookmark "
            "mark='a'/> Don't multiply them out. Put in random numbers, and compare the two results. These are "
            "our timings. <bookmark mark='b'/> If the formulas differ, they can agree by accident, but rarely. "
            "The chance is at most the degree divided by the number of values you choose from. <bookmark "
            "mark='c'/> <bookmark mark='d'/> Without random numbers, nobody knows a fast method for formulas in "
            "general. This one has an ordinary proof, but that's a special case."
        ) as vo:
            self.play(FadeIn(head), Write(eq))
            vo.wait_until("a")
            self.play(FadeIn(lines[0]))
            vo.wait_until("b")
            self.play(FadeIn(VGroup(*tab.cells[0])), FadeIn(tab.rule), FadeIn(tl), FadeIn(lines[1]))
            vo.wait_until("c")
            self.play(LaggedStart(*[FadeIn(VGroup(*r)) for r in tab.cells[1:]], lag_ratio=0.3), run_time=2.5)
            vo.wait_until("d")
            self.play(FadeIn(lines[2]))
        self.wait(0.3)
        self.clear_scene()

    def tradeoff(self):
        with self.voiceover(
            
            "So hardness and luck are tied together. <bookmark mark='a'/> Impagliazzo and Wigderson proved this: "
            "if one problem solvable in exponential time truly needs exponentially large circuits, then P equals "
            "BPP. Coins add nothing. <bookmark mark='b'/> That asks for more than P and NP being different. "
            "<bookmark mark='c'/> And it works backwards too. Kabanets and Impagliazzo showed that testing "
            "formulas without luck would prove new things about hardness. <bookmark mark='d'/> These are links "
            "between particular problems, and they don't make the two questions the same. <bookmark mark='e'/> "
            "One famous test has already lost its coins. Since 2002 we can check whether a number is prime "
            "without any. <bookmark mark='f'/> In practice the coins stay, because they're faster."
        ) as vo:
            B.storyboard(self, vo, "abcdef", [
                B.Panel(B.row(B.pic("dumbbell", 2.2), label("or", font_size=80, color=GREY_B), B.pic("dice", 2.4), buff=1.0), r"either hardness or randomness", HEAD),
                B.Panel(B.row(pix.box(r"needs $2^{\Omega(n)}$ gates", NO, 60), B.arrow(), pix.math(r"\mathrm{P} = \mathrm{BPP}", YES, 130), buff=0.6), r"one hard problem, and coins add nothing", HEAD),
                B.Panel(B.row(pix.math(r"\mathrm{P} \ne \mathrm{NP}", GREY_B, 120), B.crossed(B.arrow(1.6)), pix.math(r"\mathrm{P} = \mathrm{BPP}", YES, 120), buff=0.6), r"it asks for more than P $\neq$ NP", YES),
                B.Panel(B.row(pix.box(r"test identities, no coins", DATA, 52), B.arrow(), pix.box(r"new circuit bounds", NO, 52), buff=0.5), r"and backwards: less luck proves hardness", NO),
                B.Panel(B.row(pix.box(r"some bounds", NO, 56), pix.over(B.arrow(1.6), B.arrow(1.6).rotate(PI), buff=0.3), pix.box(r"some coins removed", DATA, 56), buff=0.5), r"links, not an equivalence", DATA),
                B.Panel(B.row(pix.math(r"n \text{ prime?}", LAM, 130), B.crossed(B.pic("dice", 2.2)), pix.tick(1.2), buff=0.9), r"primality: no coins needed since AKS, 2002", LAM),
                B.Panel(B.row(B.pic("dice", 2.6), B.pic("gauge_face", 2.2), buff=1.4), r"in practice the coins stay: they are fast", GREY_A),
            ])
        self.clear_scene()
