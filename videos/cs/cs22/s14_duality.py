from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as SB
from explainer.cs import pics as pix

from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs22.common import (CTRL, DATA, HEAD, LAM, NO, PART, YES, fit, load, mono, words)

COL5 = [DATA, YES, LAM, HEAD, CTRL]


class Duality(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.dual()
        self.arrangements()
        self.ham()

    def way_in(self):
        with self.voiceover(
            "You've made a very untidy sandwich. The ham is to one side, and the cheese hangs over the edge. "
            "<bookmark mark='a'/> Two people want to share it. Can one straight cut halve the bread, the ham and "
            "the cheese, all at once? <bookmark mark='b'/> It always can, however badly you made it. <bookmark "
            "mark='c'/> To find such cuts, geometry steps through a kind of mirror, where every dot turns into a "
            "line."
        ) as vo:
            SB.storyboard(self, vo, "abc", [
                SB.Panel(picture("burger > ?"), r"a very untidy sandwich"),
                SB.Panel(picture("p1 + snip + p1"), r"half of everything, in one cut?"),
                SB.Panel(picture("snip > burger > seal"), r"always possible"),
                SB.Panel(SB.row(Dot(radius=0.28, color='#FFD166'), SB.arrow(), Line([-1.8,-1.0,0],[1.8,1.0,0], color='#FFD166', stroke_width=8), buff=0.9), r"in the mirror, dots become lines"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(13, r"Duality and the ham sandwich", r"Can points become lines?", lit=(1942, 1994), extra=((1942, r"Stone--Tukey"), (1994, r"Lo, \ Matou\v{s}ek and Steiger")), part=PART, said="Chapter thirteen. Duality and the ham sandwich.")

    def dual(self):
        d = load("duality")
        P = [tuple(p) for p in d["dual_pts"]]
        head = label(r"Points become lines, \ lines become points", font_size=32).to_edge(UP, buff=0.3)
        L0, R0 = np.array([-3.6, -0.6, 0]), np.array([3.6, -0.6, 0])
        sc = 0.75

        def pl(p, o):
            return o + np.array([p[0] * sc, p[1] * sc, 0])
        axL = VGroup(Line(pl((-4, 0), L0), pl((4, 0), L0), color=GREY_D, stroke_width=1),
                     Line(pl((0, -3.2), L0), pl((0, 3.2), L0), color=GREY_D, stroke_width=1))
        axR = VGroup(Line(pl((-4, 0), R0), pl((4, 0), R0), color=GREY_D, stroke_width=1),
                     Line(pl((0, -3.2), R0), pl((0, 3.2), R0), color=GREY_D, stroke_width=1))
        pts = VGroup(*[Dot(pl(p, L0), radius=0.09, color=c) for p, c in zip(P, COL5)])

        def dual_line(p, color, width=2.4):
            a, b = p
            out = []
            for x in np.linspace(-4, 4, 161):
                y = a * x - b
                if abs(y) <= 3.2:
                    out.append(pl((x, y), R0))
            return Line(out[0], out[-1], color=color, stroke_width=width)
        lines = VGroup(*[dual_line(p, c) for p, c in zip(P, COL5)])
        ttl = VGroup(label(r"primal: \ points", font_size=22, color=GREY_A).next_to(axL, UP, buff=0.15),
                     label(r"dual: \ lines", font_size=22, color=GREY_A).next_to(axR, UP, buff=0.15))
        rule = MathTex(r"(a, b) \;\longleftrightarrow\; y = a x - b", font_size=32, color=WHITE).to_edge(DOWN, buff=0.9)
        # the line through points 0 and 3, and the intersection of their duals
        p0, p3 = P[0], P[3]
        m = (p3[1] - p0[1]) / (p3[0] - p0[0])
        c = p0[1] - m * p0[0]
        thr = Line(pl((-4, m * -4 + c), L0), pl((4, m * 4 + c), L0), color=WHITE, stroke_width=1.8)
        meet = Dot(pl((m, -c), R0), radius=0.1, color=WHITE)
        facts = VGroup(
            label(r"the line through two points $\leftrightarrow$ the point where their dual lines cross", font_size=21,
                  color=WHITE),
            label('point above line $\\leftrightarrow$ dual line below point; \\ incidence is preserved', font_size=21, color=YES),
        ).arrange(DOWN, buff=0.15).to_edge(DOWN, buff=0.2)
        with self.voiceover(
            
            "Here's the mirror. A point has two numbers, and so does a line: how steep it is, and where it "
            "starts. So turn one into the other. The point a, b becomes the line y equals a x minus b. <bookmark "
            "mark='a'/> Each dot on the left becomes the line of the same colour on the right. And a line on the "
            "left becomes a dot. <bookmark mark='b'/> If two dots lie on a line, then on the other side two lines "
            "meet in a point. Nothing is lost. <bookmark mark='c'/> Only up and down change places. A dot above a "
            "line becomes a line below the dot."
        ) as vo:
            self.play(FadeIn(head), FadeIn(axL), FadeIn(axR), FadeIn(ttl), FadeIn(pts))
            vo.wait_until("a")
            self.play(FadeIn(rule), LaggedStart(*[Create(x) for x in lines], lag_ratio=0.25), run_time=2.5)
            vo.wait_until("b")
            self.play(FadeOut(rule), Create(thr), FadeIn(facts[0]), Indicate(pts[0]), Indicate(pts[3]))
            self.play(FadeIn(meet, scale=1.8), Indicate(lines[0]), Indicate(lines[3]))
            vo.wait_until("c")
            self.play(FadeIn(facts[1]))
        self.wait(0.3)
        self.clear_scene()

    def arrangements(self):
        def lines_(n, new=False):
            ab = [(0.5, 0.5), (-0.65, 0.2), (0.12, -0.3), (-1.6, 1.3), (1.3, -0.4)][:n]
            g = VGroup()
            for k, (a, b) in enumerate(ab):
                pts = [(x, a * x + b) for x in np.linspace(-3, 3, 121) if abs(a * x + b) < 1.75]
                g.add(Line([*pts[0], 0], [*pts[-1], 0], stroke_width=9 if new and k == n - 1 else 5, color=HEAD if new and k == n - 1 else DATA))
            return g
        
        
        def three():
            return VGroup(DashedLine([-1.7, -1, 0], [1.7, 1, 0], color=GREY_B, stroke_width=4), *[Dot([1.7 * t, t, 0], radius=0.16, color=YES) for t in (-0.75, 0.05, 0.7)])
        
        
        def meet():
            return VGroup(*[Line([-1.5 * np.cos(t), -1.5 * np.sin(t), 0], [1.5 * np.cos(t), 1.5 * np.sin(t), 0], stroke_width=6, color=YES) for t in (0.3, 1.2, 2.4)], Dot(radius=0.16, color=HEAD))
        with self.voiceover(
            
            "Draw n lines across a page. They cut it into pieces. <bookmark mark='a'/> If no two are parallel, "
            "and no three meet in a point, there are n choose two, plus n, plus one. <bookmark mark='b'/> A new "
            "line passes only pieces that have about n sides in all. So you can build the whole picture in about "
            "n squared steps. <bookmark mark='c'/> And now the mirror pays off. Do three of your dots lie on one "
            "line? On the other side, that's three lines meeting in one point, and you'd see it. <bookmark "
            "mark='d'/> Can you do better than n squared? For this question nobody knows a really faster way, and "
            "there's some evidence that there isn't one. <bookmark mark='e'/> Fences and overlapping cuts also "
            "turn into each other in this mirror, as long as you keep track of up and down."
        ) as vo:
            SB.storyboard(self, vo, "abcde", [
                SB.Panel(lines_(4), r"lines that cut up the plane", HEAD),
                SB.Panel(SB.row(lines_(4), pix.math(r"\tbinom{4}{2} + 4 + 1 = 11", YES, 96), buff=0.8), r"count the pieces", WHITE),
                SB.Panel(lines_(5, new=True), r"a new line meets few edges: $O(n)$", LAM),
                SB.Panel(SB.row(three(), SB.arrow(), meet(), buff=0.8), r"three points in line: three lines that meet", YES),
                SB.Panel(SB.row(pix.box(r"3SUM", NO, 66), SB.arrow(), pix.math(r"n^{2}\,?", HEAD, 160), buff=0.8), r"beating $n^2$ would surprise us; no proof", NO),
                SB.Panel(SB.row(pix.box(r"hull", DATA, 60), pix.box(r"half-planes", LAM, 60), pix.box(r"envelope", YES, 60), buff=0.7), r"one duality, three views", HEAD),
            ])
        self.clear_scene()

    def ham(self):
        self.ask(r"Any red points and blue points in the plane. \\ Is there one line that halves both?", [r"not always",
                 r"always"], 1,
                 say="Any set of red points and any set of blue points. Is there always one line that cuts both in half?",
                 reveal="Always: the ham sandwich theorem.")
        d = load("duality")
        red = [tuple(p) for p in d["red"]]
        blue = [tuple(p) for p in d["blue"]]
        f, s = fit(red + blue, center=LEFT * 2.5 + DOWN * 0.4, w=7.4, h=5.2)
        head = label(r"The ham-sandwich cut", font_size=34).to_edge(UP, buff=0.3)
        R = VGroup(*[Dot(f(p), radius=0.09, color=NO) for p in red])
        B = VGroup(*[Dot(f(p), radius=0.09, color=DATA) for p in blue])
        p, q = d["p"], d["q"]
        dx, dy = q[0] - p[0], q[1] - p[1]
        a = (p[0] - 0.3 * dx, p[1] - 0.3 * dy)
        b = (q[0] + 0.3 * dx, q[1] + 0.3 * dy)
        cut = Line(f(a), f(b), color=HEAD, stroke_width=3)
        side = VGroup(
            flush(r"two sets in the plane: \\ one line halves both at once", font_size=22, color=WHITE),
            flush(r"Stone and Tukey (1942): \ in $d$ dimensions, \\ one hyperplane halves any $d$ sets", font_size=22,
                  color=HEAD),
            flush(rf"here {len(red)} red and {len(blue)} blue: \ 4 of each \\ on either side, \ one of each on the line",
                  font_size=22, color=YES),
            flush(r"found by trying lines through a red and a blue \\ point; \ Lo, \ Matou\v{s}ek and Steiger (1994): "
                  r"\\ $O(n)$, \ by duality and prune-and-search", font_size=21, color=LAM),
            flush(r"used to split work evenly: \ partition trees, \\ fair division, \ balanced geometric "
                  r"divide-and-conquer", font_size=21, color=GREY_A),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.3).to_edge(RIGHT, buff=0.4)
        if side.width > 5.6:
            side.width = 5.6
            side.to_edge(RIGHT, buff=0.4)
        with self.voiceover(
            
            "Now for the sandwich. <bookmark mark='a'/> Here are some red dots, and some blue ones. Is there one "
            "straight line that halves both? <bookmark mark='b'/> Always. In 1942 Arthur Stone and John Tukey "
            "proved it for any number of dimensions. In three, you can halve three things at once: bread, ham and "
            "cheese. <bookmark mark='c'/> Here are nine red and nine blue. The line has four of each on either "
            "side, and passes through one of each. <bookmark mark='d'/> We found it by trying lines through a red "
            "dot and a blue one. Lo, Matoušek and Steiger do it far faster, by going through the mirror. "
            "<bookmark mark='e'/> And it's useful. A cut like this splits a problem into two equal halves."
        ) as vo:
            self.play(FadeIn(head), FadeIn(R), FadeIn(B))
            vo.wait_until("a")
            self.play(FadeIn(side[0]))
            vo.wait_until("b")
            self.play(FadeIn(side[1]))
            vo.wait_until("c")
            self.play(Create(cut), FadeIn(side[2]))
            vo.wait_until("d")
            self.play(FadeIn(side[3]))
            vo.wait_until("e")
            self.play(FadeIn(side[4]))
        self.wait(0.3)
        self.clear_scene()
