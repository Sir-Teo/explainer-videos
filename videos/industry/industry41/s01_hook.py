from __future__ import annotations

from videos.industry.industry41.common import *  # noqa: F403


class Hook(VoiceoverScene):
    def construct(self):
        self.fall()
        self.users()
        self.cent()
        self.title()

    def fall(self):
        H = R["hook"]
        rec = {y: v / 1e3 for y, v in H["rec"].items()}
        ch = line_chart({"American record companies' revenue": (rec, LABEL)}, x=(2002, 2023), y=(0, 14),
                        xticks=[2002, 2006, 2010, 2014, 2018, 2022], yticks=[0, 4, 8, 12], xfmt=lambda v: f"{int(v)}",
                        yfmt=lambda v: f"${v:.0f}bn", ylabel="revenue of integrated record production and distribution, $bn a year",
                        width=8.2, height=4.2, center=(-0.6, -0.5))
        lo = marker(ch.ax, H["rec_low_y"], H["rec_low"] / 1e3, f"{H['rec_low_y']}: {bn(H['rec_low'] / 1e3, 1)}", LOSS, side=DOWN)
        hi = marker(ch.ax, 2022, H["rec22"] / 1e3, f"2022: {bn(H['rec22'] / 1e3, 1)}", PROFIT, side=UP)
        v = draw.vinyl(0.75).move_to([5.3, 2.0, 0])
        src = source("Census Bureau, Service Annual Survey (NAICS 51222), via FRED", size=12)
        L, Lb = ch.lines, ch.labels
        beat(self,
             "At the start of this century, file-sharing programs put a vast share of the recordings ever made a few clicks away, "
             f"for nothing. <bookmark mark='a'/> In 2002 America's record companies took in {H['rec02'] / 1e3:.1f} billion dollars. "
             f"<bookmark mark='b'/> By {H['rec_low_y']} they took in {H['rec_low'] / 1e3:.1f} billion, less than half. "
             f"<bookmark mark='c'/> By 2022 they were back to {H['rec22'] / 1e3:.1f} billion, and little of it came from "
             "selling a disc. Most of it came from streaming: people renting all of the music in the world, every month.",
             base=[ch.frame, v, src], steps=[VGroup(L["American record companies' revenue"], Lb["American record companies' revenue"]), lo, hi])

    def users(self):
        H = R["hook"]
        hp = draw.headphones(2.2).move_to([-4.2, 0.2, 0])
        c = VGroup(tx(f"{H['q3mau']} million", 44, SERVICE, bold=True), tx("people using Spotify each month, September 2026", 15, GREY_A),
                   tx(f"{H['q3subs']} million", 44, PROFIT, bold=True), tx("of them paying a subscription", 15, GREY_A)
                   ).arrange(DOWN, aligned_edge=LEFT, buff=0.12).move_to([1.8, 0.2, 0])
        src = source("Spotify, shareholder deck for the third quarter of 2026 (Form 6-K)", size=12)
        beat(self,
             "The biggest of the renters is a Swedish company. <bookmark mark='a'/> In September, "
             f"{H['q3mau']} million people used Spotify in a month, <bookmark mark='b'/> and {H['q3subs']} million of them paid "
             "for it. Every one of their plays is counted, and the count decides who gets paid.",
             base=[hp, src], steps=[c[:2], c[2:]])

    def cent(self):
        D = R["dollar"]
        disc = Circle(radius=1.0, stroke_color="#C9D3E0", stroke_width=3, fill_color="#B87333", fill_opacity=1).move_to([-4.0, 0.2, 0])
        coin = VGroup(disc, tx("one cent", 18, GREY_A).next_to(disc, DOWN, buff=0.25))
        ctr = coin[0].get_center()
        w1 = Sector(radius=1.0, angle=2 * PI * D["per_stream"] / 0.01, start_angle=PI / 2, arc_center=ctr, stroke_width=0,
                    fill_color=SERVICE, fill_opacity=0.85)
        w2 = Sector(radius=1.0, angle=2 * PI * D["artist_per_stream"] / 0.01, start_angle=PI / 2, arc_center=ctr, stroke_width=0,
                    fill_color=ARTIST, fill_opacity=1)
        c = VGroup(tx(f"${D['per_stream']:.4f}", 44, SERVICE, bold=True), tx("paid to rights holders for one stream, in the Works", 15, GREY_A),
                   tx(f"${D['artist_per_stream']:.4f}", 44, ARTIST, bold=True), tx("of it reaching the artist, under a typical record deal", 15, GREY_A)
                   ).arrange(DOWN, aligned_edge=LEFT, buff=0.12).move_to([2.0, 0.2, 0])
        tag = estimate_tag("the Works: this series' illustration, from the shares in chapter two", size=12)
        beat(self,
             "So what is one play worth? <bookmark mark='a'/> In the model this film builds, about half a cent goes to the "
             "owners of the rights, <bookmark mark='b'/> and less than a tenth of a cent reaches the artist who recorded it. A "
             "fraction of a cent, divided among people most listeners have never heard of. This film is about that division.",
             base=[coin, tag], steps=[VGroup(w1, c[:2]), VGroup(w2, c[2:])])

    def title(self):
        card_ = part_title(PART, ASK)
        if card_.width > 13:
            card_.scale_to_fit_width(13)
        with self.voiceover("Industry, Built. Part forty-one: music, books and creators. When a song is played, who is paid, and "
                            "how much?"):
            self.play(FadeIn(card_[0]), FadeIn(card_[1:3], shift=UP * 0.15), run_time=1.0)
            self.play(Create(card_[3]), Write(card_[4]), run_time=2)
        self.clear_scene()
