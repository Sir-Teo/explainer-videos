from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from explainer.cs.algo import optim as O
from fractions import Fraction
from videos.cs.cs23.common import (CTRL, DATA, HEAD, LAM, NO, PART, YES, View3, grid_table, load, mono, words)

VARS = ["x_1", "x_2", "x_3", "s_1", "s_2", "s_3"]


def frac_tex(s):
    if "/" in s:
        a, b = s.split("/")
        neg = a.startswith("-")
        a = a.lstrip("-")
        return ("-" if neg else "") + rf"\tfrac{{{a}}}{{{b}}}"
    return s


class Simplex(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.walk()
        self.tableau()
        self.budget()
        self.rules()

    def way_in(self):
        with self.voiceover(
            "You're on a hill in thick fog, and want to get to the top. <bookmark mark='a'/> So at every "
            "junction, take a path that goes up. <bookmark mark='b'/> When all of them go down, stop. <bookmark "
            "mark='c'/> On a real hill you may be standing on the wrong summit, with a higher one hidden in the "
            "mist. On the hills we're about to climb, that can't happen."
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(B.row(VGroup(FunctionGraph(lambda x: 1.9*np.exp(-(x-1.2)**2/0.9)+1.0*np.exp(-(x+1.6)**2/0.5)-1.1, x_range=[-3.4,3.4], color='#4CD98A', stroke_width=8), Dot([-2.6,-0.78,0], radius=0.17, color='#FFD166')), B.pic('cloud', 1.8), buff=0.5), r"a hill in the fog"),
                B.Panel(B.row(pix.graph({'a':(-2,-1),'b':(0,0),'c':(1.8,1.2),'d':(1.8,-1)},['ab','bc','bd'],hot=('ab','bc'))), r"always take a path up"),
                B.Panel(picture("stop_sign"), r"all paths go down: stop"),
                B.Panel(VGroup(FunctionGraph(lambda x: 1.9*np.exp(-(x-1.2)**2/0.9)+1.0*np.exp(-(x+1.6)**2/0.5)-1.1, x_range=[-3.4,3.4], color='#4CD98A', stroke_width=8), Dot([-1.6,0.05,0], radius=0.17, color='#FFD166')), r"is there a higher one?"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(2, r"The simplex method", r"How do you walk to the best corner?", lit=(1947,), extra=((1947, r"Dantzig's simplex"),), part=PART, said="Chapter two. The simplex method.")

    def walk(self):
        self.ask(r"The simplex method moves...", [r"through the interior", r"along edges, vertex to vertex"], 1,
                 say="How does the simplex method move through the polytope?",
                 reveal="Along edges, from vertex to vertex, improving the objective each time.")
        d = load("lp")
        s = load("simplex")
        head = label(r"Walk along edges, \ uphill", font_size=34).to_edge(UP, buff=0.3)
        view = View3(origin=LEFT * 4.6 + DOWN * 0.9, scale=1.15, th=-0.75, ph=0.42, center=(1.2, 1.0, 1.0))
        V, F = d["vertices"], d["faces"]
        poly = always_redraw(lambda: view.polytope(V, F, color=DATA, opacity=0.2))
        ax = always_redraw(lambda: view.axes(3.2))
        path = s["dantzig"]["path"]
        vals = [sum(c * x for c, x in zip(d["c"], p)) for p in path]
        here = ValueTracker(0.0)

        def walker():
            t = here.get_value()
            k = min(int(t), len(path) - 2)
            f = t - k
            a, b = np.array(path[k]), np.array(path[k + 1])
            return Dot(view.p(*(a + (b - a) * f)), radius=0.11, color=HEAD)
        w = always_redraw(walker)
        trail = always_redraw(lambda: VGroup(*[Line(view.p(path[i]), view.p(path[i + 1]), color=HEAD, stroke_width=4)
                                               for i in range(min(int(here.get_value()), len(path) - 1))]))
        side = VGroup(
            label(r"start at a vertex: \ the origin, \ make nothing", font_size=28, color=WHITE),
            flush(r"at each vertex, \ look along its edges: \\ is any of them uphill?", font_size=28, color=LAM),
            flush(rf"move along it to the next vertex: \\ profit {vals[0]:.0f} $\to$ {vals[1]:.1f} $\to$ {vals[2]:.0f}",
                  font_size=28, color=HEAD),
            flush('nonnegative reduced costs certify optimality; \\\\ feasible incumbent alone is insufficient', font_size=28, color=YES),
            label(rf"{s['dantzig']['pivots']} pivots, \ each a little Gaussian elimination", font_size=28, color=GREY_A),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.4).to_edge(RIGHT, buff=0.4)
        if side.width > 7.6:
            side.width = 7.6
            side.to_edge(RIGHT, buff=0.4)
        with self.voiceover(
            (
            
            "Dantzig's simplex method walks from corner to corner, always uphill. <bookmark mark='a'/> Ours "
            "starts at the origin, where you make nothing at all. In some problems even finding a place to start "
            "takes work, and our little program doesn't do that. <bookmark mark='b'/> Look at the edges, and pick "
            "one that goes up. <bookmark mark='c'/> Follow it until a wall stops you. Here the profit goes from "
            "zero to twelve and a half, and then to thirteen. <bookmark mark='d'/> When the numbers say that no "
            "direction helps, you've reached the best corner anywhere. Just not moving isn't enough, because at "
            "some corners you can take a step and stay where you are. <bookmark mark='e'/> Two steps, and we have "
            "the best plan, and a proof of it."
        )
        ) as vo:
            poly.wide_shot = True           # the solid turns: the camera stands back and lets it
            self.play(FadeIn(head), FadeIn(ax), FadeIn(poly), FadeIn(w))
            self.add(trail, w)
            vo.wait_until("a")
            self.play(FadeIn(side[0]))
            vo.wait_until("b")
            self.play(FadeIn(side[1]), view.th.animate.set_value(-0.45), run_time=2.0)
            vo.wait_until("c")
            self.play(FadeIn(side[2]))
            self.play(here.animate.set_value(1.0), run_time=2.0)
            self.play(here.animate.set_value(1.999), run_time=2.0)
            vo.wait_until("d")
            self.play(FadeIn(side[3]), Flash(view.p(path[-1]), color=YES))
            vo.wait_until("e")
            self.play(FadeIn(side[4]), view.th.animate.set_value(-0.95), run_time=2.5)
        for m in (poly, ax, w, trail):
            m.clear_updaters()
        self.wait(0.3)
        self.clear_scene()

    def tableau(self):
        s = load("simplex")
        tabs = s["tableaux"]
        head = label(r"The algebra: \ pivoting a tableau", font_size=34).to_edge(UP, buff=0.3)

        def table(t):
            hdr = [r"basis"] + [f"${v}$" for v in VARS] + [r"rhs"]
            rows = []
            for i, row in enumerate(t["T"]):
                rows.append([f"${VARS[t['basis'][i]]}$"] + [f"${frac_tex(v)}$" for v in row])
            rows.append([r"$z$"] + [f"${frac_tex(v)}$" for v in t["z"]])
            cols = []
            for i in range(len(rows)):
                cc = [YES] + [WHITE] * 6 + [HEAD]
                cols.append(cc)
            g = grid_table(hdr, rows, widths=[1.2] + [0.95] * 6 + [1.1], row_h=0.5, font_size=22, mono_cols=(),
                           colors=cols)
            return g
        tbs = [table(t).next_to(head, DOWN, buff=0.45).set_x(0) for t in tabs]
        notes = VGroup(
            label(r"slack variables turn $\le$ into $=$; \ the slacks form the first basis \ (the origin)",
                  font_size=21, color=WHITE),
            label(r"entering: \ a negative entry in the bottom row \ (an uphill edge; \ Dantzig picks the most "
                  r"negative)", font_size=21, color=LAM),
            label(r"leaving: \ the \textbf{ratio test}, \ the first constraint to become tight along that edge",
                  font_size=21, color=HEAD),
            label(r"one pivot updates the full tableau: \ $O(m(n+m))$ arithmetic, including slacks", font_size=21, color=GREY_A),
            label(r"bottom row all $\ge 0$: \ optimal, \ $z = 13$; \ the slack columns hold the dual \ (chapter 3)",
                  font_size=21, color=YES),
        ).arrange(DOWN, buff=0.18).to_edge(DOWN, buff=0.3)

        def mark(i):
            t = tabs[i]
            if t["enter"] is None:
                return VGroup()
            tb = tbs[i]
            col = VGroup(*[tb.cells[r][1 + t["enter"]] for r in range(len(tb.cells))])
            row = VGroup(*tb.cells[1 + t["leave_row"]])
            return VGroup(SurroundingRectangle(col, color=LAM, buff=0.05),
                          SurroundingRectangle(row, color=HEAD, buff=0.05))
        with self.voiceover(
            
            "On paper, the walk is a table of numbers. <bookmark mark='a'/> For each resource, add one more "
            "unknown: how much of it is left over. These are called slacks. At the start everything is left over. "
            "<bookmark mark='b'/> The bottom row is about profit. A negative number there means that making more "
            "of that product pays. Dantzig takes the most negative one, which here is product one. <bookmark "
            "mark='c'/> How far can you go? For each resource, divide what you have by what you use. The smallest "
            "answer runs out first: here it's two and a half. <bookmark mark='d'/> Then tidy the table with one "
            "step of Gaussian elimination. <bookmark mark='e'/> Do it once more for product three, and nothing in "
            "the bottom row is negative. The profit is thirteen. And look at the numbers under the slacks: one, "
            "zero and one. Those are prices for the resources. The next chapter shows that they're a proof."
        ) as vo:
            self.play(FadeIn(head), FadeIn(tbs[0]))
            vo.wait_until("a")
            self.play(FadeIn(notes[0]))
            vo.wait_until("b")
            m0 = mark(0)
            self.play(FadeIn(notes[1]), Create(m0[0]))
            vo.wait_until("c")
            self.play(FadeIn(notes[2]), Create(m0[1]))
            vo.wait_until("d")
            self.play(FadeIn(notes[3]), FadeOut(m0), ReplacementTransform(tbs[0], tbs[1]))
            m1 = mark(1)
            self.play(Create(m1))
            vo.wait_until("e")
            self.play(FadeOut(m1), ReplacementTransform(tbs[1], tbs[2]))
            self.play(FadeIn(notes[4]), Indicate(VGroup(*tbs[2].cells[-1][4:7]), color=YES))
        self.wait(0.3)
        self.clear_scene()

    def rules(self):
        def region(path=(), hot=None, goal=False):
            # a feasible region with its corners; the walk along its edges in yellow
            v = [(-2.4, -1.1), (-0.4, -1.5), (1.7, -0.9), (2.3, 0.5), (0.9, 1.6), (-1.5, 1.2)]
            p = [np.array([x, y, 0]) for x, y in v]
            g = VGroup(Polygon(*p, stroke_width=5, stroke_color=DATA, fill_color=DATA, fill_opacity=0.18))
            if goal:
                g.add(Arrow([-0.4, -0.3, 0], [1.2, 0.8, 0], buff=0, stroke_width=9, color=LAM))
            for a, b in zip(path, path[1:]):
                g.add(Arrow(p[a], p[b], buff=0.05, stroke_width=9, color=HEAD))
            if hot is not None:
                g.add(Dot(p[hot], radius=0.17, color=YES))
            return g
        with self.voiceover(
            (
            
            "At a corner, which way should you go? <bookmark mark='a'/> Dantzig takes the edge with the largest "
            "number in the bottom row. That isn't always the steepest one. <bookmark mark='b'/> And at some "
            "corners you can go round in circles for ever, without moving. <bookmark mark='c'/> Robert Bland "
            "found a cure: among the edges that help, always take the first one on the list. With exact numbers, "
            "it never goes round in circles. <bookmark mark='d'/> Our program rewrites the whole table at every "
            "step. Real solvers keep a compact version, and measure how steep each edge is. <bookmark mark='e'/> "
            "Here it was quick. But one quick example promises nothing, and the next chapters show why."
        )
        ) as vo:
            B.storyboard(self, vo, "abcde", [
                B.Panel(region(path=(0, 1, 2)), r"at a corner, which edge?", HEAD),
                B.Panel(B.row(pix.cells(("5", "4", "3"), color=GREY_B, lit=(0,), side=1.4, size=70), B.arrow(), region(path=(0, 1)), buff=0.8), r"Dantzig: the largest coefficient", WHITE),
                B.Panel(B.row(B.pic("repeat", 2.4), pix.math(r"\infty", NO, 190), buff=1.0), r"some corners let you circle for ever", NO),
                B.Panel(B.row(pix.cells(("$x_1$", "$x_2$", "$x_3$"), color=GREY_B, lit=(0,), hue=YES, side=1.4, size=60), pix.tick(1.3), buff=0.9), r"Bland: always the smallest index, and never a circle", YES),
                B.Panel(B.row(B.named(pix.grid([[1] * 7] * 4, on=LAM, side=0.42), r"ours: every entry", GREY_A, 50), B.named(pix.grid([[1 if i >= j else 0 for j in range(4)] for i in range(4)], on=YES, side=0.42), r"in practice: factors", GREY_A, 50), buff=1.6), r"the work in one step", LAM),
                B.Panel(B.row(region(path=(0, 1, 2, 3, 4), hot=4), pix.math("?", NO, 190), buff=1.0), r"quick here; no promise in general", GREY_A),
            ])
        self.clear_scene()


    def budget(self):
        stopped = O.simplex([1], [[1]], [1], exact=True, max_pivots=0)
        solved = O.simplex([1], [[1]], [1], exact=True, max_pivots=1)
        assert stopped['status'] == 'iteration_limit' and stopped['x_exact'] == [0]
        assert stopped['value_exact'] == 0 and stopped['duals_exact'] == [0]
        assert solved['status'] == 'optimal' and solved['value_exact'] == 1
        head = label('A feasible incumbent still needs an optimality certificate',font_size=31).to_edge(UP,buff=.35)
        line = NumberLine(x_range=[0,1,.25],length=4,include_numbers=True,font_size=25).move_to(LEFT*3.7+DOWN*.3)
        start = Dot(line.n2p(0),radius=.11,color=NO)
        end = Dot(line.n2p(1),radius=.11,color=YES)
        names = VGroup(label('feasible: x = 0',font_size=22,color=NO).next_to(start,UP,buff=.35),
                       label('optimal: x = 1',font_size=22,color=YES).next_to(end,DOWN,buff=.35))
        rows = VGroup(
            MathTex(r'\max x\quad\hbox{subject to }0\le x\le1',font_size=32,color=WHITE),
            label('zero pivot budget: iteration limit; incumbent value 0',font_size=23,color=NO),
            MathTex(r'y=0:\quad y\not\ge1',font_size=36,color=NO),
            label('the returned dual does not cover the objective',font_size=22,color=NO),
            MathTex(r'x=1,\ y=1:\quad c^Tx=b^Ty=1',font_size=33,color=YES),
            label('one pivot: feasible pair and equal objectives certify 1',font_size=22,color=YES),
        ).arrange(DOWN,buff=.33).move_to(RIGHT*2.5)
        if rows.width>7.3:rows.width=7.3;rows.set_x(2.5)
        with self.voiceover(
            "What if you stop too early? Say x lies between zero and one, and you want it as large as possible. "
            "<bookmark mark='a'/> Allow our program no steps at all. It gives you zero, and says honestly that it "
            "ran out of steps. Zero is allowed, but the best is one. <bookmark mark='b'/> The price it gives is "
            "zero too, and that doesn't cover what x is worth. So nothing has been proved. An allowed answer "
            "isn't always the best one. <bookmark mark='c'/> Now allow one step. Both x and the price come out as "
            "one. The two sides agree, and that's the proof.") as vo:
            self.play(FadeIn(head),Create(line),FadeIn(start),FadeIn(names[0]),FadeIn(rows[0]))
            vo.wait_until('a');self.play(FadeIn(rows[1]))
            vo.wait_until('b');self.play(FadeIn(rows[2]),FadeIn(rows[3]))
            vo.wait_until('c');self.play(FadeIn(end),FadeIn(names[1]),FadeIn(rows[4]),FadeIn(rows[5]))
        self.wait(.3);self.clear_scene()
