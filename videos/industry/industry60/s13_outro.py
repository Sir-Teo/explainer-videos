from __future__ import annotations

from videos.industry.industry60.common import *  # noqa: F403


class Outro(VoiceoverScene):
    def construct(self):
        self.recap()
        self.numbers()
        self.close()

    def recap(self):
        lines = [("decline comes as erosion, a cliff, a squeeze, or by policy", NEW),
                 ("incumbents see it; the new product just earns less", CORE),
                 ("run as usual, a shrinking business is worth least; a consolidator, most", LIVE),
                 ("with equal costs the largest should leave first", DEAD),
                 ("pensions, clean-up and towns outlive the business", COAL)]
        g = VGroup(*[tx(t, 19, c, bold=True) for t, c in lines]).arrange(DOWN, aligned_edge=LEFT, buff=0.4).move_to([0, 0.0, 0])
        for r_ in g:
            fit(r_)
        beat(self,
             "So what does a dying industry look like from the inside, and can it be a good business? <bookmark mark='a'/> "
             "Decline comes as slow erosion, a cliff, a squeeze, or a date set by the state. <bookmark mark='b'/> The "
             "incumbents usually see it coming; the new product simply earns them less. <bookmark mark='c'/> Run as usual, a "
             "shrinking business is worth least; harvested, more; in the hands of a consolidator, most. "
             "<bookmark mark='d'/> When the market can no longer carry everyone, theory says the largest should leave first. "
             "<bookmark mark='e'/> And the pensions, the clean-up and the towns outlive the business. Decline can be a very "
             "good business, for the last owner standing; it is rarely a good one for the people who worked in it.",
             base=[head("Shrinking, and sometimes rich")], steps=list(g))

    def numbers(self):
        H, U, T = R["hook"], R["run"], R["table"]
        c1 = stat_cards([(f"-{100 * (1 - H['ship25'] / H['ship15']):.0f}%", "Altria's cigarettes, 2015-2025", TOB),
                         (bn(H["div_sum"], 0), "its dividends over those years", LIVE),
                         (f"-{T[0]['fall']:.0f}%", "newspaper advertising since 2000, in real terms", PAPER)], y=1.1, size=30, span=12.4)
        c2 = stat_cards([(bn(U["choices"]["sell"], 2) + " vs " + bn(U["choices"]["as usual"], 2), "Run it: sold, against run as usual", NEW),
                         (f"{get('cdc60.land24'):.0f}%", "of American adults with a landline at home", OLD)], y=-1.3, size=30, span=10.0)
        src = source("Altria's Forms 10-K; Pew; the Works; NCHS", size=12)
        beat(self,
             f"Five numbers to keep. <bookmark mark='a'/> Altria's cigarettes, down {100 * (1 - H['ship25'] / H['ship15']):.0f} "
             f"per cent in ten years, <bookmark mark='b'/> while it paid its owners {H['div_sum']:.0f} billion dollars. "
             f"<bookmark mark='c'/> Newspaper advertising, down {T[0]['fall']:.0f} per cent since 2000 in today's money. "
             f"<bookmark mark='d'/> Run it's business, worth {U['choices']['sell']:.2f} billion sold and "
             f"{U['choices']['as usual']:.2f} billion run as usual. <bookmark mark='e'/> And about a fifth of American adults "
             "with a landline at home.",
             base=[src], steps=list(c1) + list(c2))

    def close(self):
        a = draw.newspaper(1.3).move_to([-4.6, 0.3, 0])
        b = draw.film_roll(1.1).move_to([-1.2, 0.2, 0])
        c = draw.desk_phone(1.6).move_to([2.2, 0.0, 0])
        d = draw.vinyl(0.8).move_to([5.0, 0.2, 0])
        nxt = tx("Next: Part 61, One Industry, Five Countries", 26, NEW, bold=True).move_to([0, -2.7, 0])
        with self.voiceover("A newspaper, a roll of film, a telephone with a cord, and a record that came back. Next time, "
                            "one industry in five countries, and why it looks so different in each."):
            self.play(LaggedStart(FadeIn(a), FadeIn(b), FadeIn(c), FadeIn(d), lag_ratio=0.3), run_time=2.0)
            self.play(FadeIn(nxt))
        self.clear_scene()
