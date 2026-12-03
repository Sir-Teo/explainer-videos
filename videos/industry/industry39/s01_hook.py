from __future__ import annotations

from videos.industry.industry39.common import *  # noqa: F403


class Hook(VoiceoverScene):
    def construct(self):
        self.bundle()
        self.streamer()
        self.deals()
        self.title()

    def bundle(self):
        H = R["hook"]
        tvs = VGroup(*[draw.tv(0.9) for _ in range(10)]).arrange_in_grid(rows=2, cols=5, buff=0.25).move_to([-3.2, 0.0, 0])
        c = stat_cards([(f"{H['espn13']}m", "US homes paying for ESPN in 2013", SPORT),
                        (f"about {H['subs26']}m", "for each of Disney's main channels in 2026", LOSS)], y=0.4, size=40, span=7)
        c.shift(RIGHT * 2.6)
        src = source("The Walt Disney Company, Forms 10-K for fiscal 2013 and 2026 (Nielsen Media Research estimates)", size=12)
        beat(self,
             "Picture an American living room around 2010: a cable box, a hundred channels, and a family that watches a "
             "handful of them. For decades American television ran on that box. It sold a bundle: the family paid one bill, "
             "and the cable company passed a few dollars of it to every channel in the package, watched or not. "
             "<bookmark mark='a'/> When Disney counted in 2013, "
             f"{H['espn13']} million American homes paid for ESPN, its sports channel, whether or not anyone in them watched "
             f"sport. <bookmark mark='b'/> Today each of Disney's main channels reaches about {H['subs26']} million. Close to "
             "half the homes have gone. What happened to the living room?",
             base=[tvs, src], steps=list(c))

    def streamer(self):
        M = R["hook"]["mem"]
        ch = line_chart({"Netflix's paid members, millions": (M, NFLX)}, x=(2011, 2024), y=(0, 320), xticks=[2011, 2014, 2017, 2020, 2024],
                        yticks=[0, 100, 200, 300], xfmt=lambda v: f"{int(v)}", yfmt=lambda v: f"{v:.0f}m",
                        ylabel="paid streaming memberships at year end", width=8.4, height=4.2, center=(-1.0, -0.45))
        src = source("Netflix, Forms 10-K for 2012 to 2024 (it stopped reporting members in 2025)", size=12)
        beat(self,
             "Meanwhile a company that had rented DVDs by post was sending films down the internet instead, and in 2013 it "
             f"told shareholders it would make series of its own. <bookmark mark='a'/> Netflix had {M[2012]:.0f} million paying "
             f"members at the end of 2012, and ten times as many, {M[2024]:.0f} million, at the end of 2024, when it stopped "
             "publishing the count. What it built pulled the bundle apart.",
             base=[ch.frame, src], steps=[VGroup(*ch.lines.values(), *ch.labels.values())])

    def deals(self):
        H = R["hook"]
        lines = VGroup(tx("December 2025: Netflix agrees to buy Warner Bros.' studios and HBO", 19, NFLX, bold=True),
                       tx(f"February 2026: Paramount Skydance outbids it; Netflix collects ${H['fee']}bn", 19, DIS, bold=True),
                       tx(f"October 2026: Skydance completes its purchase, ${H['wbd']:.2f} a share in cash", 19, STOCK, bold=True),
                       tx("November 2026: Fox completes its purchase of Roku", 19, CABLE, bold=True)
                       ).arrange(DOWN, aligned_edge=LEFT, buff=0.42).move_to([0, -0.1, 0])
        src = source("Netflix, Forms 10-K for 2025 and 10-Q for Q3 2026; Warner Bros. Discovery and Roku, Forms 8-K (October and November 2026)", size=12)
        beat(self,
             "And this year the old and the new collided. <bookmark mark='a'/> In December 2025 Netflix agreed to buy the "
             "studios of Warner Bros. and HBO. <bookmark mark='b'/> Two months later Paramount Skydance outbid it for the whole "
             f"company, and Netflix was paid {H['fee']} billion dollars to walk away. <bookmark mark='c'/> In October the deal "
             "closed, for cash. <bookmark mark='d'/> And in November Fox, the owner of the Fox network and Fox News, completed "
             "its purchase of Roku, whose boxes and software sit between millions of Americans and their television screens. "
             "The people who make the programmes are buying the doors to the living room.",
             base=[head("2026"), src], steps=list(lines))

    def title(self):
        card_ = part_title(PART, ASK)
        if card_.width > 13:
            card_.scale_to_fit_width(13)
        with self.voiceover("Industry, Built. Part thirty-nine: media and streaming. Why did the most profitable arrangement in "
                            "entertainment collapse, and has what replaced it ever paid?"):
            self.play(FadeIn(card_[0]), FadeIn(card_[1:3], shift=UP * 0.15), run_time=1.0)
            self.play(Create(card_[3]), Write(card_[4]), run_time=2)
        self.clear_scene()
