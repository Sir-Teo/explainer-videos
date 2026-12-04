from __future__ import annotations

from videos.industry.industry37.common import *  # noqa: F403


class Outro(VoiceoverScene):
    def construct(self):
        self.recap()
        self.close()

    def recap(self):
        H = R["hook"]
        lines = [("capacity is built a year ahead; the best region runs a fifth empty, on purpose", STOCK),
                 ("servers are most of the cost, and their assumed life moves the profit", SERVER),
                 ("pooling many customers' peaks keeps the biggest clouds' computers busiest", GCP),
                 ("landlords rent power and space; their tenants pay to be near each other", HALL),
                 ("power is a small cost and the hard limit; AI raises the stakes on every guess", POWER)]
        g = VGroup(*[tx(t, 19, c, bold=True) for t, c in lines]).arrange(DOWN, aligned_edge=LEFT, buff=0.4).move_to([0, 0.0, 0])
        for r_ in g:
            if r_.width > 12.8:
                r_.scale_to_fit_width(12.8)
        beat(self,
             "So how did renting out computers become one of the most profitable businesses ever built? "
             "<bookmark mark='a'/> By building ahead of demand, and keeping a fifth of the capacity spare so customers never "
             "wait. <bookmark mark='b'/> By buying servers by the million and keeping them busy until they wear out. "
             "<bookmark mark='c'/> By pooling so many customers that their peaks cancel, which favours the biggest. "
             "<bookmark mark='d'/> Around them, landlords rent out power and space, and tenants pay to sit next to each other. "
             "<bookmark mark='e'/> And what does it run on? Electricity, now the scarcest input of all, and a bet, larger "
             f"every year, that today's chips will earn their keep. AWS, the bookshop's sideline, made "
             f"{H['awsop'][2025]:.0f} billion dollars in 2025.",
             base=[head("Factories for computing")], steps=list(g))

    def close(self):
        hall = draw.data_hall(4.4, halls=4).move_to([-2.4, -0.2, 0])
        tower = draw.cooling_tower(1.6).move_to([3.4, 0.2, 0])
        nxt = tx("Next: Part 38, Advertising", 26, STOCK, bold=True).move_to([0, -2.6, 0])
        with self.voiceover("Much of what these halls serve, the searches, the videos, the feeds, costs the people using it "
                            "nothing. Someone is paying for all that computing. Who, for what exactly, and how do they know "
                            "it worked? Next time: advertising."):
            self.play(LaggedStart(FadeIn(hall), FadeIn(tower), lag_ratio=0.3), run_time=2.0)
            self.play(Rotate(hall.fans, angle=PI, run_time=1.5), FadeIn(nxt))
        self.clear_scene()
