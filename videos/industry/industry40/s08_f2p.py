from __future__ import annotations

from videos.industry.industry40.common import *  # noqa: F403


class Free(VoiceoverScene):
    def construct(self):
        card(self, 6, "Free to play", "How does a game that costs nothing earn billions?",
             "Chapter six. Free to play. Many of the most played games charge nothing to start. A small share of players pay, "
             "and pay a great deal.", lit=("dollar", "unit"))
        self.payers()
        self.spend()
        self.creators()
        self.concentration()
        self.money()
        self.lesson()

    def payers(self):
        F = R["f2p"]
        big = draw.crowd(40, 0.32, GREY_B, cols=10).move_to([-2.6, 0.0, 0])
        big[0].set_color(STOCK)
        lab1 = tx(f"{F['dau']:.0f} million players a day", 20, PLAYER, bold=True).move_to([3.2, 0.8, 0])
        lab2 = tx(f"about {F['payers']} million of them pay: {100 * F['payers'] / F['dau']:.1f}%", 20, STOCK, bold=True).move_to([3.2, -0.2, 0])
        src = source("Roblox, Form 10-Q for the third quarter of 2026", size=12)
        beat(self,
             "Take Roblox, a platform of games made by its own users. <bookmark mark='a'/> In the third quarter of 2026, "
             f"{F['dau']:.0f} million people used it on an average day. <bookmark mark='b'/> About {F['payers']} million of them "
             f"paid anything that day: {100 * F['payers'] / F['dau']:.1f} per cent.",
             base=[big, src], steps=[lab1, lab2])

    def spend(self):
        F = R["f2p"]
        items = [("per player, all of them", 100 * F["perdau"], PLAYER, f"${F['perdau']:.2f} a day"),
                 ("per paying player", 100 * F["perpayer"], STOCK, f"${F['perpayer']:.2f} a day")]
        rows = hbars(items, max_value=1100, x0=0.6, top=0.9, row=1.2, length=5.0, size=17, bar_h=0.6)
        hd = tx("Roblox's daily bookings, third quarter of 2026", 22, WHITE, bold=True).to_edge(UP, buff=0.8)
        src = source("Roblox, Form 10-Q for the third quarter of 2026", size=12)
        beat(self,
             f"<bookmark mark='a'/> Averaged over everyone, Roblox took in {100 * F['perdau']:.0f} cents per player per day. "
             f"<bookmark mark='b'/> Averaged over the players who paid, {F['perpayer']:.2f} dollars: about "
             f"{F['perpayer'] / F['perdau']:.0f} times as much. The free players are the audience, the crowd and the content; the "
             "payers are the business.",
             base=[rows.axis, hd, src], steps=list(rows))

    def creators(self):
        F = R["f2p"]
        c = stat_cards([(f"${1e3 * F['devex']:.0f}m", "paid to the creators of Roblox games, third quarter of 2026", DEV),
                        (bn(F["q3"], 2), "Roblox's bookings in the quarter", PLAYER)], y=0.4, size=44, span=10)
        src = source("Roblox, Form 10-Q for the third quarter of 2026", size=12)
        beat(self,
             "Roblox does not make most of its games. <bookmark mark='a'/> It paid the people who do "
             f"{1e3 * F['devex']:.0f} million dollars in the quarter, <bookmark mark='b'/> out of {F['q3']:.1f} billion of bookings: "
             f"about {100 * F['devex'] / F['q3']:.0f} cents of each dollar. A platform of user-made games is a console maker, a "
             "store and a publisher at once, and sets its own fee.",
             base=[src], steps=list(c))

    def concentration(self):
        F = R["f2p"]
        bar = viz.bar_split([("top 50 games", F["top50"], STOCK), ("everything else", 100 - F["top50"], GREY_B)], total=100, width=10,
                            height=0.8).move_to([0, 0.3, 0])
        l1 = tx(f"{F['top50']}% of hours in the top 50 games", 17, STOCK, bold=True).next_to(bar[0], DOWN, buff=0.2)
        l2 = tx("millions of others share the rest", 17, GREY_B, bold=True).next_to(bar[1], DOWN, buff=0.2)
        hd = tx("Where Roblox's players spent their time, December 2025", 22, WHITE, bold=True).to_edge(UP, buff=0.8)
        src = source("Roblox, Form 10-Q for the third quarter of 2026", size=12)
        beat(self,
             f"<bookmark mark='a'/> Even on a platform of millions of games, half the time, {F['top50']} per cent of hours played "
             "in December 2025, went to the top fifty. <bookmark mark='b'/> Everyone else shared the rest. The hit "
             "distribution of chapter four, in a world built by its users.",
             base=[hd, src], steps=[VGroup(bar[0], l1), VGroup(bar[1], l2)])

    def money(self):
        F = R["f2p"]
        c = stat_cards([(bn(F["rb_rev"], 2), "Roblox's revenue, 2025", PLAYER), (bn(F["rb_op"], 2), "its operating income", LOSS),
                        (f"{100 * (F['q3'] / F['q3p'] - 1):+.0f}%", "bookings, Q3 2026 against a year before", LOSS)], y=0.4, size=40, span=11)
        src = source("Roblox, Form 10-K for 2025 via SEC company facts; Form 10-Q for the third quarter of 2026", size=12)
        beat(self,
             f"<bookmark mark='a'/> For all its players, Roblox took in {F['rb_rev']:.1f} billion dollars in 2025 <bookmark mark='b'/> "
             f"and lost {abs(F['rb_op']):.1f} billion on its operations, after paying creators, its servers and its staff. "
             f"<bookmark mark='c'/> And in the third quarter of 2026 its bookings fell "
             f"{100 * (1 - F['q3'] / F['q3p']):.0f} per cent from a year before. Free to play is a business of a few payers, and "
             "the few can stop.",
             base=[src], steps=list(c))

    def lesson(self):
        lines = [("most players never pay: they are the crowd that makes the game worth joining", PLAYER),
                 ("a few per cent pay, and pay a great deal", STOCK),
                 ("the money concentrates in a few games, as in every hit business", PUB)]
        g = VGroup(*[tx(t, 19, c, bold=True) for t, c in lines]).arrange(DOWN, aligned_edge=LEFT, buff=0.45).move_to([0, -0.1, 0])
        for r_ in g:
            if r_.width > 12.8:
                r_.scale_to_fit_width(12.8)
        tag = estimate_tag("this series' reading", size=12)
        beat(self,
             "In this series' reading: <bookmark mark='a'/> most players never pay; they are the crowd that makes the game "
             "worth joining. <bookmark mark='b'/> A few per cent pay, and pay a great deal. <bookmark mark='c'/> And the money "
             "concentrates in a few games, as in every hit business.",
             base=[head("Free to play"), tag], steps=list(g))
