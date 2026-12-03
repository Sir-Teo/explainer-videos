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
             "So what are the fees for? <bookmark mark='a'/> For advice: judgement and relationships, paid mostly when the deal "
             "closes. <bookmark mark='b'/> For underwriting: finding buyers for new securities, at seven per cent on a mid-sized "
             "listing, with a first-day jump that often costs the company more. <bookmark mark='c'/> For immediacy: a dealer "
             "that buys now what a client cannot sell now, paid by the spread and exposed to whatever it is left holding. "
             "<bookmark mark='d'/> For financing: lending to traders, steady until a client fails. <bookmark mark='e'/> And of the "
             "money, the people keep between a third and two-thirds, a smaller share than before 2008, when the firms borrowed "
             "more and paid more.",
             base=[head("What the fees are for")], steps=list(g))

    def close(self):
        bk = draw.bank_building(2.6, color=GREY_B, sign="").move_to([-3.0, -0.2, 0])
        board = VGroup(RoundedRectangle(corner_radius=0.12, width=3.6, height=1.8, stroke_color=GREY_B, fill_color="#141922", fill_opacity=1),
                       VGroup(tx("$99.98", 28, ADV, bold=True), tx("$100.02", 28, EQ, bold=True)).arrange(RIGHT, buff=0.5)).move_to([3.0, -0.2, 0])
        board[1].move_to(board[0])
        nxt = tx("Next: Part 45, Insurance", 26, STOCK, bold=True).move_to([0, -2.6, 0])
        with self.voiceover("A firm and a quote: advice on one side, a price to trade on the other. Next time, a business that is "
                            "paid first and finds out its costs later, often decades later: insurance."):
            self.play(LaggedStart(FadeIn(bk), FadeIn(board), lag_ratio=0.3), run_time=2.0)
            self.play(FadeIn(nxt))
        self.clear_scene()
