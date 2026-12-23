from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B

from videos.psychology.psych38.common import *  # noqa: F403


class Measure(VoiceoverScene):
    def construct(self):
        self.card()
        self.translation()
        self.reference()

    def card(self):
        card = chapter_card(5, r"Measuring across cultures", r"Can the same question mean different things?",
                            lit={2002: r"Heine et al."}, part=PART, scale=("person", "culture"), marr=("what",))
        with self.voiceover("Chapter five. Measuring across cultures."):
            self.play(FadeIn(card, shift=UP * 0.2))
        self.clear_scene()

    def translation(self):
        with self.voiceover(
            "Comparing cultures means asking the same question in different places, and that can fail in four "
            "ways. <bookmark mark='a'/> Translation: a word carries different shades. The standard check is to "
            "translate, translate back, and confirm the item means the same. <bookmark mark='b'/> Invariance: the "
            "items have to relate to the trait in the same way in each group, or a difference in scores isn't a "
            "difference in the trait. Part 44 shows how to test it. <bookmark mark='c'/> Reference groups: people "
            "rate themselves against the people around them, and those people differ. <bookmark mark='d'/> And "
            "convenience: students in one city aren't their country, and an online sample isn't its population."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.pair(B.pic("clipboard"), B.pic("world"), h=2.6, w=3.6, buff=0.7), r"the same question, in different places"),
                B.Panel(B.pair(B.pic("speech"), B.pic("repeat"), B.pic("speech"), h=2.2, w=3.0, buff=0.6), r"one: a word changes on the way"),
                B.Panel(B.pair(B.pic("ruler"), B.say_(r"$\neq$", "#4CD98A"), B.pic("ruler"), h=2.2, w=3.0, buff=0.6), r"two: the items measure something else"),
                B.Panel(B.pair(D.person(2.2), B.people(8, "#B79CFF", cols=4), h=2.6, w=3.6, buff=0.7), r"three: “tall” compared with whom?"),
                B.Panel(B.pair(D.mortarboard(2.6), B.say_(r"$\neq$", "#FF9F43"), B.pic("world"), h=2.2, w=3.0, buff=0.6), r"four: students aren't a country"),
            ])
        self.clear_scene()

    def reference(self):
        d = load("refgroup")
        head = heading(r"The reference-group effect")
        A = axes([0.4, 7.6], [0, 0.5], x_length=4.6, y_length=2.1, xticks=[1, 2, 3, 4, 5, 6, 7], yticks=None,
                 xfmt=lambda v: f"{v:.0f}", xlabel=r"``I am hard-working'', \ 1 to 7", center=[-3.6, 1.1, 0],
                 font_size=14)
        xs = np.arange(1, 8)
        ra = bars(A.ax, xs - 0.18, d["report_a"], WEST, width=0.34)
        rb = bars(A.ax, xs + 0.18, d["report_b"], WORLD, width=0.34)
        B = axes([-4, 5], [0, 0.07], x_length=4.6, y_length=1.6, xticks=None, yticks=None,
                 xlabel=r"behaviour: \ hours of work observed", center=[-3.6, -2.0, 0], font_size=14)
        mids = (np.linspace(-4, 5, 37)[:-1] + np.linspace(-4, 5, 37)[1:]) / 2
        ba = bars(B.ax, mids, d["beh_a"], WEST, width=0.22, opacity=0.6)
        bb = bars(B.ax, mids, d["beh_b"], WORLD, width=0.22, opacity=0.6)
        key = legend([(WEST, r"culture A"), (WORLD, r"culture B")], font_size=14).move_to([-1.6, 2.3, 0])
        rows = rows_of([
            (r"Psyche: \ two cultures, \ B higher than A on a trait by 0.8 standard deviations", WHITE),
            (rf"asked to rate themselves, \ each person compares with the people around them: \ the means are "
             rf"{d['mean_report'][0]:.2f} and {d['mean_report'][1]:.2f}, \ a gap of {abs(d['gap_report']):.2f} SD",
             WORLD),
            (rf"a behavioural measure, \ noisier but absolute, \ shows the gap: \ {d['gap_behaviour']:.2f} SD", GOOD),
            (r"Heine, \ Lehman, \ Peng and Greenholtz, \ 2002: \ experts agreed East Asians were more collectivist, \ "
             r"yet self-reports did not show it; \ changing the reference group brought the difference back", YOU),
        ], 6.0, 19, 0.34).move_to([3.4, -0.2, 0])
        tag = psyche_tag(r"\texttt{culture.reference\_group}; \ Heine et al.\ (2002)")
        with self.voiceover(
            "The reference-group effect can hide a real difference completely. <bookmark mark='a'/> In Psyche, two "
            "cultures differ on a trait, say hard work, by eight tenths of a standard deviation. "
            "<bookmark mark='b'/> Asked to rate themselves from one to seven, each person compares themselves with "
            "the people around them. In a hard-working culture, average looks hard-working. So the two means come "
            f"out the same: {d['mean_report'][0]:.1f} and {d['mean_report'][1]:.1f}. <bookmark mark='c'/> A "
            "behavioural measure, noisier but absolute, shows the gap. <bookmark mark='d'/> In 2002 Steven Heine and "
            "colleagues showed the effect in people. Experts agreed that East Asians were more collectivist than "
            "North Americans, yet self-reports didn't show it. When the reference group was changed, the difference "
            "came back."
        ) as vo:
            self.play(FadeIn(head), FadeIn(tag), FadeIn(A), FadeIn(key))
            vo.wait_until("a")
            self.play(FadeIn(rows[0]))
            vo.wait_until("b")
            self.play(FadeIn(rows[1]), *[GrowFromEdge(x, DOWN) for x in ra], *[GrowFromEdge(x, DOWN) for x in rb])
            vo.wait_until("c")
            self.play(FadeIn(rows[2]), FadeIn(B), *[GrowFromEdge(x, DOWN) for x in ba],
                      *[GrowFromEdge(x, DOWN) for x in bb])
            vo.wait_until("d")
            self.play(FadeIn(rows[3]))
        self.clear_scene()
