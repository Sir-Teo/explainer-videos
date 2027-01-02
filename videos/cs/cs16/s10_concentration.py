from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

import math

from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs16.common import (CODE, COST, CTRL, DATA, FUNC, HEAD, LAM, NO, PART, YES, load, mono, words)


class Concentration(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.recurrence()
        self.histogram()
        self.tails()

    def way_in(self):
        with self.voiceover(
            "The bus takes twenty minutes on average. Your exam starts in twenty-five. Do you get on? <bookmark "
            "mark='a'/> You can't say. Perhaps it's always between nineteen and twenty-one. <bookmark mark='b'/> "
            "Or perhaps it's usually ten, and now and then an hour. The average is the same. <bookmark mark='c'/> "
            "So when a method relies on luck, the average isn't enough. How bad can an ordinary day get?"
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(B.row(B.pic('bus', 2.5), B.say_(r'20?', '#FFD166', 140), buff=0.7), r"twenty minutes, on average"),
                B.Panel(B.row(B.say_(r'19, 20, 21', '#4CD98A', 130)), r"always about the same?"),
                B.Panel(B.row(B.say_(r'10, 10, 10, 60', '#FF7A7A', 120)), r"or now and then, an hour?"),
                B.Panel(picture("dice > ?"), r"how bad can luck get?"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(9, r"How lucky can quicksort get?", r"Is the average what you will see?", lit=(1952,), extra=((1952, r"Chernoff's bound"),), part=PART, said="Chapter nine. How lucky can quicksort get?")

    def recurrence(self):
        with self.voiceover(
            "Before measuring the spread, here is the classical way to get the mean, which uses no clever "
            "observation, only algebra. <bookmark mark='a'/> The pivot's rank is uniformly random, so the two "
            "sides have sizes k and n minus one minus k for a uniform k, and the expected cost is n minus one "
            "plus two over n times the sum of all smaller costs. <bookmark mark='b'/> Multiply by n, and subtract "
            "the same equation for n minus one: the sum disappears, leaving a relation between neighbours. "
            "<bookmark mark='c'/> Divide by n times n plus one and the relation telescopes. <bookmark mark='d'/> "
            "Summing it gives the same exact answer as before, two times n plus one times H n, minus four n. Two "
            "proofs, one number."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.row(pix.box(r"insight", GREY_B, 60), label(r"or", font_size=60, color=GREY_B), pix.box(r"algebra", HEAD, 76), buff=0.8), r"the same answer, by algebra alone", HEAD),
                B.Panel(pix.over(B.row(pix.cells([""] * 3, colors=[DATA] * 3, side=0.8), pix.cells([""], colors=[HEAD], side=0.8), pix.cells([""] * 5, colors=[LAM] * 5, side=0.8), buff=0.15), pix.math(r"C_n = n - 1 + \tfrac{2}{n} \textstyle\sum_{k<n} C_k", WHITE, 90), buff=0.7), r"the pivot lands anywhere, equally often", GREY_B),
                B.Panel(pix.math(r"n\,C_n - (n-1)\,C_{n-1} = 2(n-1) + 2\,C_{n-1}", DATA, 90), r"subtract the same line for $n - 1$: the sum goes", DATA),
                B.Panel(pix.math(r"\frac{C_n}{n+1} \;=\; \frac{C_{n-1}}{n} + \frac{2(n-1)}{n(n+1)}", LAM, 110), r"divide, and it telescopes", LAM),
                B.Panel(pix.math(r"C_n = 2(n+1)H_n - 4n", YES, 160), r"two proofs, one number", YES),
            ])
        self.clear_scene()

    def histogram(self):
        self.ask(r"Ten thousand runs of random quicksort on 1000 keys. \\ A typical run lands...",
                 [r"within a few percent of the mean", r"often twice the mean"], 0,
                 say="Run randomized quicksort ten thousand times on the same keys. How far from the average does a typical "
                     "run land?",
                 reveal="Within a few percent. The cost is tightly concentrated.")
        d = load("concentration")
        head = label(rf"{words(d['runs'])} runs of quicksort, \ $n = {words(d['n'])}$", font_size=34).to_edge(
            UP, buff=0.3)
        hist, edges = d["hist"], d["edges"]
        mx = max(hist)
        ax = Axes(x_range=[edges[0], edges[-1], 1000], y_range=[0, mx * 1.1, mx / 2], x_length=10.0, y_length=4.0,
                  axis_config={"color": GREY_D, "include_numbers": False}).move_to(DOWN * 0.3)
        bars = VGroup()
        for h, a, b in zip(hist, edges[:-1], edges[1:]):
            p0, p1 = ax.c2p(a, 0), ax.c2p(b, h)
            bars.add(Rectangle(width=p1[0] - p0[0] - 0.01, height=max(p1[1] - p0[1], 0.01), stroke_width=0,
                               fill_color=DATA, fill_opacity=0.85).move_to([(p0[0] + p1[0]) / 2, (p0[1] + p1[1]) / 2, 0]))
        mean = DashedLine(ax.c2p(d["mean"], 0), ax.c2p(d["mean"], mx * 1.05), color=HEAD, stroke_width=2)
        ml = label(rf"mean {d['mean']:,.0f} \ (exact: {d['exact_mean']:,.0f})", font_size=19, color=HEAD).next_to(
            mean, UP, buff=0.08)
        ticks = VGroup(*[label(f"{v:,}", font_size=15, color=GREY_B).next_to(ax.c2p(v, 0), DOWN, buff=0.1)
                         for v in range(10000, int(edges[-1]) + 1, 1000)])
        yt = VGroup(*[mono(str(v), 14, GREY_B).next_to(ax.c2p(edges[0],v), LEFT, buff=0.08) for v in (0,mx//2,mx)])
        yl = label(r"runs per bin", font_size=17,color=GREY_B).next_to(ax,UP,buff=0.13).align_to(ax,LEFT)
        xl = label(r"comparisons in one run", font_size=18, color=GREY_B).next_to(ticks, DOWN, buff=0.12)
        cap = VGroup(
            label(rf"standard deviation {d['sd']:,.0f}: \ {d['sd_over_n']:.3f}\,$n$; \ large-$n$ theory: \ "
                  rf"$\sqrt{{7 - 2\pi^2/3}}\,n = {d['theory_sd_over_n']:.3f}\,n$", font_size=21, color=GREY_A),
            label(rf"the worst run of ten thousand: \ {d['max']:,.0f}; \ the worst possible: \ {d['worst']:,.0f}",
                  font_size=21, color=NO),
        ).arrange(DOWN, buff=0.12).to_edge(DOWN, buff=0.3)
        with self.voiceover(
            (
            
            "So how bad can an ordinary day get? <bookmark mark='a'/> We sorted the same thousand numbers ten "
            "thousand times, with new random pivots every time. Here's how many comparisons each run took. "
            "<bookmark mark='b'/> The average is where we said it would be. <bookmark mark='c'/> The spread is "
            "narrow, about zero point six four times n. The average itself grows faster than that, so for longer "
            "lists the spread matters less and less. <bookmark mark='d'/> Even the unluckiest of ten thousand "
            "runs is nowhere near the worst that could happen. It could happen, though. We just didn't see it."
        )
        ) as vo:
            self.play(FadeIn(head), Create(ax), FadeIn(ticks), FadeIn(yt), FadeIn(yl), FadeIn(xl))
            vo.wait_until("a")
            self.play(LaggedStart(*[GrowFromEdge(b, DOWN) for b in bars], lag_ratio=0.03), run_time=3)
            vo.wait_until("b")
            self.play(Create(mean), FadeIn(ml))
            vo.wait_until("c")
            self.play(FadeIn(cap[0]))
            vo.wait_until("d")
            self.play(FadeIn(cap[1]))
        self.wait(0.3)
        self.clear_scene()

    def tails(self):
        d = load("concentration")
        t = d["tails"]
        with self.voiceover(
            (
            
            "How often are you unlucky? <bookmark mark='a'/> Here's the share of runs that were well above the "
            "average: by one step of the usual spread, by two, by three, by four. Beyond four, it's two runs in a "
            "thousand. <bookmark mark='b'/> And theory says that it gets better with size. For long lists, the "
            "chance of being, say, twice as slow as usual dies away faster than one over any power of n. "
            "<bookmark mark='c'/> So this is a method that relies on luck, and that you can rely on. How to prove "
            "such things is for a later film."
        )
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(B.row(B.pic("hist", 3.0), buff=0), r"how often is quicksort unlucky?", HEAD),
                B.Panel(B.bars([(100 * t[str(k)], f"{100 * t[str(k)]:.2f}\\%", rf"$+{k}\sigma$", c) for k, c in ((1, DATA), (2, LAM), (3, HEAD), (4, NO))], 1.5, 1.1), r"share of ten thousand runs above the mean", GREY_A),
                B.Panel(B.plot((lambda x: 0.9 * 2.718281828 ** (-9 * x), YES), (lambda x: 0.9 / (1 + 9 * x), GREY_C), w=7, h=3.0), r"in theory, faster than any power of $n$ (schematic)", YES),
                B.Panel(B.row(B.pic("dice", 2.4), pix.math(r"P > 0", HEAD, 150), buff=1.0), r"unlikely is not impossible", HEAD),
            ])
        self.clear_scene()
