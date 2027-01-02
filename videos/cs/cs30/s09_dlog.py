from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

import math

from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs30.common import (BG, CTRL, DATA, HEAD, LAM, NO, PART, YES, fit_right, load, mono)


class DiscreteLogs(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.bsgs()
        self.pohlig()
        self.index()

    def way_in(self):
        with self.voiceover(
            "A friend is lost somewhere on a straight trail, ten thousand steps long. You could walk all of it. "
            "Or you could be clever. <bookmark mark='a'/> Put a hundred people at the start, one step apart. "
            "<bookmark mark='b'/> Then ask your friend to come back towards them in strides of a hundred steps. "
            "Nobody can stride over a line of people that long. <bookmark mark='c'/> So within a hundred strides, "
            "they bump into someone. Two hundred moves, and not ten thousand."
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(B.row(picture("person").scale_to_fit_height(1.9),B.arrow(6.0),B.say_("?","#FFD166",150),buff=0.5), r"ten thousand steps long"),
                B.Panel(B.people(12,"#5AC8FA",h=1.3,cols=12), r"a hundred people in a line"),
                B.Panel(B.row(B.people(4,"#5AC8FA",h=1.2,cols=4),B.VGroup(*[B.arrow(1.5).rotate(PI) for _ in range(3)]).arrange(B.RIGHT,buff=0.2),picture("person").scale_to_fit_height(1.6),buff=0.4), r"strides of a hundred"),
                B.Panel(B.say_(r"$100 + 100$","#4ADE80",150), r"not ten thousand"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(8, r"Discrete logarithms", r"How hard is it to undo $g^x$?", lit=(1971, 1978, 2015), extra=((1971, r"Shanks: \ baby-step giant-step"), (1978, r"Pohlig--Hellman; \ rho"),
                                   (2015, r"Logjam")), part=PART, said="Chapter eight. Discrete logarithms.")

    def bsgs(self):
        self.ask(r"Discrete log in a group of order $p$. \\ Baby-step giant-step takes about...", [r"$p$",
                 r"$\sqrt{p}$", r"$\log p$"], 1,
                 say="A discrete logarithm in a group with p elements. How many steps does baby-step giant-step need?",
                 reveal="About the square root of p, in time and in memory.")
        d = load("dlog")
        head = label(r"Baby steps, \ giant steps", font_size=34).to_edge(UP, buff=0.3)
        m = 6
        baby = VGroup(*[VGroup(Square(side_length=0.6, stroke_color=DATA, fill_color=DATA, fill_opacity=0.2),
                               ).add(label(rf"$g^{{{j}}}$", font_size=18).move_to([0, 0, 0])) for j in range(m)])
        for j, b in enumerate(baby):
            b[1].move_to(b[0])
        baby.arrange(RIGHT, buff=0.08).next_to(head, DOWN, buff=0.7).to_edge(LEFT, buff=1.0)
        bl = label(r"baby steps: \ a table of $g^0 \ldots g^{m-1}$", font_size=19, color=DATA).next_to(baby, UP,
                                                                                                   buff=0.15)
        giant = VGroup(*[label(t, font_size=20, color=HEAD) for t in
                         (r"$h$", r"$h g^{-m}$", r"$h g^{-2m}$", r"$h g^{-3m}$")]).arrange(RIGHT, buff=0.7)
        giant.next_to(baby, DOWN, buff=0.9).align_to(baby, LEFT)
        gl = label(r"giant steps: \ until one lands in the table", font_size=19, color=HEAD).next_to(giant, DOWN,
                                                                                                buff=0.15)
        hit = SurroundingRectangle(giant[3], color=YES, buff=0.08)
        hl = label(r"$h g^{-3m} = g^{j}$ \ $\Rightarrow$ \ $x = 3m + j$", font_size=22, color=YES).next_to(gl, DOWN,
                                                                                                      buff=0.3)
        rows = d["rows"]
        ax = Axes(x_range=[22, 42, 4], y_range=[0, 5, 1], x_length=4.4, y_length=2.8,
                  axis_config={"color": GREY_D, "include_numbers": False}).to_edge(RIGHT, buff=0.8).shift(UP * 0.4)
        lg = lambda s: math.log10(s) + 4     # noqa: E731
        line = VMobject(color=HEAD, stroke_width=3).set_points_as_corners([ax.c2p(r["bits"], lg(r["seconds"]))
                                                                           for r in rows])
        dts = VGroup(*[Dot(ax.c2p(r["bits"], lg(r["seconds"])), radius=0.05, color=HEAD) for r in rows])
        xt = VGroup(*[label(str(x), font_size=14, color=GREY_A).next_to(ax.c2p(x, 0), DOWN, buff=0.08)
                      for x in (24, 32, 40)])
        yt = VGroup(*[label(t, font_size=14, color=GREY_A).next_to(ax.c2p(22, y), LEFT, buff=0.08)
                      for y, t in ((1, "1 ms"), (3, "0.1 s"), (4, "1 s"))])
        axl = label(r"bits of $p$; \ time \ (ours)", font_size=16, color=GREY_A).next_to(ax, DOWN, buff=0.4)
        note = label(r"$m = \lceil\sqrt{n}\rceil$: \ about $2\sqrt{n}$ work and $\sqrt{n}$ memory: \ every 2 bits of $p$ "
                     r"double the time", font_size=21, color=WHITE).to_edge(DOWN, buff=0.4)
        with self.voiceover(
            
            
            "That's really how you count the jumps. Daniel Shanks found it in 1971. <bookmark mark='a'/> The line "
            "of people are the baby steps: write down where the first few jumps take you, up to about the square "
            "root of p. <bookmark mark='b'/> The strides are the giant steps. Start from the place you were given "
            "and jump back a whole line at a time. After every stride, look in your list. <bookmark mark='c'/> "
            "When you find it, you know how many strides you took and who you bumped into, and that's the answer. "
            "<bookmark mark='d'/> In our runs, every four extra bits made it about five times slower, which is "
            "close to what a square root predicts. Pollard's rho can do it with almost no memory."
        ) as vo:
            self.play(FadeIn(head))
            vo.wait_until("a")
            self.play(LaggedStart(*[FadeIn(b) for b in baby], lag_ratio=0.2), FadeIn(bl))
            vo.wait_until("b")
            self.play(LaggedStart(*[FadeIn(g_) for g_ in giant], lag_ratio=0.4), FadeIn(gl))
            vo.wait_until("c")
            self.play(Create(hit), FadeIn(hl), FadeIn(note))
            vo.wait_until("d")
            self.play(Create(ax), FadeIn(xt), FadeIn(yt), FadeIn(axl), Create(line), FadeIn(dts))
        self.wait(0.3)
        self.clear_scene()

    def pohlig(self):
        d = load("dlog")
        fac = r" \cdot ".join(sorted(d["smooth_factors"], key=int))
        with self.voiceover(
            
            "But watch out which prime you choose. <bookmark mark='a'/> In 1978 Stephen Pohlig and Martin Hellman "
            "showed this: if p minus one breaks into small factors, the big puzzle breaks into small puzzles too, "
            "one for each. <bookmark mark='b'/> Here's a prime of eighty-four bits. Take away one, and it's "
            "nothing but small primes. <bookmark mark='c'/> The biggest is a hundred and nine, so every piece is "
            "tiny, and the whole thing takes less than a millisecond. <bookmark mark='d'/> So choose a prime "
            "that's one more than twice another prime. Then one of the factors is enormous. <bookmark mark='e'/> "
            "That's how real systems do it, or they work in a part of the ring whose size is a large prime."
        ) as vo:
            B.storyboard(self, vo, "abcde", [
                B.Panel(B.row(pix.math(r"\sqrt{q}", HEAD, 200), label(r"of what?", font_size=80, color=GREY_A), buff=0.9), r"the group's structure matters", HEAD),
                B.Panel(B.row(pix.box(r"one big log", NO, 56), B.arrow(), *[pix.box("log", YES, 44) for _ in range(4)], buff=0.3), r"one small log for each factor of $p - 1$", WHITE),
                B.Panel(pix.over(pix.math(r"p - 1 =", WHITE, 90), pix.math(r" \cdot ".join([*fac.split(r" \cdot ")[:4], r"\cdots", *fac.split(r" \cdot ")[-2:]]), NO, 110), buff=0.5), r"84 bits, but built from small primes", NO),
                B.Panel(B.row(B.pic("explosion", 2.4), label(r"under 1 ms", font_size=110, color=NO), buff=0.9), r"every piece is tiny, so the log falls out", NO),
                B.Panel(pix.math((("p", HEAD), ("\\;=\\; 2\\,", GREY_A), ("q", YES), ("\\;+\\; 1", GREY_A)), 200), r"a safe prime leaves one huge factor", YES),
                B.Panel(B.row(B.pic("shield_check", 2.6), pix.math(r"g^{q} = 1", HEAD, 150), buff=1.0), r"so real groups have a large prime order", HEAD),
            ])
        self.clear_scene()

    def index(self):
        def ec():
            f = [ParametricFunction(lambda t, s=s: np.array([t, s * np.sqrt(max(t ** 3 - 2 * t + 2, 0)), 0]), t_range=[-1.7692, 1.9, 0.01], stroke_width=8, color=LAM) for s in (1, -1)]
            return VGroup(*f, *[Dot([x, s * np.sqrt(x ** 3 - 2 * x + 2), 0], radius=0.13, color=HEAD) for x, s in ((-1.2, 1), (0.4, 1), (1.5, -1))]).scale_to_fit_height(3.4)
        with self.voiceover(
            
            "For ordinary numbers there's a better trick, because numbers come apart. <bookmark mark='a'/> Some "
            "jumps land on a number made only of small primes, like sixty. That tells you something about the "
            "jumps for two, three and five. <bookmark mark='b'/> Collect enough of those, and you know the jumps "
            "for every small prime. <bookmark mark='c'/> Then shake your target until it comes apart as well, and "
            "you can read off the answer. Ours does a prime of thirty bits in a tenth of a second. <bookmark "
            "mark='d'/> That's why these systems need primes of two thousand bits. <bookmark mark='e'/> And the "
            "slow part depends only on the prime. Do it once, and every conversation that uses that prime is "
            "cheap to break. <bookmark mark='f'/> In 2015 a team showed what that means. Old keys of five hundred "
            "and twelve bits, still in use, fell within minutes. And a big spy agency could afford a few of the "
            "thousand-bit primes that everyone shares. <bookmark mark='g'/> Points on a curve don't come apart. "
            "That's why we go there next."
        ) as vo:
            B.storyboard(self, vo, "abcdefg", [
                B.Panel(B.row(pix.math("60", DATA, 150), label("=", font_size=120), pix.math(r"2^2 \cdot 3 \cdot 5", YES, 150), buff=0.6), r"numbers can be factored: use it", HEAD),
                B.Panel(B.row(pix.math(r"g^k = 2^a\, 3^b\, 5^c", DATA, 96), B.arrow(), pix.math(r"k = a\,\ell_2 + b\,\ell_3 + c\,\ell_5", YES, 96), buff=0.5), r"a smooth power is an equation in logs", WHITE),
                B.Panel(B.row(pix.cells(("$\\ell_2$", "$\\ell_3$", "$\\ell_5$", "$\\ell_7$", "$\\cdots$"), color=YES, side=1.5, size=64), pix.tick(1.2), buff=0.8), r"solve them: the log of every small prime", DATA),
                B.Panel(B.row(pix.math(r"h\,g^{s}", HEAD, 130), B.arrow(), pix.box(r"smooth", YES, 60), B.arrow(), pix.math(r"\log h", YES, 120), buff=0.5), r"ours: a 30-bit prime in a tenth of a second", YES),
                B.Panel(B.row(B.bars([(256, "256", r"curve", YES), (2048, "2048", r"integers", NO)], 2.2, 1.6)), r"bits needed: why integer groups are so big", HEAD),
                B.Panel(B.row(B.named(B.pic("hourglass", 2.0), r"once, for $p$", NO, 48), B.arrow(), *[B.pic("lock", 1.5) for _ in range(4)], buff=0.45), r"the slow part is paid once per prime", NO),
                B.Panel(B.row(*[B.named(B.pic(n, 1.9), t, NO, 46) for n, t in (("lock", r"512 bits: minutes"), ("eye", r"1024 bits: a nation"))], buff=1.8), r"Logjam, 2015: shared primes", NO),
                B.Panel(B.row(ec(), B.crossed(pix.math(r"2^a\, 3^b\, 5^c", GREY_B, 100)), buff=1.0), r"points on a curve do not factor", LAM),
            ])
        self.clear_scene()
