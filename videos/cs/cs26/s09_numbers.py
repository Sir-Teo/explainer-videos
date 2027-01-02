from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs26.common import (CTRL, DATA, HEAD, LAM, NO, PART, YES, grid_table, load, words)


class Numbers(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.pseudo()
        self.strong()

    def way_in(self):
        with self.voiceover(
            "You have a drawer of old gift vouchers, and something costs nineteen pounds exactly. Draw nineteen "
            "boxes, and tick every total you can make. <bookmark mark='a'/> Now each voucher has a twelve-digit "
            "number on it. It's the same game, <bookmark mark='b'/> but your chart would need hundreds of "
            "billions of boxes. <bookmark mark='c'/> So is this puzzle easy, or is it hard?"
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(B.row(D.ticket(2.4),pix.cells(("1","2","3","4","5","6"),color="#4ADE80",lit=(2,4),side=0.85,size=46),buff=0.8), r"tick every total"),
                B.Panel(B.row(D.ticket(2.4),B.say_(r"304,118,620,975","#FF7A7A",90),buff=0.8), r"twelve digits each"),
                B.Panel(picture("calculator > warehouse"), r"a hopelessly long chart"),
                B.Panel(picture("scales > ?"), r"easy or hard?"),
            ])
        self.clear_scene()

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
            
            
            "Here's the chart from before, with one box for every total up to the target, W. <bookmark mark='a'/> "
            "For each number, go along the chart and tick what you can now reach. That's n times W small steps. "
            "<bookmark mark='b'/> It sounds fast. But add one digit to W, and the chart grows ten times longer. "
            "Measured against the length of the input, that's exponential. So it's called pseudo-polynomial. "
            "<bookmark mark='c'/> We kept a winning subset each time, and checked the answers by another method. "
            "<bookmark mark='d'/> For thirty numbers of twelve digits, we never draw the chart. We split the "
            "numbers into two halves, list the totals of each half, and look for a pair that fits. That's called "
            "meeting in the middle."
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
            
            "So there are two sorts of hard. <bookmark mark='a'/> Some problems, like this one, are hard only "
            "when the numbers are huge. That's weakly hard. <bookmark mark='b'/> Others stay hard even when all "
            "the numbers are small, like splitting a pile into threes with equal totals. That's strongly hard. "
            "<bookmark mark='c'/> <bookmark mark='d'/> If an almost perfect answer will do, rounding can help. "
            "<bookmark mark='e'/> Packing a knapsack is like that. You can get within one per cent of the best, "
            "or a tenth of a per cent, and the time grows gently as you ask for more. <bookmark mark='f'/> For "
            "strongly hard problems of the usual kind, a scheme that good would mean P equals NP. But being "
            "weakly hard doesn't promise you one. <bookmark mark='g'/> So ask how good the answer has to be."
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
