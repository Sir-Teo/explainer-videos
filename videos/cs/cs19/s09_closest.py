from __future__ import annotations

import math

import numpy as np

from explainer import storyboard as B
from explainer.boards import picture
from explainer.industry import draw as D
from explainer.cs import *  # noqa: F403
from videos.cs.cs19.common import (BG, CODE, COST, CTRL, DATA, FUNC, HEAD, LAM, NO, PART, YES, grid_table, load,
                                   mono, words)


class Closest(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.split()
        self.strip()
        self.measured()

    def way_in(self):
        with self.voiceover(
            "There are five thousand planes in the air, and a computer must warn you if any two come too close. "
            "<bookmark mark='a'/> That's more than twelve million pairs to check. <bookmark mark='b'/> But one "
            "plane is over Norway and another is over Spain. Nobody needs to measure that. <bookmark mark='c'/> "
            "How do you skip almost all the pairs, and never miss the one that matters?"
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(picture("plane*12"), r"which two are too close?"),
                B.Panel(B.row(B.say_(r'5{,}000', '#FFD166', 110), B.arrow(), B.say_(r'12{,}497{,}500', '#FF7A7A', 110), buff=0.7), r"this many pairs"),
                B.Panel(B.row(D.plane(2.0), B.pic('world', 3.0), D.plane(2.0), buff=0.4), r"no need to measure these two"),
                B.Panel(picture("radar > ?"), r"skip almost all, miss none"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(8, r"The closest pair", r"Must we compare every pair of points?", lit=(1975,), extra=((1975, r"Shamos and Hoey"),), part=PART, said="Chapter eight. The closest pair.")

    def split(self):
        self.ask(r"The closest pair among a million points. \\ The work, divide and conquer?",
                 [r"half a trillion distances", r"about $n \log n$"], 1,
                 say="Find the closest two of a million points by divide and conquer. How much work?",
                 reveal="About n log n: only a thin strip near the dividing line needs checking.")
        d = load("closest")
        head = label(r"Divide and conquer, \ in the plane", font_size=34).to_edge(UP, buff=0.3)
        pts = sorted(map(tuple, d["show"]))
        dots = VGroup(*[Dot([x, y, 0], radius=0.06, color=DATA) for x, y in pts])
        mid = len(pts) // 2
        xm = (pts[mid - 1][0] + pts[mid][0]) / 2
        line = DashedLine([xm, 2.7, 0], [xm, -3.1, 0], color=GREY_B, stroke_width=2)

        def best(ps):
            b, pair = math.inf, None
            for i in range(len(ps)):
                for j in range(i + 1, len(ps)):
                    dd = math.dist(ps[i], ps[j])
                    if dd < b:
                        b, pair = dd, (ps[i], ps[j])
            return b, pair
        dl, pl = best(pts[:mid])
        dr, pr = best(pts[mid:])
        segl = Line([*pl[0], 0], [*pl[1], 0], color=YES, stroke_width=4)
        segr = Line([*pr[0], 0], [*pr[1], 0], color=LAM, stroke_width=4)
        side = VGroup(
            label(r"sort by $x$; \ split at the median", font_size=22, color=GREY_A),
            label(r"solve each half recursively: \ $\delta_L$ and $\delta_R$", font_size=22, color=GREY_A),
            label(r"$\delta = \min(\delta_L, \delta_R)$: \ the only better pair must cross the line", font_size=22,
                  color=HEAD),
            label(r"and cross it within $\delta$ of the line", font_size=22, color=YES),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.35).to_edge(RIGHT, buff=0.5)
        with self.voiceover(
            "Given a million points, which two are closest? Comparing every pair is half a trillion distances. "
            "<bookmark mark='a'/> Michael Shamos and Dan Hoey's divide and conquer, from 1975: sort the points "
            "from left to right and split them at the median. <bookmark mark='b'/> Find the closest pair on each "
            "side, recursively. <bookmark mark='c'/> Call the smaller of the two distances delta. Any pair closer "
            "than delta must have one point on each side of the line. <bookmark mark='d'/> And both of its points "
            "must lie within delta of the line, in a thin strip."
        ) as vo:
            self.play(FadeIn(head), FadeIn(dots))
            vo.wait_until("a")
            self.play(Create(line), FadeIn(side[0]))
            vo.wait_until("b")
            self.play(Create(segl), Create(segr), FadeIn(side[1]))
            vo.wait_until("c")
            self.play(FadeIn(side[2]))
            vo.wait_until("d")
            delta = min(dl, dr)
            strip = Rectangle(width=2 * delta, height=5.8, stroke_width=0, fill_color=HEAD, fill_opacity=0.15).move_to(
                [xm, -0.2, 0])
            self.play(FadeIn(strip), FadeIn(side[3]))
        self.wait(0.3)
        self.clear_scene()

    def strip(self):
        head = label(r"Why the strip is cheap", font_size=34).to_edge(UP, buff=0.3)
        s = 1.1
        c0 = np.array([-3.2, -0.6, 0])
        box = Rectangle(width=4 * s, height=2 * s, color=HEAD, stroke_width=2.5).move_to(c0)
        grid = VGroup(*[Line(c0 + np.array([x * s - 2 * s, -s, 0]), c0 + np.array([x * s - 2 * s, s, 0]),
                             color=GREY_D, stroke_width=1.5) for x in (1, 2, 3)],
                      Line(c0 + np.array([-2 * s, 0, 0]), c0 + np.array([2 * s, 0, 0]), color=GREY_D, stroke_width=1.5))
        mid = DashedLine(c0 + np.array([0, -1.4 * s, 0]), c0 + np.array([0, 1.4 * s, 0]), color=GREY_B)
        p = Dot(c0 + np.array([-0.6 * s, -s, 0]), radius=0.09, color=YES)
        pl = MathTex(r"p", font_size=28, color=YES).next_to(p, DOWN, buff=0.08)
        dl = label(r"$2\delta$ wide, \ $\delta$ high", font_size=20, color=HEAD).next_to(box, UP, buff=0.15)
        sq = label(r"8 squares of side $\delta / 2$", font_size=20, color=GREY_A).next_to(box, DOWN, buff=0.45)
        steps = VGroup(
            label(r"sort the strip by $y$; \ compare each point $p$ only with those above it within $\delta$",
                  font_size=21, color=GREY_A),
            label(r"they lie in a $2\delta \times \delta$ box, \ cut into eight $\frac{\delta}{2}$ squares", font_size=21,
                  color=GREY_A),
            label(r"two points in one square would be closer than $\frac{\delta}{\sqrt 2} < \delta$, \ on the same "
                  r"side: \ impossible", font_size=21, color=HEAD),
            label(r"so at most 7 comparisons per point: \ the strip costs $O(n)$", font_size=22, color=YES),
            MathTex(r"T(n) = 2\,T(n/2) + O(n) = O(n \log n)", font_size=32, color=LAM),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.3).to_edge(RIGHT, buff=0.4)
        if steps.width > 6.8:
            steps.scale_to_fit_width(6.8).to_edge(RIGHT, buff=0.4)
        halves=VGroup(Rectangle(width=2*s,height=2*s,stroke_width=0,fill_color=DATA,fill_opacity=.10).move_to(c0+LEFT*s),
                       Rectangle(width=2*s,height=2*s,stroke_width=0,fill_color=LAM,fill_opacity=.10).move_to(c0+RIGHT*s)).set_z_index(-2)
        invariant=label("within each recursive half: pair distance at least delta",font_size=19,color=DATA).to_edge(DOWN,buff=.4)
        with self.voiceover(
            
            "The strip could still hold thousands of points. <bookmark mark='a'/> So go up it from bottom to top. "
            "Compare each point only with those less than delta above it. <bookmark mark='b'/> They all lie in a "
            "box two delta wide and delta high. Cut it into eight small squares. <bookmark mark='c'/> A square "
            "lies on one side of the line, where no two points are closer than delta. But inside a square "
            "everything is closer than that. So each holds at most one point. <bookmark mark='d'/> Eight squares, "
            "and one is taken by the point itself. That leaves seven to check, never more. Two points in the same "
            "place are spotted at once. <bookmark mark='e'/> Two halves, plus one quick pass: n log n."
        ) as vo:
            self.play(FadeIn(head), Create(box), Create(mid), FadeIn(halves),FadeIn(p), FadeIn(pl), FadeIn(dl))
            vo.wait_until("a")
            self.play(FadeIn(steps[0]))
            vo.wait_until("b")
            self.play(Create(grid), FadeIn(sq), FadeIn(steps[1]))
            vo.wait_until("c")
            self.play(FadeIn(steps[2]),FadeIn(invariant))
            vo.wait_until("d")
            self.play(FadeIn(steps[3]))
            vo.wait_until("e")
            self.play(FadeIn(steps[4]))
        self.wait(0.3)
        self.clear_scene()

    def measured(self):
        d = load("closest")
        head = label(r"Counted and timed", font_size=34).to_edge(UP, buff=0.3)
        rows = [[f"{r['n']:,}", f"{r['brute_computations']:,}", f"{r['dist_computations']:,}",
                 f"{r['s'] * 1000:.0f} ms" if r["s"] < 1 else f"{r['s']:.2f} s"] for r in d["rows"]]
        tab = grid_table([r"points", r"all pairs", r"divide and conquer", r"time"], rows,
                         widths=[2.2, 3.6, 3.6, 2.2], row_h=0.5, font_size=21,
                         colors=[[WHITE, NO, YES, LAM]] * len(rows)).next_to(head, DOWN, buff=0.5)
        r1k = d["rows"][1]
        last = d["rows"][-1]
        brute_last = r1k["brute_s"] / r1k["brute_computations"] * last["brute_computations"]
        pts = VGroup(
            label(rf"most comparisons made by any one point in a strip: \ {max(r['strip_max'] for r in d['rows'])} "
                  r"\ (the bound says 7)", font_size=21, color=HEAD),
            label(rf"a hundred thousand points: \ {last['s']:.1f} s, \ against about {brute_last / 60:.0f} minutes "
                  r"for all pairs", font_size=21, color=YES),
            label(r"randomized: \ expected $O(n)$ by hashing grid cells \ (Rabin, \ 1976)", font_size=20,
                  color=GREY_B),
        ).arrange(DOWN, buff=0.2).to_edge(DOWN, buff=0.5)
        with self.voiceover(
            
            "How many distances did it really measure? <bookmark mark='a'/> For a hundred thousand points, about "
            "a hundred and forty-two thousand, where comparing every pair would take five billion. No point was "
            "ever compared with more than two others in the strip, though the proof allows seven. <bookmark "
            "mark='b'/> Every answer matches SciPy's. We only timed the every-pair method on small cases. The "
            "large figure is worked out from those. <bookmark mark='c'/> With some luck you can do even better. "
            "Throw the points into a grid, and on average the time is just proportional to n."
        ) as vo:
            self.play(FadeIn(head), FadeIn(tab))
            for mk, p in zip("abc", pts):
                vo.wait_until(mk)
                self.play(FadeIn(p))
        self.wait(0.3)
        self.clear_scene()
