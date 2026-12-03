from __future__ import annotations

from videos.industry.industry4.common import *  # noqa: F403


class Outro(VoiceoverScene):
    def construct(self):
        lines = VGroup(
            tx("What one more costs", 40, PRICE, bold=True),
            tx("Decide on the cost of one more, not the average; sunk costs never count.", 24),
            tx("Fixed costs make a business hungry to run full, and amplify its good and bad years.", 24),
            tx("Size, scope, density and experience push each unit's cost down.", 24),
            tx("In a market, the last unit needed sets the price, and everyone below it keeps the gap.", 24),
            tx("Where fixed costs are huge and products alike, firms fight to the death, or find a way out.", 24),
        ).arrange(DOWN, buff=0.32).move_to(UP * 0.5)
        with self.voiceover(
            "What one more costs. A decision should weigh the cost of one more, not the average, and costs already "
            "sunk never count. Fixed costs make a business hungry to run full, and they amplify its good years and "
            "its bad ones. Size, scope, density and experience all push the cost of each unit down, and experience "
            "keeps pushing for as long as an industry keeps growing. In a market, the last unit needed sets the "
            "price, and everyone with lower costs keeps the gap. And where fixed costs are huge and products are "
            "alike, firms fight to the death, unless they find a way out."
        ):
            self.play(LaggedStart(*[FadeIn(x, shift=UP * 0.1) for x in lines], lag_ratio=0.6), run_time=6)
        self.clear_scene()
        nxt = VGroup(tx("Next: Part 5", 26, GREY_B), tx("The Moat", 64, WHITE, bold=True),
                     tx("Why do some industries earn high returns for decades while others never do?", 26, GREY_A,
                        italic=True)).arrange(DOWN, buff=0.3).to_edge(UP, buff=0.5)
        # the teaser: returns pulled down to the cost of capital, except behind a moat (an illustration, not data)
        ax = Axes(x_range=[0, 10, 10], y_range=[0, 30, 10], x_length=5.6, y_length=2.6, tips=False,
                  axis_config=dict(color=GREY_B, include_ticks=False)).move_to([-1.6, -1.75, 0])
        coc = DashedLine(ax.c2p(0, 9), ax.c2p(10, 9), stroke_color=GREY_B, stroke_width=2, dash_length=0.08)
        cl = tx("cost of capital", 15, GREY_B).next_to(coc, RIGHT, buff=0.1)
        most = ax.plot(lambda t: 9 + 16 * np.exp(-0.55 * t), x_range=[0, 10], color=GREY_A, stroke_width=4)
        few = ax.plot(lambda t: 24 + 1.2 * np.sin(1.3 * t), x_range=[0, 10], color=PROFIT, stroke_width=4)
        ml = tx("most industries: competitors arrive", 15, GREY_A).next_to(ax.c2p(7.0, 9.6), UP, buff=0.12)
        fl = tx("a few, for decades: why?", 16, PROFIT, bold=True).next_to(ax.c2p(4.5, 25.5), UP, buff=0.08)
        yl = tx("return on capital, over the years (an illustration)", 13, GREY_B).next_to(ax, DOWN, buff=0.15).align_to(ax, LEFT)
        keep = draw.castle(1.9, moat=0.7).move_to([4.6, -1.6, 0])
        with self.voiceover(
            "Which raises the next question. If costs fall for everyone who builds, and prices fall to the cost of "
            "one more, how does anyone earn more than the cost of their capital for long? Some industries do, for "
            "decades. Part five: the moat."
        ):
            self.play(FadeIn(nxt[0]), FadeIn(nxt[1], scale=1.1), run_time=1.5)
            self.play(FadeIn(nxt[2], shift=UP * 0.1))
            self.play(Create(ax), Create(coc), FadeIn(cl), FadeIn(yl), run_time=1.0)
            self.play(Create(most), FadeIn(ml), run_time=2.0)
            self.play(Create(few), FadeIn(fl), FadeIn(keep, shift=UP * 0.2), run_time=2.0)
        self.wait(1.0)
        self.clear_scene()
