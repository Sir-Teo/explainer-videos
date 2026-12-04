from __future__ import annotations

from videos.industry.industry38.common import *  # noqa: F403


class Measure(VoiceoverScene):
    def construct(self):
        card(self, 6, "Does it work?", "How can an advertiser tell whether an ad made anyone buy?",
             "Chapter six. Does it work? The hardest question in advertising is not how to show an ad but whether it changed "
             "what anyone did.", lit=("dollar", "change"))
        self.credit()
        self.experiment()
        self.brand()
        self.roi()
        self.lift()

    def credit(self):
        crowd = draw.crowd(20, 0.7, GREY_B, cols=10).move_to([0, 0.6, 0])
        for k in range(20):
            if k < 14:
                crowd[k].set_color(PUB)
            elif k < 18:
                crowd[k].set_color(STOCK)
            else:
                crowd[k].set_color(PROFIT)
        l1 = tx("would have bought anyway", 16, PUB, bold=True)
        l2 = tx("bought after seeing the ad, but not because of it", 16, STOCK, bold=True)
        l3 = tx("bought because of the ad", 16, PROFIT, bold=True)
        key = VGroup(l1, l2, l3).arrange(DOWN, aligned_edge=LEFT, buff=0.2).move_to([0, -1.9, 0])
        tag = estimate_tag("this series' illustration", size=12)
        beat(self,
             "Picture twenty people who clicked an ad and then bought. <bookmark mark='a'/> A report that credits the ad with "
             "every sale counts all twenty. <bookmark mark='b'/> But many were already on their way: they searched for the "
             "brand by name, or were loyal customers. <bookmark mark='c'/> Only some were moved by the ad. The difference "
             "between credit and cause is the whole question.",
             base=[tag], steps=[crowd, VGroup(l1, l2), l3])

    def experiment(self):
        a = VGroup(draw.crowd(8, 0.6, GOOG, cols=4), tx("sees the ads", 16, GOOG, bold=True)).arrange(DOWN, buff=0.2).move_to([-3.2, 0.2, 0])
        b = VGroup(draw.crowd(8, 0.6, GREY_B, cols=4), tx("does not", 16, GREY_B, bold=True)).arrange(DOWN, buff=0.2).move_to([3.2, 0.2, 0])
        eq = tx("what the ads did = sales in the first group - sales in the second", 20, WHITE, bold=True).to_edge(DOWN, buff=1.0)
        tag = estimate_tag("this series' illustration", size=12)
        beat(self,
             "The only clean answer is an experiment. <bookmark mark='a'/> Split people, or places, at random. Show one group "
             "the ads <bookmark mark='b'/> and not the other. <bookmark mark='c'/> The difference in what they buy is what the "
             "ads did. Such tests are rare: the group without ads may buy less, which costs money, and the answers are noisy.",
             base=[tag], steps=[a, b, eq])

    def brand(self):
        M = R["measure"]
        page = draw.search_page(4.2, ads=1, results=3).move_to([-3.0, -0.1, 0])
        c = VGroup(tx(f"{M['brand']}%", 40, PROFIT, bold=True), tx("of the clicks eBay lost by switching off its brand ads", 15, GREY_A),
                   tx("came back through the ordinary results", 15, GREY_A)).arrange(DOWN, aligned_edge=LEFT, buff=0.08).move_to([3.2, 0.2, 0])
        src = source("Blake, Nosko and Tadelis, NBER Working Paper 20171 (2014): eBay's experiments of 2012", size=12)
        beat(self,
             "In 2012 eBay ran such experiments on its own search advertising. <bookmark mark='a'/> First it stopped buying ads "
             "on searches for its own name, on Yahoo and MSN. <bookmark mark='b'/> "
             f"{M['brand']} per cent of the clicks the ads had brought came straight back through the ordinary search results "
             "just below. People typing 'eBay' were going to eBay anyway.",
             base=[page, src], steps=[page.ads, c])

    def roi(self):
        M = R["measure"]
        items = [("estimated the usual way, without controls", M["ols"], STOCK, f"+{M['ols']:,}%"),
                 ("the usual way, with time and place controls", M["ols2"], STOCK, f"+{M['ols2']:,}%"),
                 ("by experiment", 40, LOSS, f"{M['roi']}% (95% interval: -124% to -3%)")]
        rows = hbars(items, max_value=4400, x0=0.6, top=1.2, row=1.1, length=4.6, size=16, bar_h=0.6)
        hd = tx("Return on eBay's non-brand search ads", 22, WHITE, bold=True).to_edge(UP, buff=0.8)
        src = source("Blake, Nosko and Tadelis, NBER Working Paper 20171 (2014)", size=12)
        beat(self,
             "Then the ads on ordinary searches, for things rather than for eBay. <bookmark mark='a'/> Measured the usual way, comparing "
             f"sales and ad spending over time, the ads seemed to return over {M['ols']:,} per cent. <bookmark mark='b'/> With "
             f"some controls, {M['ols2']:,} per cent. <bookmark mark='c'/> By experiment, switching ads off in some regions of "
             f"America and not others: minus {abs(M['roi'])} per cent. The ads lost money, mostly because they were shown to "
             "eBay's regular customers, who would have bought anyway.",
             base=[rows.axis, hd, src], steps=list(rows))

    def lift(self):
        lines = [("credit is easy to count; cause needs an experiment", WHITE),
                 ("ads to people already on their way buy nothing", LOSS),
                 ("ads to new and occasional customers can pay", PROFIT),
                 ("whoever can run the experiment can prove the value", STOCK)]
        g = VGroup(*[tx(t, 20, c, bold=True) for t, c in lines]).arrange(DOWN, aligned_edge=LEFT, buff=0.42).move_to([0, -0.1, 0])
        tag = estimate_tag("this series' reading of the eBay study", size=12)
        beat(self,
             "What did eBay learn? <bookmark mark='a'/> Credit is easy to count, but cause needs an experiment. <bookmark mark='b'/> Ads shown to "
             "people already on their way buy nothing. <bookmark mark='c'/> The eBay study found ads did move new and occasional "
             "customers. <bookmark mark='d'/> And the platforms that can run experiments at scale, "
             "on their own users, can prove their value best, which goes some way to explain why budgets have moved to them.",
             base=[head("Does it work? What the experiment taught"), tag], steps=list(g))
