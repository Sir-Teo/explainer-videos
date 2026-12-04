from __future__ import annotations

from videos.industry.industry48.common import *  # noqa: F403


class Outro(VoiceoverScene):
    def construct(self):
        self.recap()
        self.close()

    def recap(self):
        lines = [("your bank takes most of the fee, and pays your rewards from it", ISSUER),
                 ("the shop's bank and its processor take a cut", ACQ),
                 ("the network takes a thin slice, on trillions of dollars", NET),
                 ("a rival needs shops and cardholders at once: the chicken and the egg", OUT),
                 ("the rivals that won at scale were built by states, and kept cheap", A2A)]
        g = VGroup(*[tx(t, 19, c, bold=True) for t, c in lines]).arrange(DOWN, aligned_edge=LEFT, buff=0.4).move_to([0, 0.0, 0])
        for r_ in g:
            if r_.width > 12.8:
                r_.scale_to_fit_width(12.8)
        beat(self,
             "So when you tap a card, who is paid, and why is it so hard to compete with them? <bookmark mark='a'/> Your own bank "
             "takes most of the shop's fee, the interchange, and pays your rewards out of it. <bookmark mark='b'/> The shop's bank "
             "and its processor take a cut. <bookmark mark='c'/> The network takes a thin slice, on trillions of dollars, and "
             "keeps most of it as profit. <bookmark mark='d'/> A rival needs shops and cardholders at the same time, and has "
             "neither. <bookmark mark='e'/> The rivals that have won at scale, India's UPI and Brazil's Pix, were built by the "
             "state and kept cheap for the merchant; most of the rest sit on top of the cards.",
             base=[head("A slice of every purchase")], steps=list(g))

    def close(self):
        c = draw.pay_card(2.0, color=CARD, brand="CARD").move_to([-4.0, 0.3, 0])
        t = draw.terminal(1.8, screen=IN).move_to([0, 0.3, 0])
        q = draw.qr(1.5, seed=11).move_to([4.0, 0.3, 0])
        nxt = tx("Next: Part 49, The Toll Collectors", 26, STOCK, bold=True).move_to([0, -2.6, 0])
        with self.voiceover("A card, a terminal and a printed square of dots carry the shopping. Money that is saved and invested "
                            "passes its own toll booths. A company that wants to borrow pays an agency to give its bonds a letter "
                            "grade; a fund that copies a list of shares pays the company that keeps the list. Why does a borrower "
                            "pay for its own grade, and why does nobody undercut the few firms that hand them out? Next time, the "
                            "toll collectors."):
            self.play(LaggedStart(FadeIn(c), FadeIn(t), FadeIn(q), lag_ratio=0.3), run_time=2.0)
            self.play(FadeIn(nxt))
        self.clear_scene()
