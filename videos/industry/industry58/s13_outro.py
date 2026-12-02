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
             f"years, paid by its apps. <bookmark mark='b'/> {U['value']['pick'] - U['value']['alone']:.0f} billion added in the "
             f"Works by a head office that picks winners. <bookmark mark='c'/> {A['aws_share25']:.0f} per cent of Amazon's "
             f"segment profit from its cloud. <bookmark mark='d'/> {C['aapl_bb_cum']:.0f} billion of Apple shares bought back "
             f"since 2013. <bookmark mark='e'/> And {100 * R['groups']['levels'][3]['claim']:.1f} per cent: a family's share of "
             "the profits of a company it fully controls, three steps down a pyramid.",
             base=[src], steps=list(c1) + list(c2))

    def close(self):
        a = draw.office_tower(1.3).move_to([-4.4, 0.4, 0])
        b = draw.org_chart(4, w=4.4, labels=["core", "bet", "bet", "bet"]).move_to([0, 0.3, 0])
        c = draw.factory(1.8).move_to([4.4, 0.2, 0])
        nxt = tx("Next: Part 59, Birth", 26, HEAD, bold=True).move_to([0, -2.7, 0])
        with self.voiceover("A head office, one core and its bets. Next time, how a whole new industry begins, and why most of "
                            "its first companies die: birth."):
            self.play(LaggedStart(FadeIn(a), FadeIn(b), FadeIn(c), lag_ratio=0.3), run_time=2.0)
            self.play(FadeIn(nxt))
        self.clear_scene()
