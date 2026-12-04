from __future__ import annotations

from videos.industry.industry49.common import *  # noqa: F403


class Outro(VoiceoverScene):
    def construct(self):
        self.recap()
        self.close()

    def recap(self):
        lines = [("exchanges take a toll on every trade, and sell the prices back", EXCH),
                 ("clearing houses stand in the middle and hold the margin", CLEAR),
                 ("index makers license a list; rating agencies sell a grade", INDEX),
                 ("bureaus and scores sell lenders their own data back", BUREAU),
                 ("each is a standard: everyone uses it, it is costly to leave, rules name it", STOCK)]
        g = VGroup(*[tx(t, 19, c, bold=True) for t, c in lines]).arrange(DOWN, aligned_edge=LEFT, buff=0.4).move_to([0, 0.0, 0])
        for r_ in g:
            if r_.width > 12.8:
                r_.scale_to_fit_width(12.8)
        beat(self,
             "So who earns a fee every time finance moves, without lending or investing a dollar? <bookmark mark='a'/> The exchanges, "
             "which take a toll on every trade and sell the prices back. <bookmark mark='b'/> The clearing houses, which stand in the "
             "middle and hold the margin. <bookmark mark='c'/> The index makers, which license a list, and the rating agencies, which "
             "sell a grade to the borrower. <bookmark mark='d'/> The bureaus and the score makers, which sell lenders their own data "
             "back. <bookmark mark='e'/> Each owns a standard that everyone uses, that is costly to leave, and that rules name; and "
             "when the standard fails, as the ratings did in 2007, the toll is still collected.",
             base=[head("A fee every time money moves")], steps=list(g))

    def close(self):
        st = draw.rating_stamp("AAA", 1.6, color=RATE).move_to([-4.0, 0.4, 0])
        pb = draw.price_board(2.8).move_to([0, 0.4, 0])
        hb = draw.hub(6, r=1.0, color=STOCK, node=CLEAR).move_to([4.0, 0.4, 0])
        nxt = tx("Next: Act IX, People. Part 50, Hospitals and Doctors", 26, STOCK, bold=True).move_to([0, -2.6, 0])
        with self.voiceover("Every toll in this part was collected on money. The next bill is for a body: a night in a hospital "
                            "bed, an operation, a visit to the doctor. And the person in the bed is usually not the one who pays most of it. "
                            "So who sets the price of a hospital stay, and why is it so hard to find out in advance? Next time, "
                            "hospitals and doctors, and a new act, on the industries that care for people."):
            self.play(LaggedStart(FadeIn(st), FadeIn(pb), FadeIn(hb), lag_ratio=0.3), run_time=2.0)
            self.play(FadeIn(nxt))
        self.clear_scene()
