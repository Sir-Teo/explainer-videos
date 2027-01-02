from __future__ import annotations

from explainer import storyboard as B
from explainer.boards import picture
from explainer.industry import draw as D
from explainer.cs import *  # noqa: F403
from videos.cs.cs25.common import (fit_right, CTRL, DATA, HEAD, LAM, NO, PART, YES, load, mono, words)


class Omega(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.definition()
        self.ours()
        self.oracle()

    def way_in(self):
        with self.voiceover(
            "Toss a coin, again and again. Write a one for heads and a zero for tails, and hand the digits to a "
            "computer as a program. <bookmark mark='a'/> Mostly you'll get nonsense that stops at once, or never "
            "stops. <bookmark mark='b'/> But there's some chance that it stops, like the chance of rain. "
            "<bookmark mark='c'/> That chance is a number, as real as any other. And we'll never be able to write "
            "it down."
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(B.row(D.coin(0.9), B.arrow(), B.say_(r'0110...', '#FFD166', 110), B.arrow(), D.laptop(2.2), buff=0.5), r"a program made of coin tosses"),
                B.Panel(B.row(B.pic('stop_sign', 2.2), B.say_('or'), B.pic('repeat', 2.2), buff=0.7), r"stop, or run for ever"),
                B.Panel(picture("rain"), r"some chance, like rain"),
                B.Panel(B.row(B.say_(r'0.0000001...?', '#FF7A7A', 130)), r"a number nobody can write down"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(11, r"Chaitin's $\Omega$", r"What is the probability that a program halts?", lit=(1975,), extra=((1975, r"Chaitin"),), part=PART, said="Chapter eleven. Chaitin's Omega.")

    def definition(self):
        self.ask(r"Chaitin's $\Omega$ is a definite real number. \\ Can its digits be computed?", [r"yes",
                 r"only finitely many, ever"], 1,
                 say="Chaitin's Omega is a perfectly definite number. Can its digits be computed?",
                 reveal="Only finitely many, by any given theory. Knowing n bits would solve halting for programs of n bits.")
        head = label(r"The halting probability", font_size=34).to_edge(UP, buff=0.35)
        eq = MathTex(r"\Omega \;=\; \sum_{p \text{ halts}} 2^{-|p|}", font_size=48, color=HEAD).next_to(head, DOWN,
                                                                                                    buff=0.4)
        lines = VGroup(
            label('feed an optimal prefix-free machine an infinite fair coin stream; a halting prefix may never appear',
                  font_size=22, color=WHITE),
            label(r"the programs are \textbf{prefix-free} \ (none is the start of another), \ so the "
                  r"probabilities add to at most 1 \ (Kraft)", font_size=22, color=GREY_A),
            label(r"$\Omega$ is the chance the program you get eventually halts: \ a single real number between 0 "
                  r"and 1", font_size=22, color=DATA),
            label(r"it can be approached \textbf{from below}: \ run every program, \ add $2^{-|p|}$ each time one "
                  r"halts", font_size=22, color=YES),
            label('no uniform computable convergence modulus for arbitrary precision; particular finite prefixes may be certified', font_size=22, color=NO),
        ).arrange(DOWN, buff=0.28).next_to(eq, DOWN, buff=0.45)
        with self.voiceover(
            
            "Let's make that precise. <bookmark mark='a'/> Feed the machine coin tosses, one after another. At "
            "some point they may form a whole program that stops, or that may never happen. <bookmark mark='b'/> "
            "No program is the beginning of another one, so their chances never overlap, and they add up to one "
            "at most. <bookmark mark='c'/> The total is the chance that it stops: Omega, strictly between zero "
            "and one. <bookmark mark='d'/> You can creep up on it from below. Run all the programs side by side, "
            "and whenever one stops, add its chance. <bookmark mark='e'/> But you never know how close you are. A "
            "program that's still running might yet stop, and add its share."
        ) as vo:
            self.play(FadeIn(head), FadeIn(eq))
            for mk, ln in zip("abcde", lines):
                vo.wait_until(mk)
                self.play(FadeIn(ln, shift=UP * 0.1))
        self.wait(0.3)
        self.clear_scene()

    def ours(self):
        o = load("omega")
        head = label('An exactly classified FINITE SAMPLE, with sampling uncertainty', font_size=32).to_edge(UP, buff=0.3)
        rows = o["rows"]
        ax = Axes(x_range=[0, 11.5, 1], y_range=[0, 0.5, 0.1], x_length=5.4, y_length=4.0,
                  axis_config={"color": GREY_D, "include_numbers": False}).next_to(head, DOWN, buff=0.5).to_edge(
            LEFT, buff=1.2)
        xs = [np.log2(r["t"]) for r in rows]
        ys = [r["fraction"] for r in rows]
        pts = [ax.c2p(x, y) for x, y in zip(xs, ys)]
        path = VMobject(color=HEAD, stroke_width=3).set_points_as_corners(pts)
        dots = VGroup(*[Dot(p, radius=0.05, color=HEAD) for p in pts])
        xt = VGroup(*[label(str(r["t"]), font_size=15, color=GREY_A).next_to(ax.c2p(x, 0), DOWN, buff=0.1)
                      for x, r in zip(xs, rows) if r["t"] in (1, 4, 16, 64, 512, 2000)])
        yt = VGroup(*[label(f"{v:.1f}", font_size=15, color=GREY_A).next_to(ax.c2p(0, v), LEFT, buff=0.1)
                      for v in (0.1, 0.2, 0.3, 0.4, 0.5)])
        xl = label(r"step budget $t$ \ (log scale)", font_size=17, color=GREY_A).next_to(ax, DOWN, buff=0.45)
        yl = label(r"fraction halted", font_size=17, color=GREY_A).rotate(PI / 2).next_to(ax, LEFT, buff=0.55)
        final = rows[-1]["fraction"]
        asym = DashedLine(ax.c2p(0, final), ax.c2p(11.5, final), color=YES, stroke_width=1.5)
        al = label(rf"{final:.4f}", font_size=18, color=YES).next_to(asym, UP, buff=0.05).align_to(asym, RIGHT)
        r16 = next(r for r in rows if r["t"] == 16)["fraction"]
        notes = VGroup(
            flush(rf"{words(o['N'])} random 3-state machines \\ (each rule: \ a random write, \ move, \\ and next "
                  r"state or halt)", font_size=19, color=WHITE),
            label(rf"by 16 steps: \ {r16:.4f}; \ by 2,000: \ the same", font_size=19, color=HEAD),
            flush(rf"longest: {o['longest']} steps; iid Wilson 95\%: \\ {{}}[{o['wilson95'][0]:.3f}, {o['wilson95'][1]:.3f}]", font_size=19, color=GREY_A),
            flush('S(3)=21 classifies this SAMPLE; \\\\ 2251/5000 is not a population census',
                  font_size=19, color=YES),
            flush(r"for a universal machine there is \\ \textbf{no} such bound: \ that would be \\ the busy beaver of "
                  r"every size", font_size=19, color=NO),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.22).next_to(ax, RIGHT, buff=0.5).align_to(ax, UP)
        fit_right(notes)
        with self.voiceover(
            
            
            "On a small scale, we can measure it. <bookmark mark='a'/> We made five thousand tiny machines at "
            "random, with three states each. <bookmark mark='b'/> Two thousand, two hundred and fifty-one of them "
            "stopped. <bookmark mark='c'/> The slowest took eleven steps. <bookmark mark='d'/> How do we know the "
            "others never stop? Machines this small, if they stop at all, do so within twenty-one steps. That's "
            "been proved. <bookmark mark='e'/> For machines of every size, there's no such limit that anyone "
            "could compute."
        ) as vo:
            self.play(FadeIn(head), Create(ax), FadeIn(xt), FadeIn(yt), FadeIn(xl), FadeIn(yl), FadeIn(notes[0]))
            vo.wait_until("b")
            self.play(Create(path), LaggedStart(*[FadeIn(d) for d in dots], lag_ratio=0.15), run_time=2.5)
            self.play(Create(asym), FadeIn(al), FadeIn(notes[1]))
            vo.wait_until("c")
            self.play(FadeIn(notes[2]))
            vo.wait_until("d")
            self.play(FadeIn(notes[3]))
            vo.wait_until("e")
            self.play(FadeIn(notes[4]))
        self.wait(0.3)
        self.clear_scene()

    def oracle(self):
        head = label(r"The first $n$ bits of $\Omega$ decide every $n$-bit program", font_size=32).to_edge(UP,
                                                                                                   buff=0.35)
        bits = "0." + "0000001000000100000110001000011010001111110010111011101000010000"  # arXiv nlin/0112022
        bt = mono(r"Omega_U = " + bits + "...", 20, HEAD).next_to(head, DOWN, buff=0.4)
        btl = label(r"the first 64 bits of one universal machine's $\Omega$, \ as computed by Calude, \ Dinneen and "
                    r"Shu \ (2002)", font_size=18, color=GREY_A).next_to(bt, DOWN, buff=0.12)
        lines = VGroup(
            label('given $a=2^{-n}\\lfloor2^n\\Omega\\rfloor$: enumerate until partial sum $q_s\\ge a$', font_size=21, color=WHITE),
            label(r"any program of $\le n$ bits still running then \textbf{never halts}: \ its $2^{-n}$ would push "
                  r"the sum past $\Omega$", font_size=21, color=DATA),
            label('enough bits decide any fixed encoded program; required bit count depends on $U$ and the encoding',
                  font_size=21, color=YES),
            label('optimal PREFIX-FREE complexity: $K(\\Omega\\upharpoonright n)\\ge n-O(1)$; distinct from plain $C$', font_size=21,
                  color=HEAD),
            label('effective sound arithmetic $T$: finitely many bits; Solovay special $U$ requires ZFC soundness hypotheses', font_size=21, color=NO),
        ).arrange(DOWN, buff=0.27).next_to(btl, DOWN, buff=0.45)
        with self.voiceover(
            
            
            "Suppose somebody did tell you the digits of Omega. <bookmark mark='a'/> Here are the first "
            "sixty-four, in binary, for one particular machine. <bookmark mark='b'/> With the first n digits in "
            "hand, run all the programs side by side and add up the chances, until the sum reaches that number. "
            "<bookmark mark='c'/> Now look at any program of up to n bits that's still running. If it ever "
            "stopped, its share would push the sum too high. So it never will. <bookmark mark='d'/> With enough "
            "digits you could settle any one program, and with it some famous conjectures. <bookmark mark='e'/> "
            "So the digits of Omega can't be squeezed. Each one is news. <bookmark mark='f'/> And any sound "
            "system of axioms can work out only finitely many of them."
        ) as vo:
            self.play(FadeIn(head))
            vo.wait_until("a")
            self.play(FadeIn(bt), FadeIn(btl))
            for mk, ln in zip("bcdef", lines):
                vo.wait_until(mk)
                self.play(FadeIn(ln, shift=UP * 0.1))
        self.wait(0.3)
        self.clear_scene()
