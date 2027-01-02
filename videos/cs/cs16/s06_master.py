from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

import numpy as np

from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs16.common import (CODE, COST, CTRL, DATA, FUNC, HEAD, LAM, NO, PART, YES, grid_table, load, mono)


def level_bars(levels, color, W=3.2, H=0.24, gap=0.06, maxv=None):
    """Each level's total cost as a horizontal bar: the geometry of the three cases."""
    mx = maxv or max(levels)
    g = VGroup()
    for k, v in enumerate(levels):
        w = max(W * v / mx, 0.03)
        g.add(Rectangle(width=w, height=H, stroke_width=0, fill_color=color, fill_opacity=0.85).move_to(
            [w / 2, -k * (H + gap), 0]))
    return g


class Master(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.theorem()
        self.geometry()
        self.proof()
        self.examples()

    def way_in(self):
        with self.voiceover(
            "A boss gets a big job, and hands parts of it to helpers. They have helpers of their own, and so on "
            "down. <bookmark mark='a'/> Everyone also works a little, splitting and joining. <bookmark mark='b'/> "
            "So who works hardest? The boss at the top? The crowd at the bottom? <bookmark mark='c'/> Or does "
            "every floor of the building do the same?"
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(pix.tree(('', ('', '', ''), ('', '', '')), dx=1.4, dy=1.3, r=0.38), r"the work goes down"),
                B.Panel(picture("puzzle"), r"split it up, put it together"),
                B.Panel(B.row(B.people(1), B.say_(r'or', '#FFFFFF', 70), B.people(12, cols=6), B.say_(r'?', '#FFFFFF', 150), buff=0.6), r"the top, or the bottom?"),
                B.Panel(picture("office_tower"), r"or every floor the same?"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(5, r"The master theorem", r"Can one rule solve every divide-and-conquer?", lit=(1980,), extra=((1980, r"Bentley, Haken and Saxe"),), part=PART, said="Chapter five. The master theorem.")

    def theorem(self):
        self.ask(r"$T(n) = 8\,T(n/2) + n^2$. \\ It grows like...", [r"$n^2$", r"$n^2 \log n$", r"$n^3$"], 2,
                 say="Eight subproblems of half the size, plus n squared work. How does it grow?",
                 reveal="Like n cubed: the leaves dominate, the first case of the master theorem.")
        head = label(r"$T(n) = a\,T(n/b) + f(n)$", font_size=36).to_edge(UP, buff=0.3)
        crit = MathTex(r"\text{compare } f(n) \text{ with } n^{\log_b a} \text{, the number of leaves}",
                       font_size=30, color=GREY_A).next_to(head, DOWN, buff=0.45)
        cases = VGroup(
            VGroup(label(r"\textbf{1.} \ $f(n) = O(n^{\log_b a - \varepsilon})$", font_size=24, color=NO),
                   MathTex(r"T(n) = \Theta(n^{\log_b a})", font_size=28, color=NO),
                   label(r"the leaves dominate", font_size=20, color=GREY_B)).arrange(DOWN, buff=0.1),
            VGroup(label(r"\textbf{2.} \ $f(n) = \Theta(n^{\log_b a})$", font_size=24, color=YES),
                   MathTex(r"T(n) = \Theta(n^{\log_b a} \log n)", font_size=28, color=YES),
                   label(r"every level the same", font_size=20, color=GREY_B)).arrange(DOWN, buff=0.1),
            VGroup(label(r"\textbf{3.} \ $f(n) = \Omega(n^{\log_b a + \varepsilon})$", font_size=24, color=CTRL),
                   MathTex(r"T(n) = \Theta(f(n))", font_size=28, color=CTRL),
                   label(r"the root dominates \ (if $a f(n/b) \le c f(n)$, $c < 1$)", font_size=20,
                         color=GREY_B)).arrange(DOWN, buff=0.1),
        ).arrange(RIGHT, buff=0.6).next_to(crit, DOWN, buff=0.6)
        if cases.width > 13.2:
            cases.scale_to_fit_width(13.2)
        note = label(r"$a\ge1$, $b>1$; positive constant base, nonnegative toll; case 3 needs the shown regularity", font_size=19,
                     color=GREY_B).to_edge(DOWN, buff=0.5)
        with self.voiceover(
            "Most divide-and-conquer algorithms split a problem of size n into a pieces of size n over b, and spend "
            "f of n splitting and combining. <bookmark mark='a'/> The recursion tree has n to the log base b of a "
            "leaves, and everything depends on how f compares with that number. <bookmark mark='b'/> If f grows "
            "polynomially slower, the leaves dominate and T is Theta of the number of leaves. <bookmark mark='c'/> "
            "If f matches it, every level costs the same, and T picks up a log factor: that was merge sort. "
            "<bookmark mark='d'/> If f grows polynomially faster, and shrinks geometrically down the tree, the root "
            "dominates and T is just Theta of f. Bentley, Haken and Saxe gave the general form in 1980."
        ) as vo:
            self.play(FadeIn(head))
            vo.wait_until("a")
            self.play(FadeIn(crit))
            for mk, c in zip("bcd", cases):
                vo.wait_until(mk)
                self.play(FadeIn(c, shift=UP * 0.1))
            self.play(FadeIn(note))
        self.wait(0.3)
        self.clear_scene()

    def geometry(self):
        d = load("master")
        head = label(r"The three shapes", font_size=34).to_edge(UP, buff=0.3)
        pick = {c["name"]: c for c in d["cases"]}
        trio = [("Karatsuba", NO, r"$3T(n/2) + n$: \ levels grow by $3/2$"),
                ("merge sort", YES, r"$2T(n/2) + n$: \ levels equal"),
                ("a heavy combine", CTRL, r"$2T(n/2) + n^2$: \ levels shrink by $1/2$")]
        cols = VGroup()
        for name, col, cap in trio:
            lv = pick[name]["levels"][:9]
            bars = level_bars(lv, col)
            t = label(cap, font_size=19, color=col)
            s = MathTex(pick[name]["sol"], font_size=26, color=col)
            cols.add(VGroup(t, bars, s).arrange(DOWN, buff=0.3))
        cols.arrange(RIGHT, buff=0.7, aligned_edge=UP).next_to(head, DOWN, buff=0.5)
        if cols.width > 13:
            cols.scale_to_fit_width(13)
        note = label(r"first nine levels shown, root at top; total work per level, $n=1024$", font_size=19,
                     color=GREY_B).to_edge(DOWN, buff=0.45)
        with self.voiceover(
            "Here are the three cases as pictures. Each bar is the total work of one level of the recursion tree, "
            "root at the top. <bookmark mark='a'/> Karatsuba's multiplication, three half-size products and linear "
            "work: each level costs one and a half times the one above. The sum is dominated by the bottom, the "
            "leaves, and the answer is n to the log base two of three, about n to the one point five eight. "
            "<bookmark mark='b'/> Merge sort: every level the same, so the sum is a level times the number of "
            "levels. <bookmark mark='c'/> And a combine step that costs n squared: each level is half the one "
            "above, a geometric series, so the root's n squared is the whole answer, up to a factor of two."
        ) as vo:
            self.play(FadeIn(head), FadeIn(note), FadeIn(cols[0]))
            vo.wait_until("a")
            self.play(Indicate(cols[0], color=NO))
            for mk, c in zip("bc", cols[1:]):
                vo.wait_until(mk)
                self.play(FadeIn(c[0]), LaggedStart(*[GrowFromEdge(b, LEFT) for b in c[1]], lag_ratio=0.1),
                          FadeIn(c[2]), run_time=2)
        self.wait(0.3)
        self.clear_scene()

    def proof(self):
        def levels(r, color, n=5):
            v = [r ** k for k in range(n)]
            return VGroup(*[Rectangle(width=3.2 * x / max(v), height=0.38, stroke_width=0, fill_color=color, fill_opacity=0.9) for x in v]).arrange(DOWN, buff=0.14)
        with self.voiceover(
            (
            
            "Why just those three? <bookmark mark='a'/> Look at level j of the tree. There are a to the j pieces, "
            "and each costs f of n over b to the j. <bookmark mark='b'/> If f is a power, n to the c, then each "
            "level costs a fixed number times the level above. That number is a over b to the c. <bookmark "
            "mark='c'/> If it's more than one, the work grows on the way down, and the bottom wins. If it's "
            "exactly one, all levels are equal. If it's less than one, the work shrinks, and the top wins. "
            "<bookmark mark='d'/> And it's more than one just when c is less than log base b of a. That's the "
            "whole theorem, in one number."
        )
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(pix.tree(("", ("", "", ""), ("", "", "")), dx=1.4, dy=1.3, color=LAM, r=0.35), r"why there are three cases", HEAD),
                B.Panel(B.row(pix.math(r"a^j", LAM, 130), label(r"$\times$", font_size=100), pix.math(r"f\!\left(\frac{n}{b^j}\right)", DATA, 130), buff=0.5), r"level $j$: this many pieces, each this size", GREY_B),
                B.Panel(pix.math((("r", HEAD), ("\\;=\\;", GREY_A), ("\\frac{a}{b^{c}}", HEAD)), 220), r"each level is $r$ times the one above", GREY_A),
                B.Panel(B.row(*[B.named(levels(q, c), t, c, 48) for q, c, t in ((1.6, NO, r"$r > 1$: leaves"), (1.0, YES, r"$r = 1$: all equal"), (0.62, CTRL, r"$r < 1$: root"))], buff=1.1), r"so one end wins, or neither", HEAD),
                B.Panel(pix.math(r"r > 1 \iff c < \log_b a", HEAD, 150), r"which is what the theorem says", HEAD),
            ])
        self.clear_scene()

    def examples(self):
        d = load("master")
        head = label(r"Five recurrences, \ one rule", font_size=34).to_edge(UP, buff=0.3)
        rows = [[c["name"], f"${c['rec']}$", str(c["case"]), f"${c['sol']}$"] for c in d["cases"]]
        tab = grid_table([r"algorithm", r"recurrence", r"case", r"solution"], rows, widths=[2.6, 4.0, 1.2, 4.0],
                         row_h=0.55, font_size=20, mono_cols=()).next_to(head, DOWN, buff=0.45)
        exponents = MathTex(rf"\log_2 3\approx{math.log2(3):.3f},\quad\log_2 7\approx{math.log2(7):.3f}",
                            font_size=23, color=GREY_B).next_to(tab, DOWN, buff=0.22)
        ab = d["akra_bazzi"]
        akra = VGroup(
            label(r"uneven splits: \ Akra--Bazzi \ (1998)", font_size=22, color=LAM),
            MathTex(r"T(n)=T(\lfloor n/3\rfloor)+T(n-\lfloor n/3\rfloor)+n", font_size=28),
            label(rf"$T(n)=n$ for $n\le2$; \ computed $T(n)/(n\lg n)$ \ = {ab[2]['ratio']:.3f}, \ {ab[4]['ratio']:.3f}, \ "
                  rf"{ab[5]['ratio']:.3f} \ at $10^3, 10^5, 10^6$: \ settling to a constant", font_size=20,
                  color=GREY_A),
        ).arrange(DOWN, buff=0.15).next_to(exponents, DOWN, buff=0.35)
        with self.voiceover(
            (
            
            "Here it is at work. <bookmark mark='a'/> Binary search and merge sort are the even kind. Karatsuba's "
            "and Strassen's multiplications do most of their work at the bottom. The last one does it at the top. "
            "<bookmark mark='b'/> And what if the pieces aren't the same size, a third and two thirds, say? The "
            "theorem doesn't cover that, but a later one by Mohamad Akra and Louay Bazzi does. We worked this one "
            "out number by number, and compared it with n log n. The ratio settles down, just as their theorem "
            "says it should."
        )
        ) as vo:
            self.play(FadeIn(head))
            vo.wait_until("a")
            self.play(FadeIn(tab), FadeIn(exponents))
            vo.wait_until("b")
            self.play(FadeIn(akra))
        self.wait(0.3)
        self.clear_scene()
