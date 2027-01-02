from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from explainer.cs.algo import geometry as G
from videos.cs.cs22.common import (CTRL, DATA, HEAD, LAM, NO, PART, YES, fit, grid_table, load, mono, words)


def edges_of(tris):
    out = set()
    for t in tris:
        a, b, c = t
        out |= {frozenset((a, b)), frozenset((b, c)), frozenset((a, c))}
    return out


class Delaunay(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.empty_circles()
        self.flips()
        self.uses()
        self.emst()

    def way_in(self):
        with self.voiceover(
            "You've measured the height of two hundred places in the hills, and now you want to build a model. So "
            "you join them up with triangles. <bookmark mark='a'/> But how? If a triangle is long and thin, the "
            "middle of a valley takes its height from a hill far away. <bookmark mark='b'/> The model comes out "
            "as splinters. <bookmark mark='c'/> There are endless ways to draw the triangles. Is one of them the "
            "best?"
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(B.row(B.pic('map_dots',2.6), B.arrow(), VGroup(*[Line(a,b,color='#5AC8FA',stroke_width=4) for a,b in (([-2.2,-1.2,0],[0,-1.4,0]),([0,-1.4,0],[2.2,-1,0]),([-2.2,-1.2,0],[-1.2,0.2,0]),([0,-1.4,0],[-1.2,0.2,0]),([0,-1.4,0],[0.9,0.1,0]),([2.2,-1,0],[0.9,0.1,0]),([-1.2,0.2,0],[0.9,0.1,0]),([-1.2,0.2,0],[-0.2,1.5,0]),([0.9,0.1,0],[-0.2,1.5,0]),([2.2,-1,0],[2.0,1.2,0]),([0.9,0.1,0],[2.0,1.2,0]),([-0.2,1.5,0],[2.0,1.2,0]),([-2.2,-1.2,0],[-2.1,1.3,0]),([-1.2,0.2,0],[-2.1,1.3,0]),([-2.1,1.3,0],[-0.2,1.5,0]))]), buff=0.7), r"join the heights with triangles"),
                B.Panel(Polygon([-4,-0.5,0],[4,0.2,0],[3.2,0.7,0], color='#FF7A7A', fill_opacity=0.35, stroke_width=6), r"long and thin is bad"),
                B.Panel(VGroup(*[Polygon([-3.6,-1.5+0.45*k,0],[3.6,-1.2+0.45*k,0],[3.0-0.7*k,-0.9+0.45*k,0], color='#FF9F43', fill_opacity=0.3, stroke_width=4) for k in range(6)]), r"a hill made of splinters"),
                B.Panel(VGroup(Triangle(color='#4CD98A', fill_opacity=0.35, stroke_width=6).scale(1.5)), r"which triangles are best?"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(6, r"Delaunay triangulations", r"Which triangulation is the best?", lit=(1934, 1977), extra=((1934, r"Delaunay"), (1977, r"Lawson's flips")), part=PART, said="Chapter six. Delaunay triangulations.")

    def empty_circles(self):
        self.ask(r"In a Delaunay triangulation, \\ what is always empty?", [r"every triangle's circumcircle",
                 r"every edge's midpoint"], 0,
                 say="What is always empty in a Delaunay triangulation?",
                 reveal="Every triangle's circumcircle: no other site lies inside it.")
        d = load("voronoi")
        sites = [tuple(s) for s in d["sites"]]
        tris = [tuple(t) for t in d["tris"]]
        f, s = fit(sites, center=LEFT * 2.2 + DOWN * 0.3, w=8.0, h=5.0)
        head = label(r"The empty-circle triangulation", font_size=34).to_edge(UP, buff=0.3)
        sd = VGroup(*[Dot(f(p), radius=0.07, color=HEAD) for p in sites])
        E = VGroup(*[Line(f(sites[min(e)]), f(sites[max(e)]), color=YES, stroke_width=2.2) for e in edges_of(tris)])
        circles = VGroup()
        cc = sorted((G._circumcircle(*[sites[i] for i in t]) for t in tris), key=lambda c: c[2])
        for ux, uy, r in cc[2:len(cc) // 2:max(1, len(cc) // 10)][:4]:
            circles.add(Circle(radius=r * s, color=LAM, stroke_width=1.8).move_to(f((ux, uy))))
        from videos.cs.cs22.s06_voronoi import voronoi_edges
        V = VGroup(*[DashedLine(f(a), f(b), color=DATA, stroke_width=1.6, dash_length=0.08)
                     for a, b, _ in voronoi_edges(sites, tris)
                     if max(abs(a[0]), abs(b[0])) < 7 and max(abs(a[1]), abs(b[1])) < 4])
        side = VGroup(
            flush(r"Delaunay (1934): \ join three sites \\ when the circle through them \\ is \textbf{empty}",
                  font_size=22, color=YES),
            flush(r"the triangles of the Voronoi vertices: \\ the two diagrams are \textbf{dual}", font_size=22,
                  color=DATA),
            label(r"the in-circle test decides it:", font_size=22, color=WHITE),
            MathTex(r"\det\begin{pmatrix} a_x - d_x & a_y - d_y & |a - d|^2 \\ b_x - d_x & b_y - d_y & |b - d|^2 \\ "
                    r"c_x - d_x & c_y - d_y & |c - d|^2 \end{pmatrix} > 0", font_size=26, color=LAM),
            label(r"$d$ inside the circle of $abc$ \ (counter-clockwise)", font_size=20, color=GREY_A),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.28).to_edge(RIGHT, buff=0.35)
        if side.width > 5.0:
            side.width = 5.0
            side.to_edge(RIGHT, buff=0.35)
        with self.voiceover(
            
            "So which triangles are best? <bookmark mark='a'/> Boris Delaunay gave an answer in 1934. Join three "
            "points if the circle through them has no other point inside. <bookmark mark='b'/> You've seen those "
            "circles already, where three borders meet. So it's the map of the pizzerias again, seen from the "
            "other side: join two shops whenever their regions touch. <bookmark mark='c'/> And whether a point is "
            "inside a circle comes down to one sign, just like left or right. It can be worked out exactly too."
        ) as vo:
            self.play(FadeIn(head), FadeIn(sd))
            vo.wait_until("a")
            self.play(LaggedStart(*[Create(e) for e in E], lag_ratio=0.03), FadeIn(side[0]), run_time=2.0)
            self.play(LaggedStart(*[Create(c) for c in circles], lag_ratio=0.3), run_time=2.0)
            vo.wait_until("b")
            self.play(FadeOut(circles), LaggedStart(*[Create(v) for v in V], lag_ratio=0.03), FadeIn(side[1]),
                      run_time=2.0)
            vo.wait_until("c")
            self.play(FadeIn(side[2]), FadeIn(side[3]), FadeIn(side[4]))
        self.wait(0.3)
        self.clear_scene()

    def flips(self):
        d = load("delaunay")
        P = [tuple(p) for p in d["P"]]
        f, s = fit(P, center=LEFT * 2.6 + DOWN * 0.35, w=7.0, h=5.6)
        head = label(r"Lawson's flips", font_size=34).to_edge(UP, buff=0.3)
        sd = VGroup(*[Dot(f(p), radius=0.07, color=HEAD) for p in P])
        lines = {}
        for e in edges_of([tuple(t) for t in d["T0"]]):
            a, b = sorted(e)
            lines[e] = Line(f(P[a]), f(P[b]), color=GREY_B, stroke_width=2)
        side = VGroup(
            flush(r"start from any triangulation: \\ here, \ a sweep from left to right", font_size=22, color=WHITE),
            label(rf"smallest angle: \ {d['min0']:.2f}$^\circ$", font_size=22, color=NO),
            flush(r"an edge is \textbf{illegal} if the opposite corner \\ lies inside the triangle's circle: \ "
                  r"\textbf{flip} it", font_size=22, color=LAM),
            flush(rf"{d['flips']} flips later, \ none is illegal: \\ the Delaunay triangulation", font_size=22,
                  color=YES),
            flush(rf"smallest angle: \ {d['min1']:.2f}$^\circ$, \ the largest possible \\ (Sibson, 1978)", font_size=22,
                  color=YES),
            flush(r"why it stops: \ every flip lowers the surface \\ of chapter 7's lifted triangles", font_size=21,
                  color=GREY_A),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.28).to_edge(RIGHT, buff=0.4)
        if side.width > 5.6:
            side.width = 5.6
            side.to_edge(RIGHT, buff=0.4)
        seq = d["seq"]
        a0, b0, c0, d0 = seq[0]
        ux, uy, r = G._circumcircle(P[a0], P[b0], P[c0])
        bad = Circle(radius=r * s, color=NO, stroke_width=2).move_to(f((ux, uy)))
        with self.voiceover(
            
            "How do you get there? In 1977 Charles Lawson said: start anywhere. <bookmark mark='a'/> These "
            "triangles were made by joining up the points from left to right, and they're full of splinters. "
            "<bookmark mark='b'/> The thinnest angle is less than half a degree. <bookmark mark='c'/> Look at two "
            "triangles that share a side. If the far corner of one is inside the circle of the other, that side "
            "is wrong. Take it out, and put in the other diagonal. Then do it again. <bookmark mark='d'/> After "
            "seventeen flips nothing is wrong any more, and there's the best one. <bookmark mark='e'/> The "
            "smallest angle has grown tenfold. Robin Sibson proved that no other way of joining these points has "
            "a larger one. <bookmark mark='f'/> But why does it ever stop? The next chapter has the answer, and "
            "it needs another dimension."
        ) as vo:
            self.play(FadeIn(head), FadeIn(sd))
            vo.wait_until("a")
            self.play(LaggedStart(*[Create(x) for x in lines.values()], lag_ratio=0.03), FadeIn(side[0]),
                      run_time=2.0)
            vo.wait_until("b")
            self.play(FadeIn(side[1]))
            vo.wait_until("c")
            self.play(FadeIn(side[2]), Create(bad), Indicate(lines[frozenset((a0, b0))], color=NO))
            self.play(FadeOut(bad))
            vo.wait_until("d")
            for a, b, c, dd in seq:
                old = lines.pop(frozenset((a, b)))
                new = Line(f(P[c]), f(P[dd]), color=YES, stroke_width=2.4)
                lines[frozenset((c, dd))] = new
                self.play(old.animate.set_color(NO), run_time=0.1)
                self.play(ReplacementTransform(old, new), run_time=0.15)
            self.play(FadeIn(side[3]), *[x.animate.set_color(YES) for x in lines.values()])
            vo.wait_until("e")
            self.play(FadeIn(side[4]))
            vo.wait_until("f")
            self.play(FadeIn(side[5]))
        self.wait(0.3)
        self.clear_scene()

    def uses(self):
        def tri(n=16, circle=False, mst=False, w=6.4, h=3.4, seed=5):
            from scipy.spatial import Delaunay as Dl
            rng = np.random.default_rng(seed)
            p = np.vstack([[[-w / 2, -h / 2], [w / 2, -h / 2], [w / 2, h / 2], [-w / 2, h / 2]], np.c_[rng.uniform(-w / 2, w / 2, n), rng.uniform(-h / 2, h / 2, n)]])
            T = Dl(p)
            es = {tuple(sorted((int(s[i]), int(s[j])))) for s in T.simplices for i, j in ((0, 1), (1, 2), (0, 2))}
            keep = set()
            if mst:
                root = list(range(len(p)))
                def find(x):
                    while root[x] != x:
                        x = root[x]
                    return x
                for a, b in sorted(es, key=lambda e: np.linalg.norm(p[e[0]] - p[e[1]])):
                    if find(a) != find(b):
                        root[find(a)] = find(b)
                        keep.add((a, b))
            g = VGroup(*[Line([*p[a], 0], [*p[b], 0], stroke_width=9 if (a, b) in keep else 3.5, color=LAM if (a, b) in keep else GREY_C if mst else DATA) for a, b in sorted(es)], *[Dot([*q, 0], radius=0.09) for q in p])
            if circle:
                # the empty circle of the largest triangle whose circle stays in the frame
                best = None
                for s in T.simplices:
                    (ax, ay), (bx, by), (cx, cy) = p[s]
                    d = 2 * (ax * (by - cy) + bx * (cy - ay) + cx * (ay - by))
                    o = np.array([((ax * ax + ay * ay) * (by - cy) + (bx * bx + by * by) * (cy - ay) + (cx * cx + cy * cy) * (ay - by)) / d,
                                  ((ax * ax + ay * ay) * (cx - bx) + (bx * bx + by * by) * (ax - cx) + (cx * cx + cy * cy) * (bx - ax)) / d])
                    r = np.linalg.norm(o - p[s][0])
                    if abs(o[0]) + r < w / 2 + 0.3 and abs(o[1]) + r < h / 2 + 0.1 and (best is None or r > best[1]):
                        best = o, r
                g.add(Circle(radius=best[1], stroke_width=7, color=HEAD, fill_opacity=0.12).move_to([*best[0], 0]))
            return g
        
        
        def terrain():
            from scipy.spatial import Delaunay as Dl
            rng = np.random.default_rng(3)
            p = np.array([(x + rng.uniform(-0.25, 0.25), y + rng.uniform(-0.25, 0.25)) for x in range(-3, 4) for y in range(-2, 3)])
            z = 1.7 * np.exp(-((p[:, 0] - 0.8) ** 2 + p[:, 1] ** 2) / 2.2) + 0.9 * np.exp(-((p[:, 0] + 1.9) ** 2 + (p[:, 1] - 0.6) ** 2) / 1.0)
            q = np.c_[1.25 * p[:, 0] + 0.45 * p[:, 1], 0.5 * p[:, 1] + 1.25 * z - 0.5, 0 * z]
            order = sorted(Dl(p).simplices, key=lambda s: -p[s][:, 1].mean())
            return VGroup(*[Polygon(*q[s], stroke_width=2.5, color=DATA, fill_color=interpolate_color(ManimColor("#14324f"), ManimColor(YES), float(min(1, z[s].mean() / 1.4))), fill_opacity=1) for s in order])
        with self.voiceover(
            
            "What is it good for? <bookmark mark='a'/> Engineers use it to cut up bridges and wings for "
            "simulation. They add extra points until no triangle is too thin. If the shape itself has a very "
            "sharp corner, though, that corner stays. <bookmark mark='b'/> It turns scattered heights into a "
            "landscape. <bookmark mark='c'/> And everybody's nearest neighbour is joined to them in it. So is the "
            "shortest network that connects all the points. We'll check that next. <bookmark mark='e'/> You can "
            "build it in n log n steps, with a sweep, by splitting, or by adding points in random order. Our own "
            "version is simpler, and we don't claim that for it."
        ) as vo:
            B.storyboard(self, vo, "abce", [
                B.Panel(tri(circle=True), r"what the empty circles buy", HEAD),
                B.Panel(tri(n=40), r"meshes without slivers, for simulation", YES),
                B.Panel(terrain(), r"terrain from scattered heights", DATA),
                B.Panel(tri(mst=True), r"nearest neighbours and the shortest tree, inside", LAM),
                B.Panel(B.row(pix.math(r"n \log n", YES, 170), B.pic("shuffle", 2.2), buff=1.1), r"a sweep, a split, or random insertion", WHITE),
            ])
        self.clear_scene()

    def emst(self):
        d = load("emst")
        P = [tuple(p) for p in d["P"]]
        f, s = fit(P, center=LEFT * 4.0 + DOWN * 0.35, w=5.2, h=5.6)
        head = label(r"The minimum spanning tree lives in the triangulation", font_size=30).to_edge(UP, buff=0.3)
        sd = VGroup(*[Dot(f(p), radius=0.05, color=HEAD) for p in P])
        D = VGroup(*[Line(f(P[int(a)]), f(P[int(b)]), color=GREY_D, stroke_width=1.2) for a, b in d["delaunay"]])
        T = VGroup(*[Line(f(P[int(a)]), f(P[int(b)]), color=YES, stroke_width=3) for a, b in d["mst"]])
        rows = [[words(r["n"]), words(r["delaunay_edges"]), words(r["pairs"]), r"yes" if r["same"] else r"NO",
                 f"{r['t_delaunay']:.2f} s", f"{r['t_prim']:.2f} s"] for r in d["rows"]]
        tab = grid_table([r"points", r"Delaunay edges", r"all pairs", 'same weight', r"via Delaunay", r"Prim"],
                         rows, widths=[1.2, 1.8, 1.9, 1.3, 1.6, 1.0], row_h=0.44, font_size=20, mono_cols=(),
                         colors=[[WHITE, YES, NO, YES, YES, GREY_A]] * len(rows))
        side = VGroup(
            flush(r"if an MST edge $ab$ were not Delaunay, \\ some point inside the circle on $ab$ \\ would give "
                  r"a shorter swap", font_size=21, color=WHITE),
            tab,
            flush(r"Kruskal over $3n$ edges instead of $n^2/2$: \\ $O(n \log n)$ in all \ (Shamos and Hoey, 1975)",
                  font_size=21, color=LAM),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.35).to_edge(RIGHT, buff=0.3)
        if side.width > 7.2:
            side.width = 7.2
        side.to_edge(RIGHT, buff=0.3)
        with self.voiceover(
            
            "Here are seventy points, and the shortest network that joins them all. <bookmark mark='a'/> Every "
            "green line is one of the Delaunay lines. <bookmark mark='b'/> Why? Take a green line from a to b, "
            "and draw the circle that has it as its diameter. If another point were inside, it would be closer to "
            "both of them, and you could join up more cheaply by going through it. So the circle is empty, and "
            "the line is in. <bookmark mark='c'/> That's useful. You only have to look at a few lines per point, "
            "and not at every pair. For every size up to eight thousand, we also worked it out from all the "
            "pairs, and the lengths agree. The two columns show the times."
        ) as vo:
            self.play(FadeIn(head), FadeIn(sd))
            vo.wait_until("a")
            self.play(LaggedStart(*[Create(x) for x in D], lag_ratio=0.01), run_time=1.0)
            self.play(LaggedStart(*[Create(x) for x in T], lag_ratio=0.03), run_time=1.3)
            vo.wait_until("b")
            self.play(FadeIn(side[0]))
            vo.wait_until("c")
            self.play(FadeIn(side[1]), FadeIn(side[2]))
        self.wait(0.3)
        self.clear_scene()
        self.checkpoint(
            [(r"Why can't hulls beat $n \log n$?", r"Sorting reduces to them"),
             (r"What does a Voronoi cell contain?", r"Every point nearer that site than any other")],
            narration="Checkpoint. Why can't convex hulls be found faster than n log n? And what is a Voronoi cell?",
            answers_narration="Because sorting reduces to the hull. And the set of points nearer that site than any other.")
