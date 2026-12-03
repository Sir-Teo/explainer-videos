from __future__ import annotations

from videos.industry.industry40.common import *  # noqa: F403


class Hook(VoiceoverScene):
    def construct(self):
        self.dayone()
        self.scale()
        self.series()
        self.buyers()
        self.title()

    def dayone(self):
        H = R["hook"]
        pad = draw.controller(3.0).move_to([-3.4, 0.0, 0])
        c = VGroup(tx(bn(H["dayone"], 2), 44, STOCK, bold=True), tx("Grand Theft Auto VI's retail sales on its first day, 19 November 2026", 15, GREY_A),
                   tx(f"{H['pre']}m", 44, PLAYER, bold=True), tx("copies sold before it went on sale", 15, GREY_A)
                   ).arrange(DOWN, aligned_edge=LEFT, buff=0.12).move_to([2.6, 0.2, 0])
        src = source("Rockstar Games and Take-Two, press release of 20 November 2026 (Form 8-K): the company's own estimate", size=12)
        beat(self,
             "On the nineteenth of November 2026, a single video game went on sale. <bookmark mark='a'/> By the end of its first day, its publisher "
             f"estimated, players had spent {H['dayone']:.2f} billion dollars on it, <bookmark mark='b'/> and {H['pre']} "
             "million copies had been sold before the doors opened. Its publisher called it the biggest launch in "
             "entertainment, in any medium, films included.",
             base=[src], steps=[pad, c])

    def scale(self):
        H = R["hook"]
        items = [("Grand Theft Auto VI's first day, retail sales", H["dayone"], STOCK, bn(H["dayone"], 2)),
                 ("all of Take-Two's net bookings, fiscal 2026", H["nb26"], PUB, bn(H["nb26"], 2))]
        rows = hbars(items, max_value=7.5, x0=0.8, top=0.9, row=1.3, length=5.2, size=17, bar_h=0.62)
        hd = tx("One day against a whole year", 22, WHITE, bold=True).to_edge(UP, buff=0.8)
        src = source("Take-Two, press release of 20 November 2026 (company estimate) and Form 10-K for fiscal 2026", size=12)
        beat(self,
             f"<bookmark mark='a'/> {H['dayone']:.2f} billion dollars of sales in one day, by the company's estimate, "
             f"<bookmark mark='b'/> against {H['nb26']:.2f} billion of net bookings in the whole of its previous year. Not all of "
             "the day's money is the publisher's: shops and online stores keep their share. But one game, on one day, sold more "
             "than half as much as everything the company sold the year before.",
             base=[rows.axis, hd, src], steps=list(rows))

    def series(self):
        H = R["hook"]
        box = draw.console_box(2.0).move_to([-3.6, -1.4, 0])
        c = stat_cards([(f"{H['gta5']}m+", "copies of Grand Theft Auto V shipped since 2013", PUB),
                        ("2013 to 2026", "thirteen years between the two games", STOCK)], y=0.4, size=40, span=8)
        c.shift(RIGHT * 2.2)
        src = source("Take-Two Interactive, Form 10-K for fiscal 2026", size=12)
        beat(self,
             "The game it follows came out in 2013. <bookmark mark='a'/> Grand Theft Auto V has sold more than "
             f"{H['gta5']} million copies since, each with access to its online world. <bookmark mark='b'/> It kept "
             "earning for thirteen years because players kept paying inside it. In games, a hit is not a product sold once but "
             "an annuity: a stream of payments that keeps arriving long after the launch.",
             base=[box, src], steps=list(c))

    def buyers(self):
        H = R["hook"]
        c = stat_cards([(bn(H["msft"], 1), "Microsoft's price for Activision Blizzard, completed October 2023", HW),
                        (f"${H['ea']}", "a share, cash, for Electronic Arts, taken private in August 2026", PUB)], y=0.4, size=42, span=11)
        src = source("Microsoft, Form 10-K for fiscal 2026; Electronic Arts, Form 8-K, 4 August 2026", size=12)
        beat(self,
             "And the buyers have noticed. <bookmark mark='a'/> Microsoft paid seventy-five billion dollars for Activision "
             "Blizzard, completed in October 2023. <bookmark mark='b'/> This August, Saudi Arabia's Public Investment Fund and two private "
             "investment firms took Electronic Arts private, at 210 dollars a share in cash.",
             base=[src], steps=list(c))

    def title(self):
        card_ = part_title(PART, ASK)
        if card_.width > 13:
            card_.scale_to_fit_width(13)
        with self.voiceover("Industry, Built. Part forty: video games. How did games become one of the biggest businesses in "
                            "entertainment, and who takes the thirty per cent?"):
            self.play(FadeIn(card_[0]), FadeIn(card_[1:3], shift=UP * 0.15), run_time=1.0)
            self.play(Create(card_[3]), Write(card_[4]), run_time=2)
        self.clear_scene()
