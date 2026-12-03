from __future__ import annotations

from videos.industry.industry59.common import *  # noqa: F403


class Outro(VoiceoverScene):
    def construct(self):
        self.recap()
        self.numbers()
        self.close()

    def recap(self):
        lines = [("a new industry draws a crowd while the price is high", NEW),
                 ("the early and the large get cheaper fastest, and the door closes", LIVE),
                 ("the shakeout leaves an oligopoly; early entrants survive most", CORE),
                 ("investors, not customers, pay for the birth", DEAD),
                 ("launch is in its rush now, with one firm far ahead", SPX)]
        g = VGroup(*[tx(t, 19, c, bold=True) for t, c in lines]).arrange(DOWN, aligned_edge=LEFT, buff=0.4).move_to([0, 0.0, 0])
        for r_ in g:
            fit(r_)
        beat(self,
             "Back to the rocket on its pad, one of hundreds a year. So how does a new industry begin, and why do most of its first companies die? <bookmark mark='a'/> It draws a "
             "crowd while the price is high and the product crude. <bookmark mark='b'/> The early and the large get cheaper "
             "fastest, the price falls below what newcomers can manage, and the door closes from the inside. "
             "<bookmark mark='c'/> The shakeout leaves an oligopoly, mostly of early entrants. <bookmark mark='d'/> Investors, "
             "not customers, pay for the birth. <bookmark mark='e'/> And launch is in its rush now, with one firm far ahead.",
             base=[head("Born, and mostly dead")], steps=list(g))

    def numbers(self):
        H, C, Y, M = R["hook"], R["cycle"], R["young"], R["money"]
        loss = sum(-M[t]["opinc"] for t in ("JOBY", "ACHR", "SPCE", "QS", "IONQ", "RKLB", "PONY"))
        c1 = stat_cards([(f"{H['orgs']}", f"organizations that tried for orbit in {H['year']}", NEW),
                         (f"{H['spx_pay']:.0f}%", "SpaceX's share of the payload mass, 2025", SPX),
                         (f"{C['survival'][0]:.0f}%", "of the Works' earliest entrants still producing at year 60", LIVE)], y=1.1, size=30, span=12.4)
        c2 = stat_cards([(f"{Y['mean5']:.0f}%", "of new American firms still in business after five years", CORE),
                         (bn(loss), "operating losses of seven listed newborns, 2020-25", DEAD)], y=-1.3, size=30, span=9.6)
        src = source("GCAT; the Works; Census Business Dynamics Statistics; SEC company facts", size=12)
        beat(self,
             f"Five numbers to keep. <bookmark mark='a'/> {H['orgs']} organizations trying for orbit in {H['year']}. "
             f"<bookmark mark='b'/> {H['spx_pay']:.0f} per cent of the mass carried by one of them. <bookmark mark='c'/> "
             f"{C['survival'][0]:.0f} per cent of the Works' earliest entrants surviving sixty years, against almost none of "
             f"the late. <bookmark mark='d'/> About half of new American firms gone within five years. <bookmark mark='e'/> "
             f"And {loss:.0f} billion dollars of operating losses at seven listed newborns in six years.",
             base=[src], steps=list(c1) + list(c2))

    def close(self):
        a = draw.rocket(1.8).move_to([-4.2, 0.2, 0])
        b = draw.car(1.8).move_to([0, -0.1, 0])
        c = draw.factory(1.8).move_to([4.2, 0.2, 0])
        nxt = tx("Next: Part 60, Decline", 26, NEW, bold=True).move_to([0, -2.7, 0])
        with self.voiceover("A rocket, a driverless car and a factory: two industries being born, and one that was born "
                            "long ago. Next time, the other end of the life cycle: decline."):
            self.play(LaggedStart(FadeIn(a), FadeIn(b), FadeIn(c), lag_ratio=0.3), run_time=2.0)
            self.play(FadeIn(nxt))
        self.clear_scene()
