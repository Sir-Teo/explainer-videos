from __future__ import annotations

from explainer.industry import draw as D
from explainer.cs import *  # noqa: F403
from videos.cs.cs26.common import (CTRL, DATA, HEAD, LAM, NO, PART, YES, fit_right, load, mono, sci, words)

COLS = [DATA, HEAD, YES]


def graph60(h, r=2.6, center=ORIGIN, coloured=False):
    n = h["n"]
    pos = [center + r * np.array([np.cos(2 * PI * i / n), np.sin(2 * PI * i / n), 0]) for i in range(n)]
    edges = VGroup(*[Line(pos[u], pos[v], stroke_width=0.8, color=GREY_C, stroke_opacity=0.6)
                     for u, v in h["edge_list"]])
    dots_ = VGroup(*[Dot(pos[i], radius=0.07, color=COLS[h["colouring"][i]] if coloured else GREY_B)
                     for i in range(n)])
    return VGroup(edges, dots_)


class Hook(WatchScene):
    def construct(self):
        self.letter()
        self.colouring()
        self.title(PART)

    def letter(self):
        """Gödel's letter: a machine that tries every proof, how fast its work grows, and finding against checking."""
        when = label(r"Princeton, 20 March 1956", font_size=40).to_edge(UP, buff=0.4)
        a, b = VGroup(D.person(1.7, color=HEAD), D.person(1.7, color=DATA)).arrange(RIGHT, buff=7.0).move_to(UP * 0.5)
        na = label(r"Kurt G\"odel", font_size=36, color=HEAD).next_to(a, DOWN, buff=0.2)
        nb = label(r"John von Neumann", font_size=36, color=DATA).next_to(b, DOWN, buff=0.2)
        env = VGroup(Rectangle(width=1.5, height=0.95, stroke_color=GREY_D, stroke_width=2, fill_color="#F1E9D2", fill_opacity=1),
                     VMobject(stroke_color=GREY_D, stroke_width=3).set_points_as_corners([[-0.75, 0.475, 0], [0, -0.05, 0],
                                                                                          [0.75, 0.475, 0]]))
        env.move_to(a.get_center() + RIGHT * 1.6)
        # every candidate proof of length n, tried in turn
        tries = VGroup(*[Square(0.34, stroke_width=0, fill_color=GREY_D, fill_opacity=0.9) for _ in range(108)])
        tries.arrange_in_grid(6, 18, buff=0.12).move_to(UP * 0.65)
        hit = 95
        ax = Axes(x_range=[0, 10], y_range=[0, 10], x_length=8.6, y_length=4.7, tips=False,
                  axis_config={"stroke_color": GREY_B, "stroke_width": 2, "include_ticks": False}).move_to(UP * 0.55 + LEFT * 0.6)
        lx = label(r"length of the proof, $n$", font_size=30, color=GREY_A).next_to(ax, DOWN, buff=0.12)
        ly = label(r"steps", font_size=30, color=GREY_A).next_to(ax.get_corner(UL), RIGHT, buff=0.15)
        slow = ax.plot(lambda x: 0.055 * x * x, x_range=[0, 10], color=YES, stroke_width=6)
        fast = ax.plot(lambda x: 0.08 * 2 ** x - 0.08, x_range=[0, 6.97], color=NO, stroke_width=6)
        ls = label(r"like $n^2$", font_size=36, color=YES).next_to(slow.get_end(), RIGHT, buff=0.15)
        lf = label(r"like $2^n$", font_size=36, color=NO).next_to(fast.get_end(), RIGHT, buff=0.2)
        find = VGroup(D.magnifier(0.75),
                      label(r"finding a proof", font_size=40, color=HEAD)).arrange(DOWN, buff=0.3).move_to(LEFT * 3.4 + UP * 0.6)
        check = VGroup(VMobject(stroke_color=YES, stroke_width=16).set_points_as_corners([[-0.6, 0, 0], [-0.15, -0.5, 0], [0.75, 0.7, 0]]),
                       label(r"checking one", font_size=40, color=YES)).arrange(DOWN, buff=0.45).move_to(RIGHT * 3.4 + UP * 0.6)
        q = label(r"$\stackrel{?}{=}$", font_size=90, color=WHITE).move_to(UP * 0.8)
        with self.voiceover(
            "In March 1956 Kurt Gödel wrote a letter to John von Neumann. <bookmark mark='a'/> A machine can "
            "obviously decide, for any formula and any number n, whether the formula has a proof of length n: "
            "just try them all. The question, Gödel wrote, is how fast the number of steps grows for the best "
            "possible machine. <bookmark mark='b'/> If it grew only like n, or n squared, then the mental work of a "
            "mathematician on yes-or-no questions could be completely replaced by a machine. <bookmark mark='c'/> "
            "Von Neumann was dying of cancer and never answered. <bookmark mark='d'/> The letter was found decades "
            "later. It asks, fifteen years before anyone else, the question of this part: is finding a proof as "
            "easy as checking one?"
        ) as vo, self.wide():
            self.play(FadeIn(when), FadeIn(a), FadeIn(na), FadeIn(b), FadeIn(nb), FadeIn(env), run_time=0.8)
            self.play(env.animate(path_arc=-0.5).move_to(b.get_center() + LEFT * 1.7), run_time=1.6)
            vo.wait_until("a")
            self.play(FadeOut(VGroup(a, na, b, nb, env)), FadeIn(tries),
                      *self.phrase(label(r"try every proof of length $n$", font_size=44, color=DATA)))
            self.play(LaggedStart(*[t.animate.set_fill(NO, opacity=0.55) for t in tries[:hit]], lag_ratio=0.06, run_time=5.0))
            self.play(tries[hit].animate.set_fill(YES, opacity=1).scale(1.5), run_time=0.6)
            self.play(*self.phrase(label(r"how fast does the work grow?", font_size=44, color=HEAD)))
            vo.wait_until("b")
            self.play(FadeOut(tries), FadeIn(ax), FadeIn(lx), FadeIn(ly), Create(fast), FadeIn(lf), run_time=1.6)
            self.play(Create(slow), FadeIn(ls), *self.phrase(label(r"if slowly: a machine for proofs", font_size=44, color=YES)),
                      run_time=1.6)
            vo.wait_until("c")
            self.play(FadeOut(VGroup(ax, lx, ly, slow, fast, ls, lf)), FadeIn(env.move_to(UP * 0.7).scale(1.8)),
                      *self.phrase(label(r"never answered", font_size=44, color=GREY_A)))
            vo.wait_until("d")
            self.play(FadeOut(env), FadeOut(when), *self.phrase(label(r"P versus NP", font_size=60, color=WHITE)))
            self.play(FadeIn(find, shift=RIGHT * 0.2), FadeIn(check, shift=LEFT * 0.2), FadeIn(q))
        self.wait(0.3)
        self.clear_scene()

    def colouring(self):
        h = load("hook")
        head = label(r"Finding against checking", font_size=34).to_edge(UP, buff=0.3)
        g0 = graph60(h, center=LEFT * 3.6 + DOWN * 0.4)
        g1 = graph60(h, center=LEFT * 3.6 + DOWN * 0.4, coloured=True)
        notes = VGroup(
            flush(rf"{h['n']} vertices, \ {h['edges']} edges: \\ colour them with 3 colours, \\ no edge joining two "
                  r"of the same colour", font_size=22, color=WHITE),
            flush(rf"\textbf{{checking}} a colouring: \\ look at {h['edges']} edges: \ "
                  rf"{h['check_s'] * 1e6:.1f} $\mu$s", font_size=22, color=YES),
            flush(rf"enumeration scenario: $3^{{{h['n']}}}$ full checks \\ $\approx {sci(h['brute_years'])}$ years; \\ not a measured search or lower bound", font_size=22, color=NO),
            flush(rf"this planted instance: {h['find_s']*1000:.1f} ms; \\ polynomial time for every graph remains open", font_size=22, color=HEAD),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.4).to_edge(RIGHT, buff=0.6).shift(DOWN * 0.2)
        fit_right(notes)
        with self.voiceover(
            "Here's the question, as a puzzle. <bookmark mark='a'/> Sixty dots, joined by a hundred "
            "and twelve lines. Colour them with three colours, so that no line joins two dots of the "
            "same colour. We built this one so that we know it can be done. <bookmark mark='b'/> If "
            "someone hands you a colouring, checking is easy: look at every line once. We timed "
            "that. <bookmark mark='c'/> But finding one? Suppose you tried them all, three to the "
            "sixtieth, at that speed. That's how long it would take. Nobody would really search like "
            "that; you'd stop early and skip the hopeless ones. <bookmark mark='d'/> And a clever "
            "solver does find a colouring, quickly, for this puzzle. So is there a quick way for "
            "every puzzle of this kind? Nobody knows. One quick answer doesn't settle P versus NP."
        ) as vo:
            self.play(FadeIn(head), Create(g0[0]), FadeIn(g0[1]), run_time=2.0)
            self.play(FadeIn(notes[0]))
            vo.wait_until("b")
            self.play(FadeIn(notes[1]))
            vo.wait_until("c")
            self.play(FadeIn(notes[2]))
            vo.wait_until("d")
            self.play(Transform(g0[1], g1[1]), FadeIn(notes[3]))
        self.wait(0.3)
        self.clear_scene()

