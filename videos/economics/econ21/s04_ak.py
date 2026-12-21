from __future__ import annotations

from explainer.industry import draw as D
from explainer import storyboard as B

from videos.economics.econ21.common import *  # noqa: F403


class AK(VoiceoverScene):
    def construct(self):
        card(self, 3, r"Growth without end: \ AK and learning by doing", r"What if returns to capital never "
             r"diminish?", "Chapter three. Growth without end: AK and learning by doing.",
             lit={1962: r"Arrow", 1986: r"Romer", 1988: r"Lucas"}, scale=("firm", "nation"), horizon=("decades",))
        self.ak()
        self.learning()
        self.scale()

    def ak(self):
        a = load("ak")
        t = np.array(a["t"], float)
        ax = plane([0, 60], [0, np.log10(7)], center=LEFT * 1.6 + DOWN * 0.4, x_length=8.4, y_length=4.8,
                   xticks=[0, 20, 40, 60], yticks=[0, np.log10(2), np.log10(4)], xlabel=r"years",
                   ylabel=r"output \ (year 0 $= 1$, \ log)", yfmt=lambda v: f"{10 ** v:.0f}", font_size=16)
        akl = path(ax, t, np.log10(np.array(a["K"]) / a["K"][0]), color=IDEA, width=4, smooth=False)
        sy = np.array(a["solow_y"])
        sol = path(ax, t, np.log10(sy / sy[0]), color=OUTPUT, width=4, smooth=False)
        side = VGroup(
            MathTex(r"Y = A K", font_size=46, color=IDEA),
            MathTex(r"\frac{\dot K}{K} = sA - \delta", font_size=42),
            label(rf"$s = 0.2$, \ $A = 0.4$, \ $\delta = 0.05$: \\ {pc(a['growth'], 0)} a year, \ for ever",
                  font_size=20, color=IDEA),
            label(r"Solow with the same saving: \\ growth fades as returns diminish", font_size=20, color=OUTPUT),
        ).arrange(DOWN, buff=0.35).to_edge(RIGHT, buff=0.4)
        with self.voiceover(
            "The simplest way to get growth without end is to remove diminishing returns. <bookmark mark='a'/> Let "
            "output be proportional to capital: Y equals A K. <bookmark mark='b'/> Then capital grows at the saving "
            "rate times A, less depreciation, whatever its level. <bookmark mark='c'/> Saving a fifth, with A at "
            f"0.4, the economy grows {100 * a['growth']:.0f} percent a year from the first year to the last: a "
            "straight line on a log scale. <bookmark mark='d'/> Solow's economy, with the same saving and capital's "
            "share at a third, grows fast at first and then fades to nothing without technical progress. In AK, "
            "saving more raises growth for ever. But why would returns to capital not diminish?"
        ) as vo:
            self.play(FadeIn(ax), FadeIn(side[0]))
            vo.wait_until("b")
            self.play(FadeIn(side[1]))
            vo.wait_until("c")
            self.play(Create(akl), FadeIn(side[2]), run_time=2)
            vo.wait_until("d")
            self.play(Create(sol), FadeIn(side[3]), run_time=2)
        self.clear_scene()

    def learning(self):
        tag = published_tag(r"Arrow, REStud 29(3) (1962); \ Romer, JPE 94(5) (1986); \ Lucas, JME 22(1) (1988)",
                            corner=DR, font_size=16)
        with self.voiceover(
            "Two answers came from spillovers. <bookmark mark='a'/> In 1962 Kenneth Arrow argued that productivity "
            "rises with experience: workers and managers learn by doing. <bookmark mark='b'/> His example was the "
            "Horndal iron works in Sweden, where output per worker kept rising for years with no new investment at "
            "all. <bookmark mark='c'/> In 1986 Paul Romer made the learning a by-product of investment: each firm's "
            "capital adds to a stock of knowledge that every firm can use. <bookmark mark='d'/> If knowledge rises "
            "in just the right proportion to the economy's capital, each firm faces diminishing returns but the "
            "economy as a whole does not: aggregate output is proportional to aggregate capital, an AK economy. "
            "<bookmark mark='e'/> Robert Lucas told the same story in 1988 with human capital in place of machines."
        ) as vo:
            B.storyboard(self, vo, "abcde", [
                B.Panel(B.row(B.pic("light_bulb", 2.4), B.many(lambda j: D.factory(1.5), 4, 2, 0.25), buff=1.0), r"two answers came from spillovers", E.ACCENT),
                B.Panel(B.row(D.person(2.2, color=LABOUR), D.wrench(1.6), B.arrow(), D.person(2.6, color=IDEA), B.pic("light_bulb", 1.5), buff=0.6), r"Arrow, 1962: we learn by doing", IDEA),
                B.Panel(B.row(D.blast_furnace(2.8), B.plot((lambda x: 0.15 + 0.7 * x, OUTPUT), w=4.0, h=2.6), buff=0.9), r"Horndal: no new investment, rising output (schematic)", GREY_A),
                B.Panel(B.row(D.factory(2.4), B.arrow(), B.pic("light_bulb", 2.2), B.arrow(), B.many(lambda j: D.factory(1.2), 4, 2, 0.2), buff=0.6), r"Romer, 1986: one firm's capital teaches all", CAPITAL),
                B.Panel(B.plot((lambda x: 0.05 + 0.85 * x ** 0.45, GREY_B), (lambda x: 0.05 + 0.88 * x, IDEA), names=((r"the economy", 1.0, 0.97, IDEA), (r"each firm", 1.0, 0.8, GREY_B))), r"diminishing for each, not for all: $Y = AK$", IDEA),
                B.Panel(B.row(D.mortarboard(3.0), label(r"1988", font_size=110, color=HUMAN), buff=1.0), r"Lucas: the same, with skills for machines", HUMAN),
            ], tag=tag)
        self.clear_scene()

    def scale(self):
        with self.voiceover(
            "The spillover models have two problems. <bookmark mark='a'/> The first is a knife edge, like Harrod's: "
            "if knowledge grows slightly less than one for one with capital, growth dies out; slightly more, and it "
            "explodes. <bookmark mark='b'/> The second is scale. If knowledge is shared across the whole economy, a "
            "bigger economy accumulates it faster and should grow faster for ever. <bookmark mark='c'/> Neither looks "
            "like a law of nature. <bookmark mark='d'/> Romer's next step, in 1990, was to make ideas the product of "
            "deliberate work, done for profit."
        ) as vo:
            B.storyboard(self, vo, "abcd", [
                B.Panel(B.row(*[B.note_(t, HOLD, 90, 1.8) for t in "12"], buff=1.4), r"two problems", HOLD),
                B.Panel(B.plot((lambda x: 0.3 + 0.3 * x, WHITE), (lambda x: 0.3 + 0.3 * x + 0.36 * x ** 3, HOLD), (lambda x: 0.3 + 0.3 * x - 0.4 * x ** 2.5, GREY_B), names=((r"explodes", 1.0, 0.96, HOLD), (r"dies out", 1.0, 0.2, GREY_B))), r"a knife edge", HOLD),
                B.Panel(B.row(B.named(B.people(2, GREY_B, 1.4), r"small: slow", GREY_B, 42), B.named(B.people(18, HOLD, 0.8, 9, buff=0.1), r"big: fast for ever?", HOLD, 42), buff=1.8), r"scale: should bigger always grow faster?", HOLD),
                B.Panel(B.crossed(D.certificate(3.6, title="LAW OF NATURE")), r"neither looks like one", GREY_A),
                B.Panel(B.row(D.person(2.6, color=RESEARCH), D.flask(2.4), D.price_tag("$", 1.9), buff=0.8), r"Romer, 1990: ideas made on purpose, for profit", E.ACCENT),
            ])
        self.clear_scene()
