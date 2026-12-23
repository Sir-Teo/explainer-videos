from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

from explainer.cs import *  # noqa: F403
from videos.cs.cs22.common import (CTRL, DATA, HEAD, LAM, NO, PART, YES, fit, load, mono, words)

THREE = [DATA, YES, HEAD]


class Gallery(WatchScene):
    def construct(self):
        self.card()
        self.comb()
        self.fisk()
        self.cost()

    def card(self):
        self.chapter(4, r"Guarding an art gallery", r"How many guards does a polygon need?", lit=(1975, 1978), extra=((1975, r"Chv\'atal"), (1978, r"Fisk's proof")), part=PART, said="Chapter four. Guarding an art gallery.")

    def comb(self):
        d = load("gallery")
        P = [tuple(p) for p in d["comb"]]
        f, _ = fit(P, center=LEFT * 2.4 + DOWN * 0.5, w=8.4, h=4.6)
        head = label(r"Chv\'atal's comb", font_size=34).to_edge(UP, buff=0.35)
        poly = Polygon(*[f(p) for p in P], color=DATA, stroke_width=3).set_fill(DATA, 0.12)
        tips = [p for p in P if p[1] == max(q[1] for q in P)]
        guards = VGroup(*[Star(n=5, outer_radius=0.16, inner_radius=0.07, color=HEAD, fill_opacity=1).move_to(
            f((t[0], 3.5))) for t in tips])
        views = VGroup()
        for t in tips:
            g = (t[0], 3.5)
            tri = Polygon(f(g), f((t[0] - 2, 2)), f(t), f((t[0] + 2, 2)), stroke_width=0).set_fill(HEAD, 0.25)
            views.add(tri)
        side = VGroup(
            label('Klee (1973): \\ a simple polygon without holes; \\\\ point guards see in every direction', font_size=23, color=WHITE),
            label(r"Chv\'atal (1975): \ $\lfloor n/3 \rfloor$ always suffice, \\ and sometimes are needed", font_size=23,
                  color=YES),
            label(rf"this comb has {len(P)} walls and {len(tips)} teeth: \\ no guard sees into two tips, \\ so it needs "
                  rf"{len(tips)} $= \lfloor {len(P)}/3 \rfloor$", font_size=23, color=HEAD),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.3).to_edge(RIGHT, buff=0.45)
        if side.width > 5.4:
            side.width = 5.4
            side.to_edge(RIGHT, buff=0.45)
        with self.voiceover(
            "Klee's gallery is a simple polygon without holes. A point guard sees along every segment that stays inside it. <bookmark mark='a'/> Chvátal proved in 1975 that floor n over three guards always suffice, and some polygons require that many. <bookmark mark='b'/> This comb has seventeen walls and five separated teeth. No guard can see all the way into two tips, so it needs five guards, exactly the bound. The theorem concerns continuous point guards; camera direction, range and obstacles inside a room would define other problems."
        ) as vo:
            self.play(FadeIn(head), Create(poly), FadeIn(side[0]))
            vo.wait_until("a")
            self.play(FadeIn(side[1]))
            vo.wait_until("b")
            self.play(FadeIn(side[2]), LaggedStart(*[FadeIn(v) for v in views], lag_ratio=0.2),
                      LaggedStart(*[FadeIn(g, scale=1.5) for g in guards], lag_ratio=0.2), run_time=2.0)
        self.wait(0.3)
        self.clear_scene()

    def fisk(self):
        self.ask(r"A gallery with $n$ walls. \\ How many guards are always enough?", [r"$n/2$", r"$\lfloor n/3 \rfloor$",
                 r"$n$"], 1,
                 say="An art gallery with n walls. How many guards are always enough to see everything?",
                 reveal="n over three, rounded down, and Fisk's colouring proof shows why.")
        d = load("gallery")
        P = [tuple(p) for p in d["poly"]]
        tris = [tuple(t) for t in d["tris"]]
        col = d["col"]
        f, _ = fit(P, center=LEFT * 2.8 + DOWN * 0.35, w=6.6, h=5.8)
        head = label(r"Fisk's proof, \ in three colours", font_size=34).to_edge(UP, buff=0.3)
        poly = Polygon(*[f(p) for p in P], color=WHITE, stroke_width=3)
        diags = VGroup()
        seen = set()
        n = len(P)
        for t in tris:
            for a, b in ((t[0], t[1]), (t[1], t[2]), (t[2], t[0])):
                e = (min(a, b), max(a, b))
                if e in seen or (e[1] - e[0]) % n in (1, n - 1):
                    continue
                seen.add(e)
                diags.add(Line(f(P[a]), f(P[b]), color=GREY_B, stroke_width=1.6))
        vdots = VGroup(*[Dot(f(p), radius=0.1, color=GREY_D) for p in P])
        coloured = [vdots[i].copy().set_color(THREE[col[i]]) for i in range(n)]
        counts = d["counts"]
        best = min(range(3), key=lambda c: counts[c])
        stars = VGroup(*[Star(n=5, outer_radius=0.2, inner_radius=0.09, color=THREE[best], fill_opacity=1).move_to(
            f(P[i])) for i in range(n) if col[i] == best])
        side = VGroup(
            label(r"1. \ triangulate the polygon \\ (every polygon has an \textbf{ear}: \ Meisters, \ 1975)",
                  font_size=21, color=WHITE),
            label(r"2. \ the triangles form a tree, \ so walking it \\ colours the corners with three colours, \\ every "
                  r"triangle getting all three", font_size=21, color=LAM),
            label(rf"3. \ the colours split the {n} corners {counts[0]} + {counts[1]} + {counts[2]}: \\ the smallest "
                  rf"class has at most $\lfloor n/3 \rfloor = {n // 3}$", font_size=21, color=YES),
            label(rf"4. \ put a guard on each of its {counts[best]} corners: \\ every triangle has one, \ and a triangle \\ "
                  r"is seen entirely from any corner", font_size=21, color=HEAD),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.3).to_edge(RIGHT, buff=0.4)
        if side.width > 6.4:
            side.width = 6.4
            side.to_edge(RIGHT, buff=0.4)
        with self.voiceover(
            "Steve Fisk found a proof in 1978 that fits on a postcard. <bookmark mark='a'/> First triangulate the "
            "gallery with diagonals. That is always possible: Gary Meisters showed every polygon has an ear, three "
            "consecutive corners whose triangle lies inside, and cutting ears one by one triangulates it. <bookmark "
            "mark='b'/> The triangles, joined across diagonals, form a tree. Colour the corners of one triangle "
            "blue, green and yellow; each neighbouring triangle shares two coloured corners, so its third has only "
            "one colour left. Walking the tree colours every corner, and every triangle gets all three colours. "
            "<bookmark mark='c'/> Some colour is used at most n over three times. <bookmark mark='d'/> Put a guard "
            "on every corner of that colour. Each triangle has one, and a triangle is seen entirely from any of its "
            "corners, so the whole gallery is watched."
        ) as vo:
            self.play(FadeIn(head), Create(poly), FadeIn(vdots))
            vo.wait_until("a")
            self.play(FadeIn(side[0]), LaggedStart(*[Create(x) for x in diags], lag_ratio=0.08), run_time=2.5)
            vo.wait_until("b")
            self.play(FadeIn(side[1]))
            order = []
            for t in tris:
                for i in t:
                    if i not in order:
                        order.append(i)
            self.play(LaggedStart(*[Transform(vdots[i], coloured[i]) for i in order], lag_ratio=0.12), run_time=3.5)
            vo.wait_until("c")
            self.play(FadeIn(side[2]))
            vo.wait_until("d")
            self.play(FadeIn(side[3]), LaggedStart(*[FadeIn(s, scale=1.6) for s in stars], lag_ratio=0.2))
        self.wait(0.3)
        self.clear_scene()

    def cost(self):
        with self.voiceover(
            "How fast can we triangulate a simple polygon without holes? <bookmark mark='a'/> Maintaining a set of valid ears gives a quadratic algorithm. Our short implementation repeatedly rescans candidates and containment points, and can take cubic time. The displayed count records candidate and containment tests, not every arithmetic operation. <bookmark mark='b'/> Splitting into monotone pieces, then using stacks, gives n log n time. <bookmark mark='c'/> Chazelle proved a linear-time bound in 1991. <bookmark mark='d'/> Our two hundred polygons, each with sixty vertices, all pass independent triangle, area and colouring checks. The smallest colour gives a valid guard set, usually smaller than the worst-case bound, without certifying a minimum. <bookmark mark='e'/> Finding a minimum continuous point-guard set is existential-real complete, hence NP-hard. This is a different task from Fisk's constructive guarantee. <bookmark mark='f'/> Coverage and triangulation motivate practical variants, whose geometric and visibility assumptions must be stated separately."
        ) as vo:
            B.storyboard(self, vo, "abcdef", [
                B.Panel(B.pair(B.pic("polytope"), B.pic("clock"), h=2.6, w=3.6, buff=0.7), r"how fast can we cut it up?"),
                B.Panel(B.pair(B.pic("polytope"), pix.mono("ear?", "#F6C453", 60), B.pic("hourglass"), h=2.2, w=3.0, buff=0.6), r"snip ears one by one: slow"),
                B.Panel(B.pair(pix.math(r"n \log n"), pix.over(*[pix.box(" ", "#5BA8FF", 20, 2.2, 0.55) for _ in range(4)], buff=0.12), h=2.6, w=3.6, buff=0.7), r"split first, then stacks"),
                B.Panel(B.row(D.trophy(2.0), B.named(B.pair(B.say_(r"1991", "#B79CFF")), r"Chazelle", size=40), buff=0.9), r"linear time"),
                B.Panel(B.row(B.named(B.pair(B.say_(r"200", "#FF9F43")), r"polygons", size=40), B.named(B.pair(B.say_(r"60", "#FF9F43")), r"corners each", size=40), B.pic("shield_check"), buff=0.9), r"ours, checked"),
                B.Panel(B.pair(B.pic("eye"), B.say_(r"?", "#48D6C8"), h=2.6, w=3.6, buff=0.7), r"the fewest guards: NP-hard"),
                B.Panel(B.pair(B.pic("map_dots"), D.robot_arm(2.2), h=2.6, w=3.6, buff=0.7), r"real rooms, real robots"),
            ])
        self.clear_scene()
