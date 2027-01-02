from __future__ import annotations

import numpy as np

from explainer import storyboard as B
from explainer.boards import picture
from explainer.industry import draw as D
from explainer.cs import *  # noqa: F403
from videos.cs.cs4.common import BG, CODE, COST, CTRL, DATA, FUNC, HEAD, INF, NO, PART, YES, bit_cells, load, sci

SIGN, EXP, FRAC = "#E5484D", "#4DABF7", "#69DB7C"


class Floats(WatchScene):
    def construct(self):
        self.card()
        self.way_in()
        self.layout()
        self.ruler()
        self.spacing()
        self.rounding()

    def way_in(self):
        with self.voiceover(
            "How far away is the Moon? About three hundred and eighty-four thousand kilometres. <bookmark "
            "mark='a'/> How thick is a hair? About seven hundredths of a millimetre. <bookmark mark='b'/> Nobody "
            "gives you the Moon to the nearest hair. You keep the first few digits, and then you say how big the "
            "thing is. <bookmark mark='c'/> A computer measures that way too. So its ruler has to be very "
            "strange."
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(B.row(D.moon(1.2), B.say_(r'384{,}000 km', '#FFD166', 120), buff=0.9), r"about"),
                B.Panel(B.row(Line(UP * 1.3, DOWN * 1.3, stroke_width=3, color='#B98A55'), B.say_(r'0.07 mm', '#5AC8FA', 120), buff=1.0), r"also about"),
                B.Panel(B.row(B.named(B.say_(r'3.84', '#4CD98A', 130), r'a few digits', GREY_A, 54), B.say_(r'$\times$', WHITE, 90), B.named(B.say_(r'$10^5$', '#FFD166', 130), r'how big', GREY_A, 54), buff=0.6), r"digits, and a size"),
                B.Panel(picture("ruler > ?"), r"what a strange ruler"),
            ])
        self.clear_scene()

    def card(self):
        self.chapter(10, r"Floating point", r"How do 32 bits cover 76 decades?", lit=(1985,), part=PART, said="Chapter ten. Floating point.")

    # ------------------------------------------------------------------
    def layout(self):
        d = load("floats")
        f = d["f32"][0]
        head = label(r"IEEE 754: \ scientific notation, \ in binary", font_size=36).to_edge(UP, buff=0.35)
        form = MathTex(r"x = (-1)^{s} \times 1.f \times 2^{\,e - 127},\quad 1\le e\le254", font_size=46, color=CODE).move_to(UP * 2.1)
        bits = f["bits"]
        cols = [SIGN] + [EXP] * 8 + [FRAC] * 23
        cells = bit_cells(bits, cell=0.36, font_size=22, colors=cols).move_to(UP * 0.7)
        braces = VGroup(Brace(cells[0], DOWN, color=SIGN), Brace(VGroup(*cells[1:9]), DOWN, color=EXP),
                        Brace(VGroup(*cells[9:]), DOWN, color=FRAC))
        bl = VGroup(MathTex(r"s = 0", font_size=26, color=SIGN).next_to(braces[0], DOWN, buff=0.1),
                    MathTex(rf"e = {f['e']}", font_size=26, color=EXP).next_to(braces[1], DOWN, buff=0.1),
                    MathTex(rf"f = {f['m']} / 2^{{23}}", font_size=26, color=FRAC).next_to(braces[2], DOWN, buff=0.1))
        val = MathTex(rf"0.1 \;\to\; 1.6000000238\ldots \times 2^{{-4}} = {f['exact']}", font_size=30,
                      color=YES).move_to(DOWN * 1.5)
        notes = VGroup(
            label(r"normal numbers: \ hidden leading 1; \ 24 significant bits in 23", font_size=24, color=GREY_A),
            label(r"bias 127: \ unsigned bits sort nonnegative finite values", font_size=24, color=GREY_A),
        ).arrange(DOWN, buff=0.15).to_edge(DOWN, buff=0.4)
        with self.voiceover(
            
            "In the early days every company had its own way of storing fractions. In 1985 a standard led by "
            "William Kahan put an end to that. <bookmark mark='a'/> A number is stored the way scientists write "
            "it, only in binary: a sign, a few digits, and a power of two. <bookmark mark='b'/> In thirty-two "
            "bits, that's one bit for the sign, eight for the power, and twenty-three for the digits. <bookmark "
            "mark='c'/> Here is zero point one. The number that is really stored is zero point one, zero zero "
            "zero, zero zero zero, one four nine and more. It's the closest float to a tenth, and it isn't a "
            "tenth. <bookmark mark='d'/> There are two neat tricks. In binary, the first digit of an ordinary "
            "number is always one, so there's no need to store it. And the power is stored with a fixed amount "
            "added, called a bias. That way, if you compare two positive floats as if they were whole numbers, "
            "you get the right order."
        ) as vo:
            self.play(FadeIn(head), FadeIn(form))
            vo.wait_until("a")
            self.play(Indicate(form, scale_factor=1.03))
            vo.wait_until("b")
            self.play(FadeIn(cells), Create(braces))
            vo.wait_until("c")
            self.play(FadeIn(bl), FadeIn(val))
            vo.wait_until("d")
            self.play(FadeIn(notes))
        self.wait(0.3)
        self.clear_scene()

    # ------------------------------------------------------------------
    def ruler(self):
        d = load("floats")["mini"]
        vals = d["values"]
        head = label(r"Every value of a 6-bit float", font_size=36).to_edge(UP, buff=0.35)
        fmt_ = label(r"1 sign bit, \ 3 exponent bits, \ 2 fraction bits: \ the same rules, \ shrunk", font_size=24,
                     color=GREY_A).next_to(head, DOWN, buff=0.2)
        ax = NumberLine(x_range=[0, 14, 1], length=12.6, color=GREY_C, include_numbers=True, font_size=20).move_to(
            DOWN * 0.2)
        ticks = VGroup()
        for v in vals:
            col = INF if v["kind"] == "sub" else FUNC
            ticks.add(Line(ax.n2p(v["v"]) + DOWN * 0.0, ax.n2p(v["v"]) + UP * 0.55, color=col, stroke_width=3))
        spacing = VGroup(*[label(t, font_size=22, color=HEAD).move_to(ax.n2p(x) + UP * 1.0)
                           for x, t in ((1.5, r"spacing $\tfrac14$"), (3.0, r"$\tfrac12$"), (6.0, r"$1$"),
                                        (11.0, r"$2$"))])
        brace_note = label(r"each power of two starts a new band, \ with twice the spacing", font_size=26,
                           color=GREY_A).to_edge(DOWN, buff=1.2)
        sub_note = label(r"near zero: \ \textit{subnormals}, \ evenly spaced, \ fill the gap", font_size=26,
                         color=INF).to_edge(DOWN, buff=0.55)
        with self.voiceover(
            "To see the shape of this ruler, shrink the format until every value fits on the screen. "
            "<bookmark mark='a'/> Six bits: a sign, three bits of exponent and two of fraction. Here are all of its "
            "positive finite values. <bookmark mark='b'/> Between one and two there are four of them, a quarter apart. "
            "Between two and four, four more, half apart; between four and eight, four more, one apart. Every power of "
            "two begins a new band, with the same number of marks and twice the spacing. The ruler is uniform in "
            "relative terms, logarithmic in absolute ones. <bookmark mark='c'/> Near zero, a special rule takes over. "
            "When the exponent field is all zeros, the hidden leading one becomes a zero, and the values continue "
            "evenly down to zero. These are the subnormal numbers."
        ) as vo:
            self.play(FadeIn(head), FadeIn(fmt_), Create(ax))
            vo.wait_until("a")
            self.play(LaggedStart(*[Create(t) for t in ticks], lag_ratio=0.04), run_time=2.0)
            vo.wait_until("b")
            self.play(LaggedStart(*[FadeIn(s) for s in spacing], lag_ratio=0.3), FadeIn(brace_note))
            vo.wait_until("c")
            self.play(*[t.animate.set_stroke(width=5) for t, v in zip(ticks, vals) if v["kind"] == "sub"],
                      FadeIn(sub_note))
        self.wait(0.3)
        self.clear_scene()

    # ------------------------------------------------------------------
    def spacing(self):
        self.ask(r"Is 16{,}777{,}217 a 32-bit float?", [r"yes", r"no"], 1,
                 say="Sixteen million, seven hundred and seventy-seven thousand, two hundred and seventeen. Can a thirty-two-bit "
                     "float hold it exactly?",
                 reveal="No. It's two to the twenty-four plus one, and above two to the twenty-four floats step by two.")
        d = load("floats")
        head = label(r"ulp and machine epsilon", font_size=38).to_edge(UP, buff=0.35)
        ax = Axes(x_range=[-3, 4, 1], y_range=[0, 1.2, 0.5], x_length=7.0, y_length=3.0, tips=False,
                  axis_config={"color": GREY_C, "font_size": 18}).move_to(LEFT * 3.0 + DOWN * 0.6)
        xl = VGroup(*[MathTex(rf"2^{{{k}}}", font_size=20, color=GREY_B).next_to(ax.c2p(k, 0), DOWN, buff=0.15)
                      for k in range(-3, 5)])
        # relative spacing ulp(x)/x, in units of 2^-23: a sawtooth between 1/2 and 1
        xs = np.linspace(-3, 3.999, 800)
        ys = 2.0 ** np.floor(xs) / 2.0 ** xs
        saw = VMobject(color=FUNC, stroke_width=3).set_points_as_corners([ax.c2p(x, y) for x, y in zip(xs, ys)])
        yl = MathTex(r"\frac{\mathrm{ulp}(x)}{x} \ \text{in units of } 2^{-23}", font_size=26, color=FUNC).next_to(
            ax, UP, buff=0.15)
        side = VGroup(
            MathTex(r"\mathrm{ulp}(1) = 2^{-23} \approx 1.19 \times 10^{-7}", font_size=30, color=GREY_A),
            MathTex(r"\varepsilon_{32} = 2^{-23}, \quad \varepsilon_{64} = 2^{-52} \approx 2.2 \times 10^{-16}",
                    font_size=30, color=GREY_A),
            MathTex(r"u = \tfrac12 \varepsilon:\ |\text{relative error}|\le u\ \text{(normal range)}", font_size=28, color=HEAD),
            MathTex(r"2^{24} + 1 = 16{,}777{,}217 \ \to\ 16{,}777{,}216", font_size=30, color=NO),
            label(r"the first integer a 32-bit float cannot hold", font_size=22, color=GREY_B),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.28).move_to(RIGHT * 1.2 + UP * 0.2, aligned_edge=LEFT)
        with self.voiceover(
            
            "The gap between one float and the next has a name: an ulp, a unit in the last place. <bookmark "
            "mark='a'/> In thirty-two bits, the gap just above one is about one ten-millionth. Above two it's "
            "twice that, and so on. Divide the gap by the number itself, and you get this sawtooth, which never "
            "strays by more than a factor of two. So big floats and small ones are about equally precise, for "
            "their size. <bookmark mark='b'/> The gap above one is called machine epsilon. Round any number to "
            "the nearest float, and you're off by at most half of that, relative to the number. We call that half "
            "u. With sixty-four bits, you get about sixteen decimal digits. <bookmark mark='c'/> And here's a "
            "surprise. Above sixteen million or so, the gap in thirty-two bits is two. The odd numbers are simply "
            "gone. Sixteen million, seven hundred and seventy-seven thousand, two hundred and seventeen gets "
            "rounded to the even number below it."
        ) as vo:
            self.play(FadeIn(head), Create(ax), FadeIn(xl), FadeIn(yl))
            vo.wait_until("a")
            self.play(Create(saw), run_time=2.0)
            self.play(FadeIn(side[0]))
            vo.wait_until("b")
            self.play(FadeIn(side[1]), FadeIn(side[2]))
            vo.wait_until("c")
            self.play(FadeIn(side[3]), FadeIn(side[4]))
        self.wait(0.3)
        self.clear_scene()


    # ------------------------------------------------------------------
    def rounding(self):
        head = label(r"The rule that makes floating point usable", font_size=36).to_edge(UP, buff=0.35)
        rule = MathTex(r"\mathrm{fl}(x \circ y) = \mathrm{round}(x \circ y), \qquad \circ \in \{+, -, \times, \div, "
                       r"\sqrt{\ }\}", font_size=40, color=CODE).move_to(UP * 1.9)
        cap = label(r"the exact answer, \ then rounded once: \ \textit{correctly rounded}", font_size=28,
                    color=YES).next_to(rule, DOWN, buff=0.3)
        ax = NumberLine(x_range=[0, 4, 1], length=8.0, color=GREY_C).move_to(DOWN * 0.7)
        marks = VGroup(*[Line(ax.n2p(k) + DOWN * 0.15, ax.n2p(k) + UP * 0.15, color=FUNC, stroke_width=4)
                         for k in range(5)])
        ml = VGroup(*[MathTex(t, font_size=24, color=FUNC).next_to(ax.n2p(k), DOWN, buff=0.25)
                      for k, t in enumerate([r"1.00", r"1.01", r"1.10", r"1.11", r"10.0"])])
        true_ = ValueTracker(1.3)
        dot = always_redraw(lambda: Dot(ax.n2p(true_.get_value()), radius=0.09, color=HEAD))
        arrow = always_redraw(lambda: Arrow(ax.n2p(true_.get_value()) + UP * 0.5,
                                            ax.n2p(round_even(true_.get_value())) + UP * 0.12, buff=0.02,
                                            stroke_width=3, color=HEAD, max_tip_length_to_length_ratio=0.25))
        ties = label(r"exactly halfway: \ round to the neighbour whose last bit is 0 \ (ties to even)", font_size=26,
                     color=GREY_A).to_edge(DOWN, buff=1.0)
        modes = note(r"also: \ toward $0$, \ toward $+\infty$, \ toward $-\infty$ \ (interval arithmetic, chapter 13)",
                     font_size=22).to_edge(DOWN, buff=0.45)
        with self.voiceover(
            "The heart of the standard is one sentence. <bookmark mark='a'/> The result of adding, subtracting, "
            "multiplying, dividing or taking a square root must be the exact mathematical answer, rounded once to the "
            "nearest float. The hardware may use any method it likes inside, extra bits, the SRT divider, Newton's "
            "iteration, but what comes out must be as if it had computed exactly. <bookmark mark='b'/> On a ruler with "
            "two fraction bits, the true result is rounded to the nearest mark. <bookmark mark='c'/> When it lands "
            "exactly halfway, it goes to the neighbour whose last bit is zero, so that ties do not drift upwards on "
            "average. <bookmark mark='d'/> This rule is what makes error analysis possible: every operation is exact, "
            "up to one rounding, with a relative error no bigger than u. The next chapter is about what happens when "
            "many such small errors meet."
        ) as vo:
            self.play(FadeIn(head), FadeIn(rule))
            vo.wait_until("a")
            self.play(Indicate(rule, scale_factor=1.02), FadeIn(cap))
            vo.wait_until("b")
            self.play(Create(ax), FadeIn(marks), FadeIn(ml), FadeIn(dot), FadeIn(arrow))
            self.play(true_.animate.set_value(2.35), run_time=2.0)
            vo.wait_until("c")
            self.play(true_.animate.set_value(2.5), run_time=1.0)
            self.play(FadeIn(ties))
            self.play(true_.animate.set_value(1.5), run_time=1.0)
            vo.wait_until("d")
            self.play(FadeIn(modes))
        self.wait(0.3)
        self.clear_scene()
        self.checkpoint(
            [(r"Why isn't $0.1 + 0.2$ exactly $0.3$?", r"One tenth has no finite expansion in binary"),
             (r"What does IEEE 754 promise for $+$, $-$, $\times$, $\div$, $\sqrt{}$?",
              r"The exact answer, rounded once")],
            narration="Checkpoint. Why is zero point one plus zero point two not zero point three? And what does the IEEE "
                      "standard promise for the basic operations?",
            answers_narration="One tenth has no finite binary expansion, so it is rounded before you start. And the standard "
                              "promises the exact answer, rounded once.")


def round_even(x: float) -> float:
    k = np.floor(x)
    fpart = x - k
    if abs(fpart - 0.5) < 1e-9:
        return k if int(k) % 2 == 0 else k + 1
    return float(np.round(x))
