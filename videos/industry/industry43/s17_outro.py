from __future__ import annotations

from videos.industry.industry43.common import *  # noqa: F403


class Outro(VoiceoverScene):
    def construct(self):
        self.recap()
        self.close()

    def recap(self):
        lines = [("a bank borrows money that can leave today and lends it for years", DEP),
                 ("it earns a thin spread, multiplied about ten times by leverage", EQUITY),
                 ("its main cost, credit losses, arrives years after the sale", LOSS),
                 ("rising rates can sink the value of the safest bonds", RATE),
                 ("and doubt becomes a run, unless deposits are insured and the central bank lends", STOCK)]
        g = VGroup(*[tx(t, 19, c, bold=True) for t, c in lines]).arrange(DOWN, aligned_edge=LEFT, buff=0.4).move_to([0, 0.0, 0])
        for r_ in g:
            if r_.width > 12.8:
                r_.scale_to_fit_width(12.8)
        beat(self,
             "Back to that Thursday in March 2023, and the money leaving faster than the bank could pay it. So what does a bank sell? <bookmark mark='a'/> It borrows money that its owners can take back any day, and lends "
             "it for years. <bookmark mark='b'/> It earns a thin spread on that, about one per cent of what it owns, multiplied "
             "about ten times by its leverage. <bookmark mark='c'/> Its main cost, the loans that are never repaid, arrives "
             "years after the sale, which is why booms flatter it. <bookmark mark='d'/> A rise in rates can sink the value of "
             "even the safest bonds it owns. <bookmark mark='e'/> And because it cannot pay everyone at once, doubt becomes a "
             "run, unless deposits are insured and a central bank stands ready to lend. That is how a bank that was profitable "
             "on Wednesday can be gone by Friday.",
             base=[head("What a bank sells")], steps=list(g))

    def close(self):
        bk = draw.bank_building(2.6).move_to([-3.0, -0.2, 0])
        bs = draw.balance_sheet([("loans", 6, LOAN), ("bonds", 3, BOND), ("cash", 1, CASH)], [("deposits", 9, DEP), ("equity", 1, EQUITY)],
                                w=3.6, h=2.6).move_to([3.0, -0.2, 0])
        nxt = tx("Next: Part 44, Investment Banks and Markets", 26, STOCK, bold=True).move_to([0, -2.6, 0])
        with self.voiceover("A building and a balance sheet: trust on one side, arithmetic on the other. Next time, the other "
                            "half of finance: investment banks and the markets, where companies raise money and the world trades it."):
            self.play(LaggedStart(FadeIn(bk), FadeIn(bs), lag_ratio=0.3), run_time=2.0)
            self.play(FadeIn(nxt))
        self.clear_scene()
