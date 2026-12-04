from __future__ import annotations

from videos.industry.industry38.common import *  # noqa: F403


class Outro(VoiceoverScene):
    def construct(self):
        self.recap()
        self.close()

    def recap(self):
        lines = [("attention is sold by auction: bid x quality, priced at the next bid", BID),
                 ("more ads earn more now and lose users later", USER),
                 ("search sells intent; feeds sell who you are", GOOG),
                 ("on the open web, middlemen take close to half", ADTECH),
                 ("money follows proof, and proof needs data and experiments", STOCK)]
        g = VGroup(*[tx(t, 19, c, bold=True) for t, c in lines]).arrange(DOWN, aligned_edge=LEFT, buff=0.4).move_to([0, 0.0, 0])
        for r_ in g:
            if r_.width > 12.8:
                r_.scale_to_fit_width(12.8)
        beat(self,
             "So how does attention get a price? <bookmark mark='a'/> By auction, on every page that carries ads, ranked by bid and "
             "quality and priced at the next bid down. <bookmark mark='b'/> Every ad earns money now and costs a little "
             "attention later. <bookmark mark='c'/> Search sells what people want; feeds sell who they are. "
             "<bookmark mark='d'/> On the open web the money passes through many hands. <bookmark mark='e'/> And who collects "
             "it? Whoever owns the users, the auction and the data to prove an ad worked: today, above all, Google, Meta and "
             "Amazon, and in China, Alibaba, PDD and Tencent.",
             base=[head("Attention, auctioned")], steps=list(g))

    def close(self):
        ph = draw.feed_phone(2.6).move_to([-2.8, -0.2, 0])
        t = draw.tv(2.4).move_to([2.8, -0.8, 0])
        nxt = tx("Next: Part 39, Media and Streaming", 26, STOCK, bold=True).move_to([0, -2.8, 0])
        with self.voiceover("A phone and a television, and what all this advertising interrupts: the shows, the songs, the "
                            "games. Someone pays to make them. Next time, media and streaming: if a service already charges you "
                            "every month, why would it want to sell your evening to advertisers as well?"):
            self.play(LaggedStart(FadeIn(ph), FadeIn(t), lag_ratio=0.3), run_time=2.0)
            self.play(FadeIn(nxt))
        self.clear_scene()
