from __future__ import annotations

import math

from explainer import storyboard as B
from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs30.common import (BG, CTRL, DATA, HEAD, LAM, NO, PART, YES, grid_table, load, mono)


class Toolkit(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.clock()
        self.euclid()
        self.squaring()

    def way_in(self):
        with self.voiceover(
            "Today is a Monday. What day will it be in a thousand days? Nobody counts that on their fingers. "
            "<bookmark mark='a'/> Weeks don't matter, because a week later it's Monday again. So throw them all "
            "away. <bookmark mark='b'/> A hundred and forty-two weeks are gone, and there are six days left. It's "
            "a Sunday. <bookmark mark='c'/> A big number turned into a tiny one, and the answer is still right. "
            "That trick makes the next hour possible."
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(picture("calendar > ?"), r"in a thousand days?"),
                B.Panel(B.crossed(B.pic("calendar",2.8)), r"whole weeks do not matter"),
                B.Panel(B.say_(r"$1000 = 142 \times 7 + 6$","#4ADE80",120), r"only six days count"),
                B.Panel(B.row(B.say_("1000","#9CA3AF",130),B.arrow(),B.say_("6","#FFD166",170),buff=0.6), r"small, and still right"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(2, r"The toolkit: \ modular arithmetic", r"How do you compute with numbers of 600 digits?", lit=(1801,), extra=((1801, r"Gauss's \textit{Disquisitiones}"),), part=PART, said="Chapter two. The toolkit: modular arithmetic.")

    def clock(self):
        head = label(r"Arithmetic on a clock", font_size=34).to_edge(UP, buff=0.3)
        n = 12
        c0 = np.array([-3.6, 0.2, 0])
        R = 2.0
        ring = Circle(radius=R, color=GREY_D, stroke_width=2).move_to(c0)
        nums = VGroup(*[mono(str(i), 22, WHITE).move_to(c0 + 1.15 * R * np.array([math.sin(2 * math.pi * i / n),
                                                                                math.cos(2 * math.pi * i / n), 0]))
                        for i in range(n)])
        ticks = VGroup(*[Dot(c0 + R * np.array([math.sin(2 * math.pi * i / n), math.cos(2 * math.pi * i / n), 0]),
                             radius=0.06, color=GREY_B) for i in range(n)])
        hand = Arrow(c0, c0 + 0.85 * R * np.array([math.sin(2 * math.pi * 9 / n), math.cos(2 * math.pi * 9 / n), 0]),
                     buff=0, color=HEAD, stroke_width=4)
        hand2 = Arrow(c0, c0 + 0.85 * R * np.array([math.sin(2 * math.pi * 4 / n), math.cos(2 * math.pi * 4 / n), 0]),
                      buff=0, color=YES, stroke_width=4)
        notes = VGroup(
            label(r"$9 + 7 = 16 \equiv 4 \pmod{12}$", font_size=26, color=YES),
            flush(r"keep only the remainder: \\ numbers never grow past $n$", font_size=22, color=WHITE),
            flush(r"$+$, \ $-$, \ $\times$ all work; \ division by $a$ \\ needs an inverse: \ $a \cdot a^{-1} \equiv 1$",
                  font_size=22, color=HEAD),
            flush(r"$a^{-1}$ exists exactly when $\gcd(a, n) = 1$: \\ $5 \cdot 5 = 25 \equiv 1$, \ but $4$ has none "
                  r"mod 12", font_size=22, color=DATA),
            label(r"Gauss \ (1801), \ \textit{Disquisitiones Arithmeticae}", font_size=20, color=GREY_A),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.35).move_to([2.6, 0.2, 0])
        with self.voiceover(
            
            "We'll be using numbers hundreds of digits long, but always on a clock. <bookmark mark='a'/> On a "
            "clock with twelve hours, nine plus seven is four. You keep what's left after taking away the "
            "twelves, so no number ever gets too big. <bookmark mark='b'/> Adding, taking away and multiplying "
            "are easy. Dividing is the question. To divide by five you need a partner for it: a number that gives "
            "one when you multiply them. <bookmark mark='c'/> Five times five is twenty-five, and on this clock "
            "that's one. So five is its own partner. But four hasn't got one, because four and twelve have a "
            "factor in common. <bookmark mark='d'/> Gauss wrote all this down in 1801. To find partners quickly, "
            "we need something two thousand years older."
        ) as vo:
            self.play(FadeIn(head), Create(ring), FadeIn(ticks), FadeIn(nums))
            vo.wait_until("a")
            self.play(GrowArrow(hand))
            self.play(Transform(hand, hand2), FadeIn(notes[0]))
            self.play(FadeIn(notes[1]))
            vo.wait_until("b")
            self.play(FadeIn(notes[2]))
            vo.wait_until("c")
            self.play(FadeIn(notes[3]))
            vo.wait_until("d")
            self.play(FadeIn(notes[4]))
        self.wait(0.3)
        self.clear_scene()

    def euclid(self):
        d = load("euclid")
        head = label(r"Euclid, \ extended", font_size=34).to_edge(UP, buff=0.3)
        tr = d["trace"]
        # each remainder r_i with coefficients x_i, y_i such that 240 x_i + 46 y_i = r_i
        seqr = [240, 46] + [r["next"] for r in tr]
        xs, ys = [1, 0], [0, 1]
        qs = []
        for i in range(len(tr)):
            q = seqr[i] // seqr[i + 1]
            qs.append(q)
            xs.append(xs[-2] - q * xs[-1])
            ys.append(ys[-2] - q * ys[-1])
        body = [[str(seqr[i]), "" if i < 2 else str(qs[i - 2]), str(xs[i]), str(ys[i]),
                 rf"$240 \cdot ({xs[i]}) + 46 \cdot ({ys[i]})$"] for i in range(len(seqr) - 1)]
        tab = grid_table([r"remainder", r"quotient", r"$x$", r"$y$", r"check"], body,
                         widths=[1.6, 1.4, 1.0, 1.0, 4.4], row_h=0.48, font_size=21, mono_cols=(0, 1, 2, 3))
        tab.next_to(head, DOWN, buff=0.45)
        last = tab.cells[len(body)]
        ring = SurroundingRectangle(VGroup(*last), color=YES, buff=0.06)
        g, x, y = d["g"]
        lines = VGroup(
            label(r"divide, keep the remainder, repeat: \ $\gcd(240, 46) = 2$ \ (Euclid, \ c.\ 300 BC)", font_size=21,
                  color=WHITE),
            label(r"carry the coefficients along: \ every remainder is $240x + 46y$", font_size=21, color=DATA),
            label(rf"so $240 \cdot ({x}) + 46 \cdot {y} = {g}$: \ \textbf{{B\'ezout}}", font_size=21, color=YES),
            label(rf"when $\gcd(a, n) = 1$, \ the same gives $a^{{-1}}$: \ $17^{{-1}} \bmod 3120 = {d['inv']}$ \ "
                  r"(chapter 5's RSA key)", font_size=21, color=HEAD),
            label(r"steps $\approx$ the number of digits: \ fast for 600-digit numbers", font_size=21, color=GREY_A),
        ).arrange(DOWN, buff=0.15).to_edge(DOWN, buff=0.3)
        with self.voiceover(
            
            
            "It's in Euclid, from about 300 BC: a way to find the biggest number that divides two others. "
            "<bookmark mark='a'/> Take two hundred and forty and forty-six. Divide, and keep what's left, ten. "
            "Divide forty-six by that, and go on until nothing is left. The last one before zero was two, so two "
            "it is. <bookmark mark='b'/> Now keep a note, as you go, of how you made each number out of the first "
            "two. <bookmark mark='c'/> At the end the note says: nine times two hundred and forty taken away from "
            "forty-seven times forty-six leaves two. <bookmark mark='d'/> When that last number is one, your note "
            "hands you the partner. For seventeen, on a clock with three thousand one hundred and twenty hours, "
            "it's two thousand seven hundred and fifty-three. <bookmark mark='e'/> It takes only about as many "
            "steps as the number has digits. So even six hundred digits take no time."
        ) as vo:
            self.play(FadeIn(head), FadeIn(VGroup(*tab.cells[0])), FadeIn(tab.rule))
            vo.wait_until("a")
            self.play(LaggedStart(*[FadeIn(VGroup(*row[:2])) for row in tab.cells[1:]], lag_ratio=0.3),
                      FadeIn(lines[0]), run_time=2.5)
            vo.wait_until("b")
            self.play(LaggedStart(*[FadeIn(VGroup(*row[2:])) for row in tab.cells[1:]], lag_ratio=0.3),
                      FadeIn(lines[1]), run_time=2.5)
            vo.wait_until("c")
            self.play(Create(ring), FadeIn(lines[2]))
            vo.wait_until("d")
            self.play(FadeIn(lines[3]))
            vo.wait_until("e")
            self.play(FadeIn(lines[4]))
        self.wait(0.3)
        self.clear_scene()

    def squaring(self):
        self.ask(r"$3^{218} \bmod 1000$ by repeated squaring. \\ Multiplications needed:", [r"$217$",
                 r"about a dozen"], 1,
                 say="Three to the two hundred and eighteen, modulo a thousand. How many multiplications does repeated squaring need?",
                 reveal="About a dozen: one squaring per bit of the exponent, plus one multiply per one bit.")
        d = load("euclid")
        head = label(r"Powers by repeated squaring", font_size=34).to_edge(UP, buff=0.3)
        e = 218
        bits = bin(e)[2:]
        steps = d["pow"]
        cells = VGroup()
        for i, (b, v) in enumerate(steps):
            op = r"square, \ $\times 3$" if b else r"square"
            col = VGroup(mono(str(b), 30, YES if b else GREY_B), label(op, font_size=17, color=GREY_A),
                         mono(str(v), 24, WHITE)).arrange(DOWN, buff=0.18)
            cells.add(col)
        cells.arrange(RIGHT, buff=0.45).next_to(head, DOWN, buff=0.9)
        el = label(rf"$3^{{{e}}} \bmod 1000$: \ the exponent in binary is \texttt{{{bits}}}", font_size=24,
                   color=WHITE).next_to(cells, UP, buff=0.35)
        res = label(rf"$= {d['pow_value']}$: \ {len(steps)} squarings and {bits.count('1')} multiplications, \ not "
                    rf"{e - 1}", font_size=24, color=YES).next_to(cells, DOWN, buff=0.4)
        lines = VGroup(
            label(r"read the exponent's bits from the top: \ square every time, \ multiply by the base on a 1",
                  font_size=21, color=WHITE),
            label(rf"a 2048-bit exponent: \ about {d['big_mults']:,} multiplications \ (instead of $2^{{2048}}$)"
                  .replace(",", "{,}"), font_size=21, color=HEAD),
            label(r"Part 16 counted its steps; \ Part 20's primality test runs on it; \ chapter 9 does it on a curve",
                  font_size=21, color=GREY_A),
            label(r"so: \ inverses, \ powers and gcds of 600-digit numbers take milliseconds", font_size=21,
                  color=YES),
        ).arrange(DOWN, buff=0.16).to_edge(DOWN, buff=0.35)
        with self.voiceover(
            
            
            "The other tool is for huge powers. <bookmark mark='a'/> Say you want three multiplied by itself two "
            "hundred and eighteen times, and only the last three digits. Don't do it one by one. Write two "
            "hundred and eighteen in binary. <bookmark mark='b'/> Read it from the left. At each step, square "
            "what you've got. If you see a one, multiply by three as well. That's thirteen multiplications, and "
            "the answer is four hundred and eighty-nine. <bookmark mark='c'/> A power with two thousand bits "
            "needs about four thousand of them. <bookmark mark='d'/> You'll see this trick again on a curve. "
            "<bookmark mark='e'/> So now we can do sums with six hundred digits in milliseconds. What turns them "
            "into secrets is the way these numbers go round."
        ) as vo:
            self.play(FadeIn(head), FadeIn(el))
            vo.wait_until("b")
            self.play(LaggedStart(*[FadeIn(c, shift=DOWN * 0.1) for c in cells], lag_ratio=0.35), FadeIn(lines[0]),
                      run_time=3.0)
            self.play(FadeIn(res))
            vo.wait_until("c")
            self.play(FadeIn(lines[1]))
            vo.wait_until("d")
            self.play(FadeIn(lines[2]))
            vo.wait_until("e")
            self.play(FadeIn(lines[3]))
        self.wait(0.3)
        self.clear_scene()
