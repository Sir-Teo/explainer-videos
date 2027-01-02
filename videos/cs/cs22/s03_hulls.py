from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs22.common import (CTRL, DATA, HEAD, LAM, NO, PART, YES, dots, fit, grid_table, load, mono, words)


class Hulls(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.graham()
        self.measured()
        self.lower_bound()
        self.chan()

    def way_in(self):
        with self.voiceover(
            "A farmer has a hundred apple trees, and wants the shortest fence that goes round them all. <bookmark "
            "mark='a'/> Most of the trees don't matter. They stand safely in the middle. <bookmark mark='b'/> "
            "Only a few at the edge hold the fence up. <bookmark mark='c'/> From above you'd see at once which "
            "ones. But how do you find them when all you have is a list of positions?"
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(VGroup(*[VGroup(Rectangle(width=0.14,height=0.45,color='#9A6B3F',fill_opacity=1,stroke_width=0), Circle(0.38,color='#4CD98A',fill_opacity=0.9,stroke_width=0).shift(0.5*UP)).move_to(p) for p in ([-2.4,1,0],[-0.8,1.2,0],[0.9,1,0],[2.4,1.1,0],[-1.7,0,0],[0,0.1,0],[1.6,-0.1,0],[-2.5,-1.1,0],[-0.8,-1.2,0],[0.9,-1,0],[2.5,-1.1,0])]), r"one fence around every tree"),
                B.Panel(picture("map_dots"), r"most are safely inside"),
                B.Panel(VGroup(Polygon([-2.6,-1.1,0],[-0.6,-1.7,0],[2.2,-1.2,0],[2.8,0.5,0],[0.7,1.7,0],[-2.1,1.1,0], color='#FFD166', stroke_width=7), *[Dot(p, radius=0.13, color='#4CD98A') for p in ([-2.6,-1.1,0],[-0.6,-1.7,0],[2.2,-1.2,0],[2.8,0.5,0],[0.7,1.7,0],[-2.1,1.1,0],[0,0,0],[1,0.4,0],[-1,0.5,0],[0.6,-0.7,0],[-1.2,-0.5,0],[1.6,-0.3,0])]), r"a few hold the fence up"),
                B.Panel(picture("clipboard > ?"), r"which ones? You only have a list"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(2, r"Convex hulls", r"What is the tightest fence around a set of points?", lit=(1972, 1996), extra=((1972, r"Graham's scan"), (1996, r"Chan's algorithm")), part=PART, said="Chapter two. Convex hulls.")

    def graham(self):
        d = load("hulls")
        P = [tuple(p) for p in d["small"]]
        f, _ = fit(P, center=LEFT * 2.6 + DOWN * 0.35, w=7.2, h=5.6)
        head = label(r"Graham's scan", font_size=34).to_edge(UP, buff=0.3)
        pts = dots(P, f, color=GREY_A, r=0.06)
        o = tuple(d["origin"])
        od = Dot(f(o), radius=0.09, color=HEAD)
        steps = d["graham_steps"]
        side = VGroup(
            label(r"start at the lowest point", font_size=22, color=HEAD),
            label(r"sort the others by angle around it", font_size=22, color=WHITE),
            flush(r"walk in that order, \ keeping a stack: \\ pop while the last two and the new point \\ turn "
                  r"\textbf{clockwise}", font_size=22, color=LAM),
            flush(r"each point is pushed once and popped at most once: \\ $O(n)$ after an $O(n \log n)$ sort",
                  font_size=22, color=YES),
            flush(r"Graham (1972), \ at Bell Labs, \ for a plotter's \\ 10,000 points", font_size=20, color=GREY_A),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.32).to_edge(RIGHT, buff=0.45)
        if side.width > 5.6:
            side.width = 5.6
            side.to_edge(RIGHT, buff=0.45)
        rays = VGroup(*[DashedLine(f(o), f(tuple(s["p"])), color=GREY_D, stroke_width=1, dash_length=0.06)
                        for s in steps])

        def chain(st):
            pts_ = [f(tuple(p)) for p in st]
            if len(pts_) < 2:
                return VMobject()
            return VMobject(color=LAM, stroke_width=3).set_points_as_corners(pts_)
        cur = chain([o])
        hull = Polygon(*[f(tuple(p)) for p in d["small_hull"]], color=YES, stroke_width=3.5)
        with self.voiceover(
            
            "The tightest fence round a set of points is called the convex hull. Stretch a rubber band round some "
            "nails, and let go. <bookmark mark='a'/> In 1972 Ronald Graham found a quick way to trace it. Start "
            "at the lowest point. <bookmark mark='b'/> Put the others in order, by the angle at which you see "
            "them from there. <bookmark mark='c'/> Now go round and add them one by one. The fence should always "
            "turn left. If a new point makes it turn right, the point before it can't be on the fence, so take it "
            "out. Keep doing that until it turns left again. <bookmark mark='d'/> Every point goes in once, and "
            "comes out at most once. So after the sorting, one round is enough. <bookmark mark='e'/> Graham was "
            "at Bell Labs, and needed it for a plotter with ten thousand points."
        ) as vo:
            self.play(FadeIn(head), FadeIn(pts))
            vo.wait_until("a")
            self.play(FadeIn(od), FadeIn(side[0]))
            vo.wait_until("b")
            self.play(LaggedStart(*[Create(r) for r in rays], lag_ratio=0.05), FadeIn(side[1]), run_time=2.0)
            vo.wait_until("c")
            self.play(FadeIn(side[2]), FadeOut(rays))
            self.add(cur)
            for s in steps:
                new = chain([o] + [tuple(p) for p in s["stack"][1:]])
                anims = [Transform(cur, new)]
                if s["popped"]:
                    anims += [Flash(f(tuple(q)), color=NO, flash_radius=0.18, line_length=0.12) for q in s["popped"]]
                self.play(*anims, run_time=0.32)
            vo.wait_until("d")
            self.play(FadeIn(side[3]), FadeIn(hull))
            vo.wait_until("e")
            self.play(FadeIn(side[4]))
        self.wait(0.3)
        self.clear_scene()

    def measured(self):
        d = load("hulls")
        head = label(r"Five hull algorithms, \ counting their work", font_size=32).to_edge(UP, buff=0.35)
        rows = []
        for r in d["rows"]:
            if r["n"] != 10000:
                continue
            rows.append([rf"{r['dist']}", words(r["h"]),
                         words(r["jarvis"]) if r["jarvis"] is not None else r"---",
                         words(r["graham"] + r["graham_cmp"]), words(r["monotone"] + r["monotone_cmp"]),
                         words(r["quickhull"]), words(r["chan"] + r["chan_cmp"])])
        tab = grid_table([r"10,000 points in a", r"$h$", r"Jarvis $nh$", r"Graham", r"monotone chain",
                          r"quickhull", r"Chan"], rows, widths=[2.6, 1.2, 2.0, 1.7, 2.1, 1.7, 1.7], row_h=0.5,
                         font_size=21, mono_cols=(), colors=[[WHITE, GREY_A, NO, DATA, YES, LAM, HEAD]] * len(rows))
        tab.next_to(head, DOWN, buff=0.45).set_x(0)
        notes = VGroup(
            label('orientation/determinant evaluations + sort-comparator calls; \\\\ nested evaluations count in both; \\\\ dash = unmeasured', font_size=20, color=GREY_A),
            label(r"Jarvis (1973), \ gift wrapping: \ $h$ rounds of $n$ tests: \ fine for a square, \ hopeless on a "
                  r"circle", font_size=21, color=NO),
            label(r"Graham and Andrew's monotone chain \ (1979): \ the sort dominates, \ $\approx n \log_2 n$",
                  font_size=21, color=YES),
            label(r"quickhull: \ like quicksort, \ fast on random points, \ quadratic in the worst case",
                  font_size=21, color=LAM),
            label('Chan (1996): \\ output-sensitive $O(n\\log h)$ theory; \\ compare these particular implementations', font_size=21, color=HEAD),
        ).arrange(DOWN, buff=0.24).next_to(tab, DOWN, buff=0.4)
        with self.voiceover(
            
            
            "Here are five ways to build the fence, and how much work each one does. <bookmark mark='a'/> For "
            "points in a square or a disc, few are on the fence. On a circle, a great many are, though rounding "
            "pushes some of them off it. <bookmark mark='b'/> Jarvis goes round like someone wrapping a parcel, "
            "and looks at every point again for each corner. On the large circle that takes too long, so we left "
            "it out: that's the dash. <bookmark mark='c'/> Graham sorts first. So does Andrew's version, which "
            "runs from left to right. We count turns and comparisons here, and not seconds. <bookmark mark='d'/> "
            "Quickhull jumps to the furthest point each time. It's often fast, and sometimes very slow. <bookmark "
            "mark='e'/> Chan's method does well when the fence is short. These are our own versions, on our own "
            "points, so don't read it as a league table."
        ) as vo:
            self.play(FadeIn(head), FadeIn(VGroup(*tab.cells[0])), FadeIn(tab.rule), FadeIn(notes[0]))
            vo.wait_until("a")
            self.play(LaggedStart(*[FadeIn(VGroup(*r[:2])) for r in tab.cells[1:]], lag_ratio=0.3))
            for mk, cols, nt in zip("bcde", ((2,), (3, 4), (5,), (6,)), notes[1:]):
                vo.wait_until(mk)
                self.play(*[FadeIn(tab.cells[r][c]) for r in range(1, len(tab.cells)) for c in cols], FadeIn(nt))
        self.wait(0.3)
        self.clear_scene()

    def lower_bound(self):
        self.ask(r"Can any algorithm find the convex hull \\ faster than $n \log n$, in general?",
                 [r"yes", r"no: sorting reduces to it"], 1,
                 say="Could a cleverer algorithm find every convex hull in less than n log n time?",
                 reveal="No. Put numbers on a parabola, take the hull, and you've sorted them.")
        d = load("hulls")
        xs = d["sort_xs"]
        head = label(r"Why $n \log n$ is unavoidable", font_size=34).to_edge(UP, buff=0.35)
        sx, sy = 0.08, 0.0021
        base = LEFT * 3.2 + DOWN * 2.6

        def P(x, y):
            return base + np.array([x * sx, y * sy, 0])
        par = ParametricFunction(lambda t: P(t, t * t), t_range=[-42, 42], color=GREY_D, stroke_width=1.5)
        axis = Line(P(-45, 0), P(45, 0), color=GREY_B, stroke_width=1.5)
        nums = VGroup(*[VGroup(Dot(P(x, 0), radius=0.06, color=DATA), mono(str(x), 15, DATA).next_to(P(x, 0), DOWN,
                                                                                                    buff=0.12))
                        for x in xs])
        lifted = VGroup(*[Dot(P(x, x * x), radius=0.07, color=HEAD) for x in xs])
        drops = VGroup(*[DashedLine(P(x, 0), P(x, x * x), color=GREY_D, stroke_width=1, dash_length=0.06) for x in xs])
        hull = d["sort_hull"]
        hpoly = Polygon(*[P(*p) for p in hull], color=YES, stroke_width=2.5)
        order = VGroup(*[mono(str(k + 1), 15, YES).next_to(P(*p), UP + LEFT * 0.3, buff=0.08)
                         for k, p in enumerate(hull)])
        side = VGroup(
            flush(r"to sort $x_1, \dots, x_n$: \\ lift each to $(x_i, x_i^2)$", font_size=23, color=WHITE),
            flush(r"every lifted point is on the hull \\ (the parabola is convex)", font_size=23, color=HEAD),
            flush(r"reading the hull counter-clockwise \\ from the leftmost point lists them in order", font_size=23,
                  color=YES),
            flush(r"so a hull faster than $n \log n$ \\ would sort faster than $n \log n$: \\ impossible for "
                  r"comparisons \ (Part 16), \\ and for algebraic decision trees \\ (Ben-Or, 1983)", font_size=22,
                  color=NO),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.3).to_edge(RIGHT, buff=0.4).shift(UP * 0.6)
        if side.width > 6.3:
            side.width = 6.3
            side.to_edge(RIGHT, buff=0.4)
        with self.voiceover(
            
            "Can you do it without the sorting? No, and the reason is lovely. <bookmark mark='a'/> Take some "
            "numbers that you'd like to sort. Turn each number x into the point x, x squared. <bookmark "
            "mark='b'/> They all lie on a curve shaped like a bowl. So every one of them is on the fence. "
            "<bookmark mark='c'/> Walk along the fence, and you meet them in order. They're sorted. <bookmark "
            "mark='d'/> So anyone who can build fences can also sort. We know that sorting by comparing takes "
            "about n log n steps. In 1983 Michael Ben-Or showed that it stays true if you may also calculate with "
            "the numbers, as these methods do."
        ) as vo:
            self.play(FadeIn(head), Create(axis), FadeIn(nums))
            vo.wait_until("a")
            self.play(Create(par), FadeIn(side[0]))
            self.play(LaggedStart(*[Create(x) for x in drops], lag_ratio=0.1),
                      LaggedStart(*[FadeIn(x) for x in lifted], lag_ratio=0.1), run_time=2.0)
            vo.wait_until("b")
            self.play(FadeIn(side[1]), Create(hpoly))
            vo.wait_until("c")
            self.play(FadeIn(side[2]), LaggedStart(*[FadeIn(x) for x in order], lag_ratio=0.25), run_time=2.0)
            vo.wait_until("d")
            self.play(FadeIn(side[3]))
        self.wait(0.3)
        self.clear_scene()

    def chan(self):
        def cloud(n=26, seed=4, hull=True, w=5.4, h=3.0, groups=0):
            # points, and the polygon around them (or around each group of them)
            from scipy.spatial import ConvexHull
            rng = np.random.default_rng(seed)
            p = np.c_[rng.uniform(-w / 2, w / 2, n), rng.uniform(-h / 2, h / 2, n)]
            g = VGroup()
            parts = [np.arange(n)] if not groups else np.array_split(np.argsort(p[:, 0]), groups)
            for k, idx in enumerate(parts):
                c = [YES, LAM, HEAD, CTRL][k % 4]
                if hull:
                    q = p[idx][ConvexHull(p[idx]).vertices]
                    g.add(Polygon(*[np.array([*v, 0]) for v in q], stroke_width=6, color=c))
                g.add(*[Dot([*v, 0], radius=0.09, color=DATA) for v in p[idx]])
            return g
        
        
        def wrap():
            # from the leftmost point, the tangent to each group: the group's point seen lowest from there
            g = cloud(32, 7, groups=4, w=8)
            dots = [m for m in g if isinstance(m, Dot)]
            p = dots[0].get_center()
            tips = [min((d.get_center() for d in dots[k:k + 8] if np.linalg.norm(d.get_center() - p) > 0.01), key=lambda q: np.arctan2(q[1] - p[1], q[0] - p[0])) for k in range(0, 32, 8)]
            return VGroup(g, *[Line(p, q, stroke_width=5, color=HEAD) for q in tips], Dot(p, radius=0.16, color=HEAD))
        with self.voiceover(
            
            "There's a way round that. <bookmark mark='a'/> The proof needs every point to be on the fence. What "
            "if only h of them are? Can we get down to n log h? <bookmark mark='b'/> Timothy Chan splits the "
            "points into small groups, and builds a fence round each. <bookmark mark='c'/> Then he wraps the lot. "
            "For the next corner, he only has to ask each small fence for its best point, and that's quick. "
            "<bookmark mark='d'/> If each group has h points, the whole thing takes n log h. <bookmark mark='e'/> "
            "But nobody knows h in advance. So he guesses: four, then sixteen, then two hundred and fifty-six. If "
            "a guess is too small, he gives up early. The wrong guesses cost hardly anything. <bookmark "
            "mark='f'/> Kirkpatrick and Seidel got there first, in 1986. They called theirs the ultimate planar "
            "convex hull algorithm. Chan's, from 1996, is simpler, and it works in three dimensions too."
        ) as vo:
            B.storyboard(self, vo, "abcdef", [
                B.Panel(cloud(), r"there is a loophole", HEAD),
                B.Panel(B.row(cloud(60, 2, w=4.4), pix.math(r"n \log h\,?", HEAD, 130), buff=0.9), r"a small hull: must we still pay $n \log n$?", WHITE),
                B.Panel(cloud(32, 7, groups=4, w=8), r"Chan: small groups, a small hull for each", DATA),
                B.Panel(wrap(), r"wrap them all: one tangent from each", LAM),
                B.Panel(pix.math((("h", HEAD), ("\\cdot", GREY_A), ("\\tfrac{n}{h}", DATA), ("\\cdot", GREY_A), ("\\log h", YES), ("\\;=\\;", GREY_A), ("n \\log h", YES)), 130), r"groups as big as the hull", YES),
                B.Panel(B.row(*[x for t, r in (("4", 0.5), ("16", 0.85), ("256", 1.4)) for x in (VGroup(Circle(radius=r, stroke_width=5, color=HEAD, fill_opacity=0.12), label(t, font_size=60, color=HEAD)), B.arrow())][:-1], buff=0.5), r"$h$ is unknown: guess, and square the guess", HEAD),
                B.Panel(B.row(B.named(pix.box("1986", DATA, 70), r"Kirkpatrick, Seidel", GREY_A, 46), B.named(pix.box("1996", YES, 70), r"Chan, and in 3D", GREY_A, 46), buff=1.4), r"the ultimate planar convex hull algorithm?", GREY_A),
            ])
        self.clear_scene()
