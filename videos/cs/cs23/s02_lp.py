from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs23.common import (CTRL, DATA, HEAD, LAM, NO, PART, YES, View3, grid_table, load, mono, words)


class LinearPrograms(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.history()
        self.modelling()
        self.polytope()

    def way_in(self):
        with self.voiceover(
            "A farmer has one field, one tractor and one short summer. Wheat, or potatoes? <bookmark mark='a'/> "
            "Every row of the one is a row less of the other. <bookmark mark='b'/> An old hand will make a good "
            "guess, and do quite well. <bookmark mark='c'/> But suppose you want to be sure that no other plan "
            "would earn a penny more. What would you have to write down?"
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(picture("tractor > wheat + ?"), r"wheat, or potatoes?"),
                B.Panel(B.bars([(5,'','wheat','#FFD166'),(2,'','potatoes','#FF9F43')],2.6,1.3,0.9), r"more of one, less of the other"),
                B.Panel(picture("p1 > light_bulb"), r"a good guess does well"),
                B.Panel(picture("clipboard > seal + ?"), r"but is it the best?"),
            ])
        self.clear_scene()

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
            
            "A linear program asks for the most you can get, while obeying a list of limits. Everything in it is "
            "a straight line. <bookmark mark='a'/> Here's a small one, from Vašek Chvátal's textbook. Three "
            "products earn five, four and three. On the left is what each one uses up, and on the right is how "
            "much there is. <bookmark mark='b'/> You can write the whole thing in one line, with matrices. "
            "<bookmark mark='c'/> In 1939 Leonid Kantorovich wrote down problems like this, to plan plywood "
            "production in Leningrad. <bookmark mark='d'/> George Dantzig met them in 1947, making schedules for "
            "the US Air Force. Programming still meant planning then. <bookmark mark='e'/> Kantorovich and "
            "Tjalling Koopmans shared the 1975 Nobel prize in economics for it. Dantzig, famously, didn't."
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
            
            "The real work is deciding what your unknowns are. <bookmark mark='a'/> Two plants make thirty and "
            "forty units. Three stores need twenty, twenty-five and twenty-five. And each road has a price per "
            "unit. Kantorovich studied problems like this, and so did Frank Hitchcock in 1941. <bookmark "
            "mark='b'/> Take one unknown for each road: how much goes along it. <bookmark mark='c'/> Now make the "
            "total cost as small as you can. No plant may send more than it makes, and every store must get what "
            "it needs. <bookmark mark='d'/> Could every store just use its cheapest plant? That would cost three "
            "hundred and fifty-five dollars. But it asks plant B for fifty units, and B only makes forty. "
            "<bookmark mark='e'/> The best plan costs three hundred and sixty-five. Store three is served by both "
            "plants, and ten units take the dearer road. <bookmark mark='f'/> With a few tricks, many more "
            "problems fit this shape. An equation is two limits at once. A number that may be negative is one "
            "positive number minus another. And to make the largest of several costs small, give it a name, t, "
            "keep every cost below t, and push t down. Absolute values work the same way. That's why so much "
            "planning in the world is linear programming."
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
            
            "Each limit cuts space in two with a flat wall, and you may only be on one side. What's left is a "
            "shape with flat faces. <bookmark mark='a'/> Ours is closed on every side. That's called a polytope. "
            "<bookmark mark='b'/> It has six corners, and we worked them out exactly. <bookmark mark='c'/> All "
            "the plans that earn the same lie on a flat sheet. <bookmark mark='d'/> Push the sheet towards more "
            "profit, until it's just about to leave the shape. It last touches a corner: two of product one and "
            "one of product three. That earns thirteen. <bookmark mark='e'/> And it's always so. However you tilt "
            "the sheet, some corner is among the best. So you only need to check the corners. But with many "
            "dimensions, there can be a monstrous number of them."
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
