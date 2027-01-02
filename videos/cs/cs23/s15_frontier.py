from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs23.common import (CTRL, DATA, HEAD, LAM, NO, PART, YES, View3, grid_table, load, mono, words)


class Frontier(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.fast()
        self.hirsch()
        self.hardness()
        self.open_()

    def way_in(self):
        with self.voiceover(
            "A ladybird sits on a corner of a cut diamond. It only walks along the edges. How many edges is it, "
            "at most, to the furthest corner? <bookmark mark='a'/> On a diamond, you can simply count. <bookmark "
            "mark='b'/> But mathematicians also cut diamonds with hundreds of dimensions, and there nobody knows "
            "a good limit. <bookmark mark='c'/> It matters, because the most famous method in this film walks "
            "exactly like that ladybird."
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(picture("bug > polytope"), r"a ladybird that walks along edges"),
                B.Panel(B.row(B.pic('polytope', 2.8), B.say_('1, 2, 3', '#4CD98A', 100), buff=1.0), r"on a diamond, just count"),
                B.Panel(picture("polytope*6 > ?"), r"in hundreds of dimensions, nobody knows"),
                B.Panel(picture("bug > polytope > seal"), r"the simplex method walks like this"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(14, r"Frontier: \ faster LPs, \ the Hirsch question \ and the UGC", r"What is still open about optimization?", lit=(2010, 2022), extra=((2010, r"Santos"), (2022, r"almost-linear max flow")), part=PART, said="Chapter fourteen. Frontier: faster linear programs, the Hirsch question, and the unique "
                            "games conjecture.")

    def fast(self):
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
            
            
            "How fast can a linear program be solved at all? <bookmark mark='a'/> There are two ways to save: "
            "take fewer steps, or make each step cheaper. And counting operations isn't the same as counting "
            "digits. <bookmark mark='b'/> In 2019 Michael Cohen, Yin Tat Lee and Zhao Song brought it down to "
            "about the time of multiplying two large matrices, give or take a logarithm. Jan van den Brand did it "
            "without using chance. <bookmark mark='c'/> In 2022 six authors did something similar for flows "
            "through networks. Their time is almost in proportion to the size of the network, if the numbers in "
            "it aren't too large. <bookmark mark='d'/> These are theorems first of all. Our small programs don't "
            "use them."
        )
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.row(B.pic("clock", 2.4), region(goal=True), buff=1.0), r"how fast can a linear program be solved?", HEAD),
                B.Panel(B.row(B.named(pix.math("+\\ \\times", DATA, 130), r"operations", GREY_A, 54), pix.math(r"\neq", NO, 130), B.named(pix.bits("0110", size=100), r"bits", GREY_A, 54), buff=0.9), r"two ways to count", WHITE),
                B.Panel(B.row(pix.math(r"n^{\omega}", YES, 190), B.named(label(r"one matrix product", font_size=64, color=YES), r"times a logarithm", GREY_A, 52), buff=0.9), r"2019: dense LPs, at today's exponents", YES),
                B.Panel(B.row(pix.graph({"s": (-2, 0), "a": (0, 1), "b": (0, -1), "t": (2, 0)}, ["sa", "sb", "at", "bt", "ab"], directed=True, lit=("s", "t")), pix.math(r"m^{1 + o(1)}", LAM, 170), buff=1.0), r"2022: exact flows, in almost linear time", LAM),
                B.Panel(B.row(B.pic("seal", 2.2), pix.math(r"\neq", NO, 130), B.pic("code_page", 2.2), buff=0.9), r"theorems, with conditions; not our code", GREY_A),
            ])
        self.clear_scene()

    def hirsch(self):
        self.ask(r"The polynomial Hirsch conjecture: \\ is a polytope's diameter polynomial?", [r"proved", r"open"], 1,
                 say="Is the edge diameter of every polytope bounded by a polynomial in its dimension and faces?",
                 reveal="Open. The original Hirsch bound was disproved by Santos in 2010; the polynomial version stands.")
        f = load("frontier")
        d = f["draw"]
        V = [tuple(v) for v in d["V"]]
        head = label(r"How long can the walk be? \ The Hirsch conjecture", font_size=30).to_edge(UP, buff=0.3)
        view = View3(origin=np.array([-3.6, -0.4, 0]), scale=1.45, th=-0.5, ph=0.4)
        path = d["path"]

        def scene3():
            g = view.polytope(V, d["faces"], color=DATA, opacity=0.14, width=1.4)
            pth = VGroup(*[Line(view.p(V[a]), view.p(V[b]), color=HEAD, stroke_width=4.5)
                           for a, b in zip(path, path[1:])])
            ends = VGroup(Dot(view.p(V[path[0]]), radius=0.08, color=YES), Dot(view.p(V[path[-1]]), radius=0.08,
                                                                               color=NO))
            return VGroup(g, pth, ends)
        poly = always_redraw(scene3)
        cap = label(rf"{d['facets']} random facets, \ {d['vertices']} vertices: \ the two farthest vertices are "
                    rf"{d['diam']} edges apart", font_size=18, color=GREY_A).to_corner(DL, buff=0.4)
        rows = [[str(r["n"]), str(r["hirsch"]), f"{r['mean_diam']:.1f}", str(r["max_diam"])] for r in f["rows"]]
        tab = grid_table([r"facets $n$", r"Hirsch: $n - 3$", r"mean diameter", r"worst"], rows,
                         widths=[1.5, 2.0, 2.0, 1.1], row_h=0.38, font_size=19, mono_cols=(),
                         colors=[[WHITE, NO, YES, GREY_A]] * len(rows))
        tab.to_edge(RIGHT, buff=0.35).shift(UP * 1.35)
        tcap = label('20 certified bounded 3D samples per size; \\ rejected draws retained', font_size=17, color=GREY_A).next_to(tab, UP, buff=0.12)
        notes = VGroup(
            flush(r"Hirsch \ (1957): \ any two vertices of a $d$-polytope with $n$ facets \\ are at most $n - d$ edges "
                  r"apart", font_size=20, color=WHITE),
            flush(r"\textbf{false}: \ Santos \ (2010), \ a 43-dimensional polytope with 86 facets \\ and diameter "
                  r"at least 44", font_size=20, color=NO),
            flush('historical: \\ Kalai--Kleitman (1992); \\\\ Todd (2014) refines to $(n-d)^{\\log_2 d}$',
                  font_size=20, color=HEAD),
            flush(r"\textbf{polynomial Hirsch}: \ is the diameter at most a polynomial in $n$ and $d$? \\ No simplex "
                  r"rule can be polynomial unless it is", font_size=20, color=LAM),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.22).next_to(tab, DOWN, buff=0.35).align_to(tab, LEFT)
        room = 7.0 - notes.get_left()[0]
        if notes.width > room:
            notes.width = room
            notes.next_to(tab, DOWN, buff=0.35).align_to(tab, LEFT)
        with self.voiceover(
            (
            
            
            "How far can the ladybird have to walk? <bookmark mark='a'/> This solid has twenty-four faces and "
            "forty-four corners. The longest walk you could need is eight edges. We measured from every corner. "
            "<bookmark mark='b'/> In 1957 Warren Hirsch guessed that you never need more than the number of faces "
            "minus the number of dimensions. <bookmark mark='c'/> Here are twenty random solids of each size. "
            "They all have three dimensions, so they say nothing about a thousand. <bookmark mark='d'/> In 2010 "
            "Francisco Santos showed that the guess is wrong. His shape has forty-three dimensions and eighty-six "
            "faces, and some walk in it needs at least forty-four steps. <bookmark mark='e'/> How long can it "
            "get, then? The best limits we have are enormous. Gil Kalai and Daniel Kleitman proved one in 1992, "
            "and Michael Todd improved it in 2014. <bookmark mark='f'/> If walks could be that long, no rule "
            "could make simplex always fast. And even if they're short, somebody still has to find the way. The "
            "exercise lets you try."
        )
        ) as vo:
            self.play(FadeIn(head), FadeIn(poly))
            vo.wait_until("a")
            self.play(FadeIn(cap), view.th.animate.set_value(0.9), run_time=4.0, rate_func=linear)
            vo.wait_until("b")
            self.play(FadeIn(notes[0]))
            vo.wait_until("c")
            self.play(FadeIn(tcap), FadeIn(VGroup(*tab.cells[0])), FadeIn(tab.rule),
                      LaggedStart(*[FadeIn(VGroup(*r)) for r in tab.cells[1:]], lag_ratio=0.25),
                      view.th.animate.set_value(2.2), run_time=4.0)
            vo.wait_until("d")
            self.play(FadeIn(notes[1]))
            vo.wait_until("e")
            self.play(FadeIn(notes[2]))
            vo.wait_until("f")
            self.play(FadeIn(notes[3]), view.th.animate.set_value(3.2), run_time=3.0)
        self.wait(0.3)
        poly.clear_updaters()
        self.clear_scene()

    def hardness(self):
        head = label(r"How good can an approximation be?", font_size=32).to_edge(UP, buff=0.35)
        rows = [[r"vertex cover", r"$2$", r"$\sqrt2$ \ (Khot, \ Minzer, \ Safra 2018)", r"$2$ \ (Khot--Regev)"],
                [r"MAX-CUT", r"$0.878$", r"$16/17 \approx 0.941$ \ (H\aa stad)", r"$0.878$ \ (KKMO)"],
                [r"MAX-3SAT", r"$7/8$", r"$7/8$ \ (H\aa stad 2001)", r"---"],
                [r"set cover", r"$\ln n$", r"$(1 - \varepsilon)\ln n$ \ (Dinur--Steurer)", r"---"],
                [r"metric TSP", '$1.5-\\varepsilon$ (2021)', r"$123/122$ \ (Karpinski et al.)", r"---"]]
        tab = grid_table([r"problem", 'selected guarantee', r"NP-hard to beat", r"hard if UGC holds"], rows,
                         widths=[2.3, 2.3, 4.6, 3.0], row_h=0.46, font_size=20, mono_cols=(),
                         colors=[[WHITE, YES, NO, LAM]] * len(rows))
        tab.next_to(head, DOWN, buff=0.4).set_x(0)
        notes = VGroup(
            label('PCP: \\ polynomial NP-witness encoding; \\ constant queries; \\ completeness and soundness gap', font_size=21, color=WHITE),
            label(r"so approximating past a threshold is as hard as solving: \ Part 27 builds it", font_size=21,
                  color=NO),
            label(r"Khot's \textbf{unique games conjecture} \ (2002): \ one more step, \ and many gaps close "
                  r"exactly", font_size=21, color=LAM),
            label('Raghavendra (2008), \\ under UGC: \\ appropriate SDP rounding is optimal for each fixed finite-domain CSP', font_size=21, color=YES),
        ).arrange(DOWN, buff=0.22).next_to(tab, DOWN, buff=0.4)
        with self.voiceover(
            (
            
            "How close to the best can a fast method get? <bookmark mark='a'/> For some problems we know exactly "
            "where the wall is. For others we only know it if a guess is right. The table keeps the two apart. "
            "<bookmark mark='b'/> The walls rest on one astonishing theorem, called PCP. You can write a proof so "
            "that a checker only has to look at a handful of letters, picked at random. True claims pass, and "
            "false ones are caught with a fair chance. <bookmark mark='c'/> From that it follows that even "
            "getting close can be NP-hard. For one problem about logic puzzles, MAX-3SAT, no fast method can "
            "promise more than seven eighths, unless P equals NP. <bookmark mark='d'/> And if the Unique Games "
            "Conjecture is right, then double for the street lamps, and eighty-seven point eight per cent for the "
            "two classrooms, are the end of the road. <bookmark mark='e'/> Prasad Raghavendra went further. If "
            "it's right, one recipe of arrows and rounding is the best possible for a whole family of problems."
        )
        ) as vo:
            self.play(FadeIn(head))
            vo.wait_until("a")
            self.play(FadeIn(VGroup(*tab.cells[0])), FadeIn(tab.rule),
                      LaggedStart(*[FadeIn(VGroup(*r)) for r in tab.cells[1:]], lag_ratio=0.25))
            for mk, n_ in zip("bcde", notes):
                vo.wait_until(mk)
                self.play(FadeIn(n_))
        self.wait(0.3)
        self.clear_scene()

    def open_(self):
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
            
            
            "Three things nobody knows. <bookmark mark='a'/> Is there a method for linear programs whose number "
            "of steps depends only on how many unknowns and limits there are, and not on how long the numbers "
            "are? <bookmark mark='b'/> How far can the ladybird have to walk? <bookmark mark='c'/> And is the "
            "Unique Games Conjecture true? A lot hangs on that answer. <bookmark mark='d'/> The exercise starts "
            "small. Make solids, measure the distances between their corners, and see how well a walking rule "
            "does against the shortest way. Write down what failed, too. It won't settle these questions. But "
            "this is how you begin."
        )
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.row(B.pic("light_bulb", 2.8), label("?", font_size=180, color=HEAD), buff=0.7), r"three questions", HEAD),
                B.Panel(B.row(pix.mono("7", DATA, 110), pix.math(r"\text{or}", GREY_B, 60), pix.mono("7.38190562", DATA, 80), B.pic("clock", 1.9), buff=0.7), r"the same steps, however long the numbers?", NO),
                B.Panel(B.row(region(path=(0, 1, 2, 3), hot=3), pix.math("?", HEAD, 180), buff=0.9), r"how many corners between any two?", HEAD),
                B.Panel(B.row(B.pic("matching", 2.4), pix.math("?", LAM, 180), buff=0.9), r"is the unique games conjecture true?", LAM),
                B.Panel(B.row(B.pic("polytope", 2.2), D.magnifier(0.9), B.pic("clipboard", 2.2), buff=0.8), r"the exercise: small polytopes, checked exactly", GREY_A),
            ])
        self.clear_scene()
