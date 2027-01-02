from __future__ import annotations

from explainer import storyboard as B
from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs22.common import (CTRL, DATA, HEAD, LAM, NO, PART, YES, fit, grid_table, load, mono, words)


class PointLocation(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.slabs()
        self.trapezoids()

    def way_in(self):
        with self.voiceover(
            "A ship calls the coastguard, and gives its position: two numbers. Whose waters is it in? <bookmark "
            "mark='a'/> The chart is covered with borders that bend and turn for thousands of miles. <bookmark "
            "mark='b'/> Checking every bend would take far too long, and there are more ships waiting. <bookmark "
            "mark='c'/> What could you prepare, so that each answer comes in an instant?"
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(picture("sailboat > speech"), r"here's where we are"),
                B.Panel(picture("world_map"), r"borders everywhere"),
                B.Panel(picture("sailboat*6 > hourglass"), r"and more ships are waiting"),
                B.Panel(picture("blueprint > clock"), r"what could you prepare?"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(11, r"Point location", r"Which region of the map am I in?", lit=(1976, 1991), extra=((1976, r"Dobkin--Lipton slabs"), (1991, r"Seidel's trapezoids")), part=PART, said="Chapter eleven. Point location.")

    def _base(self, d):
        segs = [tuple(map(tuple, s)) for s in d["segs"]]
        box = [(-0.5, -1.5), (11.5, -1.5), (11.5, 7.5), (-0.5, 7.5)]
        f, s = fit(box, center=LEFT * 2.5 + DOWN * 0.4, w=8.0, h=5.6)
        frame = Polygon(*[f(p) for p in box], color=GREY_D, stroke_width=1.5)
        S = VGroup(*[Line(f(a), f(b), color=DATA, stroke_width=3.2) for a, b in segs])
        ends = VGroup(*[Dot(f(p), radius=0.06, color=HEAD) for s_ in segs for p in s_])
        return segs, f, frame, S, ends

    def slabs(self):
        self.ask(r"Point location with vertical slabs. \\ Query time?", [r"$\log n$", r"$n$"], 0,
                 say="Cut the map into vertical slabs. How long does it take to find which region a point is in?",
                 reveal="Log n: one binary search for the slab, one inside it.")
        d = load("pointloc")
        segs, f, frame, S, ends = self._base(d)
        head = label(r"Slabs: \ fast, \ but too big", font_size=34).to_edge(UP, buff=0.3)
        xs = sorted({p[0] for s in segs for p in s})
        sl = VGroup(*[DashedLine(f((x, -1.5)), f((x, 7.5)), color=GREY_B, stroke_width=1.2, dash_length=0.07)
                      for x in xs])
        q = (6.2, 3.3)
        qd = Dot(f(q), radius=0.09, color=NO)
        side = VGroup(
            flush('noncrossing segments, distinct endpoint $x$; \\\\ query a face inside a fixed box', font_size=21,
                  color=WHITE),
            flush(r"draw a vertical line through every endpoint: \\ within a slab the segments don't cross, \\ so they "
                  r"are sorted", font_size=21, color=GREY_A),
            flush(r"two binary searches: \ the slab, \ then the segment \\ below: \ $O(\log n)$", font_size=21,
                  color=YES),
            flush(r"but each slab may store every segment: \\ $O(n^2)$ space \ (Dobkin and Lipton, 1976)", font_size=21,
                  color=NO),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.3).to_edge(RIGHT, buff=0.4)
        if side.width > 5.2:
            side.width = 5.2
            side.to_edge(RIGHT, buff=0.4)
        with self.voiceover(
            
            "Your position is two numbers. Which region are you in? <bookmark mark='a'/> The map is a set of n "
            "short border lines. <bookmark mark='b'/> In 1976 David Dobkin and Richard Lipton gave the first "
            "quick answer. Draw a vertical line through every corner. Between two of these lines, no borders "
            "cross, so you can list them from bottom to top. <bookmark mark='c'/> Now look twice. Find your "
            "strip, then find your place in it. Each takes about log n steps. <bookmark mark='d'/> The trouble is "
            "space. A long border runs through many strips, and it has to be written down in every one. In the "
            "worst case that's n squared."
        ) as vo:
            self.play(FadeIn(head), FadeIn(frame), LaggedStart(*[Create(x) for x in S], lag_ratio=0.15), FadeIn(ends))
            vo.wait_until("a")
            self.play(FadeIn(side[0]), FadeIn(qd))
            vo.wait_until("b")
            self.play(FadeIn(side[1]), LaggedStart(*[Create(x) for x in sl], lag_ratio=0.05))
            vo.wait_until("c")
            k = sum(1 for x in xs if x < q[0])
            band = Rectangle(width=f((xs[k], 0))[0] - f((xs[k - 1], 0))[0], height=f((0, 7.5))[1] - f((0, -1.5))[1],
                             stroke_width=0).set_fill(YES, 0.15).move_to(
                [(f((xs[k], 0))[0] + f((xs[k - 1], 0))[0]) / 2, f((0, 3.0))[1], 0])
            self.play(FadeIn(side[2]), FadeIn(band), Indicate(qd, color=NO))
            vo.wait_until("d")
            self.play(FadeIn(side[3]))
        self.wait(0.3)
        self.clear_scene()

    def trapezoids(self):
        d = load("pointloc")
        segs, f, frame, S, ends = self._base(d)
        head = label(r"The trapezoidal map", font_size=34).to_edge(UP, buff=0.3)
        W = VGroup(*[Line(f(a), f(b), color=LAM, stroke_width=1.6) for a, b in d["walls"]])
        n = len(segs)
        side = VGroup(
            flush(r"from each endpoint, \ a wall up and down \\ only to the \textbf{nearest} segment", font_size=21,
                  color=LAM),
            label(rf"{n} segments: \ {d['trapezoids']} trapezoids $= 3n + 1$", font_size=21, color=YES),
            flush(r"each trapezoid's left side comes from one endpoint: \\ a left end gives two, \ a right end one: \\ "
                  r"at most $2n + n + 1$", font_size=21, color=WHITE),
            flush(r"random maps of 5, \ 20 and 80 segments: \\ " + ", \\ ".join(words(r["max"]) for r in d["rows"])
                  + r" \ trapezoids, \ every time", font_size=21, color=GREY_A),
            flush('textbook method: random insertion + search DAG; \\\\ our drawing enumerates walls directly', font_size=21,
                  color=HEAD),
            flush(r"expected $O(n)$ space, \ $O(\log n)$ query, \\ $O(n \log n)$ build \ (Mulmuley 1990; \ Seidel "
                  r"1991)", font_size=21, color=YES),
            flush(r"backwards analysis, \ a third time; \\ Kirkpatrick (1983): \ the same bounds, \ deterministically",
                  font_size=20, color=GREY_A),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.26).to_edge(RIGHT, buff=0.4)
        if side.width > 5.4:
            side.width = 5.4
            side.to_edge(RIGHT, buff=0.4)
        with self.voiceover(
            
            "So don't let the vertical lines run on for ever. Stop each one at the first border it meets. "
            "<bookmark mark='a'/> That cuts the map into simple pieces, called trapezoids. <bookmark mark='b'/> "
            "Our seven borders give twenty-two. <bookmark mark='c'/> In general, there are never more than three "
            "n plus one. Each border adds two at its left end, and one at its right. <bookmark mark='d'/> To find "
            "your piece quickly, you add the borders in random order, and remember how the pieces were cut. We've "
            "only drawn the pieces here, and haven't built that search. <bookmark mark='e'/> Built that way, it "
            "takes space in proportion to n, and an answer takes about log n steps, on average. <bookmark "
            "mark='f'/> The proof looks backwards, just as before. David Kirkpatrick has a method that needs no "
            "luck."
        ) as vo:
            self.play(FadeIn(head), FadeIn(frame), FadeIn(S), FadeIn(ends))
            vo.wait_until("a")
            self.play(LaggedStart(*[Create(w) for w in W], lag_ratio=0.08), FadeIn(side[0]), run_time=2.5)
            vo.wait_until("b")
            self.play(FadeIn(side[1]))
            vo.wait_until("c")
            self.play(FadeIn(side[2]), FadeIn(side[3]))
            vo.wait_until("d")
            self.play(FadeIn(side[4]))
            vo.wait_until("e")
            self.play(FadeIn(side[5]))
            vo.wait_until("f")
            self.play(FadeIn(side[6]))
        self.wait(0.3)
        self.clear_scene()
        self.checkpoint(
            [(r"What does the lifting map turn Delaunay into?", r"A lower convex hull in 3-D"),
             (r"What does backwards analysis exploit?", r"The last point inserted is a random one")],
            narration="Checkpoint. What does the lifting map turn a Delaunay triangulation into? And what does backwards "
                      "analysis exploit?",
            answers_narration="A lower convex hull in three dimensions. And that the last point inserted is equally likely to "
                              "be any of them.")
