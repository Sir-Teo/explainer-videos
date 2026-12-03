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
             "Six weeks to decide whether to buy a company: what do you check? <bookmark mark='a'/> First, what "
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
             "And the deal, told in its numbers. <bookmark mark='a'/> Close to six hundred million dollars asked; "
             f"<bookmark mark='b'/> {Mm['bid']:,.0f} million bid. <bookmark mark='c'/> A market of eight billion on the "
             "deck that was under one billion in the Census tables. <bookmark mark='d'/> A profit of thirty-seven million "
             "that was twenty-four million of cash. <bookmark mark='e'/> And, from the public record, nearly nine billion "
             "dollars written off by a buyer that did not find the hardware.",
             base=[src], steps=list(c1) + list(c2))

    def close(self):
        a = draw.folder(1.4, NEW, "Data room").move_to([-4.4, 0.4, 0])
        b = draw.research_report(1.3, "BID", stamp=NEW).move_to([-1.9, 0.4, 0])
        page = Rectangle(width=2.3, height=3.0, stroke_color="#9AA3B2", stroke_width=1.4, fill_color="#E8EAED",
                         fill_opacity=1).move_to([3.0, 0.3, 0])
        q = tx("?", 64, "#1F3A5F", bold=True).move_to(page)
        nxt = tx("Next: Part 64, The Report", 26, NEW, bold=True).move_to([0, -2.6, 0])
        with self.voiceover("Here the buyer had someone else's story to test: a deck to doubt, a data room to search, "
                            "a seller across the table. <bookmark mark='a'/> Now take all of that away. No deck, no seller, "
                            "no data room: an industry these films have never covered, and a blank page. "
                            "<bookmark mark='b'/> Which industry would you take apart, and where would you start? Next "
                            "time: the report.") as vo:
            self.play(LaggedStart(FadeIn(a, shift=UP * 0.15), FadeIn(b, shift=UP * 0.15), lag_ratio=0.3), run_time=1.6)
            vo.wait_until("a")
            self.play(a.animate.set_opacity(0.2), b.animate.set_opacity(0.2), FadeIn(page, shift=UP * 0.2), run_time=1.4)
            vo.wait_until("b")
            self.play(FadeIn(q, scale=0.6), run_time=0.8)
            self.play(FadeIn(nxt))
        self.clear_scene()
