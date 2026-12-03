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
        c2 = stat_cards([(bn(U["choices"]["sell"], 2) + " vs " + bn(U["choices"]["as usual"], 2), f"Larkfield Press: sold, against run as usual", NEW),
                         (f"{get('cdc60.land24'):.0f}%", "of American adults with a landline at home", OLD)], y=-1.3, size=30, span=10.0)
        src = source("Altria's Forms 10-K; Pew; the Works; NCHS", size=12)
        beat(self,
             "Five things to take away. <bookmark mark='a'/> Altria sold half as many cigarettes in 2025 as ten years "
             f"before, <bookmark mark='b'/> and paid its owners {H['div_sum']:.0f} billion dollars along the way. "
             "<bookmark mark='c'/> Newspapers lost nearly nine-tenths of their advertising money, in today's dollars. "
             f"<bookmark mark='d'/> Larkfield Press was worth three times as much sold to a consolidator as carried on as usual. "
             "<bookmark mark='e'/> And only about one American adult in five still has a landline at home.",
             base=[src], steps=list(c1) + list(c2))

    def close(self):
        a = draw.blast_furnace(2.4).move_to([-4.4, 0.3, 0])
        b = draw.certificate(3.0, color=NEW, title="GOLDEN SHARE").move_to([0.0, 0.4, 0])
        c = draw.capitol(2.2, color=CORE).move_to([4.4, 0.2, 0])
        nxt = tx("Next: Part 61, One Industry, Five Countries", 26, NEW, bold=True).move_to([0, -2.7, 0])
        with self.voiceover("One old industry closes this film and opens the next. <bookmark mark='a'/> In June 2025 U. S. "
                            "Steel, an American steelmaker founded in 1901, was sold to Japan's Nippon Steel. "
                            "<bookmark mark='b'/> As the price of its approval, the American government took a single share "
                            "in it, a golden share, with rights over the company's governance, its production at home and "
                            "its trade. <bookmark mark='c'/> Why would a government want a say in a business the market "
                            "could run? And why does the same industry, with the same furnaces, look so different from one "
                            "country to the next? Next time: one industry, five countries.") as vo:
            vo.wait_until("a")
            self.play(FadeIn(a, shift=UP * 0.2), run_time=1.0)
            vo.wait_until("b")
            self.play(FadeIn(b, shift=UP * 0.2), run_time=1.0)
            vo.wait_until("c")
            self.play(FadeIn(c, shift=UP * 0.2), run_time=1.0)
            self.play(FadeIn(nxt))
        self.clear_scene()
