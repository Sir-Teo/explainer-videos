from __future__ import annotations

from explainer import storyboard as B
from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs22.common import (CTRL, DATA, HEAD, LAM, NO, PART, YES, fit, grid_table, load, mono, words)

COLS = [DATA, YES, LAM, HEAD, CTRL, "#e07b9a", "#7fd1d1"]


class Sweep(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.animate_sweep()
        self.measured()

    def way_in(self):
        with self.voiceover(
            "Here's a city map with thousands of streets. Where do they cross? <bookmark mark='a'/> You could "
            "take every street, and compare it with every other. That's millions of comparisons, and nearly all "
            "of them are for nothing. <bookmark mark='b'/> So lay a ruler across the map, and slide it slowly "
            "from one side to the other. <bookmark mark='c'/> At any moment it only touches a few. What can you "
            "learn from those few?"
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(picture("skyline > map_dots"), r"where do the streets cross?"),
                B.Panel(B.row(B.say_(r'5{,}000', '#5AC8FA', 110), B.arrow(), B.say_(r'12{,}497{,}500', '#FF7A7A', 110), buff=0.7), r"compare them all? Far too many"),
                B.Panel(picture("ruler > ruler"), r"slide a ruler across the map"),
                B.Panel(B.row(VGroup(Line([0,-1.7,0],[0,1.7,0], color='#FFD166', stroke_width=8), *[Line([-2.4,a,0],[2.4,b,0], color='#5AC8FA', stroke_width=5) for a,b in ((1.2,0.6),(0.1,-0.5),(-1.4,-0.3))])), r"it touches only a few at a time"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(3, r"The sweep line", r"Which of $n$ segments cross, \ without testing every pair?", lit=(1979,), extra=((1979, r"Bentley--Ottmann"),), part=PART, said="Chapter three. The sweep line.")

    def animate_sweep(self):
        self.ask(r"$n$ segments, $k$ crossings. \\ The sweep line takes...", [r"$n^2$", r"$(n + k)\log n$"], 1,
                 say="n segments with k crossings among them. How long does the sweep take?",
                 reveal="n plus k, times log n: only neighbours on the sweep line are ever tested.")
        d = load("sweep")
        segs = [tuple(map(tuple, s)) for s in d["segs"]]
        allp = [p for s in segs for p in s]
        f, _ = fit(allp, center=LEFT * 2.3 + DOWN * 0.3, w=8.6, h=4.8)
        head = label(r"Bentley and Ottmann: \ sweep a vertical line", font_size=32).to_edge(UP, buff=0.3)
        S = VGroup(*[VGroup(Line(f(a), f(b), color=COLS[i], stroke_width=3),
                            mono(str(i), 16, COLS[i]).next_to(f(a), LEFT, buff=0.08)) for i, (a, b) in enumerate(segs)])
        y0, y1 = f((0, -0.4))[1], f((0, 6.4))[1]
        xmin = min(p[0] for p in allp) - 0.4
        sweep = Line([f((xmin, 0))[0], y0, 0], [f((xmin, 0))[0], y1, 0], color=HEAD, stroke_width=2.5)
        stat_head = label(r"status, \ top to bottom", font_size=20, color=GREY_A).move_to(RIGHT * 4.9 + UP * 2.4)
        ev_lab = label(r"the next event", font_size=20, color=GREY_D).move_to(RIGHT * 4.9 + DOWN * 2.7)

        def status_mob(st):
            g = VGroup(*[VGroup(RoundedRectangle(width=0.9, height=0.42, corner_radius=0.08, stroke_color=COLS[i],
                                                 stroke_width=2), mono(str(i), 18, COLS[i])) for i in st[::-1]])
            for b in g:
                b[1].move_to(b[0])
            g.arrange(DOWN, buff=0.1)
            if not len(g):
                return VGroup(VectorizedPoint(stat_head.get_bottom() + DOWN * 0.4))
            return g.next_to(stat_head, DOWN, buff=0.25)
        stat = status_mob([])
        found = {(a, b): p for a, b, p in d["found"]}
        marks = {}
        side = VGroup(
            label(r"events: \ endpoints, \ and crossings once predicted", font_size=21, color=WHITE),
            label(r"the \textbf{status}: \ the segments the line meets, \ in order", font_size=21, color=LAM),
            label(r"test only segments that become \textbf{neighbours} in the status", font_size=21, color=YES),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.2).to_edge(DOWN, buff=0.25).to_edge(LEFT, buff=0.5)
        kind_col = {"left end": DATA, "right end": GREY_B, "crossing": NO}
        with self.voiceover(
            
            "Take n line segments. Which of them cross? Testing every pair means about n squared tests, even if "
            "almost nothing crosses. <bookmark mark='a'/> In 1979 Jon Bentley and Thomas Ottmann slid a line "
            "across from left to right. It only stops where something happens: where a segment starts, ends, or "
            "crosses another. <bookmark mark='b'/> It always remembers which segments it's touching, from top to "
            "bottom. <bookmark mark='c'/> And here's the key. Before two segments can cross, they have to be next "
            "to each other on the line. So test only neighbours: when one arrives, when one leaves, and when two "
            "change places. <bookmark mark='d'/> Watch. Every crossing is foreseen the moment its two segments "
            "become neighbours. <bookmark mark='e'/> With the right bookkeeping, n segments with k crossings cost "
            "n plus k, times log n."
        ) as vo:
            self.play(FadeIn(head), LaggedStart(*[Create(s) for s in S], lag_ratio=0.15), run_time=2.0)
            vo.wait_until("a")
            self.play(Create(sweep), FadeIn(side[0]), FadeIn(stat_head))
            vo.wait_until("b")
            self.play(FadeIn(side[1]))
            vo.wait_until("c")
            self.play(FadeIn(side[2]))
            vo.wait_until("d")
            for e in d["log"]:
                x = f((e["x"], 0))[0]
                new = status_mob(e["status"])
                lab = label(rf"{e['kind']}" + (rf" \ {e['seg']}" if e["kind"] != "crossing" else
                                               rf" \ {e['seg']} $\times$ {e['other']}"),
                            font_size=21, color=kind_col[e["kind"]]).move_to(ev_lab)
                anims = [sweep.animate.set_x(x), Transform(stat, new), Transform(ev_lab, lab)]
                self.play(*anims, run_time=0.4)
                newly = [k for k in found if k not in marks and found[k][0] <= e["x"] + 1e-9]
                for k in newly:
                    marks[k] = Dot(f(found[k]), radius=0.09, color=NO)
                    self.play(FadeIn(marks[k], scale=1.6), run_time=0.15)
            vo.wait_until("e")
            self.play(sweep.animate.set_x(f((max(p[0] for p in allp) + 0.4, 0))[0]), run_time=0.8)
        self.wait(0.3)
        self.clear_scene()

    def measured(self):
        d = load("sweep")
        head = label(r"Short random segments in the unit square", font_size=32).to_edge(UP, buff=0.35)
        rows = [[words(r["n"]), words(r["k"]), words(r["events"]), words(r["tests"]), words(r["pairs"]),
                 f"{r['seconds'] * 1000:.0f} ms", r"yes" if r["ok"] else (r"---" if r["ok"] is None else r"NO")]
                for r in d["rows"]]
        tab = grid_table([r"segments $n$", r"crossings $k$", r"events", r"pair tests", r"all pairs", r"time",
                          r"same as brute force"], rows, widths=[1.9, 1.9, 1.5, 1.7, 1.9, 1.3, 2.6], row_h=0.5,
                         font_size=21, mono_cols=(), colors=[[WHITE, HEAD, DATA, YES, NO, GREY_A, YES]] * len(rows))
        tab.next_to(head, DOWN, buff=0.5).set_x(0)
        notes = VGroup(
            label(r"events $= 2n + k$; \ tests $\approx 2 \times$ events, \ against $n^2/2$ for brute force",
                  font_size=22, color=WHITE),
            label('balanced status: $O((n+k)\\log n)$; \\ our measured status is a plain list', font_size=22,
                  color=LAM),
            label(r"the sweep is a paradigm: \ turn a 2D problem into a sequence of 1D ones \ (Fortune's Voronoi "
                  r"sweep, \ chapter 5)", font_size=22, color=HEAD),
            label(r"in practice: \ map overlay in GIS, \ VLSI design-rule checks, \ Boolean operations on polygons "
                  r"in CAD", font_size=21, color=GREY_A),
        ).arrange(DOWN, buff=0.28).next_to(tab, DOWN, buff=0.45)
        with self.voiceover(
            
            "Here it is on random segments, up to three thousand of them. Every crossing was checked by testing "
            "all the pairs afterwards. <bookmark mark='a'/> It needs far fewer tests than there are pairs. "
            "<bookmark mark='b'/> The textbook version keeps its list in a tree. Ours is a plain list, so it's "
            "slower than it could be. In 1992 Chazelle and Edelsbrunner got the cost down to n log n, plus one "
            "step for each crossing. <bookmark mark='c'/> And the idea goes much further. Turn a flat picture "
            "into a story, and read it from left to right. We'll use it again for the pizzerias. <bookmark "
            "mark='d'/> The same trick lays one map on top of another, and checks the wiring of chips. Real "
            "programs also have to deal with awkward cases, such as three lines through one point."
        ) as vo:
            self.play(FadeIn(head), FadeIn(VGroup(*tab.cells[0])), FadeIn(tab.rule),
                      LaggedStart(*[FadeIn(VGroup(*r)) for r in tab.cells[1:]], lag_ratio=0.3))
            for mk, nt in zip("abcd", notes):
                vo.wait_until(mk)
                self.play(FadeIn(nt))
        self.wait(0.3)
        self.clear_scene()
