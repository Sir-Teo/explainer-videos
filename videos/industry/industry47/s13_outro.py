from __future__ import annotations

from videos.industry.industry47.common import *  # noqa: F403


class Outro(VoiceoverScene):
    def construct(self):
        self.recap()
        self.close()

    def recap(self):
        lines = [("the company borrows to pay for itself, and repays from its cash", DEBT),
                 ("debt multiplies the good years, and the recession can take everything", OUT),
                 ("investors let you because, after fees, buyout funds have often paid", LP),
                 ("the firms earn fees every year, and carry when they sell", CARRY),
                 ("venture works the other way: no debt, many failures, a few huge wins", VC)]
        g = VGroup(*[tx(t, 19, c, bold=True) for t, c in lines]).arrange(DOWN, aligned_edge=LEFT, buff=0.4).move_to([0, 0.0, 0])
        for r_ in g:
            if r_.width > 12.8:
                r_.scale_to_fit_width(12.8)
        beat(self,
             "So how do you buy a company with its own money, and why does anyone let you? <bookmark mark='a'/> You borrow most "
             "of the price in the company's name, and it repays the debt from its own cash. <bookmark mark='b'/> The debt "
             "multiplies the good years, and a recession can take everything. <bookmark mark='c'/> Investors let you because, "
             "after fees, buyout funds have often paid them well, though less as the funds grew larger and in the wrong "
             "vintages. <bookmark mark='d'/> The firms earn fees every year and carry when they sell, and have become lenders "
             "and insurers too. <bookmark mark='e'/> And venture capital works the other way round: no debt, many failures, and a "
             "few winners that pay for all the rest.",
             base=[head("Other people's money, borrowed")], steps=list(g))

    def close(self):
        ck = draw.cookie(0.7).move_to([-3.2, 0.3, 0])
        rk = draw.rocket(2.0, accent=VC).move_to([3.0, 0.3, 0])
        nxt = tx("Next: Part 48, Payments", 26, STOCK, bold=True).move_to([0, -2.6, 0])
        with self.voiceover("One last scene. Someone buys a packet of Oreos and taps a card at the till. In a couple of seconds the "
                            "sale is approved; the money follows later, from the buyer's bank to the shop's, and several "
                            "companies each take a small slice on the way. Who are they, and why has nobody managed to compete "
                            "them away? Next time: payments."):
            self.play(LaggedStart(FadeIn(ck), FadeIn(rk), lag_ratio=0.3), run_time=2.0)
            self.play(FadeIn(nxt))
        self.clear_scene()
