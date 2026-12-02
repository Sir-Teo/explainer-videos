from __future__ import annotations

from videos.industry.industry56.common import *  # noqa: F403


class Outro(VoiceoverScene):
    def construct(self):
        self.recap()
        self.numbers()
        self.close()

    def recap(self):
        lines = [("factory-made parts learn: solar a quarter cheaper each doubling", SOLAR),
                 ("so the cost is the learning investment, and the cost of money", WIND),
                 ("the makers mostly lose money; the protected and the regulated earn it", COST),
                 ("the cheaper the panels, the more the bill is wires, storage and firm power", BATT),
                 ("and the hard cases, hydrogen and new nuclear, are still far from parity", NUC)]
        g = VGroup(*[tx(t, 19, c, bold=True) for t, c in lines]).arrange(DOWN, aligned_edge=LEFT, buff=0.4).move_to([0, 0.0, 0])
        for r_ in g:
            fit(r_)
        beat(self,
             "Back to the panels on a neighbour's roof, the end of a price fall few products have matched. So what does it cost to rebuild the energy system, and who is making the equipment? <bookmark mark='a'/> The "
             "parts made in factories by the million have learned: solar a quarter cheaper for every doubling, batteries "
             "a sixth. <bookmark mark='b'/> So the cost is mostly a learning investment paid early, and the price of the "
             "money borrowed to build. <bookmark mark='c'/> The makers, most of them Chinese, mostly lose money; the protected "
             "factories and the regulated owners earn it. <bookmark mark='d'/> As panels get cheaper, more of the bill is "
             "wires, storage and steady power. <bookmark mark='e'/> And the hard cases, hydrogen and new nuclear, are still "
             "far from competing on their own.",
             base=[head("Rebuilding the machine")], steps=list(g))

    def numbers(self):
        H, K, S, C = R["hook"], R["capital"], R["solar"], R["called"]
        c1 = stat_cards([(f"{H['lr']:.0f}%", "solar's learning rate, 1975-2025", SOLAR),
                         (f"{K['ratio']:.1f}x", "a solar farm's cost at 12% interest over 4%", WIND),
                         (mn(S["credits"]), "First Solar's 2025 manufacturing credits", GOOD)], y=1.1, size=30, span=12.4)
        c2 = stat_cards([(f"${R['hard']['vog_kw']:,.0f}", "Vogtle's cost per kilowatt", NUC),
                         (f"{C['ratio10']:.0f}x", "solar in 2025 over the 2010 outlook's projection", COST)], y=-1.3, size=30, span=9.6)
        src = source("OWID/IRENA; the Works; First Solar and Southern Company 10-Ks; EIA", size=12)
        beat(self,
             f"Five numbers to keep. <bookmark mark='a'/> {H['lr']:.0f} per cent cheaper for each doubling of solar. "
             f"<bookmark mark='b'/> {K['ratio']:.1f} times the cost when the money costs twelve per cent instead of four. "
             f"<bookmark mark='c'/> {S['credits']:,.0f} million dollars of manufacturing credits for one American solar maker in "
             f"one year. <bookmark mark='d'/> {R['hard']['vog_kw']:,.0f} dollars a kilowatt for America's newest reactors. "
             f"<bookmark mark='e'/> And twenty times more solar than the 2010 outlook expected.",
             base=[src], steps=list(c1) + list(c2))

    def close(self):
        a = draw.solar_panel(1.6).move_to([-4.4, 0.4, 0])
        b = draw.wind_turbine(1.8).move_to([0, -0.2, 0])
        c = draw.pylon(1.6).move_to([4.4, 0.2, 0])
        nxt = tx("Next: Part 57, Chokepoints", 26, SOLAR, bold=True).move_to([0, -2.7, 0])
        with self.voiceover("A panel, a turbine and a pylon: the cheap parts, the hard-won parts, and the part everyone now "
                            "waits for. Next time, the single factories the whole world economy depends on: chokepoints."):
            self.play(LaggedStart(FadeIn(a), FadeIn(b), FadeIn(c), lag_ratio=0.3), run_time=2.0)
            self.play(FadeIn(nxt))
        self.clear_scene()
