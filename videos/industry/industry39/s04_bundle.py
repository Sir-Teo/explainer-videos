from __future__ import annotations

from videos.industry.industry39.common import *  # noqa: F403


class Bundle(VoiceoverScene):
    def construct(self):
        card(self, 3, "The bundle", "Why did selling a hundred channels together make so much money, and why is it shrinking?",
             "Chapter three. The bundle. For decades, channels were sold to households only in packages. Why that earned more "
             "than selling them one by one, and what happened when people could choose.", lit=("moat", "dollar"))
        self.why()
        self.works()
        self.served()
        self.sport()
        self.homes()
        self.charter()
        self.lesson()

    def why(self):
        rows = [["", "sports channel", "news channel", "the two together"],
                ["a sports fan", "$9", "$1", "$10"],
                ["a news reader", "$1", "$9", "$10"]]
        cols = [None, [WHITE, SPORT, CABLE, STOCK], [WHITE, SPORT, CABLE, STOCK]]
        t = table(rows, col_x=[-5.6, -2.6, 0.2, 2.9], top=1.4, row_h=0.8, size=20, colors=cols)
        n1 = tx("sold apart, at $9 each: $18 from the two viewers", 19, CABLE, bold=True).move_to([0, -1.0, 0])
        n2 = tx("sold together, at $10: $20, and each sees both channels", 19, STOCK, bold=True).move_to([0, -1.8, 0])
        tag = estimate_tag("this series' illustration of the standard bundling argument", size=12)
        beat(self,
             "Why bundle? <bookmark mark='a'/> Take two viewers and two channels. A sports fan would pay nine dollars a month "
             "for sport and one for news; a news reader the reverse. <bookmark mark='b'/> Sold separately, the best you can do "
             "is nine dollars a channel: eighteen dollars, and each viewer gets one channel. <bookmark mark='c'/> Sold "
             "together for ten dollars, both buy: twenty dollars, and everyone gets both. The bundle evens out what different "
             "people want, and the seller collects the difference.",
             base=[tag, t[0]], steps=[VGroup(t[1], t[2]), n1, n2])

    def works(self):
        B = R["bundle"]["by"]
        ks = list(B)
        ch = line_chart({"sold one by one": ({n: B[n]["separate"] / n for n in ks}, CABLE), "sold as one bundle": ({n: B[n]["bundle"] / n for n in ks}, STOCK)},
                        x=(2, 60), y=(0.5, 2.0), xticks=[2, 10, 20, 40, 60], yticks=[0.5, 1.0, 1.5, 2.0], xfmt=lambda v: f"{int(v)}",
                        yfmt=lambda v: f"${v:.2f}", ylabel="revenue per channel per viewer a month", width=8.4, height=4.2, center=(-1.0, -0.45))
        xl = tx("channels on offer", 14, GREY_B).next_to(ch.ax, DOWN, buff=0.45)
        tag = estimate_tag("the Works: 4,000 viewers who each care about three channels in ten", size=12)
        L, Lb = ch.lines, ch.labels
        beat(self,
             "Scale it up in the Works: thousands of viewers, each caring about only three channels in ten. <bookmark mark='a'/> "
             "Sold one by one, each channel earns about the same however many there are. <bookmark mark='b'/> Sold as one "
             f"bundle, the more channels, the more each earns: with {ks[-1]} channels, {B[ks[-1]]['bundle'] / B[ks[-1]]['separate'] - 1:.0%} "
             "more in all. Why? What one viewer will pay for one channel is hard to guess. What a viewer will pay for sixty "
             "channels added together is much steadier, so a single price can capture more of it. It is the law of averages, "
             "working for the seller.",
             base=[ch.frame, xl, tag], steps=[VGroup(L["sold one by one"], Lb["sold one by one"]), VGroup(L["sold as one bundle"], Lb["sold as one bundle"])])

    def served(self):
        B = R["bundle"]["by"]
        items = [(f"{n} channels in the bundle", 100 * B[n]["served"], STOCK, f"{100 * B[n]['served']:.0f}% of viewers buy it") for n in (5, 20, 60)]
        rows = hbars(items, max_value=100, x0=0.4, top=1.0, row=1.1, length=5.0, size=17, bar_h=0.6)
        hd = tx("Who buys the bundle, at its best price", 22, WHITE, bold=True).to_edge(UP, buff=0.8)
        tag = estimate_tag("the Works", size=12)
        beat(self,
             "And a bigger bundle reaches more people. <bookmark mark='a'/> With five channels, about "
             f"{100 * B[5]['served']:.0f} per cent of viewers buy at the best price. <bookmark mark='b'/> With twenty, more than "
             f"half. <bookmark mark='c'/> With sixty, {100 * B[60]['served']:.0f} per cent: nearly every home, paying for every "
             "channel, including the ones it never watches. That is how a cable channel with a small audience could still be "
             "a fine business: it was paid by every home in the bundle, watching or not.",
             base=[rows.axis, hd, tag], steps=list(rows))

    def sport(self):
        S = R["others"]["dis"]
        ball = VGroup(Circle(radius=0.9, stroke_color=WHITE, stroke_width=3, fill_color=SPORT, fill_opacity=0.25),
                      Line([-0.9, 0, 0], [0.9, 0, 0], color=WHITE), Arc(radius=0.9, start_angle=-PI / 3, angle=2 * PI / 3).set_stroke(WHITE, 2)).move_to([-3.6, 0.0, 0])
        c = VGroup(tx(bn(S["sports"], 1), 34, SPORT, bold=True), tx("Disney's Sports segment revenue, fiscal 2026: ESPN", 15, GREY_A)
                   ).arrange(DOWN, aligned_edge=LEFT, buff=0.1).move_to([2.2, 0.4, 0])
        note = tx("sport is watched live: the one thing a recording or a library cannot replace", 18, GREY_B).to_edge(DOWN, buff=0.9)
        src = source("The Walt Disney Company, Form 10-K for fiscal 2026", size=12)
        beat(self,
             "At the heart of the bundle was sport. <bookmark mark='a'/> ESPN, Disney's sports channels, still brings in "
             f"{S['sports']:.1f} billion dollars a year. <bookmark mark='b'/> "
             "Sport is watched live, by people who will pay to see it as it happens; a library cannot replace it. That is why "
             "sports rights became the last thing holding the bundle together, and why the streamers have begun to buy them too.",
             base=[ball, src], steps=[c, note])

    def homes(self):
        Bd = R["bundle"]
        items = [("ESPN's homes, 2013", Bd["espn13"], SPORT, f"{Bd['espn13']}m"), ("each main Disney channel's homes, 2026", Bd["subs26"], LOSS, f"about {Bd['subs26']}m"),
                 ("Comcast's video customers, end of 2025", Bd["cmcsa"], CABLE, f"{Bd['cmcsa']}m, down 1.3m in a year")]
        rows = hbars(items, max_value=110, x0=1.0, top=1.2, row=1.1, length=4.4, size=16, bar_h=0.6)
        hd = tx("The bundle's reach, in American homes", 22, WHITE, bold=True).to_edge(UP, buff=0.8)
        src = source("The Walt Disney Company, Forms 10-K for fiscal 2013 and 2026 (Nielsen); Comcast, Form 10-K for 2025", size=12)
        beat(self,
             "Then streaming let people choose. <bookmark mark='a'/> In 2013, ESPN reached "
             f"{Bd['espn13']} million American homes. <bookmark mark='b'/> Today Disney's main channels each reach about "
             f"{Bd['subs26']} million. <bookmark mark='c'/> And Comcast, the cable and broadband company, lost more than a "
             "million television customers in 2025 alone. Each of those homes cancelled one bill, and in doing so stopped "
             "paying dozens of channels at once.",
             base=[rows.axis, hd, src], steps=list(rows))

    def charter(self):
        Bd = R["bundle"]
        c = stat_cards([(bn(Bd["chtr"][2023], 1), "Charter's video revenue, 2023", CABLE), (bn(Bd["chtr"][2025], 1), "2025", LOSS),
                        (f"${Bd['prog'][1]:.1f}bn", f"its programming costs in 2025, down from ${Bd['prog'][0]:.1f}bn", STOCK)], y=0.4, size=40, span=12)
        src = source("Charter Communications, Form 10-K for 2025", size=12)
        beat(self,
             "The distributors, the cable and satellite companies that send the bundle into the home, feel it on both sides. "
             "<bookmark mark='a'/> Charter, the cable company behind Spectrum, took in "
             f"{Bd['chtr'][2023]:.1f} billion dollars from television in 2023, <bookmark mark='b'/> and "
             f"{100 * (1 - Bd['chtr'][2025] / Bd['chtr'][2023]):.0f} per cent less two years later. <bookmark mark='c'/> But it "
             "also paid the channels less, the fees the industry calls programming costs: fewer homes, so fewer fees to pass "
             "on. A distributor is a toll collector. It keeps a margin on each bill and passes the rest to the channels, so "
             "every home that leaves takes a few dollars a month from dozens of channels at once.",
             base=[src], steps=list(c))

    def lesson(self):
        lines = [("a bundle evens out what different people want, and charges for it all", STOCK),
                 ("every home paid for every channel, watched or not", CABLE),
                 ("streaming let people choose, and the bundle's homes halved", LOSS),
                 ("the streamers are now rebuilding bundles of their own", NFLX)]
        g = VGroup(*[tx(t, 20, c, bold=True) for t, c in lines]).arrange(DOWN, aligned_edge=LEFT, buff=0.42).move_to([0, -0.1, 0])
        tag = estimate_tag("this series' reading", size=12)
        beat(self,
             "<bookmark mark='a'/> A bundle evens out what different people want, and charges for all of it. "
             "<bookmark mark='b'/> Every home paid for every channel. <bookmark mark='c'/> Streaming let people choose, and the "
             "bundle has lost nearly half its homes. <bookmark mark='d'/> Now the streamers are building bundles of their own, "
             "selling several services together, because the arithmetic has not changed.",
             base=[head("The bundle: what it did"), tag], steps=list(g))
