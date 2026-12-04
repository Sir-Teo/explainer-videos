from __future__ import annotations

from videos.industry.industry32.common import *  # noqa: F403


class Outro(VoiceoverScene):
    def construct(self):
        self.recap()
        self.close()

    def recap(self):
        H, M, U = R["hook"], R["models"], R["run"]
        lines = [
            (f"a shop: Amazon's own stores sold ${H['mix']['online'][2025]:.0f}bn of goods on thin margins", SHOP),
            (f"a marketplace: take rates from {M['take']['eBay']:.0f}% at eBay to {M['take']['Etsy']:.0f}% at Etsy, bounded by what both sides can do instead", MARKET),
            (f"a toll road: Shopify takes about {M['take']['Shopify']:.0f} cents of every dollar its merchants sell", TOOLS),
            (f"an ad business: Amazon's ${H['ads']:.0f}bn of ads, more than its shops' whole operating income", ADS),
            ("and a network: fast delivery is a fixed cost that only the biggest can spread", DELIV),
        ]
        g = VGroup(*[tx(t, 19, c, bold=True) for t, c in lines]).arrange(DOWN, aligned_edge=LEFT, buff=0.4).move_to([0, 0.0, 0])
        for r_ in g:
            if r_.width > 12.8:
                r_.scale_to_fit_width(12.8)
        beat(self,
             "Back to the question: is selling online a shop, a toll road or an advertising business? <bookmark mark='a'/> It is a shop, "
             "with a shop's thin margin, when the platform owns the stock. <bookmark mark='b'/> It is a marketplace when "
             "it does not, and its fee is bounded by what both sides can do instead. <bookmark mark='c'/> It is a toll "
             "road for the firms that sell the tools. <bookmark mark='d'/> And for the biggest, it is above all an "
             "advertising business, selling the top of the page to the sellers who need it. <bookmark mark='e'/> Holding "
             "it all together is a network of sheds and vans that only scale can pay for. The website was never the hard "
             "part.",
             base=[head("A shop, a toll road and an ad business")], steps=list(g))

    def close(self):
        pk = draw.parcel(0.9).move_to([4.6, 0.5, 0])
        wh = draw.warehouse(2.2, docks=4, trucks=1).move_to([1.6, 0.5, 0])
        pl = draw.pallet(1.4).move_to([-1.4, 0.4, 0])
        fc = draw.factory(2.0).move_to([-4.4, 0.6, 0])
        arrows = VGroup(*[Arrow(a.get_left(), b.get_right(), buff=0.15, color=GREY_B, stroke_width=3)
                          for a, b in ((pk, wh), (wh, pl), (pl, fc))])
        q = tx("Between the factory and the shop: who, and why are they still there?", 22, WHITE, bold=True).move_to([0, -1.5, 0])
        if q.width > 12.8:
            q.scale_to_fit_width(12.8)
        nxt = tx("Next: Part 33, The Middlemen", 26, MARKET, bold=True).move_to([0, -2.6, 0])
        with self.voiceover("Now follow a parcel backwards: out of the van, through the shed, to the pallet it came off, "
                            "and to the factory before that. Between the maker and almost every shop, pharmacy and "
                            "restaurant stands a firm that neither made the goods nor sells them to you. Why has the "
                            "internet not cut it out? Next time, Part thirty-three: the middlemen."):
            self.play(FadeIn(pk), run_time=0.8)
            self.play(LaggedStart(*[AnimationGroup(GrowArrow(a), FadeIn(m)) for a, m in zip(arrows, (wh, pl, fc))],
                                  lag_ratio=0.6), run_time=3.0)
            self.play(FadeIn(q, shift=UP * 0.1), run_time=1.0)
            self.play(FadeIn(nxt))
        self.clear_scene()
