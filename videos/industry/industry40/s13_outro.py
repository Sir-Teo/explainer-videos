from __future__ import annotations

from videos.industry.industry40.common import *  # noqa: F403


class Outro(VoiceoverScene):
    def construct(self):
        self.recap()
        self.close()

    def recap(self):
        lines = [("consoles are sold near cost; the games and the fee pay", SW),
                 ("players and developers follow each other, so platforms tip", PLAYER),
                 ("the store takes 30% of a copy that costs nothing to deliver", STORE),
                 ("games now earn most after they are sold, from the players who stay", LIVE),
                 ("a few hits and a few heavy spenders carry the whole business", STOCK)]
        g = VGroup(*[tx(t, 19, c, bold=True) for t, c in lines]).arrange(DOWN, aligned_edge=LEFT, buff=0.4).move_to([0, 0.0, 0])
        for r_ in g:
            if r_.width > 12.8:
                r_.scale_to_fit_width(12.8)
        beat(self,
             "How did games become one of the biggest businesses in entertainment, and who takes the thirty per cent? "
             "<bookmark mark='a'/> The console makers sell their boxes near cost and earn on every game, <bookmark mark='b'/> "
             "because players and developers follow each other and the market tips. <bookmark mark='c'/> The owners of the "
             "stores, on consoles and phones, take thirty per cent of copies that cost nothing to deliver. "
             "<bookmark mark='d'/> The publishers have turned games into services that earn for years. <bookmark mark='e'/> "
             "And a few hits, and a few heavy spenders inside them, carry the whole business.",
             base=[head("Paid for by the players who stay")], steps=list(g))

    def close(self):
        pad = draw.controller(2.4).move_to([-2.8, 0.4, 0])
        ph = draw.phone(2.0).move_to([2.8, 0.4, 0])
        hp = draw.headphones(2.0).move_to([0, 1.55, 0])
        q = tx("A song plays for three minutes. Who is paid, and how much?", 22, WHITE, bold=True).move_to([0, 3.15, 0])
        who = [(draw.microphone(1.4), "the singer", "#FF8FB1"), (draw.note_glyph(1.0, color="#F6C453"), "the songwriter", "#F6C453"),
               (draw.vinyl(0.62), "the record company", "#7EC8F5")]
        cols = VGroup()
        arrows = VGroup()
        for k, (icon, name, col) in enumerate(who):
            x = (k - 1) * 4.0
            icon.move_to([x, -0.75, 0])
            lab = tx(name, 18, col, bold=True).next_to(icon, DOWN, buff=0.2)
            share = tx("a share?", 15, GREY_A).next_to(lab, DOWN, buff=0.08)
            cols.add(VGroup(icon, lab, share))
            arrows.add(Arrow(hp.get_bottom() + RIGHT * (k - 1) * 0.5, icon.get_top() + UP * 0.1, buff=0.1, color=col,
                             stroke_width=3, max_tip_length_to_length_ratio=0.12))
        nxt = tx("Next: Part 41, Music, Books and Creators", 26, STOCK, bold=True).move_to([0, -2.75, 0])
        with self.voiceover("Put the controller down and keep the phone. <bookmark mark='a'/> Plug in a pair of headphones, and a "
                            "song plays for three minutes. The listener pays the same monthly fee whether they hear one song or a "
                            "thousand. <bookmark mark='b'/> Somewhere, a singer, a songwriter and a record company are each waiting "
                            "for a share of that play. <bookmark mark='c'/> How is a fraction of a cent divided, and who decides? "
                            "Next time: music, books and creators.") as tracker:
            self.play(LaggedStart(FadeIn(pad), FadeIn(ph), lag_ratio=0.3), run_time=2.0)
            tracker.wait_until("a")
            self.play(FadeOut(pad), ReplacementTransform(ph, hp), run_time=1.2)
            tracker.wait_until("b")
            self.play(LaggedStart(*[AnimationGroup(GrowArrow(a), FadeIn(c, shift=DOWN * 0.15)) for a, c in zip(arrows, cols)],
                                  lag_ratio=0.35), run_time=2.4)
            tracker.wait_until("c")
            self.play(FadeIn(q, shift=UP * 0.1))
            self.play(FadeIn(nxt))
        self.clear_scene()
