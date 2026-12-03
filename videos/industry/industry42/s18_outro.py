from __future__ import annotations

from videos.industry.industry42.common import *  # noqa: F403


class Outro(VoiceoverScene):
    def construct(self):
        self.recap()
        self.close()

    def recap(self):
        lines = [("the chip makers are earning it back now, at two-thirds margins", CHIP),
                 ("the clouds earn on renting the machines, with trillions promised", CLOUD),
                 ("the labs sell tokens whose price their rivals keep pulling down", LAB),
                 ("and the bill, depreciation, arrives over the next five years", LOSS),
                 ("whether it is earned back depends on the customers at the top", APP)]
        g = VGroup(*[tx(t, 19, c, bold=True) for t, c in lines]).arrange(DOWN, aligned_edge=LEFT, buff=0.4).move_to([0, 0.0, 0])
        for r_ in g:
            if r_.width > 12.8:
                r_.scale_to_fit_width(12.8)
        beat(self,
             "So who is earning it back? <bookmark mark='a'/> The chip makers are, now, keeping two-thirds of every dollar. "
             "<bookmark mark='b'/> The clouds earn on renting out the machines, and hold trillions of dollars of promises. "
             "<bookmark mark='c'/> The labs sell tokens whose price their rivals keep pulling down, and must keep spending to "
             "stay ahead. <bookmark mark='d'/> The bill, depreciation, arrives over the next five years. <bookmark mark='e'/> And "
             "whether it is all earned back depends on the businesses and people at the top of the stack, paying for what the "
             "machines do.",
             base=[head("Who is earning it back")], steps=list(g))

    def close(self):
        pk = draw.chip_package(2.6).move_to([-3.0, -0.2, 0])
        net = draw.neural_net(2.6).move_to([3.0, -0.2, 0])
        nxt = tx("Next: Part 43, Banks", 26, STOCK, bold=True).move_to([0, -2.6, 0])
        with self.voiceover("A chip and a network: very expensive machines, and the software they run, each waiting to find "
                            "out what the other is worth. Next time, Act Eight begins with money itself: banks, the "
                            "businesses that lend what they borrow."):
            self.play(LaggedStart(FadeIn(pk), FadeIn(net), lag_ratio=0.3), run_time=2.0)
            self.play(FadeIn(nxt))
        self.clear_scene()
