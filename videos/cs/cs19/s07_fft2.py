from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

import numpy as np

from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs19.common import (BG, CODE, COST, CTRL, DATA, FUNC, HEAD, LAM, NO, PART, YES, grid_table, load,
                                   mono, words)


def t(s):
    if s is None:
        return r"---"
    return f"{s * 1e6:.0f} µs" if s < 1e-3 else (f"{s * 1000:.1f} ms" if s < 1 else f"{s:.2f} s")


class FftTwo(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.history()
        self.butterflies()
        self.inverse()
        self.measured()

    def way_in(self):
        with self.voiceover(
            "Strike three keys on a piano at once. The microphone records a single wiggly line. <bookmark "
            "mark='a'/> Your ear pulls it apart without any effort: three notes. <bookmark mark='b'/> A computer "
            "has to work for it. Done directly, a second of sound means about two billion multiplications. "
            "<bookmark mark='c'/> Yet a phone does it while you hum. How?"
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(picture("microphone > wave"), r"three notes, one wiggly line"),
                B.Panel(B.row(B.pic('ear', 2.4), B.arrow(), B.bars([(3,'','','#FFD166'),(2,'','','#4CD98A'),(2.5,'','','#5AC8FA')],2.4,0.5,0.9), buff=0.7), r"your ear hears all three"),
                B.Panel(B.row(B.say_(r'$44{,}100^2$', '#FF7A7A', 80), B.arrow(), B.say_(r'1{,}944{,}810{,}000', '#FFD166', 80), buff=0.7), r"one second of sound"),
                B.Panel(B.row(D.phone(2.6), B.arrow(), B.bars([(3,'','','#FFD166'),(2,'','','#4CD98A'),(2.5,'','','#5AC8FA')],2.4,0.5,0.9), buff=0.7), r"how does it do it so fast?"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(6, r"The FFT, \ II: \ butterflies", r"What does the recursion look like unrolled?", lit=(1965,), extra=((1965, r"Cooley and Tukey"), (1984, r"Gauss's notes found")), part=PART, said="Chapter six. The fast Fourier transform, part two: butterflies.")

    def history(self):
        with self.voiceover(
            
            "This idea has been found more than once. <bookmark mark='a'/> Gauss used it around 1805, and it was "
            "only printed after his death. <bookmark mark='b'/> In the early nineteen-sixties John Tukey "
            "described it while advising the government on science. <bookmark mark='c'/> Richard Garwin saw at "
            "once what it could do for long signals, such as the tremors in the ground. <bookmark mark='d'/> "
            "James Cooley wrote the program, and the paper of 1965 made it famous. <bookmark mark='e'/> Only "
            "later did Heideman, Johnson and Burrus trace it back to Gauss."
        ) as vo:
            B.storyboard(self, vo, "abcde", [
                B.Panel(B.row(B.pic("wave", 2.4), B.arrow(), B.pic("spectrum", 2.4), buff=0.8), r"an idea found more than once", HEAD),
                B.Panel(B.row(pix.orbit(2.6), B.named(label(r"Gauss", font_size=90, color=HEAD), r"about 1805", GREY_A, 56), buff=1.0), r"for the orbits of asteroids; then forgotten", GREY_A),
                B.Panel(B.row(D.person(2.4, DATA), B.pic("speech", 2.0), D.person(2.4, YES), buff=0.7), r"Tukey describes it to a colleague", GREY_A),
                B.Panel(B.row(B.pic("impulse", 2.4), D.magnifier(0.9), buff=0.9), r"Garwin sees a use: reading seismographs", HEAD),
                B.Panel(B.row(B.named(label(r"Cooley and Tukey", font_size=84, color=YES), r"1965", GREY_A, 60), B.pic("code_page", 2.2), buff=0.9), r"programmed, published, everywhere", YES),
                B.Panel(B.row(D.book(2.0, LAM), B.arrow().rotate(PI), D.magnifier(0.9), buff=0.8), r"and later traced back to Gauss", LAM),
            ])
        self.clear_scene()

    def butterflies(self):
        head = label(r"Unrolled: \ the butterfly network", font_size=34).to_edge(UP, buff=0.3)
        n, lv = 8, 3
        xs = [-5.6 + 2.0 * s for s in range(lv + 1)]
        ys = [2.1 - 0.6 * i for i in range(n)]
        rev = [int(f"{i:03b}"[::-1], 2) for i in range(n)]
        cols = [DATA, YES, HEAD]
        nodes = VGroup(*[VGroup(*[Dot([x, y, 0], radius=0.06, color=GREY_B) for y in ys]) for x in xs])
        inl = VGroup(*[mono(f"a{rev[i]}", 16, DATA).next_to([xs[0], ys[i], 0], LEFT, buff=0.2) for i in range(n)])
        outl = VGroup(*[mono(f"A{i}", 16, YES).next_to([xs[-1], ys[i], 0], RIGHT, buff=0.2) for i in range(n)])
        stages = VGroup()
        for s in range(lv):
            half = 2 ** s
            g = VGroup()
            for start in range(0, n, 2 * half):
                for k in range(half):
                    i, j = start + k, start + k + half
                    for a, b in ((i, i), (i, j), (j, i), (j, j)):
                        g.add(Line([xs[s], ys[a], 0], [xs[s + 1], ys[b], 0], color=cols[s], stroke_width=1.6))
            stages.add(g)
        bitrev = VGroup(*[mono(f"{i:03b}", 14, GREY_B).next_to(inl[i], LEFT, buff=0.15) for i in range(n)])
        side = VGroup(
            flush(r"inputs in \textbf{bit-reversed} order: \\ 1 = 001 goes to 4 = 100", font_size=20, color=GREY_A),
            flush(r"each stage: \ $n/2$ butterflies, \\ one twiddle multiply and an add and subtract", font_size=20,
                  color=HEAD),
            flush('$\\lg n$ stages; $\\frac n2\\lg n$ butterflies \\\\ iterative form can be in-place; recursive code allocates', font_size=21, color=YES),
            flush(r"the same wiring as Part 10's sorting networks \\ and parallel prefix", font_size=19, color=LAM),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.35).to_edge(RIGHT, buff=0.4)
        butterfly=MathTex(r"u=3,\ wv=5\quad\longmapsto\quad(u+wv,u-wv)=(8,-2)",font_size=25,color=HEAD).to_edge(DOWN,buff=.35)
        with self.voiceover(
            
            "Draw the whole recursion at once, and you get a network of butterflies. <bookmark mark='a'/> The "
            "inputs are shuffled. Write each position in binary and read it backwards: zero-zero-one becomes "
            "one-zero-zero. <bookmark mark='b'/> There are log n stages, with n over two butterflies in each. A "
            "butterfly takes two values and gives back their sum and their difference, once one of them has been "
            "turned. <bookmark mark='c'/> A careful program can do all this inside a single array. Ours is "
            "simpler, and makes copies. <bookmark mark='d'/> The butterflies in a stage don't depend on each "
            "other, so they can run side by side."
        ) as vo:
            self.play(FadeIn(head), FadeIn(nodes), FadeIn(inl), FadeIn(outl))
            vo.wait_until("a")
            self.play(FadeIn(bitrev), FadeIn(side[0]))
            vo.wait_until("b")
            self.play(FadeIn(side[1]),FadeIn(butterfly))
            for s in stages:
                self.play(Create(s), run_time=1.2)
            vo.wait_until("c")
            self.play(FadeIn(side[2]))
            vo.wait_until("d")
            self.play(FadeIn(side[3]))
        self.wait(0.3)
        self.clear_scene()

    def inverse(self):
        self.ask(r"The inverse FFT, against the forward one. \\ Its cost?", [r"much higher",
                 r"the same, plus dividing by $n$"], 1,
                 say="Going back from values to coefficients. How much does the inverse FFT cost?",
                 reveal="The same: conjugate the roots, run the FFT, divide by n.")
        head = label(r"Going back", font_size=34).to_edge(UP, buff=0.3)
        eqs = VGroup(
            MathTex(r"A_k = \sum_{j=0}^{n-1} a_j\,\omega^{jk} \qquad \text{(the DFT, as a matrix } F_{kj} = "
                    r"\omega^{jk}\text{)}", font_size=32),
            MathTex(r"\sum_{k=0}^{n-1} \omega^{(j - l)k} = \begin{cases} n & j = l \\ 0 & j \ne l \end{cases}",
                    font_size=34, color=YES),
            MathTex(r"F^{-1} = \tfrac{1}{n}\,\overline{F}: \qquad a_j = \frac{1}{n} \sum_k A_k\,\omega^{-jk}",
                    font_size=34, color=HEAD),
        ).arrange(DOWN, buff=0.45).next_to(head, DOWN, buff=0.6)
        why = label(r"the powers of a root of unity other than 1 sum to zero: \ they are spread evenly round the "
                    r"circle", font_size=21, color=GREY_A).next_to(eqs[1], DOWN, buff=0.25)
        out = label(r"so the inverse is the same FFT with $\omega^{-1}$, \ divided by $n$", font_size=23,
                    color=LAM).to_edge(DOWN, buff=0.6)
        with self.voiceover(
            
            "How do you get back? It turns out to be just as cheap. <bookmark mark='a'/> Write the transform as a "
            "table of powers of omega. <bookmark mark='b'/> Multiply one row by the mirror image of another. If "
            "they're the same row, every term is one, and the sum is n. If not, the terms are spread evenly round "
            "the circle, and they cancel to nothing. <bookmark mark='c'/> So to undo the table, use its mirror "
            "image and divide by n. That's the same fast method, with omega turned the other way. <bookmark "
            "mark='d'/> This cancelling is the heart of Fourier analysis, from pure mathematics to quantum "
            "computers."
        ) as vo:
            self.play(FadeIn(head),FadeIn(eqs[0]))
            vo.wait_until("a")
            self.play(Indicate(eqs[0],color=DATA))
            vo.wait_until("b")
            self.play(FadeIn(eqs[1]), FadeIn(why))
            vo.wait_until("c")
            self.play(FadeIn(eqs[2]))
            vo.wait_until("d")
            self.play(FadeIn(out))
        self.wait(0.3)
        self.clear_scene()

    def measured(self):
        d = load("fft")
        head = label(r"$n^2$ against $n \log n$, \ measured", font_size=34).to_edge(UP, buff=0.3)
        rows = [[words(r["n"]), f"{r['dft_products']:,}", f"{r['butterflies']:,}", t(r["dft_s"]), t(r["fft_s"]),
                 t(r["numpy_s"])] for r in d["rows"] if r["n"] >= 64]
        tab = grid_table([r"$n$", r"DFT products", r"butterflies", r"DFT, \ Python", r"FFT, \ Python",
                          r"FFT, \ numpy"], rows, widths=[1.4, 2.4, 2.0, 2.2, 2.2, 2.0], row_h=0.44, font_size=19,
                         colors=[[WHITE, NO, YES, NO, YES, LAM]] * len(rows)).next_to(head, DOWN, buff=0.45)
        last = [r for r in d["rows"] if r["dft_s"]][-1]
        big = d["big"][-1]
        pts = VGroup(
            label(rf"at {words(last['n'])} points: \ the same numbers \ (to {last['max_diff']:.0e}), \ "
                  rf"{last['dft_s'] / last['fft_s']:.0f}$\times$ faster in the same Python", font_size=21,
                  color=YES),
            label(rf"numpy's compiled FFT: \ {words(big['n'])} points in {t(big['numpy_s'])}", font_size=21,
                  color=LAM),
            label('applications include spectral imaging, OFDM communication and signal analysis', font_size=21,
                  color=HEAD),
        ).arrange(DOWN, buff=0.2).to_edge(DOWN, buff=0.45)
        with self.voiceover(
            
            "How much does it save? <bookmark mark='a'/> The direct way needs n squared products. The fast one "
            "needs n over two butterflies, log n times. All the results agree with NumPy's, up to a tiny "
            "rounding. <bookmark mark='b'/> For the largest sizes we also went there and back, and recovered the "
            "input. These are the times on this machine. <bookmark mark='c'/> Transforms like this are at work in "
            "music, in medical scans and in radio. Not every device uses exactly this version."
        ) as vo:
            self.play(FadeIn(head), FadeIn(tab))
            for mk, p in zip("abc", pts):
                vo.wait_until(mk)
                self.play(FadeIn(p))
        self.wait(0.3)
        self.clear_scene()
        self.checkpoint(
            [(r"Why is earliest-finish greedy optimal?", r"Exchange: it never leaves less room than any choice"),
             (r"What makes the FFT fast?", r"Roots of unity square into half as many points")],
            narration="Checkpoint. Why is earliest-finish greedy optimal? And what makes the FFT fast?",
            answers_narration="An exchange argument: its choice never leaves less room than any other. And roots of unity, "
                              "which square into half as many points at every level.")
