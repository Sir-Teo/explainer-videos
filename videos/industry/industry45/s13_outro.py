from __future__ import annotations

from videos.industry.industry45.common import *  # noqa: F403


class Outro(VoiceoverScene):
    def construct(self):
        self.recap()
        self.close()

    def recap(self):
        lines = [("pooling makes one person's wild risk a tame average", FLOAT),
                 ("a premium prices the chance and size of a claim, plus costs", PREM),
                 ("the reserve is a forecast of what is still owed", EXP),
                 ("the float is paid in first and invested until the claims come", STOCK),
                 ("discipline through the cycle keeps the capital to grow", PROFIT)]
        g = VGroup(*[tx(t, 19, c, bold=True) for t, c in lines]).arrange(DOWN, aligned_edge=LEFT, buff=0.4).move_to([0, 0.0, 0])
        for r_ in g:
            if r_.width > 12.8:
                r_.scale_to_fit_width(12.8)
        beat(self,
             "So how does a business that expects to pay out most of what it takes in last for three centuries? "
             "<bookmark mark='a'/> By pooling, which turns one person's wild risk into a tame average. <bookmark mark='b'/> By "
             "pricing each policy for the chance and size of its claims, and its costs. <bookmark mark='c'/> By setting aside a "
             "reserve, a forecast, for what it still owes. <bookmark mark='d'/> By being paid first and investing the float until "
             "the claims come. <bookmark mark='e'/> And by keeping its price when rivals cut theirs, so that it has the capital "
             "to grow when the catastrophe comes and prices turn.",
             base=[head("Paid first, paying later")], steps=list(g))

    def close(self):
        um = draw.umbrella(2.4, color=PREM).move_to([-3.0, -0.1, 0])
        st = draw.storm(2.2).move_to([3.0, 0.3, 0])
        nxt = tx("Next: Part 46, Asset Management", 26, STOCK, bold=True).move_to([0, -2.6, 0])
        with self.voiceover("An umbrella and a storm: a promise, and the day it is called. Next time, the people who manage the "
                            "savings that insurers, pension funds and families hand them: asset management."):
            self.play(LaggedStart(FadeIn(um), FadeIn(st), lag_ratio=0.3), run_time=2.0)
            self.play(FadeIn(nxt))
        self.clear_scene()
