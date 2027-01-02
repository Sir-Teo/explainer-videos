from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B
from explainer.cs import pics as pix

from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs19.common import (BG, CODE, COST, CTRL, DATA, FUNC, HEAD, LAM, NO, PART, YES, grid_table, load,
                                   mono, words)


def dur(s):
    if s >= 3600:
        return rf"{s / 3600:.0f} hours"
    if s >= 1:
        return rf"{s:.2f} s"
    return rf"{s * 1000:.1f} ms"


class Hook(WatchScene):
    def construct(self):
        self.school()
        self.million()
        self.title(PART)

    def school(self):
        with self.voiceover(
            "Multiply two numbers, each a million digits long. <bookmark mark='a'/> The way you learned at "
            "school, that takes a million million small multiplications. At one a second, you would need more "
            "than thirty thousand years. <bookmark mark='b'/> For as long as people had been multiplying, nobody "
            "had found a way that was really better. In 1960 Andrey Kolmogorov, one of the greatest "
            "mathematicians alive, told his seminar that there wasn't one. <bookmark mark='c'/> Within a week, a "
            "student of twenty-three had found it. <bookmark mark='d'/> What did he see that everyone else had "
            "missed?"
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.row(B.say_(r'7294\ldots', '#5AC8FA', 100), B.say_(r'$\times$'), B.say_(r'5813\ldots', '#FFD166', 100), buff=0.6), r"a million digits each"),
                B.Panel(picture("hourglass > calendar*6"), r"by hand: thirty thousand years"),
                B.Panel(picture("p1 > megaphone > p10"), r"``there is no better way''"),
                B.Panel(picture("calendar > light_bulb"), r"one week later"),
                B.Panel(picture("multiply_tree > ?"), r"what had everyone missed?"),
            ])
        self.clear_scene()

    def million(self):
        d = load("pi")
        head = label(r"A million digits of $\pi$", font_size=36).to_edge(UP, buff=0.35)
        digits = d["head"]
        lines = VGroup(*[mono(digits[i:i + 26], 26, DATA) for i in range(0, 52, 26)]).arrange(DOWN, buff=0.12)
        dots = mono("...", 26, GREY_B)
        tail = mono("..." + d["tail"], 26, HEAD)
        VGroup(lines, dots, tail).arrange(DOWN, buff=0.25).move_to(UP * 0.6)
        series = MathTex(r"\frac{1}{\pi} = 12 \sum_{k=0}^{\infty} \frac{(-1)^k (6k)!\,(13591409 + 545140134\,k)}"
                         r"{(3k)!\,(k!)^3\,640320^{3k + 3/2}}", font_size=30, color=GREY_A).to_edge(DOWN, buff=1.5)
        t = label(rf"the Chudnovskys' series \ (1988), \ in Python, \ on this machine: \ {d['seconds']:.0f} seconds",
                  font_size=22, color=YES).next_to(series, DOWN, buff=0.3)
        certificate = VGroup(
            MathTex(r"L \le \pi\,10^D \le U,\qquad \lfloor L\rfloor=\lfloor U\rfloor",font_size=27,color=HEAD),
            label("series bound + integer square-root bound + guard digits",font_size=19,color=GREY_A),
        ).arrange(DOWN,buff=.12).to_edge(DOWN,buff=.22)
        with self.voiceover(
            
            "Here is what ideas like his can do. These are the first digits of pi, and the last ten of a million, "
            "worked out on the machine that made this film. <bookmark mark='a'/> Two brothers, David and Gregory "
            "Chudnovsky, found a formula that gives about fourteen more digits with every term. <bookmark "
            "mark='b'/> Adding up that many terms means multiplying enormous numbers, again and again. Done the "
            "school way, it would be hopeless. Done cleverly, it takes the time you see on the screen, with every "
            "digit guaranteed."
        ) as vo:
            self.play(FadeIn(head), FadeIn(lines), FadeIn(dots), FadeIn(tail))
            vo.wait_until("a")
            self.play(FadeIn(series))
            vo.wait_until("b")
            self.play(FadeIn(t),FadeIn(certificate))
        self.wait(0.3)
        self.clear_scene()
