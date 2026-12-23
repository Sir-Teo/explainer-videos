from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B

from videos.economics.econ20.common import *  # noqa: F403

HOURS = 0.004          # an assumed growth of hours worked, a year (not a forecast)


class Practice(VoiceoverScene):
    def construct(self):
        card(self, 14, r"In practice: \ potential output and the long-term budget", r"How do forecasters use the "
             r"Solow model, \ and what does it say about public debt?",
             "Chapter fourteen. In practice: potential output and the long-term budget.",
             lit={1989: r"Abel, Mankiw, Summers, Zeckhauser", 2001: r"CBO's method", 2019: r"Blanchard"},
             scale=("nation",), horizon=("a decade", "decades"))
        self.potential()
        self.debt()
        self.jobs()

    def potential(self):
        a = load("accounting")
        us = a["countries"]["USA"]
        alpha = us["alpha"]
        recent = a["us_periods"]["2005-2019"]["tfp"]
        long_ = us["tfp"]
        g1 = HOURS + recent / (1 - alpha)
        g2 = HOURS + long_ / (1 - alpha)
        tag = published_tag(r"CBO, \emph{CBO's Method for Estimating Potential Output: An Update} (2001)",
                            corner=DR, font_size=16)
        with self.voiceover(
            "This part's model is at work every year in budget offices. <bookmark mark='a'/> The Congressional "
            "Budget Office describes its estimate of potential output, the economy's output at full employment, "
            "as built on a Solow growth model. <bookmark mark='b'/> Output's growth is the share-weighted growth of "
            "capital and labour, plus the residual. <bookmark mark='c'/> On a balanced path capital grows as fast as "
            "output, so the residual counts more than once: output grows at the rate of hours plus the residual "
            "divided by one minus alpha. <bookmark mark='d'/> Suppose hours grow by "
            f"{100 * HOURS:.1f} percent a year, an assumption for the arithmetic. <bookmark mark='e'/> If the "
            f"residual grows as it did from 2005 to 2019, potential growth is about {100 * g1:.1f} percent a year. "
            f"<bookmark mark='f'/> If it grows as it did on average since 1950, about {100 * g2:.1f}. Half a point "
            "of the residual, and the whole budget outlook, ride on a number the model does not explain."
        ) as vo:
            B.storyboard(self, vo, "abcdef", [
                B.Panel(B.pair(D.capitol(2.4), D.calculator(1.8), h=2.6, w=3.6, buff=0.7), r"the model at work, in Washington"),
                B.Panel(B.pair(D.gear(), B.say_(r"$+$", "#FF7A7A"), B.people(5, "#FF7A7A"), B.say_(r"$+$", "#FF7A7A"), B.pic("light_bulb"), h=1.9, w=2.4), r"capital, labour, and the rest"),
                B.Panel(B.pair(B.pic("light_bulb"), B.pic("repeat"), D.gear(), h=2.2, w=3.0, buff=0.6), r"the rest counts more than once"),
                B.Panel(B.row(B.pic("clock"), B.named(B.pair(B.say_(rf"{100 * HOURS:.1f}\%", "#B79CFF")), r"hours", size=40), buff=0.9), r"suppose hours grow like this"),
                B.Panel(B.row(B.named(B.pair(B.say_(rf"{100 * g1:.1f}\%", "#FF9F43")), r"growth", size=40), B.pic("light_bulb"), buff=0.9), r"with recent progress"),
                B.Panel(B.row(B.named(B.pair(B.say_(rf"{100 * g2:.1f}\%", "#48D6C8")), r"growth", size=40), B.pic("light_bulb"), buff=0.9), r"with the long-run average"),
            ], tag=tag)
        self.clear_scene()

    def debt(self):
        tag = published_tag(r"Blanchard, AER 109(4) (2019); \ Abel, Mankiw, Summers and Zeckhauser, REStud 56(1) "
                            r"(1989)", corner=DR, font_size=16)
        with self.voiceover(
            "The second use is the long-term budget. <bookmark mark='a'/> Debt as a share of output evolves with the "
            "interest rate, r, and the growth rate, g. <bookmark mark='b'/> Each year the ratio is multiplied by one "
            "plus r over one plus g, and the primary deficit is added. <bookmark mark='c'/> If the interest rate "
            "exceeds growth, debt grows of itself unless the government runs surpluses. <bookmark mark='d'/> If "
            "growth exceeds the interest rate, as it did for most of the 2010s, a debt ratio can fall without any "
            "surplus, a point Olivier Blanchard made in his presidential address of 2019. <bookmark mark='e'/> The "
            "growth models say which is normal. In Ramsey's economy the interest rate is impatience plus theta "
            "times growth, above growth; an economy with r below g for ever would be saving beyond the golden rule. "
            "<bookmark mark='f'/> Andrew Abel, Gregory Mankiw, Lawrence Summers and Richard Zeckhauser proposed a "
            "test that does not need the interest rate: an economy is not over-saving if what capital earns exceeds "
            "what is invested, year after year. By that test, they found, the United States and the other large "
            "economies are not."
        ) as vo:
            B.storyboard(self, vo, "abcdef", [
                B.Panel(B.row(D.capitol(2.8), B.table_(w=3.0, h=2.0), buff=1.0), r"the second use: the long-term budget", E.ACCENT),
                B.Panel(B.row(B.say_(r"$r$", HOLD, 190), label(r"vs", font_size=70), B.say_(r"$g$", OUTPUT, 190), buff=1.0), r"the interest rate against growth", GREY_A),
                B.Panel(MathTex(r"d' = \frac{1 + r}{1 + g}\, d + \text{deficit}", font_size=140), r"each year's debt, over output", HOLD),
                B.Panel(B.plot((lambda x: 0.2 + 0.1 * (2.72 ** (2 * x) - 1), HOLD)), r"$r > g$: debt feeds itself (schematic)", HOLD),
                B.Panel(B.plot((lambda x: 0.8 * 2.72 ** (-0.9 * x), OUTPUT)), r"$r < g$: it can shrink with no surplus (schematic)", OUTPUT),
                B.Panel(B.row(B.say_(r"$r = \rho + \theta g > g$", RATE, 130)), r"Ramsey says which is normal", RATE),
                B.Panel(B.row(B.named(B.coins(6, 2.2, color=CAPITAL), r"what capital earns", CAPITAL, 42), label(r"$>$", font_size=130), B.named(B.coins(4, 1.5, color=SAVE), r"what is invested", SAVE, 42), buff=0.9, edge=DOWN), r"a test with no interest rate: America isn't over-saving", CAPITAL),
            ], tag=tag)
        self.clear_scene()

    def jobs(self):
        cards = point_cards([
            (r"budget offices", r"potential output, \\ long-term projections", OUTPUT, "calculator"),
            (r"central banks", r"the output gap; \\ the neutral rate", RATE, "bank_building"),
            (r"the IMF and World Bank", r"medium-term growth \\ for every member", SAVE, "world"),
            (r"investors", r"long-run growth \\ and returns", CAPITAL, "two_trends"),
        ], width=12.6, cols=2, font_size=23, fill=5.5).move_to(DOWN * 0.2)
        head = label(r"who uses this", font_size=34, color=E.ACCENT).to_edge(UP, buff=0.6)
        with self.voiceover(
            "Who does this work? <bookmark mark='a'/> Budget offices, for potential output and the long-term "
            "projections. <bookmark mark='b'/> Central banks, for the output gap and the neutral rate of interest, "
            "which part thirty takes up. <bookmark mark='c'/> The IMF and the World Bank, which project "
            "medium-term growth for every member country, and, as Easterly showed, have not always used the best "
            "model to do it. <bookmark mark='d'/> And long-horizon investors, for whom a growth rate is the main "
            "input to what stocks and bonds will pay."
        ) as vo:
            self.play(FadeIn(head))
            for mk, c in zip("abcd", cards.cards):
                vo.wait_until(mk)
                self.play(FadeIn(c, shift=UP * 0.1))
        self.clear_scene()
