from __future__ import annotations

from videos.industry.industry40.common import *  # noqa: F403


class Live(VoiceoverScene):
    def construct(self):
        card(self, 5, "The game that never ends", "Why do publishers earn most of their money after a game is sold?",
             "Chapter five. Live services. In this series' reading, the biggest change in the business: a game is no longer "
             "finished when it is sold. It keeps selling, from the inside.", lit=("dollar", "unit"))
        self.shares()
        self.team()
        self.bookings()
        self.mobile()
        self.lesson()

    def shares(self):
        L = R["live"]
        items = [("Electronic Arts: live services and other", L["ea"], LIVE, f"{L['ea']}% of revenue"),
                 ("Take-Two: recurrent consumer spending", L["rcs"], LIVE, f"{L['rcs']}% of revenue")]
        rows = hbars(items, max_value=100, x0=0.6, top=0.9, row=1.2, length=3.6, size=16, bar_h=0.6)
        hd = tx("Money from players after they have the game, fiscal 2026", 22, WHITE, bold=True).to_edge(UP, buff=0.8)
        src = source("Electronic Arts and Take-Two Interactive, Forms 10-K for fiscal 2026", size=12)
        beat(self,
             f"<bookmark mark='a'/> At Electronic Arts, {L['ea']} per cent of revenue in its last full year came from live "
             "services: extra content, subscriptions and in-game purchases. <bookmark mark='b'/> At Take-Two, "
             f"{L['rcs']} per cent came from what it calls recurrent consumer spending: virtual currency, add-ons and in-game "
             "purchases. The sale of the game itself is now the smaller part of the business.",
             base=[rows.axis, hd, src], steps=list(rows))

    def team(self):
        q = quote(["'Ultimate Team allows players to collect current and former players in order to build and compete",
                   "as a personalized team. Live services net revenue generated from extra content purchased",
                   "within Ultimate Team ... is material to our business.'"], "Electronic Arts, Form 10-K for fiscal 2026", size=18).move_to([0, 1.2, 0])
        cards_ = VGroup(*[RoundedRectangle(corner_radius=0.06, width=0.7, height=1.0, stroke_color=STOCK, stroke_width=2, fill_color="#1F2633",
                                           fill_opacity=1).rotate((k - 2) * 0.12) for k in range(5)]).arrange(RIGHT, buff=-0.15).move_to([0, -1.6, 0])
        src = source("Electronic Arts, Form 10-K for fiscal 2026", size=12)
        beat(self,
             "One engine of this is EA's football game. <bookmark mark='a'/> In its Ultimate Team mode, players build a squad "
             "by collecting footballers, and can buy extra content to do it. <bookmark mark='b'/> In this series' reading, it is "
             "a card game with no last card: there is always a better squad to build. EA calls the money it makes material to "
             "its business.",
             base=[src], steps=[q, cards_])

    def bookings(self):
        L = R["live"]
        items = [("net bookings: what players committed to spend", L["ea_nb"], LIVE, bn(L["ea_nb"], 2)),
                 ("net revenue: what the accounts recognised", L["ea_rev"], PUB, bn(L["ea_rev"], 2))]
        rows = hbars(items, max_value=9, x0=1.0, top=0.9, row=1.2, length=4.8, size=16, bar_h=0.6)
        hd = tx("Electronic Arts, fiscal 2026", 22, WHITE, bold=True).to_edge(UP, buff=0.8)
        note = tx("the difference: money for games and content still to be delivered, held as deferred revenue", 17, GREY_B).to_edge(DOWN, buff=0.9)
        src = source("Electronic Arts, Form 10-K for fiscal 2026", size=12)
        beat(self,
             "Live services change how a publisher counts. <bookmark mark='a'/> Electronic Arts' players committed "
             f"{L['ea_nb']:.1f} billion dollars in its last year: its net bookings. <bookmark mark='b'/> Its accounts recognised "
             f"{L['ea_rev']:.1f} billion as revenue. <bookmark mark='c'/> The difference is money for things still to be delivered, "
             "like a season of content, which the accounts spread over the time the game is played, as software companies do "
             "with a year's subscription.",
             base=[rows.axis, hd, src], steps=[rows[0], rows[1], note])

    def mobile(self):
        L = R["live"]
        ph = draw.phone(2.4).move_to([-3.6, -0.3, 0])
        c = VGroup(tx(f"{L['mobile']}%", 44, DEV, bold=True), tx("of Take-Two's revenue from mobile games, fiscal 2026", 15, GREY_A)
                   ).arrange(DOWN, aligned_edge=LEFT, buff=0.1).move_to([2.2, 0.2, 0])
        src = source("Take-Two Interactive, Form 10-K for fiscal 2026", size=12)
        beat(self,
             f"<bookmark mark='a'/> And the biggest platform of all is the phone. Half of Take-Two's revenue, {L['mobile']} per "
             "cent, came from mobile games, which in this series' reading are mostly free to start and paid for inside. That is "
             "the next chapter's business.",
             base=[ph, src], steps=[c])

    def lesson(self):
        lines = [("a game is now a service: it keeps selling after it is sold", LIVE),
                 ("most of the money comes from players who stay and spend inside", STOCK),
                 ("so publishers make fewer, longer-lived games", PUB)]
        g = VGroup(*[tx(t, 20, c, bold=True) for t, c in lines]).arrange(DOWN, aligned_edge=LEFT, buff=0.45).move_to([0, -0.1, 0])
        tag = estimate_tag("this series' reading", size=12)
        beat(self,
             "In this series' reading: <bookmark mark='a'/> a game is now a service that keeps selling after it is sold. "
             "<bookmark mark='b'/> Most of the money comes from the players who stay and spend inside it. <bookmark mark='c'/> "
             "So publishers make fewer games, and keep each one alive longer. Software's subscription lesson, in Part 36, "
             "applied to play.",
             base=[head("Live services"), tag], steps=list(g))
