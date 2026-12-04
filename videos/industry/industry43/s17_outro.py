from __future__ import annotations

from videos.industry.industry43.common import *  # noqa: F403


class Outro(VoiceoverScene):
    def construct(self):
        self.recap()
        self.close()

    def recap(self):
        lines = [("a bank's loans create deposits that can leave any day, while the loans run for years", DEP),
                 ("it earns a thin spread and fees, multiplied about ten times by leverage", EQUITY),
                 ("its main cost, credit losses, arrives years after the sale", LOSS),
                 ("rising rates can sink the value of the safest bonds", RATE),
                 ("doubt becomes a run, unless deposits are insured and the central bank lends", STOCK)]
        g = VGroup(*[tx(t, 19, c, bold=True) for t, c in lines]).arrange(DOWN, aligned_edge=LEFT, buff=0.4).move_to([0, 0.0, 0])
        for r_ in g:
            if r_.width > 12.8:
                r_.scale_to_fit_width(12.8)
        beat(self,
             "Back to that Thursday in March 2023, and the money leaving faster than the bank could pay it. So what does a bank "
             "sell? <bookmark mark='a'/> When it lends, it creates deposits that their owners can take back any day, while the "
             "loans behind them run for years. <bookmark mark='b'/> It earns a thin spread on that, plus fees for moving and "
             "minding money, about one per cent of what it owns in all, multiplied about ten times by its leverage. "
             "<bookmark mark='c'/> Its main cost, the loans that are never repaid, arrives years after the sale, which is why "
             "booms flatter it. <bookmark mark='d'/> A rise in rates can sink the value of even the safest bonds it owns. "
             "<bookmark mark='e'/> And because it cannot pay everyone at once, doubt becomes a run, unless deposits are "
             "insured and a central bank stands ready to lend: a safety net that every country builds differently, and pays "
             "for. That is how a bank that was profitable on Wednesday can be gone by Friday.",
             base=[head("What a bank sells")], steps=list(g))

    def close(self):
        cert = draw.certificate(2.8, title="SHARES").move_to([-3.2, 0.2, 0])
        board = draw.price_board(4.0).move_to([3.0, 0.2, 0])
        ask = tx("what does an investment bank sell, and who keeps the fees?", 20, WHITE, bold=True).move_to([0, -1.9, 0])
        nxt = tx("Next: Part 44, Investment Banks and Markets", 26, STOCK, bold=True).move_to([0, -2.8, 0])
        with self.voiceover("Next time, the other half of finance. Until 1999, Goldman Sachs was a partnership: the partners' "
                            "own money stood behind everything it did. Then it sold shares to the public. A bank like this "
                            "one lends; a firm like that sells advice, deals and trades. What, exactly, are its fees for, and "
                            "who keeps them?"):
            self.play(LaggedStart(FadeIn(cert), FadeIn(board), lag_ratio=0.3), run_time=2.0)
            self.play(FadeIn(ask, shift=UP * 0.15))
            self.play(FadeIn(nxt))
        self.clear_scene()
