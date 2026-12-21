from __future__ import annotations

import math

from explainer.industry import draw as D
from explainer.cs import *  # noqa: F403
from videos.cs.cs40.common import (DATA, HEAD, KERN, LAM, NO, PART, YES, load)

PKC = [DATA, LAM, YES, HEAD, KERN, NO, GREY_B]


class Hook(WatchScene):
    def construct(self):
        self.crisis()
        self.repo()
        self.title(PART)

    def crisis(self):
        """A bridge and a program; a project that overruns; and the crowd that makes it later."""
        when = label(r"Garmisch, October 1968", font_size=40).to_edge(UP, buff=0.35)
        room = VGroup(*[D.person(0.62, color=GREY_B) for _ in range(50)]).arrange_in_grid(5, 10, buff=(0.4, 0.18)).move_to(UP * 0.4)
        span = D.bridge(5.2).move_to(LEFT * 3.5 + UP * 0.6)
        rng = np.random.default_rng(68)
        pts = [np.array([RIGHT[0] * (3.6 + 2.0 * x), 0.7 + 1.5 * y, 0]) for x, y in rng.uniform(-1, 1, (13, 2))]
        tangle = VGroup(*[Line(pts[i], pts[j], stroke_color=NO, stroke_width=2, stroke_opacity=0.7)
                          for i in range(13) for j in rng.choice(13, 3, replace=False) if i != j],
                        *[Square(0.42, stroke_width=0, fill_color=DATA, fill_opacity=1).move_to(p) for p in pts])
        lb = label(r"engineering", font_size=36, color=YES).move_to([-3.5, -1.7, 0])
        lt = label(r"writing programs?", font_size=36, color=NO).move_to([3.6, -1.7, 0])
        due = DashedLine(UP * 2.7, DOWN * 1.5, color=WHITE, stroke_width=4).move_to(LEFT * 0.6 + UP * 0.55)
        ld = label(r"promised", font_size=32, color=WHITE).next_to(due, DOWN, buff=0.15)
        plan = VGroup(*[RoundedRectangle(corner_radius=0.08, width=5.4, height=0.55, stroke_width=0, fill_color=DATA, fill_opacity=0.9)
                        .move_to([-3.3, 2.0 - 0.95 * k, 0]) for k in range(4)])
        late = VGroup(*[Rectangle(width=w, height=0.55, stroke_width=0, fill_color=NO, fill_opacity=0.9)
                        .move_to([-0.6 + w / 2, 2.0 - 0.95 * k, 0]) for k, w in enumerate((3.4, 5.6, 4.3, 6.6))])
        army = VGroup(*[Dot(radius=0.05, color=HEAD) for _ in range(1000)]).arrange_in_grid(20, 50, buff=0.09).move_to(UP * 0.55)
        team = VGroup(*[D.person(0.62, color=HEAD) for _ in range(12)]).arrange(RIGHT, buff=0.3).move_to(UP * 1.9)
        bar = RoundedRectangle(corner_radius=0.08, width=6.0, height=0.7, stroke_width=0, fill_color=NO, fill_opacity=0.9)
        bar.move_to([-3.2, 0.2, 0])
        end = Line(UP * 0.7, DOWN * 0.7, color=WHITE, stroke_width=5).move_to(bar.get_right())
        note_ = tag(r"schematic").to_corner(DR, buff=0.3)
        with self.voiceover(
            "In October 1968, about fifty people met in the Bavarian town of Garmisch for a NATO conference with a "
            "deliberately provocative title. <bookmark mark='a'/> Software Engineering. Building bridges was "
            "engineering; writing programs, so far, was not. <bookmark mark='b'/> The participants spoke of a "
            "software crisis: large systems arriving years late, far over budget, unreliable, and almost impossible "
            "to change. <bookmark mark='c'/> The most famous example was IBM's operating system for the "
            "System/360, which at its peak occupied more than a thousand people. Fred Brooks, who managed it, wrote "
            "a book about what went wrong, The Mythical Man-Month. <bookmark mark='d'/> Its best-known sentence is "
            "Brooks' law: adding manpower to a late software project makes it later. We will test that, and much "
            "else, with simulations and with data."
        ) as vo, self.wide():
            self.play(FadeIn(when), LaggedStart(*[FadeIn(x) for x in room], lag_ratio=0.04, run_time=2.4))
            vo.wait_until("a")
            self.play(FadeOut(room), FadeIn(span), FadeIn(lb), *self.phrase(label(r"Software Engineering", font_size=50, color=WHITE)))
            self.play(LaggedStart(*[FadeIn(x) for x in tangle], lag_ratio=0.03, run_time=1.6), FadeIn(lt))
            vo.wait_until("b")
            self.play(FadeOut(VGroup(span, tangle, lb, lt)), Create(due), FadeIn(ld), FadeIn(note_),
                      LaggedStart(*[GrowFromEdge(x, LEFT) for x in plan], lag_ratio=0.15), run_time=1.6)
            self.play(LaggedStart(*[GrowFromEdge(x, LEFT) for x in late], lag_ratio=0.25, run_time=3.0),
                      *self.phrase(label(r"late, over budget, unreliable", font_size=46, color=NO)))
            vo.wait_until("c")
            self.play(FadeOut(VGroup(due, ld, plan, late, note_)),
                      LaggedStart(*[FadeIn(army[k:k + 50]) for k in range(0, 1000, 50)], lag_ratio=0.12, run_time=2.6),
                      *self.phrase(label(r"IBM's OS/360: over 1,000 people", font_size=46, color=HEAD)))
            vo.wait_until("d")
            self.play(FadeOut(army), FadeIn(team[:4]), GrowFromEdge(bar, LEFT), FadeIn(end), FadeIn(note_),
                      *self.phrase(label(r"Brooks' law: add people, finish later", font_size=46, color=YES)))
            for k in (4, 6, 8, 10):
                self.play(FadeIn(team[k:k + 2], shift=DOWN * 0.2),
                          bar.animate.stretch_to_fit_width(bar.width + 1.45, about_edge=LEFT), end.animate.shift(RIGHT * 1.45),
                          run_time=0.9)
        self.wait(0.4)
        self.clear_scene()

    def repo(self):
        r = load("repo")
        hist = load("history")
        head = label(r"The software you are watching", font_size=36).to_edge(UP, buff=0.3)
        pk = list(r["by_package"].items())
        groups = []
        for name, d in pk[:6]:
            groups.append((name, d["modules"]))
        other = sum(d["modules"] for _, d in pk[6:])
        if other:
            groups.append(("other", other))
        total = sum(n for _, n in groups)
        # the squares fill a fixed band, however many modules there are
        width, height = 12.6, 3.1
        cols = math.ceil(math.sqrt(total * width / height))
        step = min(width / cols, height / math.ceil(total / cols))
        rows = [VGroup() for _ in range(math.ceil(total / cols))]
        k = 0
        for gi, (name, n) in enumerate(groups):
            for _ in range(n):
                x, y = k % cols, k // cols
                rows[y].add(Square(step * 0.8, stroke_width=0, fill_color=PKC[gi % len(PKC)],
                                   fill_opacity=0.85).move_to([(x - (cols - 1) / 2) * step, 2.75 - y * step, 0]))
                k += 1
        squares = VGroup(*rows)
        keys = VGroup(*[label(rf"\texttt{{{name.replace('_', chr(92) + '_')}}}: \ {n:,}", font_size=27,
                              color=PKC[i % len(PKC)]) for i, (name, n) in enumerate(groups)]).arrange_in_grid(
            rows=2, buff=(0.5, 0.16), col_alignments="l" * 4)
        keys.next_to(squares, DOWN, buff=0.3).set_x(0)
        stats = VGroup(
            label(rf"{total:,} modules, \ {r['lines']:,} lines", font_size=36, color=WHITE),
            label(rf"{r['n_edges']:,} imports", font_size=36, color=GREY_A),
            label(rf"{len(r['cycles'])} import cycles, \ {r['upward']} the wrong way", font_size=36, color=NO),
            label(rf"{hist['commits']:,} commits in the first month", font_size=36, color=HEAD),
        ).arrange_in_grid(rows=2, buff=(0.9, 0.24), col_alignments="ll")
        stats.next_to(keys, DOWN, buff=0.4).set_x(0)
        day = label(r"this repository on 6 November 2026", font_size=20, color=GREY_B).to_corner(DR, buff=0.25)
        with self.voiceover(
            "This part is about software as something large and long-lived, built and changed by many hands. So "
            "the first specimen is the software that made this series. <bookmark mark='a'/> Each square is one "
            "Python module of this repository, coloured by where it lives: the shared library, the scenes of each "
            "series, the tools and the tests. <bookmark mark='b'/> On the day we wrote this part, two thousand "
            "six hundred modules and six hundred thousand lines, joined by more than five and a half thousand imports. <bookmark mark='c'/> We will "
            "measure it like any other system: its dependencies, its cycles, the places where its own rules are "
            "broken. There are five import cycles, and three imports that run the wrong way between its layers. "
            "<bookmark mark='d'/> And it has a history: thirteen hundred commits in its first month, every one of "
            "them recorded, which we will mine for a kind of coupling no import statement shows. It is not a large "
            "system by industrial standards, but it is large enough to show every problem in this part."
        ) as vo, self.wide():
            grey = squares.copy().set_fill(GREY_D)
            self.play(FadeIn(head), LaggedStart(*[FadeIn(s) for s in grey], lag_ratio=0.3), run_time=5)
            vo.wait_until("a")
            self.play(FadeOut(grey), LaggedStart(*[FadeIn(s) for s in squares], lag_ratio=0.3), FadeIn(day),
                      run_time=3)
            self.play(FadeIn(keys))
            vo.wait_until("b")
            self.play(FadeIn(stats[0]), FadeIn(stats[1]))
            vo.wait_until("c")
            self.play(FadeIn(stats[2]))
            vo.wait_until("d")
            self.play(FadeIn(stats[3]))
        self.wait(0.5)
        self.clear_scene()



_ = (KERN,)
