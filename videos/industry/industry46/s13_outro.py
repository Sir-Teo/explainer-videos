from __future__ import annotations

from videos.industry.industry46.common import *  # noqa: F403


class Outro(VoiceoverScene):
    def construct(self):
        self.recap()
        self.close()

    def recap(self):
        lines = [("a small fee on a very large sum, charged every year", FEE),
                 ("the markets, not the clients, do most of the growing", MARKET),
                 ("costs barely grow with the assets, so scale is profit", INDEX),
                 ("customers move slowly, so a fee can be kept for years", ACTIVE),
                 ("the margin moves to the dear products and to whoever owns the client", WEALTH)]
        g = VGroup(*[tx(t, 19, c, bold=True) for t, c in lines]).arrange(DOWN, aligned_edge=LEFT, buff=0.4).move_to([0, 0.0, 0])
        for r_ in g:
            if r_.width > 12.8:
                r_.scale_to_fit_width(12.8)
        beat(self,
             "So why does a business whose product can be had for almost nothing still earn margins of thirty per cent? "
             "<bookmark mark='a'/> Because its fee is a small share of a very large sum, charged every year. "
             "<bookmark mark='b'/> Because the markets, not the clients, do most of the growing. <bookmark mark='c'/> Because its "
             "costs barely grow with the assets, so the largest firms are both the cheapest and the most profitable. "
             "<bookmark mark='d'/> Because customers move slowly, so a fee, once set, can be kept for years. "
             "<bookmark mark='e'/> And because, as the funds themselves became cheap, the margin moved to the dear products, "
             "alternatives and advice, and to whoever owns the relationship with the saver.",
             base=[head("A small fee on a large sum")], steps=list(g))

    def close(self):
        jar = draw.fund_jar(2.2, fill=0.85, color=INDEX).move_to([-3.0, 0.2, 0])
        cert = draw.certificate(2.8, color=INDEX, title="FIRST INDEX INVESTMENT TRUST").move_to([3.0, 0.4, 0])
        nxt = tx("Next: Part 47, Private Equity and Venture Capital", 26, STOCK, bold=True).move_to([0, -2.6, 0])
        with self.voiceover("A jar with a small tap, and a certificate from 1976 for eleven million dollars that became the larger "
                            "part of an industry. Next time, the managers who charge the most of all, and buy whole companies "
                            "with the money: private equity and venture capital."):
            self.play(LaggedStart(FadeIn(jar), FadeIn(cert), lag_ratio=0.3), run_time=2.0)
            self.play(FadeIn(nxt))
        self.clear_scene()
