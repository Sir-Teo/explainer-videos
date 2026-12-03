from __future__ import annotations

from videos.industry.industry38.common import *  # noqa: F403


class Hook(VoiceoverScene):
    def construct(self):
        self.search()
        self.money()
        self.person()
        self.history()
        self.title()

    def search(self):
        page = draw.search_page(5.0, ads=3, results=3).move_to([-2.4, -0.2, 0])
        bids = VGroup(*[VGroup(tx(n, 15, BID, bold=True), tx(t, 14, GREY_A)).arrange(RIGHT, buff=0.2) for n, t in (
            ("$2.00", "a shoe shop, ad quality 1.2"), ("$3.00", "a marketplace, ad quality 0.6"),
            ("$2.50", "a sports brand, ad quality 0.9"), ("$1.10", "a running blog, ad quality 1.5"))]
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.25).move_to([3.5, 0.4, 0])
        q = tx("query: running shoes", 18, WHITE, bold=True).next_to(page, UP, buff=0.2)
        clock = tx("a few hundredths of a second", 17, STOCK, bold=True).move_to([3.5, -1.8, 0])
        tag = estimate_tag("this series' illustration", size=12)
        beat(self,
             "Type two words into a search engine and press enter. <bookmark mark='a'/> Before the page appears, an auction "
             "has been held. <bookmark mark='b'/> Advertisers who want people looking for running shoes have bid what a click "
             "is worth to them, and the engine has weighed each bid by how likely its ad is to be clicked. "
             "<bookmark mark='c'/> It all happens faster than the page loads, on every search that carries ads. The top of the page "
             "you see was sold, a fraction of a cent at a time, to the highest bidders.",
             base=[tag], steps=[VGroup(page, q), bids, clock])

    def money(self):
        H = R["hook"]
        items = [("Alphabet: Google advertising", H["google"], GOOG, bn(H["google"], 0)), ("Meta: advertising", H["meta"], META, bn(H["meta"], 0)),
                 ("Amazon: advertising services", H["amazon"], AMZN, bn(H["amazon"], 0)),
                 ("Omnicom, an agency group (with Interpublic from November 2025): all revenue", H["omc"], AGENCY, bn(H["omc"], 1))]
        rows = hbars(items, max_value=320, x0=0.8, top=1.6, row=0.95, length=5.0, size=16, bar_h=0.55)
        hd = tx("Advertising revenue, 2025", 22, WHITE, bold=True).to_edge(UP, buff=0.7)
        src = source("Alphabet, Meta Platforms, Amazon.com and Omnicom Group, Forms 10-K for 2025", size=12)
        beat(self,
             f"<bookmark mark='a'/> In 2025 Alphabet sold {H['google']:.0f} billion dollars of advertising. <bookmark mark='b'/> "
             f"Meta, the owner of Facebook, Instagram and WhatsApp, {H['meta']:.0f} billion. <bookmark mark='c'/> Amazon, which "
             f"sells space on its own shop pages, {H['amazon']:.0f} billion. <bookmark mark='d'/> For comparison, the agency "
             f"group Omnicom, which buys advertising on behalf of brands, took in {H['omc']:.0f} billion in all. In this series' "
             "reading, the agencies were long the centre of this business; now the money runs through a handful of machines.",
             base=[rows.axis, hd, src], steps=list(rows))

    def person(self):
        H = R["hook"]
        phone = draw.feed_phone(3.2, posts=5, ad_every=3).move_to([-3.6, -0.2, 0])
        c = stat_cards([(f"{H['dap']:.2f}bn", "people using Meta's apps each day, December 2025", USER),
                        (f"${H['arpp']:.0f}", "Meta's revenue per daily user over 2025", META)], y=0.4, size=40, span=7.0)
        c.shift(RIGHT * 2.6)
        src = source("Meta Platforms, Form 10-K for 2025", size=12)
        beat(self,
             "And the product being sold is you: your attention, a few seconds at a time. <bookmark mark='a'/> About "
             f"{H['dap']:.1f} billion people opened one of Meta's apps on an average day in December 2025. "
             f"<bookmark mark='b'/> Over the year Meta took in about {H['arpp']:.0f} dollars for each of them, almost all of it "
             "from advertisers paying to appear between their friends' posts.",
             base=[phone, src], steps=list(c))

    def history(self):
        np_ = draw.newspaper(1.6).move_to([-4.8, -0.3, 0])
        tvv = draw.tv(2.0).move_to([-1.6, -1.0, 0])
        bb = draw.billboard(2.2, AMZN, "SALE").move_to([1.6, -1.0, 0])
        ph = draw.feed_phone(2.4).move_to([4.8, -0.3, 0])
        labs = VGroup(*[tx(t, 15, GREY_A).next_to(o, DOWN, buff=0.2) for t, o in
                        (("the paper", np_), ("the screen", tvv), ("the road", bb), ("the feed", ph))])
        H = R["hook"]
        note = tx(f"US digital advertising: about $20bn in 2008, over ${H['digital']:.0f}bn in 2021 (the court's finding)", 17, STOCK,
                  bold=True).to_edge(UP, buff=0.8)
        src = source("United States v. Google LLC (D.D.C.), Memorandum Opinion, 5 August 2024", size=12)
        beat(self,
             "Advertising is old. <bookmark mark='a'/> It paid for newspapers, <bookmark mark='b'/> then for radio and "
             "television, <bookmark mark='c'/> and it has always bought the space beside the road. <bookmark mark='d'/> What "
             "changed is where attention went: onto phones and into feeds that can be sold one viewer at a time. "
             "<bookmark mark='e'/> A federal court found that American digital advertising grew from about twenty billion "
             f"dollars in 2008 to over {H['digital']:.0f} billion in 2021.",
             base=[src], steps=[VGroup(np_, labs[0]), VGroup(tvv, labs[1]), VGroup(bb, labs[2]), VGroup(ph, labs[3]), note])

    def title(self):
        card_ = part_title(PART, ASK)
        if card_.width > 13:
            card_.scale_to_fit_width(13)
        with self.voiceover("Industry, Built. Part thirty-eight: advertising. How does attention get a price, and who collects it?"):
            self.play(FadeIn(card_[0]), FadeIn(card_[1:3], shift=UP * 0.15), run_time=1.0)
            self.play(Create(card_[3]), Write(card_[4]), run_time=2)
        self.clear_scene()
