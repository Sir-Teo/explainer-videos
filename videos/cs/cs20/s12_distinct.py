from __future__ import annotations

import math

from explainer import storyboard as B
from explainer.boards import picture
from explainer.industry import draw as D
from explainer.cs import *  # noqa: F403
from videos.cs.cs20.common import (CTRL, DATA, HEAD, LAM, NO, PART, YES, grid_table, load, mono, words)


class Distinct(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.zeros()
        self.registers()

    def way_in(self):
        with self.voiceover(
            "A game at a fair: toss a coin until it lands on heads, and count the tails. <bookmark mark='a'/> "
            "Somebody has been playing all day, and says the best run was ten tails in a row. <bookmark "
            "mark='b'/> You didn't watch. But you can guess how often they played: about a thousand times. "
            "<bookmark mark='c'/> One small number, and it knows how busy the day was."
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(B.row(*[D.coin(0.55, '#8B95A5') for _ in range(4)], D.coin(0.55), buff=0.25), r"tails until the first heads"),
                B.Panel(B.row(*[D.coin(0.4, '#8B95A5') for _ in range(10)], D.coin(0.4), buff=0.14), r"the record: ten in a row"),
                B.Panel(B.row(B.say_(r'10', '#FFD166', 110), B.arrow(), B.say_(r'$2^{10}\approx 1{,}000$', '#4CD98A', 110), buff=0.7), r"so about a thousand games"),
                B.Panel(picture("coin > crowd"), r"one number knows the crowd"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(11, r"Counting distinct things: \ HyperLogLog", r"How many different words, \ with small registers?", lit=(1985, 2007), extra=((1985, r"Flajolet--Martin"), (2007, r"HyperLogLog")), part=PART, said='Chapter eleven. Counting distinct things: HyperLogLog.')

    def zeros(self):
        head = label(r"A coin-flip record", font_size=34).to_edge(UP, buff=0.35)
        ex = [("whale", "0001011010110"), ("the", "1011100101001"), ("ishmael", "0100111010010"),
              ("harpoon", "0000001101011"), ("sea", "0010110100111")]
        rows = VGroup()
        for w, bits in ex:
            z = len(bits) - len(bits.lstrip("0"))
            b = VGroup(*[mono(c, 20, NO if i < z else (YES if i == z else GREY_B)) for i, c in enumerate(bits)]
                       ).arrange(RIGHT, buff=0.06)
            rows.add(VGroup(label(rf"\texttt{{{w}}}", font_size=22, color=DATA), b,
                            label(rf"rank {z + 1}", font_size=20, color=HEAD)))
        for r in rows:
            r[0].move_to([-4.4, 0, 0])
            r[1].move_to([0.0, 0, 0])
            r[2].move_to([3.6, 0, 0])
        rows.arrange(DOWN, buff=0.22).next_to(head, DOWN, buff=0.5)
        for r in rows:
            r[0].set_x(-4.4)
            r[1].set_x(0.0)
            r[2].set_x(3.6)
        facts = VGroup(
            label(r"hash each item to random-looking bits; \ \textbf{repeats hash the same}, \ so they change nothing",
                  font_size=21, color=WHITE),
            label(r"$\rho - 1$ zeros followed by 1 has probability $2^{-\rho}$ in the ideal model; \ scale: "
                  r"$2^\rho$ distinct items", font_size=21, color=WHITE),
            label(r"finite hashes: \ store the maximum rank; \ collisions and saturation limit the range",
                  font_size=21, color=YES),
            label(r"but one record is noisy: \ off by a factor of 2 or 4 is common", font_size=21, color=NO),
        ).arrange(DOWN, buff=0.22).to_edge(DOWN, buff=0.45)
        with self.voiceover(
            (
            
            "How many different words are in the novels? You could remember each one, but that takes room. "
            "<bookmark mark='a'/> In 1985 Flajolet and Martin suggested the coin game. Turn each word into "
            "random-looking bits, and count the zeros at the front. The same word always gives the same bits, so "
            "repeats change nothing. <bookmark mark='b'/> A rank of rho means rho minus one zeros and then a one. "
            "In an ideal hash, that has a chance of two to the minus rho. So the highest rank hints at how many "
            "different words there were. <bookmark mark='c'/> And all you keep is that one small number. It can't "
            "grow without end, since a hash only has so many bits. <bookmark mark='d'/> But one lucky word would "
            "throw it off. So we'll use many counters."
        )
        ) as vo:
            self.play(FadeIn(head), LaggedStart(*[FadeIn(r) for r in rows], lag_ratio=0.25))
            for mk, f in zip("abcd", facts):
                vo.wait_until(mk)
                self.play(FadeIn(f))
        self.wait(0.3)
        self.clear_scene()

    def registers(self):
        self.ask(r"HyperLogLog with 1024 registers. \\ Its typical error?", [r"about 0.3\%", r"about 3\%",
                 r"about 30\%"], 1,
                 say="HyperLogLog with a thousand and twenty-four registers. How accurate is its count of distinct words?",
                 reveal="About three percent: one point zero four over the square root of the register count.")
        d = load("hll")
        reg = d["registers64"]
        head = label(r"HyperLogLog: \ many registers, \ one harmonic mean", font_size=34).to_edge(UP, buff=0.35)
        bars = VGroup()
        for i, v in enumerate(reg):
            b = Rectangle(width=0.09, height=v * 0.12, stroke_width=0, fill_color=LAM, fill_opacity=0.85)
            b.move_to([-6.3 + i * 0.118, -0.8 + b.height / 2, 0])
            bars.add(b)
        cap = label(r"64 registers on the novels' vocabulary: \\ the first 6 bits choose a register, \\ the rest give "
                    r"the rank", font_size=19, color=GREY_A).next_to(bars, DOWN, buff=0.2)
        side = VGroup(
            MathTex(r"E = \alpha_m\, m^2 \Big(\sum_{j=1}^{m} 2^{-M_j}\Big)^{-1}", font_size=36, color=YES),
            label(r"the harmonic mean tames the lucky registers", font_size=20, color=GREY_A),
            MathTex(r"\text{relative standard error} \approx \frac{1.04}{\sqrt{m}}", font_size=34, color=HEAD),
            label(r"Flajolet, \ Fusy, \ Gandouet and Meunier, \ 2007", font_size=18, color=GREY_B),
            label(r"few items: \ count the empty registers instead \ (linear counting)", font_size=18,
                  color=GREY_A),
        ).arrange(DOWN, buff=0.28)
        if side.width > 5.4:
            side.width = 5.4
        side.to_edge(RIGHT, buff=0.4).shift(DOWN * 0.1)
        with self.voiceover(
            (
            
            "Here's the cure. <bookmark mark='a'/> The first few bits of the hash send each word to one of m "
            "registers, and each register keeps its own record. These are sixty-four registers, after all the "
            "novels. <bookmark mark='b'/> HyperLogLog, by Flajolet and his colleagues in 2007, combines the "
            "records with a kind of average that isn't fooled by a few lucky ones. <bookmark mark='c'/> The "
            "typical error is about one point zero four over the root of m. That's what's typical, and not a "
            "promise. <bookmark mark='d'/> When there are only a few words, many registers are still empty. Then "
            "it's better to count the empty ones. We checked every register with a second program."
        )
        ) as vo:
            self.play(FadeIn(head), FadeIn(bars), FadeIn(cap))
            vo.wait_until("a")
            self.play(Indicate(bars, color=LAM))
            vo.wait_until("b")
            self.play(FadeIn(side[0]), FadeIn(side[1]))
            vo.wait_until("c")
            self.play(FadeIn(side[2]), FadeIn(side[3]))
            vo.wait_until("d")
            self.play(FadeIn(side[4]))
        self.wait(0.3)
        self.clear_scene()
