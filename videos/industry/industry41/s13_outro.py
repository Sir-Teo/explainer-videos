from __future__ import annotations

from videos.industry.industry41.common import *  # noqa: F403


class Outro(VoiceoverScene):
    def construct(self):
        self.recap()
        self.close()

    def recap(self):
        lines = [("a play is a share of a pot; the rule decides who gets it", SERVICE),
                 ("the service keeps a third; the owners of the rights get the rest", LABEL),
                 ("labels lend against hits and are repaid before the artist", ARTIST),
                 ("old songs are bonds, priced by interest rates", PUBL),
                 ("the money has moved to what cannot be copied: the night out", LIVE)]
        g = VGroup(*[tx(t, 19, c, bold=True) for t, c in lines]).arrange(DOWN, aligned_edge=LEFT, buff=0.4).move_to([0, 0.0, 0])
        for r_ in g:
            if r_.width > 12.8:
                r_.scale_to_fit_width(12.8)
        beat(self,
             "When a song is played, who is paid, and how much? <bookmark mark='a'/> A play is a share of a pot, and the rule "
             "for sharing it decides who gets what. <bookmark mark='b'/> The service keeps about a third; the owners of the "
             "recording and the song get the rest. <bookmark mark='c'/> The label lends against hits and is repaid before the "
             "artist sees a royalty. <bookmark mark='d'/> Old songs are bonds, priced by interest rates. <bookmark mark='e'/> "
             "And the money of music has moved to the one thing that cannot be copied: the night out.",
             base=[head("Paid by the play")], steps=list(g))

    def close(self):
        hp = draw.headphones(2.4).move_to([-3.0, -0.2, 0])
        bk = draw.book(1.2, BOOK).move_to([3.0, -0.2, 0])
        q = tx("A machine reads the book. Who is paid, and who pays for the machine?", 22, WHITE, bold=True).move_to([0, 1.9, 0])
        nxt = tx("Next: Part 42, Artificial Intelligence", 26, STOCK, bold=True).move_to([0, -2.6, 0])
        with self.voiceover("Headphones and a book: two things that cost almost nothing to copy, and a whole industry built on "
                            "deciding who is paid when they are. Now hand the book to a machine. It reads every page in a moment, "
                            "and the page is not played or sold, only learned from. Some publishers have already been paid for "
                            "that, as Wiley was. But the machine itself cost a fortune in chips and power, and someone has to earn that back. "
                            "Who, and how? Next time: artificial intelligence."):
            self.play(LaggedStart(FadeIn(hp), FadeIn(bk), lag_ratio=0.3), run_time=2.0)
            self.play(FadeIn(q, shift=UP * 0.1))
            self.play(FadeIn(nxt))
        self.clear_scene()
