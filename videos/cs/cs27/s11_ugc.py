from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs27.common import (BG, CTRL, DATA, HEAD, LAM, NO, PART, YES, fit_right, grid_table, load, mono,
                                   words)


class Ugc(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.games()
        self.propagation()
        self.consequences()

    def way_in(self):
        with self.voiceover(
            "Friends are scattered around the world, and they compare clocks. Mine is three hours ahead of yours. "
            "Hers is five behind mine. <bookmark mark='a'/> Set one clock, and you can set them all. <bookmark "
            "mark='b'/> Now suppose one message in a hundred is wrong. A single bad one throws off everybody "
            "after it. <bookmark mark='c'/> Can you still set the clocks so that nearly every message fits? "
            "Nobody knows how hard that is, and a great deal depends on it."
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(B.row(B.pic("clock",2.0),B.say_(r"+3","#4ADE80",90),B.pic("clock",2.0),B.say_(r"$-5$","#5AC8FA",90),B.pic("clock",2.0),buff=0.45), r"friends compare clocks"),
                B.Panel(picture("dominoes"), r"set one, and you have them all"),
                B.Panel(B.row(B.pic("clock",2.0),B.crossed(B.say_(r"+3","#FF7A7A",90)),B.pic("clock",2.0),B.say_(r"?","#FFD166",110),B.pic("clock",2.0),buff=0.45), r"one message is wrong"),
                B.Panel(B.row(B.pic("clock",2.2),B.say_(r"99\%?","#FFD166",120),buff=0.8), r"can nearly all of them fit?"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(10, r"The Unique Games Conjecture", r"One conjecture that would close many gaps", lit=(2002, 2018), extra=((2002, r"Khot"), (2018, r"the 2-to-2 theorem")), part=PART, said="Chapter ten. The Unique Games Conjecture.")

    def games(self):
        self.ask(r"A unique game that can be fully satisfied. \\ Finding the labelling is...", [r"NP-hard",
                 r"easy: guess one label and propagate"], 1,
                 say="A unique game where every constraint can be satisfied. Is it hard to find the labels?",
                 reveal="It's easy: fix one label and propagate. The conjecture is about games that are only almost satisfiable.")
        head = label(r"Unique games", font_size=34).to_edge(UP, buff=0.3)
        P = {0: (-5.4, 1.2), 1: (-3.6, 1.8), 2: (-2.2, 0.6), 3: (-4.4, -0.4), 4: (-2.8, -1.3)}
        E = [(0, 1, "+1"), (1, 2, "+2"), (0, 3, "+3"), (3, 4, "+1"), (2, 4, "+4"), (1, 3, "+0")]
        nodes = VGroup(*[VGroup(Circle(radius=0.28, color=DATA, stroke_width=2.5).set_fill(BG, 1).move_to([*P[k], 0]),
                                mono(f"x{k}", 16, WHITE).move_to([*P[k], 0])) for k in P])
        edges = VGroup()
        for a, b, t in E:
            ln = Line([*P[a], 0], [*P[b], 0], buff=0.3, color=GREY_B, stroke_width=2)
            edges.add(VGroup(ln, mono(t, 15, HEAD).move_to(ln.get_center() + UP * 0.18)))
        gl = label(r"labels in $\{0, \ldots, k-1\}$; \ each edge: \ $x_b = x_a + c \pmod k$", font_size=18,
                   color=GREY_A).next_to(VGroup(nodes, edges), DOWN, buff=0.3)
        lines = VGroup(
            flush(r"each constraint is a \textbf{permutation}: \\ a label on one end fixes the other", font_size=21,
                  color=WHITE),
            flush(r"if all constraints can be met, \\ propagation finds a solution: \ easy", font_size=21, color=YES),
            flush(r"\textbf{UGC} \ (Khot, 2002): \ for every $\varepsilon$, \ for large $k$, \\ telling ``$1 - "
                  r"\varepsilon$ satisfiable'' from ``$\varepsilon$ satisfiable'' \\ is NP-hard", font_size=21,
                  color=HEAD),
            flush(r"almost-satisfiable is where propagation breaks: \\ one bad edge sends labels astray", font_size=21,
                  color=NO),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.32).next_to(nodes, RIGHT, buff=1.4).align_to(nodes, UP)
        fit_right(lines)
        with self.voiceover(
            
            "The puzzle of the clocks is called a unique game. <bookmark mark='a'/> Each point gets a label, and "
            "each line says exactly how its two ends are related. So one label fixes the next. <bookmark "
            "mark='b'/> If every rule can be met, it's easy. Choose one label, follow the lines, and check the "
            "rest. If it fails, try another first label. <bookmark mark='c'/> In 2002 Subhash Khot made a bold "
            "guess. Suppose either nearly all the rules can be met, or hardly any. With enough labels, telling "
            "which is NP-hard. <bookmark mark='d'/> Everything depends on that nearly. If all of them can be met, "
            "it's easy."
        ) as vo:
            self.play(FadeIn(head), Create(edges), FadeIn(nodes), FadeIn(gl))
            for mk, ln in zip("abcd", lines):
                vo.wait_until(mk)
                self.play(FadeIn(ln, shift=UP * 0.1))
        self.wait(0.3)
        self.clear_scene()

    def propagation(self):
        u = load("unique")
        head = label(r"Propagation, \ measured", font_size=34).to_edge(UP, buff=0.3)
        rows = [[f"{r['eps'] * 100:g}\\%", f"{r['planted'] * 100:.0f}\\%", f"{r['propagate'] * 100:.1f}\\%",
                 f"{r['random'] * 100:.1f}\\%"] for r in u["rows"]]
        tab = grid_table([r"edges corrupted, \ $\varepsilon$", r"hidden labelling", r"propagation",
                          r"random labels"], rows, widths=[3.4, 3.0, 2.6, 2.6], row_h=0.42, font_size=20,
                         mono_cols=(), colors=[[WHITE, HEAD, YES, GREY_A]] * len(rows))
        tab.next_to(head, DOWN, buff=0.4).set_x(0)
        tl = label(rf"{words(u['n'])} vertices, \ {words(u['m'])} random edges, \ $k = {u['k']}$; \ propagation "
                   r"from the best of 10 roots", font_size=18, color=GREY_A).next_to(tab, DOWN, buff=0.12)
        r5 = next(r for r in u["rows"] if r["eps"] == 0.05)
        r20 = next(r for r in u["rows"] if r["eps"] == 0.2)
        lines = VGroup(
            label(r"no corruption: \ propagation satisfies everything, \ as promised", font_size=21, color=YES),
            label(rf"5\% corrupted: \ the hidden labels still satisfy 95\%; \ propagation gets "
                  rf"{r5['propagate'] * 100:.0f}\%: \ a bad tree edge ruins its whole subtree", font_size=21,
                  color=NO),
            label(rf"20\%: \ {r20['propagate'] * 100:.0f}\% against 80\%; \ random labels get $1/k$", font_size=21,
                  color=NO),
            label(r"semidefinite programming does better: \ $1 - O(\sqrt{\varepsilon \log k})$ \ (Charikar, \ "
                  r"Makarychev, \ Makarychev, 2006)", font_size=21, color=HEAD),
            label(r"UGC says that is essentially the best any efficient algorithm can do", font_size=21, color=LAM),
        ).arrange(DOWN, buff=0.2).next_to(tl, DOWN, buff=0.35)
        with self.voiceover(
            
            "Here we hid a correct set of labels, and then spoiled some of the lines. <bookmark mark='a'/> We "
            "follow the lines from ten starting points, and keep the best result. <bookmark mark='b'/> With "
            "nothing spoiled, every rule is met. <bookmark mark='c'/> Then a few bad lines, and a mistake near "
            "the start spreads to everything after it. The hidden labels still do well, so a good answer does "
            "exist. <bookmark mark='d'/> This is what random labels score. <bookmark mark='e'/> Better methods "
            "are known, and the guess says that none of them can be good enough in the worst case."
        ) as vo:
            self.play(FadeIn(head), FadeIn(VGroup(*tab.cells[0])), FadeIn(tab.rule), FadeIn(tl))
            self.play(LaggedStart(*[FadeIn(VGroup(*r)) for r in tab.cells[1:]], lag_ratio=0.3), run_time=2.5)
            for mk, ln in zip("abcde", lines):
                vo.wait_until(mk)
                self.play(FadeIn(ln, shift=UP * 0.1))
        self.wait(0.3)
        self.clear_scene()

    def consequences(self):
        with self.voiceover(
            
            "Why does one guess about labels matter so much? If it's true, a lot falls into place. <bookmark "
            "mark='a'/> To guard every corridor, the simple method uses at most twice as many guards as needed. "
            "Nobody could do better by any fixed amount. <bookmark mark='b'/> To split a network so that most "
            "lines are cut, the Goemans–Williamson method would be the best possible. <bookmark mark='c'/> Prasad "
            "Raghavendra showed that one single recipe would be best for a huge family of such problems. "
            "<bookmark mark='d'/> The games are easier than we feared, since there's a method that beats brute "
            "force. But that doesn't refute the guess. <bookmark mark='e'/> In 2018 a close cousin was proved. "
            "<bookmark mark='f'/> It deals with games where about half the rules can be met, and the guess needs "
            "nearly all. <bookmark mark='g'/> So it's still open."
        ) as vo:
            B.storyboard(self, vo, "abcdefg", [
                B.Panel(B.row(pix.box(r"if it is true ...", LAM, 80), buff=0), r"consequences of the Unique Games Conjecture", HEAD),
                B.Panel(B.row(pix.graph({k: (1.5 * (k % 3), 1.4 * (k // 3)) for k in range(6)}, [(0, 1), (1, 2), (3, 4), (4, 5), (1, 4), (0, 3)], names={k: "" for k in range(6)}, lit=(1, 4, 3), hue=YES, r=0.3), label(r"$2$", font_size=200, color=YES), buff=1.5), r"vertex cover: no better than twice the best", YES),
                B.Panel(B.row(B.donut(0.878, YES, r=1.5, says=r"0.878"), label(r"Goemans--Williamson", font_size=60, color=GREY_A), buff=1.0), r"MAX-CUT: already as good as it gets", YES),
                B.Panel(B.row(pix.box(r"any fixed MAX-CSP", DATA, 54), B.arrow(), pix.box(r"one SDP, rounded", HEAD, 54), buff=0.6), r"Raghavendra: one method is best for all of them", HEAD),
                B.Panel(B.row(pix.math(r"2^{n^{\delta}}", NO, 180), label(r"slower than polynomial, faster than $2^n$", font_size=50, color=GREY_A), buff=0.7), r"easier than expected, but not refuted", NO),
                B.Panel(B.row(pix.math(r"2 \to 2", DATA, 170), pix.tick(1.2), buff=0.8), r"a cousin was proved in 2018", DATA),
                B.Panel(B.row(B.named(pix.math(r"\approx \tfrac12", DATA, 130), r"proved", GREY_A, 50), label(r"$\neq$", font_size=130, color=NO), B.named(pix.math(r"\approx 1", LAM, 130), r"conjectured", GREY_A, 50), buff=1.1), r"satisfiable share: a different promise", GREY_A),
                B.Panel(B.row(label("?", font_size=300, color=LAM), buff=0), r"the conjecture is still open", LAM),
            ])
        self.clear_scene()
