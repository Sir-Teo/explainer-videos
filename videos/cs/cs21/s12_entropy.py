from __future__ import annotations

from explainer import storyboard as B
from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs21.common import (CTRL, DATA, HEAD, LAM, NO, PART, YES, grid_table, load, mono, words)


class Entropy(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.whole_bits()
        self.ans()
        self.models()

    def way_in(self):
        with self.voiceover(
            "A weather station in the desert sends one message a day: rain, or no rain. <bookmark mark='a'/> It's "
            "nearly always no. <bookmark mark='b'/> You can't send less than one yes or no in a day, and so a "
            "year costs three hundred and sixty-five of them. Or can you? <bookmark mark='c'/> You almost knew "
            "the answer already. Surely that should be worth something."
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(picture("cell_tower > rain"), r"rain today, or not?"),
                B.Panel(picture("sun*11 + cloud"), r"nearly always, no"),
                B.Panel(picture("calendar > ?"), r"one answer every day. Or fewer?"),
                B.Panel(picture("crystal > !coin"), r"you almost knew it already"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(11, r"Compression, \ II: \ coding the symbols", r"Can a symbol cost less than a bit?", lit=(2009,), extra=((2009, r"Duda's ANS"),), part=PART, said="Chapter eleven. Compression, part two: coding the symbols.")

    def whole_bits(self):
        self.ask(r"A symbol with probability 0.9. \\ How many bits does a Huffman code spend on it?",
                 [r"about 0.15", r"at least 1"], 1,
                 say="A symbol appears ninety percent of the time. How many bits does Huffman coding spend on it?",
                 reveal="At least one: Huffman codes use whole bits. Arithmetic coding and ANS get close to point one five.")
        d = load("entropy")
        head = label(r"Huffman's whole bits", font_size=34).to_edge(UP, buff=0.35)
        lines = VGroup(
            label(r"Shannon: \ a symbol of probability $p$ deserves $\log_2 (1/p)$ bits; \ the average is the "
                  r"entropy $H$", font_size=22, color=WHITE),
            label(r"Huffman (Part 19) gives every symbol a whole number of bits: \ within 1 bit of $H$ per symbol",
                  font_size=22, color=DATA),
        ).arrange(DOWN, buff=0.25).next_to(head, DOWN, buff=0.45)
        rows = [[f"{r['p']:.2f}", f"{r['empirical_entropy']:.3f}", f"{r['huffman']:.0f}", f"{r['rans']:.3f}"] for r in d["skew"]]
        tab = grid_table([r"$\Pr[\text{one symbol}]$", r"entropy, \ bits", r"Huffman", r"rANS"], rows,
                         widths=[3.2, 2.6, 2.0, 2.0], row_h=0.44, font_size=21, mono_cols=(),
                         colors=[[GREY_A, YES, NO, LAM]] * len(rows)).next_to(lines, DOWN, buff=0.45)
        tab.set_x(0)
        cap = label('200{,}000 seeded symbols; \\ empirical $H_0$; \\ rANS state included, \\ model/length excluded', font_size=19, color=GREY_B
                    ).next_to(tab, DOWN, buff=0.2)
        md = label(rf"\textit{{Moby-Dick}}'s bytes: \ entropy {d['h0']:.3f}, \ Huffman {d['huffman']:.3f}, \ rANS "
                   rf"{d['rans']:.3f} bits each: \ there, \ whole bits cost under 1\%", font_size=21, color=HEAD
                   ).to_edge(DOWN, buff=0.5)
        with self.voiceover(
            
            "The repetition is gone. Now each symbol has to be written in bits. <bookmark mark='a'/> Shannon says "
            "that a symbol with probability p is worth log of one over p bits. The average is the entropy. "
            "<bookmark mark='b'/> Huffman's code gives every symbol a whole number of bits, so it can be off by "
            "up to one. <bookmark mark='c'/> Usually that's fine. But say one symbol comes ninety-five percent of "
            "the time. It's worth less than a tenth of a bit, and the average is under three tenths. Huffman "
            "still spends a whole bit, more than three times too much. <bookmark mark='d'/> The last column, "
            "called rANS, gets within a fraction of a percent every time. <bookmark mark='e'/> In Moby-Dick no "
            "letter is that common, and Huffman loses less than one percent."
        ) as vo:
            self.play(FadeIn(head))
            vo.wait_until("a")
            self.play(FadeIn(lines[0]))
            vo.wait_until("b")
            self.play(FadeIn(lines[1]))
            vo.wait_until("c")
            self.play(FadeIn(VGroup(*tab.cells[0][:3])), FadeIn(tab.rule),
                      LaggedStart(*[FadeIn(VGroup(*r[:3])) for r in tab.cells[1:]], lag_ratio=0.3), FadeIn(cap))
            vo.wait_until("d")
            self.play(FadeIn(tab.cells[0][3]), LaggedStart(*[FadeIn(r[3]) for r in tab.cells[1:]], lag_ratio=0.3))
            vo.wait_until("e")
            self.play(FadeIn(md))
        self.wait(0.3)
        self.clear_scene()

    def ans(self):
        head = label(r"Asymmetric numeral systems", font_size=34).to_edge(UP, buff=0.35)
        lines = VGroup(
            label(r"the whole message as one integer $x$; \ each symbol multiplies it by about $1/p$", font_size=22,
                  color=WHITE),
            MathTex(r"x' = \Big\lfloor \frac{x}{f_s} \Big\rfloor M + (x \bmod f_s) + c_s", font_size=36, color=LAM),
            label(r"$f_s$: \ the symbol's frequency out of $M$; \ $c_s$: \ the frequencies before it", font_size=20,
                  color=GREY_A),
            label('asymptotically: \\ information cost $\\log_2(M/f_s)$; \\ finite-state increments vary', font_size=22,
                  color=YES),
            label(r"keep $x$ in a machine word by streaming out its low bytes; \ decode by running it backwards",
                  font_size=22, color=WHITE),
            label('Duda (2009--2014): \\ state-based entropy coding; \\ speed depends on model and implementation',
                  font_size=22, color=HEAD),
        ).arrange(DOWN, buff=0.22).next_to(head, DOWN, buff=0.35)
        f, c, M = {"a": 3, "b": 1}, {"a": 0, "b": 3}, 4
        x, rows = 4, []
        for sym in "aaba":
            x2 = (x // f[sym]) * M + (x % f[sym]) + c[sym]
            rows.append([sym, f"{x} → {x2}", f"{np.log2(x2) - np.log2(x):.2f}", f"{np.log2(M / f[sym]):.2f}"])
            x = x2
        tab = grid_table([r"symbol", r"$x \to x'$", r"bits added", r"$\log_2(1/p)$"], rows, widths=[1.3, 2.0, 1.6, 1.6],
                         row_h=0.36, font_size=19, mono_cols=(0, 1), colors=[[DATA, WHITE, YES, LAM]] * len(rows))
        cap = label(r"$M = 4$: \ $f_a = 3$, \ $f_b = 1$; \ start at $x = 4$", font_size=18, color=GREY_A)
        VGroup(tab, cap.next_to(tab, DOWN, buff=0.15)).to_edge(DOWN, buff=0.3).set_x(0)
        with self.voiceover(
            "Arithmetic coding approaches fractional information costs by encoding a whole message through a numerical interval. <bookmark mark='a'/> Jarek Duda's asymmetric numeral systems keep the message as a single integer x and push each symbol into it. <bookmark mark='b'/> Divide x by the symbol's frequency, multiply by the total, and add the remainder and the symbol's offset. <bookmark mark='c'/> Here f is the symbol's frequency out of M. <bookmark mark='d'/> Each step multiplies x by about one over the symbol's probability, so the bit growth approaches its information content. The small trace shows finite-state increments are not exactly equal. <bookmark mark='e'/> In practice x stays inside a machine word by streaming out its low bytes, and decoding runs the same arithmetic backwards. <bookmark mark='f'/> Duda's work from 2009 to 2014 provides state-based entropy coding. Speed and compression depend on the model, precision and implementation. It is inside zstd, Apple's LZFSE and JPEG XL. Our byte-wise implementation round-trips the measured streams. Its frequency table and decoded length are external metadata, excluded from the displayed payload size."
        ) as vo:
            self.play(FadeIn(head), FadeIn(lines[0]))
            for mk, ln in zip("abcdef", lines):
                vo.wait_until(mk)
                self.play(Indicate(ln, color=WHITE) if mk == "a" else FadeIn(ln, shift=UP * 0.1))
                if mk == "b":
                    self.play(FadeIn(VGroup(*tab.cells[0])), FadeIn(tab.rule), FadeIn(cap))
                if mk == "d":
                    self.play(LaggedStart(*[FadeIn(VGroup(*r)) for r in tab.cells[1:]], lag_ratio=0.4))
        self.wait(0.3)
        self.clear_scene()

    def models(self):
        d = load("entropy")
        head = label(r"The coder is easy; \ the model is everything", font_size=34).to_edge(UP, buff=0.35)
        vals = [d["h0"], d["h1"], d["h2"]]
        names = [r"each byte alone", r"given the previous byte", r"given the previous two"]
        bars = VGroup()
        for k, (v, n) in enumerate(zip(vals, names)):
            b = Rectangle(width=v * 1.4, height=0.5, stroke_width=0, fill_color=[DATA, LAM, YES][k], fill_opacity=0.85)
            b.move_to([-2.6 + b.width / 2, 1.4 - k * 0.8, 0])
            bars.add(VGroup(b, label(n, font_size=19, color=GREY_A).next_to(b, LEFT, buff=0.2).align_to([-2.7, 0, 0],
                                                                                                    RIGHT),
                            label(rf"{v:.2f} bits", font_size=19, color=WHITE).next_to(b, RIGHT, buff=0.15)))
        cap = label(r"\textit{Moby-Dick}: \ empirical entropy of the next byte", font_size=20, color=GREY_B
                    ).next_to(bars, UP, buff=0.3)
        notes = VGroup(
            label(r"better predictions, \ fewer bits: \ compression \textbf{is} prediction", font_size=22, color=HEAD),
            label('PPM, \\ context mixing and language-model prediction: \\\\ account for model description, \\ framing and computation too', font_size=20, color=GREY_A),
            label('zstd \\ (Collet, \\ 2016): \\ LZ77 + Huffman + ANS \\\\ used in the Linux kernel and Meta infrastructure', font_size=20, color=DATA),
        ).arrange(DOWN, buff=0.22).to_edge(DOWN, buff=0.5)
        with self.voiceover(
            
            "How well you can pack depends on how well you can guess. <bookmark mark='a'/> In Moby-Dick, a letter "
            "on its own costs about four point four bits. Knowing the letter before, it's three point five. "
            "Knowing two, two point eight. <bookmark mark='b'/> A better guess means fewer bits. <bookmark "
            "mark='c'/> Language models guess better still, and some of the best packers use ideas like theirs. "
            "But then the model has to be counted too, and it takes time to run. We haven't tested one here. "
            "<bookmark mark='d'/> zstd finds the copies first, then uses Huffman and ANS. It's built to be fast, "
            "and it's used in Linux."
        ) as vo:
            self.play(FadeIn(head), FadeIn(cap))
            vo.wait_until("a")
            self.play(LaggedStart(*[FadeIn(b) for b in bars], lag_ratio=0.6), run_time=4.0)
            vo.wait_until("b")
            self.play(FadeIn(notes[0]))
            vo.wait_until("c")
            self.play(FadeIn(notes[1]))
            vo.wait_until("d")
            self.play(FadeIn(notes[2]))
        self.wait(0.3)
        self.clear_scene()
        self.checkpoint(
            [(r"Why does the BWT help compression?", r"Sorting by context groups similar characters into runs"),
             (r"What do suffix arrays trade against suffix trees?", r"Much less memory, a little more time")],
            narration="Checkpoint. Why does the Burrows-Wheeler transform help compression? And what does a suffix array trade "
                      "against a suffix tree?",
            answers_narration="Sorting by what follows each character groups similar characters into runs. And it uses much "
                              "less memory, for a little more search time.")
