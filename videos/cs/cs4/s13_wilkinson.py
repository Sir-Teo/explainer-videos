from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

import numpy as np

from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs4.common import BG, CODE, COST, CTRL, DATA, FUNC, HEAD, INF, NO, PART, YES, load, sci


class Wilkinson(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.two_questions()
        self.polynomial()
        self.why()

    def way_in(self):
        with self.voiceover(
            "Point a laser at the wall across the room. Your hand trembles, and the dot moves by a few "
            "millimetres. <bookmark mark='a'/> Now point it at the Moon. The same hand, and the same little "
            "tremble. <bookmark mark='b'/> But now the dot jumps by hundreds of kilometres. <bookmark mark='c'/> "
            "Nobody would blame the hand, and a better laser won't help. Some questions magnify every wobble. How "
            "can you tell which ones?"
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(B.row(B.pic('hand', 2.2), Line(LEFT * 1.6, RIGHT * 1.6, stroke_width=7, color='#FF7A7A'), Rectangle(width=0.5, height=2.6, stroke_width=0, fill_color='#8E9AAD', fill_opacity=1), buff=0.15), r"a few millimetres"),
                B.Panel(B.row(B.pic('hand', 2.2), Line(LEFT * 2.6, RIGHT * 2.6, stroke_width=5, color='#FF7A7A'), D.moon(0.9), buff=0.2), r"the same hand, the same tremble"),
                B.Panel(B.row(D.moon(1.2), B.say_(r'hundreds of km', '#FF7A7A', 100), buff=0.8), r"the dot jumps"),
                B.Panel(picture("? > magnifier"), r"some questions magnify errors"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(12, r"Conditioning and stability", r"Is it the problem or the algorithm?", lit=(1959, 1963), part=PART, said="Chapter twelve. Conditioning and stability.")

    # ------------------------------------------------------------------
    def two_questions(self):
        self.wrong_idea(r"If a floating-point answer is wrong, \\ use more bits",
                        r"An ill-conditioned problem loses accuracy at any precision. \\ The cure is algebra",
                        narration="When a computed answer comes out wrong, the usual instinct is: use more bits.",
                        right_narration="Sometimes that works. But if the problem itself is ill conditioned, every extra bit "
                                        "buys you almost nothing. The cure is a better formulation.")
        self.clear_scene()
        with self.voiceover(
            "When a computed answer is wrong, there are two different suspects. <bookmark mark='a'/> The first is the "
            "problem itself. Its condition number measures how much a small relative change in the input can change "
            "the exact answer. Subtracting two nearly equal numbers is badly conditioned: a tiny change in either "
            "changes the difference enormously. <bookmark mark='b'/> The second is the algorithm. A backward-stable "
            "algorithm returns the exact answer to a slightly perturbed question, perturbed by about u. "
            "<bookmark mark='c'/> Put together, the error of a stable algorithm is about the condition number times u. "
            "For chapter eleven's function, the relative condition number is the absolute value of x cotangent of "
            "x over two, minus two. Near zero it is about x squared over six, tending to zero. The problem is "
            "well conditioned there; the naive formula is unstable. Rewriting it restores accuracy. But if the problem itself is ill conditioned, no algorithm can recover information already lost in the input. James Wilkinson found that out, painfully, in 1959."
        ) as vo:
            B.storyboard(self, vo, ["a", "b", "c", "For chapter eleven's", "But if the problem"], [
                B.Panel(B.pair(B.say_(r"?", "#5AC8FA"), B.pic("seal"), B.say_(r"?", "#5AC8FA"), h=2.2, w=3.0, buff=0.6), r"two suspects"),
                B.Panel(B.pair(B.pic("seal"), pix.math("a - b"), h=2.6, w=3.6, buff=0.7), r"one: the problem itself"),
                B.Panel(B.pair(B.pic("two_docs"), pix.math(r"+\,u"), h=2.6, w=3.6, buff=0.7), r"two: the algorithm"),
                B.Panel(pix.math(r"\text{error} \approx \kappa \, u"), r"together"),
                B.Panel(B.pair(pix.math(r"\frac{1-\cos x}{x^2}"), B.pic("separator"), h=2.6, w=3.6, buff=0.7), r"chapter eleven: a good problem, a bad formula"),
                B.Panel(B.pair(B.crossed(B.pic("shield_check")), pix.math(r"\kappa \gg 1"), h=2.6, w=3.6, buff=0.7), r"a bad problem: nothing can save it"),
            ])
        self.clear_scene()

    # ------------------------------------------------------------------
    def polynomial(self):
        self.ask(r"Wilkinson's polynomial, roots $1, 2, \ldots, 20$. \\ Change one coefficient by $2^{-23}$. The roots...",
                 [r"barely move", r"move in the seventh digit", r"some turn complex"], 2,
                 say="Change one coefficient of Wilkinson's polynomial by two to the minus twenty-three. What happens to the "
                     "roots?",
                 reveal="Some of them turn complex. Ten pairs of roots fly off the real line.")
        d = load("wilkinson")
        frames = d["frames"]
        head = label(r"Wilkinson's polynomial", font_size=38).to_edge(UP, buff=0.3)
        p = MathTex(r"p(x) = (x - 1)(x - 2) \cdots (x - 20) = x^{20} - 210\, x^{19} + \cdots + 20!", font_size=34,
                    color=CODE).next_to(head, DOWN, buff=0.25)
        plane = ComplexPlane(x_range=[0, 22, 2], y_range=[-3.5, 3.5, 1], x_length=12.0, y_length=4.4,
                             background_line_style={"stroke_color": GREY_D, "stroke_width": 1, "stroke_opacity": 0.5},
                             axis_config={"color": GREY_C}).move_to(DOWN * 1.1)
        nums = VGroup(*[MathTex(str(k), font_size=20, color=GREY_B).next_to(plane.n2p(k), DOWN, buff=0.12)
                        for k in range(2, 22, 2)])
        im = MathTex(r"\mathrm{Im}", font_size=22, color=GREY_B).next_to(plane.c2p(0, 3.5), RIGHT, buff=0.1)
        t = ValueTracker(0)

        def roots():
            k = t.get_value() * (len(frames) - 1)
            i = int(np.floor(k))
            j = min(i + 1, len(frames) - 1)
            a = k - i
            pts = [(1 - a) * np.array(frames[i][r]) + a * np.array(frames[j][r]) for r in range(20)]
            return VGroup(*[Dot(plane.c2p(x, y), radius=0.08, color=NO if abs(y) > 1e-3 else YES) for x, y in pts])

        dots = always_redraw(roots)
        pert = MathTex(r"-210 \;\to\; -210 - 2^{-23}", font_size=34, color=NO).to_corner(UR, buff=0.4).shift(DOWN * 0.9)
        pl = note(r"a change of $1.2 \times 10^{-7}$ \ in one coefficient", font_size=22).next_to(pert, DOWN, buff=0.1).align_to(pert, RIGHT)
        res = label(r"roots $16.73 \pm 2.81\,i$, \ $19.50 \pm 1.94\,i$, \ ... \ (computed with 60 digits)",
                    font_size=24, color=NO).to_edge(DOWN, buff=0.25)
        with self.voiceover(
            "Wilkinson was testing a root-finding program on the Pilot ACE computer in London, and chose an easy "
            "polynomial: the one whose roots are one, two, three, up to twenty. <bookmark mark='a'/> Multiplied out, "
            "its coefficients are huge integers, from minus two hundred and ten down to twenty factorial. "
            "<bookmark mark='b'/> Here are its roots, the integers on the real line. <bookmark mark='c'/> Now change "
            "one coefficient, the minus two hundred and ten in front of x to the nineteen, by two to the minus "
            "twenty-three, about one part in two billion of it, and watch the roots, computed here with sixty-digit "
            "arithmetic so that no rounding interferes. <bookmark mark='d'/> The small roots barely move. The large "
            "ones collide in pairs and leave the real line: ten of them become complex, with imaginary parts as large "
            "as two point eight. This is not rounding error. It is the exact answer to the slightly different "
            "question. Wilkinson later called it the most traumatic experience of his career as a numerical analyst."
        ) as vo:
            self.play(FadeIn(head), Write(p))
            vo.wait_until("b")
            self.play(Create(plane), FadeIn(nums), FadeIn(im), FadeIn(dots))
            vo.wait_until("c")
            self.play(FadeIn(pert), FadeIn(pl))
            vo.wait_until("d")
            self.play(t.animate.set_value(1.0), run_time=6.0, rate_func=smooth)
            self.play(FadeIn(res))
        self.wait(0.3)
        self.clear_scene()

    # ------------------------------------------------------------------
    def why(self):
        d = load("wilkinson")
        cond = d["cond"]
        head = label(r"How sensitive is each root?", font_size=38).to_edge(UP, buff=0.35)
        f = MathTex(r"\left|\frac{\partial r_k}{\partial a_{19}}\right| = \frac{k^{19}}{\prod_{j \ne k} |k - j|}",
                    font_size=42, color=CODE).move_to(LEFT * 3.6 + UP * 1.4)
        how = note(r"differentiate $p(r_k) = 0$ \ with respect to the coefficient", font_size=22).next_to(f, DOWN,
                                                                                                         buff=0.25)
        ax = Axes(x_range=[0, 21, 5], y_range=[-2, 10, 2], x_length=6.2, y_length=3.8, tips=False,
                  axis_config={"color": GREY_C, "font_size": 18, "include_numbers": True}).move_to(RIGHT * 3.2 + DOWN * 0.5)
        yl = note(r"$\log_{10}$ of the sensitivity", font_size=20).next_to(ax, UP, buff=0.1)
        bars = VGroup(*[Rectangle(width=0.2, height=max(ax.c2p(0, np.log10(c))[1] - ax.c2p(0, -2)[1], 0.01),
                                  stroke_width=0, fill_color=NO if np.log10(c) > 6 else INF, fill_opacity=0.85).move_to(
            ax.c2p(k, -2), aligned_edge=DOWN) for k, c in enumerate(cond, start=1)])
        big = label(rf"root 16: \ ${sci(cond[15])}$ \\ times a change of $10^{{-7}}$: \ a shift of hundreds", font_size=26,
                    color=NO).move_to(LEFT * 3.6 + DOWN * 1.4)
        with self.voiceover(
            "Why are the large roots so fragile? <bookmark mark='a'/> Differentiate the equation p of r equals zero "
            "with respect to that coefficient, and the sensitivity of root k comes out as k to the nineteen, over the "
            "product of its distances to all the other roots. <bookmark mark='b'/> For the small roots that is "
            "modest. For roots in the middle teens, k to the nineteen is astronomical, and the product below it is "
            "not: root sixteen has a sensitivity of about two billion. <bookmark mark='c'/> Two billion times a change "
            "of a ten-millionth is a change of hundreds, far beyond the linear estimate's range, which is why the "
            "roots do not just shift but leave the line. The problem of finding roots from coefficients is ill "
            "conditioned, and nothing about the algorithm can fix that."
        ) as vo:
            self.play(FadeIn(head), FadeIn(f))
            vo.wait_until("a")
            self.play(Indicate(f, scale_factor=1.02), FadeIn(how))
            vo.wait_until("b")
            self.play(Create(ax), FadeIn(yl), LaggedStart(*[GrowFromEdge(b, DOWN) for b in bars], lag_ratio=0.08),
                      run_time=2.5)
            vo.wait_until("c")
            self.play(FadeIn(big))
        self.wait(0.3)
        self.clear_scene()
