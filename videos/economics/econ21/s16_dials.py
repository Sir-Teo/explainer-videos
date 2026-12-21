from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B

from videos.economics.econ7.s15_dials import dial_rows, status_head
from videos.economics.econ21.common import *  # noqa: F403


class Dials(VoiceoverScene):
    def construct(self):
        card(self, 14, r"The Dials: \ the return to research, \ and misallocation", r"What is a dollar of research "
             r"worth to society, \ and how much does misallocation cost?",
             "Chapter fourteen. The Dials: the return to research, and misallocation.", scale=("firm", "nation"),
             lit={1998: r"Jones and Williams", 2013: r"Bloom et al.", 2019: r"Lucking et al."})
        self.rd()
        self.gap()

    def rd(self):
        dial = dials.DIALS["social_return_rd"]
        head = status_head(dial, r"the social return to R\&D \ (new)")
        frame, rows = dial_rows(dial, 0, 70, [0, 10, 20, 30, 40, 50, 60, 70], r"percent a year", top=1.6, step=0.95,
                                fmt="{:.0f}")
        meaning = wrapped_label(tex_safe(dial.meaning), 12.6, 17, GREY_A).to_edge(DOWN, buff=0.5)
        tag = published_tag(r"Jones and Williams (1998); \ Bloom, Schankerman and Van Reenen (2013); \ Lucking, Bloom "
                            r"and Van Reenen (2019)", corner=DR, font_size=12)
        jw, bsv, lbv = dial.estimates
        with self.voiceover(
            "This part opens a dial: the social rate of return to research and development, what a dollar of R and "
            "D returns to society each year, counting what it does for other firms. <bookmark mark='a'/> Charles "
            "Jones and John Williams showed that the usual regression estimates are a lower bound, and took thirty "
            "percent as a conservative value: at that return, the optimal amount of research is two to four times "
            "what America does. <bookmark mark='b'/> Nicholas Bloom, Mark Schankerman and John Van Reenen separated "
            "the spillovers that help other firms from the business stealing that hurts rivals, using American "
            f"firms from 1981 to 2001: a social return of about {bsv.value:.0f} percent, against a private return of "
            "21. <bookmark mark='c'/> Redone on three decades of data by Brian Lucking and the same authors: "
            f"{lbv.value:.0f} percent, against a private return of 14. <bookmark mark='d'/> The status: settled "
            "within a range. The social return is large and several times the private one. The market does too "
            "little research, which is the case for subsidizing it."
        ) as vo:
            self.play(FadeIn(head), FadeIn(frame), FadeIn(tag))
            for mk, r in zip("abc", rows):
                vo.wait_until(mk)
                self.play(FadeIn(r))
            vo.wait_until("d")
            self.play(FadeIn(meaning), Indicate(head[1], color=WHITE))
        del jw
        self.clear_scene()

    def gap(self):
        with self.voiceover(
            "Put the two dials side by side. <bookmark mark='a'/> On research, the evidence says the market does "
            "too little, perhaps by a factor of two to four. <bookmark mark='b'/> On misallocation, the gains from "
            "moving resources to better firms could be tens of percent of manufacturing output in poor countries, "
            "though measurement error inflates them. <bookmark mark='c'/> The residual, in other words, is not one "
            "thing. It is ideas found, ideas adopted and ideas used well, and each has its own policy."
        ) as vo:
            B.storyboard(self, vo, "abc", [
                B.Panel(B.row(B.pic("gauge_face", 2.6), B.pic("gauge_face", 2.6), buff=1.6), r"the two dials, side by side", E.ACCENT),
                B.Panel(B.bars([(1, r"1", r"research we do", GREY_B), (3, r"2 to 4", r"research worth doing", IDEA)], width=1.8, buff=2.8), r"the market does too little, perhaps this much", IDEA),
                B.Panel(B.row(B.many(lambda j: D.factory(1.5), 4, 2, 0.25), B.arrow(), D.factory(3.0), buff=0.9), r"better firms could add tens of percent", HOLD),
                B.Panel(B.row(*[B.named(m, t, IDEA, 42) for m, t in ((B.pic("light_bulb", 2.0), r"found"), (D.parcel(1.7), r"adopted"), (D.gear(0.95), r"used well"))], buff=1.7), r"the residual is three things", E.ACCENT),
            ])
        self.clear_scene()
