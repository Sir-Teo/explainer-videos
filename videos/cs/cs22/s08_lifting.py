from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from explainer.cs.algo import geometry as G
from videos.cs.cs22.common import (CTRL, DATA, HEAD, LAM, NO, PART, YES, load, mono, words)

ORG = np.array([-2.6, -1.25, 0.0])
XY = 1.45
KZ = 0.42


class Lifting(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.tour()
        self.determinant()

    def way_in(self):
        with self.voiceover(
            "There's a net of triangles drawn on the floor, and you can't make out the rule behind it. <bookmark "
            "mark='a'/> Then somebody switches on the light. <bookmark mark='b'/> It was never a drawing. It's "
            "the shadow of something simple that hangs above your head. <bookmark mark='c'/> We're about to do "
            "the same, and it's one of the loveliest surprises in geometry."
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(B.row(VGroup(*[Line(a,b,color='#5AC8FA',stroke_width=4) for a,b in (([-2.2,-1.2,0],[0,-1.4,0]),([0,-1.4,0],[2.2,-1,0]),([-2.2,-1.2,0],[-1.2,0.2,0]),([0,-1.4,0],[-1.2,0.2,0]),([0,-1.4,0],[0.9,0.1,0]),([2.2,-1,0],[0.9,0.1,0]),([-1.2,0.2,0],[0.9,0.1,0]),([-1.2,0.2,0],[-0.2,1.5,0]),([0.9,0.1,0],[-0.2,1.5,0]),([2.2,-1,0],[2.0,1.2,0]),([0.9,0.1,0],[2.0,1.2,0]),([-0.2,1.5,0],[2.0,1.2,0]),([-2.2,-1.2,0],[-2.1,1.3,0]),([-1.2,0.2,0],[-2.1,1.3,0]),([-2.1,1.3,0],[-0.2,1.5,0]))]), B.say_('?', '#FFD166', 130), buff=1.0), r"what's the rule here?"),
                B.Panel(picture("light_bulb"), r"somebody switches on the light"),
                B.Panel(B.row(B.pic('polytope',2.6), B.arrow(), VGroup(*[Line(a,b,color='#5AC8FA',stroke_width=4) for a,b in (([-2.2,-1.2,0],[0,-1.4,0]),([0,-1.4,0],[2.2,-1,0]),([-2.2,-1.2,0],[-1.2,0.2,0]),([0,-1.4,0],[-1.2,0.2,0]),([0,-1.4,0],[0.9,0.1,0]),([2.2,-1,0],[0.9,0.1,0]),([-1.2,0.2,0],[0.9,0.1,0]),([-1.2,0.2,0],[-0.2,1.5,0]),([0.9,0.1,0],[-0.2,1.5,0]),([2.2,-1,0],[2.0,1.2,0]),([0.9,0.1,0],[2.0,1.2,0]),([-0.2,1.5,0],[2.0,1.2,0]),([-2.2,-1.2,0],[-2.1,1.3,0]),([-1.2,0.2,0],[-2.1,1.3,0]),([-2.1,1.3,0],[-0.2,1.5,0]))]), buff=0.7), r"it was a shadow all along"),
                B.Panel(picture("eye + polytope"), r"look up"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(7, r"The lifting map", r"Why is Delaunay the shadow of a hull?", lit=(1979, 1986), extra=((1979, r"Brown"), (1986, r"Edelsbrunner--Seidel")), part=PART, said="Chapter seven. The lifting map.")

    def tour(self):
        self.ask(r"Lift the points onto $z = x^2 + y^2$. \\ The Delaunay triangulation appears as...",
                 [r"the upper hull", r"the lower convex hull"], 1,
                 say="Lift every point up onto the paraboloid z equals x squared plus y squared. Where does the Delaunay "
                     "triangulation appear?",
                 reveal="As the lower convex hull, seen from below.")
        d = load("lifting")
        P = [tuple(p) for p in d["P"]]
        lower = [tuple(int(i) for i in t) for t in d["lower"]]
        th = ValueTracker(-0.5)          # azimuth
        ph = ValueTracker(PI / 2)       # elevation: pi/2 looks straight down
        lam = ValueTracker(0.0)         # how far the points are lifted
        circ = ValueTracker(0.0)        # the lifted circle's visibility
        t0 = lower[len(lower) // 2]
        cx, cy, cr = G._circumcircle(*[P[i] for i in t0])

        def proj(x, y, z):
            a, e = th.get_value(), ph.get_value()
            x1 = x * np.cos(a) - y * np.sin(a)
            y1 = x * np.sin(a) + y * np.cos(a)
            return ORG + np.array([x1 * XY, (y1 * np.sin(e) + z * KZ * np.cos(e)) * XY, 0.0])

        def lifted(i):
            x, y = P[i]
            return proj(x, y, lam.get_value() * (x * x + y * y))

        def scene3d():
            g = VGroup()
            L = lam.get_value()
            if L > 0.01:
                for rho in (0.6, 1.2, 1.8, 2.3):
                    pts = [proj(rho * np.cos(t), rho * np.sin(t), L * rho * rho) for t in np.linspace(0, TAU, 61)]
                    g.add(VMobject(color=GREY_D, stroke_width=1).set_points_as_corners(pts))
                for t in np.linspace(0, TAU, 13)[:-1]:
                    pts = [proj(r_ * np.cos(t), r_ * np.sin(t), L * r_ * r_) for r_ in np.linspace(0, 2.3, 24)]
                    g.add(VMobject(color=GREY_D, stroke_width=1).set_points_as_corners(pts))
            for t in lower:
                g.add(Polygon(*[lifted(i) for i in t], color=YES, stroke_width=1.6).set_fill(YES, 0.12 + 0.2 * L))
            if L > 0.01:
                for t in lower:
                    g.add(Polygon(*[proj(*P[i], 0) for i in t], color=GREY_B, stroke_width=0.8))
            for i in range(len(P)):
                if L > 0.01:
                    g.add(DashedLine(proj(*P[i], 0), lifted(i), color=GREY_D, stroke_width=1, dash_length=0.05))
                g.add(Dot(lifted(i), radius=0.055, color=HEAD))
            c = circ.get_value()
            if c > 0.01:
                ring = [proj(cx + cr * np.cos(t), cy + cr * np.sin(t), 0) for t in np.linspace(0, TAU, 73)]
                g.add(VMobject(color=LAM, stroke_width=2.5, stroke_opacity=c).set_points_as_corners(ring))
                up = [proj(cx + cr * np.cos(t), cy + cr * np.sin(t),
                           L * ((cx + cr * np.cos(t)) ** 2 + (cy + cr * np.sin(t)) ** 2)) for t in np.linspace(0, TAU, 73)]
                g.add(VMobject(color=NO, stroke_width=3, stroke_opacity=c).set_points_as_corners(up))
            return g
        world = always_redraw(scene3d)
        head = label(r"Lift every point onto a paraboloid", font_size=32).to_edge(UP, buff=0.3)
        side = VGroup(
            label(r"the Delaunay triangulation, \ seen from above", font_size=21, color=YES),
            MathTex(r"(x, y) \;\mapsto\; (x,\ y,\ x^2 + y^2)", font_size=30, color=HEAD),
            flush(r"the lifted points are in convex position; \\ take the \textbf{lower} hull", font_size=21,
                  color=WHITE),
            flush(r"a circle in the plane lifts to a curve \\ on a plane through the paraboloid", font_size=21,
                  color=NO),
            label(r"inside the circle $\iff$ \ below that plane", font_size=21, color=LAM),
            flush(r"empty circle $\iff$ every other point above \\ $\iff$ a face of the lower hull", font_size=21,
                  color=YES),
            flush(r"so: \ Delaunay $=$ the lower hull's shadow \\ (Brown, 1979; \ in any dimension: \\ "
                  r"Edelsbrunner and Seidel, 1986)", font_size=21, color=GREY_A),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.26).to_edge(RIGHT, buff=0.35)
        if side.width > 5.3:
            side.width = 5.3
            side.to_edge(RIGHT, buff=0.35)
        with self.voiceover(
            "Here is the most beautiful fact in this part. <bookmark mark='a'/> Take the Delaunay triangulation of "
            "some points, seen from above. <bookmark mark='b'/> Now lift every point straight up, onto the "
            "paraboloid z equals x squared plus y squared. <bookmark mark='c'/> The lifted points sit on a convex "
            "bowl, so all of them are on the three-dimensional convex hull. Look at the hull from below: its faces "
            "are triangles. <bookmark mark='d'/> Why those triangles? Take a circle in the plane. Its points, "
            "lifted, all lie on one plane, because on the circle x squared plus y squared is a linear function of x "
            "and y. <bookmark mark='e'/> A point inside the circle lifts to below that plane, and a point outside "
            "lifts to above it. <bookmark mark='f'/> So a circle through three sites is empty exactly when every "
            "other lifted point is above the plane through those three: exactly when the three lifted points form a "
            "face of the lower hull. <bookmark mark='g'/> The Delaunay triangulation is the shadow of the lower "
            "convex hull of the lifted points. Kevin Brown saw it in 1979, and it holds in every dimension: Delaunay "
            "in d dimensions is a hull in d plus one."
        ) as vo:
            self.play(FadeIn(head))
            self.add(world)
            vo.wait_until("a")
            self.play(FadeIn(side[0]))
            vo.wait_until("b")
            self.play(FadeIn(side[1]), ph.animate.set_value(0.42), run_time=2.0)
            self.play(lam.animate.set_value(1.0), run_time=2.0)
            vo.wait_until("c")
            self.play(FadeIn(side[2]), th.animate.set_value(0.9), run_time=5.0, rate_func=smooth)
            vo.wait_until("d")
            self.play(FadeIn(side[3]), circ.animate.set_value(1.0), run_time=1.5)
            self.play(th.animate.set_value(0.2), run_time=3.0)
            vo.wait_until("e")
            self.play(FadeIn(side[4]))
            vo.wait_until("f")
            self.play(FadeIn(side[5]), ph.animate.set_value(0.15), run_time=3.0)
            vo.wait_until("g")
            self.play(FadeIn(side[6]), circ.animate.set_value(0.0), ph.animate.set_value(PI / 2),
                      lam.animate.set_value(0.0), run_time=4.0)
        world.clear_updaters()
        self.wait(0.3)
        self.clear_scene()

    def determinant(self):
        d = load("lifting")
        def lift():
            f = lambda x: 0.42 * x * x
            c = FunctionGraph(f, x_range=[-2.9, 2.9], stroke_width=7, color=LAM)
            g = VGroup(c, Line(LEFT * 3.2, RIGHT * 3.2, stroke_width=4, color=GREY_C).shift(DOWN * 0.5))
            for x, k in ((-2.2, YES), (-0.7, HEAD), (1.1, HEAD), (2.5, YES)):
                g.add(DashedLine([x, -0.5, 0], [x, f(x), 0], color=k, stroke_width=4), Dot([x, -0.5, 0], radius=0.11, color=k), Dot([x, f(x), 0], radius=0.14, color=k))
            return g.add(Line([-2.2, f(-2.2), 0], [2.5, f(2.5), 0], stroke_width=5, color=YES))
        
        
        def circ():
            at = [np.array([1.6 * np.cos(t), 1.6 * np.sin(t), 0]) for t in (0.2, 2.3, 4.3)]
            dots = [(q, n, YES) for q, n in zip(at, "abc")] + [(np.array([0.2, 0.15, 0]), "d", HEAD)]
            return VGroup(Circle(radius=1.6, stroke_width=6, color=YES, fill_opacity=0.1), *[VGroup(Dot(q, radius=0.13, color=c), MathTex(n, font_size=64, color=c).next_to(q, RIGHT if n in "ad" else LEFT, buff=0.2)) for q, n, c in dots])
        
        
        def quad(k):
            p = [np.array(q, float) for q in ((-1.6, 0, 0), (0, -1.1, 0), (1.6, 0, 0), (0, 1.1, 0))]
            a, b = ((p[0], p[2]), (p[1], p[3]))[k]
            return VGroup(Polygon(*p, stroke_width=6, color=DATA), Line(a, b, stroke_width=8, color=(NO, YES)[k]), *[Dot(q, radius=0.11) for q in p])
        
        
        def envelope():
            xs = np.linspace(-3, 3, 241)
            t = [-2.3, -0.8, 0.9, 2.4]
            L = np.array([0.7 * a * xs - 0.35 * a * a for a in t])
            g = VGroup()
            for v in L:
                s = np.flatnonzero(v > -1.0)
                g.add(Line([xs[s[0]], v[s[0]], 0], [xs[s[-1]], v[s[-1]], 0], stroke_width=3, color=GREY_C))
            top = L.max(0)
            g.add(VMobject(stroke_color=HEAD, stroke_width=9).set_points_as_corners([np.array([x, y, 0]) for x, y in zip(xs, top)]), *[Dot([a, 0.35 * a * a, 0], radius=0.13, color=DATA) for a in t])
            return g
        with self.voiceover(
            
            "This also explains the test with the circle. <bookmark mark='a'/> Write down the four points with "
            "their heights, and work out one number. <bookmark mark='b'/> If a, b and c go round to the left, "
            "then plus means that d lies below their plane, and inside their circle. Go round the other way, and "
            "the sign flips. <bookmark mark='c'/> Here it comes to ninety-six, in two different ways. It's the "
            "left-or-right test again, one dimension up. <bookmark mark='d'/> And every flip pushes the surface "
            "down a little. It can't go down for ever, so the flipping has to stop. <bookmark mark='e'/> You can "
            "get the pizzerias from it as well. Lay a flat sheet against the bowl at each point, and look down "
            "from above. <bookmark mark='f'/> We built it both ways, and got the same triangles."
        ) as vo:
            B.storyboard(self, vo, "abcdef", [
                B.Panel(lift(), r"in-circle is orientation, one dimension up", HEAD),
                B.Panel(pix.math(r"\det\begin{pmatrix} a_x & a_y & a_x^2 + a_y^2 & 1 \\ b_x & b_y & b_x^2 + b_y^2 & 1 \\ c_x & c_y & c_x^2 + c_y^2 & 1 \\ d_x & d_y & d_x^2 + d_y^2 & 1\end{pmatrix}", LAM, 84), r"four lifted points, one sign", LAM),
                B.Panel(circ(), r"positive: $d$ lies inside the circle", WHITE),
                B.Panel(B.row(B.named(B.say_(f"{d['det4']:.0f}", YES, 160), r"$4 \times 4$", GREY_A, 54), label("=", font_size=130), B.named(B.say_(f"{d['incircle']:.0f}", YES, 160), r"$3 \times 3$", GREY_A, 54), buff=0.9), r"the two determinants agree exactly", YES),
                B.Panel(B.row(quad(0), B.arrow(), quad(1), buff=0.9), r"each flip lowers the surface, so flipping ends", HEAD),
                B.Panel(envelope(), r"Voronoi: the upper envelope of tangent planes", DATA),
                B.Panel(B.row(pix.box(r"lower hull", LAM, 62), label("=", font_size=120), pix.box(r"Delaunay", DATA, 62), pix.tick(1.1), buff=0.6), r"checked on our own points", GREY_A),
            ])
        self.clear_scene()
