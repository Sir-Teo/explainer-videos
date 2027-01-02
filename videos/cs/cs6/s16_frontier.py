from __future__ import annotations

import numpy as np

from explainer import storyboard as B
from explainer.boards import picture
from explainer.industry import draw as D
from explainer.cs import pics as pix
from explainer.cs import *  # noqa: F403
from videos.cs.cs6.common import (BG, CODE, COST, CTRL, DATA, FUNC, HEAD, HIST, INF, LIMIT, NO, PART, YES, box, fmt, load,
                                  say)


class Frontier(WatchScene):
    """The research tier (videos/cs/SYLLABUS.md 1.1): how good is the random co-simulation this part relied on?
    Mutation analysis on the emulator; coverage-guided CPU fuzzing; formal specifications and verified processors."""

    def construct(self):
        self.card()
        self.way_in()
        self.mutants()
        self.odds()
        self.fuzzing()

    def way_in(self):
        with self.voiceover(
            "How good is a proofreader? They hand back your page and say they found nothing. <bookmark mark='a'/> "
            "Is the page perfect, or were they half asleep? <bookmark mark='b'/> Here's a way to find out. Hide "
            "ten mistakes in a page yourself, and give them that. If they find nine, you can begin to trust them. "
            "<bookmark mark='c'/> So before we believe the tests that say our processor works, let's hide some "
            "bugs and see what they catch."
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(B.row(D.person(2.2), B.pic('clipboard', 2.5), pix.tick(1.2), buff=0.8), r"nothing wrong here"),
                B.Panel(B.row(B.pic('clipboard', 2.5), B.say_(r'?', '#FFD166', 150), buff=0.9), r"perfect, or half asleep?"),
                B.Panel(B.row(B.pic('clipboard', 2.5), B.say_(r'10', '#FF7A7A', 130), B.arrow(), B.say_(r'9', '#4CD98A', 150), buff=0.7), r"hide ten, and count"),
                B.Panel(B.row(B.pic('bug', 2.0), B.arrow(), D.chip(2.3), D.magnifier(1.1), buff=0.6), r"now hide some in a processor"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(15, r"Frontier: \ is the processor right?", r"How much can random tests prove?", lit=(1994, 2017, 2024), part=PART, extra=((1994, r"the Pentium FDIV bug, found by hand"), (2017, r"Kami: a verified RISC-V core"),
                                   (2024, r"Cascade: 37 CPU bugs")), said="Chapter fifteen. Frontier: is the processor right?")

    # ------------------------------------------------------------------
    def mutants(self):
        d = load("mutants")
        head = label(r"Plant a bug, \ and count the programs that catch it", font_size=34).to_edge(UP, buff=0.3)
        sub = label(rf"one bug at a time in a copy of the emulator; \ ${fmt(d['programs'])}$ random programs \\ (the "
                    r"generator extended with multiply and divide; emulator study)", font_size=20,
                    color=GREY_B).next_to(head, DOWN, buff=0.15)
        rows = VGroup()
        for k, r in enumerate(d["rows"]):
            y = 1.6 - 0.46 * k
            v = r["rate"]
            w = 5.6 * v / max(x["rate"] for x in d["rows"])
            col = YES if v > 0.05 else (HEAD if v > 0 else LIMIT)
            bar = Rectangle(width=max(w, 0.03), height=0.32, stroke_width=0, fill_color=col,
                            fill_opacity=0.8).move_to([0.6 + w / 2, y, 0])
            name = r["bug"].replace("-2^31", r"$-2^{31}$").replace("by -1", r"by $-1$")
            rows.add(VGroup(label(name, font_size=19, color=GREY_A).next_to([0.45, y, 0], LEFT, buff=0.1),
                            bar, label(rf"{100 * v:.2f}\%" if v else r"0 / 2,000", font_size=19,
                                       color=col).next_to(bar, RIGHT, buff=0.12)))
        cap = note(r"share of programs whose final registers, \ memory or output differ", font_size=18).to_edge(
            DOWN, buff=0.35)
        top = d["rows"][[r["rate"] for r in d["rows"]].index(max(r["rate"] for r in d["rows"]))]
        with self.voiceover(
            
            "We trusted random programs to tell us that the gates were right. Was that wise? <bookmark mark='a'/> "
            "Put one bug into a copy of the emulator. Run two thousand random programs on it, and count how many "
            "go wrong. This time the programs can multiply and divide too. <bookmark mark='b'/> Some bugs are "
            "caught almost at once. A store that spills into the next byte ruins two programs out of three. "
            "<bookmark mark='c'/> Others hide well. A byte load that forgets its sign shows up in only one "
            "program in four hundred, because memory is mostly zeros. <bookmark mark='d'/> And one bug was never "
            "caught at all. Divide the most negative number by minus one, and the answer doesn't fit in "
            "thirty-two bits. It's the only division that overflows, and none of our two thousand programs "
            "exposed the bug. That doesn't tell us how rare it really is, only that we missed it. And all this "
            "tests the emulator, not a divider made of gates."
        ) as vo:
            self.play(FadeIn(head), FadeIn(sub), FadeIn(rows[:5]))
            self.play(FadeIn(cap))
            vo.wait_until("a")
            vo.wait_until("b")
            self.play(Indicate(rows[:5], color=YES, scale_factor=1.02), run_time=2.0)
            vo.wait_until("c")
            self.play(LaggedStart(*[FadeIn(r) for r in rows[5:8]], lag_ratio=0.3), run_time=1.5)
            vo.wait_until("d")
            self.play(FadeIn(rows[8]))
            self.play(Indicate(rows[8][0], color=LIMIT))
        self.wait(0.3)
        self.clear_scene()

    # ------------------------------------------------------------------
    def odds(self):
        self.ask(r"Each random test catches a bug one time in a thousand. \\ Tests for a 99\% chance of seeing it?",
                 [r"about 100", r"about 4{,}600", r"about a million"], 1,
                 say="Each random test has a one in a thousand chance of catching a bug. How many tests give a ninety-nine "
                     "percent chance of seeing it?",
                 reveal="About four thousand six hundred, if the tests really are independent.")
        d = load("mutants")
        head = label(r"How many programs are enough?", font_size=36).to_edge(UP, buff=0.3)
        ax = Axes(x_range=[0, 6, 1], y_range=[0, 1, 0.25], x_length=6.6, y_length=3.8, tips=False,
                  axis_config={"color": GREY_C, "font_size": 16}).move_to(LEFT * 2.2 + DOWN * 0.4)
        xt = VGroup(*[MathTex(rf"10^{{{k}}}", font_size=20, color=GREY_B).next_to(ax.c2p(k, 0), DOWN, buff=0.12)
                      for k in range(0, 7, 2)])
        yt = VGroup(*[label(t, font_size=16, color=GREY_B).next_to(ax.c2p(0, v), LEFT, buff=0.1)
                      for v, t in ((0.5, r"50\%"), (1, r"100\%"))])
        xl = note(r"random programs run", font_size=18).next_to(xt, DOWN, buff=0.08)
        yl = note(r"chance the bug has been caught", font_size=18).next_to(ax, UP, buff=0.1).align_to(ax, LEFT)
        pick = [r for r in d["rows"] if r["bug"] in ("sb also writes the next byte", "sltu: equal counts as less",
                                                     "lb forgets the sign")]
        cols = [YES, DATA, HEAD]
        curves, tags = VGroup(), VGroup()
        xs = np.linspace(0, 6, 120)
        for j, (r, c) in enumerate(zip(pick, cols)):
            ys = 1 - (1 - r["rate"]) ** (10 ** xs)
            curves.add(VMobject(color=c, stroke_width=3).set_points_as_corners([ax.c2p(x, y) for x, y in zip(xs, ys)]))
            x50 = np.log10(np.log(0.5) / np.log(1 - r["rate"]))
            # A common bug reaches 50% before the plotted domain begins.
            # Keep its label inside the plot, clear of the 50% axis tick.
            tags.add(label(r["bug"], font_size=16, color=c).next_to(ax.c2p(max(0.25, x50), 0.5), RIGHT, buff=0.15).shift(
                DOWN * 0.32 * j))
        div_r = 2.0 ** -32
        ys = 1 - (1 - div_r) ** (10 ** xs)
        divc = VMobject(color=LIMIT, stroke_width=3).set_points_as_corners([ax.c2p(x, y) for x, y in zip(xs, ys)])
        divl = label("illustration only: \\ $r=2^{-32}$ \\\\ per independent test", font_size=16, color=LIMIT).next_to(
            ax.c2p(6, 0.02), UP + LEFT, buff=0.1)
        eq = MathTex(r"P(\text{caught in } N) = 1 - (1 - r)^{N}", font_size=27, color=GREY_A).to_edge(RIGHT, buff=0.5
                                                                                                    ).shift(UP * 1.4)
        side = VGroup(
            flush("assumption: \\ independent tests, \\ fixed true rate $r$ \\\\ observed rates are illustrative estimates", font_size=20,
                  color=HIST),
            flush("uniform independent 32-bit pair: \\ $P=2^{-64}$ \\\\ divisor fixed at $-1$: \\ $P=2^{-32}$", font_size=20, color=NO),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.3).next_to(eq, DOWN, buff=0.35).align_to(eq, LEFT)
        probe = VGroup(
            label(r"directed boundary test", font_size=21, color=HEAD),
            MathTex(r"(-2^{31})\div(-1)", font_size=28, color=HEAD),
            flush(r"correct wrapped quotient: $-2^{31}$ \\ planted mutant: $0$", font_size=20, color=GREY_A),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.18).next_to(side, DOWN, buff=0.35).align_to(side, LEFT)
        # Keep the right-hand notes inside the frame in both languages.
        VGroup(eq, side, probe).shift(LEFT * 0.45)
        with self.voiceover(
            
            "How many programs would be enough? <bookmark mark='a'/> If every test has the same small chance of "
            "hitting a bug, and the tests don't depend on each other, this formula gives the chance that at least "
            "one of them does. Ours aren't quite like that, so treat these curves as a picture. <bookmark "
            "mark='b'/> The common bugs fall within a handful of programs, and the shy byte-load bug within a few "
            "hundred. <bookmark mark='c'/> The faint curve is a bug that only one test in four billion would hit. "
            "And if you pick both numbers of a division at random, the overflow is rarer still: one chance in two "
            "to the sixty-four. You could test for ever. Testing finds bugs. It can't prove that there are none. "
            "<bookmark mark='d'/> But one test, chosen by somebody who thought about it, finds this one straight "
            "away. Put in the awkward pair on purpose, and the faulty divider answers zero. Four billion random "
            "tries, or one good idea."
        ) as vo:
            self.play(FadeIn(head), Create(ax), FadeIn(xt), FadeIn(yt), FadeIn(xl), FadeIn(yl), Write(eq))
            vo.wait_until("a")
            vo.wait_until("b")
            self.play(LaggedStart(*[Create(c) for c in curves], lag_ratio=0.3), FadeIn(tags), run_time=2.5)
            vo.wait_until("c")
            self.play(Create(divc), FadeIn(divl), FadeIn(side[0]))
            vo.wait_until("d")
            self.play(FadeIn(side[1]), FadeIn(probe))
        self.wait(0.3)
        self.clear_scene()

    # ------------------------------------------------------------------
    def fuzzing(self):
        head = label("CPU fuzzing: \\ feedback and better programs", font_size=36).to_edge(UP, buff=0.3)
        loop = VGroup(*[box(2.6, 0.8, rf"\text{{{t}}}", c, 22) for t, c in (("generate a program", DATA),
                                                                          ("run on RTL and model", CTRL),
                                                                          ("measure coverage", HEAD),
                                                                          ("keep what was new", YES))])
        for k, b in enumerate(loop):
            b.move_to([-3.6 + 2.4 * (k % 2) * 1.0 + (0 if k < 2 else 0), 1.4 - 1.3 * (k // 2), 0])
        loop[0].move_to([-4.2, 1.5, 0])
        loop[1].move_to([-0.8, 1.5, 0])
        loop[2].move_to([-0.8, 0.0, 0])
        loop[3].move_to([-4.2, 0.0, 0])
        arrows = VGroup(*[Arrow(loop[i].get_right() if i == 0 else loop[i].get_bottom() if i == 1 else
                                loop[i].get_left() if i == 2 else loop[i].get_top(),
                                loop[(i + 1) % 4].get_left() if i == 0 else loop[(i + 1) % 4].get_top() if i == 1 else
                                loop[(i + 1) % 4].get_right() if i == 2 else loop[(i + 1) % 4].get_bottom(),
                                buff=0.1, color=GREY_B, stroke_width=3) for i in range(4)])
        facts = VGroup(
            flush(r"coverage: \ which states of the hardware's control logic \\ the tests have reached", font_size=20,
                  color=GREY_A),
            flush(r"DifuzzRTL \ (Hur et al., \ 2021): \ register coverage, \\ new bugs in open RISC-V cores", font_size=20,
                  color=GREY_A),
            flush(r"Cascade \ (Solt, Ceesay-Seitz and Razavi, \ 2024): \\ long programs with entangled control and data "
                  r"flow; \\ 37 new bugs in 5 of 6 RISC-V CPUs tested", font_size=20, color=YES),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.3).to_edge(RIGHT, buff=0.3).shift(UP * 0.4)
        foot = label("boundary inputs and coverage goals can help; \\ no time-to-discovery guarantee", font_size=20, color=HEAD).to_edge(DOWN, buff=0.4)
        with self.voiceover(
            
            "Nobody gives up on random tests, though. They steer them. <bookmark mark='a'/> A fuzzer makes up a "
            "program, runs it on the new design and on a trusted model, and watches which corners of the control "
            "logic it got into. If a program reaches somewhere new, keep it, and change it a little. So the "
            "search creeps towards places nobody has looked. <bookmark mark='b'/> In 2021 a tool called DifuzzRTL "
            "worked like this, and it found new bugs in open RISC-V processors. <bookmark mark='c'/> In 2024 "
            "another one, Cascade, wrote long, tangled programs instead. It found thirty-seven new bugs, in five "
            "of the six processors it tried. <bookmark mark='d'/> None of this promises that you'll find the next "
            "bug by Friday. But steering, and better programs, both help."
        ) as vo:
            self.play(FadeIn(head))
            self.play(LaggedStart(*[FadeIn(b) for b in loop], lag_ratio=0.2), LaggedStart(*[GrowArrow(a) for a in arrows],
                                                                                      lag_ratio=0.2), run_time=2.5)
            vo.wait_until("a")
            self.play(FadeIn(facts[0]))
            vo.wait_until("b")
            self.play(FadeIn(facts[1]))
            vo.wait_until("c")
            self.play(FadeIn(facts[2]))
            vo.wait_until("d")
            self.play(FadeIn(foot))
        self.wait(0.3)
        self.clear_scene()
