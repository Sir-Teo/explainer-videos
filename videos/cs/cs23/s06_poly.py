from __future__ import annotations

from explainer import storyboard as B
from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs23.common import (CTRL, DATA, HEAD, LAM, NO, PART, YES, grid_table, load, mono, words)


def ellipse_mob(c, P, T, color, width=2.0):
    w, U = np.linalg.eigh(np.array(P))
    pts = []
    for t in np.linspace(0, TAU, 73):
        v = U @ (np.sqrt(np.maximum(w, 1e-12)) * np.array([math.cos(t), math.sin(t)]))
        pts.append(T(np.array(c) + v))
    return VMobject(color=color, stroke_width=width).set_points_as_corners(pts)


class PolyTime(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.ellipsoid()
        self.interior()

    def way_in(self):
        with self.voiceover(
            "There's treasure somewhere in the park. You point at a spot, and your friend only says: not there, "
            "more that way. <bookmark mark='a'/> So half of the park is out. <bookmark mark='b'/> Point at the "
            "middle of what's left, and another half goes. <bookmark mark='c'/> After a few rounds it's hardly "
            "bigger than a picnic blanket. And you never had to walk along the fence."
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(picture("map_dots > ?"), r"where is the treasure?"),
                B.Panel(B.row(Square(2.8, color='#8B95A5', stroke_width=4), B.arrow(), Rectangle(width=1.4, height=2.8, color='#4CD98A', fill_opacity=0.35, stroke_width=5), buff=0.9), r"half the park is out"),
                B.Panel(B.row(Rectangle(width=1.4, height=2.8, color='#8B95A5', stroke_width=4), B.arrow(), Square(1.4, color='#4CD98A', fill_opacity=0.35, stroke_width=5), B.arrow(), Rectangle(width=0.7, height=1.4, color='#4CD98A', fill_opacity=0.35, stroke_width=5), buff=0.8), r"then another half, and another"),
                B.Panel(picture("magnifier > coin"), r"soon there's nowhere to hide"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(5, r"Polynomial time: \ ellipsoids and the central path", r"Can an LP be solved in "
                            r"polynomial time?", lit=(1979, 1984), extra=((1979, r"Khachiyan"), (1984, r"Karmarkar")), part=PART, said="Chapter five. Polynomial time: ellipsoids and the central path.")

    def ellipsoid(self):
        self.ask(r"Is linear programming solvable in polynomial time?", [r"no", r"yes, since 1979"], 1,
                 say="Can linear programs be solved in polynomial time?",
                 reveal="Yes, since Khachiyan's ellipsoid method in 1979. Interior-point methods made it practical.")
        d = load("ellipsoid")
        A, b = np.array(d["A"]), np.array(d["b"])
        sc = 0.42
        O0 = np.array([-3.2, -0.4, 0])

        def T(p):
            return O0 + np.array([p[0] * sc, p[1] * sc, 0])
        head = label(r"Khachiyan's ellipsoid method", font_size=34).to_edge(UP, buff=0.3)
        # the feasible region: intersect the half-planes over a box
        reg = [(-7, -7), (7, -7), (7, 7), (-7, 7)]
        for a, bb in zip(A, b):
            out = []
            for k in range(len(reg)):
                p, q = np.array(reg[k]), np.array(reg[(k + 1) % len(reg)])
                fp, fq = a @ p - bb, a @ q - bb
                if fp <= 0:
                    out.append(tuple(p))
                if fp * fq < 0:
                    t = fp / (fp - fq)
                    out.append(tuple(p + t * (q - p)))
            reg = out
        region = Polygon(*[T(p) for p in reg], color=YES, stroke_width=2).set_fill(YES, 0.35)
        tr = d["trail"]
        E = ellipse_mob(tr[0]["c"], tr[0]["P"], T, LAM)
        cdot = Dot(T(tr[0]["c"]), radius=0.06, color=HEAD)
        side = VGroup(
            label(r"is $\{x : Ax \le b\}$ empty? \ start with a ball known to contain it", font_size=21,
                  color=WHITE),
            label(r"is the centre feasible? \ if not, \ a violated constraint cuts the ellipsoid in half", font_size=21,
                  color=NO),
            label(r"replace the half by the smallest ellipsoid containing it", font_size=21, color=LAM),
            MathTex(r"\mathrm{vol}(E_{k+1}) \le e^{-1/(2(n+1))}\ \mathrm{vol}(E_k)", font_size=30, color=HEAD),
            label(rf"here: \ {d['steps']} cuts to a feasible centre", font_size=21, color=YES),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.28).to_edge(RIGHT, buff=0.35)
        if side.width > 6.4:
            side.width = 6.4
            side.to_edge(RIGHT, buff=0.35)
        with self.voiceover(
            (
            
            "In 1979 Leonid Khachiyan showed that linear programs can always be solved in reasonable time. It's "
            "the treasure hunt. <bookmark mark='a'/> Start with a circle that's sure to hold the region you're "
            "looking for. <bookmark mark='b'/> Is its centre inside the region? If it isn't, one of the limits "
            "tells you which half to throw away. <bookmark mark='c'/> Now draw the smallest ellipse round the "
            "half that's left, and do it again. <bookmark mark='d'/> Each ellipse is smaller than the last, by at "
            "least a fixed factor. A full proof also has to say when you may stop, and give up. <bookmark "
            "mark='e'/> Here we hit the region after nine cuts. If we'd run out of cuts first, that alone "
            "wouldn't prove the region is empty."
        )
        ) as vo:
            self.play(FadeIn(head), FadeIn(region))
            vo.wait_until("a")
            self.play(FadeIn(side[0]), Create(E), FadeIn(cdot))
            vo.wait_until("b")
            self.play(FadeIn(side[1]))
            vo.wait_until("c")
            self.play(FadeIn(side[2]))
            volume_shown = False
            for k in range(1, len(tr)):
                if k == 3:
                    vo.wait_until("d")
                    self.play(FadeIn(side[3]))
                    volume_shown = True
                c0 = np.array(tr[k - 1]["c"])
                P0 = np.array(tr[k - 1]["P"])
                viol = A @ c0 - b
                j = int(np.argmax(viol))
                a = A[j]
                nrm = np.array([-a[1], a[0]]) / np.linalg.norm(a)
                cut = Line(T(c0 - 8 * nrm), T(c0 + 8 * nrm), color=NO, stroke_width=1.6)
                cut = cut.get_subcurve(0.3, 0.7)
                newE = ellipse_mob(tr[k]["c"], tr[k]["P"], T, LAM)
                self.play(Create(cut), run_time=0.4)
                self.play(Transform(E, newE), cdot.animate.move_to(T(tr[k]["c"])), FadeOut(cut), run_time=0.7)
                del P0
            if not volume_shown:
                vo.wait_until("d")
                self.play(FadeIn(side[3]))
            vo.wait_until("e")
            self.play(FadeIn(side[4]), Flash(cdot.get_center(), color=YES))
        self.wait(0.3)
        self.clear_scene()
        rows = [[f"{r['width']:g}", str(r["steps"])] for r in d["rows"]]
        tab = grid_table([r"region's width", r"ellipsoid steps"], rows, widths=[2.6, 2.6], row_h=0.42, font_size=21,
                         mono_cols=(), colors=[[WHITE, LAM]] * len(rows))
        head2 = label(r"Polynomial, \ but slow", font_size=34).to_edge(UP, buff=0.35)
        tab.next_to(head2, DOWN, buff=0.4).to_edge(LEFT, buff=1.0)
        notes = VGroup(
            flush('these fixed 2D regions: \\ widths and actual cut counts; \\\\ no universal fitted iteration law', font_size=21,
                  color=WHITE),
            flush('rational LP: \\ polynomial bit complexity; \\\\ coefficient encoding and radius assumptions matter',
                  font_size=21, color=HEAD),
            flush('primarily a theoretical LP tool; \\\\ a finite numerical budget is not an infeasibility proof', font_size=21, color=NO),
            flush('separation $\\equiv$ optimization: \\\\ suitable convex-set representation, \\ bounds and accuracy; \\\\ efficient separation oracle', font_size=21, color=YES),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.3).next_to(tab, RIGHT, buff=0.6).align_to(tab, UP)
        room = 7.0 - (tab.get_right()[0] + 0.5)
        if notes.width > room:
            notes.width = room
            notes.next_to(tab, RIGHT, buff=0.5).align_to(tab, UP)
        with self.voiceover(
            (
            
            "How many cuts does it take? <bookmark mark='a'/> The thinner the region, the more cuts we needed. "
            "<bookmark mark='b'/> In theory, the time depends on the number of dimensions, and on how many digits "
            "the numbers have. <bookmark mark='c'/> In practice, hardly anyone solves linear programs this way. "
            "It's too slow. <bookmark mark='d'/> But it left us something better. You don't need to have all the "
            "limits written down. It's enough to have somebody who can point at one that's broken. So you can "
            "handle a list of limits far too long to write out, as long as you can quickly find a broken one."
        )
        ) as vo:
            self.play(FadeIn(head2), FadeIn(VGroup(*tab.cells[0])), FadeIn(tab.rule),
                      LaggedStart(*[FadeIn(VGroup(*r)) for r in tab.cells[1:]], lag_ratio=0.2))
            for mk, n_ in zip("abcd", notes):
                vo.wait_until(mk)
                self.play(FadeIn(n_))
        self.wait(0.3)
        self.clear_scene()

    def interior(self):
        d = load("interior")
        A, b = np.array(d["A"]), np.array(d["b"])
        sc = 0.62
        O0 = np.array([-5.2, -2.6, 0])

        def T(p):
            return O0 + np.array([p[0] * sc, p[1] * sc, 0])
        reg = [(-1, -1), (6, -1), (6, 6), (-1, 6)]
        for a, bb in zip(A, b):
            out = []
            for k in range(len(reg)):
                p, q = np.array(reg[k]), np.array(reg[(k + 1) % len(reg)])
                fp, fq = a @ p - bb, a @ q - bb
                if fp <= 0:
                    out.append(tuple(p))
                if fp * fq < 0:
                    t = fp / (fp - fq)
                    out.append(tuple(p + t * (q - p)))
            reg = out
        head = label(r"Interior points: \ follow the central path", font_size=32).to_edge(UP, buff=0.3)
        region = Polygon(*[T(p) for p in reg], color=DATA, stroke_width=2).set_fill(DATA, 0.18)
        # barrier contours at t = 0 (the analytic centre's level sets)
        xs = np.linspace(0.02, 4.0, 90)
        pts = [p["x"] for p in d["path"]]
        path = VMobject(color=HEAD, stroke_width=3.5).set_points_smoothly([T(p) for p in pts])
        ds = VGroup(*[Dot(T(p), radius=0.045, color=HEAD) for p in pts[::3]])
        opt = Dot(T(d["opt"]), radius=0.09, color=YES)
        cvec = Arrow(T((0.4, 0.4)), T((1.2, 1.2)), buff=0, color=YES, stroke_width=3)
        del xs
        side = VGroup(
            label(r"Karmarkar (1984): \ stay \textbf{inside}, \ away from the walls", font_size=21, color=WHITE),
            MathTex(r"x^\star(t) = \arg\min_x\ -t\,c^{\mathsf T}x - \sum_i \log(b_i - a_i^{\mathsf T}x)", font_size=28,
                    color=LAM),
            label(r"the log barrier keeps $x$ inside; \ as $t \to \infty$, \ $x^\star(t)$ slides to the optimum",
                  font_size=21, color=HEAD),
            flush(rf"each $t$: \ Newton steps ({d['total_newton']} total); \\ ideal central gap $m/t$; \ returned points use residual-corrected certificates", font_size=21,
                  color=WHITE),
            flush('short-step theory: \\ $O(\\sqrt m\\log(1/\\varepsilon))$ with centrality control; \\\\ this teaching schedule has its own finite Newton counts',
                  font_size=21, color=YES),
            flush('log barrier and Newton solves; \\\\ strict feasibility and convergence checks required',
                  font_size=20, color=GREY_A),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.28).to_edge(RIGHT, buff=0.35)
        if side.width > 6.4:
            side.width = 6.4
            side.to_edge(RIGHT, buff=0.35)
        with self.voiceover(
            (
            
            
            "In 1984 Narendra Karmarkar made another way practical: go straight through the middle. <bookmark "
            "mark='a'/> Start inside, away from all the walls. <bookmark mark='b'/> The walls push you back, "
            "harder and harder the closer you come. And the profit pulls you along. Find the point where the two "
            "balance. <bookmark mark='c'/> Now slowly turn up the pull, and the balance point slides towards the "
            "best corner. Here that's two, three. <bookmark mark='d'/> On the way, you always know how far you "
            "can still be from the best. At every stop we work out a safe limit for that gap. <bookmark "
            "mark='e'/> Ours took a hundred and twenty-seven small steps. There's a theorem that promises few "
            "steps for large problems, but for a more careful version than ours. <bookmark mark='f'/> And each "
            "step means solving a system of equations. That's where the time goes."
        )
        ) as vo:
            self.play(FadeIn(head), FadeIn(region), GrowArrow(cvec))
            vo.wait_until("a")
            self.play(FadeIn(side[0]))
            vo.wait_until("b")
            self.play(FadeIn(side[1]))
            vo.wait_until("c")
            self.play(FadeIn(side[2]), Create(path), run_time=3.0)
            self.play(FadeIn(opt, scale=1.6))
            vo.wait_until("d")
            self.play(FadeIn(side[3]), LaggedStart(*[FadeIn(x, scale=1.5) for x in ds], lag_ratio=0.1))
            vo.wait_until("e")
            self.play(FadeIn(side[4]))
            vo.wait_until("f")
            self.play(FadeIn(side[5]))
        self.wait(0.3)
        self.clear_scene()
