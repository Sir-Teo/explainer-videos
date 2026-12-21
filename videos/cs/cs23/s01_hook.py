from __future__ import annotations

from explainer.industry import draw as D
from explainer.cs import *  # noqa: F403
from videos.cs.cs23.common import (CTRL, DATA, HEAD, LAM, NO, PART, YES, View3, grid_table, load, mono, words)


class Hook(WatchScene):
    def construct(self):
        self.diet()
        self.three()
        self.title(PART)

    def diet(self):
        """Stigler's cheapest diet: 77 foods on a shelf, nine nutrients to fill, and a floor nobody can go under."""
        year = label(r"The cheapest diet, 1945", font_size=40).to_edge(UP, buff=0.4)
        rng = np.random.default_rng(77)
        foods = VGroup(*[RoundedRectangle(corner_radius=0.06, width=0.34, height=0.34, stroke_width=0, fill_opacity=0.9,
                                          fill_color=(DATA, HEAD, YES, LAM, NO)[int(c)]) for c in rng.integers(0, 5, 77)])
        foods.arrange_in_grid(7, 11, buff=0.1).move_to(LEFT * 4.0 + UP * 0.35)
        nf = label(r"77 foods", font_size=34, color=GREY_A).next_to(foods, DOWN, buff=0.25)
        cups = VGroup(*[RoundedRectangle(corner_radius=0.05, width=0.42, height=2.9, stroke_color=GREY_B, stroke_width=2,
                                         fill_opacity=0) for _ in range(9)]).arrange(RIGHT, buff=0.2)
        cups.move_to(RIGHT * 3.6 + UP * 0.65)
        need = Line(cups.get_corner(UL) + DOWN * 0.45 + LEFT * 0.15, cups.get_corner(UR) + DOWN * 0.45 + RIGHT * 0.15,
                    color=YES, stroke_width=4)
        nn = label(r"9 nutrients, enough of each", font_size=34, color=GREY_A).move_to([cups.get_center()[0], nf.get_center()[1], 0])
        fills = VGroup(*[Rectangle(width=0.36, height=2.5 + e, stroke_width=0, fill_color=YES, fill_opacity=0.75)
                         .move_to(c.get_bottom(), aligned_edge=DOWN).shift(UP * 0.04)
                         for c, e in zip(cups, (0.0, 0.3, 0.05, 0.36, 0.2, 0.0, 0.34, 0.1, 0.02))])
        basket = VGroup(D.sack(1.5), VGroup(Circle(radius=0.55, stroke_width=0, fill_color="#5DBB63", fill_opacity=1),
                        Circle(radius=0.36, stroke_width=3, stroke_color="#A7E3A1"), Circle(radius=0.18, stroke_width=3,
                        stroke_color="#A7E3A1")), D.can(1.2, band="#7EC8F5")).arrange(RIGHT, buff=0.35).move_to(foods)
        three = label(r"flour, cabbage, evaporated milk", font_size=34, color=GREY_A).move_to(nf)
        desks = VGroup(*[Square(0.27, stroke_width=0, fill_color=DATA, fill_opacity=0.9) for _ in range(120)])
        desks.arrange_in_grid(8, 15, buff=0.09).move_to(foods)
        nd = label(r"120 person-days of arithmetic", font_size=34, color=DATA).move_to(nf)
        floor = Line(LEFT * 2.6, RIGHT * 2.6, color=YES, stroke_width=8).move_to(RIGHT * 3.6 + DOWN * 0.35)
        paid = D.price_tag("$39.93", 2.7, color=HEAD).move_to(RIGHT * 3.6 + UP * 1.6)
        best = D.price_tag("$39.69", 2.7, color=YES).next_to(floor, UP, buff=0.05)
        with self.voiceover(
            "In 1945 the economist George Stigler asked what it costs, at the least, to feed a person for a year. He "
            "had seventy-seven foods and nine nutrients, and a person needs enough of each. <bookmark mark='a'/> By "
            "trial and insight he found a diet costing thirty-nine dollars and ninety-three cents a year, at 1939 "
            "prices, mostly wheat flour, cabbage and evaporated milk. He wrote that there was no direct way to find "
            "the true minimum. <bookmark mark='b'/> Two years later George Dantzig invented one. Jack Laderman's "
            "team worked his simplex method by hand on desk calculators, <bookmark mark='c'/> roughly a hundred and "
            "twenty person-days of arithmetic, and found thirty-nine sixty-nine. And it came with something Stigler "
            "could not have: a proof that no diet is cheaper. <bookmark mark='d'/> That proof, which this part calls "
            "duality, is the idea that lasts."
        ) as vo, self.wide():
            self.play(FadeIn(year), LaggedStart(*[FadeIn(f, scale=0.7) for f in foods], lag_ratio=0.02, run_time=2.4), FadeIn(nf))
            self.play(FadeIn(cups), Create(need), FadeIn(nn))
            vo.wait_until("a")
            self.play(FadeOut(foods), FadeOut(nf), FadeIn(basket), FadeIn(three),
                      LaggedStart(*[GrowFromEdge(f, DOWN) for f in fills], lag_ratio=0.12, run_time=2.4),
                      *self.phrase(label(r"\$39.93 a year, found by hand", font_size=46, color=HEAD)))
            vo.wait_until("b")
            self.play(FadeOut(basket), FadeOut(three), FadeOut(VGroup(cups, need, fills, nn)), FadeIn(nd), FadeIn(paid),
                      LaggedStart(*[FadeIn(d) for d in desks], lag_ratio=0.03, run_time=4.0),
                      *self.phrase(label(r"1947: the simplex method", font_size=46, color=DATA)))
            vo.wait_until("c")
            self.play(paid.animate.set_opacity(0.4), FadeIn(best, shift=DOWN * 0.5), run_time=1.0)
            self.play(Create(floor), *self.phrase(label(r"and a proof: nothing is cheaper", font_size=46, color=YES)))
            vo.wait_until("d")
            self.play(Flash(floor, color=YES, line_length=0.3), *self.phrase(label(r"duality", font_size=60, color=YES)))
        self.wait(0.3)
        self.clear_scene()

    def three(self):
        d = load("lp")
        ts = load("tsp")
        on = load("online")
        head = label(r"Three kinds of answer", font_size=36).to_edge(UP, buff=0.35)
        view = View3(origin=LEFT * 4.6 + DOWN * 1.1, scale=0.62, th=-0.7, ph=0.55, center=(1.2, 1.2, 1.2))
        poly = view.polytope(d["vertices"], d["faces"], color=DATA, opacity=0.25)
        opt = Dot(view.p(d["opt"]), radius=0.1, color=HEAD)
        P = ts["draw"]["P"]
        sc = 0.42
        o2 = np.array([-0.9, -1.6, 0])

        def T(p):
            return o2 + np.array([p[0] * sc, p[1] * sc, 0])
        cities = VGroup(*[Dot(T(p), radius=0.045, color=WHITE) for p in P])
        tour = ts["draw"]["tour"]
        route = Polygon(*[T(P[i]) for i in tour], color=YES, stroke_width=2.5)
        r = on["rows"][2]
        bars = VGroup()
        for k, (nm, v, col) in enumerate((("LRU", r["lru"], DATA), ("OPT", r["opt"], YES))):
            h = 2.2 * v / r["lru"]
            b = Rectangle(width=0.55, height=h, stroke_width=0, fill_color=col, fill_opacity=0.85)
            b.move_to([3.6 + k * 1.0, -2.2 + h / 2, 0])
            bars.add(VGroup(b, label(nm, font_size=18, color=col).next_to(b, DOWN, buff=0.1)))
        caps = VGroup(
            label(rf"a linear program: \\ optimum {d['opt_value']:.0f}, \\ \textbf{{proved}} optimal", font_size=21,
                  color=DATA).move_to(LEFT * 4.6 + UP * 1.5),
            label(rf"the salesman's 13 cities: \\ hard in general, \\ but heuristics within a few percent",
                  font_size=21, color=YES).move_to(LEFT * 0.2 + UP * 1.5),
            label(rf"a cache that can't see the future: \\ LRU's faults against \\ the clairvoyant optimum", font_size=21,
                  color=HEAD).move_to(RIGHT * 4.1 + UP * 1.5),
        )
        with self.voiceover(
            "This part is about choosing the best, and about the three kinds of answer we can get. <bookmark "
            "mark='a'/> For linear programs, the best point of a polytope, there are fast algorithms and exact answers "
            "that come with a proof. <bookmark mark='b'/> For problems with integer choices, like the travelling "
            "salesman, the exact answer is NP-hard; we settle for algorithms with proven guarantees, and heuristics "
            "that do better than the guarantees promise. <bookmark mark='c'/> And for decisions made without seeing "
            "the future, like which page to evict from a cache, we measure ourselves against a clairvoyant who sees "
            "everything, and prove we are never too far behind."
        ) as vo:
            self.play(FadeIn(head))
            vo.wait_until("a")
            self.play(FadeIn(poly), FadeIn(opt, scale=1.5), FadeIn(caps[0]))
            vo.wait_until("b")
            self.play(FadeIn(cities), Create(route), FadeIn(caps[1]), run_time=1.5)
            vo.wait_until("c")
            self.play(LaggedStart(*[GrowFromEdge(b, DOWN) for b in bars], lag_ratio=0.3), FadeIn(caps[2]))
        self.wait(0.3)
        self.clear_scene()

