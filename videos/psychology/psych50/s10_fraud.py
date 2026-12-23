from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B

from videos.psychology.psych50.common import *  # noqa: F403


class Fraud(VoiceoverScene):
    def construct(self):
        self.card()
        self.miles()
        self.method()

    def card(self):
        card = chapter_card(9, r"Fabrication, \ detected", r"What gives invented data away?", lit=(), part=PART,
                            scale=("society",), marr=("how",))
        with self.voiceover("Chapter nine. Fabrication, detected."):
            self.play(FadeIn(card, shift=UP * 0.2))
        self.clear_scene()

    def miles(self):
        d = load("mileage")
        head = heading(r"Miles that no one drives")
        edges = np.asarray(d["edges"])
        mid = (edges[:-1] + edges[1:]) / 2
        A = axes([0, 60000], [0, 950], x_length=5.6, y_length=3.0, xticks=[0, 25000, 50000], yticks=[0, 400, 800],
                 xfmt=lambda v: f"{v / 1000:.0f}k", yfmt=lambda v: f"{v:.0f}", xlabel=r"miles driven between two "
                 r"readings", ylabel=r"customers", center=[-3.3, 0.3, 0], font_size=12)
        br = bars(A.ax, mid, d["real"], SYMP, width=2200, opacity=0.7)
        bf = bars(A.ax, mid, d["fake"], AUTH, width=2200, opacity=0.7)
        key = VGroup(label(r"how real driving looks", font_size=13, color=SYMP),
                     label(r"numbers drawn evenly from 0 to 50,000", font_size=13, color=AUTH)).arrange(RIGHT, buff=0.4)
        key.next_to(A, UP, buff=0.25)
        rows = rows_of([
            (r"a 2012 field study reported that signing an honesty pledge at the top of an insurance form made "
             r"customers report their mileage more honestly", WHITE),
            (r"in 2021 independent analysts looked at the posted data: \ the miles driven were spread evenly from 0 to "
             r"50,000, \ with none above", AUTH),
            (r"real driving piles up at moderate distances and thins out slowly (blue); \ evenly spread numbers with a "
             r"hard edge (red) are what a random-number generator makes", MODEL),
            (r"the paper was retracted; \ a later large study found no effect of signing first", YOU),
        ], 6.0, 18, 0.34).move_to([3.4, -0.1, 0])
        tag = psyche_tag(r"simulated distributions, \ for illustration")
        with self.voiceover(
            "Sometimes the numbers are invented. <bookmark mark='a'/> A 2012 field study reported that signing an "
            "honesty pledge at the top of an insurance form, rather than the bottom, made customers report their "
            "mileage more honestly. <bookmark mark='b'/> In 2021 independent analysts looked at the posted data. The "
            "miles driven were spread evenly from zero to fifty thousand, with none above. <bookmark mark='c'/> Real "
            "driving piles up at moderate distances and thins out slowly, like the blue bars. Evenly spread numbers "
            "with a hard edge, like the red ones, are what a random-number generator makes. <bookmark mark='d'/> The "
            "paper was retracted, and a later large study found no effect of signing first."
        ) as vo:
            self.play(FadeIn(head), FadeIn(tag), FadeIn(A), FadeIn(key))
            vo.wait_until("a")
            self.play(FadeIn(rows[0]), FadeIn(br))
            vo.wait_until("b")
            self.play(FadeIn(rows[1]), FadeIn(bf))
            for m, r in zip("cd", rows[2:]):
                vo.wait_until(m)
                self.play(FadeIn(r, shift=RIGHT * 0.15))
        self.clear_scene()

    def method(self):
        with self.voiceover(
            "What gives fabrication away? <bookmark mark='a'/> Distributions: too flat, too smooth, or with a hard "
            "edge where real data trail off. <bookmark mark='b'/> Digits: last digits that aren't evenly spread, or "
            "rounded values where measurements are exact. <bookmark mark='c'/> Results that are too good: effects too "
            "consistent across studies, or variances too similar for the sample sizes. <bookmark mark='d'/> And the "
            "file itself: spreadsheet history, fonts and sort orders that show rows added by hand. Every one of these "
            "needs the data. Open data is what makes fraud findable. Part 36's canvassing study was caught the same "
            "way."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.pair(D.magnifier(), B.pic("mask"), h=2.6, w=3.6, buff=0.7), r"what gives a fake away?"),
                B.Panel(B.pair(B.pic("hist"), B.say_(r"$\neq$", "#FF7A7A"), B.pic("bell"), h=2.2, w=3.0, buff=0.6), r"too smooth, or cut off too sharply"),
                B.Panel(B.pair(B.say_(r"3714", "#5AC8FA"), B.pic("dice"), h=2.6, w=3.6, buff=0.7), r"last digits that aren't random"),
                B.Panel(B.pair(B.pic("target"), B.pic("target"), B.pic("target"), h=2.2, w=3.0, buff=0.6), r"results too good, again and again"),
                B.Panel(B.pair(D.spreadsheet(w=2.6), D.magnifier(), h=2.6, w=3.6, buff=0.7), r"and the file's own history"),
            ])
        self.clear_scene()
