from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B

from videos.economics.econ13.common import *  # noqa: F403


class Testing(VoiceoverScene):
    def construct(self):
        card(self, 9, r"Testing for private information", r"If you can't see what people know, \ how can you tell "
             r"whether they are using it?", "Chapter nine. Testing for private information.",
             lit={2000: r"Chiappori and Salanié"}, scale=("person", "market"), horizon=("a year",))
        self.test()
        self.simulate()
        self.advantageous()

    def test(self):
        tag = published_tag(r"Chiappori and Salani\'e, JPE 108(1) (2000)", corner=DR, font_size=16)
        with self.voiceover(
            "How would we know whether buyers really do know more? Private information leaves a trace. "
            "<bookmark mark='a'/> If the riskier people buy more cover, then those with more cover should claim more "
            "often, <bookmark mark='b'/> even among people the insurer treats alike: the same age, the same car, the "
            "same town. <bookmark mark='c'/> In 2000 Pierre-Andre Chiappori and Bernard Salanie looked for that "
            "correlation among young French drivers, licensed for less than three years. "
            "<bookmark mark='d'/> They found none: drivers with comprehensive cover had no more accidents than "
            "otherwise similar drivers with basic cover. <bookmark mark='e'/> The test has a second reading, too: a "
            "positive correlation could also come from insured drivers taking less care, which is moral hazard, the "
            "subject of Part fourteen."
        ) as vo:
            B.storyboard(self, vo, "abcde", [
                B.Panel(B.row(D.person(2.6, color=LEMON), D.magnifier(1.3), buff=0.9), r"private information leaves a trace", E.ACCENT),
                B.Panel(B.row(D.umbrella(2.6), B.arrow(), B.many(lambda j: D.invoice(1.2), 3, 3, 0.25), buff=0.9), r"more cover should go with more claims", LEMON),
                B.Panel(B.row(B.pic("clock", 1.9), D.car(2.8), D.house(2.0), buff=1.0), r"among people of one age, one car, one town", GREY_A),
                B.Panel(B.row(D.person(2.4, color=USED), D.car(3.0), label(r"$< 3$ years", font_size=80, color=USED), buff=0.8), r"2000: young drivers in France", USED),
                B.Panel(B.bars([(3, "", r"basic cover", GREY_B), (3, "", r"full cover", USED)], width=1.8, buff=2.6), r"their accidents: no difference (schematic)", GOOD),
                B.Panel(B.row(D.umbrella(2.0), B.arrow(), D.car(2.8, color=LOSS), B.pic("eye_crossed", 1.7), buff=0.7), r"or do the insured just take less care? Part 14", LOSS),
            ], tag=tag)
        self.clear_scene()

    def simulate(self):
        t = load("tests")
        res = t["results"]
        names = (("adverse", r"the risky buy more", LOSS), ("none", r"cover unrelated to risk", GREY_A),
                 ("advantageous", r"the cautious buy more", GOOD))
        ax = plane([0.4, 3.6], [0, 0.14], center=LEFT * 2.8 + DOWN * 0.3, x_length=6.2, y_length=4.6, xticks=[],
                   yticks=[0, 0.05, 0.1], ylabel=r"share of drivers who claim", font_size=16,
                   yfmt=lambda v: f"{100 * v:.0f}\\%")
        a = ax.ax
        bars = VGroup()
        for k, (key, name, col) in enumerate(names):
            r = res[key]
            x = k + 1
            for dx, v, op in ((-0.17, r["claim_rate_basic"], 0.45), (0.17, r["claim_rate_full"], 0.95)):
                bars.add(Rectangle(width=0.3, height=a.c2p(0, v)[1] - a.c2p(0, 0)[1], stroke_width=0, fill_color=col,
                                   fill_opacity=op).move_to(a.c2p(x + dx, 0), aligned_edge=DOWN))
            bars.add(label(name, font_size=15, color=col).next_to(a.c2p(x, 0), DOWN, buff=0.2))
        key = label(r"each pair: \ basic cover (faint), \ full cover (solid)", font_size=15, color=GREY_B).next_to(
            ax, UP, buff=0.05)
        side = VGroup(
            flush(rf"Agora's drivers: \ {t['n']:,} of them, \\ each with a private accident risk".replace(",", "{,}"),
                  font_size=21),
            flush(rf"if the risky buy more, \ correlation {res['adverse']['corr']:.3f}: \\ the test sees it",
                  font_size=21, color=LOSS),
            flush(rf"if cover is unrelated to risk: \\ {res['none']['corr']:.3f}, \ indistinguishable from 0",
                  font_size=21, color=GREY_A),
            flush(rf"if a hidden trait, \ caution, \ makes people \\ both safer and keener to insure: \\ "
                  rf"{res['advantageous']['corr']:.3f}, \ negative", font_size=21, color=GOOD),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.3).to_edge(RIGHT, buff=0.35)
        tag = agora_tag(corner=DR, font_size=15)
        with self.voiceover(
            "Agora can show what the test can and cannot see. <bookmark mark='a'/> Simulate twenty thousand drivers, "
            "each with a private accident risk. <bookmark mark='b'/> If the riskier ones are more likely to buy full "
            "cover, the full-cover drivers claim more often, and the correlation is positive: the test sees it. "
            "<bookmark mark='c'/> If cover has nothing to do with risk, the correlation is indistinguishable from "
            "zero. <bookmark mark='d'/> But suppose a hidden trait, caution, makes people both safer drivers and keener "
            "to insure. Then the full-cover drivers claim less often, and the correlation turns negative, though "
            "everyone is using what they know about themselves."
        ) as vo:
            self.play(FadeIn(ax), FadeIn(key), FadeIn(tag), FadeIn(side[0]))
            vo.wait_until("b")
            self.play(FadeIn(bars[0:3]), FadeIn(side[1]))
            vo.wait_until("c")
            self.play(FadeIn(bars[3:6]), FadeIn(side[2]))
            vo.wait_until("d")
            self.play(FadeIn(bars[6:9]), FadeIn(side[3]))
        self.clear_scene()

    def advantageous(self):
        tag = published_tag(r"Finkelstein and McGarry, AER 96(4) (2006)", corner=DR, font_size=16)
        with self.voiceover(
            "This is not just a simulation. <bookmark mark='a'/> In 2006 Amy Finkelstein and Kathleen McGarry studied "
            "long-term care insurance in America. <bookmark mark='b'/> People's own forecasts of how likely they were "
            "to enter a nursing home predicted both whether they bought cover and whether they later used care: clear "
            "private information. <bookmark mark='c'/> Yet the insured were no more likely to use care than the "
            "uninsured, because more cautious people both buy more insurance and need less care. "
            "<bookmark mark='d'/> Two kinds of private information, pulling in opposite directions, cancelled out in "
            "the correlation. <bookmark mark='e'/> So a correlation of zero doesn't prove that buyers know nothing the "
            "insurer doesn't."
        ) as vo:
            B.storyboard(self, vo, "abcde", [
                B.Panel(B.row(D.laptop(2.6), B.arrow(), D.hospital(3.0), buff=0.9), r"not just a simulation", E.ACCENT),
                B.Panel(B.row(label(r"2006", font_size=120, color=GREY_A), D.bed(3.0), buff=1.0), r"long-term care insurance in America", GREY_A),
                B.Panel(B.row(D.person(2.4, color=LEMON), B.bubble(r"I'll need it", LEMON, 52), D.umbrella(1.7), D.bed(1.9), buff=0.4), r"they knew, bought cover, and used it", LEMON),
                B.Panel(B.row(D.person(2.4, color=GOOD), D.umbrella(2.0), B.crossed(D.bed(2.4)), buff=0.8), r"but the cautious buy more, and need less", GOOD),
                B.Panel(B.row(B.arrow(2.4, LEMON), B.arrow(2.4, GOOD).flip(), label(r"$= 0$", font_size=130), buff=0.5), r"two secrets, pulling opposite ways", E.ACCENT),
                B.Panel(B.row(B.say_(r"$0$", GREY_A, 160), label(r"$\neq$", font_size=120, color=HOLD), B.say_(r"nobody knows", GREY_A, 80), buff=0.8), r"no correlation doesn't mean no secrets", HOLD),
            ], tag=tag)
        self.clear_scene()
