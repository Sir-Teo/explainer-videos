from __future__ import annotations

import random

from explainer import storyboard as B
from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from explainer.cs.algo import geometry as G
from videos.cs.cs22.common import (CTRL, DATA, HEAD, LAM, NO, PART, YES, fit, grid_table, load, mono, words)


class Incremental(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.insertion()
        self.backwards()
        self.measured()

    def way_in(self):
        with self.voiceover(
            "You're playing against somebody who knows all your habits. They decide which card you get next, and "
            "it's always the worst one for you. <bookmark mark='a'/> There's nothing clever you can do about it. "
            "<bookmark mark='b'/> But you could shuffle the cards first. Now they have nothing to plan with. "
            "<bookmark mark='c'/> How much does a shuffle help? To find out, run the film backwards."
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(picture("four_cards > p1"), r"always the worst card next"),
                B.Panel(picture("brain > stop_sign"), r"being clever won't help"),
                B.Panel(picture("shuffle"), r"so shuffle first"),
                B.Panel(picture("film_roll > ?"), r"now run the film backwards"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(8, r"Random order \ and backwards analysis", r"Why insert the points in random order?", lit=(1989, 1993), extra=((1989, r"Clarkson--Shor"), (1993, r"Seidel's backwards analysis")), part=PART, said="Chapter eight. Random order and backwards analysis.")

    def insertion(self):
        rng = random.Random(8)
        P = [(rng.randint(0, 1000), rng.randint(0, 700)) for _ in range(16)]
        p = (480, 340)
        before = G.delaunay(P, seed=1).triangles()
        after = G.delaunay(P + [p], seed=1).triangles()
        k = len(P)
        conflict = [t for t in before if G.incircle_exact(*_ccw([P[i] for i in t]), p) > 0]
        new = [t for t in after if k in t]
        Q = P + [p]
        f, s = fit(Q, center=LEFT * 2.6 + DOWN * 0.3, w=7.4, h=5.4)
        head = label(r"Inserting one point", font_size=34).to_edge(UP, buff=0.3)
        sd = VGroup(*[Dot(f(q), radius=0.065, color=HEAD) for q in P])
        T0 = VGroup(*[Polygon(*[f(P[i]) for i in t], color=YES, stroke_width=1.8) for t in before])
        pd = Dot(f(p), radius=0.09, color=NO)
        bad = VGroup(*[Polygon(*[f(P[i]) for i in t], color=NO, stroke_width=2.2).set_fill(NO, 0.3) for t in conflict])
        circles = VGroup()
        for t in conflict[:3]:
            ux, uy, r = G._circumcircle(*[P[i] for i in t])
            circles.add(Circle(radius=r * s, color=NO, stroke_width=1.4, stroke_opacity=0.7).move_to(f((ux, uy))))
        newt = VGroup(*[Polygon(*[f(Q[i]) for i in t], color=LAM, stroke_width=2.2).set_fill(LAM, 0.25) for t in new])
        side = VGroup(
            label(r"find the triangle containing the new point", font_size=22, color=WHITE),
            label(rf"its \textbf{{conflicts}}: \ the triangles whose circles contain it \ ({len(conflict)} here)",
                  font_size=22, color=NO),
            label(r"remove them, \ and join the new point to the hole's corners", font_size=22, color=LAM),
            label(rf"new triangles $=$ the new point's degree \ ({len(new)})", font_size=22, color=YES),
            flush(r"(flipping from the containing triangle does the same thing, \\ one edge at a time)", font_size=20,
                  color=GREY_A),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.3).to_edge(RIGHT, buff=0.4)
        if side.width > 5.6:
            side.width = 5.6
            side.to_edge(RIGHT, buff=0.4)
        with self.voiceover(
            "The simplest way to build a Delaunay triangulation is to add the points one at a time. <bookmark "
            "mark='a'/> Here is a triangulation, and a new point to insert. First find the triangle that contains "
            "it. <bookmark mark='b'/> Then find every triangle whose empty circle the new point spoils, the "
            "triangles in conflict with it. <bookmark mark='c'/> Remove them all, leaving a hole shaped like a star "
            "around the new point, and join the new point to every corner of the hole. <bookmark mark='d'/> The "
            "number of new triangles is the new point's degree. <bookmark mark='e'/> Lawson's flips, starting "
            "from the triangle that contains the point, carry out exactly this change one edge at a time. The "
            "question is what the whole sequence of insertions costs."
        ) as vo:
            self.play(FadeIn(head), FadeIn(sd), FadeIn(T0))
            vo.wait_until("a")
            self.play(FadeIn(pd, scale=1.6), FadeIn(side[0]))
            vo.wait_until("b")
            self.play(FadeIn(bad), FadeIn(side[1]), LaggedStart(*[Create(c) for c in circles], lag_ratio=0.3))
            vo.wait_until("c")
            self.play(FadeOut(circles), FadeOut(bad), *[T0[before.index(t)].animate.set_stroke(opacity=0.0)
                                                         for t in conflict], FadeIn(side[2]))
            self.play(LaggedStart(*[FadeIn(t) for t in newt], lag_ratio=0.15), run_time=1.5)
            vo.wait_until("d")
            self.play(FadeIn(side[3]), Indicate(pd, color=NO))
            vo.wait_until("e")
            self.play(FadeIn(side[4]))
        self.wait(0.3)
        self.clear_scene()

    def backwards(self):
        self.ask(r"Insert points in random order. \\ Expected triangles changed per insertion?", [r"a constant",
                 r"about $n$"], 0,
                 say="Add the points in random order. How many triangles change, on average, per insertion?",
                 reveal="A constant, proved by running the analysis backwards.")
        head = label(r"Backwards analysis", font_size=34).to_edge(UP, buff=0.35)
        lines = VGroup(
            label(r"in a bad order, \ each new point can have degree $\Theta(i)$: \ $\Theta(n^2)$ in all", font_size=22,
                  color=NO),
            label(r"in a \textbf{random} order, \ run the algorithm \textbf{backwards}: \ the $i$-th point is a random "
                  r"one of the $i$ present", font_size=22, color=WHITE),
            MathTex(r"\mathbb{E}[\deg] = \frac{1}{i} \sum_{q} \deg(q) \;=\; \frac{2\,|E|}{i} \;\le\; "
                    r"\frac{2\,(3i - 6)}{i} \;<\; 6", font_size=34, color=YES),
            label(r"Euler: \ a planar triangulation with $i$ vertices has at most $3i - 6$ edges", font_size=21,
                  color=GREY_A),
            label('expected final-star size $<6$; \\ total update history $O(n)$ in expectation', font_size=22, color=YES),
            label('conflict-list point location: expected $O(n\\log n)$; \\ our locator walks triangles', font_size=22, color=LAM),
            label(r"Seidel (1993) named the trick; \ it prices quicksort, \ treaps and chapter 9's LP the same way",
                  font_size=21, color=HEAD),
        ).arrange(DOWN, buff=0.3).next_to(head, DOWN, buff=0.45)
        with self.voiceover(
            
            "If your opponent picks the order, the work can grow like n squared. <bookmark mark='a'/> Shuffle, "
            "and on average it doesn't. <bookmark mark='b'/> Here's the trick. Say i points are in. Which of them "
            "came last? After a shuffle, it could be any of them, all equally likely. <bookmark mark='c'/> So the "
            "last one has, on average, as many lines as any other point: twice the number of lines, divided by i. "
            "<bookmark mark='d'/> In a flat net of triangles, that's always below six. <bookmark mark='e'/> So "
            "each new point changes only a few things, and the total is in proportion to n. Our counter also "
            "includes the steps in between, so its numbers are higher. <bookmark mark='f'/> You also have to find "
            "the triangle where the new point lands. Done well, that gives n log n. Ours simply walks there. "
            "<bookmark mark='g'/> Raimund Seidel called this backwards analysis: look at the finished thing, and "
            "ask who came last."
        ) as vo:
            self.play(FadeIn(head), FadeIn(lines[0]))
            for mk, ln in zip("abcdefg", lines):
                vo.wait_until(mk)
                if ln is not lines[0]:
                    self.play(FadeIn(ln, shift=UP * 0.1))
        self.wait(0.3)
        self.clear_scene()

    def measured(self):
        d = load("delaunay")
        head = label(r"Measured: \ random order against a bad one", font_size=32).to_edge(UP, buff=0.35)
        rnd = [r for r in d["rows"] if r["order"] == "random"]
        adv = [r for r in d["rows"] if r["order"] == "adversarial"]
        t1 = grid_table([r"random points $n$", r"triangles made", r"per point", r"flips per point"],
                        [[words(r["n"]), words(r["created"]), f"{r['created'] / r['n']:.2f}", f"{r['flips'] / r['n']:.2f}"]
                         for r in rnd], widths=[2.6, 2.4, 1.8, 2.4], row_h=0.46, font_size=21, mono_cols=(),
                        colors=[[WHITE, DATA, YES, LAM]] * len(rnd))
        t2 = grid_table([r"bad set $n$", r"made, \ in its bad order", r"per point", r"made, \ shuffled", r"per point"],
                        [[words(r["n"]), words(r["created"]), f"{r['created'] / r['n']:.0f}", words(r["created_random"]),
                          f"{r['created_random'] / r['n']:.2f}"] for r in adv], widths=[1.9, 3.2, 1.6, 2.6, 1.6],
                        row_h=0.46, font_size=21, mono_cols=(), colors=[[WHITE, NO, NO, YES, YES]] * len(adv))
        VGroup(t1, t2).arrange(DOWN, buff=0.55).next_to(head, DOWN, buff=0.4)
        t1.set_x(0)
        t2.set_x(0)
        note = label(r"the bad set: \ a flat convex chain, \ then points above its middle inserted from the top down: "
                     r"\ each new one is joined to the whole chain", font_size=20, color=GREY_A).to_edge(DOWN, buff=0.4)
        with self.voiceover(
            
            "Does it work? These tables count every triangle we ever made, even the ones thrown away again. "
            "<bookmark mark='a'/> With random points in random order, the count grows along with n. <bookmark "
            "mark='b'/> Now a nasty case: points along a shallow curve, and then others above its middle, in the "
            "worst order. The count grows like n squared. <bookmark mark='c'/> The same points, shuffled, and the "
            "work drops sharply. That's one lucky shuffle out of many, of course. The proof is about the average."
        ) as vo:
            self.play(FadeIn(head))
            vo.wait_until("a")
            self.play(FadeIn(VGroup(*t1.cells[0])), FadeIn(t1.rule),
                      LaggedStart(*[FadeIn(VGroup(*r)) for r in t1.cells[1:]], lag_ratio=0.3))
            vo.wait_until("b")
            self.play(FadeIn(VGroup(*t2.cells[0])), FadeIn(t2.rule), FadeIn(note),
                      LaggedStart(*[FadeIn(VGroup(*r[:3])) for r in t2.cells[1:]], lag_ratio=0.3))
            vo.wait_until("c")
            self.play(LaggedStart(*[FadeIn(VGroup(*r[3:])) for r in t2.cells[1:]], lag_ratio=0.3))
        self.wait(0.3)
        self.clear_scene()


def _ccw(T):
    a, b, c = T
    if G.orient_int(a, b, c) < 0:
        return a, c, b
    return a, b, c
