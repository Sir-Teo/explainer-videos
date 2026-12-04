from __future__ import annotations

from videos.industry.industry33.common import *  # noqa: F403


class Outro(VoiceoverScene):
    def construct(self):
        self.recap()
        self.close()

    def recap(self):
        U = R["run"]
        lines = [
            ("connecting many to many: one wholesaler turns millions of links into thousands", GOODS),
            (f"a few cents of each dollar, on almost no money of its own: the Works' distributor needs {m(U['base']['capital'])}", GOOD),
            ("density: the biggest local player delivers for less, so a few firms hold each market", DRUG),
            ("the service: holding stock and delivering tomorrow, which no website does by itself", IND),
            ("and where margins are too thin, the middleman becomes an owner, as the trading houses did", TRADE),
        ]
        g = VGroup(*[tx(t, 19, c, bold=True) for t, c in lines]).arrange(DOWN, aligned_edge=LEFT, buff=0.4).move_to([0, 0.0, 0])
        for r_ in g:
            if r_.width > 12.8:
                r_.scale_to_fit_width(12.8)
        beat(self,
             "Back at the pharmacy counter, with a box of pills that came on a middleman's truck. So if the internet "
             "removes the middleman, why are the middlemen among the largest companies in every country? <bookmark mark='a'/> Because connecting many makers to many buyers is cheaper through one middle "
             "than through millions of direct links. <bookmark mark='b'/> Because a penny on a dollar is a good business "
             "when other people's money pays for the stock. <bookmark mark='c'/> Because density lets the biggest local "
             "player deliver for less, so a few firms win each market. <bookmark mark='d'/> Because the service is the stock "
             "and the truck, not the order form. <bookmark mark='e'/> And because, where the margin is too thin, the "
             "middleman can become an owner. The internet changed how orders arrive; it did not change who brings them.",
             base=[head("Still in the middle")], steps=list(g))

    def close(self):
        f = draw.restaurant(3.2).move_to([-2.6, 0.4, 0])
        wh = draw.warehouse(2.2, docks=3, trucks=1).move_to([3.4, 0.6, 0])
        sh = VGroup(*[draw.burger(0.6) for _ in range(3)]).arrange(RIGHT, buff=0.3).move_to([3.4, -1.0, 0])
        nxt = tx("Next: Part 34, Restaurants and Franchising", 26, TRADE, bold=True).move_to([0, -2.4, 0])
        with self.voiceover("Somewhere tonight a food-service lorry like Sysco's is backing up to a burger restaurant. "
                            "Everyone knows the name over the door. But the business inside very probably belongs to "
                            "someone else: about nineteen in twenty McDonald's restaurants are run by franchisees, "
                            "independent owners who hire the staff, buy the food and pay McDonald's for the name, and often "
                            "rent for the building too. So what exactly is the brand selling, and why would anyone pay for "
                            "it? Next time, Part thirty-four: restaurants and franchising."):
            self.play(LaggedStart(FadeIn(f), FadeIn(wh), FadeIn(sh), lag_ratio=0.3), run_time=2.0)
            self.play(FadeIn(nxt))
        self.clear_scene()
