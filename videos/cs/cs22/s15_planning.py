from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from explainer.cs.algo import geometry as G
from videos.cs.cs22.common import (CTRL, DATA, HEAD, LAM, NO, PART, YES, fit, load, mono, words)


class Planning(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.cspace()
        self.collision()
        self.sampling()
        self.beyond()

    def way_in(self):
        with self.voiceover(
            "Two people are carrying a sofa through a flat full of furniture. They turn, back up, and start to "
            "argue. <bookmark mark='a'/> The sofa always catches somewhere. <bookmark mark='b'/> If it were only "
            "a dot, a child could draw the way out with a pencil. <bookmark mark='c'/> So here's the question. "
            "Can you turn a sofa into a dot?"
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(B.row(D.person(1.9), pix.box('sofa', color='#FF9F43', w=3.2, h=1.1, size=52), D.person(1.9), buff=0.25), r"a sofa, and too much furniture"),
                B.Panel(picture("blueprint > crash"), r"it always catches somewhere"),
                B.Panel(picture("maze + quill"), r"a dot would be easy"),
                B.Panel(B.row(pix.box('sofa', color='#FF9F43', w=3.0, h=1.1, size=52), B.arrow(), Dot(radius=0.25, color='#FF9F43'), B.say_('?', '#FFD166', 130), buff=0.7), r"can a sofa become a dot?"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(14, r"Moving a robot", r"How does a robot find a way between obstacles?", lit=(1979, 1998), extra=((1979, r"Lozano-P\'erez and Wesley"), (1998, r"RRTs")), part=PART, said="Chapter fourteen. Moving a robot.")

    def cspace(self):
        self.ask(r"Grow every obstacle by the robot's shape. \\ The robot becomes...", [r"a point", r"a disk"], 0,
                 say="Grow every obstacle by the shape of the robot. What does the robot become?",
                 reveal="A point. Planning a path for a shape becomes planning a path for a dot.")
        d = load("planning")
        robot = [tuple(p) for p in d["robot"]]
        obs = [[tuple(p) for p in o] for o in d["obs"]]
        cs = [[tuple(p) for p in c] for c in d["cspace"]]
        start, goal = tuple(d["start"]), tuple(d["goal"])
        allp = [p for c in cs for p in c] + [start, goal, (goal[0] + 1.2, goal[1] + 1.0)]
        f, s = fit(allp, center=LEFT * 2.0 + DOWN * 0.4, w=9.4, h=5.4)
        head = label(r"Configuration space", font_size=34).to_edge(UP, buff=0.3)
        O = VGroup(*[Polygon(*[f(p) for p in o], color=GREY_B, stroke_width=2).set_fill(GREY_C, 0.5) for o in obs])
        C = VGroup(*[Polygon(*[f(p) for p in c], color=NO, stroke_width=1.8).set_fill(NO, 0.18) for c in cs])

        def robot_at(x, color=HEAD, op=0.7):
            return Polygon(*[f((x[0] + r[0], x[1] + r[1])) for r in robot], color=color, stroke_width=2).set_fill(
                color, op)
        R = robot_at(start)
        ref = Dot(f(start), radius=0.06, color=WHITE)
        gdot = Star(n=5, outer_radius=0.15, inner_radius=0.07, color=YES, fill_opacity=1).move_to(f(goal))
        # the robot sliding around one obstacle traces its grown copy
        o0 = cs[0]
        trace = VGroup(*[robot_at(p, color=LAM, op=0.12) for p in o0])
        V = [start, goal] + [p for c in cs for p in c]
        vis = VGroup()
        for i in range(len(V)):
            for j in range(i + 1, len(V)):
                if not any(G._seg_hits_poly(V[i], V[j], P) for P in cs):
                    vis.add(Line(f(V[i]), f(V[j]), color=GREY_D, stroke_width=0.8))
        path = [tuple(p) for p in d["path"]]
        route = VMobject(color=YES, stroke_width=4).set_points_as_corners([f(p) for p in path])
        side = VGroup(
            label(r"a triangle that can only slide", font_size=21, color=HEAD),
            flush(r"grow each obstacle by the robot: \\ obstacle $\oplus\, (-$robot$)$, \ a Minkowski sum", font_size=21,
                  color=NO),
            flush(r"now the robot is a \textbf{point}: \\ its reference corner", font_size=21, color=WHITE),
            flush(rf"shortest paths bend only at corners: \\ the \textbf{{visibility graph}}, \ {d['edges']} edges",
                  font_size=21, color=GREY_A),
            label(rf"Dijkstra \ (Part 18): \ length {d['length']:.2f}", font_size=21, color=YES),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.3).to_edge(RIGHT, buff=0.35)
        if side.width > 4.4:
            side.width = 4.4
            side.to_edge(RIGHT, buff=0.35)
        with self.voiceover(
            
            "You can. Here the sofa is a triangle that slides, and never turns. It may touch the furniture, but "
            "not overlap it. <bookmark mark='a'/> Make every piece of furniture larger, by exactly the shape of "
            "the sofa. <bookmark mark='b'/> Now shrink the sofa to a single dot. <bookmark mark='c'/> Wherever "
            "the dot can go, the sofa can go. These grown pieces don't overlap, which keeps it simple. <bookmark "
            "mark='d'/> The shortest way only ever bends at their corners. So join up all the corners that can "
            "see each other. <bookmark mark='e'/> Then it's a route on a map, and Dijkstra's method finds the "
            "shortest. We checked every step of it, and here's the triangle on its way."
        ) as vo:
            self.play(FadeIn(head), FadeIn(O), FadeIn(R), FadeIn(ref), FadeIn(gdot), FadeIn(side[0]))
            vo.wait_until("a")
            self.play(LaggedStart(*[FadeIn(t) for t in trace], lag_ratio=0.3), run_time=2.5)
            self.play(FadeIn(C[0]), FadeOut(trace))
            vo.wait_until("b")
            self.play(FadeIn(side[1]), LaggedStart(*[FadeIn(c) for c in C[1:]], lag_ratio=0.3))
            vo.wait_until("c")
            self.play(FadeIn(side[2]), R.animate.set_fill(opacity=0.15).set_stroke(opacity=0.3), Indicate(ref))
            vo.wait_until("d")
            self.play(FadeIn(side[3]), LaggedStart(*[Create(v) for v in vis], lag_ratio=0.01), run_time=2.5)
            vo.wait_until("e")
            self.play(FadeIn(side[4]), Create(route), run_time=2.0)
            self.play(R.animate.set_fill(opacity=0.7).set_stroke(opacity=1.0))
            for a, b in zip(path, path[1:]):
                self.play(R.animate.shift(f(b) - f(a)), ref.animate.move_to(f(b)), run_time=1.0)
        self.wait(0.3)
        self.clear_scene()

    def sampling(self):
        d = load("planning")
        cs = [[tuple(p) for p in c] for c in d["cspace"]]
        start, goal = tuple(d["start"]), tuple(d["goal"])
        allp = [p for c in cs for p in c] + [start, goal, (goal[0] + 1.2, goal[1] + 1.0)] + [tuple(p) for p in d['rrt_nodes']]
        f, s = fit(allp, center=LEFT * 2.0 + DOWN * 0.4, w=9.4, h=5.4)
        head = label(r"Sampling: \ a rapidly-exploring random tree", font_size=32).to_edge(UP, buff=0.3)
        C = VGroup(*[Polygon(*[f(p) for p in c], color=NO, stroke_width=1.8).set_fill(NO, 0.18) for c in cs])
        sd = Dot(f(start), radius=0.08, color=HEAD)
        gd = Star(n=5, outer_radius=0.15, inner_radius=0.07, color=YES, fill_opacity=1).move_to(f(goal))
        nodes = [tuple(p) for p in d["rrt_nodes"]]
        par = d["rrt_parent"]
        edges = VGroup(*[Line(f(nodes[par[i]]), f(nodes[i]), color=LAM, stroke_width=1.4)
                         for i in range(1, len(nodes))])
        rp = VMobject(color=HEAD, stroke_width=3.5).set_points_as_corners([f(tuple(p)) for p in d["rrt_path"]])
        best = VMobject(color=YES, stroke_width=3).set_points_as_corners([f(tuple(p)) for p in d["path"]])
        rl = sum(np.hypot(b[0] - a[0], b[1] - a[1]) for a, b in zip(d["rrt_path"], d["rrt_path"][1:]))
        side = VGroup(
            flush(r"sample a random point; \\ step from the nearest tree node towards it; \\ keep the step if it "
                  r"is free", font_size=21, color=LAM),
            flush(rf"this tree: \\ {len(nodes)} nodes, \\ a path of {rl:.1f}", font_size=21, color=HEAD),
            flush(rf"the visibility graph's optimum: \\ {d['length']:.2f}", font_size=21, color=YES),
            flush(rf"over {len(d['rrt_runs'])} seeds: \\ all found a path, \\ {d['rrt_mean_ratio']:.2f}"
                  rf"$\times$ the optimum on average", font_size=21, color=WHITE),
            flush('general method: \\\\ sampling, distance metric and collision tests; \\\\ no explicit corner list', font_size=21,
                  color=GREY_A),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.3).to_edge(RIGHT, buff=0.35)
        if side.width > 4.4:
            side.width = 4.4
            side.to_edge(RIGHT, buff=0.35)
        with self.voiceover(
            
            "A robot arm with six joints has six dimensions. Nobody can draw all the walls in there. <bookmark "
            "mark='a'/> So feel your way. Pick a random spot, go to the nearest place you've already reached, and "
            "take a short step towards it, if nothing is in the way. <bookmark mark='b'/> This grows like a tree, "
            "until it happens to reach the goal. Every branch here was checked. <bookmark mark='c'/> The way it "
            "finds is longer than the best one, in green. <bookmark mark='d'/> It worked all twenty times we "
            "tried. This shows how much longer the way was on average. A version called RRT star keeps improving, "
            "and gets as close to the best as you like. <bookmark mark='e'/> You never have to draw the walls. "
            "But you do have to check, at every step, that you're not hitting one."
        ) as vo:
            self.play(FadeIn(head), FadeIn(C), FadeIn(sd), FadeIn(gd))
            vo.wait_until("a")
            self.play(FadeIn(side[0]))
            vo.wait_until("b")
            self.play(LaggedStart(*[Create(e) for e in edges], lag_ratio=0.04), run_time=6.0)
            self.play(FadeIn(side[1]), Create(rp), run_time=1.5)
            vo.wait_until("c")
            self.play(FadeIn(side[2]), Create(best), run_time=1.5)
            vo.wait_until("d")
            self.play(FadeIn(side[3]))
            vo.wait_until("e")
            self.play(FadeIn(side[4]))
        self.wait(0.3)
        self.clear_scene()

    def beyond(self):
        def roadmap():
            rng = np.random.default_rng(8)
            obs = [(-1.2, 0.2, 1.3, 1.9), (1.7, -0.4, 1.2, 1.9)]
            clear = lambda q: all(abs(q[0] - x) > w / 2 + 0.12 or abs(q[1] - y) > h / 2 + 0.12 for x, y, w, h in obs)
            p = [q for q in rng.uniform([-3.6, -1.7], [3.6, 1.7], (70, 2)) if clear(q)]
            ok = lambda a, b: all(clear(a + (b - a) * t) for t in np.linspace(0, 1, 15))
            es = [(i, j) for i in range(len(p)) for j in range(i) if np.linalg.norm(p[i] - p[j]) < 1.15 and ok(p[i], p[j])]
            return VGroup(*[Rectangle(width=w, height=h, stroke_width=0, fill_color=NO, fill_opacity=0.6).move_to([x, y, 0]) for x, y, w, h in obs],
                          *[Line([*p[i], 0], [*p[j], 0], stroke_width=3, color=YES) for i, j in es], *[Dot([*q, 0], radius=0.07) for q in p])
        with self.voiceover(
            
            "What if the sofa can turn? <bookmark mark='a'/> Then you need its angle as well as its place: three "
            "numbers. An arm needs one more for every joint. <bookmark mark='b'/> In 1979 John Reif showed how "
            "hard this can get when there are many moving parts. It doesn't make our sliding triangle hard. "
            "<bookmark mark='c'/> In 1988 John Canny found a method that always works. Its time explodes with the "
            "number of joints, and we haven't built it. <bookmark mark='d'/> In practice, people scatter random "
            "positions and join them up. That needs a good idea of what near means, and some room to move. "
            "<bookmark mark='e'/> And the same checks for collisions turn up in simulations and in computer "
            "games."
        ) as vo:
            B.storyboard(self, vo, "abcde", [
                B.Panel(B.row(D.robot_arm(2.8), label("?", font_size=170, color=HEAD), buff=0.9), r"when the robot can turn", HEAD),
                B.Panel(B.row(pix.math(r"(x,\, y,\, \theta)", DATA, 170), D.robot_arm(2.4), buff=1.1), r"turning adds a dimension; each joint, another", WHITE),
                B.Panel(B.row(B.many(lambda k: Square(side_length=0.75, stroke_width=4, color=NO, fill_opacity=0.3), 8, 4, 0.12), pix.box(r"PSPACE-hard", NO, 66), buff=1.0), r"Reif, 1979: many moving parts", NO),
                B.Panel(B.row(pix.math(r"2^{O(k)}", LAM, 170), label(r"in the dimension $k$", font_size=60, color=GREY_A), buff=0.9), r"Canny, 1988: possible, at this price", LAM),
                B.Panel(roadmap(), r"in practice: scatter samples, join them up", YES),
                B.Panel(B.row(B.named(B.pic("crash", 1.6), r"collisions", HEAD, 46), B.named(B.pic("tiles", 1.8), r"meshes", HEAD, 46), B.named(B.pic("render_sphere", 1.9), r"ray tracing", HEAD, 46), buff=1.2), r"the same geometry elsewhere", HEAD),
            ])
        self.clear_scene()


    def collision(self):
        a,b=(-100.,-100.),(100.,100.)
        square=[(0.,0.),(1.,0.),(1.,1.),(0.,1.)]
        assert G._seg_hits_poly(a,b,square)
        head=label('Check the complete segment, including corner crossings',font_size=31).to_edge(UP,buff=.35)
        timeline=Line(LEFT*5.3+UP*2.,RIGHT*5.3+UP*2.,color=GREY_A,stroke_width=3)
        probes=VGroup(*[Dot(LEFT*5.3+RIGHT*(10.6*t)+UP*2.,radius=.07,color=WHITE)for t in (.25,.5,.75)])
        ticklabels=VGroup(*[MathTex(f't={t}',font_size=23).next_to(dot,UP,buff=.15)for t,dot in zip((.25,.5,.75),probes)])
        interval=Line(UP*2.,RIGHT*.053+UP*2.,color=NO,stroke_width=14)
        P=np.array([-4.4,-2.1,0]);Q=P+RIGHT*2.4;R=Q+UP*2.4;S=P+UP*2.4
        box=Polygon(P,Q,R,S,color=DATA,stroke_width=3).set_fill(DATA,.15)
        segment=Line(P-UR*.65,R+UR*.65,color=HEAD,stroke_width=3)
        interior=Line(P,R,color=NO,stroke_width=7)
        entry=Dot(P,radius=.09,color=WHITE);exit=Dot(R,radius=.09,color=WHITE)
        zoom=label('zoom near the two corner crossings',font_size=20,color=GREY_A).next_to(box,DOWN,buff=.85)
        notes=VGroup(
            MathTex(r'a=(-100,-100),\quad b=(100,100)',font_size=29,color=WHITE),
            MathTex(r'P=[0,1]^2,\quad (x,y)=(-100+200t,-100+200t)',font_size=27,color=DATA),
            label(r'strict interior: $ .5<t<.505 $',font_size=28,color=NO),
            label('all three probes miss the strict interior',font_size=23,color=HEAD),
            label('convex half-plane clipping tests the whole interval',font_size=23,color=YES),
            label('boundary contact is allowed in this planner',font_size=21,color=GREY_A),
        ).arrange(DOWN,buff=.32).move_to(RIGHT*2.25+DOWN*.45)
        if notes.width>6.5:notes.width=6.5
        notes.set_x(2.75)
        with self.voiceover(
            "Checking for a collision sounds easy. Look at a few points along the way, and see if any is inside "
            "the wall. <bookmark mark='a'/> Here we look at a quarter, a half and three quarters. All three are "
            "fine. The middle one just touches a corner. <bookmark mark='b'/> And yet the path goes straight "
            "through the block, in a tiny stretch right after the middle. Zoom in, and you can see it. <bookmark "
            "mark='c'/> So we check the whole path, and not just points on it. Touching is allowed here, and "
            "going through isn't. Every path in this chapter was checked again with exact fractions.") as vo:
            self.play(FadeIn(head),Create(timeline),FadeIn(notes[:2]))
            vo.wait_until('a');self.play(FadeIn(probes),FadeIn(ticklabels),FadeIn(notes[3]))
            vo.wait_until('b');self.play(Create(box),Create(segment),Create(interior),FadeIn(entry),FadeIn(exit),FadeIn(zoom),Create(interval),FadeIn(notes[2]))
            vo.wait_until('c');self.play(FadeIn(notes[4:]))
        self.wait(.3);self.clear_scene()
