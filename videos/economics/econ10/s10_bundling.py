from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B

from videos.economics.econ10.common import *  # noqa: F403

TOUR = "#7BD88F"


class Bundling(VoiceoverScene):
    def construct(self):
        card(self, 8, r"Bundling", r"Why sell two things together that people could buy apart?", "Chapter eight. "
             r"Bundling.", lit={1976: r"Adams and Yellen"})
        self.idea()
        self.cloud()

    def idea(self):
        tag = published_tag(r"Stigler, Supreme Court Review (1963); Adams and Yellen, QJE 90(3) (1976)", corner=DR,
                            font_size=16)
        with self.voiceover(
            "A different trick: sell two things together. <bookmark mark='a'/> Bo also runs a reef tour on the far "
            "island. <bookmark mark='b'/> Ana would pay eight dollars for the crossing and two for the tour; Chidi "
            "would pay two for the crossing and eight for the tour. <bookmark mark='c'/> Sold separately, the best Bo "
            "can do is sixteen dollars, by charging eight for each and selling one of each. "
            "<bookmark mark='d'/> Sold together for ten dollars, both buy, and he takes twenty. "
            "<bookmark mark='e'/> The bundle evens out what people will pay: their values for the pair are more alike "
            "than their values for each part. It works when tastes are negatively correlated. "
            "<bookmark mark='f'/> George Stigler used the idea in 1963 to explain why film studios rented films to "
            "cinemas in blocks."
        ) as vo:
            B.storyboard(self, vo, "abcdef", [
                B.Panel(B.row(D.parcel(2.2), label("+", font_size=130), D.parcel(2.2), buff=0.8), r"a different trick: sell two together", E.ACCENT),
                B.Panel(B.row(B.named(D.sailboat(1.9), r"the crossing", BO, 44), B.named(B.pic("fish", 1.5), r"the reef tour", CS, 44), buff=2.2), r"Bo sells both", BO),
                B.Panel(B.row(*[B.named(B.row(B.named(label(rf"\${a}", font_size=84, color=BO), r"crossing", BO, 34), B.named(label(rf"\${z}", font_size=84, color=CS), r"tour", CS, 34), buff=0.6), who, GREY_A, 46) for who, a, z in ((r"Ana", 8, 2), (r"Chidi", 2, 8))], buff=2.4), r"what each would pay", GREY_A),
                B.Panel(B.row(D.price_tag("$8", 2.0), D.price_tag("$8", 2.0), B.arrow(), label(r"\$16", font_size=150, color=PROFIT), buff=0.7), r"apart: one of each sold", PROFIT),
                B.Panel(B.row(D.price_tag("$10", 2.6), B.people(2, GREY_B, 1.8), B.arrow(), label(r"\$20", font_size=150, color=PROFIT), buff=0.7), r"together: both buy", PROFIT),
                B.Panel(B.row(B.stack([(r"crossing", 8, BO), (r"tour", 2, CS)], height=2.8, width=1.2, size=36), B.stack([(r"crossing", 2, BO), (r"tour", 8, CS)], height=2.8, width=1.2, size=36), buff=1.2), r"the parts differ; the bundle doesn't", E.ACCENT),
                B.Panel(B.row(*[D.film_roll(1.4) for _ in range(4)], buff=0.5), r"Stigler, 1963: why films were rented in blocks", GREY_A),
            ], tag=tag)
        self.clear_scene()

    def cloud(self):
        b = load("bundle")
        v1 = np.array(b["v1"])
        left = plane([0, 12], [0, 12], center=LEFT * 4.0 + UP * 0.2, x_length=4.0, y_length=4.0,
                     xticks=[0, 5, 10], yticks=[0, 5, 10], xlabel=r"value of the crossing", ylabel=r"of the tour",
                     font_size=15)
        right = plane([0, 12], [0, 12], center=RIGHT * 0.9 + UP * 0.2, x_length=4.0, y_length=4.0,
                      xticks=[0, 5, 10], yticks=[0, 5, 10], xlabel=r"value of the crossing", ylabel=r"of the tour",
                      font_size=15)
        dn = VGroup(*[Dot(left.ax.c2p(x, y), radius=0.025, color=TOUR) for x, y in zip(v1, b["neg"])])
        dp = VGroup(*[Dot(right.ax.c2p(x, y), radius=0.025, color=STUD) for x, y in zip(v1, b["pos"])])
        n, p = b["negative"], b["positive"]
        tl = label(rf"negatively correlated ({n['corr']:.2f})", font_size=19, color=TOUR).next_to(left, UP, buff=0.15)
        tr = label(rf"positively correlated ({p['corr']:.2f})", font_size=19, color=STUD).next_to(right, UP, buff=0.15)
        side = VGroup(
            label(rf"separate: \ \${n['separate']['profit']:.0f}", font_size=21, color=GREY_A),
            label(rf"bundle: \ \${n['bundle']['profit']:.0f}", font_size=22, color=PROFIT),
            label(rf"separate: \ \${p['separate']['profit']:.0f}", font_size=21, color=GREY_A),
            label(rf"bundle: \ \${p['bundle']['profit']:.0f}", font_size=22, color=GREY_A),
        )
        VGroup(side[0], side[1]).arrange(DOWN, aligned_edge=LEFT, buff=0.12).next_to(left, DOWN, buff=0.35)
        VGroup(side[2], side[3]).arrange(DOWN, aligned_edge=LEFT, buff=0.12).next_to(right, DOWN, buff=0.35)
        notes = VGroup(
            label(r"400 visitors, \ Agora's best prices", font_size=21),
            flush(r"mixed bundling \\ (each alone, or both): \\ at least as good as either", font_size=20,
                  color=GREY_A),
            flush(r"Adams and Yellen (1976): \\ bundling sorts buyers too", font_size=20, color=E.ACCENT),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.3).to_edge(RIGHT, buff=0.35)
        tag = agora_tag(corner=DR, font_size=15)
        with self.voiceover(
            "Agora checks it on four hundred visitors. <bookmark mark='a'/> On the left, values for the crossing and "
            "the tour are negatively correlated: people who want one want the other less. The best separate prices "
            "earn about two thousand and forty dollars; the best bundle, three thousand two hundred and forty-five, "
            "more than half as much again. <bookmark mark='b'/> On the right, the values are positively correlated, "
            "and the bundle earns slightly less than separate prices. <bookmark mark='c'/> Offering both, each good "
            "alone or the pair at a discount, is never worse than either. William Adams and Janet Yellen showed in "
            "1976 that bundling is another way of sorting buyers: it works through the shape of the whole "
            "distribution of tastes."
        ) as vo:
            self.play(FadeIn(left), FadeIn(tag), FadeIn(notes[0]))
            vo.wait_until("a")
            self.play(FadeIn(dn), FadeIn(tl), FadeIn(side[0]), FadeIn(side[1]))
            vo.wait_until("b")
            self.play(FadeIn(right), FadeIn(dp), FadeIn(tr), FadeIn(side[2]), FadeIn(side[3]))
            vo.wait_until("c")
            self.play(FadeIn(notes[1]), FadeIn(notes[2]))
        self.clear_scene()
