from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

from explainer.cs import *  # noqa: F403
from videos.cs.cs23.common import (CTRL, DATA, HEAD, LAM, NO, PART, YES, View3, grid_table, load, mono, words)


class Frontier(WatchScene):
    def construct(self):
        self.card()
        self.fast()
        self.hirsch()
        self.hardness()
        self.open_()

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
            "The first frontier is complexity under a stated input model. <bookmark mark='a'/> Interior-point "
            'advances reduce both iteration count and the cost of maintaining successive linear systems. '
            "Arithmetic-operation bounds and bit complexity are different. <bookmark mark='b'/> The selected "
            '2019 Cohen-Lee-Song result gives a dense-LP bound involving n to omega, two additional exponent '
            "terms, and a log accuracy factor. At the paper's exponent estimates the matrix-multiplication term "
            'dominates. Van den Brand gives a related deterministic bound. These dated theorems do not make '
            "every LP inherently equivalent to one matrix product. <bookmark mark='c'/> The selected 2022 "
            'six-author flow result gives almost-linear exact directed max-flow and min-cost flow for '
            "polynomially bounded integral input data. <bookmark mark='d'/> Dynamic graph and interior-point "
            'machinery are central to that result. The input assumptions and hidden factors belong to the '
            'theorem; none of these asymptotic algorithms is executed by our small Python examples.'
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
            label(r"Hirsch \ (1957): \ any two vertices of a $d$-polytope with $n$ facets \\ are at most $n - d$ edges "
                  r"apart", font_size=20, color=WHITE),
            label(r"\textbf{false}: \ Santos \ (2010), \ a 43-dimensional polytope with 86 facets \\ and diameter "
                  r"at least 44", font_size=20, color=NO),
            label('historical: \\ Kalai--Kleitman (1992); \\\\ Todd (2014) refines to $(n-d)^{\\log_2 d}$',
                  font_size=20, color=HEAD),
            label(r"\textbf{polynomial Hirsch}: \ is the diameter at most a polynomial in $n$ and $d$? \\ No simplex "
                  r"rule can be polynomial unless it is", font_size=20, color=LAM),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.22).next_to(tab, DOWN, buff=0.35).align_to(tab, LEFT)
        room = 7.0 - notes.get_left()[0]
        if notes.width > room:
            notes.width = room
            notes.next_to(tab, DOWN, buff=0.35).align_to(tab, LEFT)
        with self.voiceover(
            (
            "The second frontier concerns paths along polytope edges. <bookmark mark='a'/> Our drawn bounded "
            'three-dimensional polytope has twenty-four facets, forty-four vertices and diameter eight. '
            "Independent breadth-first searches check every vertex's eccentricity. <bookmark mark='b'/> Hirsch "
            "conjectured diameter at most facets minus dimension. <bookmark mark='c'/> Each displayed row "
            'contains twenty seeded, certified bounded three-dimensional samples. We reject uncertified draws '
            'before construction; these finite means support no universal growth law or high-dimensional claim. '
            "<bookmark mark='d'/> Santos disproved the original conjecture with a forty-three-dimensional "
            "example having eighty-six facets and diameter at least forty-four. <bookmark mark='e'/> Kalai and "
            "Kleitman's 1992 quasipolynomial bound is historical, not the latest bound. Todd's 2014 refinement "
            "is at most n minus d to the power log base two d. <bookmark mark='f'/> A polynomial general "
            'diameter bound would be necessary but not sufficient for an efficient pivot rule: the rule must '
            'also find appropriate objective-improving paths. Our exercise compares finite routing rules without '
            'attempting to settle the open conjecture.'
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
            "The third frontier asks how close polynomial algorithms can get. <bookmark mark='a'/> The table "
            'distinguishes selected algorithmic guarantees, unconditional NP-hardness thresholds and conditional '
            "Unique Games thresholds; fixed epsilon qualifications matter. <bookmark mark='b'/> The PCP theorem "
            'gives polynomial-size encodings of NP witnesses with a randomized verifier using logarithmically '
            'many random bits and constantly many queries. Completeness and a fixed soundness gap concern valid '
            "versus false statements, not perfect error detection in arbitrary proofs. <bookmark mark='c'/> Gap "
            "reductions yield approximation hardness, including Håstad's seven-eighths-plus-epsilon barrier for "
            "MAX-3SAT unless P equals NP. <bookmark mark='d'/> Under the Unique Games Conjecture the "
            'corresponding fixed-factor thresholds for vertex cover and MAX-CUT match their standard '
            'approximation guarantees. The two-to-two theorem yields a separate vertex-cover hardness result. '
            "<bookmark mark='e'/> Raghavendra's conditional optimality theorem concerns each fixed finite-domain "
            'constraint-satisfaction problem and its appropriate SDP rounding framework, not every problem '
            'called constraint satisfaction with unrestricted representation.'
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
            "Three questions organize this frontier. <bookmark mark='a'/> Strongly polynomial LP asks for an "
            'arithmetic-operation count polynomial in dimensions and independent of coefficient bit lengths, '
            'while also controlling intermediate encoding size. This is not a claim that reading '
            "arbitrary-precision input is free. <bookmark mark='b'/> A general polynomial bound on polytope "
            "diameter remains a separate geometric question. <bookmark mark='c'/> The Unique Games Conjecture "
            "governs conditional approximation thresholds. <bookmark mark='d'/> Our research-style exercise "
            'stays finite: generate certified bounded polytopes, compute exact graph distances, and compare a '
            'specified routing rule with shortest paths. Report seeds, failures and model limits; a successful '
            'finite experiment does not settle any of these open questions.'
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
