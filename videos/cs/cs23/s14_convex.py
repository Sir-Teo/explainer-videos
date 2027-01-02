from __future__ import annotations

from explainer import storyboard as B
from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs23.common import (CTRL, DATA, HEAD, LAM, NO, PART, YES, grid_table, load, mono, words)

AA = np.array([[1, 0.75], [1, -0.75], [-1, 0]])


def f(x, y):
    return math.log(sum(math.exp(a[0] * x + a[1] * y - 0.1) for a in AA))


class Convex(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.descent()
        self.page()

    def way_in(self):
        with self.voiceover(
            "Let go of a marble anywhere in a round bowl. It always ends up in the same place, at the bottom. "
            "<bookmark mark='a'/> Now do it with an egg box. Where it stops depends on where you let go, and "
            "another hollow may be deeper. <bookmark mark='b'/> So if your problem is shaped like a bowl, you can "
            "just roll downhill. <bookmark mark='c'/> The only question left is how fast."
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(VGroup(FunctionGraph(lambda x: 0.4*x*x-1.3, x_range=[-2.7,2.7], color='#4CD98A', stroke_width=8), Dot([0,-1.13,0], radius=0.17, color='#FFD166')), r"a bowl has one bottom"),
                B.Panel(VGroup(FunctionGraph(lambda x: 0.55*np.cos(2.6*x)+0.12*x, x_range=[-3.6,3.6], color='#FF7A7A', stroke_width=8), Dot([1.19,-0.24,0], radius=0.17, color='#FFD166')), r"an egg box has many"),
                B.Panel(VGroup(FunctionGraph(lambda x: 0.4*x*x-1.3, x_range=[-2.7,2.7], color='#4CD98A', stroke_width=8), Dot([-2.1,0.7,0], radius=0.17, color='#FFD166'), Arrow([-1.7,0.3,0],[-0.5,-0.95,0], color='#FFD166', stroke_width=7, buff=0)), r"so just roll downhill"),
                B.Panel(picture("clock > ?"), r"how fast can you get there?"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(13, r"Convex optimization in a page", r"Why is convexity the dividing line?", lit=(1939, 1951), extra=((1939, r"Karush"), (1951, r"Kuhn--Tucker")), part=PART, said="Chapter thirteen. Convex optimization in a page.")

    def descent(self):
        c = load("convex")
        head = label(r"Gradient descent against Newton's method", font_size=32).to_edge(UP, buff=0.3)
        sc = 0.95
        O0 = np.array([-2.6, -0.3, 0])

        def T(p):
            return O0 + np.array([p[0] * sc, p[1] * sc, 0])
        levels = [f(*c["xstar"]) + d for d in (0.05, 0.2, 0.5, 1.0, 1.6, 2.4, 3.3)]
        cont = VGroup()
        for lv in levels:
            pts = []
            for th in np.linspace(0, TAU, 160):
                d = np.array([math.cos(th), math.sin(th)])
                lo, hi = 0.0, 8.0
                for _ in range(40):
                    mid = (lo + hi) / 2
                    q = np.array(c["xstar"]) + mid * d
                    if f(*q) < lv:
                        lo = mid
                    else:
                        hi = mid
                pts.append(T(np.array(c["xstar"]) + lo * d))
            cont.add(VMobject(color=GREY_D, stroke_width=1.3).set_points_as_corners(pts + [pts[0]]))
        gd = VMobject(color=NO, stroke_width=2.5).set_points_as_corners([T(p) for p in c["gd"][:45]])
        nt = VMobject(color=YES, stroke_width=3.5).set_points_as_corners([T(p) for p in c["newton"][:6]])
        gdd = VGroup(*[Dot(T(p), radius=0.035, color=NO) for p in c["gd"][:45]])
        ntd = VGroup(*[Dot(T(p), radius=0.06, color=YES) for p in c["newton"][:6]])
        star = Star(n=5, outer_radius=0.13, inner_radius=0.06, color=HEAD, fill_opacity=1).move_to(T(c["xstar"]))
        k_gd = next(i for i, e in enumerate(c["gd_err"]) if e < 1e-10)
        k_nt = next(i for i, e in enumerate(c["newton_err"]) if e < 1e-10)
        side = VGroup(
            flush('fixed 2D log-sum-exp; \\\\ analytic optimum $(-\\log2/2,0)$; \\ moderate local conditioning', font_size=20,
                  color=GREY_A),
            flush(r"\textbf{gradient descent}: \ step downhill, \\ with a backtracking line search", font_size=21,
                  color=NO),
            label(rf"this instance: \ {k_gd} steps to objective gap $<10^{{-10}}$; \ analytic reference", font_size=21, color=NO),
            flush(r"\textbf{Newton}: \ minimize the local quadratic model, \\ $x \leftarrow x - \nabla^2 f(x)^{-1} \nabla "
                  r"f(x)$", font_size=21, color=YES),
            label(rf"this instance: \ {k_nt} steps; \ quadratic local convergence needs regularity", font_size=21, color=YES),
            flush(r"each Newton step costs a linear solve; \\ in high dimension, \ gradients win \ (\textit{AI, Built} 11)",
                  font_size=20, color=GREY_A),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.26).to_edge(RIGHT, buff=0.35)
        if side.width > 5.6:
            side.width = 5.6
            side.to_edge(RIGHT, buff=0.35)
        with self.voiceover(
            (
            
            "Here's a bowl, seen from above. Two ways down. <bookmark mark='a'/> We know exactly where the bottom "
            "is, so we can measure how close each one gets. <bookmark mark='b'/> The first is gradient descent. "
            "Feel which way is steepest, and take a step that way. If it's too long, shorten it. <bookmark "
            "mark='c'/> It needs forty steps to get within ten to the minus ten of the lowest value. <bookmark "
            "mark='d'/> The second is Newton's method. It also feels how the ground curves, and jumps to where "
            "the bottom ought to be. <bookmark mark='e'/> Four steps. Close to the bottom, Newton's method gets "
            "better and better at a tremendous rate. Far away, it may need help. <bookmark mark='f'/> But each of "
            "Newton's steps means solving a system of equations. With millions of unknowns, that can be too much. "
            "So neither wins every time."
        )
        ) as vo:
            hbg = BackgroundRectangle(head, color=config.background_color, fill_opacity=1, buff=0.12)
            self.add(hbg)
            self.play(FadeIn(head), FadeIn(cont), FadeIn(star))
            self.bring_to_front(hbg, head)
            vo.wait_until("a")
            self.play(FadeIn(side[0]))
            vo.wait_until("b")
            self.play(FadeIn(side[1]))
            vo.wait_until("c")
            self.play(Create(gd), FadeIn(gdd), FadeIn(side[2]), run_time=3.0)
            vo.wait_until("d")
            self.play(FadeIn(side[3]))
            vo.wait_until("e")
            self.play(Create(nt), FadeIn(ntd), FadeIn(side[4]), run_time=2.0)
            vo.wait_until("f")
            self.play(FadeIn(side[5]))
        self.wait(0.3)
        self.clear_scene()

    def page(self):
        self.ask(r"A convex function's local minimum is...", [r"maybe not the global one", r"the global minimum"], 1,
                 say="A convex function has a local minimum. Is it the global one?",
                 reveal="Always: convexity leaves no other valleys to get stuck in.")
        head = label(r"The page", font_size=36).to_edge(UP, buff=0.35)
        lines = VGroup(
            label('convex objective and domain: \\ local minima are global; \\\\ dual attainment needs suitable regularity',
                  font_size=22, color=YES),
            MathTex('\\begin{gathered}g_i(x)\\le0,\\quad\\lambda_i\\ge0,\\quad\\lambda_i g_i(x)=0,\\\\\\nabla f(x)+\\sum_i\\lambda_i\\nabla g_i(x)=0\\end{gathered}', font_size=30, color=LAM),
            label('differentiable convex inequalities; \\ Slater is a sufficient constraint qualification',
                  font_size=21, color=GREY_A),
            label(r"the ladder: \ LP $\subset$ convex QP $\subset$ second-order cone $\subset$ SDP \ (chapter 10) "
                  r"$\subset$ convex", font_size=22, color=HEAD),
            label('complexity depends on representation, \\ barrier/oracle, \\ accuracy and conditioning', font_size=22, color=WHITE),
            label('general nonconvex optimization can be NP-hard; \\ individual instances need separate analysis',
                  font_size=22, color=NO),
            label(r"``the great watershed in optimization isn't between linearity and nonlinearity, \ but convexity and "
                  r"nonconvexity'' \ (Rockafellar, 1993)", font_size=20, color=GREY_A),
        ).arrange(DOWN, buff=0.3).next_to(head, DOWN, buff=0.45)
        with self.voiceover(
            (
            
            "So here's the page to remember. <bookmark mark='a'/> If the problem is a bowl, and the region has no "
            "dents, then any bottom is the bottom. <bookmark mark='b'/> There are four signs that you've found "
            "it. You're inside the limits. No price is negative. All the pushes and pulls balance. And a limit "
            "that isn't touched has price zero. In well-behaved problems they're exactly what you need. <bookmark "
            "mark='c'/> Those are the prices from the duality chapter again. <bookmark mark='d'/> And there's a "
            "ladder of such problems, from flat walls to round ones, up to the arrows on the globe. <bookmark "
            "mark='e'/> The higher you climb, the more you can say, and the more it costs. How fast it goes also "
            "depends on how the problem is given to you. <bookmark mark='f'/> Without the bowl, things can be "
            "NP-hard. Though some of those problems are still easy. <bookmark mark='g'/> The mathematician "
            "Tyrrell Rockafellar put it like this: the great watershed isn't between linear and nonlinear. It's "
            "between convex and nonconvex."
        )
        ) as vo:
            self.play(FadeIn(head))
            for mk, ln in zip("abcdefg", lines):
                vo.wait_until(mk)
                self.play(FadeIn(ln, shift=UP * 0.1))
        self.wait(0.3)
        self.clear_scene()
