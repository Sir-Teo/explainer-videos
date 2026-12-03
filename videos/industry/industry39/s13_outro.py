from __future__ import annotations

from videos.industry.industry39.common import *  # noqa: F403


class Outro(VoiceoverScene):
    def construct(self):
        self.recap()
        self.close()

    def recap(self):
        lines = [("most titles lose money; the hit pays for the slate", HIT),
                 ("a film is sold five times, window by window", CINEMA),
                 ("the bundle made every home pay for every channel, until it could choose", CABLE),
                 ("streaming pays only at scale, and churn decides the scale", NFLX),
                 ("so in 2026 the old groups merged, and the newest bought a front door", STOCK)]
        g = VGroup(*[tx(t, 19, c, bold=True) for t, c in lines]).arrange(DOWN, aligned_edge=LEFT, buff=0.4).move_to([0, 0.0, 0])
        for r_ in g:
            if r_.width > 12.8:
                r_.scale_to_fit_width(12.8)
        beat(self,
             "Back in that living room of 2010, with a hundred channels and a handful watched. So why did the most profitable "
             "arrangement in entertainment collapse? <bookmark mark='a'/> Because its content "
             "is a lottery that pays only across a slate, <bookmark mark='b'/> sold window by window, <bookmark mark='c'/> and "
             "its cash came from a bundle that made every home pay for everything, until streaming let homes choose. "
             "<bookmark mark='d'/> Has what replaced it ever paid? For one company, at a scale of three hundred million "
             "members, yes. <bookmark mark='e'/> For the rest, the answer has been to merge, and 2026 was the year they did. The cinemas, "
             "meanwhile, sell popcorn and giant screens to the people who still want to go out, and everyone, old and new, "
             "is still waiting for the next hit.",
             base=[head("Paid for by the hit")], steps=list(g))

    def close(self):
        t = draw.tv(2.6).move_to([-2.8, -0.4, 0])
        p = draw.phone(2.0).move_to([2.8, -0.2, 0])
        nxt = tx("Next: Part 40, Video Games", 26, STOCK, bold=True).move_to([0, -2.8, 0])
        with self.voiceover("One more thing in that living room. Under the television, beside the cable box, there was a "
                            "games console, and the person holding its controller was not watching anything. This autumn, by "
                            "its publisher's estimate, players spent more on a single video game on its first day than most "
                            "films earn in their whole lives, and every copy sold for a console paid a share to the company "
                            "that made the box. Who decides what "
                            "runs on it, and who takes the thirty per cent? Next time: video games."):
            self.play(LaggedStart(FadeIn(t), FadeIn(p), lag_ratio=0.3), run_time=2.0)
            self.play(FadeIn(nxt))
        self.clear_scene()
