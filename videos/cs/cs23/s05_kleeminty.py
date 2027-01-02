from __future__ import annotations

from explainer import storyboard as B
from explainer.boards import picture
from explainer.cs import pics as pix
from explainer.cs import *  # noqa: F403
from videos.cs.cs23.common import (CTRL, DATA, HEAD, LAM, NO, PART, YES, View3, grid_table, load, mono, words)


class KleeMinty(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.cube()
        self.counts()
        self.smoothed()

    def way_in(self):
        with self.voiceover(
            "Somebody who doesn't like you has designed a building. You want to get to the roof, and on every "
            "landing you take the steepest stairs. <bookmark mark='a'/> You climb and climb. <bookmark mark='b'/> "
            "And you go through every single room before you come out at the top. <bookmark mark='c'/> Then you "
            "look back, and see that there was a door to the roof next to the one you came in by."
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(picture("blueprint > p1"), r"a building, made by an enemy"),
                B.Panel(B.bars([(k,'','','#5AC8FA') for k in (1,2,3,4,5,6,7,8)],2.6,0.6,0.08), r"always the steepest stairs"),
                B.Panel(pix.graph({'a':(-2,-1.2),'b':(-0.7,-1.2),'c':(-0.7,0),'d':(-2,0),'e':(-2,1.2),'f':(-0.7,1.2),'g':(0.7,1.2),'h':(0.7,0),'i':(0.7,-1.2),'j':(2,-1.2)},['ab','bc','cd','de','ef','fg','gh','hi','ij'],hot=('ab','bc','cd','de','ef','fg','gh','hi','ij')), r"through every room"),
                B.Panel(B.row(B.pic('door',2.6), B.arrow(), picture('trophy').scale_to_fit_height(2.2), buff=0.7), r"one door led straight up"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(4, r"Exponential in theory, \ fast in practice", r"Can the walk take forever?", lit=(1972, 2001), extra=((1972, r"Klee--Minty"), (2001, r"smoothed analysis")), part=PART, said="Chapter four. Exponential in theory, fast in practice.")

    def cube(self):
        self.wrong_idea(r"An exponential worst case \\ means a slow algorithm",
                        r"Worst cases can be vanishingly rare: \\ simplex is fast in practice",
                        narration="Simplex has an exponential worst case. Surely that makes it slow?",
                        right_narration="In practice it's fast. Its worst cases are fragile, and smoothed analysis explains "
                                        "why: a little noise destroys them.")
        self.clear_scene()
        k = load("kleeminty")
        V = [tuple(v) for v in k["cube_vertices"]]
        F = k["cube_faces"]
        path = k["cube_path"]
        mx = np.max(np.array(V), axis=0)
        Vn = [tuple(np.array(v) / mx * np.array([2.4, 2.4, 2.4])) for v in V]
        pn = [tuple(np.array(p) / mx * np.array([2.4, 2.4, 2.4])) for p in path]
        head = label(r"The Klee--Minty cube", font_size=34).to_edge(UP, buff=0.3)
        view = View3(origin=LEFT * 2.6 + DOWN * 1.0, scale=1.3, th=-0.7, ph=0.35, center=(1.2, 1.2, 1.2))
        poly = always_redraw(lambda: view.polytope(Vn, F, color=DATA, opacity=0.16))
        here = ValueTracker(0.0)

        def trail():
            t = here.get_value()
            g = VGroup()
            for i in range(min(int(t), len(pn) - 1)):
                g.add(Line(view.p(pn[i]), view.p(pn[i + 1]), color=HEAD, stroke_width=4))
            k_ = min(int(t), len(pn) - 2)
            f = t - k_
            a, b = np.array(pn[k_]), np.array(pn[k_ + 1])
            g.add(Dot(view.p(*(a + (b - a) * min(f, 1.0))), radius=0.1, color=HEAD))
            return g
        tr = always_redraw(trail)
        side = VGroup(
            label(r"Klee and Minty (1972): \ a cube, \ squashed", font_size=22, color=WHITE),
            flush('fixed power variant: \\\\ $0\\le x_j,\\quad x_j+\\sum_{i<j}2^{j-i+1}x_i\\le5^{j+1}$ \\\\ $\\max\\sum_j2^{n-1-j}x_j$; zero-based indices', font_size=22, color=LAM),
            flush(r"Dantzig's rule visits \textbf{every} vertex: \\ $2^n$ of them, \ always uphill", font_size=22,
                  color=NO),
            label(rf"here $n = 3$: \ {len(path) - 1} pivots, \ all 8 corners", font_size=22, color=HEAD),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.32).to_edge(RIGHT, buff=0.4)
        if side.width > 6.0:
            side.width = 6.0
            side.to_edge(RIGHT, buff=0.4)
        with self.voiceover(
            (
            
            "How long can the walk get? <bookmark mark='a'/> Victor Klee and George Minty built a cube that has "
            "been squashed in just the wrong way. Dantzig's rule gets lost in it. <bookmark mark='b'/> Ours is a "
            "close relative of theirs, with powers of two and powers of five. We've stretched the axes, so that "
            "you can see it. <bookmark mark='c'/> At every corner we checked with exact numbers that it's "
            "allowed, and that the profit really went up. And Dantzig's rule visits every single corner. "
            "<bookmark mark='d'/> In three dimensions that's seven steps, through all eight. Other rules, or "
            "other cubes, may do better."
        )
        ) as vo:
            self.play(FadeIn(head))
            self.add(poly, tr)
            vo.wait_until("a")
            self.play(FadeIn(side[0]), view.th.animate.set_value(-0.35), run_time=2.0)
            vo.wait_until("b")
            self.play(FadeIn(side[1]))
            vo.wait_until("c")
            self.play(FadeIn(side[2]))
            for i in range(1, len(pn)):
                self.play(here.animate.set_value(i - 0.001 if i == len(pn) - 1 else i), run_time=0.9)
            vo.wait_until("d")
            self.play(FadeIn(side[3]), view.th.animate.set_value(-0.9), run_time=2.0)
        poly.clear_updaters()
        tr.clear_updaters()
        self.wait(0.3)
        self.clear_scene()

    def counts(self):
        self.ask(r"The Klee--Minty cube in $n$ dimensions, Dantzig's rule. \\ Pivots?", [r"$n$", r"$n^2$", r"$2^n - 1$"], 2,
                 say="Klee and Minty's squashed cube in n dimensions. How many pivots does Dantzig's rule take?",
                 reveal="Two to the n minus one: every vertex of the cube.")
        k = load("kleeminty")
        head = label(r"Pivots on Klee--Minty cubes", font_size=34).to_edge(UP, buff=0.35)
        rows = [[str(r["n"]), words(r["dantzig"]), words(2 ** r["n"] - 1), words(r["bland"]), words(r["steepest"])]
                for r in k["rows"]]
        tab = grid_table([r"$n$", r"Dantzig", r"$2^n - 1$", r"Bland", r"greatest improvement"], rows,
                         widths=[0.9, 1.7, 1.7, 1.5, 3.2], row_h=0.37, font_size=20, mono_cols=(),
                         colors=[[WHITE, NO, GREY_A, LAM, YES]] * len(rows))
        tab.next_to(head, DOWN, buff=0.4).to_edge(LEFT, buff=0.6)
        side = VGroup(
            label(r"Dantzig: \ exactly $2^n - 1$, \ every time", font_size=22, color=NO),
            flush("Bland's observed counts on this variant; \\\\ separate variants give exponential lower bounds", font_size=22, color=LAM),
            flush(r"greatest improvement solves this cube in one pivot, \\ but Jeroslow (1973) built cubes that defeat it",
                  font_size=22, color=YES),
            flush(r"almost every rule proposed has its own bad cube; \\ Zadeh's rule fell in 2011 \ (Friedmann)",
                  font_size=22, color=HEAD),
            label(r"no pivot rule is known to be polynomial", font_size=22, color=GREY_A),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.34).to_edge(RIGHT, buff=0.4).shift(DOWN * 0.2)
        if side.width > 6.2:
            side.width = 6.2
            side.to_edge(RIGHT, buff=0.4)
        with self.voiceover(
            
            "We tried it on cubes of up to twelve dimensions. <bookmark mark='a'/> Dantzig's rule takes two to "
            "the n minus one steps, every time. At twelve, that's four thousand and ninety-five. <bookmark "
            "mark='b'/> Bland's rule does better here. But it has bad cubes of its own, as David Avis and Chvátal "
            "showed. <bookmark mark='c'/> Another rule tries every edge, and takes the one that gains most. It "
            "solves this cube in a single step. In 1973 Robert Jeroslow built cubes that defeat that one too. "
            "<bookmark mark='d'/> It went on like this for decades. Somebody had a new rule, and somebody else "
            "found its bad example. Zadeh's rule, the last famous one, fell in 2011. <bookmark mark='e'/> To this "
            "day, nobody knows a rule that is always fast."
        ) as vo:
            self.play(FadeIn(head), FadeIn(VGroup(*tab.cells[0])), FadeIn(tab.rule),
                      LaggedStart(*[FadeIn(VGroup(*r)) for r in tab.cells[1:]], lag_ratio=0.1))
            for mk, s_ in zip("abcde", side):
                vo.wait_until(mk)
                self.play(FadeIn(s_))
        self.wait(0.3)
        self.clear_scene()

    def smoothed(self):
        k = load("kleeminty")
        head = label('Finite experiments and a separate smoothed theorem', font_size=34).to_edge(UP, buff=0.35)
        r1 = [[rf"{p['sigma']:g}", f"{p['mean']:.0f}", str(p["max"]), str(p["unbounded_trials"])] for p in k["perturbed"]]
        t1 = grid_table([r"noise $\sigma$", r"optimal mean", r"worst", r"unbounded"], r1, widths=[1.4, 1.7, 1.2, 1.5], row_h=0.4,
                        font_size=20, mono_cols=(), colors=[[WHITE, NO, GREY_A, GREY_A]] * len(r1))
        c1 = label(rf"Klee--Minty, \ $n = {k['perturbed_n']}$, \ every entry of $A$ \\ multiplied by $1 + \sigma g$, \ "
                   r"$g$ Gaussian", font_size=18, color=GREY_A)
        g1 = VGroup(c1, t1).arrange(DOWN, buff=0.2)
        r2 = [[f"{p['n']} $\\times$ {p['m']}", f"{p['mean']:.1f}", str(p["max"])] for p in k["random"]]
        t2 = grid_table([r"random LP", r"mean pivots", r"worst"], r2, widths=[2.2, 2.0, 1.4], row_h=0.4,
                        font_size=20, mono_cols=(), colors=[[WHITE, YES, GREY_A]] * len(r2))
        c2 = label(r"random dense LPs, \ 20 of each size", font_size=18, color=GREY_A)
        g2 = VGroup(c2, t2).arrange(DOWN, buff=0.2)
        VGroup(g1, g2).arrange(RIGHT, buff=0.9, aligned_edge=UP).next_to(head, DOWN, buff=0.4)
        notes = VGroup(
            label('100 seeded positive dense LPs: \\ finite pivot observations',
                  font_size=22, color=YES),
            label('Spielman--Teng: \\ two-phase shadow vertex; \\\\ additive Gaussian normals and RHS; \\ expected polynomial in dimensions and $1/\\sigma$', font_size=22, color=LAM),
            label('our Dantzig experiment: \\ multiplicative matrix noise; \\\\ zeros stay zero; \\ not the theorem model', font_size=22,
                  color=HEAD),
            label(r"G\"odel Prize 2008; \ the idea now explains $k$-means, \ local search and more", font_size=21,
                  color=GREY_A),
        ).arrange(DOWN, buff=0.26).to_edge(DOWN, buff=0.4)
        with self.voiceover(
            (
            
            "So why is simplex so quick in real life? <bookmark mark='a'/> On a hundred random programs it takes "
            "only a few steps. A second program checked the answers. <bookmark mark='b'/> Daniel Spielman and "
            "Shang-Hua Teng gave a reason. Shake any problem a little, with random noise, and a version of "
            "simplex is fast on average. Their proof is about one particular version, and it isn't ours. "
            "<bookmark mark='c'/> We shook the cube as well. Every number that wasn't zero was nudged by a small "
            "random amount. The table shows how many steps it then took, and how often the problem had no limit "
            "any more. <bookmark mark='d'/> So the bad cubes are fragile, at least under this kind of shaking. "
            "That's what we saw, and it isn't a proof."
        )
        ) as vo:
            self.play(FadeIn(head), FadeIn(g2))
            vo.wait_until("a")
            self.play(FadeIn(notes[0]))
            vo.wait_until("b")
            self.play(FadeIn(notes[1]))
            vo.wait_until("c")
            self.play(FadeIn(g1), FadeIn(notes[2]))
            vo.wait_until("d")
            self.play(FadeIn(notes[3]))
        self.wait(0.3)
        self.clear_scene()
        self.checkpoint(
            [(r"What does the dual of an LP give you?", r"A bound, and at optimum a certificate"),
             (r"Why is simplex fast in practice?", r"Bad cases are fragile: smoothed analysis")],
            narration="Checkpoint. What does the dual of a linear program give you? And why is simplex fast in practice, "
                      "despite Klee and Minty?",
            answers_narration="A bound on the primal, which at the optimum certifies it. And its bad cases are fragile, which "
                              "smoothed analysis makes precise.")
