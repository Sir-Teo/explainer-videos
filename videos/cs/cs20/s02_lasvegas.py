from __future__ import annotations

import math

from explainer import storyboard as B
from explainer.boards import picture
from explainer.cs import pics as pix
from explainer.cs import *  # noqa: F403
from videos.cs.cs20.common import (BG, CTRL, DATA, HEAD, LAM, NO, PART, YES, grid_table, load, mono, words)


def histogram(counts, width=5.4, height=2.4, color=DATA):
    top = max(counts)
    bw = width / len(counts)
    bars = VGroup(*[Rectangle(width=bw * 0.9, height=max(height * c / top, 0.02), stroke_width=0, fill_color=color,
                              fill_opacity=0.85) for c in counts])
    for k, b in enumerate(bars):
        b.move_to([k * bw - width / 2 + bw / 2, b.height / 2, 0])
    base = Line([-width / 2 - 0.1, 0, 0], [width / 2 + 0.1, 0, 0], color=GREY_C, stroke_width=1.5)
    return VGroup(base, bars)


class LasVegas(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.two_kinds()
        self.quicksort()
        self.amplify()

    def way_in(self):
        with self.voiceover(
            "Your keys are in one of ten drawers, and the taxi is coming. <bookmark mark='a'/> You can open "
            "drawers until you find them. You'll have your keys, but who knows when. <bookmark mark='b'/> Or you "
            "can look for one minute and then leave. You'll be on time, perhaps without your keys. <bookmark "
            "mark='c'/> Either way you're gambling. Which gamble can you make safe?"
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(picture("house_key > taxi"), r"keys lost, taxi coming"),
                B.Panel(B.row(picture('house_key').scale_to_fit_height(2.2), pix.tick(1.1), B.pic('clock', 2.5), B.say_('?', '#FFD166', 130), buff=0.5), r"sure to find them, but when?"),
                B.Panel(B.row(B.pic('clock', 2.5), pix.tick(1.1), picture('house_key').scale_to_fit_height(2.2), B.say_('?', '#FFD166', 130), buff=0.5), r"on time, but with the keys?"),
                B.Panel(picture("dice > shield_check"), r"which gamble can be made safe?"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(1, r"Las Vegas and Monte Carlo", r"What can a coin flip buy?", lit=(1949,), extra=((1949, r"the Monte Carlo method"),), part=PART, said='Chapter one. Las Vegas and Monte Carlo.')

    def two_kinds(self):
        head = label(r"Two ways to gamble", font_size=36).to_edge(UP, buff=0.35)
        lv = VGroup(
            label(r"\textbf{Las Vegas}", font_size=32, color=YES),
            label(r"always right", font_size=24, color=WHITE),
            label(r"the running time is random", font_size=22, color=GREY_A),
            label(r"randomized quicksort, \ hashing", font_size=20, color=GREY_B),
        ).arrange(DOWN, buff=0.25)
        mc = VGroup(
            label(r"\textbf{Monte Carlo}", font_size=32, color=LAM),
            label(r"a prescribed time bound", font_size=24, color=WHITE),
            label(r"the answer may be wrong, \ with probability $\le \varepsilon$", font_size=22, color=GREY_A),
            label(r"Freivalds, \ Karger, \ Miller--Rabin", font_size=20, color=GREY_B),
        ).arrange(DOWN, buff=0.25)
        VGroup(lv, mc).arrange(RIGHT, buff=1.6).move_to(UP * 0.4)
        div = DashedLine(UP * 2.0, DOWN * 1.2, color=GREY_D).move_to((lv.get_right() + mc.get_left()) / 2 * RIGHT
                                                                    + UP * 0.4)
        foot = label(r"in both, \ the coins are the algorithm's own: \ no assumption about the input", font_size=22,
                     color=HEAD).to_edge(DOWN, buff=0.8)
        with self.voiceover(
            (
            
            "A program that flips coins can gamble in two ways. <bookmark mark='a'/> A Las Vegas algorithm is "
            "always right, but you never know how long it will take. Quicksort with random choices is one. "
            "<bookmark mark='b'/> A Monte Carlo algorithm always stops on time, but the answer may be wrong. If "
            "you know how likely that is, you can often run it again and make the risk smaller. <bookmark "
            "mark='c'/> And we never assume the input is a nice one. It can be the worst there is. The only luck "
            "is in the program's own coins."
        )
        ) as vo:
            self.play(FadeIn(head))
            vo.wait_until("a")
            self.play(FadeIn(lv, shift=UP * 0.1), Create(div))
            vo.wait_until("b")
            self.play(FadeIn(mc, shift=UP * 0.1))
            vo.wait_until("c")
            self.play(FadeIn(foot))
        self.wait(0.3)
        self.clear_scene()

    def quicksort(self):
        d = load("lasvegas")
        head = label(rf"Las Vegas: \ quicksort on {words(d['n'])} keys, \ {d['runs']} runs", font_size=32
                     ).to_edge(UP, buff=0.35)
        h = histogram(d["hist"], color=YES).move_to(LEFT * 2.6 + DOWN * 0.6)
        lo, hi = d["edges"][0], d["edges"][-1]
        ticks = VGroup(label(words(round(lo)), font_size=16, color=GREY_B).next_to(h[0].get_left(), DOWN, buff=0.15),
                       label(words(round(hi)), font_size=16, color=GREY_B).next_to(h[0].get_right(), DOWN, buff=0.15))
        cap = label(r"comparisons in one run", font_size=18, color=GREY_A).next_to(h, DOWN, buff=0.55)
        ex = d["expected"]
        x_ex = h[0].get_left()[0] + 0.1 + (ex - lo) / (hi - lo) * (h[0].width - 0.2)
        mark = DashedLine([x_ex, h[0].get_y(), 0], [x_ex, h[0].get_y() + 2.7, 0], color=HEAD, stroke_width=2)
        side = VGroup(
            label(rf"mean: \ {words(round(d['mean']))}", font_size=22, color=YES),
            label(rf"exact expectation: \ $2(n+1)H_n - 4n = {words(round(ex))}$", font_size=22, color=HEAD),
            label(rf"spread: \ {words(round(d['sd']))} \ (one standard deviation)", font_size=22, color=GREY_A),
            label(rf"slowest of {d['runs']}: \ {words(d['max'])}", font_size=22, color=GREY_A),
            label(rf"the worst case, \ $\binom{{n}}{{2}}$: \ {words(round(d['worst']))}", font_size=22, color=NO),
            label(r"every run sorted correctly", font_size=22, color=WHITE),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.3).to_edge(RIGHT, buff=0.5).shift(DOWN * 0.3)
        with self.voiceover(
            (
            f'Here is a Las Vegas algorithm at work: quicksort with random pivots on '
            f"{words(d['n'])}"
            f' keys, run '
            f"{d['runs']}"
            f" times. Each bar counts the runs that made that many comparisons. <bookmark mark='a'/> The average was "
            f"{words(round(d['mean']))}"
            f", and Part 16's exact formula predicts "
            f'{words(round(ex))}'
            f". <bookmark mark='b'/> The runs spread by about "
            f"{words(round(d['sd']))}"
            f' either side, and the slowest made '
            f"{words(d['max'])}"
            f". <bookmark mark='c'/> The worst case, about two million comparisons, is possible in principle, but it "
            f'needs a long run of terrible pivots, and its probability is far too small to observe. <bookmark '
            f"mark='d'/> And every single run sorted the keys correctly. Only the time was a gamble."
        )
        ) as vo:
            self.play(FadeIn(head), FadeIn(h[0]), FadeIn(ticks), FadeIn(cap))
            self.play(LaggedStart(*[GrowFromEdge(b, DOWN) for b in h[1]], lag_ratio=0.05), run_time=2.0)
            vo.wait_until("a")
            self.play(Create(mark), FadeIn(side[0]), FadeIn(side[1]))
            vo.wait_until("b")
            self.play(FadeIn(side[2]), FadeIn(side[3]))
            vo.wait_until("c")
            self.play(FadeIn(side[4]))
            vo.wait_until("d")
            self.play(FadeIn(side[5]))
        self.wait(0.3)
        self.clear_scene()

    def amplify(self):
        self.wrong_idea(r"An algorithm that flips coins \\ can't be trusted",
                        r"Its error can be made smaller \\ than the chance of a hardware fault",
                        narration="An algorithm that flips coins sounds unreliable. How can you trust an answer that's only "
                                  "probably right?",
                        right_narration="Because the error can be pushed lower than the chance that the hardware itself fails, "
                                        "with a few repetitions.")
        self.clear_scene()
        self.ask(r"A test that wrongly accepts with probability at most $\tfrac12$. \\ Run it 20 times independently:",
                 [r"error at most $1/40$", r"error at most one in a million"], 1,
                 say="A test that wrongly accepts at most half the time. Run it twenty times, independently. What's the error "
                     "now?",
                 reveal="At most one in a million: a half to the twentieth.")
        d = load("lasvegas")
        head = label(r"Monte Carlo: \ shrinking the error", font_size=34).to_edge(UP, buff=0.35)
        one = VGroup(
            label(r"Freivalds: \ a wrong product passes with probability $\le \tfrac12$; \ rejection certifies error",
                  font_size=22, color=WHITE),
            MathTex(r"\Pr[\text{all } k \text{ independent runs wrong}] \le \left(\tfrac12\right)^k", font_size=34,
                    color=LAM),
        ).arrange(DOWN, buff=0.3)
        rows = [[str(r["rounds"]), (rf"${r['error']:.3g}$" if r["error"] > 1e-3 else
                                    rf"${r['error'] * 10 ** -math.floor(math.log10(r['error'])):.1f} \times "
                                    rf"10^{{{math.floor(math.log10(r['error']))}}}$")]
                for r in d["amplify"]]
        tab = grid_table([r"runs $k$", r"chance of an error"], rows, widths=[2.0, 3.6], row_h=0.44, font_size=21,
                         mono_cols=(0,), colors=[[LAM, LAM]] * len(rows))
        two = VGroup(
            label(r"\textbf{two-sided error}: \ right with probability $p > \tfrac12$; \ take the majority of $k$",
                  font_size=22, color=WHITE),
            MathTex(r"\Pr[\text{majority wrong}] \le e^{-2k\,(p - 1/2)^2}", font_size=34, color=CTRL),
            label(r"Hoeffding's inequality \ (\textit{AI, Built}, Part 5)", font_size=18, color=GREY_B),
        ).arrange(DOWN, buff=0.25)
        one.next_to(head, DOWN, buff=0.45)
        tab.next_to(one, DOWN, buff=0.4).to_edge(LEFT, buff=0.7)
        two.next_to(one, DOWN, buff=0.5).shift(RIGHT * 2.6)
        if two.width > 6.6:
            two.width = 6.6
        two.to_edge(RIGHT, buff=0.5)
        with self.voiceover(
            (
            
            "A test that misses half the mistakes sounds useless. It isn't. <bookmark mark='a'/> The next chapter "
            "has one that checks a product. If it says wrong, the product is wrong. But a wrong one slips through "
            "up to half the time. So toss new coins and run it again, and believe the product only if it passes "
            "every time. After k rounds, a wrong one gets through at most one time in two to the k. <bookmark "
            "mark='b'/> Ten rounds make that one in a thousand. Forty make it one in a trillion. <bookmark "
            "mark='c'/> Some tests can be wrong either way. If they're right more than half the time, run many "
            "and take a vote. The risk of a wrong vote shrinks just as fast, but the closer to a half you start, "
            "the more runs you need."
        )
        ) as vo:
            self.play(FadeIn(head))
            vo.wait_until("a")
            self.play(FadeIn(one))
            vo.wait_until("b")
            self.play(FadeIn(tab))
            vo.wait_until("c")
            self.play(FadeIn(two))
        self.wait(0.3)
        self.clear_scene()
