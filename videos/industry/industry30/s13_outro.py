from __future__ import annotations

from videos.industry.industry30.common import *  # noqa: F403


class Outro(VoiceoverScene):
    def construct(self):
        self.recap()
        self.close()

    def recap(self):
        H, U, S, T = R["hook"], R["run"]["runs"], R["sub"], R["towers"]
        lines = [
            (f"the airwaves are sold like land: in the Works, asking for less cut the price from ${U[4]['price']:.2f}bn to ${U[2]['price']:.2f}bn a block", TOWER),
            (f"a subscriber is worth about ${S['life']:,.0f} and leaves at {100 * S['churn']:.2f}% a month, and the three look alike", WIRELESS),
            (f"the network is never finished: about {100 * R['net']['capex']['AT&T'][0] / R['net']['capex']['AT&T'][1]:.0f} cents of AT&T's dollar went on it in 2025", BAD),
            (f"the landlords keep more: American Tower {T['amt_margin'][2025]:.0f}% operating margin", TOWER),
            (f"and what runs over the pipe earns more: ${H['over'][2025]:.0f}bn against ${H['carriers3'][2025]:.0f}bn", OVER),
        ]
        g = VGroup(*[tx(t, 19, c, bold=True) for t, c in lines]).arrange(DOWN, aligned_edge=LEFT, buff=0.4).move_to([0, 0.0, 0])
        for r_ in g:
            if r_.width > 12.8:
                r_.scale_to_fit_width(12.8)
        beat(self,
             "Back to tonight's films on a phone, carried the last few miles by a telephone company. Why do the "
             "companies that carry everything capture so little of what it is worth? <bookmark mark='a'/> Because they "
             "pay up front for airwaves sold like land, bidding against each other for every block. <bookmark mark='b'/> Because three networks sell nearly the same thing to customers who leave for a "
             "better price. <bookmark mark='c'/> Because the network is never finished, and each generation has to be "
             "paid for before it earns. <bookmark mark='d'/> Because the scarce pieces, the airwaves and the towers, "
             "belong to governments and landlords. <bookmark mark='e'/> And because the value of what travels over the "
             "pipe belongs to whoever made it, not to whoever carried it. The carriers are not failing: they earn steady "
             "money from customers who rarely leave, and they keep about a dime of each dollar, much as carriers do from "
             "Tokyo to Delhi. But they are the road, not the traffic, and a road is paid for by the mile, however "
             "valuable the cargo.",
             base=[head("Essential, costly, alike")], steps=list(g))

    def close(self):
        tw = draw.cell_tower(2.2).move_to([-4.6, 0.6, 0])
        ph = draw.phone(0.8, screen=WIRELESS).move_to([-2.9, -0.2, 0])
        sh = draw.shelf(5.0, rows=3, n=8).move_to([2.0, 0.7, 0])
        ct = draw.cart(1.3).move_to([4.9, -1.1, 0])
        nxt = tx("Next: Part 31, Grocery and Mass Retail", 26, TOWER, bold=True).move_to([0, -2.4, 0])
        with self.voiceover("Now leave the phone in your pocket and walk into a supermarket on a Saturday morning. "
                            "Shelves of everything, a queue at every till, and a company that keeps a "
                            "few cents of every dollar you hand over. And yet the largest of them takes in more money "
                            "than any carrier on our chart. How does a business that keeps so little of each sale "
                            "become one of the biggest on earth? Next time, Part thirty-one: grocery and mass retail."):
            self.play(LaggedStart(FadeIn(tw), FadeIn(ph), lag_ratio=0.4), run_time=1.5)
            self.play(LaggedStart(FadeIn(sh, shift=LEFT * 0.3), FadeIn(ct, shift=LEFT * 0.5), lag_ratio=0.4), run_time=2.0)
            self.play(FadeIn(nxt))
        self.clear_scene()
