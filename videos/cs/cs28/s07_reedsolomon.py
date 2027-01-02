from __future__ import annotations

from explainer.ai.viz import grow_type
from explainer import storyboard as B
from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs28.common import (BG, CTRL, DATA, HEAD, LAM, NO, PART, YES, fit_right, grid_table, load)


class ReedSolomon(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.idea()
        self.decode()
        self.erasures()
        self.uses()

    def way_in(self):
        with self.voiceover(
            "Somebody draws a straight line and reads you five points on it. Four of them lie in a row, and the "
            "fifth is somewhere else. <bookmark mark='a'/> You know at once which one went wrong, and where it "
            "should have been. <bookmark mark='b'/> Two points are enough to fix a line. The other three were "
            "insurance. <bookmark mark='c'/> So what if a message were a curve?"
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(B.VGroup(*[B.Circle(radius=0.2,stroke_width=0).set_fill("#FF7A7A" if k==2 else "#5AC8FA",1).move_to([1.6*k,0.55*k+(1.5 if k==2 else 0),0]) for k in range(5)]), r"one of these is wrong"),
                B.Panel(B.VGroup(B.Line([-0.8,-0.28,0],[7.2,2.48,0],color="#4ADE80",stroke_width=6),*[B.Circle(radius=0.2,stroke_width=0).set_fill("#5AC8FA",1).move_to([1.6*k,0.55*k,0]) for k in range(5)]), r"the line puts it back"),
                B.Panel(picture("umbrella"), r"three spare points"),
                B.Panel(B.row(B.pic("envelope",2.2),B.arrow(),B.plot((lambda x: 0.15+2.9*(x-0.5)**2,"#FFD166"),w=4.5,h=2.6),buff=0.6), r"a message as a curve?"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(6, r"Reed--Solomon codes", r"How do polynomials survive damage?", lit=(1960, 1969), extra=((1960, r"Reed and Solomon"), (1968, r"Berlekamp"), (1969, r"Massey")), part=PART, said="Chapter six. Reed-Solomon codes.")

    def axes(self):
        ax = Axes(x_range=[0, 10, 1], y_range=[0, 240, 50], x_length=6.2, y_length=4.4,
                  axis_config={"color": GREY_D, "include_numbers": False}).to_edge(LEFT, buff=0.9).shift(DOWN * 0.4)
        xt = VGroup(*[label(str(x), font_size=15, color=GREY_A).next_to(ax.c2p(x, 0), DOWN, buff=0.08)
                      for x in range(1, 10)])
        yt = VGroup(*[label(str(y), font_size=15, color=GREY_A).next_to(ax.c2p(0, y), LEFT, buff=0.08)
                      for y in (50, 100, 150, 200)])
        grow_type(list(xt), list(yt), None, None, 6.2, 15, 17)
        return ax, VGroup(xt, yt)

    def idea(self):
        self.ask(r"Two different parabolas. \\ In how many points can they agree?", [r"at most $2$", r"at most $3$",
                 r"any number"], 0,
                 say="Two different parabolas. In how many points can they agree?",
                 reveal="At most two: their difference has degree two and at most two roots. That's the whole code.")
        r = load("rs")
        head = label(r"A message is a polynomial; \ a codeword is its values", font_size=32).to_edge(UP, buff=0.3)
        ax, ticks = self.axes()
        a0, a1, a2 = r["msg"]
        graph = ax.plot(lambda x: a0 + a1 * x + a2 * x * x, x_range=[0.5, 9.6], color=DATA, stroke_width=3)
        pts = VGroup(*[Dot(ax.c2p(x, y), radius=0.08, color=HEAD) for x, y in zip(r["xs"], r["y"])])
        vals = VGroup(*[label(str(y), font_size=14, color=HEAD).next_to(p, UL, buff=0.05) for y, p in zip(r["y"], pts)])
        lines = VGroup(
            label(rf"message \ ({a0}, {a1}, {a2}) \ $\to$ \ $f(x) = {a2}x^2 + {a1}x + {a0}$", font_size=22, color=WHITE),
            label(rf"codeword: \ $f(1), \ldots, f(9)$ \ = \ {', '.join(map(str, r['y']))}", font_size=20, color=HEAD),
            label(r"$k$ = 3 numbers in, \ $n$ = 9 out", font_size=22, color=GREY_A),
            flush(r"two different quadratics agree on at most 2 points, \\ so two codewords differ in at least 7 of "
                  r"the 9", font_size=22, color=YES),
            flush(r"in general: \ $d = n - k + 1$, \ the Singleton bound met with equality: \\ Reed--Solomon codes are "
                  r"\textbf{MDS}", font_size=22, color=DATA),
            flush(rf"(the arithmetic is modulo the prime {r['p']}, \\ larger than every value here, \\ so the "
                  r"picture is honest)", font_size=18, color=GREY_A),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.3).next_to(ax, RIGHT, buff=0.6).align_to(ax, UP)
        fit_right(lines)
        with self.voiceover(
            
            "In 1960 Irving Reed and Gustave Solomon turned this into a code. <bookmark mark='a'/> The message is "
            "three numbers. They tell you the shape of a curve. <bookmark mark='b'/> What you send is the height "
            "of that curve at nine places. <bookmark mark='c'/> So three numbers go in, and nine come out. "
            "<bookmark mark='d'/> Two different curves of this kind can cross at most twice. So two different "
            "messages disagree in at least seven of the nine places. <bookmark mark='e'/> No code that sends nine "
            "numbers for three can do better. <bookmark mark='f'/> Really the sums are done on a clock with a "
            "thousand and nine hours. Nothing here gets that big, so you can picture an ordinary parabola."
        ) as vo:
            self.play(FadeIn(head), Create(ax), FadeIn(ticks))
            vo.wait_until("a")
            self.play(Create(graph), FadeIn(lines[0]))
            vo.wait_until("b")
            self.play(LaggedStart(*[FadeIn(p, scale=1.5) for p in pts], lag_ratio=0.1), FadeIn(vals),
                      FadeIn(lines[1]))
            for mk, ln in zip("cdef", lines[2:]):
                vo.wait_until(mk)
                self.play(FadeIn(ln, shift=UP * 0.1))
        self.wait(0.3)
        self.clear_scene()

    def decode(self):
        r = load("rs")
        head = label(r"Pulling the damaged points back", font_size=34).to_edge(UP, buff=0.3)
        ax, ticks = self.axes()
        a0, a1, a2 = r["decoded"]
        graph = ax.plot(lambda x: a0 + a1 * x + a2 * x * x, x_range=[0.5, 9.6], color=YES, stroke_width=3)
        good = VGroup()
        bad = VGroup()
        fixed = VGroup()
        for x, y, yb in zip(r["xs"], r["y"], r["y_bad"]):
            if x in r["bad"]:
                bad.add(Dot(ax.c2p(x, yb), radius=0.09, color=NO))
                fixed.add(Dot(ax.c2p(x, y), radius=0.09, color=YES))
            else:
                good.add(Dot(ax.c2p(x, yb), radius=0.08, color=HEAD))
        lines = VGroup(
            flush(rf"three values corrupted, \ at $x$ = {', '.join(map(str, r['bad']))}: \\ the receiver does not "
                  r"know which", font_size=20, color=NO),
            flush(r"\textbf{Berlekamp--Welch}: \ an unknown error locator $E$, \\ zero at the bad points; \ "
                  r"$y_i E(x_i) = Q(x_i)$ \\ at all nine: \ a linear system", font_size=20, color=WHITE),
            flush(rf"solved: \ $Q/E$ = ({a0}, {a1}, {a2}); \\ the roots of $E$: \ $x$ = "
                  rf"{', '.join(map(str, r['found']))}", font_size=20, color=YES),
            label(r"up to $\lfloor (n-k)/2 \rfloor$ = 3 errors", font_size=20, color=HEAD),
            flush(rf"\textbf{{erasures}}: \ lose any 6; \ the other 3 \\ fix $f$ by Lagrange \ $\to$ "
                  rf"({', '.join(map(str, r['lagrange']))})", font_size=20, color=DATA),
            flush(r"in practice: \ Berlekamp--Massey \ (1968--69), \\ then Chien's search and Forney's formula",
                  font_size=20, color=GREY_A),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.24).next_to(ax, RIGHT, buff=0.6).align_to(ax, UP)
        fit_right(lines)
        head2 = VGroup(ax, ticks, good, bad)
        with self.voiceover(
            
            "Now damage it. <bookmark mark='a'/> Three of the nine heights are wrong, and nobody says which. "
            "<bookmark mark='b'/> Elwyn Berlekamp and Lloyd Welch had a lovely idea. Invent a second curve, E, "
            "that's zero exactly at the bad places. Multiply everything by it, and the bad points can't do any "
            "harm. What's left is a set of ordinary linear equations. <bookmark mark='c'/> Solve them, and out "
            "come the message, five, three, two, and the three bad places too. The red points jump back onto the "
            "curve. <bookmark mark='d'/> With nine values you can repair three errors. <bookmark mark='e'/> If "
            "you know which values are missing, you can lose six, because three points fix the curve. <bookmark "
            "mark='f'/> Real decoders do the same job with faster methods, and ours does too."
        ) as vo:
            self.play(FadeIn(head), FadeIn(head2))
            vo.wait_until("a")
            self.play(Indicate(bad, color=NO), FadeIn(lines[0]))
            vo.wait_until("b")
            self.play(FadeIn(lines[1]))
            vo.wait_until("c")
            self.play(Create(graph), FadeIn(lines[2]))
            self.play(*[Transform(b_, f_) for b_, f_ in zip(bad, fixed)])
            for mk, ln in zip("def", lines[3:]):
                vo.wait_until(mk)
                self.play(FadeIn(ln, shift=UP * 0.1))
        self.wait(0.3)
        self.clear_scene()

    def erasures(self):
        r = load("rs")
        head = label(r"Erasures: \ three survivors are enough", font_size=34).to_edge(UP, buff=0.3)
        ax, ticks = self.axes()
        a0, a1, a2 = r["msg"]
        pts = VGroup(*[Dot(ax.c2p(x, y), radius=0.08, color=HEAD) for x, y in zip(r["xs"], r["y"])])
        keep = [i for i, x in enumerate(r["xs"]) if x not in r["erased"]]
        gone = [i for i in range(len(r["xs"])) if i not in keep]
        crosses = VGroup(*[Cross(pts[i], stroke_color=NO, stroke_width=4).scale(1.6) for i in gone])
        graph = ax.plot(lambda x: a0 + a1 * x + a2 * x * x, x_range=[0.5, 9.6], color=YES, stroke_width=3)
        back = VGroup(*[Dot(ax.c2p(r["xs"][i], r["y"][i]), radius=0.08, color=YES) for i in gone])
        xs_keep = [r["xs"][i] for i in keep]
        lines = VGroup(
            flush(rf"six values lost, \\ and the receiver \textbf{{knows}} which: \ only $x$ = "
                  rf"{', '.join(map(str, xs_keep))} remain", font_size=21, color=NO),
            flush(r"a quadratic through three points is unique: \\ \textbf{Lagrange interpolation}", font_size=21,
                  color=WHITE),
            label(r"$f(x) = \sum_i y_i \prod_{j \ne i} \frac{x - x_j}{x_i - x_j}$", font_size=24, color=HEAD),
            flush(rf"computed mod {r['p']}: \ ({', '.join(map(str, r['lagrange']))}): \\ the message, \ and "
                  r"every lost value with it", font_size=21, color=YES),
            flush(r"$n - k$ erasures repaired, \ twice as many as errors: \\ the RAID and QR stories of "
                  r"chapters 7 and 13", font_size=21, color=DATA),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.3).next_to(ax, RIGHT, buff=0.6).align_to(ax, UP)
        fit_right(lines)
        with self.voiceover(
            
            "Let's look at that second case. <bookmark mark='a'/> Six of the nine values are gone, and you know "
            "which. <bookmark mark='b'/> Only one curve of this kind goes through the three that are left, and "
            "there's a formula for it. <bookmark mark='c'/> Each surviving point gets a small curve of its own, "
            "which is one there and zero at the other two. Add them up, scaled to the right heights. <bookmark "
            "mark='d'/> Out comes five, three, two, and with it every value you lost. <bookmark mark='e'/> So "
            "known gaps cost half as much to repair as hidden errors."
        ) as vo:
            self.play(FadeIn(head), Create(ax), FadeIn(ticks), FadeIn(pts))
            vo.wait_until("a")
            self.play(Create(crosses), *[pts[i].animate.set_opacity(0.15) for i in gone], FadeIn(lines[0]))
            vo.wait_until("b")
            self.play(FadeIn(lines[1]))
            vo.wait_until("c")
            self.play(Write(lines[2]))
            vo.wait_until("d")
            self.play(Create(graph), FadeOut(crosses), FadeIn(back), FadeIn(lines[3]))
            vo.wait_until("e")
            self.play(FadeIn(lines[4]))
        self.wait(0.3)
        self.clear_scene()

    def uses(self):
        head = label(r"Reed--Solomon at work", font_size=34).to_edge(UP, buff=0.35)
        rows = [[r"compact disc \ (1982)", r"two RS codes over $\mathrm{GF}(256)$, \ interleaved \ (CIRC)",
                 r"a scratch of about 4,000 bits"],
                [r"deep space", r"RS(255,223) \ with a convolutional code \ (CCSDS)", r"Voyager after Saturn; \ Mars "
                 r"rovers"],
                [r"QR codes", r"RS over $\mathrm{GF}(256)$, \ four levels", r"up to 30\% of the bytes"],
                [r"RAID-6, \ cloud storage", r"RS as an erasure code", r"any 2 \ (or $n - k$) lost disks"],
                [r"DSL, \ DVB, \ SSDs", r"RS, \ often with an inner code", r"bursts"]]
        tab = grid_table([r"where", r"how", r"survives"], rows, widths=[3.4, 5.6, 4.0], row_h=0.55, font_size=20,
                         mono_cols=(), colors=[[WHITE, DATA, YES]] * len(rows))
        tab.next_to(head, DOWN, buff=0.45).set_x(0)
        lines = VGroup(
            label(r"why so popular: \ symbols are bytes, \ so a burst of bad bits spoils only a few symbols",
                  font_size=22, color=HEAD),
            label(r"and erasures are free information: \ a disk that is gone is \textbf{known} to be gone",
                  font_size=22, color=DATA),
        ).arrange(DOWN, buff=0.3).next_to(tab, DOWN, buff=0.45)
        with self.voiceover(
            
            "You've used these codes all your life. <bookmark mark='a'/> They're on compact discs, where a "
            "scratch can wipe out thousands of bits. They came home with Voyager's pictures. They're in QR codes, "
            "in digital television, and in big disk arrays. <bookmark mark='b'/> They work on bytes, so one long "
            "scratch spoils only a few symbols. <bookmark mark='c'/> And when you know what's gone, like a dead "
            "disk, every gap costs one check symbol instead of two."
        ) as vo:
            self.play(FadeIn(head))
            vo.wait_until("a")
            self.play(FadeIn(VGroup(*tab.cells[0])), FadeIn(tab.rule),
                      LaggedStart(*[FadeIn(VGroup(*row)) for row in tab.cells[1:]], lag_ratio=0.4), run_time=4.0)
            for mk, ln in zip("bc", lines):
                vo.wait_until(mk)
                self.play(FadeIn(ln, shift=UP * 0.1))
        self.wait(0.3)
        self.clear_scene()
