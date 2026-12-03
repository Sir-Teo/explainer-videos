from __future__ import annotations

from videos.industry.industry63.common import *  # noqa: F403


class Outro(VoiceoverScene):
    def construct(self):
        self.recap()
        self.numbers()
        self.close()

    def recap(self):
        lines = [("ask what must be true for the price", NEW),
                 ("size the market yourself; rank revenue by customer; follow cohorts", CHECK),
                 ("walk from the deck's profit to the cash", CASH),
                 ("let the downside, not the base case, size the debt", FOUND),
                 ("check the physical world: the inventory, the product, the people", LIVE)]
        g = VGroup(*[tx(t, 19, c, bold=True) for t, c in lines]).arrange(DOWN, aligned_edge=LEFT, buff=0.4).move_to([0, 0.0, 0])
        for x in g:
            fit(x)
        beat(self,
             "So, with six weeks to decide whether to buy a company, what do you check? <bookmark mark='a'/> First, what "
             "must be true for the price to be right. <bookmark mark='b'/> Then the facts behind it: the market sized "
             "from the bottom up, the revenue by customer, the cohorts and the people who left. <bookmark mark='c'/> The "
             "walk from the deck's profit to the cash. <bookmark mark='d'/> A downside that decides the debt. "
             "<bookmark mark='e'/> And, as HP and Caterpillar learned, the physical world: what is really sold, and what "
             "is really in the warehouse.",
             base=[head("What must be true")], steps=list(g))

    def numbers(self):
        Dd, Mm, Q, M = R["deal"], R["memo"], R["checks"]["qoe"], R["market"]
        c1 = stat_cards([(m(Dd["ask"], 0), "asked", CASH), (m(Mm["bid"], 0), "the bid", NEW),
                         (f"${M['deck']:.1f}bn → ${M['bottom_up']:.2f}bn", "the market, the deck's and real", CHECK)],
                        y=1.1, size=30, span=12.4)
        c2 = stat_cards([(f"{m(Q['adjusted'])} → {m(Q['cash'])}", "adjusted EBITDA to cash EBITDA", FOUND),
                         (f"${get('hp63.impairment'):.1f}bn", "HP's write-down of Autonomy", DEAD)], y=-1.3, size=30, span=10.0)
        src = source("the Works (an invented company); Census SUSB 2022; HP, Form 8-K of 20 November 2012", size=12)
        beat(self,
             f"Five numbers to keep. <bookmark mark='a'/> {Dd['ask']:,.0f} million dollars asked; <bookmark mark='b'/> "
             f"{Mm['bid']:,.0f} million bid. <bookmark mark='c'/> A {M['deck']:.1f} billion dollar market that was "
             f"{M['bottom_up']:.2f} billion. <bookmark mark='d'/> {Q['adjusted']:.1f} million of adjusted EBITDA that was "
             f"{Q['cash']:.1f} million of cash. <bookmark mark='e'/> And {get('hp63.impairment'):.1f} billion dollars "
             "written off by a buyer that did not find the hardware.",
             base=[src], steps=list(c1) + list(c2))

    def close(self):
        a = draw.folder(1.4, NEW, "Data room").move_to([-4.2, 0.4, 0])
        b = draw.magnifier(0.6).move_to([0, 0.5, 0])
        c = draw.research_report(1.3, "BID", stamp=NEW).move_to([4.2, 0.4, 0])
        nxt = tx("Next: Part 64, The Report", 26, NEW, bold=True).move_to([0, -2.6, 0])
        with self.voiceover("A data room, a magnifying glass and a memo. Next, the last part: the whole method, run on an "
                            "industry this series has not covered, from a blank page."):
            self.play(LaggedStart(FadeIn(a), FadeIn(b), FadeIn(c), lag_ratio=0.3), run_time=2.0)
            self.play(FadeIn(nxt))
        self.clear_scene()
