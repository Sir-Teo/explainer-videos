from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

from explainer.cs import *  # noqa: F403
from videos.cs.cs26.common import (CTRL, DATA, HEAD, LAM, NO, PART, YES, grid_table, load, words)


class Numbers(WatchScene):
    def construct(self):
        self.card()
        self.pseudo()
        self.strong()

    def card(self):
        self.chapter(8, r"Strong and weak hardness", r"When is a hard problem only hard because of big "
                            r"numbers?", lit=(1975, 1978), extra=((1975, r"Ibarra--Kim"), (1978, r"Garey--Johnson")), part=PART, said="Chapter eight. Strong and weak hardness.")

    def pseudo(self):
        self.ask(r"Subset sum by dynamic programming in time $n \cdot W$. \\ Polynomial time?", [r"yes",
                 r"no: pseudo-polynomial"], 1,
                 say="Dynamic programming solves subset sum in n times W steps. Is that polynomial time?",
                 reveal="No: W can be exponential in the number of digits used to write it. Pseudo-polynomial.")
        k = load("knapsack")
        head = label(r"Subset sum: \ NP-complete, \ yet the DP is fast?", font_size=32).to_edge(UP, buff=0.35)
        rows = [[str(r["digits"]), words(r["W"]), f"{r['dp_s'] * 1000:.2f} ms"] for r in k["rows"]]
        tab = grid_table([r"digits per number", r"target $W$", r"DP time"], rows, widths=[2.4, 2.0, 1.8],
                         row_h=0.42, font_size=20, mono_cols=(), colors=[[WHITE, DATA, NO]] * len(rows))
        tab.next_to(head, DOWN, buff=0.45).to_edge(LEFT, buff=0.7)
        tl = label(rf"{k['n']} numbers; \ the DP marks every reachable sum up to $W$ \ (Part 19)", font_size=19,
                   color=GREY_A).next_to(tab, DOWN, buff=0.15).align_to(tab, LEFT)
        notes = VGroup(
            flush('scalar DP: $O(nW)$; \\\\ bitset keeps $0\\ldots W$; \\\\ bit/limb costs count', font_size=21, color=WHITE),
            flush('binary target: $O(\\log W)$ bits; \\\\ numeric range may grow exponentially',
                  font_size=21, color=NO),
            flush('pseudo-polynomial in numeric value; \\\\ not polynomial in binary input length', font_size=21, color=YES),
            flush(rf"{k['mitm_digits']}-digit weights: {k['mitm_s']*1000:.0f} ms; \\ meet-in-middle: $O(2^{{n/2}})$ subsets; \\ integer bit costs still count",
                  font_size=21, color=HEAD),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.3).next_to(tab, RIGHT, buff=0.7).align_to(tab, UP)
        if notes.get_right()[0] > 6.9:
            notes.width = 6.9 - notes.get_left()[0]
            notes.next_to(tab, RIGHT, buff=0.7).align_to(tab, UP)
        with self.voiceover(
            "Why can a dynamic program solve subset sum? <bookmark mark='a'/> The familiar dense recurrence uses order n times W scalar work, where W is the target value. Our actual bitset version stores sums from zero through W and shifts many bits at once; each operation still has a limb cost. <bookmark mark='b'/> W can be exponential in its binary encoding length, so this is pseudo-polynomial, not polynomial in the full input length. The digit comparison describes possible numeric-range growth, not an exact law for these timings. <bookmark mark='c'/> The table retains every weight, target, final reachable bitset and explicit subset witness. Separate meet-in-the-middle searches check the answers. <bookmark mark='d'/> For thirty twelve-digit weights, meet in the middle uses exponentially many subsets in half the variable count. It avoids a table proportional to W, while arithmetic and storage still depend on integer bit lengths."
        ) as vo:
            self.play(FadeIn(head), FadeIn(VGroup(*tab.cells[0])), FadeIn(tab.rule))
            vo.wait_until("a")
            self.play(LaggedStart(*[FadeIn(VGroup(*r)) for r in tab.cells[1:]], lag_ratio=0.3), FadeIn(tl),
                      FadeIn(notes[0]))
            for mk, n_ in zip("bcd", notes[1:]):
                vo.wait_until(mk)
                self.play(FadeIn(n_))
        self.wait(0.3)
        self.clear_scene()

    def strong(self):
        def bin3(v):
            g = VGroup(*[Rectangle(width=1.9, height=0.3 * x, stroke_width=2, stroke_color=BLACK, fill_color=c, fill_opacity=0.9).add(label(str(x), font_size=40)) for x, c in zip(v, (DATA, LAM, NO))]).arrange(UP, buff=0)
            return VGroup(g, VMobject(stroke_width=5, color=GREY_A).set_points_as_corners([g.get_corner(UL), g.get_corner(DL), g.get_corner(DR), g.get_corner(UR)]))
        with self.voiceover(
            "Numeric encodings refine hardness. <bookmark mark='a'/> Weakly NP-hard numerical problems such as subset sum admit pseudo-polynomial algorithms, but their binary-encoded general cases remain NP-hard. <bookmark mark='b'/> Strong NP-hardness persists even when numeric parameters are polynomially bounded, as in three-partition and suitable bin-packing decision formulations. <bookmark mark='c'/> <bookmark mark='d'/> Some optimization problems admit useful rounding schemes. <bookmark mark='e'/> Positive-profit zero-one knapsack has an FPTAS: for each positive epsilon it obtains at least one minus epsilon of optimum in time polynomial in the input length and one over epsilon. <bookmark mark='f'/> Weak hardness alone does not guarantee an FPTAS. For strongly NP-hard optimization with an integer objective polynomially bounded on the hard restricted instances, an FPTAS would imply P equals NP. Asymptotic schemes such as bin packing's have a different guarantee. <bookmark mark='g'/> State the objective and approximation definition before drawing conclusions from hardness."
        ) as vo:
            B.storyboard(self, vo, "abcdefg", [
                B.Panel(B.row(pix.cells(("3", "5", "8"), color=DATA, side=1.2, size=60), pix.math(r"\text{or}", GREY_B, 60), pix.mono("9304857720184", CTRL, 54), buff=0.6), r"is it hard, or are the numbers just big?", HEAD),
                B.Panel(B.row(pix.math(r"\text{subset sum}", DATA, 80), B.arrow(), pix.math(r"n \cdot S", DATA, 170), buff=0.8), r"weakly hard: easy when the numbers are small", DATA),
                B.Panel(B.row(*[bin3(v) for v in ((3, 4, 3), (2, 5, 3), (4, 2, 4))], buff=0.9), r"strongly hard: hard even with small numbers", NO),
                B.Panel(B.row(pix.mono("8351", GREY_B, 90), B.arrow(), pix.mono("8400", YES, 90), buff=0.8), r"round the numbers off", YES),
                B.Panel(B.row(D.sack(2.0), pix.math(r"\ge (1-\varepsilon)\,\text{OPT}", YES, 130), buff=0.9), r"the knapsack: as close as you like, quickly", YES),
                B.Panel(B.row(pix.math(r"1-\varepsilon", GREY_B, 130), B.arrow(1.6), pix.math(r"\mathsf{P} = \mathsf{NP}", NO, 130), buff=0.7), r"strongly hard: such a scheme would do this", NO),
                B.Panel(B.row(B.pic("maze", 2.6), D.magnifier(0.9), buff=1.0), r"``NP-hard'' is where the work starts", HEAD),
            ])
        self.clear_scene()
