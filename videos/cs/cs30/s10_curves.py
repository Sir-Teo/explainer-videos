from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

import math

from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs30.common import (BG, CTRL, DATA, HEAD, LAM, NO, PART, YES, fit_right, load, mono)


def f(x):
    return x ** 3 - x + 1


class Curves(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.chord()
        self.tangent()
        self.finite()
        self.why()

    def way_in(self):
        with self.voiceover(
            "There's a tiny chip in your bank card. It has no battery. It wakes up when you hold it near the "
            "till, and it has a blink of time to do its secret sums. <bookmark mark='a'/> With the numbers we've "
            "used so far, each one would be three thousand bits long. <bookmark mark='b'/> There's another kind "
            "of sum that is just as safe with two hundred and fifty-six. <bookmark mark='c'/> It comes from a "
            "game with a ruler, a pencil and a curve, and it looks like nothing to do with money."
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(D.pay_card(2.8), r"a chip with no battery"),
                B.Panel(B.row(B.pic("chip_tiny",1.0) if 0 else B.say_("3072","#FF7A7A",170),buff=0.5), r"bits: too long for a chip"),
                B.Panel(B.row(B.say_("256","#4ADE80",170),B.pic("shield_check",2.2),buff=0.7), r"and just as safe"),
                B.Panel(B.row(B.pic("ruler",1.1),B.plot((lambda x: 0.4+2.2*(x-0.15)*(x-0.5)*(x-0.9)*6,"#FFD166"),w=4.2,h=2.6),buff=0.7), r"a game with a curve"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(9, r"Elliptic curves", r"Can a curve be a group?", lit=(1985, 2006), extra=((1985, r"Miller; \ Koblitz"), (2006, r"Curve25519")), part=PART, said="Chapter nine. Elliptic curves.")

    def axes(self):
        ax = Axes(x_range=[-2, 4, 1], y_range=[-6, 6, 2], x_length=5.6, y_length=5.8,
                  axis_config={"color": GREY_D, "include_numbers": False}).to_edge(LEFT, buff=0.8).shift(DOWN * 0.3)
        x0 = -1.3247179572
        xs = [x0 + (3.6 - x0) * (i / 400) ** 2 for i in range(401)]
        up = [ax.c2p(x, math.sqrt(max(f(x), 0))) for x in xs if math.sqrt(max(f(x), 0)) <= 6.2]
        dn = [ax.c2p(x, -math.sqrt(max(f(x), 0))) for x in xs if math.sqrt(max(f(x), 0)) <= 6.2]
        curve = VMobject(color=DATA, stroke_width=3).set_points_smoothly(dn[::-1] + up)
        return ax, curve

    def chord(self):
        head = label(r"$y^2 = x^3 - x + 1$: \ adding points", font_size=34).to_edge(UP, buff=0.3)
        ax, curve = self.axes()
        P, Q, R, S = (-1, 1), (0, 1), (1, 1), (1, -1)
        dP = Dot(ax.c2p(*P), color=HEAD)
        dQ = Dot(ax.c2p(*Q), color=HEAD)
        dR = Dot(ax.c2p(*R), color=GREY_B)
        dS = Dot(ax.c2p(*S), color=YES, radius=0.1)
        lP = label(r"$P$", font_size=24, color=HEAD).next_to(dP, UL, buff=0.08)
        lQ = label(r"$Q$", font_size=24, color=HEAD).next_to(dQ, UP, buff=0.12)
        lR = label(r"$R$", font_size=24, color=GREY_B).next_to(dR, UR, buff=0.08)
        lS = label(r"$P + Q$", font_size=24, color=YES).next_to(dS, RIGHT, buff=0.12)
        line = Line(ax.c2p(-2, 1), ax.c2p(3.2, 1), color=GREY_B, stroke_width=2)
        refl = DashedLine(ax.c2p(1, 1), ax.c2p(1, -1), color=YES, stroke_width=2)
        notes = VGroup(
            flush(r"the line through $P$ and $Q$ \\ meets the curve once more, \ at $R$", font_size=22, color=WHITE),
            flush(r"reflect in the $x$-axis: \\ that point is $P + Q$", font_size=22, color=YES),
            label(r"$(-1, 1) + (0, 1) = (1, -1)$", font_size=24, color=YES),
            flush(r"the rules form a \textbf{group}: \\ identity $\mathcal{O}$, \ the point at infinity \\ (vertical "
                  r"lines), \ inverse $-(x, y) = (x, -y)$", font_size=22, color=HEAD),
            flush(r"associativity is true, \\ and surprisingly hard to prove", font_size=22, color=GREY_A),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.32).next_to(ax, RIGHT, buff=0.7).align_to(ax, UP)
        fit_right(notes)
        with self.voiceover(
            
            "Here's the curve, and here's the game: you can add its points. <bookmark mark='a'/> Take two, P and "
            "Q, and draw a line through them. It meets the curve in exactly one more place, R. <bookmark "
            "mark='b'/> Flip R over to the other side. We call that P plus Q. <bookmark mark='c'/> With these two "
            "points, it gives one, minus one. <bookmark mark='d'/> What's zero? Imagine one extra point, "
            "infinitely far up, where the upright lines meet. With that, adding works as it should, and every "
            "point has an opposite. <bookmark mark='e'/> And it doesn't matter how you group them: P plus Q "
            "first, or Q plus R first, you end up in the same place. That's true, and it's surprisingly hard to "
            "prove. We'll just check it with numbers."
        ) as vo:
            self.play(FadeIn(head), Create(ax), Create(curve), run_time=2.0)
            vo.wait_until("a")
            self.play(FadeIn(dP), FadeIn(lP), FadeIn(dQ), FadeIn(lQ))
            self.play(Create(line), FadeIn(dR), FadeIn(lR), FadeIn(notes[0]))
            vo.wait_until("b")
            self.play(Create(refl), FadeIn(dS), FadeIn(lS), FadeIn(notes[1]))
            vo.wait_until("c")
            self.play(FadeIn(notes[2]))
            vo.wait_until("d")
            self.play(FadeIn(notes[3]))
            vo.wait_until("e")
            self.play(FadeIn(notes[4]))
        self.wait(0.3)
        self.clear_scene()

    def tangent(self):
        head = label(r"Doubling: \ the tangent", font_size=34).to_edge(UP, buff=0.3)
        ax, curve = self.axes()
        P = (-1, 1)
        dP = Dot(ax.c2p(*P), color=HEAD)
        lP = label(r"$P$", font_size=24, color=HEAD).next_to(dP, UL, buff=0.08)
        tan = Line(ax.c2p(-2, 0), ax.c2p(3.6, 5.6), color=GREY_B, stroke_width=2)
        dR = Dot(ax.c2p(3, 5), color=GREY_B)
        dS = Dot(ax.c2p(3, -5), color=YES, radius=0.1)
        lS = label(r"$2P$", font_size=24, color=YES).next_to(dS, LEFT, buff=0.12)
        refl = DashedLine(ax.c2p(3, 5), ax.c2p(3, -5), color=YES, stroke_width=2)
        notes = VGroup(
            label(r"$P + P$: \ use the tangent at $P$", font_size=22, color=WHITE),
            label(r"slope $\lambda = \dfrac{3x^2 + a}{2y} = 1$ \ at $(-1, 1)$", font_size=22, color=GREY_A),
            label(r"it meets the curve at $(3, 5)$; \ reflect: \ $2P = (3, -5)$", font_size=22, color=YES),
            flush(r"in coordinates: \\ $x_3 = \lambda^2 - x_1 - x_2$, \\ $y_3 = \lambda(x_1 - x_3) - y_1$", font_size=22,
                  color=HEAD),
            flush(r"only $+$, \ $-$, \ $\times$, \ $\div$: \ so the same \\ formulas work in any \textbf{field}",
                  font_size=22, color=DATA),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.32).next_to(ax, RIGHT, buff=0.7).align_to(ax, UP)
        fit_right(notes)
        with self.voiceover(
            
            "What about a point plus itself? Use the line that just touches the curve there. <bookmark mark='a'/> "
            "At this point the slope is one. <bookmark mark='b'/> Follow it, and it meets the curve again at "
            "three, five. Flip that over: three, minus five. <bookmark mark='c'/> You can write it all as a few "
            "lines of algebra. <bookmark mark='d'/> And those lines only add, take away, multiply and divide. We "
            "know how to do that on a clock. So put the curve on a clock, and it stops being a curve. It's a "
            "cloud of dots, and the game still works."
        ) as vo:
            self.play(FadeIn(head), Create(ax), Create(curve), FadeIn(dP), FadeIn(lP), FadeIn(notes[0]))
            vo.wait_until("a")
            self.play(Create(tan), FadeIn(notes[1]))
            vo.wait_until("b")
            self.play(FadeIn(dR), Create(refl), FadeIn(dS), FadeIn(lS), FadeIn(notes[2]))
            vo.wait_until("c")
            self.play(FadeIn(notes[3]))
            vo.wait_until("d")
            self.play(FadeIn(notes[4]))
        self.wait(0.3)
        self.clear_scene()

    def finite(self):
        c = load("curves")
        p = c["p"]
        head = label(rf"$y^2 = x^3 + 2x + 3$ \ over $\mathrm{{GF}}({p})$", font_size=34).to_edge(UP, buff=0.3)
        ax = Axes(x_range=[0, p, 16], y_range=[0, p, 16], x_length=5.4, y_length=5.4,
                  axis_config={"color": GREY_D, "include_numbers": False}).to_edge(LEFT, buff=0.9).shift(DOWN * 0.3)
        pts = VGroup(*[Dot(ax.c2p(x, y), radius=0.045, color=GREY_B) for x, y in c["points"]])
        mult = [m for m in c["multiples"] if m]
        path = VGroup(*[Line(ax.c2p(*a), ax.c2p(*b), stroke_width=1.2, color=HEAD, stroke_opacity=0.6)
                        for a, b in zip(mult[:16], mult[1:17])])
        hl = VGroup(*[Dot(ax.c2p(*m), radius=0.06, color=HEAD) for m in mult[:17]])
        G = Dot(ax.c2p(*c["G"]), radius=0.09, color=YES)
        notes = VGroup(
            label(rf"{len(c['points'])} points, \ plus $\mathcal{{O}}$: \ a group of {c['N']}", font_size=22,
                  color=WHITE),
            label(r"symmetric about $y = p/2$: \ the reflection $y \to -y$", font_size=20, color=GREY_A),
            label(rf"$G = ({c['G'][0]}, {c['G'][1]})$: \ $G, 2G, 3G, \ldots$ jump around: \ order {c['order']}",
                  font_size=22, color=HEAD),
            flush(r"the elliptic-curve discrete log: \\ given $Q = kG$, \ find $k$", font_size=22, color=NO),
            flush(rf"computing $kG$: \ double-and-add, \\ like chapter 2: \ P-256 in {c['p256_ms']:.0f} ms \\ in "
                  r"Python", font_size=22, color=YES),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.32).next_to(ax, RIGHT, buff=0.6).align_to(ax, UP)
        fit_right(notes)
        with self.voiceover(
            
            "Here it is, on a clock with ninety-seven hours. <bookmark mark='a'/> Ninety-nine dots, and the one "
            "at infinity makes a hundred. <bookmark mark='b'/> The top half mirrors the bottom half. That's the "
            "flip. <bookmark mark='c'/> Take a dot, G, and add it again and again. It hops about with no pattern "
            "you can see, and after fifty hops it's home. <bookmark mark='d'/> So here's the same question as "
            "before: if you see where I've landed, how many times did I add? <bookmark mark='e'/> Going forward "
            "is quick, with the same doubling trick. On the curve people really use, it takes twenty milliseconds "
            "in Python."
        ) as vo:
            self.play(FadeIn(head), Create(ax))
            vo.wait_until("a")
            self.play(LaggedStart(*[FadeIn(p_) for p_ in pts], lag_ratio=0.01), FadeIn(notes[0]), run_time=2.0)
            vo.wait_until("b")
            self.play(FadeIn(notes[1]))
            vo.wait_until("c")
            self.play(FadeIn(G), FadeIn(notes[2]))
            self.play(LaggedStart(*[AnimationGroup(Create(l_), FadeIn(d_)) for l_, d_ in zip(path, hl[1:])],
                                  lag_ratio=0.4), run_time=4.0)
            vo.wait_until("d")
            self.play(FadeIn(notes[3]))
            vo.wait_until("e")
            self.play(FadeIn(notes[4]))
        self.wait(0.3)
        self.clear_scene()

    def why(self):
        self.ask(r"A 256-bit elliptic-curve key is about as strong as \\ an RSA key of...", [r"$256$ bits",
                 r"$3072$ bits", r"$15{,}360$ bits"], 1,
                 say="A two-hundred-and-fifty-six-bit elliptic-curve key. How long an RSA key gives the same strength?",
                 reveal="About three thousand bits: no index calculus works on a curve.")
        with self.voiceover(
            
            "Why go to all that trouble? <bookmark mark='a'/> Because the numbers are so much smaller: two "
            "hundred and fifty-six bits, where RSA needs about three thousand. <bookmark mark='b'/> Points don't "
            "come apart into small pieces, so the clever trick from before has nothing to hold. <bookmark "
            "mark='c'/> Victor Miller and Neal Koblitz each had this idea in 1985. In 2006 Daniel Bernstein "
            "designed a curve that's fast, and hard to use wrongly. <bookmark mark='d'/> It does exactly the same "
            "steps whatever your secret is, so its timing gives nothing away. <bookmark mark='e'/> Ours matches "
            "the official answers. <bookmark mark='f'/> Nearly every secure page you open begins with this sum."
        ) as vo:
            B.storyboard(self, vo, "abcdef", [
                B.Panel(B.bars([(3072, r"3072", r"RSA bits", "#5AC8FA"), (256, r"256", r"curve bits", "#FF7A7A")], width=1.5, buff=1.6, size=48), r"the same safety, in a much smaller key"),
                B.Panel(B.pair(B.crossed(pix.math(r"2 \times 3 \times 5")), h=3.2, w=6.0), r"no small factors to work with"),
                B.Panel(B.then(B.named(B.pair(B.say_(r"1985", "#4CD98A")), r"Miller, Koblitz", size=40), B.named(B.pair(B.say_(r"2006", "#4CD98A")), r"Curve25519", size=40)), r"two inventors, one year"),
                B.Panel(pix.over(pix.bits("1011"), pix.cells(["+", "+", "+", "+"], color="#5BC98C", side=0.9)), r"the same steps, whatever the key"),
                B.Panel(B.pair(B.pic("two_docs"), B.say_(r"$=$", "#FF9F43"), B.pic("shield_check"), h=2.2, w=3.0, buff=0.6), r"ours agrees with the standard"),
                B.Panel(B.pair(B.pic("browser"), B.pic("lock"), h=2.6, w=3.6, buff=0.7), r"nearly every secure page starts here"),
            ])
        self.clear_scene()
