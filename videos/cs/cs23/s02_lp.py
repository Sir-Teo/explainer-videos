from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

from explainer.cs import *  # noqa: F403
from videos.cs.cs23.common import (CTRL, DATA, HEAD, LAM, NO, PART, YES, View3, grid_table, load, mono, words)


class LinearPrograms(WatchScene):
    def construct(self):
        self.card()
        self.history()
        self.modelling()
        self.polytope()

    def card(self):
        self.chapter(1, r"Linear programs", r"What does it mean to choose the best point?", lit=(1939, 1947), extra=((1939, r"Kantorovich"), (1947, r"Dantzig")), part=PART, said="Chapter one. Linear programs.")

    def history(self):
        def region(path=(), hot=None, goal=False):
            # a feasible region with its corners; the walk along its edges in yellow
            v = [(-2.4, -1.1), (-0.4, -1.5), (1.7, -0.9), (2.3, 0.5), (0.9, 1.6), (-1.5, 1.2)]
            p = [np.array([x, y, 0]) for x, y in v]
            g = VGroup(Polygon(*p, stroke_width=5, stroke_color=DATA, fill_color=DATA, fill_opacity=0.18))
            if goal:
                g.add(Arrow([-0.4, -0.3, 0], [1.2, 0.8, 0], buff=0, stroke_width=9, color=LAM))
            for a, b in zip(path, path[1:]):
                g.add(Arrow(p[a], p[b], buff=0.05, stroke_width=9, color=HEAD))
            if hot is not None:
                g.add(Dot(p[hot], radius=0.17, color=YES))
            return g
        with self.voiceover(
            "A linear program asks for the largest value of a linear function, subject to linear inequalities. "
            "<bookmark mark='a'/> Here is a small one, the first example in Vašek Chvátal's textbook: three products "
            "with profits five, four and three, made from three scarce resources, with the amounts each product "
            "needs on the left and the supply on the right. <bookmark mark='b'/> In matrix form: maximize c "
            "transpose x subject to A x at most b, with x non-negative. <bookmark mark='c'/> Leonid Kantorovich "
            "formulated such problems in 1939 to plan a plywood trust in Leningrad. <bookmark mark='d'/> George "
            "Dantzig met them in 1947, scheduling for the US Air Force, when programming still meant planning. "
            "<bookmark mark='e'/> Kantorovich and Tjalling Koopmans shared the 1975 Nobel prize in economics for "
            "this work; Dantzig, famously, did not."
        ) as vo:
            B.storyboard(self, vo, "abcde", [
                B.Panel(region(goal=True), r"push as far as the fences allow", HEAD),
                B.Panel(pix.over(pix.math(r"\max\ 5x_1 + 4x_2 + 3x_3", YES, 100), pix.math(r"2x_1 + 3x_2 + x_3 \le 5,\ \ \ldots", DATA, 84), buff=0.6), r"three products, three scarce resources", GREY_A),
                B.Panel(pix.math(r"\max\ c^{\mathsf T}x \quad Ax \le b,\ x \ge 0", LAM, 130), r"all of it, in one line", LAM),
                B.Panel(B.row(D.gear(1.1), B.named(label(r"Kantorovich", font_size=84, color=DATA), r"1939", GREY_A, 56), buff=1.0), r"planning plywood, in Leningrad", DATA),
                B.Panel(B.row(B.pic("clipboard", 2.4), B.named(label(r"Dantzig", font_size=84, color=HEAD), r"1947", GREY_A, 56), buff=1.0), r"``programming'' still meant planning", HEAD),
                B.Panel(B.row(B.pic("seal", 2.4), B.named(label(r"Kantorovich, Koopmans", font_size=70, color=HEAD), r"Nobel, 1975", GREY_A, 56), buff=0.9), r"but not Dantzig", GREY_A),
            ])
        self.clear_scene()

    def modelling(self):
        t = load("lp")["transport"]
        head = label(r"Modelling: \ Kantorovich's kind of problem", font_size=32).to_edge(UP, buff=0.35)
        P = [np.array([-5.7, 1.5 - 1.9 * i, 0]) for i in range(2)]
        Q = [np.array([-2.6, 2.0 - 1.35 * j, 0]) for j in range(3)]
        plants = VGroup(*[VGroup(Circle(radius=0.34, color=DATA), label(rf"{'AB'[i]}", font_size=24, color=DATA))
                          for i in range(2)])
        stores = VGroup(*[VGroup(Square(side_length=0.58, color=HEAD), label(rf"{j + 1}", font_size=24, color=HEAD))
                          for j in range(3)])
        for g, p in zip(plants, P):
            g.move_to(p)
        for g, q in zip(stores, Q):
            g.move_to(q)
        slab = VGroup(*[label(rf"makes \\ {t['supply'][i]}", font_size=18, color=DATA).next_to(plants[i], LEFT, buff=0.12)
                        for i in range(2)])
        dlab = VGroup(*[label(rf"needs {t['demand'][j]}", font_size=18, color=HEAD).next_to(stores[j], RIGHT, buff=0.12)
                        for j in range(3)])
        roads, flows, amts = VGroup(), VGroup(), VGroup()
        for i in range(2):
            for j in range(3):
                roads.add(Line(P[i], Q[j], buff=0.38, color=GREY_D, stroke_width=1.5))
                x = t["ship"][i][j]
                if x > 0:
                    fl = Line(P[i], Q[j], buff=0.38, color=YES, stroke_width=1.5 + x / 3)
                    flows.add(fl)
                    amts.add(label(rf"{x:.0f}", font_size=19, color=YES).move_to(fl.point_from_proportion(0.8) + 0.2 * UP))
        ctab = grid_table([r"cost per unit", r"store 1", r"store 2", r"store 3"],
                          [[rf"plant {'AB'[i]}"] + [rf"\${c}" for c in t["cost"][i]] for i in range(2)],
                          widths=[1.6, 0.9, 0.9, 0.9], row_h=0.36, font_size=18, mono_cols=(),
                          colors=[[DATA, GREY_A, GREY_A, GREY_A]] * 2)
        ctab.next_to(VGroup(plants, stores, slab, dlab), DOWN, buff=0.45).align_to(slab, LEFT)
        side = VGroup(
            flush(r"one variable per road: \\ $x_{ij}$ units from plant $i$ to store $j$", font_size=21, color=WHITE),
            MathTex(r"\min \sum_{ij} c_{ij} x_{ij}", font_size=30, color=LAM),
            MathTex(r"\text{s.t.} \ \ \sum_j x_{ij} \le s_i,\ \ \sum_i x_{ij} = d_j,\ \ x \ge 0", font_size=28,
                    color=LAM),
            flush(rf"each store from its cheapest plant: \ \${t['naive']}, \\ but plant B can't make 50", font_size=21,
                  color=NO),
            flush(rf"the optimum: \ \${t['total']:.0f}, \\ store 3 split between both plants", font_size=21, color=YES),
            flush(r"the tricks: \ $=$ is two $\le$; \ a free $x$ is $x^+ - x^-$; \\ $\min \max_k \ell_k(x)$ becomes "
                  r"$\min t$ with $\ell_k(x) \le t$; \\ $|x| \le t$ is two inequalities", font_size=20, color=GREY_A),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.28).to_edge(RIGHT, buff=0.4).shift(DOWN * 0.2)
        room = 7.0 - (dlab.get_right()[0] + 0.4)
        if side.width > room:
            side.width = room
            side.to_edge(RIGHT, buff=0.4).shift(DOWN * 0.2)
        with self.voiceover(
            "Most of the work of linear programming is modelling: deciding what the variables are. <bookmark "
            "mark='a'/> Here is the kind of problem Kantorovich, and independently Frank Hitchcock in 1941, studied. "
            "Two plants make thirty and forty units; three stores need twenty, twenty-five and twenty-five; each road "
            "has a cost per unit shipped. <bookmark mark='b'/> Use one variable per road, the amount sent along it. "
            "<bookmark mark='c'/> Minimize the total cost, subject to each plant's capacity and each store's demand. "
            "<bookmark mark='d'/> Serving every store from its cheapest plant would cost three hundred and fifty-five "
            "dollars, but it asks plant B for fifty units, and B makes forty. <bookmark mark='e'/> The optimum costs "
            "three hundred and sixty-five: store three is split between the two plants, and ten units travel the "
            "more expensive road. <bookmark mark='f'/> A handful of tricks bring far more problems into this form. "
            "An equation is two inequalities. A variable that may be negative is the difference of two that may not. "
            "To minimize the largest of several linear costs, add a variable t, require each cost to be at most t, and "
            "minimize t. Absolute values work the same way. That is why so much of operations research is linear "
            "programming."
        ) as vo:
            self.play(FadeIn(head))
            vo.wait_until("a")
            self.play(FadeIn(plants), FadeIn(stores), FadeIn(slab), FadeIn(dlab), LaggedStart(
                *[Create(r) for r in roads], lag_ratio=0.1), FadeIn(ctab))
            vo.wait_until("b")
            self.play(FadeIn(side[0]))
            vo.wait_until("c")
            self.play(FadeIn(side[1]), FadeIn(side[2]))
            vo.wait_until("d")
            self.play(FadeIn(side[3]))
            vo.wait_until("e")
            self.play(FadeIn(side[4]), LaggedStart(*[Create(f) for f in flows], lag_ratio=0.2), FadeIn(amts))
            vo.wait_until("f")
            self.play(FadeIn(side[5]))
        self.wait(0.3)
        self.clear_scene()

    def polytope(self):
        self.ask(r"If a linear program has an optimum, \\ one optimum sits at...", [r"the centre of the region",
                 r"a vertex", r"anywhere at all"], 1,
                 say="If a linear program has a best point, where can you always find one?",
                 reveal="At a vertex: a linear objective improves until it hits a corner.")
        d = load("lp")
        head = label(r"The feasible region is a polytope", font_size=34).to_edge(UP, buff=0.3)
        view = View3(origin=LEFT * 4.6 + DOWN * 0.9, scale=1.15, th=-0.75, ph=0.42, center=(1.2, 1.0, 1.0))
        V, F = d["vertices"], d["faces"]
        poly = always_redraw(lambda: view.polytope(V, F, color=DATA, opacity=0.22))
        ax = always_redraw(lambda: view.axes(3.2))
        lev = ValueTracker(0.0)
        c = np.array(d["c"], float)
        cn = c / np.linalg.norm(c)

        def plane():
            v = lev.get_value()
            # a square patch of the plane c.x = v, centred on its closest point to the region's centre
            p0 = cn * v / np.linalg.norm(c)
            u1 = np.cross(cn, [0, 0, 1.0])
            u1 /= np.linalg.norm(u1)
            u2 = np.cross(cn, u1)
            pts = [p0 + 1.8 * (a * u1 + b * u2) + np.array([1.0, 0.6, 0.8]) - cn * np.dot(cn, [1.0, 0.6, 0.8])
                   for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
            return Polygon(*[view.p(p) for p in pts], stroke_color=HEAD, stroke_width=1.5).set_fill(HEAD, 0.12)
        pl = always_redraw(plane)
        opt = always_redraw(lambda: Dot(view.p(d["opt"]), radius=0.1, color=HEAD))
        vdots = always_redraw(lambda: VGroup(*[Dot(view.p(v), radius=0.05, color=WHITE) for v in V]))
        side = VGroup(
            flush('half-spaces form a convex polyhedron; \\\\ this bounded example is a polytope', font_size=28,
                  color=DATA),
            label(rf"this one has {len(V)} vertices", font_size=28, color=WHITE),
            flush(r"the objective's level sets are parallel planes, \\ $5x_1 + 4x_2 + 3x_3 = v$", font_size=28,
                  color=HEAD),
            flush(rf"push the plane until it last touches: \\ a \textbf{{vertex}}, \ $x = (2, 0, 1)$, \ value "
                  rf"{d['opt_value']:.0f}", font_size=28, color=YES),
            flush(r"a linear function on a polytope is maximized at a vertex: \\ finitely many places to look",
                  font_size=28, color=GREY_A),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.4).to_edge(RIGHT, buff=0.4)
        if side.width > 7.6:
            side.width = 7.6
            side.to_edge(RIGHT, buff=0.4)
        with self.voiceover(
            (
            'Each linear inequality cuts space in half; their intersection is a convex polyhedron, which may be '
            "unbounded. <bookmark mark='a'/> Our particular three-product region is bounded, so it is a "
            "polytope, with the coordinate planes among its walls. <bookmark mark='b'/> Exact rational plane "
            "intersections give its six vertices. <bookmark mark='c'/> Points with the same profit lie on "
            "parallel objective planes. <bookmark mark='d'/> Push a plane towards greater profit until it last "
            'touches our region: two units of product one and one of product three, earning thirteen. <bookmark '
            "mark='e'/> A nonempty bounded polytope has a vertex attaining the maximum of every linear "
            'objective. This gives finitely many candidates, but their number can grow exponentially with the '
            'dimension.'
        )
        ) as vo:
            poly.wide_shot = True           # the solid turns: the camera stands back and lets it
            self.play(FadeIn(head), FadeIn(ax), FadeIn(poly), FadeIn(vdots))
            vo.wait_until("a")
            self.play(FadeIn(side[0]), view.th.animate.set_value(-0.25), run_time=3.0)
            vo.wait_until("b")
            self.play(FadeIn(side[1]), view.th.animate.set_value(-0.9), run_time=3.0)
            vo.wait_until("c")
            self.add(pl)
            self.play(FadeIn(side[2]), lev.animate.set_value(6.0), run_time=2.0)
            vo.wait_until("d")
            self.play(lev.animate.set_value(13.0), run_time=3.0)
            self.add(opt)
            self.play(FadeIn(side[3]), Flash(opt.get_center(), color=HEAD))
            vo.wait_until("e")
            self.play(FadeIn(side[4]), view.th.animate.set_value(-1.2), run_time=2.5)
        for m in (poly, ax, pl, opt, vdots):
            m.clear_updaters()
        self.wait(0.3)
        self.clear_scene()
