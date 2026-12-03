from __future__ import annotations

from videos.industry.industry57.common import *  # noqa: F403


class Outro(VoiceoverScene):
    def construct(self):
        self.recap()
        self.numbers()
        self.close()

    def recap(self):
        lines = [("supply chains are webs, and many strands run through one plant, country or lane", NODE),
                 ("what an outage costs depends on stocks, time and substitutes, not on size", STOCK),
                 ("chokepoints form because scale, learning and clusters reward the biggest", CHIP),
                 ("governments now close them on purpose, and subsidize copies", SHOCK),
                 ("a spare is worth more to the economy than to the firm that pays for it", SAFE)]
        g = VGroup(*[tx(t, 19, c, bold=True) for t, c in lines]).arrange(DOWN, aligned_edge=LEFT, buff=0.4).move_to([0, 0.0, 0])
        for r_ in g:
            fit(r_)
        beat(self,
             "So which single factories, countries and sea lanes does the world economy depend on? <bookmark mark='a'/> More "
             "than anyone can list, because supply chains are webs, and many of their strands run through one plant, one "
             "country or one sea lane. <bookmark mark='b'/> What an outage costs depends less on the size of the link than on "
             "the stocks behind it, how long it lasts and whether there is a substitute. <bookmark mark='c'/> Chokepoints form "
             "because scale, learning and clusters reward the biggest producer. <bookmark mark='d'/> Governments now close them "
             "on purpose, and pay for copies at home. <bookmark mark='e'/> And a spare is worth more to the economy than to the "
             "firm that would have to pay for it.",
             base=[head("The thinnest links")], steps=list(g))

    def numbers(self):
        U, T, S, St, F = R["run"], R["table"], R["shocks"], R["states"], R["firms"]
        c1 = stat_cards([(bn(U["pa_loss"]), "cars lost in the Works when the PA12 plant stops 90 days", SHOCK),
                         (f"{T['ga']:.0f}%", "China's share of primary gallium, 2025", CN),
                         (f"{S['suez23']:.0f} to {S['suez25']:.0f}", "ships a day through Suez, 2023 and 2025", SEA)], y=1.1, size=30, span=12.4)
        c2 = stat_cards([(f"{St['mc_peak'][0] / 1000 / St['mc19']:.1f}x", "America's factory building, 2024 peak over 2019", SAFE),
                         (f"{bn(F['res']['private'], 1)} vs {bn(F['res']['social'], 1)}", "a second source's worth to its buyer, and to all", STOCK)],
                        y=-1.3, size=30, span=9.6)
        src = source("the Works; USGS; IMF PortWatch; Census Bureau via FRED", size=12)
        beat(self,
             f"Five numbers to keep. <bookmark mark='a'/> About {U['pa_loss']:.0f} billion dollars of cars lost in the Works when "
             f"one resin plant stops for ninety days. <bookmark mark='b'/> {T['ga']:.0f} per cent of the world's primary gallium "
             f"from one country. <bookmark mark='c'/> {S['suez23']:.0f} ships a day through Suez in 2023, {S['suez25']:.0f} in "
             f"2025. <bookmark mark='d'/> America's factory building, {St['mc_peak'][0] / 1000 / St['mc19']:.0f} times its 2019 "
             f"pace at the peak. <bookmark mark='e'/> And a second source worth {F['res']['private']:.1f} billion a year to the "
             f"firm that buys it, and {F['res']['social']:.0f} billion to everyone.",
             base=[src], steps=list(c1) + list(c2))

    def close(self):
        a = draw.factory(2.0).move_to([-4.4, 0.3, 0])
        b = draw.ship(3.0).move_to([0, -0.1, 0])
        c = draw.chip_fab(2.0).move_to([4.4, 0.3, 0])
        nxt = tx("Next: Part 58, The Giants", 26, NODE, bold=True).move_to([0, -2.7, 0])
        with self.voiceover("A chemical plant, a ship and a chip fab: each an ordinary link, until it stops. Next time, the "
                            "companies that are in twenty industries at once, and whether that is ever a good idea: the giants."):
            self.play(LaggedStart(FadeIn(a), FadeIn(b), FadeIn(c), lag_ratio=0.3), run_time=2.0)
            self.play(FadeIn(nxt))
        self.clear_scene()
