from __future__ import annotations

import math

import numpy as np

from explainer import storyboard as B
from explainer.boards import picture
from explainer.cs import pics as pix
from explainer.cs import *  # noqa: F403
from videos.cs.cs2.common import COST, CTRL, DATA, FUNC, HEAD, INF, NO, PART, YES, fmt, load


class Counting(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.rules()
        self.choose()
        self.pascal()
        self.sierpinski()

    def way_in(self):
        with self.voiceover(
            "A bicycle lock has three little wheels, each with ten digits. <bookmark mark='a'/> A thief who tries "
            "one number a second needs about a quarter of an hour. <bookmark mark='b'/> Add one more wheel, and "
            "the thief needs almost three hours. <bookmark mark='c'/> One wheel costs you a moment, and costs the "
            "thief ten times as long. That bargain is why your passwords work, and it starts with learning to "
            "count."
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(B.row(B.pic('lock', 2.6), pix.cells((7, 0, 4), side=1.2, size=70), buff=0.9), r"three wheels"),
                B.Panel(B.row(B.say_(r'1{,}000', '#FF7A7A', 130), B.arrow(), B.pic('clock', 2.2), buff=0.7), r"a quarter of an hour"),
                B.Panel(B.row(pix.cells((7, 0, 4, 2), side=1.2, size=70), B.arrow(), B.say_(r'10{,}000', '#4CD98A', 120), buff=0.7), r"almost three hours"),
                B.Panel(B.row(B.say_(r'$+1$', '#5AC8FA', 140), B.arrow(), B.say_(r'$\times 10$', '#FFD166', 140), buff=0.8), r"one more wheel, ten times the work"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(8, r"Counting", r"How many ways are there?", part=PART, said="Chapter eight. Counting.")

    # ------------------------------------------------------------------
    def rules(self):
        self.ask(r"Every 8-character password of letters and digits, \\ at ten billion guesses a second. \\ How long?",
                 [r"about a second", r"about six hours", r"about a century"], 1,
                 say="Try every eight-character password of letters and digits, at ten billion guesses a second. How long?",
                 reveal="About six hours. Sixty-two to the eighth is two hundred trillion.")
        head = label(r"The product rule", font_size=38).to_edge(UP, buff=0.35)
        root = Dot(LEFT * 5.2 + DOWN * 0.3, color=GREY_A)
        firsts = VGroup(*[Dot(LEFT * 3.0 + UP * (1.6 - 1.6 * i) + DOWN * 0.3, color=DATA) for i in range(3)])
        e1 = VGroup(*[Line(root.get_center(), f.get_center(), color=GREY_C) for f in firsts])
        seconds, e2, leaves = VGroup(), VGroup(), VGroup()
        for i, f in enumerate(firsts):
            for j in range(4):
                p = f.get_center() + RIGHT * 2.0 + UP * (0.6 - 0.4 * j)
                d_ = Dot(p, color=CTRL, radius=0.07)
                seconds.add(d_)
                e2.add(Line(f.get_center(), p, color=GREY_D))
        l1 = label(r"3 choices", font_size=26, color=DATA).next_to(firsts, UP, buff=0.3)
        l2 = label(r"then 4 each", font_size=26, color=CTRL).next_to(seconds, UP, buff=0.15)
        tot = MathTex(r"3 \times 4 = 12", font_size=44, color=YES).next_to(seconds, RIGHT, buff=0.8)
        pw = VGroup(label(r"an 8-character password from $62$ symbols:", font_size=28, color=GREY_A),
                    MathTex(r"62^8 = 218{,}340{,}105{,}584{,}896", font_size=38, color=COST),
                    note(r"at $10^{10}$ guesses a second: \ about $6$ hours", font_size=24)).arrange(
            DOWN, buff=0.2).to_edge(DOWN, buff=0.4).shift(RIGHT * 2.6)
        sumr = label(r"sum rule: \ choices from \textit{separate} lists add", font_size=26, color=GREY_B).next_to(
            head, DOWN, buff=0.25)
        with self.voiceover(
            "Counting is the raw material of every bound in this series: how many inputs, states, keys, paths. Two rules "
            "do most of the work. <bookmark mark='a'/> If you choose from one list or from a separate one, the counts "
            "add. <bookmark mark='b'/> If you make one choice and then another, and the second has the same number of "
            "options whatever the first was, the counts multiply. Three, then four: twelve outcomes, the leaves of this "
            "tree. <bookmark mark='c'/> The product rule is why passwords work. Eight characters, each one of sixty-two "
            "letters and digits: sixty-two to the eighth, about two hundred trillion. And why short ones do not: at ten "
            "billion guesses a second, all of them take about six hours."
        ) as vo:
            self.play(FadeIn(head))
            vo.wait_until("a")
            self.play(FadeIn(sumr))
            vo.wait_until("b")
            self.play(FadeIn(root), Create(e1), FadeIn(firsts), FadeIn(l1))
            self.play(Create(e2), FadeIn(seconds), FadeIn(l2), run_time=1.4)
            self.play(Write(tot))
            vo.wait_until("c")
            self.play(FadeIn(pw, lag_ratio=0.3))
        self.wait(0.3)
        self.clear_scene()

    # ------------------------------------------------------------------
    def choose(self):
        head = label(r"Order, \ and forgetting it", font_size=38).to_edge(UP, buff=0.35)
        letters = "ABCD"
        cols = {"A": DATA, "B": CTRL, "C": FUNC, "D": HEAD}

        def chip(s):
            return VGroup(*[VGroup(RoundedRectangle(width=0.5, height=0.5, corner_radius=0.08, stroke_width=1.5,
                                                    stroke_color=cols[c], fill_color="#121722", fill_opacity=1),
                                   Text(c, font="DejaVu Sans Mono", font_size=24, color=cols[c])) for c in s]).arrange(
                RIGHT, buff=0.06)

        ordered = [a + b for a in letters for b in letters if a != b]
        og = VGroup(*[chip(s) for s in ordered]).arrange_in_grid(rows=4, cols=3, buff=(0.45, 0.3))
        og.move_to(LEFT * 3.4 + DOWN * 0.3)
        ol = MathTex(r"4 \times 3 = 12 \text{ ordered}", font_size=34, color=GREY_A).next_to(og, UP, buff=0.35)
        pairs = sorted({"".join(sorted(s)) for s in ordered})
        ug = VGroup(*[chip(s) for s in pairs]).arrange_in_grid(rows=3, cols=2, buff=(0.5, 0.45))
        ug.move_to(RIGHT * 1.6 + DOWN * 0.3)
        ul = MathTex(r"12 / 2! = 6 \text{ sets}", font_size=34, color=YES).next_to(ug, UP, buff=0.35)
        fs = VGroup(MathTex(r"n! = n (n - 1) \cdots 1", font_size=34, color=GREY_A),
                    MathTex(r"\binom{n}{k} = \frac{n!}{k!\,(n - k)!}", font_size=44, color=YES)).arrange(
            DOWN, buff=0.45).move_to(RIGHT * 5.0 + DOWN * 0.2)
        with self.voiceover(
            "Arrangements next. <bookmark mark='a'/> Line up n different things: n choices for the first place, n minus "
            "one for the second, and so on. n factorial. <bookmark mark='b'/> Choose two of four letters, in order: four "
            "times three, twelve. <bookmark mark='c'/> But if the order does not matter, each set of two was counted "
            "twice, once in each order. Divide by two factorial: six. <bookmark mark='d'/> In general, choosing k of n "
            "things, ignoring order, is n factorial over k factorial times n minus k factorial: n choose k. Counting "
            "too much and then dividing out a known overcount is one of the most useful tricks there is."
        ) as vo:
            self.play(FadeIn(head))
            vo.wait_until("a")
            self.play(FadeIn(fs[0]))
            vo.wait_until("b")
            self.play(FadeIn(ol), LaggedStart(*[FadeIn(c) for c in og], lag_ratio=0.06))
            vo.wait_until("c")
            copies = [c.copy() for c in og]
            self.play(*[cp.animate.move_to(ug[pairs.index("".join(sorted(s)))]) for s, cp in zip(ordered, copies)],
                      FadeIn(ul), run_time=2.0)
            self.add(ug)
            self.remove(*copies)
            vo.wait_until("d")
            self.play(FadeIn(fs[1]))
        self.wait(0.3)
        self.clear_scene()

    # ------------------------------------------------------------------
    def pascal(self):
        d = load("pascal")
        rows = d["rows"][:9]
        head = label(r"Pascal's triangle", font_size=38).to_edge(UP, buff=0.3)
        tri = VGroup()
        for n, r in enumerate(rows):
            row = VGroup(*[MathTex(str(v), font_size=30, color=YES if v == max(r) and n == 8 else WHITE)
                           for v in r])
            for k, m in enumerate(row):
                m.move_to([(k - n / 2) * 0.78, 2.4 - n * 0.6, 0])
            tri.add(row)
        tri.shift(LEFT * 2.2)
        rule = MathTex(r"\binom{n}{k} = \binom{n-1}{k-1} + \binom{n-1}{k}", font_size=40, color=CTRL).move_to(
            RIGHT * 3.6 + UP * 1.5)
        why = label(r"choose $k$ of $n$ people: \\ either Ann is in \ (choose $k - 1$ more) \\ or she is not \ "
                    r"(choose all $k$ from the rest)", font_size=26, color=GREY_A).next_to(rule, DOWN, buff=0.35)
        binom = MathTex(r"(x + y)^n = \sum_{k} \binom{n}{k} x^k y^{n - k}", font_size=40, color=FUNC).next_to(
            why, DOWN, buff=0.5)
        bw = note(r"pick $x$ from $k$ of the $n$ factors", font_size=22).next_to(binom, DOWN, buff=0.15)
        with self.voiceover(
            "The numbers n choose k fit into a triangle. <bookmark mark='a'/> Each entry is the sum of the two above it. "
            "<bookmark mark='b'/> Why? A counting argument, with no algebra. To choose k people from n, either Ann is "
            "chosen, and you pick k minus one more from the others, or she is not, and you pick all k from the others. "
            "Those two cases are separate, so they add. A proof that counts the same set two ways is called a bijective, "
            "or combinatorial, proof. <bookmark mark='c'/> The same numbers expand powers. Multiply out x plus y, n "
            "times: each term picks x from some of the factors and y from the rest, and there are n choose k ways to "
            "pick x from k of them."
        ) as vo:
            self.play(FadeIn(head))
            vo.wait_until("a")
            self.play(FadeIn(tri[0]), FadeIn(tri[1]))
            for n in range(2, len(rows)):
                anims = [FadeIn(tri[n][0]), FadeIn(tri[n][-1])]
                for k in range(1, n):
                    anims.append(TransformFromCopy(VGroup(tri[n - 1][k - 1], tri[n - 1][k]), tri[n][k]))
                self.play(*anims, run_time=0.6)
            vo.wait_until("b")
            self.play(FadeIn(rule), FadeIn(why))
            vo.wait_until("c")
            self.play(FadeIn(binom), FadeIn(bw))
        self.wait(0.3)
        self.clear_scene()

    # ------------------------------------------------------------------
    def sierpinski(self):
        d = load("pascal")
        m = np.asarray(d["mod2"])
        head = label(r"Pascal's triangle, \ odd entries lit", font_size=38).to_edge(UP, buff=0.3)
        small = VGroup()
        for n in range(16):
            for k in range(n + 1):
                odd = math.comb(n, k) % 2 == 1
                small.add(Square(0.2, stroke_width=0, fill_color=HEAD if odd else "#1B2130", fill_opacity=1).move_to(
                    [(k - n / 2) * 0.22 - 3.6, 1.6 - n * 0.2, 0]))
        big = bitmap(m, ["#0E131C", C.CS_HEAD], width=5.8, height=5.8 * m.shape[0] / m.shape[1] * 2.0)
        big.move_to(RIGHT * 3.0 + DOWN * 0.45)
        l1 = note(r"16 rows", font_size=22).next_to(small, DOWN, buff=0.2)
        l2 = note(r"128 rows \ (computed)", font_size=22).next_to(big, DOWN, buff=0.15)
        luc = VGroup(label(r"$\binom{n}{k}$ is odd \ exactly when \\ every binary 1 of $k$ is a 1 of $n$",
                           font_size=25, color=YES),
                     label(r"so row $n$ has $2^{\#\text{1s in } n}$ odd entries", font_size=23, color=GREY_A)).arrange(
            DOWN, buff=0.2).move_to(LEFT * 3.6 + DOWN * 2.7)
        with self.voiceover(
            "Colour each entry by whether it is odd. <bookmark mark='a'/> Sixteen rows show a pattern of triangles "
            "inside triangles. <bookmark mark='b'/> A hundred and twenty-eight rows, computed, and it is Sierpiński's "
            "triangle, a fractal, made of nothing but additions. <bookmark mark='c'/> There is an exact rule behind it, "
            "Lucas's theorem: n choose k is odd exactly when every binary one of k is also a one of n. So the number of "
            "odd entries in row n is two to the number of ones in n's binary form. Binary keeps turning up uninvited; "
            "from Part 3 on, it is all we have."
        ) as vo:
            self.play(FadeIn(head))
            vo.wait_until("a")
            self.play(LaggedStart(*[FadeIn(s_) for s_ in small], lag_ratio=0.004), FadeIn(l1), run_time=2.0)
            vo.wait_until("b")
            self.play(FadeIn(big), FadeIn(l2))
            vo.wait_until("c")
            self.play(FadeIn(luc, lag_ratio=0.3))
        self.wait(0.3)
        self.clear_scene()
