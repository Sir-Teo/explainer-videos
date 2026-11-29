from __future__ import annotations

from videos.industry.industry40.common import *  # noqa: F403


class Outro(VoiceoverScene):
    def construct(self):
        self.recap()
        self.close()

    def recap(self):
        lines = [("consoles are sold near cost; the games and the fee pay", SW),
                 ("players and developers follow each other, so platforms tip", PLAYER),
                 ("the store takes 30% of a copy that costs nothing to deliver", STORE),
                 ("games now earn most after they are sold, from the players who stay", LIVE),
                 ("a few hits and a few heavy spenders carry the whole business", STOCK)]
        g = VGroup(*[tx(t, 19, c, bold=True) for t, c in lines]).arrange(DOWN, aligned_edge=LEFT, buff=0.4).move_to([0, 0.0, 0])
        for r_ in g:
            if r_.width > 12.8:
                r_.scale_to_fit_width(12.8)
        beat(self,
             "So how did games become one of the biggest businesses in entertainment, and who takes the thirty per cent? "
             "<bookmark mark='a'/> The console makers sell their boxes near cost and earn on every game, <bookmark mark='b'/> "
             "because players and developers follow each other and the market tips. <bookmark mark='c'/> The owners of the "
             "stores, on consoles and phones, take thirty per cent of copies that cost nothing to deliver. "
             "<bookmark mark='d'/> The publishers have turned games into services that earn for years. <bookmark mark='e'/> "
             "And a few hits, and a few heavy spenders inside them, carry the whole business.",
             base=[head("Paid for by the players who stay")], steps=list(g))

    def close(self):
        pad = draw.controller(2.4).move_to([-2.8, -0.2, 0])
        ph = draw.phone(2.0).move_to([2.8, -0.2, 0])
        nxt = tx("Next: Part 41, Music, Books and Creators", 26, STOCK, bold=True).move_to([0, -2.6, 0])
        with self.voiceover("A controller and a phone: the two doors through which most of the world now plays, and the owners "
                            "of the doors take their share of every game that goes through them. Next time: music, books and "
                            "creators, where the platforms sit between every artist and every fan, and the same question of the "
                            "door comes back."):
            self.play(LaggedStart(FadeIn(pad), FadeIn(ph), lag_ratio=0.3), run_time=2.0)
            self.play(FadeIn(nxt))
        self.clear_scene()
