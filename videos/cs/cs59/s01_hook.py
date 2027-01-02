from __future__ import annotations

from explainer import storyboard as B
from explainer.boards import picture
from explainer.cs import *  # noqa: F403
from videos.cs.cs59.common import BG, DATA, HEAD, KERN, LAM, NO, PART, YES, load

PALETTE = [YES, DATA, HEAD, NO, LAM, KERN]


class Hook(WatchScene):
    def construct(self):
        self.liar()
        self.ring()
        self.title(PART)

    def liar(self):
        with self.voiceover(
            "Three friends are deciding by text message whether to meet tonight. <bookmark mark='a'/> Two of them "
            "are honest. One is a liar, and you don't know which. <bookmark mark='b'/> The liar tells you yes, "
            "and tells your other friend no. So you compare notes, and your stories don't match. <bookmark "
            "mark='c'/> Is the liar the one who told you yes? Or is it the friend who says they heard no? From "
            "where you sit, both look exactly the same. <bookmark mark='d'/> With three people, no plan can save "
            "you. With four, one can. Computers have this problem too, whenever one of them breaks in the worst "
            "possible way."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(picture("phone*3"), r"three friends, one decision"),
                B.Panel(picture("p3/1"), r"one of them is lying"),
                B.Panel(B.row(B.say_(r'yes', '#4CD98A', 130), B.pic('envelope', 2.2), B.say_(r'no', '#FF7A7A', 130), buff=0.9), r"a different story for each"),
                B.Panel(picture("mask or mask"), r"who is the liar?"),
                B.Panel(picture("p4/1"), r"three can't win. Four can"),
            ])
        self.clear_scene()

    def ring(self):
        c = load("cv")
        head = label(r"A million processes, \ seven rounds", font_size=36).to_edge(UP, buff=0.3)
        n = len(c["trace"][0])
        dots = VGroup()
        for i in range(n):
            d = Circle(radius=0.2, stroke_color=GREY_B, stroke_width=1.5, fill_color=BG, fill_opacity=1)
            dots.add(d)
        dots.arrange(RIGHT, buff=0.14).next_to(head, DOWN, buff=1.2)
        arrows = VGroup(*[Line(dots[i].get_right(), dots[i + 1].get_left(), stroke_width=1.5, color=GREY_C) for i in range(n - 1)])
        cap = label(rf"{n} neighbours on a ring of {c['n']:,}; \ each knows only its own id and its successor's",
                    font_size=19, color=GREY_A).next_to(dots, DOWN, buff=0.35)

        def labels(vals, small):
            g = VGroup()
            for d, v in zip(dots, vals):
                t = label(str(v), font_size=16 if not small else 20,
                          color=WHITE if not small else PALETTE[v % 6] if v < 6 else WHITE)
                if t.width > 0.34:
                    t.width = 0.34
                g.add(t.move_to(d))
            return g

        cur = labels(c["trace"][0], False)
        counter = label(rf"round 0: \ {c['colours'][0]:,} colours", font_size=24, color=HEAD).next_to(cap, DOWN,
                                                                                                    buff=0.5)
        foot = wrapped_label(r"Cole and Vishkin \ (1986): \ compare your colour with your successor's, \ keep the "
                             r"position of the first differing bit and its value; \ colours shrink from $b$ bits to "
                             r"about $\log b$ each round", 12.4, font_size=19, color=GREY_A).to_edge(DOWN, buff=0.4)
        with self.voiceover(
            "A million processes stand in a ring, each knowing only its own identifier and its successor's. They "
            "must colour themselves with three colours so that no two neighbours match. <bookmark mark='a'/> At the "
            "start every identifier is its own colour: a million colours. <bookmark mark='b'/> In each round, every "
            "process compares its colour with its successor's, finds the first bit where they differ, and takes as "
            "its new colour that bit's position and value. Neighbours still differ, and a colour of b bits shrinks "
            "to about log b bits. <bookmark mark='c'/> A million colours become thirty-eight, then twelve, then "
            "eight, then six, and three more rounds remove the colours above two. <bookmark mark='d'/> Seven rounds "
            "for a million processes, and it would be only a little more for a billion: the number of times you "
            "take a logarithm before reaching one, written log star."
        ) as vo:
            self.play(FadeIn(head), FadeIn(dots), FadeIn(arrows), FadeIn(cap))
            vo.wait_until("a")
            self.play(FadeIn(cur), FadeIn(counter))
            vo.wait_until("b")
            self.play(FadeIn(foot))
            vo.wait_until("c")
            for r in range(1, len(c["trace"])):
                vals = c["trace"][r]
                new = labels(vals, True)
                cnt = label(rf"round {r}: \ {c['colours'][r]:,} colours", font_size=24, color=HEAD).move_to(counter)
                fills = [d.animate.set_fill(PALETTE[v] if v < 6 else BG, opacity=0.35 if v < 6 else 1)
                         for d, v in zip(dots, vals)]
                self.play(Transform(cur, new), Transform(counter, cnt), *fills, run_time=0.9)
            vo.wait_until("d")
            self.play(Indicate(counter, color=YES))
        self.wait(0.4)
        self.clear_scene()

_ = (BG, DATA, KERN, LAM, NO, YES)
