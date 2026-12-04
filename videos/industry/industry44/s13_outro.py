from __future__ import annotations

from videos.industry.industry44.common import *  # noqa: F403


class Outro(VoiceoverScene):
    def construct(self):
        self.recap()
        self.close()

    def recap(self):
        lines = [("advice: judgement and relationships, paid mostly when deals close", ADV),
                 ("underwriting: selling new securities, for seven per cent and a first-day pop", UW),
                 ("markets: immediacy, paid by the spread, at the cost of risk", EQ),
                 ("financing: lending to traders, steady until a client fails", FIN),
                 ("the people keep a third to two-thirds; leverage and pay fell after 2008", STAFF)]
        g = VGroup(*[tx(t, 19, c, bold=True) for t, c in lines]).arrange(DOWN, aligned_edge=LEFT, buff=0.4).move_to([0, 0.0, 0])
        for r_ in g:
            if r_.width > 12.8:
                r_.scale_to_fit_width(12.8)
        beat(self,
             "What, then, are the fees for? <bookmark mark='a'/> For advice: judgement and relationships, paid mostly when the deal "
             "closes. <bookmark mark='b'/> For underwriting: finding buyers for new securities, at seven per cent on a mid-sized "
             "listing, with a first-day jump that often costs the company more. <bookmark mark='c'/> For immediacy: a dealer "
             "that buys now what a client cannot sell now, paid by the spread and exposed to whatever it is left holding. "
             "<bookmark mark='d'/> For financing: lending to traders, steady until a client fails. <bookmark mark='e'/> And of the "
             "money, the people keep between a third and two-thirds, a smaller share than before 2008, when the firms borrowed "
             "more and paid more.",
             base=[head("What the fees are for")], steps=list(g))

    def close(self):
        homes = VGroup(*[draw.house(1.1) for _ in range(5)]).arrange(RIGHT, buff=0.35).move_to([-1.2, -1.0, 0])
        cloud = draw.storm(2.4).move_to([4.2, 1.6, 0])
        paid = VGroup(tx("this year's premiums: paid", 18, PROFIT, bold=True),
                      tx("this year's claims: unknown, perhaps for decades", 18, LOSS, bold=True)
                      ).arrange(DOWN, aligned_edge=LEFT, buff=0.15).move_to([-1.2, 1.4, 0])
        nxt = tx("Next: Part 45, Insurance", 26, STOCK, bold=True).move_to([0, -2.9, 0])
        with self.voiceover("Picture a row of houses on a coast, and a storm far out at sea. Every owner has already paid this "
                            "year's premium. The company that took the money will not know its bill until the storm has passed, "
                            "and for some kinds of cover not for decades. How do you price a promise whose cost you learn last? "
                            "Next time: insurance."):
            self.play(LaggedStart(*[FadeIn(h, shift=UP * 0.1) for h in homes], lag_ratio=0.15), run_time=1.6)
            self.play(FadeIn(cloud, shift=LEFT * 0.4), run_time=1.2)
            self.play(FadeIn(paid[0]), run_time=0.8)
            self.play(FadeIn(paid[1]), run_time=0.8)
            self.play(FadeIn(nxt))
        self.clear_scene()
