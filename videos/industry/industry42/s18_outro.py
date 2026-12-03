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
                 ("whether it is earned back depends on the customers at the top", APP),
                 ("while open models, the grid and four rulebooks move where the profit stops", STOCK)]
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
             "machines do. <bookmark mark='f'/> Meanwhile, free open models, the slow arrival of power and four very different "
             "rulebooks keep moving the place where the profit stops.",
             base=[head("Who is earning it back")], steps=list(g))

    def close(self):
        bank = draw.bank_building(3.0).move_to([0, 0.4, 0])
        q = tx("What does a bank sell, and why can one that was profitable on Wednesday be gone by Friday?", 20, WHITE,
               bold=True).move_to([0, -1.6, 0])
        if q.width > 12.6:
            q.scale_to_fit_width(12.6)
        nxt = tx("Next: Part 43, Banks", 26, STOCK, bold=True).move_to([0, -2.6, 0])
        with self.voiceover("Every dollar in this film was lent or invested by someone before it was spent: deposits, "
                            "loans, bonds and shares, gathered and passed on. Next time, Act Eight begins with money "
                            "itself. A bank borrows from people who can take their money back any morning, and lends it out "
                            "for years. So what does a bank actually sell, and why can one that was profitable on Wednesday "
                            "be gone by Friday? Part forty-three: banks."):
            self.play(FadeIn(bank, shift=UP * 0.2), run_time=1.6)
            self.play(FadeIn(q, shift=UP * 0.1), run_time=1.2)
            self.play(FadeIn(nxt))
        self.clear_scene()
