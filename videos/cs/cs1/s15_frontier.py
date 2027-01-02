from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

import numpy as np

from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs1.common import (CODE, COST, CTRL, DATA, FUNC, HEAD, HIST, INF, LIMIT, NO, PART, YES, fmt, load, say,
                                  spacetime_mob)


class Frontier(WatchScene):
    """The research tier (videos/cs/SYLLABUS.md 1.1): how BB(5) was settled, BB(6) and Antihydra, and the smallest
    machines whose behaviour set theory cannot decide."""

    def construct(self):
        self.card()
        self.way_in()
        self.proof()
        self.antihydra()
        self.walk()
        self.odds()
        self.zfc()

    def way_in(self):
        with self.voiceover(
            "There's a mouse in your house, and you want to be sure it can never get out. <bookmark mark='a'/> "
            "You could watch it for the rest of your life. <bookmark mark='b'/> Or you could walk round once, and "
            "check that every hole in every room only leads to another room. <bookmark mark='c'/> That's how you "
            "show something goes on forever without waiting forever. And for some machines, nobody has managed to "
            "find the walls."
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(picture("rat > house"), r"can it ever get out?"),
                B.Panel(picture("eye > hourglass*3"), r"watch it forever"),
                B.Panel(picture("maze"), r"or check every way out"),
                B.Panel(picture("maze > ?"), r"some walls nobody has found"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(14, r"Frontier: \ the edge of the knowable", r"Where does mechanical certainty run out?", lit=(2016, 2024, 2025), part=PART, extra=((2016, r"a 7{,}910-state machine beyond ZFC"), (2024, r"BB(5) proved; Antihydra"),
                                   (2025, r"BB(6) $> 10\uparrow\uparrow 10\uparrow\uparrow 10\uparrow\uparrow 8$")), said="Chapter fourteen. Frontier: the edge of the knowable.")

    # ------------------------------------------------------------------
    def proof(self):
        def trap():
            # a set of configurations: the walk starts in it and stays in it; the halting one lies outside
            g = VGroup(Ellipse(width=6.0, height=3.2, stroke_width=6, color=CTRL, fill_color=CTRL, fill_opacity=0.12).shift(LEFT * 1.4))
            p = [np.array(q) for q in ([-3.6, 0.2, 0], [-2.4, 0.9, 0], [-1.2, 0.2, 0], [-0.1, 0.7, 0], [-0.4, -0.7, 0], [-2.2, -0.8, 0])]
            for a, b in zip(p, p[1:] + p[1:2]):
                g.add(Arrow(a, b, buff=0.16, stroke_width=6, color=GREY_B, max_tip_length_to_length_ratio=0.2))
            g.add(*[Dot(q, radius=0.14, color=DATA if k == 0 else YES) for k, q in enumerate(p)])
            return g.add(pix.box(r"halt", LIMIT, 56).move_to([3.4, 0, 0]))
        
        
        def shifted():
            # one block of tape, appearing further along each time
            g = VGroup()
            for k in range(3):
                g.add(pix.cells([""] * 6, color=GREY_D, lit=range(k, k + 3), hue=CTRL, side=0.5).move_to([0, -0.6 * k, 0]))
            return g
        with self.voiceover(
            
            "The five-state record is forty-seven million, one hundred and seventy-six thousand, eight hundred "
            "and seventy steps. To be sure of it, you must show that the machines still running never stop. How? "
            "<bookmark mark='a'/> You build a trap. Find a set of configurations that contains the start, that no "
            "step can leave, and that has no halting configuration in it. Then the machine is caught forever. "
            "<bookmark mark='b'/> The bbchallenge collaboration wrote programs, called deciders, that look for "
            "such traps. Some machines repeat themselves. Some repeat, but shifted along the tape. Some only ever "
            "build tapes from a small set of pieces. <bookmark mark='c'/> Out of about a hundred million "
            "five-state machines, all but thirteen fell to the deciders. Each of those thirteen needed an "
            "argument of its own. And a program called a proof assistant checked every step."
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(B.row(B.named(B.say_("47{,}176{,}870", HEAD, 110), r"the five-state record", GREY_A, 54), B.pic("repeat", 2.0), pix.math("?", HEAD, 180), buff=0.8), r"how do you prove a machine never stops?", HEAD),
                B.Panel(trap(), r"trap it: a set it starts in and never leaves", CTRL),
                B.Panel(B.row(*[B.named(m, t, CTRL, 48) for m, t in ((B.pic("repeat", 1.8), r"it repeats"), (shifted(), r"it repeats, shifted"), (B.pic("tiles", 1.8), r"built from pieces"))], buff=1.3), r"computers looked for such traps", CTRL),
                B.Panel(B.row(B.named(B.say_("13", LIMIT, 180), r"needed their own proof", GREY_A, 52), pix.math(r"\text{of } 100{,}000{,}000", GREY_A, 80), B.pic("shield_check", 2.2), buff=0.7), r"and every step was checked by machine", HIST),
            ])
        self.clear_scene()


    # ------------------------------------------------------------------
    def antihydra(self):
        self.ask(r"BB(5) was settled in 2024 by checking every machine. \\ BB(6)?",
                 [r"next, with bigger computers", r"not without new mathematics", r"already known"], 1,
                 say="Five states were settled by checking every machine. Will six states fall the same way?",
                 reveal="Not without new mathematics: Antihydra is a Collatz-like problem nobody can solve.")
        f = load("frontier")
        head = label(r"Antihydra, \ a six-state cryptid", font_size=36).to_edge(UP, buff=0.3)
        code = f["table"].split("_")
        cells = [[MathTex(r"\text{state}", font_size=26, color=GREY_B), MathTex(r"\text{read } 0", font_size=26,
                                                                               color=GREY_B),
                  MathTex(r"\text{read } 1", font_size=26, color=GREY_B)]]
        for st, row in zip("ABCDEF", code):
            ents = [row[:3], row[3:]]
            cells.append([MathTex(st, font_size=30, color=CTRL)] + [
                MathTex(r"\text{halt}" if e == "---" else rf"\mathrm{{{e[0]}\,{e[1]}\,{e[2]}}}", font_size=30,
                        color=LIMIT if e == "---" else GREY_A) for e in ents])
        tab = VGroup(*[VGroup(*r) for r in cells])
        for i, r in enumerate(tab):
            for j, c in enumerate(r):
                c.move_to([j * 1.6, -i * 0.55, 0])
        tab.move_to(LEFT * 4.2 + UP * 0.4)
        early = np.asarray(f["early"]).astype(np.int8)
        eh = np.asarray(f["early_heads"])
        st = np.where(early > 0, 1, 0).astype(np.int8)
        for t in range(len(st)):
            if 0 <= eh[t] < st.shape[1]:
                st[t, eh[t]] = 3
        pic = spacetime_mob(st, width=2.6, height=4.8).move_to(RIGHT * 0.2 + DOWN * 0.3)
        pf = SurroundingRectangle(pic, buff=0, color=GREY_C, stroke_width=1)
        pl = label(r"the first 6{,}000 steps", font_size=20, color=GREY_B).next_to(pic, UP, buff=0.12)
        runs = label(rf"run here for ${fmt(f['tm_steps'])}$ steps: \\ no halt, \ {fmt(f['tm_cells'])} cells of tape",
                     font_size=20, color=COST).next_to(pic, DOWN, buff=0.15)
        rule = VGroup(
            label(r"its behaviour, \ decoded \ (Racheline, \ 2024):", font_size=22, color=GREY_A),
            MathTex(r"h \leftarrow 8,\quad c \leftarrow 0", font_size=32, color=DATA),
            MathTex(r"c \leftarrow c + \begin{cases} +2 & h \text{ even} \\ -1 & h \text{ odd} \end{cases}", font_size=32,
                    color=CTRL),
            MathTex(r"h \leftarrow h + \lfloor h/2 \rfloor", font_size=32, color=DATA),
            MathTex(r"\text{halts} \iff c = -1", font_size=32, color=LIMIT),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.25).move_to(RIGHT * 4.6 + UP * 0.3)
        with self.voiceover(
            
            "Six states can't be settled the same way, because of machines like this one. <bookmark mark='a'/> "
            "It's called Antihydra. It has six states and one missing entry, which would halt it. Someone who "
            "goes by mxdys found it in June 2024. <bookmark mark='b'/> We ran it for a hundred million steps. It "
            "hasn't halted, and its tape has grown to fourteen thousand cells. <bookmark mark='c'/> Racheline "
            "worked out what it is doing. It keeps a number h, which starts at eight, and a counter, which starts "
            "at zero. Each round, if h is even, the counter goes up two. If h is odd, it goes down one. Then h "
            "grows by half of itself, rounded down. The machine halts exactly when the counter reaches minus one. "
            "Rounds get longer and longer, so our hundred million steps are only about twenty of them."
        ) as vo:
            self.play(FadeIn(head))
            vo.wait_until("a")
            self.play(LaggedStart(*[FadeIn(r) for r in tab], lag_ratio=0.15), run_time=2.0)
            vo.wait_until("b")
            self.play(FadeIn(pic), Create(pf), FadeIn(pl))
            self.play(FadeIn(runs))
            vo.wait_until("c")
            self.play(LaggedStart(*[FadeIn(r, shift=UP * 0.1) for r in rule], lag_ratio=0.35), run_time=3.0)
        self.wait(0.3)
        self.clear_scene()

    # ------------------------------------------------------------------
    def walk(self):
        f = load("frontier")
        head = label(r"A million rounds", font_size=36).to_edge(UP, buff=0.3)
        first = VGroup()
        hdr = VGroup(*[MathTex(t, font_size=24, color=GREY_B) for t in ("h", r"\text{parity}", "c")])
        for j, m in enumerate(hdr):
            m.move_to([-5.6 + 1.3 * j, 2.4, 0])
        first.add(hdr)
        for i, (h, par, c) in enumerate(f["first"][:10]):
            y = 2.0 - 0.36 * i
            first.add(VGroup(MathTex(str(h), font_size=22, color=DATA).move_to([-5.6, y, 0]),
                             MathTex(r"\text{odd}" if par else r"\text{even}", font_size=22,
                                     color=NO if par else YES).move_to([-4.3, y, 0]),
                             MathTex(str(c), font_size=22, color=CTRL).move_to([-3.0, y, 0])))
        path = np.array(f["c_path"], float)
        n = f["iterations"]
        xs = np.arange(1, len(path) + 1) * 1000
        dev = path - xs / 2
        ax = Axes(x_range=[0, n, n // 4], y_range=[-3000, 3000, 1000], x_length=6.4, y_length=4.2, tips=False,
                  axis_config={"color": GREY_C, "font_size": 16}).move_to(RIGHT * 2.4 + DOWN * 0.2)
        xt = VGroup(*[label(t, font_size=16, color=GREY_B).next_to(ax.c2p(x, -3000), DOWN, buff=0.12)
                      for x, t in ((n // 2, r"500{,}000"), (n, r"1{,}000{,}000"))])
        yt = VGroup(*[label(t, font_size=16, color=GREY_B).next_to(ax.c2p(0, y), LEFT, buff=0.12)
                      for y, t in ((-2000, r"$-2{,}000$"), (0, r"0"), (2000, r"2{,}000"))])
        xl = note(r"rounds $n$", font_size=18).next_to(xt, DOWN, buff=0.05)
        yl = note(r"$c - n/2$: \ the counter, \ minus a fair coin's average", font_size=18).next_to(ax, UP, buff=0.1
                                                                                            ).align_to(ax, LEFT)
        curve = VMobject(color=CTRL, stroke_width=2.5).set_points_as_corners(
            [ax.c2p(x, y) for x, y in zip(xs[::2], dev[::2])])
        band = VGroup(*[VMobject(color=GREY_B, stroke_width=1.5).set_points_as_corners(
            [ax.c2p(x, sgn * 1.5 * np.sqrt(x)) for x in np.linspace(1, n, 120)]) for sgn in (1, -1)])
        band = VGroup(*[DashedVMobject(b, num_dashes=50) for b in band])
        dl = label(r"$\pm 1.5\sqrt{n}$: \ a random walk's typical wobble", font_size=18, color=GREY_B).next_to(
            ax.c2p(n * 0.5, 1.5 * np.sqrt(n * 0.5)), UP, buff=0.25)
        res = label(rf"after ${fmt(n)}$ rounds: \ $c = {fmt(f['c_final'])}$, \ even {100 * f['even_final']:.2f}\% of "
                    rf"the time; \ $h$ has ${fmt(f['h_bits'])}$ bits", font_size=20, color=COST).to_edge(DOWN, buff=0.3)
        with self.voiceover(
            "Simulating the rule instead of the machine, a million rounds take half a minute. <bookmark mark='a'/> "
            "Here are the first ten: eight, twelve, eighteen, twenty-seven, forty. Even, even, even, odd. The counter "
            "climbs. <bookmark mark='b'/> If h were even half the time, the counter would rise by half a step per round "
            "on average. So plot what is left when that average is taken away. Over a million rounds the remainder "
            "wanders like a random walk, inside the dashed band where a fair coin's walk usually stays. "
            "<bookmark mark='c'/> After a million rounds the counter stands at nearly half a million, h is even "
            "forty-nine point nine five percent of the time, and h itself has grown to five hundred and eighty-five "
            "thousand bits. Antihydra halts only if, somewhere ahead, odd numbers come so often that this lead is "
            "wiped out."
        ) as vo:
            self.play(FadeIn(head))
            self.play(LaggedStart(*[FadeIn(r) for r in first], lag_ratio=0.12), run_time=2.5)
            vo.wait_until("b")
            self.play(Create(ax), FadeIn(xt), FadeIn(yt), FadeIn(xl), FadeIn(yl))
            self.play(Create(band), FadeIn(dl))
            self.play(Create(curve), run_time=3.0)
            vo.wait_until("c")
            self.play(FadeIn(res))
        self.wait(0.3)
        self.clear_scene()

    # ------------------------------------------------------------------
    def odds(self):
        f = load("frontier")
        head = label(r"If the parities were coin tosses", font_size=36).to_edge(UP, buff=0.35)
        steps = VGroup(
            MathTex(r"q = P(\text{the counter ever falls by one})", font_size=32, color=GREY_A),
            MathTex(r"q = \tfrac12 \cdot 1 \;+\; \tfrac12 \cdot q^3", font_size=36, color=CTRL),
            MathTex(r"q^3 - 2q + 1 = (q - 1)(q^2 + q - 1) = 0", font_size=36, color=CTRL),
            MathTex(r"q = \frac{\sqrt5 - 1}{2} = \frac{1}{\varphi} \approx 0.618", font_size=40, color=HEAD),
            MathTex(rf"P(\text{{halt}} \mid c) = q^{{\,c+1}} \approx 10^{{-{fmt(round(-f['log10_p']))}}}", font_size=40,
                    color=LIMIT),
        ).arrange(DOWN, buff=0.3).move_to(UP * 0.3)
        why = VGroup(
            label(r"down one step: \ immediately, \ probability $\tfrac12$; \ or up two, \ and then down three", font_size=20,
                  color=GREY_B),
            label(r"but the parities of $h$ are not random, \ they are determined: \ proving they behave like coins \\ "
                  r"is a problem of the family of Collatz's, \ and of Mahler's $3/2$ problem \ (1968), \ all open",
                  font_size=22, color=GREY_A),
        ).arrange(DOWN, buff=0.18).to_edge(DOWN, buff=0.35)
        with self.voiceover(
            
            "How likely is that? Pretend that odd and even are fair coin tosses. Let q be the chance that the "
            "counter ever falls by one below where it stands. <bookmark mark='a'/> Half the time, the first toss "
            "takes it down at once. Otherwise it goes up two, and then it must fall three times, each with chance "
            "q. So q equals a half, plus a half q cubed. <bookmark mark='b'/> Solve that, and q is about zero "
            "point six one eight. It's one over the golden ratio. <bookmark mark='c'/> From a counter at c, it "
            "must fall c plus one times. After our million rounds, the chance of that is ten to the minus one "
            "hundred and four thousand. <bookmark mark='d'/> So Antihydra almost certainly never halts. But these "
            "aren't coin tosses. Arithmetic fixes every one of them, and nobody can prove that they behave like "
            "coins. It's a relative of the Collatz conjecture, which is also open. Until somebody does, BB(6) is "
            "unknown."
        ) as vo:
            self.play(FadeIn(head), FadeIn(steps[0]))
            vo.wait_until("a")
            self.play(Write(steps[1]), FadeIn(why[0]))
            vo.wait_until("b")
            self.play(Write(steps[2]))
            self.play(Write(steps[3]))
            vo.wait_until("c")
            self.play(Write(steps[4]))
            vo.wait_until("d")
            self.play(FadeIn(why[1]))
        self.wait(0.3)
        self.clear_scene()

    # ------------------------------------------------------------------
    def zfc(self):
        f = load("frontier")
        head = label(r"Where proof itself runs out", font_size=36).to_edge(UP, buff=0.3)
        ax = Axes(x_range=[2015, 2026, 2], y_range=[2, 4, 1], x_length=5.4, y_length=3.8, tips=False,
                  axis_config={"color": GREY_C, "font_size": 16}).move_to(LEFT * 3.2 + DOWN * 0.2)
        ax.x_axis.add_numbers([2016, 2018, 2020, 2022, 2024], font_size=16, num_decimal_places=0, group_with_commas=False)
        yt = VGroup(*[label(t, font_size=16, color=GREY_B).next_to(ax.c2p(2015, v), LEFT, buff=0.1)
                      for v, t in ((2, r"100"), (3, r"1{,}000"), (4, r"10{,}000"))])
        yl = note(r"states \ (log scale)", font_size=18).next_to(ax, UP, buff=0.1).align_to(ax, LEFT)
        pts = [ax.c2p(y, np.log10(s)) for y, s, _ in f["zfc"]]
        line = VMobject(color=LIMIT, stroke_width=3).set_points_as_corners(pts)
        dots = VGroup(*[Dot(p, color=LIMIT, radius=0.07) for p in pts])
        dirs = [RIGHT, UP, RIGHT, DOWN]
        tags = VGroup(*[label(rf"{fmt(s)} \ ({w})", font_size=18, color=GREY_A).next_to(p, d, buff=0.12)
                        for (y, s, w), p, d in zip(f["zfc"], pts, dirs)])
        side = VGroup(
            flush(r"a machine that halts \ iff \ ZFC is inconsistent: \\ ZFC cannot prove it runs forever \ (G\"odel, "
                  r"Part 25)", font_size=20, color=GREY_A),
            flush(r"so BB(432) can never be determined in ZFC, \\ if the 2025 construction checks out \ (it is not yet "
                  r"formally verified)", font_size=20, color=LIMIT),
            flush(r"BB(5) is known; \ somewhere between 6 and 432 \\ the values become unknowable: \ where?",
                  font_size=22, color=HEAD),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.35).to_edge(RIGHT, buff=0.25).shift(UP * 0.2)
        with self.voiceover(
            
            "Somewhere above six states, it stops being hard to know and becomes impossible. <bookmark mark='a'/> "
            "Build a Turing machine that searches every proof from the axioms of set theory, and halts if it "
            "finds a contradiction. If the axioms are consistent, it never halts. But by Gödel's theorem, the "
            "axioms can't prove that. So they can't settle the busy beaver for a machine of that size. <bookmark "
            "mark='b'/> In 2016 Adam Yedidia and Scott Aaronson built such a machine with seven thousand nine "
            "hundred and ten states. Others have shrunk it since: to six hundred and thirty-six in 2024, and four "
            "hundred and thirty-two in 2025, though the newest ones haven't been formally verified. <bookmark "
            "mark='c'/> So the busy beaver is known up to five, unknown at six, and unknowable by 432. Nobody can "
            "say exactly where the line falls."
        ) as vo:
            self.play(FadeIn(head), Create(ax), FadeIn(yt), FadeIn(yl))
            vo.wait_until("a")
            self.play(FadeIn(side[0]))
            vo.wait_until("b")
            self.play(Create(line), LaggedStart(*[FadeIn(d) for d in dots], lag_ratio=0.3),
                      LaggedStart(*[FadeIn(t) for t in tags], lag_ratio=0.3), run_time=2.5)
            self.play(FadeIn(side[1]))
            vo.wait_until("c")
            self.play(FadeIn(side[2]))
        self.wait(0.3)
        self.clear_scene()
