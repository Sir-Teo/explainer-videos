from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B

from videos.economics.econ7.s15_dials import dial_rows, status_head
from videos.economics.econ17.common import *  # noqa: F403


class Dials(VoiceoverScene):
    def construct(self):
        card(self, 13, r"The Dials: \ what a sought-after school adds", r"Do the schools everyone wants raise their "
             r"pupils' scores?", "Chapter thirteen. The Dials: what a sought-after school adds.",
             scale=("person", "city"), lit={2014: r"the elite illusion", 2017: r"Denver's match"})
        self.houses()
        self.dial()

    def houses(self):
        nw = load("schools")["newton_waltham"]
        tag = published_tag(r"Abdulkadiroğlu, Angrist and Pathak, Econometrica 82(1) (2014), introduction (2008 "
                            r"dollars)", corner=DR, font_size=16)
        with self.voiceover(
            "Parents pay a great deal for schools. <bookmark mark='a'/> Across a single street outside Boston, a "
            "three-bedroom house in Newton sold, on average, for about four hundred and twelve thousand dollars, "
            "<bookmark mark='b'/> and a similar one in Waltham for about three hundred and sixteen thousand. "
            "<bookmark mark='c'/> Ninety-two percent of Newton's high-school pupils are proficient in math, and "
            "seventy-eight percent of Waltham's. <bookmark mark='d'/> But is a school whose pupils score higher a "
            "better school, or just a school with stronger pupils? This part opens a dial for that."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.row(D.house(2.6), D.price_tag("$", 2.2), D.schoolhouse(2.8), buff=0.9), r"parents pay for schools", E.ACCENT),
                B.Panel(B.row(D.house(3.0, color=HELD), label(rf"\${nw['newton']:,}".replace(",", "{,}"), font_size=100, color=HELD), buff=1.0), r"in Newton, on average", HELD),
                B.Panel(B.bars([(nw["newton"], rf"\${nw['newton'] / 1000:.0f}k", r"Newton", HELD), (nw["waltham"], rf"\${nw['waltham'] / 1000:.0f}k", r"Waltham", GREY_B)], width=1.8, buff=2.4), r"across one street", GREY_A),
                B.Panel(B.row(B.donut(nw["proficient_newton"], HELD), B.donut(nw["proficient_waltham"], GREY_B), buff=2.4), r"pupils proficient in math: Newton, Waltham", SCHOOL),
                B.Panel(B.row(D.schoolhouse(2.8), label("?", font_size=140, color=E.ACCENT), B.people(4, SCHOOL, 1.7), buff=1.0), r"a better school, or stronger pupils?", E.ACCENT),
            ], tag=tag)
        self.clear_scene()

    def dial(self):
        dial = dials.DIALS["school_effects"]
        lo, hi, x0, x1 = -0.15, 0.55, -0.2, 6.3
        head = status_head(dial, r"what a sought-after school adds \ (new)")
        frame, rows = dial_rows(dial, lo, hi, [-0.1, 0, 0.1, 0.2, 0.3, 0.4, 0.5],
                                r"effect on test scores, \ in standard deviations", top=1.9, step=0.75, fmt="{:+.3f}")

        def X(v):
            return x0 + (x1 - x0) * (v - lo) / (hi - lo)

        zero = VGroup(DashedLine([X(0), 2.35, 0], [X(0), -1.0, 0], color=GREY_C, stroke_width=2),
                      label(r"no effect", font_size=15, color=GREY_B).move_to([X(0), 2.55, 0]))
        meaning = wrapped_label(tex_safe(dial.meaning), 12.6, 18, GREY_A).to_edge(DOWN, buff=0.25)
        tag = published_tag(r"NBER WP 17264 (2011), Table 4; \ IZA DP 10429 (2016), Table 6", corner=UR, font_size=12)
        with self.voiceover(
            "Here is the dial. <bookmark mark='a'/> Boston's three exam schools admit by a test score, with a sharp "
            "cutoff. Abdulkadiroğlu, Angrist and Pathak compared applicants just above and just below it. Pupils "
            "who just got in move to schools whose pupils score far higher, yet their own math scores changed by "
            "about nothing, <bookmark mark='b'/> and their English scores by about nothing too. They called it the "
            "elite illusion. <bookmark mark='c'/> Denver's charter schools, evaluated through the match, raised "
            "math scores by about four tenths of a standard deviation, <bookmark mark='d'/> and reading by about "
            "one sixth. <bookmark mark='e'/> So the status is: depends on the setting. Which schools are sought "
            "after tells you little about which ones teach more. The dial returns in part forty-nine."
        ) as vo:
            self.play(FadeIn(head), FadeIn(frame), FadeIn(tag), FadeIn(zero))
            for mk, r in zip("abcd", rows):
                vo.wait_until(mk)
                self.play(FadeIn(r))
            vo.wait_until("e")
            self.play(FadeIn(meaning), Indicate(head[1], color=WHITE))
        self.clear_scene()
