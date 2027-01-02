from __future__ import annotations

from explainer import storyboard as B
from explainer.boards import picture
from explainer.cs import pics as pix
from explainer.cs import *  # noqa: F403
from explainer.cs.algo import geometry as G
from videos.cs.cs22.common import (CTRL, DATA, HEAD, LAM, NO, PART, YES, grid_table, load, mono, words)


class Orient(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.area()
        self.rounding()
        self.underflow()
        self.adaptive()

    def way_in(self):
        with self.voiceover(
            "Do these three fence posts stand in a straight line? All you have is a tape measure, and it only "
            "shows whole centimetres. <bookmark mark='a'/> If one post is a metre out, the tape is good enough. "
            "<bookmark mark='b'/> If it's out by the width of a hair, your measuring is wrong by more than the "
            "thing you measure. <bookmark mark='c'/> How can you tell when to trust the tape?"
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(B.row(*[pix.box(' ', color='#FFD166', w=0.35, h=2.2) for _ in range(3)], buff=2.0), r"are they in a straight line?"),
                B.Panel(picture("ruler > seal"), r"a metre out: easy"),
                B.Panel(picture("ruler > magnifier > ?"), r"a hair out: the tape can't tell"),
                B.Panel(B.row(B.pic('ruler', 2.6), pix.tick(1.1), B.say_('or', '#FFFFFF', 80), pix.cross(1.1), buff=0.7), r"when can you trust it?"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(1, r"The one primitive", r"Left, right, or on the line?", lit=(1997, 2008), extra=((1997, r"Shewchuk's predicates"), (2008, r"Kettner et al.")), part=PART, said="Chapter one. The one primitive.")

    def area(self):
        head = label(r"Orientation is the sign of an area", font_size=34).to_edge(UP, buff=0.35)
        P, Q, R = np.array([-5.6, -1.6, 0]), np.array([-1.6, -2.2, 0]), np.array([-2.6, 1.6, 0])
        tri = Polygon(P, Q, R, color=DATA, stroke_width=2.5).set_fill(DATA, 0.25)
        lab = VGroup(MathTex("p", font_size=32).next_to(P, LEFT, buff=0.1),
                     MathTex("q", font_size=32).next_to(Q, RIGHT, buff=0.1),
                     MathTex("r", font_size=32).next_to(R, UP, buff=0.1))
        arc = CurvedArrow(P + (Q - P) * 0.35 + UP * 0.35, P + (R - P) * 0.35 + RIGHT * 0.35, angle=1.2, color=HEAD,
                          stroke_width=2, tip_length=0.14)
        R2 = np.array([-3.2, -3.4, 0])
        side = VGroup(
            MathTex(r"\mathrm{orient}(p, q, r) = \det\begin{pmatrix} q_x - p_x & q_y - p_y \\ r_x - p_x & r_y - p_y"
                    r"\end{pmatrix}", font_size=32, color=LAM),
            label(r"twice the signed area of the triangle $pqr$", font_size=22, color=WHITE),
            label(r"$> 0$: \ $r$ is left of $p \to q$ \ (counter-clockwise)", font_size=22, color=DATA),
            label(r"$< 0$: \ right \ (clockwise); \ \ $= 0$: \ collinear", font_size=22, color=YES),
            flush(r"hulls, \ sweeps, \ triangulations and polygon tests \\ are all built from this one sign", font_size=22,
                  color=HEAD),
            label(r"its cousin, \ \textbf{in-circle}, \ is a $3 \times 3$ determinant \ (chapter 6)", font_size=21,
                  color=GREY_A),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.3).to_edge(RIGHT, buff=0.45)
        if side.width > 7.4:
            side.width = 7.4
            side.to_edge(RIGHT, buff=0.45)
        tri2 = Polygon(P, Q, R2, color=YES, stroke_width=2.5).set_fill(YES, 0.2)
        with self.voiceover(
            
            "Almost everything in this film comes down to one question. <bookmark mark='a'/> You walk from p to "
            "q. Is r on your left? The answer is the sign of one small calculation with the coordinates. "
            "<bookmark mark='b'/> It gives twice the area of the triangle p q r, with a sign in front. <bookmark "
            "mark='c'/> Plus means you turn left, counter-clockwise. <bookmark mark='d'/> Minus means you turn "
            "right. Zero means that all three lie on one line. <bookmark mark='e'/> Fences, maps and meshes are "
            "all built from this one sign. <bookmark mark='f'/> It has a cousin, which asks whether a point lies "
            "inside the circle through three others. We'll meet that one later."
        ) as vo:
            self.play(FadeIn(head))
            vo.wait_until("a")
            self.play(Create(tri), FadeIn(lab), FadeIn(side[0]))
            vo.wait_until("b")
            self.play(FadeIn(side[1]), tri.animate.set_fill(DATA, 0.45))
            vo.wait_until("c")
            self.play(FadeIn(side[2]), Create(arc))
            vo.wait_until("d")
            self.play(FadeIn(side[3]), Transform(tri, tri2), lab[2].animate.next_to(R2, DOWN, buff=0.1),
                      FadeOut(arc))
            vo.wait_until("e")
            self.play(FadeIn(side[4]))
            vo.wait_until("f")
            self.play(FadeIn(side[5]))
        self.wait(0.3)
        self.clear_scene()

    def rounding(self):
        self.ask(r"A floating-point orientation test, near-collinear points. \\ Can it put a point on both sides of a line?",
                 [r"no", r"yes"], 1,
                 say="Can a floating-point orientation test say a point is left of a line, and also right of it?",
                 reveal="Yes, for nearly collinear points: rounding can give contradictory answers.")
        head = label(r"Why floating point gets it wrong", font_size=34).to_edge(UP, buff=0.35)
        lines = VGroup(
            MathTex(r"\underbrace{(q_x - p_x)(r_y - p_y)}_{a} \;-\; \underbrace{(q_y - p_y)(r_x - p_x)}_{b}",
                    font_size=34, color=LAM),
            label('finite normal operations, round to nearest: \\ relative error $\\varepsilon = 2^{-53}$',
                  font_size=22, color=WHITE),
            label(r"near a line, \ $a$ and $b$ almost cancel: \ the rounding errors can be larger than $a - b$ itself",
                  font_size=22, color=NO),
            MathTex(r"|\,\text{error}\,| \;\le\; (3 + 16\varepsilon)\,\varepsilon\,(|a| + |b|)", font_size=34,
                    color=YES),
            label('Shewchuk (1997): \\ proved error bounds for the arithmetic domain assumed', font_size=22, color=YES),
            label(r"Kettner et al. (2008): \ with wrong signs, \ incremental hulls lose points, \ loop, \ or come out "
                  r"non-convex", font_size=21, color=GREY_A),
        ).arrange(DOWN, buff=0.32).next_to(head, DOWN, buff=0.5)
        with self.voiceover(
            
            "So why does the computer get it wrong? <bookmark mark='a'/> The calculation takes one product away "
            "from another: a minus b. <bookmark mark='b'/> Each product is rounded a little. Normally that does "
            "no harm. <bookmark mark='c'/> But when the points are almost in line, a and b are almost the same. "
            "What's left is smaller than the rounding, and its sign means nothing. <bookmark mark='d'/> Still, "
            "you can say how large the error can be. Jonathan Shewchuk proved a limit: about three times the "
            "smallest step, times the sizes of a and b. <bookmark mark='e'/> If your result is larger than that, "
            "its sign is right. This assumes the numbers aren't absurdly large or small. <bookmark mark='f'/> And "
            "if you ignore it? Kettner and his colleagues showed a textbook program losing points, going round "
            "for ever, and drawing a fence with a dent in it."
        ) as vo:
            self.play(FadeIn(head))
            for mk, ln in zip("abcdef", lines):
                vo.wait_until(mk)
                self.play(FadeIn(ln, shift=UP * 0.1))
        self.wait(0.3)
        self.clear_scene()

    def adaptive(self):
        self.wrong_idea(r"Floating point is good enough for geometry",
                        r"A wrong sign can make a hull algorithm crash or loop. \\ Use exact predicates",
                        narration="For geometry, floating point seems good enough: a point is either left of a line or not.",
                        right_narration="One wrong sign can make a hull algorithm crash or loop forever. Robust code uses exact "
                                        "predicates, filtered for speed.")
        self.clear_scene()
        o = load("orient")
        head = label(r"Adaptive exact predicates", font_size=34).to_edge(UP, buff=0.35)
        steps = VGroup(
            label(r"1. \ compute $a - b$ in floating point", font_size=23, color=WHITE),
            flush('2. \\ normal finite arithmetic and $|a-b|>$ bound: \\ accept the sign', font_size=23, color=YES),
            label(r"3. \ otherwise: \ redo it exactly \ (Shewchuk: \ expansions of doubles; \ here, \ rationals)",
                  font_size=23, color=HEAD),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.25).next_to(head, DOWN, buff=0.45)
        rows = []
        for r in o["rows"]:
            rows.append([r["inputs"], f"{r['float_ns']:.0f} ns", words(r["float_wrong"]), (f"{r['adaptive_ns']:.0f} ns" if r['adaptive_ns'] < 1000 else
                                                                         f"{r['adaptive_ns'] / 1000:.1f} $\\mu$s"),
                         f"{100 * r['exact_share']:.0f}\\%", f"{r['exact_ns'] / 1000:.1f} µs".replace("µ", r"$\mu$")])
        tab = grid_table([r"20,000 tests", r"float", r"float wrong", r"adaptive", r"needed exact", r"always exact"],
                         rows, widths=[2.8, 1.5, 2.0, 1.8, 2.2, 2.2], row_h=0.5, font_size=21, mono_cols=(),
                         colors=[[WHITE, GREY_A, NO, YES, HEAD, GREY_A]] * len(rows))
        tab.next_to(steps, DOWN, buff=0.5).set_x(0)
        foot = VGroup(
            label('finite normal inputs often pass the filter; \\ measured fallback rates and times are instance-specific',
                  font_size=21, color=YES),
            label('integer hulls and incremental triangulations use Python integers; \\\\ floating constructions remain numerical', font_size=20, color=GREY_A),
        ).arrange(DOWN, buff=0.2).to_edge(DOWN, buff=0.45)
        with self.voiceover(
            
            "Here's the cure. <bookmark mark='a'/> First do it the quick way. <bookmark mark='b'/> If the result "
            "is clearly larger than the possible error, believe it. If it isn't, or the numbers got too large or "
            "too small, don't. <bookmark mark='c'/> Then do it again exactly. Shewchuk adds up several rounded "
            "numbers for that. We use fractions. <bookmark mark='d'/> The table shows twenty thousand tests of "
            "each kind, with every answer checked. It says how often the slow way was needed, and how long it "
            "took. <bookmark mark='e'/> Most of the time, the quick way is enough. When it isn't, you pay for it. "
            "<bookmark mark='f'/> Our fences and triangles use whole numbers, and they're exact. A few later "
            "programs still round the positions they work out, so they aren't exact from end to end."
        ) as vo:
            self.play(FadeIn(head))
            for mk, st in zip("abc", steps):
                vo.wait_until(mk)
                self.play(FadeIn(st, shift=RIGHT * 0.1))
            vo.wait_until("d")
            self.play(FadeIn(VGroup(*tab.cells[0])), FadeIn(tab.rule),
                      LaggedStart(*[FadeIn(VGroup(*r)) for r in tab.cells[1:]], lag_ratio=0.5))
            vo.wait_until("e")
            self.play(FadeIn(foot[0]))
            vo.wait_until("f")
            self.play(FadeIn(foot[1]))
        self.wait(0.3)
        self.clear_scene()


    def underflow(self):
        x = 1e-200
        points = ((0., 0.), (x, 0.), (0., x))
        floating = G.orient_float(*points)
        sign, exact = G.orient_adaptive(*points)
        assert floating == 0 and sign == 1 and exact
        head = label('A nonzero determinant can round to zero', font_size=33).to_edge(UP, buff=.35)
        P, Q, R = np.array([-4.8,-1.4,0]), np.array([-2.,-1.4,0]), np.array([-4.8,1.4,0])
        triangle = Polygon(P,Q,R,color=DATA,stroke_width=3).set_fill(DATA,.2)
        tags = VGroup(MathTex('p=(0,0)',font_size=29).next_to(P,DOWN),
                      MathTex('q=(x,0)',font_size=29).next_to(Q,DOWN),
                      MathTex('r=(0,x)',font_size=29).next_to(R,UP))
        scale_note = label('schematic coordinates; shape enlarged',font_size=19,color=GREY_A).move_to(LEFT*3.4+DOWN*2.5)
        rows = VGroup(
            MathTex(r'x=\operatorname{fl}(10^{-200})>0',font_size=36,color=DATA),
            MathTex(r'\det=x^2>0\quad\quad',font_size=36,color=YES),
            MathTex(r'\operatorname{fl}(x^2)=0',font_size=36,color=NO),
            label('a rounded zero estimate is not a sign certificate',font_size=23,color=NO),
            label('unsafe arithmetic: use the exact fallback',font_size=24,color=YES),
        ).arrange(DOWN,buff=.4).move_to(RIGHT*2.7)
        if rows.width>6.9:rows.width=6.9;rows.set_x(2.7)
        with self.voiceover(
            "Here's a trap. Take a triangle that's unimaginably small, with sides of about ten to the minus two "
            "hundred. <bookmark mark='a'/> It's a real triangle, and it turns left. The exact answer is x "
            "squared, which is above zero. <bookmark mark='b'/> But that's too small for the computer to write "
            "down, so it becomes zero. And the possible error comes out as zero too. That doesn't make it a "
            "straight line. <bookmark mark='c'/> So our test notices, works it out exactly, and says left. "
            "Numbers that are far too large get the same treatment. The picture is enlarged, of course.") as vo:
            self.play(FadeIn(head),Create(triangle),FadeIn(tags),FadeIn(scale_note),FadeIn(rows[0]))
            vo.wait_until('a');self.play(FadeIn(rows[1]))
            vo.wait_until('b');self.play(FadeIn(rows[2]),FadeIn(rows[3]))
            vo.wait_until('c');self.play(FadeIn(rows[4]),Indicate(triangle,color=YES))
        self.wait(.3);self.clear_scene()
