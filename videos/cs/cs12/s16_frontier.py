from __future__ import annotations

import math

from explainer import storyboard as B
from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs12.common import (BG, CODE, CTRL, DATA, FUNC, HEAD, NO, PART, YES, code, grid_table, load, region)


class Frontier(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.regex()
        self.parsing()
        self.derivatives()

    def way_in(self):
        with self.voiceover(
            "For fifty years people have looked for a shorter path over a certain mountain. Nobody has found one. "
            "<bookmark mark='a'/> Is there none? You can't walk every path there could be. <bookmark mark='b'/> "
            "But you could show that if this short cut existed, so would another, and that one is so good that "
            "hardly anybody believes in it. <bookmark mark='c'/> That is how we argue about the best possible "
            "speed."
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(picture("compass"), r"is there a shorter path?"),
                B.Panel(picture("!random_walk"), r"you can't try them all"),
                B.Panel(B.row(B.say_(r'this', '#FFD166', 100), B.say_(r'$\Rightarrow$', '#FFFFFF', 130), B.say_(r'that?!', '#FF7A7A', 110), buff=0.6), r"one wonder implies another"),
                B.Panel(picture("gauge_face"), r"how fast is the fastest?"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(15, r"Frontier: \ how fast can we parse?", r"Is $O(mn)$ the best possible?", lit=(1975, 2016), extra=((1975, r"Valiant: \ parsing as matrix product"),
                                                     (2016, r"Backurs and Indyk")), part=PART, said="Chapter fifteen. The frontier.")

    def regex(self):
        self.ask(r"Could some algorithm match regular expressions \\ much faster than $m \cdot n$ in the worst case?",
                 [r"yes, easily", r"probably not: it would break a central conjecture"], 1,
                 say="Could a clever algorithm match regular expressions much faster than m times n, in the worst case?",
                 reveal="Probably not. Backurs and Indyk showed it would refute the strong exponential time hypothesis.")
        fr = load("frontier")
        head = label(r"Is $m \times n$ the best possible for regular expressions?", font_size=32).to_edge(UP, buff=0.3)
        g = fr["thompson"]
        ms = sorted({r["m"] for r in g})
        ns = sorted({r["n"] for r in g})
        body = [[str(m)] + [f"{next(r['work'] for r in g if r['m'] == m and r['n'] == n):,}" for n in ns] for m in ms]
        t = grid_table([r"pattern size $m$"] + [rf"$n = {n:,}$" for n in ns], body, [2.6, 2.0, 2.0, 2.0], row_h=0.45,
                       font_size=19, colors=[[HEAD, GREY_A, GREY_A, GREY_A]] * len(body), mono_cols=()).next_to(
            head, DOWN, buff=0.35)
        tl = label("active-set count proxy: roughly proportional on this family; $m$ counts AST nodes", font_size=19,
                   color=GREY_B).next_to(t, DOWN, buff=0.15)
        pts = VGroup(
            label("word-parallel / Four-Russians methods improve logs under model and preprocessing assumptions",
                  font_size=20, color=GREY_A),
            label("Backurs--Indyk: specified pattern families have conditional hardness under SETH", font_size=20, color=NO),
            label("SETH: for each $\\varepsilon>0$, some $k$ forbids $k$-SAT in $2^{(1-\\varepsilon)N}\\operatorname{poly}(N)$",
                  font_size=20, color=GREY_B),
            label("Bringmann--Gr\\o nlund--Larsen (2017): bounded-depth homogeneous membership types classified", font_size=21, color=HEAD),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.18).to_edge(DOWN, buff=0.35)
        with self.voiceover(
            "Can anything beat m times n? <bookmark mark='a'/> Here's our count of the work, for patterns and "
            "texts of several sizes. Double either one, and the work about doubles. <bookmark mark='b'/> People "
            "have found ways to shave a little off, by handling many bits at once. What nobody has found is a "
            "method that's faster in kind. <bookmark mark='c'/> And in 2016 Arturs Backurs and Piotr Indyk "
            "explained why. If you could match certain hard patterns much faster, you could also solve a famous "
            "puzzle, called SAT, faster than anybody thinks possible. <bookmark mark='d'/> The belief that you "
            "can't has a name, the strong exponential time hypothesis. It's a belief, and it hasn't been proved. "
            "<bookmark mark='e'/> Since then, others have sorted whole families of simple patterns into the easy "
            "and the hard.") as vo:
            self.play(FadeIn(head), run_time=0.5)
            self.play(FadeIn(t), FadeIn(tl), run_time=0.6)
            vo.wait_until('a')
            for mk, p in zip('bcde', pts):
                vo.wait_until(mk)
                self.play(FadeIn(p, shift=RIGHT * 0.1))
        self.wait(0.3)
        self.clear_scene()

    def parsing(self):
        fr = load("frontier")
        cy = fr["cyk"]
        head = label("Context-free recognition via Boolean matrix products", font_size=34).to_edge(UP, buff=0.3)
        xs = [math.log10(r["n"]) for r in cy]
        ys = [math.log10(1000 * r["s"]) for r in cy]
        xmin, xmax = math.floor(min(xs)*10)/10 - .1, math.ceil(max(xs)*10)/10 + .1
        ymin, ymax = math.floor(min(ys)), math.ceil(max(ys))
        ax = Axes(x_range=[0, xmax - xmin + .1, 1], y_range=[0, ymax - ymin + .15, 1],
                  x_length=4.0, y_length=2.1, tips=False,
                  axis_config={"color": GREY_C}).move_to(LEFT * 3.3 + UP * 1.25)
        pts_ = [ax.c2p(x - xmin, y - ymin) for x, y in zip(xs, ys)]
        line = VMobject(color=CTRL, stroke_width=4).set_points_as_corners(pts_)
        dots = VGroup(*[Dot(p, radius=.055, color=CTRL) for p in pts_])
        lab = VGroup(
            *[label(f"{10**x:g}", font_size=14, color=GREY_B).next_to(ax.c2p(x - xmin, 0), DOWN, buff=.1)
              for x in range(math.ceil(xmin), math.floor(xmax) + 1)],
            *[label(f"{10**y:g}", font_size=14, color=GREY_B).next_to(ax.c2p(0, y - ymin), LEFT, buff=.12)
              for y in range(ymin, ymax + 1)],
            label(r"tokens $n$ (log scale)", font_size=17, color=GREY_B).next_to(ax, DOWN, buff=.4),
            label(r"milliseconds (log scale)", font_size=17, color=GREY_B).next_to(ax, UP, buff=.1))
        mx, my = sum(xs) / len(xs), sum(ys) / len(ys)
        slope = sum((x-mx)*(y-my) for x,y in zip(xs,ys)) / sum((x-mx)**2 for x in xs)
        al = VGroup(
            label(r"our CYK: measured on this host", font_size=20, color=CTRL),
            *[label(rf"$n={r['n']}$: {1000*r['s']:.3f} ms", font_size=18, color=GREY_A) for r in cy],
            label(rf"fitted slope: {slope:.2f}; finite sample, not a proof", font_size=17, color=GREY_B)
        ).arrange(DOWN, aligned_edge=LEFT, buff=.12).move_to(RIGHT * 2.5 + UP * 1.25)
        pts = VGroup(
            label("Valiant: fixed-grammar recognition via Boolean matrix multiplication; algebraic exponent bound",
                  font_size=20, color=GREY_A),
            label("$\\omega<2.372$: a loose upper bound, not the current record; asymptotic does not mean practical", font_size=20,
                  color=YES),
            label("Lee: $O(g n^{3-\\varepsilon})$ retrieval-efficient parser $\\Rightarrow$ subcubic Boolean matrix product",
                  font_size=20, color=GREY_A),
            label("Abboud--Backurs--Williams: conditional clique barriers; combinatorial and algebraic models differ", font_size=20, color=NO),
            label("restricted grammars can be fast; general practical performance and model assumptions matter", font_size=21,
                  color=HEAD),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.18).to_edge(DOWN, buff=0.35)
        if pts.width > 13.2:
            pts.scale_to_fit_width(13.2)
        with self.voiceover(
            "And parsing? CYK takes about n cubed steps. Can we do better? <bookmark mark='a'/> Here are our own "
            "timings. On these axes, the slope of the line is the power. <bookmark mark='b'/> In 1975 Leslie "
            "Valiant found a surprising link. Parsing can be turned into multiplying tables of zeros and ones. So "
            "any faster way to multiply matrices gives a faster way to parse. <bookmark mark='c'/> The best "
            "methods known bring the power down below two point three seven two. They're so complicated that "
            "nobody uses them in practice. <bookmark mark='d'/> Lillian Lee showed that the link runs the other "
            "way as well, if you count the size of the grammar. Parse much faster, and you'd have a new way to "
            "multiply. <bookmark mark='e'/> Later work gives more evidence of the same kind, even for one small "
            "fixed grammar. <bookmark mark='f'/> None of this stops us in daily life, because the grammars people "
            "really use are easy ones.") as vo:
            self.play(FadeIn(head), run_time=0.5)
            self.play(Create(ax), Create(line), FadeIn(dots), FadeIn(lab), FadeIn(al), run_time=0.6)
            vo.wait_until('a')
            for mk, p in zip('bcdef', pts):
                vo.wait_until(mk)
                self.play(FadeIn(p, shift=RIGHT * 0.1))
        self.wait(0.3)
        self.clear_scene()

    def derivatives(self):
        fr = load("frontier")
        head = label(r"Derivatives: \ an old idea, \ newly at work", font_size=34).to_edge(UP, buff=0.3)
        defn = VGroup(
            label(r"Brzozowski \ (1964): \ the derivative $\partial_c\, r$ \ is the expression for ``what is left "
                  r"after reading $c$''", font_size=20, color=GREY_A),
            MathTex(r"\partial_a\,\big((a|b)^*abb\big) = \big((a|b)^*a \mid \varepsilon\big)\,bb", font_size=32,
                    color=HEAD),
            label("distinct residual languages form the minimal DFA; raw expressions need normalization / equivalence",
                  font_size=20, color=GREY_A),
        ).arrange(DOWN, buff=0.22).next_to(head, DOWN, buff=0.35)
        rows = [[d["regex"], str(d["derivatives"]), str(d["minimal"])] for d in fr["derivatives"]]
        t = grid_table([r"expression", r"derivatives", r"minimal DFA"], rows, [4.6, 2.2, 2.4], row_h=0.38,
                       font_size=17, colors=[[CODE, CTRL, YES]] * len(rows), mono_cols=(0,)).next_to(defn, DOWN,
                                                                                                buff=0.3)
        pts = VGroup(
            label(r"Owens, \ Reppy and Turon \ (2009): \ derivatives make small, \ fast lexers; \ Might et al. \ "
                  r"(2011): \ \textit{parsing} with derivatives", font_size=19, color=GREY_A),
            label(".NET NonBacktracking: linear input time for supported fixed patterns; excludes backreferences and lookarounds", font_size=19, color=YES),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.12).to_edge(DOWN, buff=0.3)
        with self.voiceover(
            "Last, an old idea that came back. <bookmark mark='a'/> Read one letter, and ask: what am I still "
            "looking for? Brzozowski called that the derivative, in 1964. Say we want any a's and b's, ending in "
            "a b b. We read an a. Either it was just filler, and we still want the whole thing, or it was the "
            "start of the ending, and we only need b b. <bookmark mark='b'/> Keep asking, and sooner or later you "
            "get only questions you've seen before. Each different question is one state, and together they make "
            "the smallest machine. <bookmark mark='c'/> The idea slept for decades. Now it drives the safe regex "
            "engine in Microsoft's .NET, whose time grows in step with the text. Like RE2, it does without "
            "back-references.") as vo:
            self.play(FadeIn(head), run_time=0.5)
            self.play(FadeIn(defn[0]), FadeIn(defn[1]), run_time=0.6)
            vo.wait_until('a')
            vo.wait_until('b')
            self.play(FadeIn(defn[2]), FadeIn(t))
            vo.wait_until('c')
            self.play(FadeIn(pts))
        self.wait(0.3)
        self.clear_scene()
