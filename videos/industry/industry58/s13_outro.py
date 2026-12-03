from __future__ import annotations

from videos.industry.industry58.common import *  # noqa: F403


class Outro(VoiceoverScene):
    def construct(self):
        self.recap()
        self.numbers()
        self.close()

    def recap(self):
        lines = [("a giant is, among other things, an investor that need not ask anyone", HEAD),
                 ("it beats the market when it knows more and outside money is dear", GAIN),
                 ("it loses when it spends for size or shares for peace", LOSS),
                 ("today's giants are one great business funding bets", CORE),
                 ("the old portfolios are breaking up, on time, by choice", BET)]
        g = VGroup(*[tx(t, 19, c, bold=True) for t, c in lines]).arrange(DOWN, aligned_edge=LEFT, buff=0.4).move_to([0, 0.0, 0])
        for r_ in g:
            fit(r_)
        beat(self,
             "Back to the company read as two: the apps that pay for everything and the headsets that cost billions. So why are some companies in twenty industries at once? <bookmark mark='a'/> Because a giant is, among other "
             "things, an investor that does not have to ask anyone. <bookmark mark='b'/> That pays when its head office knows "
             "more than the market and outside money is dear, which is why groups thrive where capital markets are thin. "
             "<bookmark mark='c'/> It costs when the head office spends for size or shares the money out for peace. "
             "<bookmark mark='d'/> Today's giants are mostly one great business paying for bets, some of which work. "
             "<bookmark mark='e'/> And the old portfolios are taking themselves apart, on time and by their own choice.",
             base=[head("The giants")], steps=list(g))

    def numbers(self):
        H, U, A, C = R["hook"], R["run"], R["amazon"], R["capital"]
        c1 = stat_cards([(bn(H["rl_cum"], 1), "lost by Meta's Reality Labs, 2020-2025", LOSS),
                         (bn(U["value"]["pick"] - U["value"]["alone"], 1), "what the Works' group adds by picking winners", GAIN),
                         (f"{A['aws_share25']:.0f}%", "AWS's share of Amazon's segment profit, 2025", CORE)], y=1.1, size=30, span=12.4)
        c2 = stat_cards([(bn(C["aapl_bb_cum"]), "Apple's buybacks, 2013-2026", HEAD),
                         (f"{100 * R['groups']['levels'][3]['claim']:.1f}%", "a family's claim on profits three steps down a pyramid", BET)],
                        y=-1.3, size=30, span=9.6)
        src = source("Forms 10-K of Meta, Amazon and Apple; the Works", size=12)
        beat(self,
             f"Five numbers to keep. <bookmark mark='a'/> {H['rl_cum']:.0f} billion dollars lost by Meta's Reality Labs in six "
             "years, paid for by its apps. <bookmark mark='b'/> What a head office that picks winners adds in the Works, over "
             "standing alone. <bookmark mark='c'/> Most of Amazon's segment profit, from its cloud. <bookmark mark='d'/> "
             f"{C['aapl_bb_cum']:.0f} billion dollars of Apple shares bought back since 2013. <bookmark mark='e'/> And a "
             "family's share of the profits of a company it fully controls, three steps down a pyramid: about an eighth.",
             base=[src], steps=list(c1) + list(c2))

    def close(self):
        a = draw.rocket(2.6).move_to([-3.6, 0.3, 0])
        b = draw.rocket(1.9).move_to([-1.2, 0.0, 0])
        c = draw.rocket(1.5).move_to([1.0, -0.2, 0])
        d = draw.rocket(1.2).move_to([3.0, -0.35, 0])
        nxt = tx("Next: Part 59, Birth", 26, HEAD, bold=True).move_to([0, -2.7, 0])
        with self.voiceover("This film was about giants that already exist. The next starts before any giant does, on a "
                            "launch pad. In 2025, dozens of organizations tried to put something into orbit: space agencies, "
                            "old aerospace firms and a crowd of young companies. One company made about half of all the "
                            "attempts. Why does a new industry draw a crowd, and why do most of the crowd die? Next time: "
                            "birth."):
            self.play(LaggedStart(FadeIn(a), FadeIn(b), FadeIn(c), FadeIn(d), lag_ratio=0.3), run_time=2.0)
            self.play(FadeIn(nxt))
        self.clear_scene()
