from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

import math

from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs27.common import (BG, CTRL, DATA, HEAD, LAM, NO, PART, YES, fit_right, grid_table, load, mono, words)


class Counting(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.sharp()
        self.permanent()
        self.toda()

    def way_in(self):
        with self.voiceover(
            "Twenty dancers stand on each side of a hall, and each will dance with some of the others but not "
            "all. Can everyone have a partner at once? You can work that out quickly. <bookmark mark='a'/> Now a "
            "new question. In how many different ways? <bookmark mark='b'/> It sounds like the same puzzle, with "
            "a little more bookkeeping. <bookmark mark='c'/> It isn't. Why should counting be so much harder than "
            "finding?"
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(picture("person + person"), r"can everyone have a partner?"),
                B.Panel(B.row(D.person(2.0),D.person(2.0),B.say_(r"$\times$ ?","#FFD166",120),buff=0.6), r"in how many ways?"),
                B.Panel(picture("clipboard"), r"just some bookkeeping?"),
                B.Panel(picture("scales"), r"counting is harder"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(13, r"Counting", r"Is counting solutions harder than finding one?", lit=(1979, 2004), extra=((1979, r"Valiant: \ \#P"), (1991, r"Toda"), (2004, r"Jerrum--Sinclair--Vigoda")), part=PART, said="Chapter thirteen. Counting.")

    def sharp(self):
        head = label(r"\#P: \ how many certificates?", font_size=34).to_edge(UP, buff=0.3)
        perm = MathTex(r"\mathrm{perm}(A) = \sum_{\sigma} \prod_{i=1}^{n} a_{i, \sigma(i)}", font_size=40,
                       color=HEAD)
        det = MathTex(r"\det(A) = \sum_{\sigma} \mathrm{sgn}(\sigma) \prod_{i=1}^{n} a_{i, \sigma(i)}", font_size=40,
                      color=DATA)
        forms = VGroup(det, perm).arrange(DOWN, buff=0.35).next_to(head, DOWN, buff=0.45)
        sign = SurroundingRectangle(det[0][9:15], color=YES, buff=0.06)
        lines = VGroup(
            label(r"\#P \ (Valiant, 1979): \ count the accepting certificates of an NP verifier", font_size=22,
                  color=WHITE),
            label(r"\#SAT: \ how many satisfying assignments? \ \ (chapter 6 counted them with sum-check)",
                  font_size=22, color=GREY_A),
            label(r"the two formulas differ only by a \textbf{sign}", font_size=22, color=YES),
            label(r"the determinant: \ Gaussian elimination, \ $O(n^3)$", font_size=22, color=DATA),
            label(r"the permanent of a 0/1 matrix counts the \textbf{perfect matchings} of a bipartite graph",
                  font_size=22, color=HEAD),
            label(r"Valiant: \ the permanent is \textbf{\#P-complete}, \ though deciding if a matching exists is "
                  r"in P \ (Part 18)", font_size=22, color=NO),
        ).arrange(DOWN, buff=0.24).next_to(forms, DOWN, buff=0.45)
        with self.voiceover(
            
            "NP asks: is there an answer? Now ask: how many? <bookmark mark='a'/> That makes a new class, called "
            "sharp P. <bookmark mark='b'/> Here are two formulas on a table of numbers. They're the same, except "
            "that one has some minus signs. <bookmark mark='c'/> The one with the signs is the determinant, and "
            "computers work it out quickly. <bookmark mark='d'/> The one without is the permanent, and for a "
            "table of zeros and ones it counts the ways to pair up our dancers. <bookmark mark='e'/> Leslie "
            "Valiant proved that this is as hard as any counting problem there is, even though it's easy to say "
            "whether one pairing exists. Take away the minus signs, and it goes from easy to hopeless. <bookmark "
            "mark='f'/>"
        ) as vo:
            self.play(FadeIn(head))
            vo.wait_until("a")
            self.play(FadeIn(lines[0]))
            vo.wait_until("b")
            self.play(FadeIn(lines[1]))
            vo.wait_until("c")
            self.play(Write(det), Write(perm))
            self.play(Create(sign), FadeIn(lines[2]))
            vo.wait_until("d")
            self.play(FadeIn(lines[3]))
            vo.wait_until("e")
            self.play(FadeIn(lines[4]))
            vo.wait_until("f")
            self.play(FadeIn(lines[5]))
        self.wait(0.3)
        self.clear_scene()

    def permanent(self):
        self.ask(r"Determinant and permanent differ only in signs. \\ Which is easy?", [r"both",
                 r"only the determinant", r"neither"], 1,
                 say="The determinant and the permanent differ only in their signs. Which can be computed in polynomial time?",
                 reveal="Only the determinant. The permanent is sharp-P-hard, as Valiant proved.")
        d = load("permanent")
        head = label(r"Permanent against determinant, \ measured", font_size=32).to_edge(UP, buff=0.3)
        ax = Axes(x_range=[7, 21, 2], y_range=[0, 6, 1], x_length=6.0, y_length=4.0,
                  axis_config={"color": GREY_D, "include_numbers": False}).next_to(head, DOWN, buff=0.6).to_edge(
            LEFT, buff=1.0)
        xt = VGroup(*[label(str(x), font_size=15, color=GREY_A).next_to(ax.c2p(x, 0), DOWN, buff=0.08)
                      for x in (8, 12, 16, 20)])
        yt = VGroup(*[label(t, font_size=15, color=GREY_A).next_to(ax.c2p(7, y + 5), LEFT, buff=0.08)
                      for y, t in ((-4, r"0.1 ms"), (-3, r"1 ms"), (-2, r"10 ms"), (-1, r"0.1 s"), (0, r"1 s"))])
        xl = label(r"matrix size $n$", font_size=17, color=GREY_A).next_to(ax, DOWN, buff=0.35)
        def lg(t):
            return math.log10(t) + 5
        pp = VGroup(*[Dot(ax.c2p(r["n"], lg(r["perm_s"])), radius=0.07, color=HEAD) for r in d["rows"]])
        dp = VGroup(*[Dot(ax.c2p(r["n"], lg(r["det_s"])), radius=0.07, color=DATA) for r in d["rows"]])
        pl = VMobject(color=HEAD, stroke_width=2).set_points_as_corners([p.get_center() for p in pp])
        dl = VMobject(color=DATA, stroke_width=2).set_points_as_corners([p.get_center() for p in dp])
        lp = label(r"permanent \ (Ryser)", font_size=18, color=HEAD).next_to(pp[-1], UP, buff=0.15).shift(LEFT * 0.6)
        ld = label(r"determinant \ (Bareiss)", font_size=18, color=DATA).next_to(dp[-1], UP, buff=0.15).shift(
            LEFT * 0.8)
        last = d["rows"][-1]
        big = {r["n"]: r["det_s"] for r in d["det_big"]}
        notes = VGroup(
            label(r"random 0/1 matrices, \ exact integer arithmetic", font_size=20, color=GREY_A),
            label('Ryser: subset inclusion--exclusion, $O(n2^n)$ integer arithmetic operations',
                  font_size=20, color=HEAD),
            flush(rf"$n = {last['n']}$: \ {words(last['perm'])} \\ perfect matchings, \ in {last['perm_s']:.1f} s",
                  font_size=20, color=HEAD),
            flush(rf"the determinant: \ {last['det_s'] * 1000:.2f} ms; \\ at $n = 200$, \ {big[200]:.2f} s",
                  font_size=20, color=DATA),
            label('30 actual call intervals per matrix; medians on this host; arithmetic bit costs matter', font_size=20, color=NO),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.3).next_to(ax, RIGHT, buff=0.7).align_to(ax, UP)
        fit_right(notes)
        with self.voiceover(
            
            "Here are both, on the same random tables. <bookmark mark='a'/> The best general method for the "
            "permanent goes through every subset, so one more row doubles the work. <bookmark mark='b'/> This is "
            "the exact number of pairings for twenty dancers on each side. <bookmark mark='c'/> The determinant "
            "of a table ten times as big in each direction is done before you've noticed. We checked every one of "
            "these numbers a second way. <bookmark mark='d'/>"
        ) as vo:
            self.play(FadeIn(head), Create(ax), FadeIn(xt), FadeIn(yt), FadeIn(xl), FadeIn(notes[0]))
            vo.wait_until("a")
            self.play(FadeIn(notes[1]), LaggedStart(*[FadeIn(p) for p in pp], lag_ratio=0.15), Create(pl),
                      FadeIn(lp))
            vo.wait_until("b")
            self.play(FadeIn(notes[2]))
            vo.wait_until("c")
            self.play(LaggedStart(*[FadeIn(p) for p in dp], lag_ratio=0.15), Create(dl), FadeIn(ld),
                      FadeIn(notes[3]))
            vo.wait_until("d")
            self.play(FadeIn(notes[4]))
        self.wait(0.3)
        self.clear_scene()

    def toda(self):
        def match():
            return pix.graph({(i, j): (1.5 * i, 1.4 * j) for i in range(4) for j in range(2)}, [((i, j), (i + 1, j)) for i in range(3) for j in range(2)] + [((i, 0), (i, 1)) for i in range(4)],
                             names={(i, j): "" for i in range(4) for j in range(2)}, hot=[((0, 0), (0, 1)), ((1, 0), (2, 0)), ((1, 1), (2, 1)), ((3, 0), (3, 1))], hue=LAM, r=0.3)
        with self.voiceover(
            
            "How strong is counting? <bookmark mark='a'/> Very. Seinosuke Toda proved that if you could count "
            "answers, you could solve every problem in that whole tower of classes. <bookmark mark='b'/> And "
            "having one answer doesn't make a puzzle easy. Valiant and Vazirani showed how to take a SAT formula "
            "and, with a little luck, leave just one solution standing. <bookmark mark='c'/> Rough counting is "
            "easier than exact counting. Larry Stockmeyer showed that help with NP questions is enough. <bookmark "
            "mark='d'/> And for the dancers you need no such help. Jerrum, Sinclair and Vigoda get as close as "
            "you like by wandering at random from one pairing to the next. <bookmark mark='e'/> So good sampling "
            "gives you good counting. <bookmark mark='f'/> And if the network can be drawn flat, without "
            "crossings, you can even count exactly."
        ) as vo:
            B.storyboard(self, vo, "abcdef", [
                B.Panel(B.row(pix.math(r"\#", HEAD, 260), label("?", font_size=170, color=HEAD), buff=0.8), r"how powerful is counting?", HEAD),
                B.Panel(pix.math(r"\mathrm{PH} \subseteq \mathrm{P}^{\#\mathrm{P}}", HEAD, 190), r"Toda: counting contains the whole hierarchy", HEAD),
                B.Panel(B.row(pix.grid(["001010", "100100", "010001", "001100"], on=DATA, side=0.6), B.arrow(), pix.grid(["000000", "000100", "000000", "000000"], on=YES, side=0.6), buff=0.8), r"random constraints leave a single solution", DATA),
                B.Panel(B.row(pix.mono("1,048,576", GREY_B, 66), label(r"$\approx$", font_size=120, color=YES), pix.math(r"(1 \pm \varepsilon) \cdot 2^{20}", YES, 80), buff=0.5), r"Stockmeyer: close counts, given an NP oracle", WHITE),
                B.Panel(B.row(pix.math(r"\mathrm{perm}(A),\; A \ge 0", YES, 110), B.pic("random_walk", 2.4), buff=0.9), r"the permanent, approximated by sampling", YES),
                B.Panel(B.row(B.pic("random_walk", 2.4), label("=", font_size=130), pix.math(r"\#", DATA, 200), buff=1.0), r"sampling and counting, one problem", GREY_A),
                B.Panel(match(), r"flat graphs: matchings counted exactly", LAM),
            ])
        self.clear_scene()
